"""
r258 - Why a causal-set Lambda cannot be quiet early and steady late (scale-free no-go), the allowed corridor, and the late data test.  (E254)

A. [proved + computed] Lambda = alpha S / V (S Wiener in V) is scale free: in any power-law era a ~ t^n, V = c_n t^4 and H = n/t, so
   Lambda/(3 H^2) = alpha N / (3 n^2 sqrt(c_n)) with N a unit Ornstein-Uhlenbeck process in u = ln V (rate 1/2).  The amplitude does not depend on
   time inside an era; it changes only across the radiation -> matter transition (a factor ~0.66).  No rule built from V alone can make the
   share of dark energy small early and O(1) late.  With the noise switched off, Lambda decays as 1/V, so it cannot be steady either.
B. The corridor the data allow (BBN 0.05, CMB 0.0087 / 0.0036, z < 50 0.02, today 0.69) against the model's own amplitude sigma(a) alpha.
C. Late data test, replacing the '30 % steadiness' rule: SN (Pantheon+, diagonal errors) + DESI DR2 BAO, H0, r_d, M marginalised, score
   Delta chi^2 against the best flat LCDM (Omega_m free).  For the simple model (alpha = 0.20, 0.25), for the ZAS Model 2 process at several
   (alpha_t, mu), and for 'constant Lambda_0 + noise'.  A history is data-consistent if Delta chi^2 < 4.
`--replot` rebuilds the text and figure from the cache.  Limits: diagonal Pantheon+ errors; BAO numbers typed from Table IV of arXiv:2503.14738; no CMB
in the late score (the early windows carry it); the Delta chi^2 < 4 threshold is a convention (CPL with 2 more parameters gains -8.4 on the same data).
"""
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lam_bench as lb  # noqa: E402
import late_data as ld  # noqa: E402
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r258_scale_free_no_go_and_late_data"
CACHE = os.path.join(RESULTS, NAME + "_data.npz")
REPLOT = "--replot" in sys.argv
rep = Report(NAME)
A_S = 0.01
NCUR = 140
BG = lb.std_background()
AG = np.exp(BG["lna"][-NCUR:])
REF = ld.lcdm_reference(AG)
LAM0_STD = 3 * (lb.OM + lb.OR) * 0.685 / 0.315


def c_n(n):
    """V = c_n t^4 for a = t^n (the normalisation of a drops out)."""
    f = lambda x: x ** (3 * n) * ((1 - x ** (1 - n)) / (1 - n)) ** 3
    return (4 * math.pi / 3) * quad(f, 0, 1)[0]


def part_a():
    out = {}
    for name, n in (("radiation", 0.5), ("matter", 2.0 / 3.0)):
        c = c_n(n)
        out[name] = 1.0 / (3 * n ** 2 * math.sqrt(c))
    # numerical profile from the standard background
    sig = lb.sigma_profile(BG, 1.0)
    out["profile"] = {a: float(sig[int(np.argmin(np.abs(BG["a"] - a)))]) for a in (1e-9, 1e-7, 1e-5, 9.1e-4, 3.4e-3, 1e-2, 0.1, 0.5)}
    # decay of Lambda when the noise is off: Lambda ~ 1/V
    V0 = BG["V"][-1]
    out["decay"] = {z: float(BG["V"][int(np.argmin(np.abs(BG["a"] - 1 / (1 + z))))] ** -1 * V0) for z in (0.25, 0.5, 1.0, 1.5)}
    # OU correlation between epochs
    du = lambda z: math.log(V0 / BG["V"][int(np.argmin(np.abs(BG["a"] - 1 / (1 + z))))])
    out["corr"] = {z: math.exp(-du(z) / 2) for z in (0.25, 0.5, 1.0, 1.5)}
    return out


