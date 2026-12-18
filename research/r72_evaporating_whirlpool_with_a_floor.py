"""
r72 - What happens to the whirlpool as the hole evaporates?  Does the horizon ever let the matter out?
      (standalone note: research/E67_evaporating_whirlpool_with_a_floor.md; follows E66, agenda Q9c)

E66: right after the bounce the matter sits inside the inner horizon, and the river of space (flowing inward faster than light
between r_- and r_+) holds it in.  The only classical way for it to reach our space is for the horizons to go away.  Hawking
evaporation shrinks the mass.  With the density floor of E64 the hole has two horizons that approach each other.

  P1  Fastest river speed u_max(M) of the exterior with a floor, exactly: u_max/c = (M/M_min)^(1/3).  A horizon exists
      if and only if M > M_min = sqrt(16 beta/27) = 0.83 m_P.  (sympy)
  P2  Evaporation with the floor: Hawking temperature from the surface gravity of the outer horizon, photon-only emission
      (Stefan-Boltzmann from the horizon: P = (pi^3/15) r_+^2 T^4, which reproduces 1/(15360 pi M^2) at large M).
      Time to evaporate from M0 down to M_min + Delta; power-law tail near M_min.
  P3  The mass of the remnant the semiclassical flow approaches, and the time budget for a solar-mass hole.
  P4  What this does to the river: u at fixed radius during the evaporation.
Planck units (G = c = hbar = k_B = 1) unless SI is stated.  Runs in about 15 s; needs sympy, numpy, scipy, matplotlib.
"""
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from lab import G0, c, hbar  # noqa: E402

NAME = "r72_evaporating_whirlpool_with_a_floor"
rep = Report(NAME)
T0 = time.time()
style(plt)

MSUN = 1.98841e30
YR = 3.15576e7
L_P = math.sqrt(hbar * G0 / c**3)
T_P = L_P / c
M_P = math.sqrt(hbar * c / G0)
RHO_C = math.sqrt(3) / (32 * math.pi**2 * 0.2375**3)     # LQC critical density, Planck units (E64)
BETA = 3 / (2 * math.pi * RHO_C)                          # 1.1663 (E64)
M_MIN = math.sqrt(16 * BETA / 27)

# ==========================================================================================================================
rep.section("P1  The fastest river speed, and when the horizon disappears (exact)")
r, M, beta = sp.symbols("r M beta", positive=True)
f = 1 - 2 * M / r + beta * M**2 / r**4
u2 = sp.simplify(1 - f)
rep("River with a floor: u^2 = 1 - f(r) =", u2, " (E64: equals (2M/r)(1 - rho_mean/rho_c) with beta = 3/(2 pi rho_c))")
rm = sp.solve(sp.diff(u2, r), r)
rm = [s_ for s_ in rm if s_.is_positive][0]
umax2 = sp.simplify(u2.subs(r, rm))
Mmin_s = sp.solve(sp.Eq(umax2, 1), M)[0]
rep("  fastest point r_m =", rm, "  u_max^2 =", umax2)
rep("  u_max = 1 at M =", sp.simplify(Mmin_s), f"= sqrt(16 beta/27) = {M_MIN:.4f} m_P = {M_MIN*M_P:.3g} kg")
check = sp.simplify(umax2 - (M / sp.sqrt(16 * beta / 27)) ** sp.Rational(2, 3))
rep("  u_max^2 - (M/M_min)^(2/3) =", check, " ->  u_max/c = (M/M_min)^(1/3)")
rep("  So a horizon (a place where the river outruns light) exists if and only if M > M_min.  For M < M_min the river is slower")
rep("  than light everywhere: matter can move outward through the whole region, nothing is trapped.")
rep(f"  1 Msun: u_max/c = {(MSUN/M_P/M_MIN)**(1/3):.3g};  the river must lose all but a Planck mass before the trapping ends.")

# ==========================================================================================================================
rep.section("P2  Evaporation with the floor: temperature, power, time")


