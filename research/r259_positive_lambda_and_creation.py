"""
r259 - Shivam's three dark-energy ideas for version B, tested with the r255 / r258 machinery.   (E253)

  1. 'Keep the sqrt(N) fluctuation positive'.  Two ways:
       (a) Lambda = alpha / sqrt(V) (the size of the fluctuation, always positive, no noise at all),
       (b) Lambda = alpha |S| / V (the noise is kept, only its sign is removed; run through the r257 machinery with the rectified kernel,
           flag --mc).
  2. 'A tiny steady creation of new grains / matter in the voids'.  Constant creation rate Gamma per volume of cold matter with its
     adiabatic creation pressure: d(rho)/dt = Gamma - 3 H rho, H^2 = rho + radiation (units 8 pi G / 3 = 1, H0 = 1).  Fit to Pantheon+ and DESI DR2 BAO
     (same data test as r258, best flat LCDM chi^2 = 711.2 as the reference) and look at the early universe.
  3. 'Residual stress of a random packing with p = -rho'.  Pure algebra (printed, no simulation).

Standalone: python3 r259_positive_lambda_and_creation.py [--mc]
"""
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lam_bench as lb  # noqa: E402
import late_data as ld  # noqa: E402
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r259_positive_lambda_and_creation"
rep = Report(NAME)
OM, OR = lb.OM, lb.OR


# ---------------------------------------------------------------- part 1a: Lambda = alpha / sqrt(V), full feedback
def run_sqrtV(alpha, lna0=math.log(1e-13), per_efold=108):
    """Deterministic history with Lambda = alpha / sqrt(V) (V = 4-volume of the causal past), feedback through H^2 = H_std^2 + Lambda/3.
    Started at a = 1e-13 so that the memory of the starting V is gone by BBN (a = 3e-10 is 8 e-folds later).  Returns lna, a, Omega_L(a)."""
    bg = lb.std_background(per_efold, lna0)
    dln = bg["dln"]
    lna = bg["lna"]
    n = len(lna)
    t, chi = bg["t"][0], bg["chi"][0]
    M = [bg["M"][k, 0] for k in range(4)]
    V = bg["V"][0]
    om = np.zeros(n)
    dead = False
    for i in range(n):
        a = math.exp(lna[i])
        Hs2 = OR / a ** 4 + OM / a ** 3
        lam = alpha / math.sqrt(V)
        H2 = Hs2 + lam / 3
        om[i] = (lam / 3) / H2
        if i == n - 1:
            break
        dt = dln / math.sqrt(H2)
        t += dt
        chi_new = chi + dt / a
        a3dt = a ** 3 * dt
        cm = 0.5 * (chi + chi_new)
        for k in range(4):
            M[k] += a3dt * cm ** k
        chi = chi_new
        V = (4 * math.pi / 3) * (chi ** 3 * M[0] - 3 * chi ** 2 * M[1] + 3 * chi * M[2] - M[3])
    return lna, np.exp(lna), om


def part1a():
    rep.section("1a. Keep the fluctuation positive: Lambda = alpha / sqrt(V) (always > 0; no noise) [computed, deterministic, full feedback]")
    rep("  Share of dark energy Omega_L = (Lambda/3)/H^2 at nucleosynthesis (a = 1e-9), recombination (a = 9.1e-4... 1e-3), a = 0.01 and today, against alpha.")
    rep(f"  {'alpha':>8s} {'Om(a=1e-9)':>11s} {'Om(a=1e-5)':>11s} {'Om(a=1e-3)':>11s} {'Om(a=0.01)':>11s} {'Om(today)':>11s}")
    out = {}
    for al in (0.0005, 0.002, 0.005, 0.02, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7):
        lna, a, om = run_sqrtV(al)
        g = lambda x: om[int(np.argmin(np.abs(lna - math.log(x))))]
        out[al] = (g(1e-9), g(1e-5), g(1e-3), g(0.01), om[-1])
        rep(f"  {al:8.4f} {out[al][0]:11.4f} {out[al][1]:11.4f} {out[al][2]:11.4f} {out[al][3]:11.4f} {out[al][4]:11.4f}")
    # alpha that gives Omega_L today = 0.685
    lo, hi = 0.01, 5.0
    for _ in range(40):
        mid = math.sqrt(lo * hi)
        om_t = run_sqrtV(mid)[2][-1]
        lo, hi = (mid, hi) if om_t < 0.685 else (lo, mid)
    a_star = math.sqrt(lo * hi)
    lna, a, om = run_sqrtV(a_star)
    g = lambda x: om[int(np.argmin(np.abs(lna - math.log(x))))]
    rep(f"  alpha that gives Omega_L(today) = 0.685: alpha = {a_star:.3f}; there Omega_L = {g(1e-9):.3f} at nucleosynthesis, {g(1e-5):.3f} at a = 1e-5, {g(1e-3):.3f} at a = 1e-3, {g(0.01):.3f} at a = 0.01.")
    rep("  Allowed (E250): |Omega| < 0.05 at BBN (0.025 on the average of H/H_std); < 0.0087 / 0.0036 at the CMB epoch (Planck early-dark-energy limits); < 0.02 for z < 50.")
    rep(f"  => the allowed amplitude is {g(1e-9) / 0.025:.0f} to {g(1e-5) / 0.0036:.0f} times smaller than the one needed today; positivity does not help because the early bound is on |Omega|, not on its sign.")
    return a_star, (lna, om)


