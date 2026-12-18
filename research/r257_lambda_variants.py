"""
r257 - Variants of version B's Lambda dynamics through the same early + late tests: the Das et al. notch, noise that switches on late, noise that
follows the matter or the collapsed fraction, and 'constant + noise'.  (E252, E253)

Same model and tests as r255 (full feedback, exact two-stage simulation), with three optional modifications of the Wiener process S:
   gain[a]   multiplies the noise: dS = gain(a) sqrt(dV) xi    (gain = 1 is the model; gain < 1 early means the noise is suppressed early)
   lam0      a constant Lambda added to alpha S / V               (the 'constant + noise' version; Lambda_0 is then an input)
   notch     Das, Nasiri & Yazdi's LSS suppression: Lambda seen by the CMB window is multiplied by 1 - exp(-((z - 1100)/dz)^2 / 2)
             (a data-motivated fix, not a dynamics; Delta z = 100, 200)
Variants (gain functions):
   step(a_on)   no noise before a_on, full noise after (the smallest possible new scale)
   pow(p)       gain = a^p
   matter       gain = rho_m / (rho_m + rho_r)  (noise only from non-conformal matter, i.e. a coupling to the trace of T)
   collapsed    gain = F_coll(a), Press-Schechter collapsed fraction for sigma(M) = 5 D(a)  [guess for ~1e10 Msun] (noise only from structure)
Pass tests as r255 (BBN L1/L2, CMB L1/L1b/L2, late: today 0.65-0.72, 30 % steadiness at z = 0.25-1.5, < 2 % for z = 9-49).
Procedure per (variant, alpha): stage 1 from a = 5e-11 to 0.01 until >= 3e4 survivors or 2e7 histories, stage 2 from the stored survivor states
(1e7 late histories); joint = P(stage 1 level) x P(stage 2 | survivors).  alpha is scanned (pilot of 8 values, then the best 2 run in full (trimmed from 12 variants / best 3 to keep the run time bounded; base model = r255, notch dz=200 and pow1, step3e-4, step1e-1 dropped)).
`--replot` rebuilds from the cache.  Limitations: as r255.
"""
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.special import erfc

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lam_bench as lb  # noqa: E402
import late_data as ld  # noqa: E402
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r257_lambda_variants"
CACHE = os.path.join(RESULTS, NAME + "_data.npz")
REPLOT = "--replot" in sys.argv
rep = Report(NAME)
A_S = 0.01
CH = 2_000_000
LAM0_STD = 3 * (lb.OM + lb.OR) * 0.685 / 0.315          # Lambda_0 that gives Omega_L = 0.685 with no noise
BG = lb.std_background()
LNA = BG["lna"]
AA = BG["a"]
NCUR = 140
AG = np.exp(LNA[-NCUR:])
REF = ld.lcdm_reference(AG)
JZ = [int(np.argmin(np.abs(AG - 1.0 / (1.0 + z)))) for z in (0.25, 0.5, 1.0, 1.5)]


def growth_D():
    a = np.exp(np.linspace(math.log(1e-4), 0, 4000))
    E = np.sqrt(0.315 / a ** 3 + 0.685)
    I = cumulative_trapezoid(1.0 / (a * E) ** 3, a, initial=0) + 0.4 * a[0] ** 2.5 / 0.315 ** 1.5
    D = E * I
    D = D / D[-1]
    return a, D


def gain_array(spec):
    kind = spec[0]
    if kind == "one":
        return np.ones(len(AA))
    if kind == "step":
        return (AA >= spec[1]).astype(float)
    if kind == "pow":
        return AA ** spec[1]
    if kind == "matter":
        return 1.0 / (1.0 + (lb.OR / lb.OM) / AA)
    if kind == "collapsed":
        a, D = growth_D()
        Dg = np.where(AA < a[0], D[0] * AA / a[0], np.interp(AA, a, D))
        sig = 5.0 * Dg
        return erfc(1.686 / (math.sqrt(2) * np.maximum(sig, 1e-9)))
    raise ValueError(kind)


def notch_array(dz):
    if dz is None:
        return np.ones(len(AA))
    z = 1.0 / AA - 1.0
    return 1.0 - np.exp(-0.5 * ((z - 1100.0) / dz) ** 2)


