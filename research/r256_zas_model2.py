"""
r256 - Zwane, Afshordi and Sorkin's "Model 2" of everpresent Lambda against the real early and late limits.  (E251)

Model 2 (arXiv:1703.06265, eqs 2.9-2.10, as reported by Das et al. arXiv:2307.13743 eqs 5-6): a Gaussian random process in lambda = ln a,
    <Omega_hat(l1) Omega_hat(l2)> = alpha_t^2 exp(-mu (l1 - l2)^2 / 2),      Omega_de(lambda) = tanh Omega_hat(lambda),
the dark-energy share of the total.  It is a phenomenological stand-in for the causal-set Lambda (it is not derived from the causal-set
dynamics): a smooth, stationary-in-ln a random process with coherence length 1/sqrt(mu) e-folds, squashed by tanh so that |Omega_de| < 1.
Their best fit to Planck + SNe + BAO is alpha_t = 0.8824, mu = 0.9804 for one particular random seed; the seed is part of the fit, so the
probability of such a seed is the prior cost of the model and was not reported.  This script measures it.

Method.  The process is represented by random Fourier features (period 80 in ln a, frequencies out to 5.5 sqrt(mu); the kernel is
reproduced to 1e-3).  A history passes if it meets the same tests as r255:
   early  : BBN (L1 averaged |<H/H_std> - 1| < 0.025; L2 two epochs |Omega| < 0.05 at T = 0.8 and 0.07 MeV; L3 |Omega| < 0.05 everywhere in the window)
            CMB (L1 loose |sound-horizon-weighted (H_std/H - 1)| < 0.0043; L2 tight < 0.0018; L3 |Omega| < 0.05 everywhere in the window)
   late   : Omega_de(today) in 0.65-0.72, rho_de(z)/rho_de(0) within 30 % of 1 at z = 0.25, 0.5, 1, 1.5, and < 2 % mean |Omega_de| over z = 49-9.
   The share Omega_de = rho_de / rho_total, so rho_de = [Omega_de / (1 - Omega_de)] (rho_m + rho_r): no feedback is needed (the model is
   defined by Omega_de itself, as in the paper, which feeds it to CAMB as a fluid).
Probabilities as small as 1e-12 are estimated by subset simulation (nested thresholds on the largest normalised violation, preconditioned
Crank-Nicolson moves in the Gaussian coefficient space, p0 = 0.1, 20000 samples per level, 3 independent runs, median reported).  The method is
checked against brute-force Monte Carlo where the probability is large enough.
Limitation: same as r255 (background-level early tests; the 30 % steadiness rule; the published constant-fraction limits for the CMB).
`--replot` rebuilds the text and figure from the cache.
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

NAME = "r256_zas_model2"
CACHE = os.path.join(RESULTS, NAME + "_data.npz")
REPLOT = "--replot" in sys.argv
rep = Report(NAME)
OM, OR = lb.OM, lb.OR
DL = 0.05                                    # grid spacing in ln a inside the windows
PERIOD = 80.0


def build_grid():
    wins = {"bbn": (math.log(lb.A_FO), math.log(lb.A_DN)), "cmb": (math.log(1e-5), math.log(lb.A_REC)), "mat": (math.log(0.02), math.log(0.1))}
    pts, idx = [], {}
    for nm, (a, b) in wins.items():
        n = int(round((b - a) / DL)) + 1
        g = np.linspace(a, b, n)
        idx[nm] = (len(pts), len(pts) + n - 1)
        pts.extend(g.tolist())
    lz = [0.0] + [-math.log(1 + z) for z in lb.Z_SHAPE]
    idx["z"] = (len(pts), len(pts) + len(lz) - 1)
    pts.extend(lz)
    lam = np.array(pts)
    a = np.exp(lam)
    H = np.sqrt(OR / a ** 4 + OM / a ** 3)
    c = idx["cmb"]
    R = 705.0 * a[c[0]:c[1] + 1]
    w = 1.0 / (np.sqrt(3 * (1 + R)) * a[c[0]:c[1] + 1] * H[c[0]:c[1] + 1])
    w = w * DL
    w[0] *= 0.5
    w[-1] *= 0.5
    rho_std = OR / a ** 4 + OM / a ** 3
    return dict(lam=lam, idx=idx, w=w, rho_std=rho_std)


GRID = build_grid()


def make_process(alpha_t, mu):
    dw = 2 * math.pi / PERIOD
    J = int(math.ceil(5.5 * math.sqrt(mu) / dw))
    om = (np.arange(J) + 0.5) * dw
    p = np.exp(-om ** 2 / (2 * mu)) / math.sqrt(2 * math.pi * mu)
    s = alpha_t * np.sqrt(2 * p * dw)
    B = np.concatenate([np.cos(np.outer(om, GRID["lam"])), np.sin(np.outer(om, GRID["lam"]))], axis=0)
    scale = np.concatenate([s, s])
    return dict(D=2 * J, B=B, scale=scale, om=om, s=s)


def kernel_check(proc, alpha_t, mu):
    out = []
    for d in (0.0, 1.0, 3.0):
        k = float(np.sum(proc["s"] ** 2 * np.cos(proc["om"] * d)))
        out.append((d, k, alpha_t ** 2 * math.exp(-mu * d * d / 2)))
    return out


def violations(x):
    """x: (N, G) values of Omega_hat on the grid.  Returns dict of normalised violations (pass iff < 1)."""
    ix = GRID["idx"]
    Om = np.tanh(x)
    b0, b1 = ix["bbn"]
    c0, c1 = ix["cmb"]
    m0, m1 = ix["mat"]
    z0, z1 = ix["z"]
    v = {}
    Ob = Om[:, b0:b1 + 1]
    Sb = 1.0 / np.sqrt(1.0 - Ob)
    v["bbn_avg"] = np.abs(Sb.mean(axis=1) - 1.0) / 0.025
    v["bbn_strict"] = np.maximum(np.abs(Ob[:, 0]), np.abs(Ob[:, -1])) / 0.05
    v["bbn_sup"] = np.abs(Ob).max(axis=1) / 0.05
    Oc = Om[:, c0:c1 + 1]
    y = (GRID["w"] * (np.sqrt(1.0 - Oc) - 1.0)).sum(axis=1) / GRID["w"].sum()
    v["cmb_loose"] = np.abs(y) / 0.00435
    v["cmb_tight"] = np.abs(y) / 0.0018
    v["cmb_sup"] = np.abs(Oc).max(axis=1) / 0.05
    Oz = Om[:, z0:z1 + 1]                      # columns: today, z = .25, .5, 1, 1.5, 2
    v["today"] = np.abs(Oz[:, 0] - 0.685) / 0.035
    L = Oz / (1.0 - Oz)
    rho = L * GRID["rho_std"][z0:z1 + 1][None, :]
    ratio = rho[:, 1:5] / rho[:, 0:1]
    v["shape30"] = np.abs(ratio - 1.0).max(axis=1) / 0.3
    v["shape50"] = np.abs(ratio - 1.0).max(axis=1) / 0.5
    v["ede3"] = np.abs(Om[:, m0:m1 + 1].mean(axis=1)) / lb.LIMITS["late_early_de"]
    return v


SETS = {
    "early L1": ["bbn_avg", "cmb_loose"],
    "early L2": ["bbn_strict", "cmb_tight"],
    "early L3": ["bbn_sup", "cmb_sup"],
    "late (today, 30 %, z<50)": ["today", "shape30", "ede3"],
    "late (today, 50 %, z<50)": ["today", "shape50", "ede3"],
    "late (today only)": ["today"],
    "joint L1": ["bbn_avg", "cmb_loose", "today", "shape30", "ede3"],
    "joint L2": ["bbn_strict", "cmb_tight", "today", "shape30", "ede3"],
    "joint L3": ["bbn_sup", "cmb_sup", "today", "shape30", "ede3"],
}


def make_g(proc, keys):
    B, sc = proc["B"], proc["scale"]

    def g(z):
        x = (z * sc) @ B
        v = violations(x)
        return np.max(np.stack([v[k] for k in keys], axis=0), axis=0) - 1.0
    return g


def subset_sim(g, D, rng, N=20000, p0=0.1, maxlev=16):
    z = rng.standard_normal((N, D))
    gv = g(z)
    logp = 0.0
    beta = 0.5
    for lev in range(maxlev):
        frac = float(np.mean(gv <= 0))
        if frac >= p0 or lev == maxlev - 1:
            return math.exp(logp) * frac, lev + 1
        c = float(np.quantile(gv, p0))
        sel = gv <= c
        seeds, gs = z[sel], gv[sel]
        ns = len(seeds)
        logp += math.log(ns / N)
        nsteps = int(math.ceil(N / ns))
        zs, gl = [seeds], [gs]
        cur, curg = seeds.copy(), gs.copy()
        accs = []
        for st in range(nsteps - 1):
            prop = math.sqrt(1 - beta ** 2) * cur + beta * rng.standard_normal(cur.shape)
            gp = g(prop)
            ok = gp <= c
            cur = np.where(ok[:, None], prop, cur)
            curg = np.where(ok, gp, curg)
            accs.append(ok.mean())
            zs.append(cur.copy())
            gl.append(curg.copy())
        acc = float(np.mean(accs)) if accs else 0.3
        if acc < 0.15:
            beta = max(beta * 0.6, 0.05)
        elif acc > 0.6:
            beta = min(beta * 1.3, 0.9)
        z = np.concatenate(zs)[:N]
        gv = np.concatenate(gl)[:N]
    return math.exp(logp) * float(np.mean(gv <= 0)), maxlev


def prob(proc, keys, seed, nrep=3, N=20000):
    g = make_g(proc, keys)
    vals = []
    for r in range(nrep):
        rng = np.random.default_rng(seed + 97 * r)
        p, nl = subset_sim(g, proc["D"], rng, N=N)
        vals.append(p)
    return float(np.median(vals)), float(np.min(vals)), float(np.max(vals))


def brute(proc, keys, n, seed):
    g = make_g(proc, keys)
    rng = np.random.default_rng(seed)
    hit = 0
    tot = 0
    while tot < n:
        m = min(100000, n - tot)
        hit += int(np.sum(g(rng.standard_normal((m, proc["D"]))) <= 0))
        tot += m
    return hit / tot, hit


GRID_PAR = [(a, m) for a in (0.3, 0.5, 0.8824, 1.5) for m in (0.05, 0.2, 0.9804, 3.0)] + [(a, m) for a in (0.15, 0.2, 0.3, 0.4) for m in (10.0, 30.0, 100.0)] + [(0.2, 3.0), (0.15, 3.0), (0.4, 3.0)]


def compute():
    res = {}
    if os.path.exists(CACHE):
        res = np.load(CACHE, allow_pickle=True)["res"].item()
    t0 = time.time()
    proc = make_process(0.8824, 0.9804)
    res["kernel"] = kernel_check(proc, 0.8824, 0.9804)
    if "check" not in res:
        chk = []
        for (a, m, key) in [(0.5, 0.9804, "early L1"), (0.8824, 0.9804, "late (today only)"), (0.5, 0.2, "late (today only)")]:
            pr = make_process(a, m)
            ps, _, _ = prob(pr, SETS[key], seed=11, nrep=3)
            pb, hb = brute(pr, SETS[key], 4_000_000, seed=5)
            chk.append((a, m, key, ps, pb, hb))
            print("  check", a, m, key, f"subset {ps:.2e} brute {pb:.2e} ({hb})", flush=True)
        res["check"] = chk
    tab = res.get("tab", {})
    for (a, m) in GRID_PAR:
        if (a, m) in tab:
            continue
        pr = make_process(a, m)
        row = {}
        for key in SETS:
            row[key] = prob(pr, SETS[key], seed=int(1000 * a + 10 * m) % 2 ** 31, nrep=3)
        tab[(a, m)] = row
        print(f"  alpha_t={a} mu={m}: " + ", ".join(f"{k}={v[0]:.1e}" for k, v in row.items()) + f"   [{time.time() - t0:.0f}s]", flush=True)
    res["tab"] = tab
    return res


def analyse(res):
    rep.section("A. Model and checks")
    rep("  Omega_de(lambda) = tanh Omega_hat(lambda), <Omega_hat Omega_hat'> = alpha_t^2 exp(-mu d^2/2) (ZAS 2018 Model 2; best fit alpha_t = 0.8824, mu = 0.9804 for one seed).")
    rep("  Fourier-feature kernel check at (0.8824, 0.9804), d = 0, 1, 3: " + ", ".join(f"{k:.4f} vs {e:.4f}" for d, k, e in res["kernel"]))
    rep("  Subset simulation against brute-force Monte Carlo (4e6 draws):")
    for a, m, key, ps, pb, hb in res["check"]:
        rep(f"    alpha_t = {a}, mu = {m}, {key}: subset {ps:.2e}, brute force {pb:.2e} ({hb} hits)")
    keys = list(SETS)
    rep.section("B. Probability that a random history of the process passes (median of 3 subset-simulation runs; spread in brackets is min-max)")
    rep(f"  {'alpha_t':>8s} {'mu':>6s} " + " ".join(f"{k.replace('late ', 'L ').replace('early ', 'E '):>14s}" for k in keys))
    for (a, m), row in res["tab"].items():
        rep(f"  {a:8.4f} {m:6.3f} " + " ".join(f"{row[k][0]:14.1e}" for k in keys))
    rep("")
    rep("  Spread check (max/min over the 3 runs, joint L1): " + ", ".join(f"({a},{m}): {row['joint L1'][2] / max(row['joint L1'][1], 1e-300):.1f}x" for (a, m), row in list(res["tab"].items())[:6]))
    rep.section("C. Best case over the scanned (alpha_t, mu), and K against LCDM with a flat Omega_de prior (0.07)")
    for k in ("joint L1", "joint L2", "joint L3"):
        best = max(res["tab"].items(), key=lambda kv: kv[1][k][0])
        (a, m), row = best
        p = row[k][0]
        rep(f"  {k}: best P = {p:.1e} at alpha_t = {a}, mu = {m};  ln K = {math.log(max(p, 1e-300) / 0.07):.1f}")
    zas = res["tab"][(0.8824, 0.9804)]
    rep(f"  At ZAS's own best-fit parameters (0.8824, 0.9804): early L1 {zas['early L1'][0]:.1e}, early L2 {zas['early L2'][0]:.1e}, early L3 {zas['early L3'][0]:.1e}, late {zas['late (today, 30 %, z<50)'][0]:.1e}, joint L1 {zas['joint L1'][0]:.1e}")
    rep("  (K is relative to a model that passes everything by construction and only has to land Omega_de in a 0.07-wide window; see E254 for what prior that is.)")
    return res


def make_figure(res):
    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.3))
    als = sorted({a for (a, _) in res["tab"]})
    cols = [S1, S2, S3, INK_2, MUTED, S1, S2, S3]
    for a, c in zip(als, cols):
        mus = sorted(m for (aa, m) in res["tab"] if aa == a)
        ax[0].loglog(mus, [max(res["tab"][(a, m)]["joint L1"][0], 1e-30) for m in mus], marker="o", color=c, label=f"alpha_t = {a}")
        ax[1].loglog(mus, [max(res["tab"][(a, m)]["early L1"][0], 1e-30) for m in mus], marker="o", color=c, label=f"alpha_t = {a}")
    ax[0].set_title("Joint probability, L1 early limits + late tests")
    ax[1].set_title("Early universe only (L1)")
    for x in ax:
        x.set_xlabel("mu (coherence 1/sqrt(mu) e-folds)")
        x.set_ylabel("probability that a history passes")
        x.legend(fontsize=8)
    ax[0].set_ylim(1e-18, 1)
    ax[1].set_ylim(1e-18, 1)
    save_fig(fig, NAME, "overview")
    plt.close(fig)


def main():
    if REPLOT and os.path.exists(CACHE):
        res = np.load(CACHE, allow_pickle=True)["res"].item()
    else:
        res = compute()
        os.makedirs(RESULTS, exist_ok=True)
        np.savez(CACHE, res=np.array(res, dtype=object))
    analyse(res)
    make_figure(res)
    rep.save()


if __name__ == "__main__":
    main()
