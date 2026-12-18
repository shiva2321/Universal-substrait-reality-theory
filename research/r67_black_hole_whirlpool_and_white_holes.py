"""
r67 - Is a black hole a whirlpool in the medium, with a white hole on its other side?
      (standalone note: research/E62_black_hole_whirlpool_and_white_holes.md)

Shivam (2026-12-13): "black holes are not a tear in reality; they wrap space/time around the singularity, a whirlpool inside
the water (not on the surface), so things behind them can be seen if their light is curved round the horizon; they move, so
they are not tears; on the other end there is a white hole in the same place as the singularity, spitting out raw energy and
radiation that we can't see because its light can't pass the event horizon."  Inspiration: Veritasium, "Something Strange
Happens When You Follow Einstein's Math" (2024).

Parts (G = c = 1 unless SI is stated):
  P1  Kerr as a whirlpool: the river of space falling from rest (E = 1, L = 0) into a spinning hole, in ingoing Kerr
      coordinates (smooth through the horizon).  Exact twist law (sympy-checked), streamlines, total twist, horizon spin rate.
  P2  A real water whirlpool: the draining-bathtub acoustic metric (Visser 1998).  Sonic horizon + ergoregion; what the drain
      pipe corresponds to.
  P3  "Things behind can be seen": light rays from behind a Schwarzschild hole; capture impact parameter; shadow size vs the
      Event Horizon Telescope with masses measured independently (stars / GRAVITY).
  P4  The white hole of the eternal (Kruskal) solution: where it sits; the Einstein-Rosen throat pinching off; an
      Oppenheimer-Snyder collapsing star removes it.
  P5  White-hole instability (Eardley 1974): survival time estimate against CMB photons falling in.
  P6  Kerr inner horizon (where the "tunnel to a white hole" would be): mass inflation e-folding times.
  P7  Timescales: Hawking evaporation (M^3) vs black-to-white bounce (Haggard-Rovelli, 4 k M^2) vs the age of the universe.
Runs in about 3 s; needs sympy, numpy, scipy, matplotlib.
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
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from lab import G0, c, hbar  # noqa: E402

NAME = "r67_black_hole_whirlpool_and_white_holes"
rep = Report(NAME)
T0 = time.time()
style(plt)

MSUN = 1.98841e30            # kg (IAU 2015 nominal GM_sun / G)
PC = 3.085677581e16          # m
KB = 1.380649e-23            # J/K
YR = 3.15576e7               # s
GM_C2_SUN = G0 * MSUN / c**2  # m
UAS = math.pi / 180 / 3600 * 1e-6
T_P = math.sqrt(hbar * G0 / c**5)
M_P = math.sqrt(hbar * c / G0)
AGE = 13.787e9 * YR          # Planck 2018

# ==========================================================================================================================
rep.section("P1  Kerr as a whirlpool: the river of space falling into a spinning hole")
r, a, M = sp.symbols("r a M", positive=True)
Delta = r**2 - 2 * M * r + a**2
# equatorial Kerr geodesic, E = 1, L = 0 (falls from rest at infinity with no angular momentum: the 'river')
R_pot = ((r**2 + a**2))**2 - Delta * (r**2 + a**2)
rep("Radial potential R(r) for E=1, L=0:  R - (r^2+a^2)*2Mr =", sp.simplify(R_pot - (r**2 + a**2) * 2 * M * r))
s = sp.sqrt(2 * M * r * (r**2 + a**2))
drdtau = -s / r**2
dphidtau_BL = a * 2 * M * r / (Delta * r**2)          # Boyer-Lindquist phi: diverges at the horizon
dphit_dr = (dphidtau_BL + a / Delta * drdtau) / drdtau   # ingoing Kerr phi~ = phi + int a/Delta dr
claim = 2 * M * a * r / (s * (2 * M * r + s))
chk = sp.simplify(sp.radsimp(dphit_dr - claim))
rep("Ingoing-Kerr twist  dphi~/dr = 2Mar / [s (2Mr + s)],  s = sqrt(2Mr(r^2+a^2));  sympy residual:", chk)
rep("  -> finite at the horizon (Delta = 0): the river crosses the horizon smoothly while swirling.")


def twist_rate(rr, aa, MM=1.0):
    ss = np.sqrt(2 * MM * rr * (rr**2 + aa**2))
    return 2 * MM * aa * rr / (ss * (2 * MM * rr + ss))


def total_twist(aa, r_end):
    return quad(lambda x: twist_rate(x, aa), r_end, np.inf, limit=200)[0]


rep("\nTotal twist of the river from infinity down to the outer horizon r+ (radians, and turns):")
spins = [0.0, 0.3, 0.6, 0.9, 0.998]
for aa in spins:
    rp = 1 + math.sqrt(1 - aa**2)
    tw = total_twist(aa, rp) if aa > 0 else 0.0
    rep(f"  a/M = {aa:5.3f}:  r+ = {rp:.4f} M,  twist to r+ = {tw:.4f} rad = {tw/2/math.pi:.4f} turns")
rep("  The whirlpool is gentle: even a near-maximal hole twists the river by well under one turn outside its horizon.")

rep("\nSpin rate of the horizon itself, Omega_H = a / (r+^2 + a^2)  (c^3/GM units -> SI):")
for name, Mkg, aa in [("10 Msun, a=0.7", 10 * MSUN, 0.7), ("Sgr A* 4.30e6 Msun, a=0.9 (illustrative)", 4.297e6 * MSUN, 0.9),
                      ("M87* 6.5e9 Msun, a=0.9 (illustrative)", 6.5e9 * MSUN, 0.9)]:
    rp = 1 + math.sqrt(1 - aa**2)
    Om = aa / (rp**2 + aa**2) * c**3 / (G0 * Mkg)
    rep(f"  {name}: one turn of the horizon every {2*math.pi/Om:.3g} s = {2*math.pi/Om/86400:.3g} days")

# ==========================================================================================================================
rep.section("P2  A water whirlpool: the draining-bathtub acoustic black hole (Visser 1998)")
rep("Flow v = (-A/r) r^ + (B/r) phi^, sound speed c_s.  Sonic horizon r_h = A/c_s; ergoregion edge r_e = sqrt(A^2+B^2)/c_s.")
rep("Streamlines: dphi/dr = -B/(A r) -> phi = -(B/A) ln r (log spiral).  Same outer anatomy as Kerr: horizon + ergoregion,")
rep("superradiance measured in water (Torres et al., Nature Phys. 13, 833 (2017)).  Different inside: the water leaves through")
rep("a drain pipe; nothing in the acoustic metric reaches r = 0.  The 'other end' of a real whirlpool is a pipe in a 3D")
rep("embedding, not a point in the same sheet.")
A_, B_ = 1.0, 2.0
rep(f"  Example A=1, B=2, c_s=1: r_h = {A_:.3f}, r_e = {math.hypot(A_, B_):.3f}")
rep("Hydrodynamic WHITE hole: the circular hydraulic jump in a kitchen sink (Jannes et al., PRE 83, 056312 (2011)); a")
rep("white-hole flow in a flume shows stimulated Hawking-like mode conversion (Weinfurtner et al., PRL 106, 021302 (2011);")
rep("Euve et al., PRL 117, 121301 (2016)).  In fluids a white hole is stable because the medium has dispersion and friction")
rep("and is fed by a pump: the energy has to be supplied from outside.")

# ==========================================================================================================================
rep.section("P3  'Things behind it can be seen': light bending, capture, and the shadow")
rep("Schwarzschild null orbit: u'' + u = 3 M u^2 (u = 1/r).  Rays from a source far behind the hole.")


def trace_ray(b, MM=1.0, phimax=4 * math.pi):
    def f(phi, y):
        return [y[1], -y[0] + 3 * MM * y[0] ** 2]

    def esc(phi, y):
        return y[0]
    esc.terminal, esc.direction = True, -1

    def cap(phi, y):
        return y[0] - 1 / (2 * MM)
    cap.terminal, cap.direction = True, 1
    sol = solve_ivp(f, [0, phimax], [0.0, 1 / b], events=[esc, cap], max_step=0.01, rtol=1e-10, atol=1e-12,
                    dense_output=False)
    captured = len(sol.t_events[1]) > 0
    return sol.t, sol.y[0], captured


bc = 3 * math.sqrt(3)
rep(f"Critical impact parameter b_c = 3 sqrt(3) M = {bc:.4f} M (photon sphere r = 3M).")
for b in [bc * 0.999, bc * 1.001, 6.0, 10.0, 50.0]:
    ph, u, capd = trace_ray(b)
    if capd:
        rep(f"  b = {b:8.4f} M: captured")
    else:
        defl = ph[-1] - math.pi
        rep(f"  b = {b:8.4f} M: escapes, deflection = {defl:.4f} rad (weak-field 4M/b = {4/b:.4f})")
rep("  Rays with b slightly above b_c wrap around the hole: light from BEHIND reaches us (Einstein ring, photon ring).")

rep("\nShadow vs the Event Horizon Telescope.  Compare EHT's angular gravitational radius theta_g = GM/(c^2 D) with an")
rep("independent mass-to-distance ratio (stellar orbits / stellar dynamics):")
# M87*: EHT 2019 paper VI theta_g = 3.8 +- 0.4 uas; stellar dynamics Gebhardt+2011 6.6+-0.4e9 Msun at 17.9 Mpc
# Sgr A*: EHT 2022 paper I/VI shadow diameter 48.7 +- 7.0 uas; GRAVITY 2022 M = 4.297e6 Msun, R0 = 8277 pc
th_m87 = 6.6e9 * GM_C2_SUN / (17.9e6 * PC) / UAS
dth_m87 = th_m87 * 0.4 / 6.6
z_m87 = (3.8 - th_m87) / math.hypot(0.4, dth_m87)
rep(f"  M87*: stellar dynamics theta_g = {th_m87:.2f} +- {dth_m87:.2f} uas; EHT 3.8 +- 0.4 uas -> {z_m87:+.2f} sigma")
th_sgr = 4.297e6 * GM_C2_SUN / (8277 * PC) / UAS
sh_sgr = 2 * bc * th_sgr
z_sgr = (48.7 - sh_sgr) / 7.0
rep(f"  Sgr A*: GRAVITY theta_g = {th_sgr:.3f} uas; Schwarzschild shadow diameter 2*sqrt(27)*theta_g = {sh_sgr:.1f} uas;")
rep(f"          EHT shadow 48.7 +- 7.0 uas -> {z_sgr:+.2f} sigma (Kerr spin changes the diameter by < 4%)")
rep("  The dark disc is the size the horizon+photon-sphere predicts.  A hole that were merely a hidden fountain of")
rep("  outgoing energy at the same place would fill the shadow with light; it is dark.")

# ==========================================================================================================================
rep.section("P4  The white hole of the eternal solution, and why a real collapse removes it")
rep("Kruskal coordinates (T, X): region I = our outside (X>|T|), II = black hole (T>|X|), III = second outside (X<-|T|),")
rep("IV = WHITE HOLE (T<-|X|).  Singularities at T^2 - X^2 = 1.")
rep("  The white hole IV lies in the PAST of region I, not at the far end of the black hole II.  Every future-directed")
rep("  causal curve from II ends at II's singularity (T > |X| is preserved by |dX| <= dT).")


def r_of_UV(q):   # solve (r/2M - 1) e^{r/2M} = q  for r (M = 1), q = X^2 - T^2
    return brentq(lambda rr: (rr / 2 - 1) * math.exp(rr / 2) - q, 1e-12, 60)


rep("Einstein-Rosen throat on the slice T = const (radius at X = 0):")
for Tsl in [0.0, 0.25, 0.5, 0.75, 0.9, 0.99]:
    rep(f"  T = {Tsl:4.2f}: throat r = {r_of_UV(-Tsl**2):.4f} M")
rep("  The throat pinches to r = 0 at T = 1.  A light ray leaving the throat at T = 0 moves on X = T (the horizon) and")
rep("  never reaches X > |T|: the bridge closes before anything crosses (Fuller & Wheeler 1962).")

# Oppenheimer-Snyder star surface in Kruskal coordinates (dust from rest at R0)
R0 = 2.2
etas = np.linspace(0, math.pi * 0.999, 2000)
rr = R0 / 2 * (1 + np.cos(etas))
qq = math.sqrt(R0 / 2 - 1)
tt = 2 * (np.log(np.abs((qq + np.tan(etas / 2)) / (qq - np.tan(etas / 2)))) + qq * (etas + R0 / 4 * (etas + np.sin(etas))))
Xs, Ts = [], []
for ri, ti in zip(rr, tt):
    if ri > 2:
        f = math.sqrt(ri / 2 - 1) * math.exp(ri / 4)
        Xs.append(f * math.cosh(ti / 4)); Ts.append(f * math.sinh(ti / 4))
    else:
        f = math.sqrt(1 - ri / 2) * math.exp(ri / 4)
        Xs.append(f * math.sinh(ti / 4)); Ts.append(f * math.cosh(ti / 4))
Xs, Ts = np.array(Xs), np.array(Ts)
t_static = np.linspace(-12, 0, 300)
f0 = math.sqrt(R0 / 2 - 1) * math.exp(R0 / 4)
Xst, Tst = f0 * np.cosh(t_static / 4), f0 * np.sinh(t_static / 4)
rep(f"Collapsing dust star (Oppenheimer-Snyder) from rest at R0 = {R0:.1f} M: its surface reaches the singularity at")
rep(f"  (X, T) = ({Xs[-1]:.3f}, {Ts[-1]:.3f}); everything left of the surface is star, so regions III and IV (white hole,")
rep("  second universe) are not part of a black hole formed by collapse.  [established: Oppenheimer & Snyder 1939]")

# ==========================================================================================================================
rep.section("P5  White holes are unstable (Eardley 1974): how long could one last?")
rep("A white hole of surface gravity kappa = c^3/(4GM) that has existed for a time t blueshifts anything falling onto its")
rep("horizon by ~ e^{kappa t}.  Estimate the time for one CMB photon (E ~ 2.7 k_B * 2.725 K) to carry energy ~ Mc^2,")
rep("at which point the material piles up and the white hole turns into a black hole.  [order-of-magnitude estimate]")
E_cmb = 2.7 * KB * 2.7255


def wh_life(Mkg):
    kap = c**3 / (4 * G0 * Mkg)
    return math.log(Mkg * c**2 / E_cmb) / kap


for name, Mkg in [("1 Msun", MSUN), ("10 Msun", 10 * MSUN), ("Sgr A* 4.3e6 Msun", 4.297e6 * MSUN),
                  ("M87* 6.5e9 Msun", 6.5e9 * MSUN)]:
    tl = wh_life(Mkg)
    rep(f"  {name:20s}: ~ {tl:.3g} s  ({tl/3600:.3g} h)")
rep("  A stellar white hole would last milliseconds, the largest known ones under a year, against the CMB alone;")
rep("  a long-lived 'fountain' is not stable")
rep("  in classical GR.  [established: Eardley 1974; Barrabes, Brady & Poisson 1993]")

# ==========================================================================================================================
rep.section("P6  The Kerr tunnel: inner horizon and mass inflation")
rep("In the eternal Kerr solution one can pass the inner horizon r- and leave through a WHITE HOLE into another universe")
rep("(the infinite tower shown in the Veritasium video).  But the inner horizon is a Cauchy horizon: radiation falling in")
rep("forever piles up there, blueshifted as e^{kappa_- v} (Penrose 1968; Poisson & Israel 1990; Ori 1991):")
rep("  kappa_- = (r+ - r-) / (2 (r-^2 + a^2))  [c^3/GM].")
for name, Mkg, aa in [("10 Msun, a=0.7", 10 * MSUN, 0.7), ("GW250114 remnant ~63 Msun, a=0.68", 63 * MSUN, 0.68),
                      ("Sgr A*, a=0.9", 4.297e6 * MSUN, 0.9)]:
    rp, rm = 1 + math.sqrt(1 - aa**2), 1 - math.sqrt(1 - aa**2)
    km = (rp - rm) / (2 * (rm**2 + aa**2)) * c**3 / (G0 * Mkg)
    rep(f"  {name:34s}: r- = {rm:.3f} M, e-fold time 1/kappa_- = {1/km:.3g} s; after one hour of infall: e^{3600*km:.3g}")
rep("  Price tails fall only as a power of time (v^-p), so the exponential wins: the 'mass function' at r- diverges.")
rep("  The smooth tunnel to a white hole is replaced by a singular layer.  Whether anything gets through (weak, Ori-type")
rep("  singularity) is open; recent work also finds the outgoing shock moves inward (Marolf & Ori 2012).  [established/open]")

# ==========================================================================================================================
rep.section("P7  Timescales: Hawking evaporation vs a black-to-white bounce")
rep("Hawking (photons only): t_ev = 5120 pi G^2 M^3 / (hbar c^4);  T_H = hbar c^3 / (8 pi G M k_B).")
rep("Black-to-white bounce (Haggard & Rovelli 2015; Barrau, Rovelli & Vidotto 2014): tau = 4 k M^2 (Planck units), k ~ 0.05.")
k_b = 0.05


def t_ev(Mkg):
    return 5120 * math.pi * G0**2 * Mkg**3 / (hbar * c**4)


def t_bounce(Mkg):
    return 4 * k_b * (Mkg / M_P) ** 2 * T_P


def T_H(Mkg):
    return hbar * c**3 / (8 * math.pi * G0 * Mkg * KB)


M_ev_now = (AGE * hbar * c**4 / (5120 * math.pi * G0**2)) ** (1 / 3)
M_b_now = math.sqrt(AGE / (4 * k_b * T_P)) * M_P
rep(f"  Mass evaporating now (photons only): {M_ev_now:.3g} kg  (more species -> ~5e11 kg)")
rep(f"  Mass bouncing now (k = 0.05): {M_b_now:.3g} kg; its size 2GM/c^2 = {2*G0*M_b_now/c**2*100:.3g} cm")
for name, Mkg in [("1 Msun", MSUN), ("Sgr A*", 4.297e6 * MSUN)]:
    rep(f"  {name:7s}: T_H = {T_H(Mkg):.3g} K, evaporation {t_ev(Mkg)/YR:.3g} yr, bounce {t_bounce(Mkg)/YR:.3g} yr "
        f"(universe: {AGE/YR:.3g} yr)")
rep("  Stellar and galactic holes are far too young to have bounced on either clock.  A bounce visible today needs")
rep("  primordial holes of ~1e23 kg; proposed signals (fast radio bursts, TeV gamma bursts) are unconfirmed.")
rep("  The 'raw energy coming out' that IS predicted is Hawking radiation: outward, from the horizon, at 6e-8 K for a solar")
rep("  mass -- colder than the CMB, so today every astrophysical hole absorbs more than it emits.")

# ==========================================================================================================================
# FIGURE 1: the whirlpool
fig, ax = plt.subplots(2, 2, figsize=(12, 11.5))
fig.subplots_adjust(hspace=0.32)
a1 = ax[0, 0]
aa = 0.9
rp, rm = 1 + math.sqrt(1 - aa**2), 1 - math.sqrt(1 - aa**2)
th = np.linspace(0, 2 * math.pi, 400)
r_grid = np.geomspace(rp * 0.999, 12, 600)[::-1]
phi_of_r = np.array([quad(lambda x: twist_rate(x, aa), ri, 40, limit=200)[0] for ri in r_grid])
for k0 in range(12):
    p0 = 2 * math.pi * k0 / 12
    a1.plot(r_grid * np.cos(p0 + phi_of_r), r_grid * np.sin(p0 + phi_of_r), color=S1, lw=1.2)
a1.fill(rp * np.cos(th), rp * np.sin(th), color="#222", alpha=0.85)
a1.plot(2 * np.cos(th), 2 * np.sin(th), color=S2, ls="--", lw=1.3)
a1.text(0, -2.35, "ergosphere edge (r = 2M, equator)", ha="center", color=S2, fontsize=8)
a1.annotate(f"horizon r+ = {rp:.2f} M", xy=(-1.0, 1.0), xytext=(-11, 8), fontsize=8, color=INK_2, arrowprops=dict(arrowstyle="->", color=MUTED))
a1.text(0, -11.5, f"total twist outside the horizon: {total_twist(aa, rp)/2/math.pi:.3f} turn", ha="center", fontsize=8, color=INK_2)
a1.set_aspect("equal"); a1.set_xlim(-12.5, 12.5); a1.set_ylim(-12.5, 12.5)
a1.set_title("Kerr hole (a = 0.9 M): the river of falling space,\nequatorial plane, ingoing Kerr coordinates")
a1.set_xlabel("x / M"); a1.set_ylabel("y / M")

a2 = ax[0, 1]
rr2 = np.geomspace(0.6, 12, 400)
for k0 in range(12):
    p0 = 2 * math.pi * k0 / 12
    ph2 = -(B_ / A_) * np.log(rr2 / 12)
    a2.plot(rr2 * np.cos(p0 + ph2), rr2 * np.sin(p0 + ph2), color=S1, lw=1.2)
a2.fill(A_ * np.cos(th), A_ * np.sin(th), color="#222", alpha=0.85)
a2.plot(math.hypot(A_, B_) * np.cos(th), math.hypot(A_, B_) * np.sin(th), color=S2, ls="--", lw=1.3)
a2.text(0, -2.6, "ergoregion edge", ha="center", color=S2, fontsize=8)
a2.annotate("sonic horizon", xy=(-0.7, 0.7), xytext=(-11, 8), fontsize=8, color=INK_2, arrowprops=dict(arrowstyle="->", color=MUTED))
a2.set_aspect("equal"); a2.set_xlim(-12.5, 12.5); a2.set_ylim(-12.5, 12.5)
a2.set_title("Water whirlpool (draining bathtub, A = 1, B = 2):\nflow lines; the water leaves through a drain pipe")
a2.set_xlabel("x / (A/c_s)"); a2.set_ylabel("y / (A/c_s)")

a3 = ax[1, 0]
for b in [2.0, 4.0, 5.0, 5.15, 5.25, 5.6, 7.0, 10.0]:
    ph, u, capd = trace_ray(b)
    u = np.maximum(u, 1e-6)
    x, y = np.cos(ph) / u, np.sin(ph) / u
    m = (np.abs(x) < 25) & (np.abs(y) < 25)
    a3.plot(x[m], y[m], color=S2 if capd else S1, lw=1.1)
    a3.plot(x[m], -y[m], color=S2 if capd else S1, lw=1.1)
a3.fill(2 * np.cos(th), 2 * np.sin(th), color="#222")
a3.plot(3 * np.cos(th), 3 * np.sin(th), color=MUTED, ls="--", lw=1)
a3.annotate("photon sphere r = 3M", xy=(-2.1, 2.1), xytext=(-20, 16), fontsize=8, color=INK_2, arrowprops=dict(arrowstyle="->", color=MUTED))
a3.annotate("light from a source\nbehind the hole", xy=(20, 8), xytext=(14, 15), fontsize=8, color=INK_2,
            arrowprops=dict(arrowstyle="->", color=MUTED))
a3.text(-24, -22, "blue: bent round and escapes to us (left)\norange: captured (b < 3√3 M)", fontsize=8, color=INK_2)
a3.set_aspect("equal"); a3.set_xlim(-25, 25); a3.set_ylim(-25, 25)
a3.set_title("Light from behind a black hole is bent around it")
a3.set_xlabel("x / M"); a3.set_ylabel("y / M")

a4 = ax[1, 1]
labels = ["M87*\nθ_g (µas)", "Sgr A*\nshadow (µas)"]
pred = [th_m87, sh_sgr]; perr = [dth_m87, 0.0]
meas = [3.8, 48.7]; merr = [0.4, 7.0]
xs = np.arange(2)
a4b = a4.twinx()
a4.errorbar(xs[0] - 0.12, pred[0], yerr=perr[0], fmt="o", color=S1, capsize=4, label="GR prediction (independent mass)")
a4.errorbar(xs[0] + 0.12, meas[0], yerr=merr[0], fmt="s", color=S2, capsize=4, label="Event Horizon Telescope")
a4b.errorbar(xs[1] - 0.12, pred[1], yerr=perr[1], fmt="o", color=S1, capsize=4)
a4b.errorbar(xs[1] + 0.12, meas[1], yerr=merr[1], fmt="s", color=S2, capsize=4)
a4.set_xticks(xs); a4.set_xticklabels(labels)
a4.set_ylim(0, 6); a4b.set_ylim(0, 75); a4.set_xlim(-0.6, 1.6)
a4.set_ylabel("M87*: θ_g = GM/(c²D)  [µas]"); a4b.set_ylabel("Sgr A*: shadow diameter [µas]")
a4b.grid(False)
a4.text(0, 0.6, f"{z_m87:+.2f}σ", ha="center", color=INK_2)
a4.text(1, 0.6, f"{z_sgr:+.2f}σ", ha="center", color=INK_2)
a4.legend(loc="upper left", fontsize=8)
a4.set_title("The dark shadow matches a horizon + photon sphere")
save_fig(fig, NAME, "whirlpool")
plt.close(fig)

# FIGURE 2: white holes
fig, ax = plt.subplots(2, 2, figsize=(12, 11.5))
fig.subplots_adjust(hspace=0.32)
b1 = ax[0, 0]
xx = np.linspace(-2.6, 2.6, 400)
b1.plot(xx, np.sqrt(1 + xx**2), color="#222", lw=2.2)
b1.plot(xx, -np.sqrt(1 + xx**2), color="#222", lw=2.2)
b1.plot(xx, xx, color=MUTED, ls="--", lw=1); b1.plot(xx, -xx, color=MUTED, ls="--", lw=1)
# star interior = everything left of the star surface, up to the singularity
sx = np.concatenate([Xst, Xs]); sy = np.concatenate([Tst, Ts])
xs_sing = np.linspace(Xs[-1], -2.6, 100)
polyX = np.concatenate([sx, xs_sing, [-2.6, -2.6]])
polyY = np.concatenate([sy, np.sqrt(1 + xs_sing**2), [-3.0, Tst[0]]])
b1.fill(polyX, polyY, color=S3, alpha=0.18, lw=0)
b1.plot(sx, sy, color=S3, lw=2, label="surface of a collapsing star")
b1.text(-1.5, 2.25, "inside the star (green):\nIII and IV never form", ha="center", fontsize=8, color=S3)
b1.text(2.0, 0.25, "I\nour outside", ha="center", fontsize=9)
b1.annotate("II  black hole", xy=(1.05, 1.35), xytext=(1.5, 2.3), fontsize=9, arrowprops=dict(arrowstyle="->", color=MUTED))
b1.text(-1.95, 0.25, "III\nsecond outside", ha="center", fontsize=9, color=INK_2)
b1.text(0, -1.75, "IV  white hole\n(in the PAST)", ha="center", fontsize=9, color=INK_2)
b1.text(-2.0, 2.75, "singularity", ha="center", fontsize=8, color=INK_2)
b1.text(1.9, -2.3, "horizon", fontsize=8, color=INK_2, rotation=-45)
b1.set_xlim(-2.6, 2.6); b1.set_ylim(-3.0, 3.0)
b1.set_xlabel("Kruskal X"); b1.set_ylabel("Kruskal T (time runs up)")
b1.legend(loc="lower right", fontsize=8)
b1.set_title("Eternal Schwarzschild: the white hole is in the past;\na real star (green) covers it and the second universe")

b2 = ax[0, 1]
Ms = np.geomspace(1e11, 1e41, 200)
b2.loglog(Ms / MSUN, [wh_life(m) for m in Ms], color=S1, label="white hole survival (CMB infall)")
b2.axhline(AGE, color=MUTED, ls="--", lw=1); b2.text(1e-17, AGE * 2.5, "age of the universe", fontsize=8, color=INK_2)
b2.axhline(86400, color=MUTED, ls=":", lw=1); b2.text(1e-17, 86400 * 2.5, "one day", fontsize=8, color=INK_2)
b2.set_xlabel("mass [solar masses]"); b2.set_ylabel("time [s]")
b2.legend(loc="lower right", fontsize=8)
b2.set_title("Estimated life of a white hole before infalling light\n(blueshifted at its horizon) turns it into a black hole")

b3 = ax[1, 0]
sp_ = np.linspace(0.05, 0.999, 300)
rpv, rmv = 1 + np.sqrt(1 - sp_**2), 1 - np.sqrt(1 - sp_**2)
kmv = (rpv - rmv) / (2 * (rmv**2 + sp_**2))
kpv = (rpv - rmv) / (2 * (rpv**2 + sp_**2))
for Mkg, col, lab in [(10 * MSUN, S1, "10 Msun"), (4.297e6 * MSUN, S2, "Sgr A*")]:
    b3.semilogy(sp_, 1 / (kmv * c**3 / (G0 * Mkg)), color=col, label=f"inner horizon e-fold time, {lab}")
b3.semilogy(sp_, 1 / (kpv * c**3 / (G0 * 10 * MSUN)), color=S3, ls="--", label="outer horizon 1/κ+, 10 Msun")
b3.set_xlabel("spin a/M"); b3.set_ylabel("e-folding time of blueshift [s]")
b3.legend(fontsize=8, loc="upper left")
b3.set_title("Kerr 'tunnel' to a white hole: radiation piles up at the\ninner horizon, one e-fold per microseconds to minutes")

b4 = ax[1, 1]
Ms2 = np.geomspace(1e10, 1e40, 300)
b4.loglog(Ms2, [t_ev(m) for m in Ms2], color=S1, label="Hawking evaporation (∝ M³)")
b4.loglog(Ms2, [t_bounce(m) for m in Ms2], color=S2, label="black-to-white bounce, k = 0.05 (∝ M²)")
b4.axhline(AGE, color=MUTED, ls="--", lw=1)
b4.text(1e10 * 2, AGE * 3, "age of the universe", fontsize=8, color=INK_2)
b4.axvline(MSUN, color=MUTED, ls=":", lw=1); b4.text(MSUN * 1.5, 1e-10, "1 Msun", fontsize=8, color=INK_2)
b4.axvline(M_b_now, color=S2, ls=":", lw=1)
b4.text(M_b_now * 1.5, 1e70, f"bounces today:\n{M_b_now:.1e} kg", fontsize=8, color=S2)
b4.set_xlabel("black hole mass [kg]"); b4.set_ylabel("lifetime seen from outside [s]")
b4.legend(fontsize=8, loc="upper left")
b4.set_title("When could a hole turn white? Real holes are far too young")
save_fig(fig, NAME, "white_holes")
plt.close(fig)

rep(f"\n[runtime] {time.time() - T0:.1f} s")
rep.save()