VARIANTS = [
    dict(key="notch100", desc="Das notch, dz = 100", gain=("one",), lam0=0.0, notch=100.0, alphas=(0.18, 0.22, 0.26)),
    dict(key="matter", desc="noise gain = matter fraction", gain=("matter",), lam0=0.0, notch=None),
    dict(key="collapsed", desc="noise gain = collapsed fraction", gain=("collapsed",), lam0=0.0, notch=None),
    dict(key="pow2", desc="noise gain = a^2", gain=("pow", 2.0), lam0=0.0, notch=None),
    dict(key="step3e-3", desc="noise on after a = 3e-3 (z = 330)", gain=("step", 3e-3), lam0=0.0, notch=None),
    dict(key="step3e-2", desc="noise on after a = 0.03 (z = 32)", gain=("step", 3e-2), lam0=0.0, notch=None),
]
ALPHA_RANGE = {"const": (0.002, 0.2), "default": (0.1, 3.0)}


def stage1(v, alpha, nmax, seed, keep=30000):
    lna, dln = LNA, BG["dln"]
    idx = lambda a: int(np.argmin(np.abs(lna - math.log(a))))
    ib0, ib1, ic0, ic1, k_s = idx(lb.A_FO), idx(lb.A_DN), idx(1e-5), idx(lb.A_REC), idx(A_S)
    wc = lb.cmb_weights(BG, ic0, ic1)
    st0 = np.array([BG["t"][0], BG["chi"][0], *BG["M"][:, 0], BG["V"][0]])
    gain = gain_array(v["gain"])
    nfac = notch_array(v["notch"])
    ntask = 400
    per = CH // ntask
    mask = np.zeros(CH, dtype=np.int16)
    state = np.zeros((CH, 8))
    done = 0
    smask = np.zeros(128, dtype=np.int64)
    sts = []
    c = 0
    while done < nmax:
        mask[:] = 0
        lb.stage1_run(ntask, per, seed + 1000 * c, alpha, lna[0], dln, k_s, st0, ib0, ib1, ib0, ib1, ic0, ic1, wc, mask, state, True, gain, v["lam0"], nfac)
        sel = (mask & 64) > 0
        smask += np.bincount(mask[sel], minlength=128)
        have = sum(len(s) for s in sts)
        if have < keep:
            sts.append(np.column_stack([mask[sel], state[sel]])[: keep - have])
        done += CH
        c += 1
        if smask.sum() >= keep and done >= 2 * CH:
            break
    return done, smask, (np.concatenate(sts) if sts else np.zeros((0, 9)))


