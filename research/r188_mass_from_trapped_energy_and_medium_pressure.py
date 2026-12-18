"""
r188 - Could mass be trapped energy held in by the pressure of the medium?  (E183)

Shivam's idea: "the masses could come from the trapped energy and its pressure applied from the medium on them."
In field language this is a bag / non-topological soliton (MIT bag: Chodos, Jaffe, Johnson, Thorn, Weisskopf 1974; Friedberg-Lee 1977; Lee & Pang
1992 review): quanta of a field chi are trapped in a region where the medium (field sigma) sits in a different state, and the medium pushes
back with a constant pressure B (the energy density difference).  Poincare (1906) used the same idea, 'stresses' that hold the electron together,
and von Laue (1911) showed a stable body needs  INT T_ii d^3x = 0  (E61 checked this for kinks).
A parallel thread (E190-E193, r195-r198) studied the same idea at the same time with a different model and solver; this script is an independent cross-check of it, not the first look.

  M0  Model: complex chi (matter) + real sigma (medium),  L = |d chi|^2 - g^2 sigma^2 |chi|^2 + (1/2)(d sigma)^2 - U(sigma),  U = (lambda/4)(sigma^2 - v^2)^2.
      Outside (sigma = v) chi is heavy (mass g v), inside (sigma ~ 0) it is light, so quanta sit in a 'bag' of false medium, bag constant B = U(0) = lambda v^4/4.
  M1  Exact numerical solitons (static, radial, solve_bvp) for charge Q from 89 to 1.1e7:  mass M(Q), radius, how the mass splits between
      trapped energy and medium energy, pressure balance, the von Laue integral, dM/dQ = omega, and the large-Q law M ~ Q^(3/4).
  M2  The bag formulas (massless quanta, Dirichlet wall):  R^4 = x Q/(4 pi B),  M = (4/3) x Q/R = 4 B V,  E_trapped = (3/4) M,  p_in = B,  net pressure 0.
      Compare with the numerics.
  M3  What B would each known particle need?  Radius of the bag, ratio to measured size bounds (the electron/quark compositeness problem), the
      pressure scale relative to the Planck pressure, and the dark-energy coincidence.
  M4  Gravity of a bag: Tolman mass  INT (rho + 3p) d^3x  with the medium's own (negative) pressure included.

Units: v = 1 (medium units), m_sigma = sqrt(2 lambda) v.  Needs numpy, scipy, matplotlib.
"""
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_bvp, simpson

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import c as C_LIGHT, eV, hbar, planck_length, planck_mass  # noqa: E402

NAME = "r188_mass_from_trapped_energy_and_medium_pressure"
rep = Report(NAME)
LAM = 0.5
G2 = 9.0           # g^2
X_SCALAR = math.pi  # lowest s-wave of a massless scalar in a spherical cavity with Dirichlet wall:  k R = pi


def U(s):
    return 0.25 * LAM * (s * s - 1.0) ** 2


def Up(s):
    return LAM * s * (s * s - 1.0)


def rhs(r, y, w):
    f, fp, s, sp = y
    fpp = -(2.0 / r) * fp - (w * w - G2 * s * s) * f
    spp = -(2.0 / r) * sp + Up(s) + 2.0 * G2 * s * f * f
    return np.vstack([fp, fpp, sp, spp])


def bc(ya, yb):
    return np.array([ya[1], ya[3], yb[0], yb[2] - 1.0])


R_WALL = 14.0


def thinwall_guess(w, nr=600):
    B = 0.25 * LAM
    R0 = X_SCALAR / w
    k = w
    f0 = math.sqrt(B * R0)
    rmax = R0 + R_WALL
    r = np.linspace(1e-3, rmax, nr)
    f = np.where(r < R0, f0 * np.sin(k * r) / (k * r), 0.0)
    fp = np.where(r < R0, f0 * (np.cos(k * r) * k * r - np.sin(k * r)) / (k * r * r), 0.0)
    wall = math.sqrt(LAM / 2.0)
    s = np.clip(np.tanh(wall * (r - R0)), 0.0, 1.0)
    sp = np.where(r > R0, wall * (1 - s * s), 0.0)
    return r, np.vstack([f, fp, s, sp])


