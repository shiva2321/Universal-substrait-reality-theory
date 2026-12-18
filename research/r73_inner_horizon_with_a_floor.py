"""
r73 - Does the inner horizon of the bounce black hole destroy the picture?  (mass inflation with a density floor)
      (standalone note: research/E68_inner_horizon_with_a_floor.md; follows E64/E66/E67, agenda Q9e)

E64 found that the black hole with a maximum-density core has an inner horizon r_- (the bounce radius) whose blueshift rate
kappa_- is enormous.  In ordinary GR, an inner horizon is destroyed by mass inflation (Poisson & Israel 1990; Ori 1991): the
local mass parameter diverges exponentially in advanced time.  Does the density floor change that?

  P1  Linear blueshift estimate in the E64 geometry: e-folds and time for one infalling quantum to be blueshifted to M c^2.
  P2  Ori-type model: a thin ingoing and a thin outgoing null shell cross near r_-.  The Dray-'t Hooft-Redmount (DTR)
      relation f_A f_C = f_B f_D fixes the mass parameter m_C after the crossing.  Compare Reissner-Nordstrom (diverges) with
      the E64 geometry f = 1 - 2m/r + beta m^2/r^4 (bounded?).  Done in 60-digit arithmetic.
  P3  How many e-folds the inflation runs before the floor stops it, and the time that takes, for realistic influx energies.
Planck units (G = c = hbar = 1) unless SI is stated.  Runs in about 30 s; needs sympy (mpmath), numpy, scipy, matplotlib.
"""
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from lab import G0, c, hbar  # noqa: E402

NAME = "r73_inner_horizon_with_a_floor"
rep = Report(NAME)
T0 = time.time()
style(plt)
mp.mp.dps = 300

MSUN = 1.98841e30
YR = 3.15576e7
EV = 1.602176634e-19
L_P = math.sqrt(hbar * G0 / c**3)
T_P = L_P / c
M_P = math.sqrt(hbar * c / G0)
E_P = M_P * c**2
RHO_C = math.sqrt(3) / (32 * math.pi**2 * 0.2375**3)
BETA = 3 / (2 * math.pi * RHO_C)
M_MIN = math.sqrt(16 * BETA / 27)
AGE = 13.787e9 * YR

# ==========================================================================================================================
rep.section("P1  Linear blueshift at the inner horizon of the E64 geometry")


def horizons(Mv):
    rmv = (2 * BETA * Mv) ** (1 / 3)
    fm = lambda x: 1 - 2 * Mv / x + BETA * Mv**2 / x**4  # noqa: E731
    rp = brentq(fm, rmv, 2 * Mv + 2, xtol=1e-14 * rmv, rtol=1e-14)
    rb_ = (BETA * Mv / 2) ** (1 / 3)
    rmn = brentq(fm, 0.3 * rb_, rmv, xtol=1e-14 * rmv, rtol=1e-14)
    return rp, rmn


def kappa_minus(Mv):
    _, rmn = horizons(Mv)
    return abs(2 * Mv / rmn**2 - 4 * BETA * Mv**2 / rmn**5) / 2


E_CMB = 2.70 * 1.380649e-23 * 2.7255          # J, mean CMB photon energy
E_DS = hbar * 67.4e3 / 3.0857e22 * math.sqrt(0.685)   # J, one quantum at the late-time Hubble rate
rep(f"Blueshift of advanced time at r_-:  e^(kappa_- v).  A quantum of energy E reaches M c^2 after N = ln(M c^2 / E) e-folds, in time N/kappa_-.")
rep(f"  E = mean CMB photon {E_CMB/EV:.2e} eV;  E = one Hubble-rate quantum {E_DS/EV:.1e} eV.")
rep("\n  hole             kappa_- [1/t_P]    1/kappa_- [s]     N (CMB)   time (CMB) [s]    N (Hubble)  time (Hubble) [s]")
for name, Mkg in [("1 Msun", MSUN), ("10 Msun", 10 * MSUN), ("Sgr A*", 4.297e6 * MSUN), ("1e23 kg", 1e23), ("1e11 kg", 1e11)]:
    Mp = Mkg / M_P
    k = kappa_minus(Mp)
    N1 = math.log(Mkg * c**2 / E_CMB)
    N2 = math.log(Mkg * c**2 / E_DS)
    rep(f"  {name:12s}   {k:12.3g}     {T_P/k:12.3g}     {N1:6.1f}   {N1*T_P/k:12.3g}      {N2:6.1f}   {N2*T_P/k:12.3g}")