# ---------------------------------------------------------------- part 2: steady creation of matter
def ccdm_curve(om_i, gam, a_grid, prop=False):
    """Matter with constant creation rate: dx/dN = Gamma / H - 3 x, H^2 = x + OR/a^4 (units H0 = 1 only after normalisation by the caller).
    Integrated on the fine ln a grid from a = 1e-3 where x = om_i / a^3 (created matter negligible), returns x on a_grid."""
    lna_f = np.linspace(math.log(1e-3), 0.0, 2600)
    dn = lna_f[1] - lna_f[0]
    x = om_i / math.exp(lna_f[0]) ** 3
    xs = np.zeros_like(lna_f)

    def f(n, xv):
        a = math.exp(n)
        if prop:   # creation rate proportional to H: Gamma = gam * H  (so Gamma/H = gam, the LCDM equation)
            return gam - 3 * xv
        return gam / math.sqrt(max(xv, 1e-30) + OR / a ** 4) - 3 * xv

    for k, n in enumerate(lna_f):
        xs[k] = x
        k1 = f(n, x)
        k2 = f(n + dn / 2, x + dn * k1 / 2)
        k3 = f(n + dn / 2, x + dn * k2 / 2)
        k4 = f(n + dn, x + dn * k3)
        x = x + dn * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return np.interp(np.log(a_grid), lna_f, xs), (lna_f, xs)


