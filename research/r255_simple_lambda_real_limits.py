"""
r255 - Version B's simple everpresent Lambda against the REAL early-universe limits, with the exact full-feedback simulation.  (E250)

E182/r187 found that the simplest everpresent-Lambda model of version B (Lambda = alpha S/V, S a Wiener process in the 4-volume V of the
causal past, closed by the first Friedmann equation) is a stationary random process in the radiation era, so the amplitude that gives
Omega_Lambda ~ 0.69 today also gives it a size of ~0.3 at nucleosynthesis and recombination.  It used round-number limits and, for the
strongest statement, asked for quiet at EVERY epoch (1e-33).  This script replaces the round numbers with the published limits and measures
the cost by simulating the actual model, with feedback, in two stages:

  stage 1  early universe a = 5e-11 ... 0.01 (full feedback, survival H^2 > 0 at every step, early exit at the two windows)
           BBN window  a_fo = 2.1e-10 (T = 0.8 MeV) ... a_dn = 3.4e-9 (T = 0.07 MeV):
              strict   |Omega_L| < 0.05 at both epochs                  (|Omega_L| = rho_L / rho_total)
              averaged |<H/H_std> - 1| < 0.025 over the window            (Delta N_eff ~ 0.3, 2 sigma)
              sup      |Omega_L| < 0.05 at every step of the window
           CMB window  a = 1e-5 ... 9.1e-4 (z = 1e5 ... 1100), weight w(a) = c_s/(a H_std) (the sound-horizon integrand):
              loose    |sum w (H_std/H - 1)| / sum w < 0.0043 (constant-fraction early dark energy Omega_e < 0.0087, Planck 2015 TT+lowP+lensing+WL)
              tight    < 0.0018 (Omega_e < 0.0036, Planck 2015 TT,TE,EE+lowP+BSH)
              sup      |Omega_L| < 0.05 at every step (this is E182's 'quiet at every epoch', applied to the CMB window only)
  stage 2  late universe a = 0.01 ... 1 from a stored or a fresh state: Omega_L(today) in 0.65-0.72, rho_L(z)/rho_L(0) within 30 % of 1 at
           z = 0.25, 0.5, 1, 1.5 ('steady', same test as E140/E182), and Planck's limit for dark energy that only acts at z < 50 (< 2 %), as the
           mean |Omega_L| over z = 49 ... 9.
Joint probability = P(stage 1 level) x P(stage 2), checked by running stage 2 from the stored stage-1 survivors.

Limitations: closure is the first Friedmann equation only (ADGS/E140/E182); the early windows are scalar background tests, no perturbations;
the CMB 'loose'/'tight' tests use the published limit for a SMOOTH early dark-energy fraction and so are lower bounds on the cost of a flickering
one; the BBN average assumes the weak-freeze-out and deuterium epochs carry equal weight.  Units: c = 1, H_ref = 67.4 km/s/Mpc = 1.
`--replot` rebuilds text and figure from the cache.  Options: --n1 N (stage-1 histories per alpha), --n2 N (fresh late histories per alpha).
"""
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lam_bench as lb  # noqa: E402
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r255_simple_lambda_real_limits"
CACHE = os.path.join(RESULTS, NAME + "_data.npz")
REPLOT = "--replot" in sys.argv


def arg(name, default):
    for i, a in enumerate(sys.argv):
        if a == name:
            return float(sys.argv[i + 1])
    return default


N1 = int(arg("--n1", 4e7))
N2 = int(arg("--n2", 4e7))
ALPHAS = (0.15, 0.18, 0.20, 0.22, 0.25)
CHUNK = 4_000_000
A_S = 0.01
P_LCDM = 0.07          # ΛCDM with a flat prior Omega_L in [0, 1]: P(0.65 < Omega_L < 0.72)

rep = Report(NAME)


def stage1(alpha, n, bg, seed, use_exit=True, lna_override=None):
    lna, dln = bg["lna"], bg["dln"]
    idx = lambda a: int(np.argmin(np.abs(lna - math.log(a))))
    ib0, ib1, ic0, ic1, k_s = idx(lb.A_FO), idx(lb.A_DN), idx(1e-5), idx(lb.A_REC), idx(A_S)
    wc = lb.cmb_weights(bg, ic0, ic1)
    st0 = np.array([bg["t"][0], bg["chi"][0], *bg["M"][:, 0], bg["V"][0]])
    masks, states = [], []
    nsurv_mask = np.zeros(128, dtype=np.int64)
    done = 0
    ntask = 400
    per = CHUNK // ntask
    mask = np.zeros(CHUNK, dtype=np.int16)
    state = np.zeros((CHUNK, 8))
    c = 0
    t0 = time.time()
    while done < n:
        mask[:] = 0
        lb.stage1_run(ntask, per, seed + 1000 * c, alpha, lna[0], dln, k_s, st0, ib0, ib1, ib0, ib1, ic0, ic1, wc, mask, state, use_exit, np.ones(len(lna)), 0.0, np.ones(len(lna)))
        sel = (mask & 64) > 0
        nsurv_mask += np.bincount(mask[sel], minlength=128)
        if use_exit:
            masks.append(mask[sel].copy())
            states.append(state[sel].copy())
        done += CHUNK
        c += 1
    print(f"    stage 1 alpha={alpha}: {done:.1e} histories in {time.time() - t0:.0f}s, survivors {nsurv_mask.sum()}", flush=True)
    return done, nsurv_mask, (np.concatenate(masks) if masks else None), (np.concatenate(states) if states else None)