rep("  -> The inner horizon is destroyed within ~1e-54 s of the first quantum arriving, for a solar-mass hole.  The exponent")
rep("     N = ln(M c^2/E) is 160-230 whatever the quantum: the time is N/kappa_-, never longer than ~1e-43 s for M >> m_P.")
rep("\n  Near the end of evaporation kappa_- -> 0 (the two horizons merge).  The hole is stable for the age of the universe only if")
kneed = 230 / (AGE / T_P)
rep(f"  kappa_- < N/age = {kneed:.2e} /t_P.  Distance from M_min needed:")
for d in [1e-1, 1e-3, 1e-6, 1e-9, 1e-15]:
    k = kappa_minus(M_MIN + d)
    rep(f"    M = M_min + {d:.0e} m_P:  kappa_- = {k:.3g} /t_P")
rep(f"  kappa_- ~ sqrt(Delta): the needed Delta ~ ({kneed:.0e}/0.5)^2 = {(kneed/0.5)**2:.0e} m_P, far below the quantum scale Delta* = 0.0165 m_P (E67).")
rep("  So in this geometry the nondegenerate inner horizon is always unstable until the very end.  [computed]")

# ==========================================================================================================================
rep.section("P2  Two crossing null shells (Ori-type model): Reissner-Nordstrom vs the density floor")
rep("Regions: A (before both shells, mass m_A = M), B (after the ingoing shell, m_B = M + d1), D (after the outgoing shell,")
rep("m_D = M + d2), C (after both).  Both shells carry positive energy.  DTR relation at the crossing radius r:  f_A f_C = f_B f_D.")
rep("Crossing radius r = r_-(A) (1 + eps); eps -> 0 is later and later advanced time (eps ~ e^(-kappa_- v)).")


def make_models(Mv):
    bt = mp.mpf(BETA)

    def f_floor(r, m):
        return 1 - 2 * m / r + bt * m**2 / r**4

    def mass_floor(r, fC, branch=+1):
        u2 = 1 - fC
        disc = 1 - bt * u2 / r**2
        if disc < 0:
            return None
        return (r**3 / bt) * (1 + branch * mp.sqrt(disc))

    e2 = mp.mpf("0.81") * Mv**2

    def f_rn(r, m):
        return 1 - 2 * m / r + e2 / r**2

    def mass_rn(r, fC, branch=None):
        return (r / 2) * (1 + e2 / r**2 - fC)

    return (f_floor, mass_floor), (f_rn, mass_rn)


def inner_root(f, Mv, floor):
    Mv = mp.mpf(Mv)
    if floor:
        bt = mp.mpf(BETA)
        rb_ = (bt * Mv / 2) ** (mp.mpf(1) / 3)
        rmv = (2 * bt * Mv) ** (mp.mpf(1) / 3)
        return mp.findroot(lambda x: f(x, Mv), (rb_ * (1 + mp.mpf(10) ** -(mp.mp.dps - 20)), rmv), solver="anderson", tol=mp.mpf(10) ** -(mp.mp.dps - 20), maxsteps=2000)
    r_minus = Mv * (1 - mp.sqrt(1 - mp.mpf("0.81")))
    return r_minus


