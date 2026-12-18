"""
r71 - How long does the outside wait before the white hole shows?
      (standalone note: research/E66_how_long_does_the_outside_wait.md; follows E64/E65, agenda Q9a)

E64: in a medium with a maximum density, collapse bounces.  E65: the cap can be direction-free.  What the outside sees is a
different matter: the bounce takes a Planck time for the matter, but the white hole must appear in OUR space.  Shivam
(2026-12-13, "lets continue"): how long does the outside wait, and what do the data already allow?

  P1  The medium's own clock (Painleve-Gullstrand time = distant-observer time at large r): infall time to the bounce radius,
      and the round trip if the river simply reversed.  This is the 'fast bounce' (Barcelo, Carballo-Rubio & Garay 2016).
  P2  Where can a re-expanding shell go?  The sub-light zone of the river with a floor (u < c) is only r_b <= r <= r_-.
  P3  Published delay laws for the exterior time: fast ~M, Haggard-Rovelli ~M^2, Hawking-first ~M^3 (then a remnant ~M^5).
      Lower bound on any power-law delay from black holes that are still black today.
  P4  If the delay is Haggard-Rovelli M^2: the primordial-hole mass bouncing today, the burst rate, and the dark-matter
      fraction allowed by the observed fast-radio-burst rate.
  P5  Hawking evaporation does not start until the CMB is colder than the hole.
Planck units / SI as marked.  Runs in a few seconds; needs numpy, scipy, matplotlib.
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
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from lab import G0, c, hbar  # noqa: E402

NAME = "r71_how_long_does_the_outside_wait"
rep = Report(NAME)
T0 = time.time()
style(plt)

MSUN = 1.98841e30
YR = 3.15576e7
KB = 1.380649e-23
L_P = math.sqrt(hbar * G0 / c**3)
T_P = L_P / c
M_P = math.sqrt(hbar * c / G0)
RHO_P = M_P / L_P**3
RHO_C = math.sqrt(3) / (32 * math.pi**2 * 0.2375**3)      # LQC, Planck units (E64)
AGE = 13.787e9 * YR                                       # Planck 2018
T_CMB = 2.7255
H_LAMBDA = 67.4e3 / 3.0857e22 * math.sqrt(0.685)          # late-time Hubble rate, 1/s (Planck 2018)
RHO_DM = 0.1200 * 1.87847e-26                              # kg/m^3 (Planck 2018 Omega_c h^2 times critical density / h^2)
GPC3 = (3.0857e25) ** 3                                    # m^3
K_HR = 0.05
GM_C3_SUN = G0 * MSUN / c**3                               # 4.93 microseconds

# ==========================================================================================================================
rep.section("P1  The medium's own clock: how long the infall takes, and what a simple reversal would give")
rep("River: u^2 = (2M/r)(1 - (r_b/r)^3) (E64).  Painleve-Gullstrand time = proper time of rain observers = distant clock at")
rep("large r.  Time for the river to carry matter from the horizon r = 2M down to the bounce radius r_b:")
rep("  dt = (4M/3)[1 - (r_b/2M)^(3/2)] (no floor)  ->  4GM/(3c^3) to all intents (floor changes it by ~(r_b/M)^(3/2)).")
# numerical check of the floor: M = 1, r_b = 2e-4 (units G = c = 1)
Mu, rb_u = 1.0, 2e-4


def integrand(s):
    r_ = rb_u * (1 + s * s)
    u2 = (2 * Mu / r_) * (1 - (rb_u / r_) ** 3)
    return 2 * rb_u * s / math.sqrt(u2)


s_max = math.sqrt(2 * Mu / rb_u - 1)
t_num = quad(integrand, 0, s_max, limit=400, epsabs=0, epsrel=1e-10)[0]
t_an = (4 * Mu / 3) * (1 - (rb_u / (2 * Mu)) ** 1.5)
rep(f"  check (M = 1, r_b = 2e-4): numerical with floor {t_num:.6f} vs analytic no-floor {t_an:.6f}; relative difference "
    f"{abs(t_num - t_an)/t_an:.1e}")
rep("\n  hole           infall (horizon -> r_b)   round trip if the river simply reversed (2 x infall)")
for name, Mm in [("1 Msun", 1.0), ("10 Msun", 10.0), ("GW250114 remnant, 63 Msun", 63.0), ("Sgr A*", 4.297e6), ("M87*", 6.5e9)]:
    t1 = 4 / 3 * GM_C3_SUN * Mm
    rep(f"  {name:28s}  {t1:10.3g} s              {2*t1:10.3g} s  = {2*t1/YR:.3g} yr")
t_round_10 = 8 / 3 * GM_C3_SUN * 10
rep("  If reversal followed the bounce at once (nothing holding the matter back), every black hole would turn white within")
rep(f"  ~{t_round_10*1e6:.0f} microseconds (10 Msun) to days (M87*) of forming.  Observed holes are black for >= 1e8 - 1e10 yr:")
rep(f"  ruled out by ~{math.log10(1e8*YR/t_round_10):.0f} orders of magnitude at 10 Msun.  [computed; this is the 'fast' bounce]")

# ==========================================================================================================================
rep.section("P2  Where can a re-expanding shell go?  The sub-light zone of the river")
rep("u^2 = 1 - f(r) (E64), so u = c exactly at the two horizons r_-, r_+.  Matter can move outward relative to the river only")
rep("where u < c, i.e. between the bounce radius r_b and the inner horizon r_-.  Beyond r_- the river runs inward faster than")
rep("light up to r_+ (the usual trapped zone).")
Mh = MSUN / M_P
r_b = (3 * Mh / (4 * math.pi * RHO_C)) ** (1 / 3)
beta = 3 / (2 * math.pi * RHO_C)
# r_- is the first root above r_b: solve u = c, i.e. 1 - (1+e)^-3 = r/(2M) with r = r_b (1+e); solved in log10(e) for precision
eps = 10 ** brentq(lambda le: -math.expm1(-3 * math.log1p(10 ** le)) - r_b * (1 + 10 ** le) / (2 * Mh), -60, -3, xtol=1e-12)
rep(f"  1 Msun: r_b = {r_b*L_P:.3e} m;  r_- = r_b (1 + {eps:.2e});  r_+ = 2GM/c^2 = {2*Mh*L_P:.0f} m")
rep(f"  Sub-light zone: {eps*r_b*L_P:.1e} m thick, i.e. a fraction {eps:.1e} of r_b.  Everything between r_- and r_+ is dragged")
rep("  inward at more than c.  (Same statement as: no outgoing signal crosses r_+ in the exterior geometry.)")
rep("  Consequence [reasoned from the E64 geometry]: a re-expanding shell can reach r_-, but it cannot leave through r_+ into OUR")
rep("  space.  In the extended geometry it would pass into an anti-trapped region and emerge into a SECOND exterior; to emerge")
rep("  into ours the geometry must change near the horizon (a quantum transition, or the horizon evaporating).")
rep("  The river's speed is fixed by the enclosed mass (constraint), |u| > 0 for all r > r_b, so it cannot flip sign smoothly")
rep("  at r_b < r < r_+: reversal needs a front where the Schwarzschild exterior fails.  [reasoned; the front is the missing physics]")

# ==========================================================================================================================
rep.section("P3  Delay laws, and what 'still black today' allows")
rep("Published estimates of the exterior delay tau(M) (Planck units, tau = c1 M^n):")
rep("  fast             ~ M            Barcelo, Carballo-Rubio & Garay 2016 (bounce ~ twice the light-crossing time)")
rep("  Haggard-Rovelli  ~ 4 k M^2      dimensional estimate of the tunnelling time (k ~ 0.05); quoted form: delay = -(4 r_s/c) ln V0, V0 = e^(-M/2m_P)")
rep("  Hawking first    ~ M^3          evaporate, then bounce at Planck size; the white-hole remnant then lives ~ M^5 (2025 estimate)")
rep("  larger           ~ M e^M, M e^(xi M^2) (Frolov-Vilkovisky; Christodoulou-D'Ambrosio spinfoam)")
rep("  Barcelo et al. 2016: 'transitions with long time scales are pathologically unstable' (Eardley accretion), so: fast, or none.")


def t_ev(Mkg):
    return 5120 * math.pi * G0**2 * Mkg**3 / (hbar * c**4)


def T_H(Mkg):
    return hbar * c**3 / (8 * math.pi * G0 * Mkg * KB)


M_EQ = hbar * c**3 / (8 * math.pi * G0 * KB * T_CMB)


def t_start(Mkg):
    """time until the CMB (cooling as 1/a, a ~ exp(H_Lambda t)) falls below the hole's own temperature"""
    if Mkg <= M_EQ:
        return 0.0
    return math.log(T_CMB / T_H(Mkg)) / H_LAMBDA