def horizons(Mv):
    rmv = (2 * BETA * Mv) ** (1 / 3)
    rp = brentq(lambda x: 1 - 2 * Mv / x + BETA * Mv**2 / x**4, rmv, 2 * Mv + 2, xtol=1e-14 * rmv, rtol=1e-14)
    rb_ = (BETA * Mv / 2) ** (1 / 3)
    rminus = brentq(lambda x: 1 - 2 * Mv / x + BETA * Mv**2 / x**4, 0.3 * rb_, rmv, xtol=1e-14 * rmv, rtol=1e-14)
    return rp, rminus


def temperature(Mv):
    rp, _ = horizons(Mv)
    return (2 * Mv / rp**2 - 4 * BETA * Mv**2 / rp**5) / (4 * math.pi)


def power(Mv):
    rp, _ = horizons(Mv)
    return math.pi**3 / 15 * rp**2 * temperature(Mv) ** 4


rep("T = f'(r_+)/4pi;  P = (pi^3/15) r_+^2 T^4  (photons, blackbody from the horizon; = 1/(15360 pi M^2) for Schwarzschild).")
for Mv in [1e3, 1e6]:
    rep(f"  large-M check, M = {Mv:.0e}: P*15360*pi*M^2 = {power(Mv)*15360*math.pi*Mv**2:.5f},  T*8*pi*M = {temperature(Mv)*8*math.pi*Mv:.5f}")
rep(f"\n  M/M_min    r_-/r_+      T/T_Schwarzschild     P / P_Schwarzschild")
for ratio in [100, 10, 3, 1.5, 1.1, 1.01, 1.0001]:
    Mv = ratio * M_MIN
    rp, rmn = horizons(Mv)
    rep(f"  {ratio:8.4f}   {rmn/rp:.6f}   {temperature(Mv)*8*math.pi*Mv:.4g}            {power(Mv)*15360*math.pi*Mv**2:.4g}")
rep("  Near M_min the two horizons merge (r_-/r_+ -> 1) and the temperature goes to zero: the hole cools as it shrinks.")


def build_time_grid(M0, npts=6000, dmin=1e-10):
    """t(M) from M0 down to M_min + dmin: integrate dt = dM / P on a log grid of Delta = M - M_min."""
    d_hi = M0 - M_MIN
    lg = np.linspace(math.log(d_hi), math.log(dmin), npts)
    Ds = np.exp(lg)
    g = np.array([d / power(M_MIN + d) for d in Ds])       # dt = Delta/P  d ln(Delta)  (note dlnD < 0 along the grid)
    t = np.concatenate([[0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * (lg[:-1] - lg[1:]))])
    return Ds, t


trajs = {}
for M0 in [10.0, 100.0, 1000.0]:
    Ds, t = build_time_grid(M0)
    trajs[M0] = (Ds, t)
rep("\nTime to evaporate from M0 to M_min + Delta (Planck units), against the Schwarzschild total 5120 pi M0^3:")
rep("   M0     5120 pi M0^3    t(Delta=0.1)    t(Delta=1e-3)   t(Delta=1e-6)   t(Delta=1e-9)")
for M0, (Ds, t) in trajs.items():
    def tt(d):
        return float(np.interp(math.log(d), np.log(Ds)[::-1], t[::-1]))
    rep(f"  {M0:6.0f}  {5120*math.pi*M0**3:12.4g}  {tt(0.1):12.4g}  {tt(1e-3):12.4g}  {tt(1e-6):12.4g}  {tt(1e-9):12.4g}")
def A_of(d):
    return d**2 / power(M_MIN + d)


rep("\nTail law near M_min: dM/dt = -P with P ~ Delta^2 / A, so Delta ~ A / t.  A(Delta) = Delta^2 / P:")
for d in [1e-1, 1e-2, 1e-3, 1e-5, 1e-7]:
    rep(f"  Delta = {d:.0e}:  A = {A_of(d):.4g}")