def dtr(model, Mv, d1, d2, eps, branch=+1):
    f, mass = model
    Mv = mp.mpf(Mv); d1 = mp.mpf(d1); d2 = mp.mpf(d2); eps = mp.mpf(eps)
    r_m = inner_root(f, Mv, floor=(model is FL))
    r = r_m * (1 + eps)
    fA, fB, fD = f(r, Mv), f(r, Mv + d1), f(r, Mv + d2)
    fC = fB * fD / fA
    mC = mass(r, fC, branch) if model is FL else mass(r, fC)
    return r, fA, fB, fD, fC, mC


FL, RN = make_models(1.0)
FLm = None
Mtest = 1e4
d_rel = 1e-6
rep(f"\nTest case M = {Mtest:.0e} m_P, d1 = d2 = {d_rel:.0e} M.  (RN: e = 0.9 M, r_- = {float(inner_root(RN[0], Mtest, False)):.4g}; floor: r_b = {(BETA*Mtest/2)**(1/3):.4g})")
FL, RN = make_models(Mtest)
rep("\n   eps        RN:  m_C/M        floor: m_C/M     floor: u_C^2/(r^2/beta)   floor: f_C")
eps_list = [10.0 ** (-k) for k in [1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 24, 30]]
rows = []
for ep in eps_list:
    _, _, _, _, fCn, mCn = dtr(RN, Mtest, d_rel * Mtest, d_rel * Mtest, ep)
    r_, fA, fB, fD, fC, mC = dtr(FL, Mtest, d_rel * Mtest, d_rel * Mtest, ep)
    if mC is None:
        rep(f"  {ep:8.0e}   {float(mCn/Mtest):12.5g}     (no real solution: compression rate would exceed the floor)")
        rows.append((ep, float(mCn / Mtest), None, None))
        continue
    u2 = float((1 - fC) / (r_**2 / mp.mpf(BETA)))
    rep(f"  {ep:8.0e}   {float(mCn/Mtest):12.5g}     {float(mC/Mtest):12.6f}      {u2:12.5g}            {float(fC):.4g}")
    rows.append((ep, float(mCn / Mtest), float(mC / Mtest), u2))


def disc_at(eps_log, Mv, d1, d2):
    r_, fA, fB, fD, fC, _ = dtr(FL, Mv, d1, d2, mp.mpf(10) ** eps_log, branch=+1) if True else None
    return float(1 - mp.mpf(BETA) * (1 - fC) / r_**2)


def eps_min_of(Mv, d1, d2):
    f, mass = FL_cur
    lo, hi = -250.0, -1.0           # log10 eps: lo fails, hi works
    for _ in range(80):
        mid = (lo + hi) / 2
        r_, fA, fB, fD, fC, mC = dtr(FL_cur, Mv, d1, d2, mp.mpf(10) ** mid)
        if mC is None:
            lo = mid
        else:
            hi = mid
    return 10.0 ** hi


FL_cur = FL
eps_min = eps_min_of(Mtest, d_rel * Mtest, d_rel * Mtest)
r_, fA, fB, fD, fC, mC = dtr(FL, Mtest, d_rel * Mtest, d_rel * Mtest, mp.mpf(eps_min) * (1 + mp.mpf(10) ** -8))
rep(f"\n  Floor: the crossing cannot get closer than eps_min = {eps_min:.3e} (blueshift 1/eps_min = {1/eps_min:.3e}); there")
rep(f"  m_C/M = {float(mC/Mtest):.4f} (the junction of the two branches is at r^3/beta = M/2 near r_b).")
rep(f"  RN: m_C/M reaches {rows[-1][1]:.3g} at eps = {rows[-1][0]:.0e} and keeps growing like 1/eps (mass inflation).")
rep("  Floor: m_C stays between M/2 and M(1+d): the inflation is replaced by a bounded O(1) rearrangement.  The reason is simple:")
rep("  f_C = f_B f_D / f_A would need u_C^2 = 1 - f_C > r^2/beta, but u/r is a compression rate and E64 caps it at c/sqrt(beta).")