def t_hr(Mkg, k=K_HR):
    return 4 * k * (Mkg / M_P) ** 2 * T_P


def t_fast(Mkg):
    return 8 / 3 * G0 * Mkg / c**3


def t_hawk(Mkg):
    return t_start(Mkg) + t_ev(Mkg)


refs = [("a 10 Msun stellar hole", 10 * MSUN, 1e8 * YR, "minimum age 1e8 yr [assumed: older than the progenitor's life]"),
        ("Sgr A* (4.3e6 Msun)", 4.297e6 * MSUN, 1e9 * YR, "minimum age 1e9 yr [assumed: inner-bulge hole]"),
        ("M87* (6.5e9 Msun)", 6.5e9 * MSUN, 1e9 * YR, "minimum age 1e9 yr [assumed: quasar-era hole]")]
rep("\nObserved holes are still black.  Minimum ages below are conservative assumptions, not measurements.")
rep(f"  Mass at which T_H = T_CMB: {M_EQ:.3g} kg.  Heavier holes absorb more CMB than they emit; evaporation starts only when the")
rep(f"  CMB has cooled below the hole's temperature (cooling with the late-time Hubble rate {H_LAMBDA:.2e}/s).")
rep("\n  hole                   assumed min age   fast        HR M^2 (k=.05)   Hawking-first     verdict")
nmins = []
for name, Mkg, tmin, _ in refs:
    nmin = math.log(tmin / (4 * K_HR * T_P)) / math.log(Mkg / M_P)
    nmins.append(nmin)
    tf, th, tw = t_fast(Mkg), t_hr(Mkg), t_hawk(Mkg)
    v = ("fast RULED OUT" if tf < tmin else "fast ok") + (", HR ok" if th > tmin else ", HR out") + (", Hawking ok" if tw > tmin else ", Hawking out")
    rep(f"  {name:22s} {tmin/YR:9.1e} yr  {tf/YR:10.2e} yr  {th/YR:12.2e} yr  {tw/YR:12.2e} yr   {v}")