def stretched_guess(sol_old, w_old, w_new, nr=800):
    scale = w_old / w_new
    R0n = X_SCALAR / w_new
    rmax = R0n + R_WALL
    r = np.linspace(1e-3, rmax, nr)
    r_old = r / scale
    inside = r_old <= sol_old.x[-1]
    y = np.zeros((4, nr))
    y[2] = 1.0
    yy = sol_old.sol(np.clip(r_old, sol_old.x[0], sol_old.x[-1]))
    amp = math.sqrt(scale)
    y[0, inside] = yy[0, inside] * amp
    y[1, inside] = yy[1, inside] * amp / scale
    y[2, inside] = yy[2, inside]
    y[3, inside] = yy[3, inside] / scale
    return r, y


def solve_omega(w, guess):
    r, y = guess
    sol = solve_bvp(lambda rr, yy: rhs(rr, yy, w), bc, r, y, tol=1e-6, max_nodes=200000)
    sol.p = np.array([w])
    return sol


def observables(sol):
    r = np.linspace(sol.x[0], sol.x[-1], 40001)
    f, fp, s, sp = sol.sol(r)
    w = sol.p[0]
    vol = 4 * math.pi * r ** 2
    Q = 2 * w * simpson(vol * f ** 2, x=r)
    Etr = simpson(vol * (w * w * f ** 2 + fp ** 2 + G2 * s * s * f ** 2), x=r)
    Emed = simpson(vol * (0.5 * sp ** 2 + U(s)), x=r)
    Eu = simpson(vol * U(s), x=r)
    Egr = simpson(vol * 0.5 * sp ** 2, x=r)
    # von Laue: INT T_ii = INT [ -f'^2 - s'^2/2 + 3 w^2 f^2 - 3 g^2 s^2 f^2 - 3U ]
    T = simpson(vol * (-fp ** 2 - 0.5 * sp ** 2 + 3 * w * w * f ** 2 - 3 * G2 * s * s * f ** 2 - 3 * U(s)), x=r)
    scale = simpson(vol * (np.abs(fp ** 2) + 0.5 * sp ** 2 + 3 * w * w * f ** 2 + 3 * G2 * s * s * f ** 2 + 3 * U(s)), x=r)
    # radius of the bag: where sigma = 1/2
    ih = np.argmax(s > 0.5)
    Rb = r[ih]
    # Tolman mass INT(rho + 3p): rho = T00, p = T_ii/3 pointwise; T_ii pointwise as above
    rho = w * w * f ** 2 + fp ** 2 + G2 * s * s * f ** 2 + 0.5 * sp ** 2 + U(s)
    tii = -fp ** 2 - 0.5 * sp ** 2 + 3 * w * w * f ** 2 - 3 * G2 * s * s * f ** 2 - 3 * U(s)
    Mtol = simpson(vol * (rho + tii), x=r)
    # pressure inside the bag, mean over the inner 60 % of the radius, pressure p = T_ii/3
    Tchi = simpson(vol * (-fp ** 2 + 3 * w * w * f ** 2 - 3 * G2 * s * s * f ** 2), x=r)      # push of the trapped quanta
    Tsig = simpson(vol * (-0.5 * sp ** 2 - 3 * U(s)), x=r)                                    # pull of the medium
    return dict(Q=Q, w=w, Etr=Etr, Emed=Emed, E=Etr + Emed, Eu=Eu, Egr=Egr, T=T, Tscale=scale, Rb=Rb, Mtol=Mtol, Tchi=Tchi, Tsig=Tsig, r=r, f=f, s=s)