def chunks_simple(alpha, ntot, seed, chunk=500_000):
    idxs = lb.late_index_sets(BG, A_S)
    k_s = idxs["k_s"]
    rng = np.random.default_rng(seed)
    gain = np.ones(idxs["nsteps"] + 1)
    for c in range(ntot // chunk):
        nst = 500
        st = np.tile(np.array([BG["t"][k_s], BG["chi"][k_s], *BG["M"][:, k_s], BG["V"][k_s], 0.0]), (nst, 1))
        st[:, 7] = np.sqrt(BG["V"][k_s]) * rng.standard_normal(nst)
        curve = np.zeros((chunk, NCUR), dtype=np.float32)
        today = np.zeros(chunk, dtype=np.float32)
        alive = np.zeros(chunk, dtype=np.float32)
        lb.late_curve_run(nst, chunk // nst, seed + 31 * c, alpha, BG["lna"][k_s], BG["dln"], idxs["nsteps"], st, NCUR, curve, today, alive, gain, 0.0, idxs['im0'], idxs['im1'], np.zeros((chunk, 2), dtype=np.float32))
        yield curve, today, alive


def score_hits(curve, today, alive):
    hit = (alive > 0) & (today > 0.65) & (today < 0.72)
    if not hit.any():
        return np.array([]), 0
    rc = curve[hit].astype(np.float64)
    res = []
    for s in range(0, len(rc), 4000):
        E, I = ld.curve_to_E_I(rc[s:s + 4000], AG)
        csn, cb = ld.chi2_from_E_I(E, I, AG)
        res.append(csn + cb - REF["chi"])
    return np.concatenate(res), int(hit.sum())


def run_simple(alpha, ntot, seed):
    dchi = []
    nhit = 0
    n = 0
    t0 = time.time()
    for curve, today, alive in chunks_simple(alpha, ntot, seed):
        d, h = score_hits(curve, today, alive)
        dchi.append(d)
        nhit += h
        n += len(today)
    dchi = np.concatenate(dchi) if dchi else np.array([])
    print(f"    simple alpha={alpha}: {n:.1e} histories, {nhit} hits, {time.time() - t0:.0f}s", flush=True)
    return dict(n=n, nhit=nhit, dchi=dchi.astype(np.float32))


def run_const(alpha, ntot, seed):
    dchi = []
    nhit = 0
    n = 0
    idxs = lb.late_index_sets(BG, A_S)
    k_s = idxs["k_s"]
    rng = np.random.default_rng(seed)
    gain = np.ones(idxs["nsteps"] + 1)
    chunk = 200_000
    for c in range(ntot // chunk):
        nst = 200
        st = np.tile(np.array([BG["t"][k_s], BG["chi"][k_s], *BG["M"][:, k_s], BG["V"][k_s], 0.0]), (nst, 1))
        st[:, 7] = np.sqrt(BG["V"][k_s]) * rng.standard_normal(nst)
        curve = np.zeros((chunk, NCUR), dtype=np.float32)
        today = np.zeros(chunk, dtype=np.float32)
        alive = np.zeros(chunk, dtype=np.float32)
        lb.late_curve_run(nst, chunk // nst, seed + 31 * c, alpha, BG["lna"][k_s], BG["dln"], idxs["nsteps"], st, NCUR, curve, today, alive, gain, LAM0_STD, idxs['im0'], idxs['im1'], np.zeros((chunk, 2), dtype=np.float32))
        d, h = score_hits(curve, today, alive)
        dchi.append(d)
        nhit += h
        n += chunk
    dchi = np.concatenate(dchi) if dchi else np.array([])
    return dict(n=n, nhit=nhit, dchi=dchi.astype(np.float32))


def run_zas(alpha_t, mu, ntot, seed):
    """ZAS Model 2 late part: sample Omega_hat on the 140-point late grid by Fourier features, Omega_de = tanh, rho = L rho_std."""
    rng = np.random.default_rng(seed)
    dw = 2 * math.pi / 80.0
    J = int(math.ceil(5.5 * math.sqrt(mu) / dw))
    om = (np.arange(J) + 0.5) * dw
    p = np.exp(-om ** 2 / (2 * mu)) / math.sqrt(2 * math.pi * mu)
    s = alpha_t * np.sqrt(2 * p * dw)
    lam = np.log(AG)
    B = np.concatenate([np.cos(np.outer(om, lam)), np.sin(np.outer(om, lam))], axis=0)
    sc = np.concatenate([s, s])
    rho_std = lb.OR / AG ** 4 + lb.OM / AG ** 3
    dchi = []
    nhit = 0
    n = 0
    chunk = 200_000
    for c in range(ntot // chunk):
        x = (rng.standard_normal((chunk, 2 * J)) * sc) @ B
        Om = np.tanh(x)
        hit = (Om[:, -1] > 0.65) & (Om[:, -1] < 0.72)
        n += chunk
        if hit.any():
            L = Om[hit] / (1 - Om[hit])
            rc = L * rho_std[None, :]
            nhit += int(hit.sum())
            for s0 in range(0, len(rc), 4000):
                E, I = ld.curve_to_E_I(rc[s0:s0 + 4000], AG)
                csn, cb = ld.chi2_from_E_I(E, I, AG)
                dchi.append(csn + cb - REF["chi"])
    dchi = np.concatenate(dchi) if dchi else np.array([])
    return dict(n=n, nhit=nhit, dchi=dchi.astype(np.float32))


def compute():
    res = {"A": part_a()}
    res["simple"] = {a: run_simple(a, int(3e7), seed=int(a * 1e4)) for a in (0.20, 0.25)}
    res["const"] = {a: run_const(a, int(4e6), seed=int(a * 1e5)) for a in (0.003, 0.01, 0.03, 0.1)}
    res["zas"] = {}
    for a, m in [(0.3, 3.0), (0.3, 1.0), (0.5, 3.0), (0.8824, 0.9804), (0.5, 10.0), (0.3, 10.0)]:
        res["zas"][(a, m)] = run_zas(a, m, int(3e7), seed=int(a * 1000 + m * 10))
        print(f"    zas ({a}, {m}): hits {res['zas'][(a, m)]['nhit']}", flush=True)
    return res


def summarise(d):
    n, h, x = d["n"], d["nhit"], d["dchi"]
    out = dict(n=n, today=h / n, hits=h)
    for thr in (4, 9, 25):
        out[f"d{thr}"] = (int((x < thr).sum()) / n, int((x < thr).sum()))
    out["median"] = float(np.median(x)) if len(x) else float("nan")
    out["min"] = float(x.min()) if len(x) else float("nan")
    return out


def analyse(res):
    A = res["A"]
    rep.section("A. Scale-free no-go [proved + computed]")
    rep("  Lambda/(3 H^2) = alpha N / (3 n^2 sqrt(c_n)) in an era a ~ t^n (V = c_n t^4, H = n/t); N is a unit OU process in u = ln V, rate 1/2.")
    rep(f"  amplitude per unit alpha: radiation (n = 1/2) {A['radiation']:.3f}, matter (n = 2/3) {A['matter']:.3f}  (the numerical profile of the standard background below agrees)")
    rep("  numerical sigma(a) per unit alpha: " + ", ".join(f"a = {a:.1e}: {v:.3f}" for a, v in A["profile"].items()))
    rep(f"  So the share of dark energy changes by a factor {A['matter'] / A['radiation']:.2f} between the radiation and the matter era and by nothing inside either.")
    rep("  Noise off => Lambda = alpha S/V falls as 1/V.  rho_L(z)/rho_L(0) = V(0)/V(z): " + ", ".join(f"z = {z}: {v:.1f}" for z, v in A["decay"].items()) + "  (steady would be 1).")
    rep("  OU correlation of Omega_L between today and redshift z, exp(-du/2): " + ", ".join(f"z = {z}: {v:.2f}" for z, v in A["corr"].items()) + "  (coherence about one Hubble time).")
    rep("  [proved] therefore: (i) no rule that uses only V can make the share small early and large late; (ii) a steady Lambda needs S to grow like V, i.e. a drift (a mean Lambda_0), which the zero-mean noise does not have.")

    rep.section("B. The corridor: what the data allow against what the model gives, at alpha = 0.2 (typical rms of Omega_L = sigma alpha)")
    sig = lambda a: 0.2 * float(A["profile"][a])
    rows = [("BBN (a = 3e-10 .. 3e-9)", 1e-9, "0.05 (2 sigma, instantaneous), 0.025 on the average of H/H_std"),
            ("CMB z = 1e5 .. 1100", 1e-5, "0.0087 (loose) / 0.0036 (tight), constant fraction, on the sound-horizon average"),
            ("z = 50 .. 9", 1e-2, "0.02"),
            ("today", 0.5, "Omega_L = 0.65 .. 0.72 and steady to 30 % over z < 1.5")]
    for nm, a, lim in rows:
        key = min(A["profile"], key=lambda k: abs(math.log(k / a)))
        rep(f"  {nm:26s}: model rms {sig(key):.2f}; limit {lim}")
    rep("  So the model's own amplitude is 10 to 100 times the allowed fraction at the BBN and CMB epochs, and about equal to it today.")

    rep.section("C. Late-universe DATA test (SN + BAO shape), histories with Omega_L today in 0.65-0.72")
    rep(f"  reference: best flat LCDM on the same data has Omega_m = {REF['om']:.3f}, chi^2 = {REF['chi']:.1f} ({REF['chi_sn']:.1f} SN [{len(ld.SN_Z)} SNe, diagonal], {REF['chi_bao']:.1f} BAO [13 numbers]).")
    rep("  For orientation: the best CPL (w0, wa) on the same data gains Delta chi^2 = -8.4 (two more parameters).")
    rep("  Simple model (E182), fresh states at a = 0.01:")
    rep(f"    {'alpha':>6s} {'histories':>10s} {'P(today)':>10s} {'hits':>7s} {'median dchi2':>13s} {'min':>8s} {'P(dchi2<4)':>14s} {'<9':>12s} {'<25':>12s}")
    simple = {}
    for a, d in res["simple"].items():
        s = summarise(d)
        simple[a] = s
        rep(f"    {a:6.2f} {s['n']:10.1e} {s['today']:10.2e} {s['hits']:7d} {s['median']:13.0f} {s['min']:8.1f} {s['d4'][0]:10.1e}({s['d4'][1]:d}) {s['d9'][0]:9.1e}({s['d9'][1]:d}) {s['d25'][0]:9.1e}({s['d25'][1]:d})")
    rep("  ZAS Model 2 process (late part only; early part in r256):")
    rep(f"    {'alpha_t':>8s} {'mu':>7s} {'histories':>10s} {'P(today)':>10s} {'hits':>7s} {'median dchi2':>13s} {'P(dchi2<4)':>14s} {'<9':>12s}")
    zas = {}
    for (a, m), d in res["zas"].items():
        s = summarise(d)
        zas[(a, m)] = s
        rep(f"    {a:8.4f} {m:7.3f} {s['n']:10.1e} {s['today']:10.2e} {s['hits']:7d} {s['median']:13.0f} {s['d4'][0]:10.1e}({s['d4'][1]:d}) {s['d9'][0]:9.1e}({s['d9'][1]:d})")
    rep("  Constant Lambda_0 + noise (Lambda_0 chosen for Omega_L = 0.685 without noise):")
    rep(f"    {'alpha':>6s} {'histories':>10s} {'P(today)':>10s} {'P(dchi2<4)':>14s}")
    const = {}
    for a, d in res["const"].items():
        s = summarise(d)
        const[a] = s
        rep(f"    {a:6.3f} {s['n']:10.1e} {s['today']:10.2e} {s['d4'][0]:10.1e}({s['d4'][1]:d})")
    return simple, zas, const


def make_figure(res, simple, zas, const):
    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.3))
    A = res["A"]
    a_ = np.array(sorted(A["profile"]))
    ax[0].loglog(a_, [0.2 * A["profile"][k] for k in a_], color=S2, marker="o", label="model rms of Omega_L (alpha = 0.2)")
    ax[0].plot([1e-9, 3e-9], [0.05, 0.05], color=S1, lw=4, label="BBN limit 0.05")
    ax[0].plot([1e-5, 9.1e-4], [0.0087, 0.0087], color=S3, lw=4, label="CMB limit 0.0087")
    ax[0].plot([0.01, 0.1], [0.02, 0.02], color=INK_2, lw=4, label="z < 50 limit 0.02")
    ax[0].set_xlabel("scale factor a")
    ax[0].set_ylabel("share of the background")
    ax[0].set_title("Model amplitude against the allowed corridor")
    ax[0].legend(fontsize=7)
    for a, d in res["simple"].items():
        x = np.sort(d["dchi"])
        if len(x):
            ax[1].semilogx(np.maximum(x, 0.1), np.arange(1, len(x) + 1) / len(x), label=f"simple model, alpha = {a}")
    ax[1].axvline(4, color=MUTED, ls="--")
    ax[1].set_xlabel("Delta chi^2 against best flat LCDM (SN + BAO)")
    ax[1].set_ylabel("cumulative fraction of the histories with Omega_L today 0.65-0.72")
    ax[1].set_title("Late-universe data test")
    ax[1].legend(fontsize=8)
    save_fig(fig, NAME, "overview")
    plt.close(fig)


def main():
    if REPLOT and os.path.exists(CACHE):
        res = np.load(CACHE, allow_pickle=True)["res"].item()
    else:
        res = compute()
        os.makedirs(RESULTS, exist_ok=True)
        np.savez(CACHE, res=np.array(res, dtype=object))
    simple, zas, const = analyse(res)
    make_figure(res, simple, zas, const)
    rep.save()


if __name__ == "__main__":
    main()