def stage2(alpha, bg, states, reps, seed):
    idxs = lb.late_index_sets(bg, A_S)
    out = np.zeros((len(states) * reps, lb.NCOL), dtype=np.float32)
    lb.late_run(len(states), reps, seed, alpha, bg["lna"][idxs["k_s"]], bg["dln"], idxs["nsteps"], states, idxs["iz"].astype(np.int64),
                idxs["im0"], idxs["im1"], out, np.ones(len(bg["lna"])), 0.0)
    return out


def late_counts(out, store):
    f = lb.late_flags(out)
    d = dict(n=len(out), alive=int(f["alive"].sum()), today=int(f["today"].sum()), sh30=int((f["today"] & f["sh30"]).sum()),
             sh50=int((f["today"] & f["sh50"]).sum()), ede3=int((f["today"] & f["ede3"]).sum()),
             all=int((f["today"] & f["sh30"] & f["ede3"]).sum()))
    hit = f["today"]
    store.append(out[hit].copy())
    return d


def fresh_states(bg, nst, seed):
    k_s = lb.late_index_sets(bg, A_S)["k_s"]
    rng = np.random.default_rng(seed)
    st = np.tile(np.array([bg["t"][k_s], bg["chi"][k_s], *bg["M"][:, k_s], bg["V"][k_s], 0.0]), (nst, 1))
    st[:, 7] = np.sqrt(bg["V"][k_s]) * rng.standard_normal(nst)
    return st