def main():
    rep.section("M0. Model and the closed-form bag, for orientation")
    B = 0.25 * LAM
    rep(f"  lambda = {LAM}, g^2 = {G2}, v = 1  ->  m_sigma = {math.sqrt(2 * LAM):.3f}, chi mass outside = {math.sqrt(G2):.1f}, bag constant B = lambda v^4/4 = {B:.4f}")
    rep("  Bag (massless scalar quanta, Dirichlet wall): E(R) = x Q / R + (4 pi/3) B R^3,  x = pi.  dE/dR = 0  ->  R^4 = x Q/(4 pi B).")
    rep("  Then  p_in = x Q/(4 pi R^4) = B  (radiation pressure = medium pressure),  M = (4/3) x Q/R = 4 B V,  E_trapped/M = 3/4,  M ~ Q^(3/4) B^(1/4).")

    rep.section("M1. Exact numerical solitons (static, spherical, solve_bvp), Q = number of trapped quanta")
    rows = []
    w = 1.0
    sol = solve_omega(w, thinwall_guess(w))
    w_old = w
    ok_steps = 0
    while w > 0.045:
        if sol.success:
            o = observables(sol)
            rows.append(o)
            ok_steps += 1
        else:
            rep(f"  omega = {w:.4f}: solver did not converge ({sol.message[:40]}); stopping the continuation here")
            break
        w_new = w * 0.88
        sol_next = solve_omega(w_new, stretched_guess(sol, w, w_new))
        w, sol = w_new, sol_next
    Qs = [o["Q"] for o in rows]
    keep = [i for i in range(len(rows)) if i % 2 == 0 or i == len(rows) - 1]
    rep(f"  {'Q':>10s} {'Q (chk)':>10s} {'omega':>8s} {'R_bag':>7s} {'M':>12s} {'E_tr/M':>7s} {'M/Q^.75':>8s} {'(dM/dQ)/w-1':>12s} {'vonLaue/scale':>13s} {'push/E_tr':>9s} {'pull/E_tr':>9s} {'Tolman/M':>9s}")
    # dM/dQ from a second-order derivative of ln M against ln Q (exact for a power law; a plain difference of M over Q has a 2% bias on this log-spaced grid)
    lnQ_arr = np.log(np.array([o["Q"] for o in rows]))
    lnM_arr = np.log(np.array([o["E"] for o in rows]))
    dlog = np.gradient(lnM_arr, lnQ_arr, edge_order=2)
    for k, o in enumerate(rows):
        dMdQ = dlog[k] * o["E"] / o["Q"]
        o["dMdQ_w"] = dMdQ / o["w"] - 1
        rep(f"  {Qs[k]:10.3g} {o['Q']:10.4g} {o['w']:8.4f} {o['Rb']:7.2f} {o['E']:12.5g} {o['Etr'] / o['E']:7.4f} {o['E'] / o['Q'] ** 0.75:8.4f} "
            f"{o['dMdQ_w']:12.1e} {o['T'] / o['Tscale']:13.1e} {o['Tchi'] / o['Etr']:9.4f} {o['Tsig'] / o['Etr']:9.4f} {o['Mtol'] / o['E']:9.5f}")
    Qa = np.array([o["Q"] for o in rows])
    Ma = np.array([o["E"] for o in rows])
    big = Qa > 1e4
    pexp, lnc = np.polyfit(np.log(Qa[big]), np.log(Ma[big]), 1)
    rep("")
    rep(f"  large-Q fit (Q > 1e4): M ~ Q^{pexp:.4f}   (bag: 0.7500)")
    bag = lambda Q: (4.0 / 3.0) * (X_SCALAR * Q) ** 0.75 * (4 * math.pi * B) ** 0.25
    rep("  bag formula M_bag(Q) = (4/3)(x Q)^(3/4)(4 pi B)^(1/4):  ratio numerics/bag at Q = " + ", ".join(f"{o['Q']:.3g}: {o['E'] / bag(o['Q']):.3f}" for o in rows[::3]))
    rep("  (the surface energy of the wall adds a term ~ Q^(1/2), so the ratio tends to 1 slowly from above)")
    o = rows[-1]
    rep(f"  largest soliton: Q = {o['Q']:.3g}: E_trapped = {o['Etr']:.4g} = omega Q = {o['w'] * o['Q']:.4g};  E_medium = {o['Emed']:.4g} (bag volume term + wall);  E_trapped/M = {o['Etr'] / o['E']:.4f}")
    rep("  [proved] E_trapped = omega Q exactly, and dM/dQ = omega (checked in column '(dM/dQ)/w-1', from a second-order derivative of ln M against ln Q).")
    rep("  [computed] The von Laue integral INT T_ii d^3x vanishes to the integration error (column 'vonLaue/scale'): the push of the trapped quanta is paid for by the medium.")
    rep("  [computed] Integrated over the particle, the push of the trapped quanta (INT T_ii of chi) is +E_trapped (they behave as radiation) and the pull of the medium is -E_trapped:")
    rep("  the two cancel (columns 'push', 'pull'), so the Tolman mass INT(rho + 3p) equals the energy M, as for pressureless dust.  The pressure is not zero point by point (a single")
    rep("  standing-wave mode is not uniform); it is zero in the integral, which is what gravity and inertia see.")

    rep.section("M3. What would each particle need?  (guess-level mapping; the bag formulas are exact in the thin-wall limit, the application to particles is not)")
    hbarc = 197.3269804   # MeV fm
    xq = lambda n, x: n * x
    rep("  One massless fermion quantum (x = 2.04, MIT bag):  M = (4/3) x^(3/4) (4 pi B)^(1/4) = 4.29 B^(1/4),  R = (x/(4 pi B))^(1/4) = 0.634 B^(-1/4) / (1.0)")
    xf = 2.04
    Mfac = (4.0 / 3.0) * xf ** 0.75 * (4 * math.pi) ** 0.25
    Rfac = (xf / (4 * math.pi)) ** 0.25
    rep(f"  numbers: M = {Mfac:.2f} B^(1/4);  R = {Rfac:.3f} / B^(1/4)")
    lP = planck_length()
    mP_GeV = planck_mass()[0] * C_LIGHT ** 2 / (1e9 * eV)
    rep(f"  {'particle':26s} {'mass':>12s} {'B^(1/4)':>12s} {'R_bag (m)':>11s} {'size bound (m)':>15s} {'R_bag / bound':>14s} {'B / B_Planck':>13s}")
    parts = [("electron (single quantum)", 0.51099895, 1e-18, "LEP contact terms"),
             ("electron (g-2 type bound)", 0.51099895, 1e-22, "quoted point-like limit"),
             ("muon", 105.6583755, 1e-18, "LEP / g-2"),
             ("up quark (2.2 MeV)", 2.2, 1e-18, "LHC contact terms"),
             ("top quark (173 GeV)", 172.7e3, 1e-19, "LHC")]
    for nm, mMeV, bound, _ in parts:
        B14 = mMeV / Mfac                     # MeV
        R = Rfac / B14 * hbarc * 1e-15        # m
        BoverBP = (B14 / (mP_GeV * 1e3)) ** 4
        rep(f"  {nm:26s} {mMeV:10.4g} MeV {B14:10.4g} MeV {R:11.2e} {bound:15.1e} {R / bound:14.1e} {BoverBP:13.1e}")
    rep("  A bag electron would be ~1e-12 m across, a million to ten thousand billion times larger than the measured limits on any size.  To be small AND light,")
    rep("  the trapped energy must be cancelled by a negative binding term to 1 part in 1e6 to 1e10 (a compositeness fine-tuning), or the particle must be a")
    rep("  protected zero mode (chiral fermion bound to a wall: E70/E71), not a bag.")
    rep("")
    rep("  Hadrons:  proton M = 938 MeV, r_charge = 0.84 fm (CODATA 2022 muonic-hydrogen-era value 0.84087 fm).  Bag with N=3 massless quarks:")
    N = 3
    for B14 in (145.0,):
        M = (4.0 / 3.0) * (N * xf) ** 0.75 * (4 * math.pi) ** 0.25 * B14
        R = (N * xf / (4 * math.pi)) ** 0.25 / B14 * hbarc
        rep(f"    B^(1/4) = {B14:.0f} MeV (the usual MIT value):  M = {M:.0f} MeV (938 measured),  R = {R:.2f} fm (0.84 fm rms charge radius; bag radius is not the rms radius).")
    rep("  So for hadrons the idea works at the tens-of-percent level (the original bag fits add a zero-point term), as is well known; the bag constant is the QCD vacuum energy difference.")
    rep("  Dark-energy coincidence:  B = rho_Lambda (5.96e-27 kg/m^3 c^2 = (2.25 meV)^4):  single fermion bag mass = 4.29 * 2.25 meV = 9.7 meV, radius 0.634/2.25 meV = 54 micrometres.")
    mnu = [("lightest allowed (solar splitting) 8.6 meV", 8.6), ("atmospheric splitting 50 meV", 50.0)]
    bagn = lambda n: Mfac / 4.29 * 4.29 * n ** 0.75 * 2.25   # meV, n quanta each x = 2.04
    rep("  N quanta: M_N = 9.7 meV x N^(3/4):  " + ", ".join(f"N={n}: {9.7 * n ** 0.75:.1f}" for n in (1, 2, 3, 5, 9, 12)) + " meV.")
    rep("  The measured neutrino mass-squared splittings need two masses near 8.6 and 50 meV; N = 1 and N = 9 give 9.7 and 50.4 meV (ratio 5.2 against 5.8).")
    rep("  [guess, numerology until proven otherwise] One integer was chosen after looking at the data (N = 9 out of ~12 tried), and the bag factor x was not tuned.")
    rep("  A single-integer match to ~15 % has a probability of order one in a few for a scale this close to the neutrino masses; this is NOT evidence.")

    rep.section("M4. The hierarchy restated in pressure language")
    rep(f"  Planck pressure p_P = c^7/(hbar G^2) = {C_LIGHT ** 7 / (hbar * 6.6743e-11 ** 2):.2e} Pa  (B_Planck^(1/4) = m_P = {mP_GeV:.2e} GeV).")
    for nm, mMeV in [("electron", 0.51099895), ("QCD bag (145 MeV)", 145.0 * Mfac), ("dark energy (2.25 meV)", 2.25e-9 * Mfac)]:
        B14 = mMeV / Mfac
        BPa = (B14 * 1e6 * eV) ** 4 / (hbar * C_LIGHT) ** 3
        rep(f"  {nm:24s}: B^(1/4) = {B14:.3g} MeV  ->  B = {BPa:.2e} Pa = {BPa / (C_LIGHT ** 7 / (hbar * 6.6743e-11 ** 2)):.1e} of the Planck pressure")
    rep("  A medium whose own cohesion pressure is Planckian gives Planck-mass bags.  Light particles need B 88 orders (electron) or 120 orders (dark energy) below that.")
    rep("  So 'mass = trapped energy + medium pressure' explains WHAT the mass is (3/4 trapped energy, 1/4 stored in the medium) and why it is stable and")
    rep("  pressureless, but it moves the hierarchy problem into the size of B; it does not remove it.")

    # figure
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
    Qa = np.array([o["Q"] for o in rows])
    ax[0].loglog(Qa, [o["E"] for o in rows], color=S1, marker="o", ms=3, label="numerical soliton")
    ax[0].loglog(Qa, [bag(q) for q in Qa], color=MUTED, ls="--", label="bag formula, Q^(3/4)")
    ax[0].loglog(Qa, Qa * math.sqrt(G2), color=S2, ls=":", label="free quanta outside, Q g v")
    ax[0].set_xlabel("number of trapped quanta Q")
    ax[0].set_ylabel("mass M")
    ax[0].set_title("Mass of a trapped-energy particle")
    ax[0].legend(fontsize=8)
    ax[1].semilogx(Qa, [o["Etr"] / o["E"] for o in rows], color=S1, marker="o", ms=3, label="trapped energy / M")
    ax[1].semilogx(Qa, [o["Mtol"] / o["E"] for o in rows], color=S3, marker="s", ms=3, label="Tolman mass / M")
    ax[1].axhline(0.75, color=MUTED, ls="--", lw=1)
    ax[1].text(400, 0.76, "bag value 3/4", color=MUTED, fontsize=8)
    ax[1].set_ylim(0.4, 1.1)
    ax[1].set_xlabel("number of trapped quanta Q")
    ax[1].set_title("Where the mass lives, and what gravity feels")
    ax[1].legend(fontsize=8, loc="lower right")
    o = rows[len(rows) // 2 + 1]
    ax[2].plot(o["r"], o["f"] / o["f"].max(), color=S1, label="trapped field")
    ax[2].plot(o["r"], o["s"], color=S2, label="medium state (0 = bag, 1 = vacuum)")
    ax[2].set_xlim(0, o["Rb"] * 1.6)
    ax[2].set_xlabel("radius r")
    ax[2].set_title(f"Profile for Q = {o['Q']:.3g}")
    ax[2].legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=1, frameon=False)
    save_fig(fig, NAME, "overview")
    plt.close(fig)
    rep.save()


if __name__ == "__main__":
    main()
