"""
r69 - Does a medium with a maximum density make a collapsing star bounce into a white hole?
      (standalone note: research/E64_bounce_of_a_maximum_density_medium.md; follows E62/r67, proposed agenda Q9)

Shivam (2026-12-13), after E62: "let's continue to explore, research and brainstorm until we land on specific and clear
final results."  E62 left one version of his white-hole idea alive: the black hole turns white AT THE SAME PLACE, LATER
(a bounce).  The guess was: a conserved substrate with a maximum density cannot keep flowing in, so it must bounce.

  P1  Can a hard core of matter (any pressure, p = w rho) stop collapse in GR?  (homogeneous ball; exact)
  P2  A lattice medium: the variable conjugate to volume lives on a circle (a Brillouin zone), so its compression rate is
      bounded.  Derive the effective flow law (sympy): H^2 = (8 pi G/3) rho (1 - rho/rho_c).  This is the loop-quantum-
      cosmology 'polymer' result (Ashtekar, Pawlowski & Singh 2006; Taveras 2008) read as a lattice substrate.
  P3  Collapse of a dust ball (Oppenheimer-Snyder) with that law: exact bounce solution; with pressure, numerically.
  P4  Outside the ball: the river law becomes r u^2 = 2GM (1 - rho_mean/rho_c); the exterior is
      f(r) = 1 - 2M/r + beta M^2/r^4 (Lewandowski, Ma & Yang 2023).  sympy check that the ball's surface rides it.
      Horizons, bounce radius, smallest black hole.
  P5  Stability: the inner horizon's surface gravity (mass inflation again) and what that implies.
Planck units (G = c = hbar = 1) unless SI is stated.  Runs in a few seconds; needs sympy, numpy, scipy, matplotlib.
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
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from lab import G0, c, hbar  # noqa: E402

NAME = "r69_bounce_of_a_maximum_density_medium"
rep = Report(NAME)
T0 = time.time()
style(plt)

MSUN = 1.98841e30
L_P = math.sqrt(hbar * G0 / c**3)
T_P = L_P / c
M_P = math.sqrt(hbar * c / G0)
RHO_P = M_P / L_P**3
GAMMA_BI = 0.2375            # Barbero-Immirzi parameter (black-hole entropy counting; Meissner 2004)

# ==========================================================================================================================
rep.section("P1  Can matter pressure alone stop a collapse in GR?  (homogeneous ball, p = w rho)")
H, rho, w, Gs = sp.symbols("H rho w G", real=True)
rep("GR flow law for a homogeneous ball (marginally bound): H^2 = (8 pi G/3) rho,  continuity: drho/dt = -3 H rho (1+w).")
rep("A bounce needs H to pass through zero.  H = 0 requires rho = 0.  For any w > -1, rho grows during collapse, so")
rep("H^2 = (8 pi G/3) rho > 0 never vanishes: no bounce, for ANY stiffness, even w = 1 (the stiffest causal matter).")
rep("  [exact; the general statement is Penrose's 1965 singularity theorem: once a trapped surface forms, matter obeying")
rep("   the null energy condition cannot prevent a singularity.]  So 'a hard incompressible core' does NOT bounce in GR:")
rep("   pressure itself gravitates.  A bounce needs the MEDIUM's own flow law to change, not just the matter.")

# ==========================================================================================================================
rep.section("P2  A lattice medium has a bounded compression rate -> effective flow law with a maximum density")
v, b, lam, gam, Mdust = sp.symbols("v b lambda gamma M_d", positive=True)
# volume v and its conjugate b (b ~ gamma * H classically), Poisson bracket {b, v} = 4 pi G gamma
C_cl = -3 * v * b**2 / (8 * sp.pi * Gs * gam**2) + Mdust                    # classical constraint (dust energy M_d)
C_lat = -3 * v * sp.sin(lam * b)**2 / (8 * sp.pi * Gs * gam**2 * lam**2) + Mdust   # lattice: b only via e^{i lam b}


def flow(Cfun):
    vdot = -4 * sp.pi * Gs * gam * sp.diff(Cfun, b)       # vdot = {v, C}
    Hh = sp.simplify(vdot / (3 * v))
    return Hh


H_cl, H_lat = flow(C_cl), flow(C_lat)
rep("Classical: H =", H_cl, "; on the constraint b^2 = 8 pi G gamma^2 rho/3  ->  H^2 = 8 pi G rho/3 (GR).")
rep("Lattice:   H =", sp.simplify(H_lat))
rhoc = sp.symbols("rho_c", positive=True)
# on the constraint: sin^2(lam b) = rho/rho_c with rho_c = 3/(8 pi G gamma^2 lam^2), rho = M_d / v
s2 = sp.symbols("s2", positive=True)   # s2 = sin^2(lam b)
H2_lat = sp.simplify((H_lat**2).rewrite(sp.sin).subs(sp.sin(2 * lam * b)**2, 4 * s2 * (1 - s2)))
H2_lat = sp.simplify(sp.expand_trig(H_lat**2).subs(sp.cos(lam * b)**2, 1 - sp.sin(lam * b)**2).subs(sp.sin(lam * b)**2, s2))
rho_c_expr = 3 / (8 * sp.pi * Gs * gam**2 * lam**2)
target = 8 * sp.pi * Gs / 3 * (s2 * rho_c_expr) * (1 - s2)       # with rho = s2 * rho_c
rep("H^2 on the constraint minus (8 pi G/3) rho (1 - rho/rho_c), with rho = rho_c sin^2(lam b):",
    sp.simplify(H2_lat - target))
rep("  -> exact.  rho_c = 3 / (8 pi G gamma^2 lambda^2).  As lambda -> 0 (continuum medium) rho_c -> infinity and GR returns.")
rep("  Medium reading: on a lattice of spacing ~lambda, a 'momentum' only enters through shifts e^{i lambda b}, so it lives on a")
rep("  circle (Brillouin zone) -- like a phonon's maximum frequency.  The compression rate H is bounded:")
rep("  H_max^2 = 2 pi G rho_c / 3, reached at rho = rho_c/2.  Bounded compression rate  <=>  maximum density.")
rep("  [established in loop quantum cosmology (Ashtekar, Pawlowski & Singh 2006; Taveras 2008); the lattice-substrate reading")
rep("   is ours.  The same law follows from 'limiting curvature' mimetic gravity, a theory with a preferred time field")
rep("   (Chamseddine & Mukhanov 2017) -- the khronon of E60.]")
rho_c_LQC = math.sqrt(3) / (32 * math.pi**2 * GAMMA_BI**3)       # Planck units, LQC area-gap value
rep(f"  LQC value (area gap, gamma = {GAMMA_BI}): rho_c = sqrt(3)/(32 pi^2 gamma^3) = {rho_c_LQC:.4f} rho_P"
    f" = {rho_c_LQC*RHO_P:.3g} kg/m^3  (nuclear: 2.3e17 kg/m^3)")

# ==========================================================================================================================
rep.section("P3  Collapse of a dust ball (Oppenheimer-Snyder) in the lattice medium")
tau = sp.symbols("tau", real=True)
rho_cl = 1 / (6 * sp.pi * Gs * tau**2)
rho_b = rhoc / (1 + 6 * sp.pi * Gs * rhoc * tau**2)
for name, rr_, law in [("classical rho = 1/(6 pi G tau^2)", rho_cl, lambda r_: 8 * sp.pi * Gs / 3 * r_),
                       ("bounce   rho = rho_c/(1 + 6 pi G rho_c tau^2)", rho_b,
                        lambda r_: 8 * sp.pi * Gs / 3 * r_ * (1 - r_ / rhoc))]:
    Hh = -sp.diff(rr_, tau) / (3 * rr_)          # dust: rho ~ a^-3, H = adot/a
    rep(f"  {name}: H^2 - law = {sp.simplify(Hh**2 - law(rr_))}")
rep("  The bounce solution is symmetric in tau: the ball contracts, reaches rho_c at tau = 0, and re-expands --")
rep("  the time-reverse of a black-hole collapse is a white-hole explosion, at the same place.")
dtau_b = 1 / math.sqrt(6 * math.pi * rho_c_LQC)
rep(f"  Width of the bounce in the ball's own time: 1/sqrt(6 pi G rho_c) = {dtau_b:.3f} t_P = {dtau_b*T_P:.3g} s,"
    " whatever the mass.")


def collapse(wv, effective, tau_end=60.0):
    """d rho/dtau = +3|H| rho(1+w) while collapsing; H^2 from the law; integrate in units rho_c = 1, G = 1."""
    def law(r_):
        return 8 * math.pi / 3 * r_ * ((1 - r_) if effective else 1.0)

    def f(t, y):
        r_, sgn = y[0], y[1]
        h = math.sqrt(max(law(r_), 0.0))
        return [sgn * 3 * h * r_ * (1 + wv), 0.0]

    def hit(t, y):
        return y[0] - (1 - 1e-9) if effective else y[0] - 1e6
    hit.terminal = True
    rho0 = 1e-3
    s1 = solve_ivp(f, [0, tau_end], [rho0, 1.0], events=hit, max_step=1e-3, rtol=1e-10)
    tb = s1.t[-1]
    if not effective:
        return s1.t - tb, s1.y[0]
    s2_ = solve_ivp(f, [tb, 2 * tb], [s1.y[0][-1] * (1 - 1e-9), -1.0], max_step=1e-3, rtol=1e-10)
    return np.concatenate([s1.t, s2_.t]) - tb, np.concatenate([s1.y[0], s2_.y[0]])


curves = {}
for wv in [0.0, 1 / 3, 1.0]:
    tt, rr = collapse(wv, True)
    curves[wv] = (tt, rr)
    rep(f"  w = {wv:.3f}: bounces at rho = {rr.max():.6f} rho_c, symmetric re-expansion "
        f"(rho at +/-0.3 t: {np.interp(-0.3, tt, rr):.4f} / {np.interp(0.3, tt, rr):.4f})")
tt_cl, rr_cl = collapse(0.0, False)

# ==========================================================================================================================
rep.section("P4  Outside the ball: the modified river law and its horizons")
r, M, beta, R = sp.symbols("r M beta R", positive=True)
f_ext = 1 - 2 * M / r + beta * M**2 / r**4
rep("Ball surface (areal radius R, dust, marginally bound): Rdot^2 = (2M/R)(1 - rho/rho_c), rho = 3M/(4 pi R^3).")
Rdot2 = 2 * M / R * (1 - (3 * M / (4 * sp.pi * R**3)) / rhoc)
rep("A radial E=1 geodesic of ds^2 = -f dt^2 + dr^2/f + r^2 dOmega^2 has Rdot^2 = 1 - f(R).  With beta = 3/(2 pi rho_c):")
rep("  residual =", sp.simplify((1 - f_ext.subs(r, R)).subs(beta, 3 / (2 * sp.pi * rhoc)) - Rdot2))
rep("  -> the exterior is f(r) = 1 - 2M/r + beta M^2/r^4, beta = 3/(2 pi rho_c).  In river form (E53):")
rep("     r u^2 = 2 G M (1 - rho_mean(r)/rho_c),  rho_mean(r) = 3M/(4 pi r^3).")
rep("     The inflow slows where the mean enclosed density nears rho_c and reverses inside: a whirlpool with a floor.")
beta_LQC = 3 / (2 * math.pi * rho_c_LQC)
rep(f"  LQC: beta = 16 sqrt(3) pi gamma^3 = {16*math.sqrt(3)*math.pi*GAMMA_BI**3:.4f}; from rho_c: {beta_LQC:.4f} l_P^2 "
    "(Lewandowski, Ma & Yang, PRL 130, 101501 (2023))")

# horizons
r_s = sp.symbols("x", positive=True)
fmin_r = sp.solve(sp.diff(f_ext, r), r)
rep("  df/dr = 0 at r^3 = 2 beta M;  f there = 1 - 3M/(2r);  horizons vanish when that is > 0:")
M_min = math.sqrt(16 * beta_LQC / 27)
rep(f"  smallest black hole: M_min = sqrt(16 beta/27) = {M_min:.4f} m_P = {M_min*M_P:.3g} kg.  Lighter collapsed objects have")
rep("  no horizon at all: horizonless Planck-scale remnants (cf. Rovelli & Vidotto's white-hole remnants as dark matter).")


def horizons(Mv, bv=beta_LQC):
    fn = lambda x: 1 - 2 * Mv / x + bv * Mv**2 / x**4  # noqa: E731
    rmin = (2 * bv * Mv) ** (1 / 3)
    if fn(rmin) >= 0:
        return None, None
    return brentq(fn, rmin, 2 * Mv + 1), brentq(fn, 1e-6 * rmin, rmin)


rep("\n  mass                 r+ [l_P or m]          r- (inner)             bounce radius r_b      r-/r_b")
for name, Mv in [("2 m_P", 2.0), ("1e3 m_P", 1e3), ("1e23 kg (bouncing today)", 1e23 / M_P), ("1 Msun", MSUN / M_P),
                 ("Sgr A*", 4.297e6 * MSUN / M_P)]:
    rp, rm = horizons(Mv)
    rb = (3 * Mv / (4 * math.pi * rho_c_LQC)) ** (1 / 3)
    rep(f"  {name:24s} {rp*L_P:.4g} m   {rm*L_P:.4g} m   {rb*L_P:.4g} m   {rm/rb:.6f}")
rep("  For any large hole the inner horizon sits at the bounce radius (r- -> r_b, since r_b^3 = beta M/2).")
rep("  A solar-mass star bounces at ~1e-22 m: far below a proton (8e-16 m), far above the Planck length.")

# ==========================================================================================================================
rep.section("P5  Stability: the inner horizon again")
rep("  f'(r-) -> -6M/r-^2 for large M, so kappa_- = 3M/r-^2 = 3 M^(1/3) (2/beta)^(2/3)  [Planck units]")
for name, Mv in [("1 Msun", MSUN / M_P), ("Sgr A*", 4.297e6 * MSUN / M_P)]:
    rp, rm = horizons(Mv)
    km = abs(-2 * Mv / rm**2 * (-1) - 4 * beta_LQC * Mv**2 / rm**5) / 2      # |f'(r-)|/2
    kp = abs(2 * Mv / rp**2 - 4 * beta_LQC * Mv**2 / rp**5) / 2
    rep(f"  {name}: kappa+ = {kp:.3g}/t_P (e-fold {1/kp*T_P:.3g} s);  kappa- = {km:.3g}/t_P (e-fold {1/km*T_P:.3g} s)")
rep("  Anything that falls in after the star is blueshifted at r- by one e-fold every ~1e-57 s (solar mass): this")
rep("  'regular' black hole has the same mass-inflation problem as Kerr (Carballo-Rubio, Di Filippo, Liberati, Pacilio &")
rep("  Visser, JHEP 07 (2018) 023).  The steady, eternal version (white hole in a NEW universe after an infinite chain of")
rep("  horizons) is therefore unstable.  What survives: the bounce must happen FAST compared with the build-up, i.e. a")
rep("  short black-hole phase followed by a white-hole explosion in OUR universe (Barcelo, Carballo-Rubio & Garay 2016;")
rep("  single-region geometry: Han, Rovelli & Soltani 2023).  The outside delay is then set by quantum effects at the")
rep("  outer horizon (tau ~ M^2 estimate, E62), not by this classical metric.  [open]")

# ==========================================================================================================================
fig, ax = plt.subplots(2, 2, figsize=(12, 10.5))
fig.subplots_adjust(hspace=0.33)
a1 = ax[0, 0]
for wv, col, lab in [(0.0, S1, "dust (w = 0)"), (1 / 3, S2, "radiation (w = 1/3)"), (1.0, S3, "stiffest matter (w = 1)")]:
    tt, rr = curves[wv]
    a1.plot(tt, rr, color=col, label=f"lattice medium, {lab}")
m = rr_cl < 3
a1.plot(tt_cl[m], rr_cl[m], color=INK_2, ls="--", lw=1.4, label="GR (dust): density diverges")
a1.axhline(1, color=MUTED, ls=":", lw=1); a1.text(-1.9, 1.04, "maximum density ρ_c", fontsize=8, color=INK_2)
a1.set_xlim(-2, 2); a1.set_ylim(0, 1.6)
a1.set_xlabel("ball's own time [1/√(Gρ_c)]  (0 = bounce)"); a1.set_ylabel("density / ρ_c")
a1.legend(fontsize=8, loc="upper right")
a1.set_title("A collapsing ball in a medium with a maximum density\nbounces: black-hole collapse turns into a white-hole explosion")

a2 = ax[0, 1]
x = np.geomspace(0.5, 1e4, 1000)
for Mv, col in [(10.0, S1), (1e3, S2), (1e6, S3)]:
    rb = (3 * Mv / (4 * math.pi * rho_c_LQC)) ** (1 / 3)
    rr_ = x * rb
    u2 = 2 * Mv / rr_ * (1 - (rb / rr_) ** 3)
    a2.plot(x, np.sign(u2) * np.abs(u2), color=col, label=f"M = {Mv:.0e} m_P")
a2.axhline(1, color=MUTED, ls="--", lw=1); a2.text(2000, 0.45, "u = c: horizon", fontsize=8, color=INK_2)
a2.axhline(0, color=MUTED, lw=0.8)
a2.axvline(1, color=MUTED, ls=":", lw=1); a2.text(1.1, -30, "r = r_b (bounce radius)", fontsize=8, color=INK_2)
a2.set_xscale("log"); a2.set_yscale("symlog", linthresh=1)
a2.set_xlabel("r / r_b"); a2.set_ylabel("u²/c² = (2GM/rc²)(1 − ρ_mean/ρ_c)")
a2.legend(fontsize=8, loc="upper right")
a2.set_title("The river of space with a floor: inflow stops at r_b\n(u² < 0 inside: repulsion, no inflow possible)")

a3 = ax[1, 0]
Ms = np.geomspace(M_min * 1.0001, 1e40, 400)
hp, hm = zip(*[horizons(mv) for mv in Ms])
a3.loglog(Ms * M_P, np.array(hp) * L_P, color=S1, label="outer horizon r+ (≈ 2GM/c²)")
a3.loglog(Ms * M_P, np.array(hm) * L_P, color=S2, label="inner horizon r- (= bounce radius)")
a3.axvline(M_min * M_P, color=MUTED, ls=":", lw=1)
a3.text(M_min * M_P * 3, 1e-2, f"no horizon below\n{M_min*M_P:.1e} kg", fontsize=8, color=INK_2)
a3.axvline(MSUN, color=MUTED, ls=":", lw=1); a3.text(MSUN * 1.6, 1e-30, "1 Msun", fontsize=8, color=INK_2)
a3.axhline(8.4e-16, color=MUTED, ls="--", lw=1); a3.text(1e-6, 2e-15, "proton radius", fontsize=8, color=INK_2)
a3.set_xlabel("mass [kg]"); a3.set_ylabel("radius [m]")
a3.legend(fontsize=8, loc="lower right")
a3.set_title("Two horizons; the inner one is where matter bounces")

a4 = ax[1, 1]
km_list, kp_list = [], []
for mv in Ms:
    rp, rm = horizons(mv)
    km_list.append(abs(2 * mv / rm**2 - 4 * beta_LQC * mv**2 / rm**5) / 2)
    kp_list.append(abs(2 * mv / rp**2 - 4 * beta_LQC * mv**2 / rp**5) / 2)
a4.loglog(Ms * M_P, T_P / np.array(kp_list), color=S1, label="outer horizon 1/κ+ (sets Hawking temperature)")
a4.loglog(Ms * M_P, T_P / np.array(km_list), color=S2, label="inner horizon 1/κ− (mass-inflation e-fold)")
a4.axhline(T_P, color=MUTED, ls="--", lw=1); a4.text(1e30, T_P * 3, "Planck time", fontsize=8, color=INK_2)
a4.set_xlabel("mass [kg]"); a4.set_ylabel("e-folding time [s]")
a4.legend(fontsize=8, loc="upper left")
a4.set_title("The inner horizon blueshifts infalling light within\n~1e-57 s for a solar mass: the bounce must be fast")
save_fig(fig, NAME, "overview")
plt.close(fig)

rep(f"\n[runtime] {time.time() - T0:.1f} s")
rep.save()