# fine grid down to eps_min, for the figure (shows the approach to the cap)
fine = []
for ep in sorted(set(list(np.geomspace(1e-1, 1e-10, 12)) + list(eps_min * (1 + np.geomspace(1e3, 1e-8, 26)))), reverse=True):
    r_, fA, fB, fD, fC, mC = dtr(FL, Mtest, d_rel * Mtest, d_rel * Mtest, ep)
    if mC is None:
        continue
    fine.append((ep, float(mC / Mtest), float((1 - fC) / (r_**2 / mp.mpf(BETA)))))
rep(f"  Approach to the cap: at eps = {fine[-1][0]:.3e} the compression rate is {fine[-1][2]:.6f} of its cap and m_C/M = {fine[-1][1]:.4f}.")

# the other sign of the outgoing flux
rep("\nOther sign (outgoing shell carries negative energy, m_D = M - d2):  f_D < 0, f_C > 0 and f_C grows like 1/eps,")
r_, fA, fB, fD, fC, _ = dtr(FL, Mtest, d_rel * Mtest, -d_rel * Mtest, 1e-10)
rep(f"  at eps = 1e-10: f_B = {float(fB):.3g}, f_D = {float(fD):.3g}, f_A = {float(fA):.3g}, f_C = {float(fC):.3g}")
rep("  f_C > 1 means u_C^2 < 0, i.e. mean density above rho_c: forbidden by the floor.  Such a crossing is excluded, not inflated.")
rep("  [thin-shell toy model; assumes the E64 metric form f(r; m) holds in every region.  It is the same toy that gives mass")
rep("   inflation for RN and for generic regular black holes (Carballo-Rubio et al. 2018, 2021).]")

# ==========================================================================================================================
rep.section("P3  How long the inflation runs before the floor stops it")
rep("e-folds = ln(1/eps_min), time = e-folds / kappa_-.  The influx is d1 = d2 = E/(m_P c^2) of one quantum.")
rows3 = []
rep("\n  hole             quantum E          d/M         eps_min       e-folds   kappa_- [1/s]   time [s]")
for name, Mkg, E_J in [("1 Msun", MSUN, E_CMB), ("1 Msun", MSUN, E_DS), ("1 Msun, 1e-6 M", MSUN, 1e-6 * MSUN * c**2),
                       ("Sgr A*", 4.297e6 * MSUN, E_CMB), ("1e23 kg", 1e23, E_CMB)]:
    Mp = Mkg / M_P
    d = E_J / E_P
    FL_cur = make_models(Mp)[0]
    FL = FL_cur
    em = eps_min_of(Mp, d, d)
    nef = math.log(1 / em)
    kk = kappa_minus(Mp) / T_P
    rep(f"  {name:15s}  {E_J/EV:12.3g} eV   {d/Mp:9.2e}   {em:10.3e}   {nef:7.1f}   {kk:10.3e}     {nef/kk:10.3e}")
    rows3.append((name, E_J, d / Mp, nef, nef / kk))
rep("  The floor does not make the inner horizon stable: the same few hundred e-folds (about 2 ln(M/d), two shells) happen within ~1e-54 s.  What changes is the")
rep("  END of the inflation: a bounded rearrangement of the core instead of a divergent curvature.  [toy model]")
rep("  The literature agrees on the generic fact: nondegenerate inner horizons are unstable (Carballo-Rubio et al. 2018, 2021), and")
rep("  some regular black holes have features that bound the mass function (Bonanno, Khosravi & Saueressig 2021; disputed).")
rep("  Inner-extremal geometries (kappa_- = 0) avoid the exponential growth (Carballo-Rubio et al. 2022); E64's does not (kappa_- > 0).")

# ==========================================================================================================================
fig, ax = plt.subplots(2, 2, figsize=(12.5, 10.5))
fig.subplots_adjust(hspace=0.35, wspace=0.32)

