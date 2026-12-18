"""
r245 / E240 -- A string in the medium: what is its profile, its tension, and does the medium need a gauge field for it?

Shivam's idea (2026-12-14): the "strings" of string theory are a kind of wave in the medium.
First step: build the simplest line-like object that a field medium really has, a flux tube
(Abrikosov 1957, Nielsen-Olesen 1973), and measure its tension and width. Then ask what changes if the
medium has no gauge field (a plain superfluid / Goldstone line).

Model (relativistic, one complex "condensate" phi and one gauge field A):
    L = |D phi|^2 - (1/4) F^2 - (lambda/4)(|phi|^2 - eta^2)^2,     D = d - i e A.
Units: lengths in 1/(e eta). beta = lambda / (2 e^2).  Vortex of winding n:
    phi = eta f(r) e^{i n theta},   A_theta = n a(r)/(e r).
Tension  mu = 2 pi eta^2 * eps(beta, n),
    eps = int x dx [ f'^2 + n^2 (1-a)^2 f^2/x^2 + n^2 a'^2/(2 x^2) + (beta/2)(f^2-1)^2 ].

Parts
  A. Solve the radial field equations (scipy solve_bvp). Check Bogomolny: at beta = 1 exactly eps = n.
  B. eps_1(beta) for beta = 0.05 ... 20 (type I below 1, type II above 1) and the n=2 test
     eps_2 - 2 eps_1 (attraction if < 0, repulsion if > 0). Where does it change sign?
  C. Widths: gauge-field range m_A^-1, condensate range m_H^-1, rms flux-tube radius.
  D. Remove the gauge field (global/Goldstone line, what a plain superfluid or an axion string has).
     Its energy per length grows like 2 pi eta^2 ln(R/xi): measure the slope. How big is that for the
     universe?

Inputs typed in: the model and beta values. Nothing fitted. Prior art: Abrikosov 1957; Nielsen & Olesen 1973;
Bogomolny 1976; Jacobs & Rebbi 1979 (the n=2 attraction / repulsion boundary at beta = 1); Vilenkin & Shellard 1994.

Run:  python3 research/r245_flux_tube_profile_and_tension.py      (about 20 s)
"""
import os
import sys

import numpy as np
from scipy.integrate import solve_bvp, trapezoid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r245_flux_tube_profile_and_tension"
rep = Report(NAME)


def solve_vortex(beta, n=1, X=30.0, x0=1e-3, guess=None):
    """Return x, f, a, fp, ap on a fine grid."""

    def rhs(x, y):
        f, fp, a, ap = y
        fpp = -fp / x + n * n * (1 - a) ** 2 * f / x**2 + beta * (f**2 - 1) * f
        app = ap / x - 2 * (1 - a) * f**2
        return np.vstack([fp, fpp, ap, app])

    def bc(ya, yb):
        return np.array([x0 * ya[1] - n * ya[0], x0 * ya[3] - 2 * ya[2], yb[0] - 1.0, yb[2] - 1.0])

    x = np.concatenate([np.linspace(x0, 6, 600), np.linspace(6, X, 400)[1:]])
    if guess is None:
        f0 = np.tanh(x / 1.2) ** n
        a0 = 1 - np.exp(-x**2 / 4)
        y0 = np.vstack([f0, np.gradient(f0, x), a0, np.gradient(a0, x)])
    else:
        y0 = guess.sol(x)
    sol = None
    for tol in (1e-9, 1e-8, 1e-7, 1e-6):
        sol = solve_bvp(rhs, bc, x, y0, tol=tol, max_nodes=400000)
        if sol.success:
            break
    if not sol.success:
        raise RuntimeError(f"bvp failed beta={beta} n={n}: {sol.message}")
    xs = np.linspace(x0, X, 40001)
    f, fp, a, ap = sol.sol(xs)
    return xs, f, a, fp, ap, sol