rep(f"\n  Smallest allowed exponent for a power law tau = 4 k M^n t_P with k = 0.05: n >= {max(nmins):.2f} "
    f"({', '.join(f'{x:.2f}' for x in nmins)}).")
for kk in [0.005, 0.5, 5.0]:
    ns = [math.log(tmin / (4 * kk * T_P)) / math.log(Mkg / M_P) for _, Mkg, tmin, _ in refs]
    rep(f"    k = {kk:5.3f}: n >= {max(ns):.2f}")
rep("  -> any delay that grows slower than M^1.5 or so is excluded, whatever its coefficient.  The 'fast' bounce of P1 (n = 1)")
rep("     is excluded by ~19 orders of magnitude; M^2 and M^3 pass trivially (stellar holes bounce after ~1e24 yr / never).")

# ==========================================================================================================================
rep.section("P4  Haggard-Rovelli delay: primordial holes that bounce today, burst rate, and the dark-matter fraction allowed")
rep("Mass bouncing today M_b = m_P sqrt(t_H / (4 k t_P)); energy E = M_b c^2.  Rate density (all PBHs of that mass are dark matter, f = 1,")
rep("mass function about one e-fold wide so that bounces are spread over about a Hubble time): R ~ f n_b / (2 t_H), n_b = rho_DM / M_b.")
rep("Observed volumetric FRB rate: 7.3 (+8.8/-3.8) x 10^4 Gpc^-3 yr^-1 above 1e39 erg at z = 0 (Shin et al. 2023, CHIME/FRB catalog 1).")
FRB = 7.3e4
rows = []
rep("\n   k      M_b [kg]    radius [cm]   E [erg]     n_b(f=1) [Gpc^-3]   R(f=1) [Gpc^-3 yr^-1]   f_max (R <= FRB rate)")
for kk in [0.005, 0.05, 0.5]:
    Mb = M_P * math.sqrt(AGE / (4 * kk * T_P))
    n_b = RHO_DM / Mb * GPC3
    R1 = n_b / (2 * AGE / YR)
    fmax = FRB / R1
    rows.append((kk, Mb, R1, fmax))
    rep(f"  {kk:5.3f}  {Mb:9.3g}   {2*G0*Mb/c**2*100:9.3g}   {Mb*c**2*1e7:9.3g}   {n_b:12.3g}        {R1:12.3g}          {fmax:9.2g}")