def part2(a_grid, ref):
    rep.section("2. Steady creation of matter in the voids: constant rate Gamma per volume, adiabatic creation pressure [computed]")
    rep("  Model: d(rho)/dt = Gamma - 3 H rho, H^2 = rho + radiation.  Gamma = 0 is dust.  Late-time attractor: de Sitter with Gamma = 3 H_s rho_s = 3 rho_s^(3/2).")
    rep("  Exact statement [proved]: a creation rate that follows the expansion, Gamma = 3 beta H rho_c, gives dx/dN = -3x + 3 beta = exactly the LCDM equation, so it is LCDM with Omega_L = beta.")
    rep("  A *constant* Gamma (uniform in space and time) is not that: its source Gamma/H is smaller in the past (H(z = 1) is 1.8 times larger than today).")
    # validation: creation proportional to H must reproduce LCDM
    rc = np.array([ccdm_curve(0.307, 3 * 0.693, a_grid, prop=True)[0] - OM / a_grid ** 3])
    rep(f"  Check (creation proportional to H with Gamma/H = 3 x 0.693, Omega_i = 0.307): Delta chi^2 against the best flat LCDM = {ld.score_curves(rc, a_grid, ref['chi'])[0]:+.2f} (LCDM-like, as proved above).")
    oms = np.linspace(0.18, 0.36, 19)
    gams = np.linspace(0.0, 3.2, 33)
    best = (1e9, None)
    chi = np.zeros((len(oms), len(gams)))
    for i, om_i in enumerate(oms):
        rc = []
        for g in gams:
            x, _ = ccdm_curve(om_i, g, a_grid)
            rc.append(x - OM / a_grid ** 3)
        # score_curves normalises E to 1 at a = 1 (so H0 free); drop non-finite rows
        rc = np.array(rc)
        d = ld.score_curves(rc, a_grid, ref["chi"])
        chi[i] = d
        k = int(np.argmin(d))
        if d[k] < best[0]:
            best = (d[k], (om_i, gams[k]))
    # refine around the coarse optimum
    o0, g0 = best[1]
    oms2 = np.linspace(o0 - 0.02, o0 + 0.02, 21)
    gams2 = np.linspace(max(g0 - 0.3, 0.0), g0 + 0.3, 31)
    for om_i in oms2:
        rc = np.array([ccdm_curve(om_i, g, a_grid)[0] - OM / a_grid ** 3 for g in gams2])
        d = ld.score_curves(rc, a_grid, ref["chi"])
        k = int(np.argmin(d))
        if d[k] < best[0]:
            best = (d[k], (om_i, gams2[k]))
    rep(f"  Best fit over (initial matter parameter, Gamma), coarse grid then refined: Delta chi^2 = {best[0]:+.1f} against the best flat LCDM, at Omega_i = {best[1][0]:.3f}, Gamma = {best[1][1]:.2f} (units H0 = 1, 8 pi G/3 = 1; two parameters against LCDM's one).")
    rep(f"  Best Gamma = 0 (pure dust, no creation, any Omega_i): Delta chi^2 = {chi[:, 0].min():+.1f}.")
    om_b, g_b = best[1]
    x, (lf, xs) = ccdm_curve(om_b, g_b, a_grid)
    # share of the created component today and the early universe
    rep(f"  Today: rho/rho_c0 = {xs[-1]:.3f} (normalised H0 differs from the unit used here by sqrt({xs[-1] + OR:.3f})); creation term Gamma/(3 H rho) = {g_b / (3 * math.sqrt(xs[-1] + OR) * xs[-1]):.3f} of the matter loss rate today.")
    # early universe: effect of Gamma on H at BBN and recombination
    for a_t in (1e-9, 1e-3):
        rep(f"  At a = {a_t:g}: Gamma / (3 H rho_tot) = {g_b / (3 * (OR / a_t ** 4 + om_b / a_t ** 3) ** 1.5):.1e}  (fraction by which creation changes H per e-fold: nothing to see).")
    rep("  [proved] Size of the creation rate: at the de Sitter attractor Gamma = 3 H_s rho_s, i.e. the energy created per Hubble time per volume is about the dark-energy density itself, 10^-122 of the Planck density. The number is an INPUT, exactly as Lambda_0.")
    rep("  In version B the sprinkling already creates grains at the rate that keeps their density at 1 per Planck 4-volume (3 H n_grain per volume in an expanding universe). That mean creation gives NO push (it cancels in the mean of Lambda);")
    rep("  only its sqrt(N) fluctuation does (everpresent Lambda). A further, extra creation of 10^-122 of that rate would have to be put in by hand.")
    return best, chi, oms, gams


# ---------------------------------------------------------------- part 3: algebra
def part3():
    rep.section("3. Residual stress of a random packing and the sign p = -rho [algebra, no simulation]")
    rep("  A medium whose energy density rho does not change when its volume changes obeys dE = -p dV with E = rho V, so p = -rho exactly. Negative pressure alone is not enough:")
    rep("   - a stretched elastic solid / network of tension tau has p = -tau and rho = tau x (length per volume) that depends on the stretch: w = -1/3 (string network), -2/3 (membrane network); w = -1 only if rho is independent of V;")
    rep("   - a random packing frozen in a rest frame (version A, a spatial substrate) has its own preferred frame and an anisotropic residual stress in general; its trace is not tied to rho, so w = -1 is a tuning there;")
    rep("   - in version B (a Poisson sprinkling in spacetime) the distribution is Lorentz invariant (Bombelli, Henson, Sorkin 2009 [established]); any mean energy-momentum tensor then has to be proportional to g_mu_nu, i.e. rho_vac with p = -rho_vac exactly. So B gives w = -1 by symmetry, not by tuning [proved given Lorentz invariance of the mean].")
    rep("   - The size of rho_vac is NOT fixed by this: a random packing's residual stress is of Planck size (10^123 too large). Cancelling it needs a self-tuning vacuum (E200), which leaves a dust-like remainder, or B's own sqrt(N) mechanism where the mean cancels and only the fluctuation (1/sqrt(V)) is left.")