A_tail = A_of(1e-7)
rep(f"  A -> {A_tail:.4g} (Planck units).  The approach to M_min is a power law in time: Delta ~ A/t.  A semiclassical hole")
rep("  never reaches M_min in finite time.  What it reaches: a cold, nearly extremal, Planck-mass object.")
rep("  (Same behaviour as in Hayward, PRL 96, 031103 (2006): regular black holes evaporate toward a cold remnant.)")
d_star = brentq(lambda d: temperature(M_MIN + d) - d, 1e-12, 1.0, xtol=1e-16)
rep(f"\n  Where the smooth tail stops being valid: a typical emitted quantum has energy ~ T.  T(Delta) = Delta at")
rep(f"  Delta* = {d_star:.3g} m_P  (T = {temperature(M_MIN + d_star):.3g}).  Below that, one quantum can carry away more than the")
rep(f"  mass left above M_min, and the hole can step to M < M_min, where no horizon exists.  The time to reach Delta* is")
rep(f"  A/Delta* = {A_tail/d_star:.3g} t_P: Planck-scale.  [semiclassical estimate; the step itself is quantum gravity]")

# ==========================================================================================================================
rep.section("P3  Time budget for a solar-mass hole")
H_L = 67.4e3 / 3.0857e22 * math.sqrt(0.685)
T_H = hbar * c**3 / (8 * math.pi * G0 * MSUN * 1.380649e-23)
t_wait = math.log(2.7255 / T_H) / H_L
M_sun_pl = MSUN / M_P
t_evap = 5120 * math.pi * M_sun_pl**3 * T_P
t_tail = A_tail / d_star * T_P              # time to reach Delta* from the tail law A/Delta
t_rem = M_sun_pl**5 * T_P                  # published remnant lifetime estimate ~ M^5 (arXiv:2504.05492)
rep(f"  1 Msun = {M_sun_pl:.3g} m_P")
rep(f"  wait for the CMB to cool below T_H = {T_H:.3g} K:           {t_wait/YR:10.3g} yr")
rep(f"  Hawking evaporation, 5120 pi M^3:                          {t_evap/YR:10.3g} yr")
rep(f"  extra tail to Delta* (where one quantum can end it):      {t_tail:10.3g} s = {t_tail/YR:.3g} yr")
rep(f"  published remnant lifetime estimate ~ M^5:                 {t_rem/YR:10.3g} yr   (arXiv:2504.05492; not derived here)")
rep("  The tail is a Planck-scale afterthought next to the M^3 evaporation time: the exterior delay is the M^3 law of E66")
rep("  (plus the wait for the CMB to cool).  By then all but about a Planck mass has left as Hawking radiation; the 'white hole'")
rep("  releases at most a Planck-mass remnant, not the star.  [semiclassical model]")

# ==========================================================================================================================
rep.section("P4  The river during evaporation")
M0 = 1000.0
rb0 = (BETA * M0 / 2) ** (1 / 3)
rep("River speed at fixed radius r = 3 r_b(M0) as the mass shrinks (u^2 = (2M/r)(1 - BETA M/(2 r^3)) = 1 - f):")
for fr in [1.0, 0.5, 0.2, 0.05, 0.01]:
    Mv = max(fr * M0, M_MIN * 1.0001)
    rr_ = 3 * rb0
    uu = math.sqrt(max(2 * Mv / rr_ - BETA * Mv**2 / rr_**4, 0))
    rp, rmn = horizons(Mv) if Mv > M_MIN else (float('nan'), float('nan'))
    rep(f"  M = {Mv:8.2f}:  u(3 r_b0)/c = {uu:.3f},  r_+ = {rp:.3f}, r_- = {rmn:.3f}")
rep("  The river weakens as the hole shrinks; it never reverses.  It stays above c at some radius until M < M_min.  The smooth")
rep("  Hawking flow only approaches M_min; the last step (through M_min) is a single quantum event (Delta < Delta*).")