rep("  Each such burst releases ~1e47 erg, 1e5 - 1e9 times a typical FRB (1e38 - 1e42 erg), so counting them against the FRB rate is a")
rep("  generous limit: f must be below about 1e-11 for k = 0.05.  [computed from the stated assumptions; the rate formula is an")
rep("  order-of-magnitude estimate, the mass function width is assumed]")
rep("  A few bounces per Hubble volume is fine; a dark-matter-sized population of 1e23 kg holes is not.  A bounce signal therefore")
rep("  needs a very small primordial-hole population at that mass.")

# ==========================================================================================================================
rep.section("P5  Hawking evaporation waits for the CMB to cool")
for name, Mkg in [("1e11 kg", 1e11), ("1.38e23 kg (HR bounce today)", 1.38e23), ("1 Msun", MSUN), ("Sgr A*", 4.297e6 * MSUN)]:
    rep(f"  {name:28s}: T_H = {T_H(Mkg):.3g} K, start of net evaporation after {t_start(Mkg)/YR:.3g} yr, "
        f"evaporation {t_ev(Mkg)/YR:.3g} yr")
rep(f"  Holes above {M_EQ:.2g} kg gain mass from the CMB today (T_H < 2.7255 K).  A 1.4e23 kg primordial hole is such a hole.")

# ==========================================================================================================================
fig, ax = plt.subplots(2, 2, figsize=(12.5, 10.5))
fig.subplots_adjust(hspace=0.34, wspace=0.32)

a1 = ax[0, 0]
Ms = np.geomspace(1e10, 1e43, 300)
a1.loglog(Ms / MSUN, [t_fast(m) for m in Ms], color=S3, label="fast: simple river reversal, ~8GM/3c³")
a1.loglog(Ms / MSUN, [t_hr(m) for m in Ms], color=S1, label="Haggard–Rovelli, 4kM² (k = 0.05)")
a1.fill_between(Ms / MSUN, [t_hr(m, 0.005) for m in Ms], [t_hr(m, 0.5) for m in Ms], color=S1, alpha=0.15, lw=0)
a1.loglog(Ms / MSUN, [t_hawk(m) for m in Ms], color=S2, label="Hawking first, ~M³ (waits for CMB to cool)")
for name, Mkg, tmin, _ in refs:
    a1.plot(Mkg / MSUN, tmin, marker="^", color=INK_2, ms=8, ls="none")
a1.plot([], [], marker="^", color=INK_2, ls="none", label="still black after (assumed minimum age)")
a1.axhline(AGE, color=MUTED, ls="--", lw=1); a1.text(2e-20, AGE * 3, "age of the universe", fontsize=8, color=INK_2)
a1.set_xlabel("black hole mass [solar masses]"); a1.set_ylabel("outside delay before the white hole shows [s]")
a1.set_ylim(1e-45, 1e120)
a1.legend(fontsize=7.5, loc="upper left")
a1.set_title("Delay laws against black holes that are still black:\nthe fast bounce is excluded, M² and M³ are not")