a1 = ax[0, 0]
Ms = np.geomspace(M_MIN * 1.000001, 1e45, 240)
kap = np.array([kappa_minus(m) for m in Ms])
a1.loglog(Ms * M_P / MSUN, T_P / kap, color=S1, label="inner horizon e-fold time 1/κ₋")
a1.loglog(Ms * M_P / MSUN, 230 * T_P / kap, color=S2, label="time for one quantum to reach Mc² (230 e-folds)")
a1.axhline(AGE, color=MUTED, ls="--", lw=1); a1.text(1e-20, AGE * 4, "age of the universe", fontsize=8, color=INK_2)
a1.set_xlabel("hole mass [solar masses]"); a1.set_ylabel("time [s]")
a1.legend(fontsize=8, loc="lower left")
a1.set_ylim(1e-60, 1e25)
a1.set_title("The inner horizon is unstable in 1e-54 s for a solar mass;\nstable only if κ₋ were ~1e-59 /t_P")

a2 = ax[0, 1]
ok = [(r_[0], r_[1], r_[2]) for r_ in rows]
a2.loglog([o[0] for o in ok], [o[1] for o in ok], "o-", color=S2, label="Reissner–Nordström: diverges like 1/ε")
a2.loglog([x[0] for x in fine], [x[1] for x in fine], "s-", color=S1, ms=4, label="density floor: bounded, no solution below ε_min")
a2.axvline(eps_min, color=S1, ls=":", lw=1)
a2.axhline(0.5, color=MUTED, ls=":", lw=1)
a2.invert_xaxis()
a2.set_xlabel("ε = (r − r₋)/r₋   (later advanced time →); toy: M = 1e4 m_P, d = 1e-6 M"); a2.set_ylabel("mass parameter after the crossing, m_C / M")
a2.set_ylim(0.3, 1e12)
a2.text(0.98, 0.04, "dotted line: floor junction at M/2", fontsize=8, color=INK_2, transform=a2.transAxes, ha="right")
a2.legend(fontsize=8, loc="upper left")
a2.set_title("Mass inflation in the two-shell model:\nunbounded without the floor, bounded with it")

a3 = ax[1, 0]
epsv = np.array([x[0] for x in fine]); u2v = np.array([x[2] for x in fine])
a3.loglog(epsv, u2v, "s-", color=S1, ms=4)
a3.axvline(eps_min, color=S1, ls=":", lw=1)
a3.axhline(1, color=S2, ls="--", lw=1.2); a3.text(0.30, 0.55, "dashed: cap on compression rate, c/√β\n(no real solution beyond it)", fontsize=8, color=S2, transform=a3.transAxes, va="top")
a3.invert_xaxis()
a3.set_ylim(1e-12, 5)
a3.set_xlabel("ε = (r − r₋)/r₋"); a3.set_ylabel("u_C² / (r²/β)")
a3.set_title("After the crossing, the river rate climbs back to\nthe Planck cap at ε_min and cannot go further")

a4 = ax[1, 1]
Es = np.geomspace(1e-33, 1e60, 16) * EV
FLs = make_models(MSUN / M_P)[0]
nef_list, tim_list = [], []
kk_s = kappa_minus(MSUN / M_P) / T_P
for E_J in Es:
    d = E_J / E_P
    FL_cur = FLs; FL = FLs
    em = eps_min_of(MSUN / M_P, d, d)
    nef_list.append(math.log(1 / em)); tim_list.append(math.log(1 / em) / kk_s)
a4.semilogx(Es / EV, nef_list, "o-", color=S1)
a4.set_xlabel("energy of the infalling quantum [eV]"); a4.set_ylabel("e-folds before the floor stops the inflation", color=S1)
a4b = a4.twinx(); a4b.grid(False)
a4b.semilogx(Es / EV, tim_list, "s--", color=S2)
a4b.set_yscale("log"); a4b.set_ylabel("time [s]", color=S2)
a4.set_title("Solar-mass hole: about 30–460 e-folds, always\nwithin ~1e-54 s, whatever the quantum energy")
save_fig(fig, NAME, "overview")
plt.close(fig)

rep(f"\n[runtime] {time.time() - T0:.1f} s")
rep.save()