def eps(beta, n=1, **kw):
    x, f, a, fp, ap, sol = solve_vortex(beta, n, **kw)
    dens = fp**2 + n * n * (1 - a) ** 2 * f**2 / x**2 + n * n * ap**2 / (2 * x**2) + 0.5 * beta * (f**2 - 1) ** 2
    return trapezoid(x * dens, x), (x, f, a, fp, ap)


def global_string_energy(R, xi_grid=1e-3, beta=1.0):
    """Goldstone (no gauge field) vortex, n=1: energy per length (in 2 pi eta^2 units) inside radius R.
    f'' + f'/x - f/x^2 - beta (f^2-1) f = 0,  f(0)=0,  f(R)=1.  eps = int x dx [f'^2 + f^2/x^2 + (beta/2)(f^2-1)^2]."""

    def rhs(x, y):
        f, fp = y
        return np.vstack([fp, -fp / x + f / x**2 + beta * (f**2 - 1) * f])

    def bc(ya, yb):
        return np.array([xi_grid * ya[1] - ya[0], yb[0] - 1.0])

    x = np.geomspace(xi_grid, R, 4000)
    y0 = np.vstack([np.tanh(x / 1.5), np.gradient(np.tanh(x / 1.5), x)])
    sol = solve_bvp(rhs, bc, x, y0, tol=1e-9, max_nodes=300000)
    if not sol.success:
        raise RuntimeError(sol.message)
    xs = np.geomspace(xi_grid, R, 200001)
    f, fp = sol.sol(xs)
    dens = fp**2 + f**2 / xs**2 + 0.5 * beta * (f**2 - 1) ** 2
    return trapezoid(xs * dens, xs)