# ==========================================================================================================================
fig, ax = plt.subplots(2, 2, figsize=(12.5, 10.5))
fig.subplots_adjust(hspace=0.34, wspace=0.32)

a1 = ax[0, 0]
Ms = np.geomspace(0.3, 1e6, 400)
a1.loglog(Ms, (Ms / M_MIN) ** (1 / 3), color=S1)
a1.axhline(1, color=MUTED, ls="--", lw=1); a1.axvline(M_MIN, color=S2, ls=":", lw=1.2)
a1.text(M_MIN * 1.1, 40, f"M_min = {M_MIN:.2f} m_P\n= {M_MIN*M_P:.1e} kg", fontsize=8, color=S2)
a1.text(1.5e3, 1.15, "river speed = c", fontsize=8, color=INK_2)
a1.text(0.32, 0.45, "river slower than light everywhere:\nno horizon", fontsize=8, color=INK_2)
a1.text(200, 0.42, "horizon exists above M_min\n(river outruns light somewhere)", fontsize=8, color=INK_2)
a1.set_ylim(0.3, 300)
a1.set_xlabel("black hole mass [Planck masses]"); a1.set_ylabel("fastest river speed, u_max / c")
a1.set_title("The horizon exists only above M_min:\nu_max/c = (M/M_min)^(1/3)")

a2 = ax[0, 1]
Mgrid = M_MIN * np.concatenate([np.geomspace(1.00001, 1.1, 150), np.geomspace(1.1, 1e4, 300)])
Tr = [temperature(m) * 8 * math.pi * m for m in Mgrid]
a2.semilogx(Mgrid / M_MIN, Tr, color=S1, label="T / T_Schwarzschild")
a2.semilogx(Mgrid / M_MIN, [horizons(m)[1] / horizons(m)[0] for m in Mgrid], color=S2, label="r_- / r_+")
a2.axhline(1, color=MUTED, ls="--", lw=1)
a2.set_xlabel("M / M_min"); a2.set_ylabel("ratio")
a2.legend(fontsize=8, loc="center right")
a2.set_title("As the hole shrinks its two horizons merge\nand the temperature falls to zero")

a3 = ax[1, 0]
for (M0_, (Ds, t)), col in zip(trajs.items(), [S1, S2, S3]):
    a3.loglog(t[1:], Ds[1:] + M_MIN, color=col, label=f"M₀ = {M0_:.0f} m_P")
tt_ = np.geomspace(1e5, 1e14, 50)
a3.loglog(tt_, M_MIN + A_tail / tt_, color=MUTED, ls="--", lw=1, label="M_min + A/t tail")
a3.axhline(M_MIN, color=MUTED, ls=":", lw=1)
a3.set_xlim(1e3, 1e16); a3.set_ylim(0.7, 1500)
a3.set_xlabel("time [Planck times]"); a3.set_ylabel("mass [Planck masses]")
a3.legend(fontsize=8, loc="lower left")
a3.set_title("Evaporation never reaches M_min in finite time:\nit slows into a power-law tail")

a4 = ax[1, 1]
labels = ["CMB must cool\n(1 Msun)", "Hawking\nevaporation", "tail to \u0394*\n(quantum step)", "remnant lifetime\n(published ~M\u2075)"]
vals = [t_wait / YR, t_evap / YR, t_tail / YR, t_rem / YR]
a4.bar(range(4), vals, color=[S3, S2, S1, MUTED], alpha=0.9)
a4.set_yscale("log"); a4.set_ylim(1e-50, 1e170)
for i, vv in enumerate(vals):
    a4.text(i, vv * 20, f"{vv:.0e} yr", ha="center", fontsize=8)
a4.set_xticks(range(4)); a4.set_xticklabels(labels, fontsize=8)
a4.set_ylabel("time [yr]")
a4.set_title("Solar-mass hole: the M³ evaporation dominates;\nthe approach to the remnant is negligible")
save_fig(fig, NAME, "overview")
plt.close(fig)

rep(f"\n[runtime] {time.time() - T0:.1f} s")
rep.save()