def stage2(v, alpha, states, nlate, seed):
    idxs = lb.late_index_sets(BG, A_S)
    gain = gain_array(v["gain"])[idxs["k_s"]:]
    if len(states) == 0:
        return None
    reps = max(int(nlate // len(states)), 1)
    cnt = dict(n=0, alive=0, today=0, sh30=0, sh50=0, ede3=0, all=0, d4=0, d9=0, d4e=0)
    per_chunk = max(int(400_000 // reps), 1)
    for s0 in range(0, len(states), per_chunk):
        st = np.ascontiguousarray(states[s0:s0 + per_chunk, 1:])
        m = len(st) * reps
        curve = np.zeros((m, NCUR), dtype=np.float32)
        today = np.zeros(m, dtype=np.float32)
        alive = np.zeros(m, dtype=np.float32)
        med = np.zeros((m, 2), dtype=np.float32)
        lb.late_curve_run(len(st), reps, seed + s0, alpha, LNA[idxs["k_s"]], BG["dln"], idxs["nsteps"], st, NCUR, curve, today, alive, gain, v["lam0"],
                          idxs["im0"], idxs["im1"], med)
        hit = (alive > 0) & (today > 0.65) & (today < 0.72)
        cnt["n"] += m
        cnt["alive"] += int((alive > 0).sum())
        cnt["today"] += int(hit.sum())
        if hit.any():
            rc = curve[hit]
            ratio = rc[:, JZ] / rc[:, -1:]
            s30 = np.all(np.abs(ratio - 1) < 0.3, axis=1)
            s50 = np.all(np.abs(ratio - 1) < 0.5, axis=1)
            e3 = np.abs(med[hit, 0]) < lb.LIMITS["late_early_de"]
            dchi = ld.score_curves(rc, AG, REF["chi"])
            cnt["sh30"] += int(s30.sum())
            cnt["sh50"] += int(s50.sum())
            cnt["ede3"] += int(e3.sum())
            cnt["all"] += int((s30 & e3).sum())
            cnt["d4"] += int((dchi < 4).sum())
            cnt["d9"] += int((dchi < 9).sum())
            cnt["d4e"] += int(((dchi < 4) & e3).sum())
    return cnt


def pilot(v, seed):
    """P(today) and P(today & 50 % steady & z<50) for 8 alpha values from 3e5 early states (alpha = 0.2 for the early part), 6e5 late runs each."""
    lo, hi = ALPHA_RANGE.get(v["key"], ALPHA_RANGE["default"])
    alphas = np.exp(np.linspace(math.log(lo), math.log(hi), 8))
    # states without exit: run stage 1 with very loose use_exit = False via the same kernel through state at a_s
    lna, dln = LNA, BG["dln"]
    k_s = int(np.argmin(np.abs(lna - math.log(A_S))))
    st0 = np.array([BG["t"][0], BG["chi"][0], *BG["M"][:, 0], BG["V"][0]])
    gain = gain_array(v["gain"])
    nfac = notch_array(v["notch"])
    n = 400000
    mask = np.zeros(n, dtype=np.int16)
    state = np.zeros((n, 8))
    lb.stage1_run(400, n // 400, seed, 0.05 if v["key"] != "const" else 0.003, lna[0], dln, k_s, st0, 0, 0, 0, 0, 0, 0, np.ones(1), mask, state, False, gain, v["lam0"], nfac)
    sel = (mask & 64) > 0
    states = np.ascontiguousarray(np.column_stack([mask[sel], state[sel]])[:20000])   # column 0 = mask (stage2 drops it)
    res = []
    for a in alphas:
        c = stage2(v, a, states, 600000, seed + 7)
        res.append((a, c["today"] / max(c["n"], 1), c["sh50"] / max(c["n"], 1), c["today"]))
    return res


def run_variant(v):
    pc = os.path.join(RESULTS, f"{NAME}_{v['key']}.npz")
    if os.path.exists(pc) and "--fresh" not in sys.argv:
        return np.load(pc, allow_pickle=True)["r"].item()
    t0 = time.time()
    pil = pilot(v, seed=500) if "alphas" not in v else []
    # choose three alphas: best by P(today & 50 % steady) then by P(today), requiring hits
    ranked = sorted(pil, key=lambda r: (r[2], r[1]), reverse=True) if pil else []
    if "alphas" in v:
        pick = list(v["alphas"])
    else:
        pick = sorted({round(float(r[0]), 4) for r in ranked[:2] if r[3] > 0})
        if not pick:
            pick = [round(float(max(pil, key=lambda r: r[1])[0]), 4)]
    out = dict(desc=v["desc"], pilot=pil, runs={})
    for a in pick:
        nmax = int(8e6)
        done, smask, states = stage1(v, a, nmax, seed=int(a * 1e4) + 17)
        cnt = stage2(v, a, states, int(5e6), seed=900)
        out["runs"][a] = dict(done=done, smask=smask, late=cnt, nstates=len(states))
        print(f"  {v['key']} alpha={a}: stage1 {done:.1e} survivors {int(smask.sum())}, late today {cnt['today'] if cnt else None} ({time.time() - t0:.0f}s)", flush=True)
    os.makedirs(RESULTS, exist_ok=True)
    np.savez(pc, r=np.array(out, dtype=object))
    return out


def compute():
    return {v["key"]: run_variant(v) for v in VARIANTS}


def level_prob(r, nm):
    bb, cb = lb.LEVELS[nm]
    ms = np.arange(128)
    k = int(r["smask"][((ms & bb) > 0) & ((ms & cb) > 0) & ((ms & 64) > 0)].sum())
    return k / r["done"]


def analyse(res):
    rep.section("A. Variants and what each one tests")
    for v in VARIANTS:
        rep(f"  {v['key']:>10s}: {v['desc']}")
    rep("  Lambda_0 for 'const' (Omega_L = 0.685 without noise): lam0 = %.3f in units H_ref^2 (so lam0/3 = %.3f)." % (LAM0_STD, LAM0_STD / 3))
    rep.section("B. Pilot: P(Omega_L today in 0.65-0.72) and P(today & 50 % steady & z<50) against alpha (late universe only, 6e5 histories each)")
    for key, r in res.items():
        rep(f"  {key:>10s}: " + "  ".join(f"a={a:.3g}:{pt:.0e}/{ps:.0e}" for a, pt, ps, _ in r["pilot"]))
    rep.section("C. Full runs: early level probabilities (stage 1), late probabilities (stage 2), joint, and ln K against LCDM (flat Omega_L prior, 0.07)")
    rep(f"  {'variant':>10s} {'alpha':>7s} {'P(alive,windows)':>17s} | {'L1':>8s} {'L1b':>8s} {'L2':>8s} | {'today':>8s} {'+30%':>8s} {'+50%':>8s} {'+z<50':>8s} {'all30':>8s} {'dchi<4':>8s} {'+z<50':>8s} | {'joint L1':>9s} {'joint L2':>9s}  (joint uses SN+BAO data test dchi2<4 and z<50)")
    summary = {}
    for key, r in res.items():
        best = (0.0, None)
        for a, run in r["runs"].items():
            c = run["late"]
            if c is None or c["n"] == 0:
                continue
            L = {nm.split(" ")[0]: level_prob(run, nm) for nm in lb.LEVELS}
            pal = run["smask"].sum() / run["done"]
            n = c["n"]
            # P_late(all) with the 30 % rule; if no hit use the product of conditional fractions measured with hits
            p_all = c["all"] / n
            p_dat = c["d4e"] / n
            if c["d4e"] == 0 and c["d4"] > 0:
                p_dat = (c["d4"] / n) * (c["ede3"] / max(c["today"], 1))
            jl1 = L["L1"] * p_dat
            jl2 = L["L2"] * p_dat
            rep(f"  {key:>10s} {a:7.3g} {pal:17.2e} | {L['L1']:8.1e} {L['L1b']:8.1e} {L['L2']:8.1e} | {c['today'] / n:8.1e} {c['sh30'] / n:8.1e} {c['sh50'] / n:8.1e} {c['ede3'] / n:8.1e} {p_all:8.1e} {c['d4'] / n:8.1e} {p_dat:8.1e} | {jl1:9.1e} {jl2:9.1e}")
            if jl1 > best[0]:
                best = (jl1, a)
        summary[key] = best
    rep.section("D. Best joint probability (early L1 and the late data test dchi2 < 4 with z < 50) over alpha, per variant")
    for key, (p, a) in summary.items():
        if p > 0:
            rep(f"  {key:>10s}: P = {p:.1e} at alpha = {a}; K = {p / 0.07:.1e} (ln K = {math.log(p / 0.07):.1f})")
        else:
            rep(f"  {key:>10s}: no joint hit at any alpha (below the resolution)")
    return summary


def make_figure(res, summary):
    style(plt)
    fig, ax = plt.subplots(1, 1, figsize=(8, 4.4))
    keys = list(summary)
    vals = [max(summary[k][0], 1e-16) for k in keys]
    ax.barh(range(len(keys)), np.log10(vals) + 16, color=S1)
    ax.set_yticks(range(len(keys)))
    ax.set_yticklabels(keys)
    ax.set_xticks(range(0, 17, 2))
    ax.set_xticklabels([f"1e{-16 + t}" for t in range(0, 17, 2)])
    ax.set_xlabel("best joint probability (early L1 and late tests)")
    ax.set_title("Variants of the Lambda dynamics of version B")
    save_fig(fig, NAME, "overview")
    plt.close(fig)


def main():
    if REPLOT and os.path.exists(CACHE):
        res = np.load(CACHE, allow_pickle=True)["res"].item()
    else:
        res = compute()
        os.makedirs(RESULTS, exist_ok=True)
        np.savez(CACHE, res=np.array(res, dtype=object))
    summary = analyse(res)
    make_figure(res, summary)
    rep.save()


if __name__ == "__main__":
    main()