def main():
    rep.section("A. Bogomolny check: at beta = 1 the tension is exactly 2 pi eta^2 n")
    for n in (1, 2, 3):
        e, _ = eps(1.0, n)
        rep(f"  n = {n}: eps = {e:.9f}   (exact {n})   difference {e - n:+.2e}")

    rep.section("B. Tension against beta (units 2 pi eta^2) and the two-vortex test")
    betas = [0.05, 0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 4.0, 10.0, 20.0]
    e1s, e2s = [], []
    rep("  beta     eps_1       eps_2     eps_2 - 2 eps_1   (n=2 pair: <0 attract, >0 repel)")
    for b in betas:
        e1, _ = eps(b, 1)
        e2, _ = eps(b, 2)
        e1s.append(e1)
        e2s.append(e2)
        rep(f"  {b:5.2f}  {e1:9.6f}  {e2:9.6f}  {e2 - 2 * e1:+.3e}")
    d = np.array(e2s) - 2 * np.array(e1s)
    # locate sign change by bisection
    lo, hi = 0.75, 1.5
    flo = eps(lo, 2)[0] - 2 * eps(lo, 1)[0]
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        fm = eps(mid, 2)[0] - 2 * eps(mid, 1)[0]
        if (fm < 0) == (flo < 0):
            lo, flo = mid, fm
        else:
            hi = mid
    beta_c = 0.5 * (lo + hi)
    rep(f"  sign change of (eps_2 - 2 eps_1) at beta_c = {beta_c:.8f}   (Jacobs-Rebbi / BPS: 1 exactly; lambda = 2 e^2)")
    rep("  Reading: for beta < 1 (type I) vortices attract and merge; for beta > 1 (type II) they repel; at 1 they feel no force.")
    rep("  A medium whose strings are to be stable and separate (a gas of lines, not one fat line) needs beta >= 1.")

    rep.section("C. How wide is the string?")
    rep("  Masses in units e*eta:  m_A = sqrt(2),  m_H = sqrt(2 beta)   (so m_H/m_A = sqrt(beta))")
    for b in (0.25, 1.0, 4.0):
        e1, (x, f, a, fp, ap) = eps(b, 1)
        B = ap / x                             # magnetic field in units e eta^2/..., flux density
        flux = trapezoid(B * x, x)             # int B x dx -> total flux / (2 pi) = 1
        rms = np.sqrt(trapezoid(B * x**3, x) / trapezoid(B * x, x))
        # width where condensate recovers to 90%
        r90 = x[np.argmax(f > 0.9)]
        rep(f"  beta = {b:4.2f}: flux/(2pi/e) = {flux:.6f} (exact 1), rms flux radius = {rms:.3f} /(e eta),"
            f" condensate reaches 90% at {r90:.3f}, 1/m_A = {1/np.sqrt(2):.3f}, 1/m_H = {1/np.sqrt(2*b):.3f}")

    rep.section("D. Take the gauge field away (plain superfluid / Goldstone line): the tension is not finite")
    Rs = [10, 30, 100, 300, 1000, 3000, 10000]
    eg = [global_string_energy(R) for R in Rs]
    rep("  R/xi     eps_global(R)    (2 pi eta^2 ln R /(2 pi eta^2) = ln R)")
    for R, e in zip(Rs, eg):
        rep(f"  {R:6d}   {e:10.5f}    {np.log(R):10.5f}")
    sl = np.polyfit(np.log(Rs[2:]), eg[2:], 1)
    rep(f"  slope d eps / d ln R = {sl[0]:.5f}   (theory: 1, i.e. E/L = 2 pi eta^2 ln(R/xi) for |phi| = eta);  offset (core) = {sl[1]:.4f}")
    lnU = np.log(4.4e26 / 1.6e-35)   # Hubble radius / Planck length
    rep(f"  For R = Hubble radius, xi = Planck length: ln(R/xi) = {lnU:.1f}  -> tension = 2 pi eta^2 x {lnU:.0f} (against 2 pi eta^2 for a gauge string at beta = 1)")
    rep("  A line in a medium with no gauge field costs energy that grows without limit with the size of the region;")
    rep("  its waves and its neighbours feel a 1/d force (2D Coulomb). Only a gauge (flux-confining) medium gives a finite tension,")
    rep("  which is exactly what string physics (Regge slope, Nambu-Goto) assumes. E71 already says light must be a gauge wave.")

    # ---------------- figure
    style(__import__("matplotlib.pyplot", fromlist=["x"]))
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(1, 3, figsize=(14, 4.2))
    for b, c in ((0.25, S1), (1.0, S2), (4.0, S3)):
        e1, (x, f, a, fp, ap) = eps(b, 1)
        ax[0].plot(x, f, color=c, label=f"beta={b}")
        ax[0].plot(x, a, color=c, ls="--")
    ax[0].set_xlim(0, 10)
    ax[0].set_xlabel("distance from the string axis, units 1/(e eta)")
    ax[0].set_ylabel("condensate f (solid), gauge a (dashed)")
    ax[0].set_title("The flux tube: condensate dips, flux fills in")
    ax[0].legend(loc="lower right")
    bb = np.geomspace(0.05, 20, 60)
    ee = [eps(b, 1)[0] for b in bb]
    ax[1].semilogx(bb, ee, color=S1, label="eps_1(beta)")
    ax[1].axhline(1, color=MUTED, ls="--")
    ax[1].axvline(1, color=MUTED, ls="--")
    ax[1].set_xlabel("beta = lambda/(2 e^2)")
    ax[1].set_ylabel("tension / (2 pi eta^2)")
    ax[1].set_title("Tension is exactly 1 at beta = 1 (Bogomolny)")
    ax[2].semilogx(Rs, eg, "o-", color=S2, label="no gauge field")
    ax[2].semilogx(Rs, [1.0] * len(Rs), color=S1, label="with gauge field, beta=1")
    ax[2].set_xlabel("region radius R / core size")
    ax[2].set_ylabel("tension / (2 pi eta^2)")
    ax[2].set_title("Without a gauge field the tension never settles")
    ax[2].legend(loc="upper left")
    save_fig(fig, NAME, "overview")
    rep.save()


if __name__ == "__main__":
    main()