a2 = ax[0, 1]
xs = np.geomspace(1e-32, 1e2, 800)
rr = r_b * (1 + xs)
u2 = (2 * Mh / rr) * (-np.expm1(-3 * np.log1p(xs)))
a2.loglog(xs, np.sqrt(u2), color=S1, lw=2)
a2.axhline(1, color=MUTED, ls="--", lw=1)
a2.axvline(eps, color=S2, ls=":", lw=1.2)
a2.text(eps * 3, 2e-3, f"r₋: sub-light zone ends\n(r − r_b)/r_b = {eps:.0e}", fontsize=8, color=S2)
a2.text(1e-31, 1.4, "u = c", fontsize=8, color=INK_2)
a2.annotate("matter here can move\noutward against the river", xy=(eps / 40, 0.2), xytext=(1e-31, 3e1), fontsize=8, color=INK_2,
            arrowprops=dict(arrowstyle="->", color=MUTED))
a2.annotate("river faster than light,\ninward: nothing gets out", xy=(1e-12, 1e13), xytext=(1e-27, 1e6), fontsize=8, color=INK_2,
            arrowprops=dict(arrowstyle="->", color=MUTED))
a2.set_xlabel("(r − r_b)/r_b   (1 solar mass)"); a2.set_ylabel("river speed u/c")
a2.set_title("The room for a re-expanding shell is a sliver\n(r_b to r₋) inside the inner horizon")

a3 = ax[1, 0]
kk_arr = np.geomspace(0.003, 1.0, 100)
fm = []
for kk in kk_arr:
    Mb = M_P * math.sqrt(AGE / (4 * kk * T_P))
    fm.append(FRB / (RHO_DM / Mb * GPC3 / (2 * AGE / YR)))
a3.loglog(kk_arr, fm, color=S1, label="f_max: bounce rate ≤ observed FRB rate")
a3.axvline(K_HR, color=MUTED, ls=":", lw=1); a3.text(K_HR * 1.08, 1e-7, "k = 0.05", fontsize=8, color=INK_2)
a3.axhline(1, color=MUTED, ls="--", lw=1)
a3.text(0.0035, 1.6, "f = 1: all dark matter", fontsize=8, color=INK_2)
a3.set_xlabel("coefficient k in the bounce time 4kM²"); a3.set_ylabel("allowed dark-matter fraction in 1e23 kg holes")
a3.set_ylim(1e-14, 1e2)
a3.legend(fontsize=8, loc="lower right")
a3.set_title("If M² is right, holes near 1e23 kg can be at most\n~1e-11 of the dark matter")

a4 = ax[1, 1]
names = ["fast\n(10 Msun)", "M²\n(10 Msun)", "M³\n(10 Msun)", "M²\n(Sgr A*)", "M³\n(Sgr A*)"]
vals = [t_fast(10 * MSUN) / YR, t_hr(10 * MSUN) / YR, t_hawk(10 * MSUN) / YR, t_hr(4.297e6 * MSUN) / YR, t_hawk(4.297e6 * MSUN) / YR]
cols = [S3, S1, S2, S1, S2]
a4.bar(range(5), vals, color=cols, alpha=0.85)
a4.set_yscale("log"); a4.set_ylim(1e-16, 1e100)
for i, vv in enumerate(vals):
    a4.text(i, vv * 3, f"{vv:.0e} yr", ha="center", fontsize=8)
a4.axhline(1e8, color=MUTED, ls="--", lw=1); a4.text(-0.4, 1e11, "10 Msun still black after ≥ 1e8 yr", fontsize=8, color=INK_2)
a4.set_xticks(range(5)); a4.set_xticklabels(names, fontsize=8)
a4.set_ylabel("outside delay [yr]")
a4.set_title("The delay for real black holes is astronomically long,\nunless the bounce is fast (and it is not)")
save_fig(fig, NAME, "overview")
plt.close(fig)

rep(f"\n[runtime] {time.time() - T0:.1f} s")
rep.save()