# ---------------------------------------------------------------- optional MC for part 1b
def part1b_mc():
    import importlib
    import types

    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lam_bench.py")).read()
    n_before = src.count("alpha * S / V + lam0")
    src2 = src.replace("alpha * S / V + lam0", "alpha * abs(S) / V + lam0")
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lam_bench_abs.py")
    open(path, "w").write(src2)
    rep.section("1b. Keep the noise, remove its sign: Lambda = alpha |S| / V (Monte Carlo through the r257 machinery) [computed]")
    rep(f"  lam_bench_abs.py = lam_bench.py with Lambda = alpha |S| / V ({n_before} places replaced).")
    lab = importlib.import_module("lam_bench_abs")
    r7 = importlib.import_module("r257_lambda_variants")
    r7.lb = lab
    v = dict(key="abs", desc="Lambda = alpha |S| / V (positive noise)", gain=("one",), lam0=0.0, notch=None, alphas=(0.03, 0.06, 0.1, 0.15, 0.25))
    res = r7.run_variant(v)
    rep(f"  {'alpha':>6s} {'P(alive,windows)':>17s} {'L1':>9s} {'L1b':>9s} {'L2':>9s} | {'today':>9s} {'+30%':>9s} {'+z<50':>9s} {'all30':>9s} {'dchi<4':>9s} {'dchi<9':>9s} | {'joint L1 (30%)':>14s}")
    best = (0.0, None)
    for a, run in res["runs"].items():
        c = run["late"]
        if c is None:
            rep(f"  {a:6.3f} {run['smask'].sum() / run['done']:17.2e}  no history of {run['done']:.0e} passes both early windows (L1 < {3.0 / run['done']:.1e}); late part not run")
            continue
        n = c["n"]
        L = [r7.level_prob(run, nm) for nm in lab.LEVELS]
        pal = run["smask"].sum() / run["done"]
        jl1 = L[0] * c["all"] / n
        rep(f"  {a:6.3f} {pal:17.2e} {L[0]:9.1e} {L[1]:9.1e} {L[2]:9.1e} | {c['today'] / n:9.1e} {c['sh30'] / n:9.1e} {c['ede3'] / n:9.1e} {c['all'] / n:9.1e} {c['d4'] / n:9.1e} {c['d9'] / n:9.1e} | {jl1:14.1e}")
        best = max(best, (jl1, a))
    rep(f"  Best joint (early L1 x late 30 % + z<50): {best[0]:.1e} at alpha = {best[1]} (E250: signed noise 2.5e-10 at alpha = 0.18).")
    rep("  Why the sign matters: the early tests average H over the nucleosynthesis and sound-horizon windows. Signed noise flickers around zero and the average cancels; positive-only noise cannot cancel, so it must be small the whole time.")
    return res, r7


def main():
    style(plt)
    a_star, (lna, om) = part1a()
    BG = lb.std_background()
    AG = np.exp(BG["lna"][-140:])
    ref = ld.lcdm_reference(AG)
    best, chi, oms, gams = part2(AG, ref)
    part3()
    mc = None
    if "--mc" in sys.argv:
        mc = part1b_mc()
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    for al in (0.005, 0.1, a_star):
        l, a, o = run_sqrtV(al)
        ax[0].semilogx(a, o, label=f"alpha = {al:.3g}")
    ax[0].axhline(0.0036, color=MUTED, ls="--")
    ax[0].set_ylim(-0.02, 1.0)
    ax[0].set_xlabel("scale factor a")
    ax[0].set_ylabel("dark-energy share Omega_L")
    ax[0].set_title("Lambda = alpha / sqrt(V): the share is flat in each era")
    ax[0].legend(fontsize=8)
    im = ax[1].imshow(np.clip(chi, -10, 60), aspect="auto", origin="lower", extent=[gams[0], gams[-1], oms[0], oms[-1]], cmap="viridis_r")
    ax[1].set_xlabel("creation rate Gamma")
    ax[1].set_ylabel("initial matter parameter")
    ax[1].set_title("Constant matter creation: Delta chi^2 vs best LCDM")
    fig.colorbar(im, ax=ax[1])
    save_fig(fig, NAME, "overview")
    plt.close(fig)
    rep.save()


if __name__ == "__main__":
    main()