def compute():
    bg = lb.std_background()
    res = {}
    for alpha in ALPHAS:
        pc = os.path.join(RESULTS, f"{NAME}_alpha{alpha:.2f}.npz")
        if os.path.exists(pc) and "--fresh" not in sys.argv:
            res[alpha] = np.load(pc, allow_pickle=True)["r"].item()
            print(f"    alpha={alpha}: loaded {pc}", flush=True)
            continue
        t0 = time.time()
        ntot, smask, masks, states = stage1(alpha, N1, bg, seed=int(alpha * 1e4))
        # fresh late histories
        tot = dict(n=0, alive=0, today=0, sh30=0, sh50=0, ede3=0, all=0)
        hits = []
        nchunks = max(N2 // CHUNK, 1)
        for c in range(nchunks):
            st = fresh_states(bg, 400, seed=int(alpha * 1e6) + c)
            out = stage2(alpha, bg, st, CHUNK // 400, seed=5000 + c)
            d = late_counts(out, hits)
            for k in tot:
                tot[k] += d[k]
        print(f"    stage 2 fresh alpha={alpha}: {tot['n']:.1e} histories, hits today {tot['today']}", flush=True)
        # late histories started from the stage-1 survivors (independence check)
        cond = dict(n=0, alive=0, today=0, sh30=0, sh50=0, ede3=0, all=0)
        chits = []
        if states is not None and len(states) > 0:
            reps = max(int(2e6 // len(states)), 20)
            reps = min(reps, 4000)
            out = stage2(alpha, bg, states, reps, seed=9000)
            cond = late_counts(out, chits)
        print(f"    stage 2 conditional alpha={alpha}: {cond['n']:.1e} histories, hits today {cond['today']}  ({time.time() - t0:.0f}s total)", flush=True)
        res[alpha] = dict(ntot=ntot, smask=smask, fresh=tot, cond=cond, hits=np.concatenate(hits) if hits else np.zeros((0, lb.NCOL), np.float32))
        os.makedirs(RESULTS, exist_ok=True)
        np.savez(pc, r=np.array(res[alpha], dtype=object))
    # validation: E182 start (a = 1e-9), alive and 'today' probability without any window requirement
    bgv = lb.std_background(lna0=math.log(1e-9))
    val = {}
    for alpha in (0.15, 0.20):
        pcv = os.path.join(RESULTS, f"{NAME}_val{alpha:.2f}.npy")
        if os.path.exists(pcv):
            val[alpha] = tuple(np.load(pcv)); continue
        lna, dln = bgv["lna"], bgv["dln"]
        k_s = int(np.argmin(np.abs(lna - math.log(A_S))))
        st0 = np.array([bgv["t"][0], bgv["chi"][0], *bgv["M"][:, 0], bgv["V"][0]])
        mask = np.zeros(CHUNK, dtype=np.int16)
        state = np.zeros((CHUNK, 8))
        al = 0
        nv = 0
        for c in range(4):
            lb.stage1_run(400, CHUNK // 400, 31 + c, alpha, lna[0], dln, k_s, st0, 0, 0, 0, 0, 0, 0, np.ones(1), mask, state, False, np.ones(len(lna)), 0.0, np.ones(len(lna)))
            al += int(((mask & 64) > 0).sum())
            nv += CHUNK
        val[alpha] = (al, nv)
        np.save(pcv, np.array([al, nv]))
    res["val"] = val
    return res


def wilson(k, n):
    if n == 0:
        return 0.0, 1.0
    p = k / n
    z = 1.96
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(c - h, 0.0), min(c + h, 1.0)


def fmt(p, n=None):
    if p == 0:
        return f"< {3.0 / n:.0e}" if n else "0"
    return f"{p:.1e}"


def analyse(res):
    rep.section("A. Limits used (typed from the literature; every number below depends on them)")
    rep("  BBN: N_eff = 2.99 +- 0.17 (Planck, as quoted in arXiv:2407.03508); one neutrino species is 0.163 of the radiation at 1 MeV, so |Delta N_eff| < 0.3 (2 sigma)")
    rep("       is |delta rho/rho_r| < 0.05, i.e. |H/H_std - 1| < 0.025.  Epochs: weak freeze-out T = 0.8 MeV (a = %.2e), deuterium bottleneck T = 0.07 MeV (a = %.2e)." % (lb.A_FO, lb.A_DN))
    rep("  CMB: constant-fraction early dark energy Omega_e < 0.0087 (Planck 2015 TT+lowP+lensing+WL), < 0.0036 (TT,TE,EE+lowP+BSH): arXiv:1502.01590 Table 3.")
    rep("       Dark energy acting only at z < 50: < ~2 % (same paper).  Weak points: a flickering fraction is not a constant fraction; the sound-horizon weighting is mine.")
    rep("  Late: Omega_L(today) 0.65-0.72, rho_L(z)/rho_L(0) within 30 % of 1 at z = 0.25, 0.5, 1, 1.5 (E140/E182 test; DESI DR2 CPL best fits give 1.12, 1.02, 0.74 at z = 0.5, 1, 2).")
    rep("  Reference: LCDM with a flat prior Omega_L in [0, 1] passes all of these with probability 0.07 (the width of the Omega_L window); K below = P(model) / 0.07.")

    rep.section("B. Validation against E182 (start a = 1e-9 as in r187, no window requirements)")
    for alpha, (al, nv) in res["val"].items():
        r = res[alpha]
        f = r["fresh"]
        pa = al / nv
        pt = f["today"] / f["n"]
        e182 = {0.15: 8.7e-5, 0.20: 2.7e-4}[alpha]
        al, nv = int(al), int(nv)
        rep(f"  alpha = {alpha}: P(alive to a=0.01) = {pa:.3f}; P(today 0.65-0.72 | alive at a=0.01) = {pt:.2e} ({f['today']} hits); product = {pa * pt:.2e}; E182 measured {e182:.1e} (8e6 histories)")
    rep("  (the product reproduces E182's P(today) to within a factor ~2 - the two integrators differ in step size and in the start of the process)")

    rep.section("C. Stage 1: probability that the EARLY universe passes (alive, windows), by alpha")
    rep(f"  {'alpha':>6s} {'histories':>10s} {'survivors with a BBN and a CMB bit':>36s}   " + "  ".join(f"{k.split(' ')[0]:>6s}" for k in lb.LEVELS))
    PE = {}
    for alpha in ALPHAS:
        r = res[alpha]
        sm = r["smask"]
        ms = np.arange(128)
        row = []
        for nm, (bb, cb) in lb.LEVELS.items():
            k = int(sm[((ms & bb) > 0) & ((ms & cb) > 0) & ((ms & 64) > 0)].sum())
            PE[(alpha, nm)] = (k / r["ntot"], k)
            row.append(f"{k / r['ntot']:6.1e}({k})" if k else f"<{3 / r['ntot']:5.0e}(0)")
        rep(f"  {alpha:6.2f} {r['ntot']:10.1e} {int(sm.sum()):36d}   " + "  ".join(row))
    rep("  (L1 = BBN averaged and CMB loose; L1b = BBN averaged and CMB tight; L2 = BBN two epochs and CMB tight; L3 = |Omega_L| < 0.05 at every step of both windows)")

    rep.section("D. Stage 2: late universe, fresh states at a = 0.01 (Omega_L = N(0,1) x sigma, E182's stationary process)")
    rep(f"  {'alpha':>6s} {'histories':>10s} {'alive':>7s} {'P(today)':>10s} {'+steady30':>10s} {'+steady50':>10s} {'+z<50':>9s} {'all (30%, z<50)':>16s}")
    PL = {}
    for alpha in ALPHAS:
        f = res[alpha]["fresh"]
        n = f["n"]
        PL[alpha] = f["all"] / n
        rep(f"  {alpha:6.2f} {n:10.1e} {f['alive'] / n:7.3f} {f['today'] / n:10.2e} {fmt(f['sh30'] / n, n):>10s} {fmt(f['sh50'] / n, n):>10s} {fmt(f['ede3'] / n, n):>9s} {fmt(f['all'] / n, n):>16s}  ({f['all']} hits)")
    rep("  Independence check: the same late test started from the stage-1 survivors (their stored V, t, S) instead of fresh states:")
    for alpha in ALPHAS:
        c = res[alpha]["cond"]
        f = res[alpha]["fresh"]
        if c["n"]:
            lo, hi = wilson(c["today"], c["n"])
            rep(f"    alpha = {alpha}: from survivors P(today) = {c['today'] / c['n']:.2e} [{lo:.1e}, {hi:.1e}] ({c['n']:.1e} histories) against fresh {f['today'] / f['n']:.2e}; alive {c['alive'] / c['n']:.3f} vs {f['alive'] / f['n']:.3f}")

    rep.section("E. Joint probability = stage 1 x stage 2, and the Bayes factor against LCDM with a flat Omega_L prior")
    rep(f"  {'alpha':>6s} {'P_late(all)':>12s}   " + "  ".join(f"{k.split(' ')[0]:>11s}" for k in lb.LEVELS))
    best = {nm: (0, None) for nm in lb.LEVELS}
    for alpha in ALPHAS:
        row = []
        for nm in lb.LEVELS:
            pe, k = PE[(alpha, nm)]
            pj = pe * PL[alpha]
            row.append(f"{pj:11.1e}")
            if pj > best[nm][0]:
                best[nm] = (pj, alpha)
        rep(f"  {alpha:6.2f} {PL[alpha]:12.1e}   " + "  ".join(row))
    rep("  best over the scanned alpha, and ln K = ln(P/0.07) against LCDM with the flat prior:")
    for nm, (pj, a) in best.items():
        if pj > 0:
            rep(f"    {nm}: P = {pj:.1e} at alpha = {a}; K = {pj / P_LCDM:.1e}, ln K = {math.log(pj / P_LCDM):.1f}")
        else:
            rep(f"    {nm}: no joint hits (P below the stage-1 resolution)")
    rep("  For orientation, the same model with E182's every-epoch rule over the whole radiation era gave <= 1e-33; with only the windows that data actually probe it is the L1 to L3 range above.")
    return PE, PL, best


def make_figure(res, PE, PL):
    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.3))
    cols = [S1, S2, S3, INK_2]
    for (nm, _), c in zip(lb.LEVELS.items(), cols):
        y = [max(PE[(a, nm)][0], 1e-9) for a in ALPHAS]
        ax[0].semilogy(ALPHAS, y, marker="o", color=c, label=nm.split(" (")[0] if len(nm) < 40 else nm[:40])
    ax[0].set_xlabel("alpha")
    ax[0].set_ylabel("P(early universe passes)")
    ax[0].set_title("Early universe, real limits (stage 1)")
    ax[0].legend(fontsize=7, loc="lower left")
    for (nm, _), c in zip(lb.LEVELS.items(), cols):
        y = [max(PE[(a, nm)][0] * PL[a], 1e-16) for a in ALPHAS]
        ax[1].semilogy(ALPHAS, y, marker="o", color=c)
    ax[1].axhline(P_LCDM, color=MUTED, ls="--")
    ax[1].text(0.121, P_LCDM * 1.3, "LCDM, flat prior: 0.07", color=MUTED, fontsize=8)
    ax[1].set_xlabel("alpha")
    ax[1].set_ylabel("P(early and late tests all pass)")
    ax[1].set_title("Joint probability, simple everpresent Lambda")
    ax[1].set_ylim(1e-16, 1)
    save_fig(fig, NAME, "overview")
    plt.close(fig)


def main():
    if REPLOT and os.path.exists(CACHE):
        z = np.load(CACHE, allow_pickle=True)
        res = z["res"].item()
    else:
        res = compute()
        os.makedirs(RESULTS, exist_ok=True)
        np.savez(CACHE, res=np.array(res, dtype=object))
    PE, PL, best = analyse(res)
    make_figure(res, PE, PL)
    rep.save()


if __name__ == "__main__":
    main()
