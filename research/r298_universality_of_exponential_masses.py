"""
r298 / E293 -- Is a mass made by coupling (an overlap, m = c M0 exp(-M0 d)) compatible with the universality of free fall?

E262 (r267) bounded a mass that depends on the medium through a power law, m ~ N^k: |k_e - k_nucleon| < 2.1e-10 (MICROSCOPE).
An overlap mass is different in one way: it is EXPONENTIALLY sensitive to the condensate between the walls (E290 section D:
d ln m / d M_between = -(M0 d - 1/2)).  So a tiny shift of the hidden geometry moves ln m by x = ln(M0/m) times as much,
14 to 51 times for the electron, and a nucleon, whose mass comes from dimensional transmutation m_N ~ M0 exp(-x_N), responds
with x_N = ln(M0/m_N) if the gauge coupling is also set by the same geometry (1/g^2 ~ hidden size), or not at all if it is not.

This script (no new numerics beyond E290's exact two-wall solution; experimental numbers are typed) computes
A. sensitivities of e, mu, tau and the nucleon to the hidden size d, for several wall scales M0 and for three assumptions;
B. the bound on beta = d ln d / d phi (how much the hidden size may change per unit gravitational potential) from MICROSCOPE,
   from the clock/drift tests, from the Coulomb-energy composition effect, and from the clock-redshift test;
C. what it means for a dynamical modulus (mass and range) and for thermal / cosmic evolution;
D. the same bound for a plain Higgs-vev picture (m_e = y v), for comparison.

[typed] MICROSCOPE final (Touboul 2022), Galileo 5/6, molecular-hydrogen mu limits, Eot-Wash short-range limit ~50 micrometres: from memory.
Run: python3 research/r298_universality_of_exponential_masses.py   (instant)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r298_universality_of_exponential_masses"
R = Report(NAME)
U_MEV = 931.49410242
ME, MMU, MTAU, MN = 0.51099895069, 105.6583755, 1776.93, 938.9      # MeV (MN: nucleon mass, average)
MPL = 1.220890e22                                                   # MeV
HBARC_EV_M = 1.973269804e-7                                          # eV m

# MICROSCOPE / composition numbers as in E262
bodies = {"Ti": (22, 47.867), "Pt": (78, 195.084)}
fe = {n: Z * ME / (A * U_MEV) for n, (Z, A) in bodies.items()}
d_fe = fe["Ti"] - fe["Pt"]
# Coulomb energy fraction (liquid-drop volume Coulomb term 0.711 Z^2 / A^(1/3) MeV) per unit rest mass
fc = {n: 0.711 * Z ** 2 / A ** (1 / 3) / (A * U_MEV) for n, (Z, A) in bodies.items()}
d_fc = fc["Ti"] - fc["Pt"]
ETA_BOUND = (1.5 + 1.96 * math.hypot(2.3, 1.5)) * 1e-15              # 95 % bound on |eta|, as in E262
R.section("0. Inputs")
R(f"  electron mass fraction Ti - Pt = {d_fe:.3e};  Coulomb-energy fraction Ti - Pt = {d_fc:.3e} (liquid-drop, typed formula)")
R(f"  MICROSCOPE 95 % bound |Delta k| < {ETA_BOUND:.2e}   (E262: |k_e - k_N| < {ETA_BOUND / d_fe:.2e} when only the electron term counts)")

# ---------------------------------------------------------------------------------------------------------------------
R.section("A. Sensitivity of masses to the hidden size d:  s_i = d ln m_i / d ln d")
R("  Overlap mass: m = c M0 exp(-M0 d): s_i = -(x_i - 1/2) ~ -x_i with x_i = ln(M0 / m_i)  (exact solution, E290 section D).")
R(f"  {'wall scale M0':26s} {'x_e':>7s} {'x_mu':>7s} {'x_tau':>7s} {'x_N':>7s}   |s_e - s_N| if x_N follows d    if the nucleon does not respond")
walls = [("0.7 TeV", 0.7e6), ("1 TeV", 1e6), ("10 TeV", 1e7), ("1e16 GeV", 1e22), ("Planck mass", MPL)]
rowsA = []
for nm, M in walls:
    xe, xm, xt, xN = (math.log(M / m) for m in (ME, MMU, MTAU, MN))
    tied = (xe - 0.5) - (xN - 0.5)                    # = ln(m_N / m_e): independent of M0
    untied = xe - 0.5
    rowsA.append((nm, M, xe, xm, xt, xN, tied, untied))
    R(f"  {nm:26s} {xe:7.2f} {xm:7.2f} {xt:7.2f} {xN:7.2f}   {tied:10.2f}                  {untied:10.2f}")
R("  If the gauge coupling at the wall scale is set by the same geometry (1/g^2 ~ d, as for a field living in the hidden direction),")
R("  the nucleon mass m_N ~ M0 exp(-2 pi / (b0 alpha_s)) moves with d too, and only the DIFFERENCE counts: ln(m_N/m_e) = 7.5 for every M0.")
R("  If the nucleon does not respond, the electron's own x_e (14 to 51) counts in full.")

# ---------------------------------------------------------------------------------------------------------------------
R.section("B. How rigid must the hidden size be?  beta = d ln d / d phi  (phi = Newtonian potential, so m_i changes as exp(-x_i beta phi))")
R("  Free fall (MICROSCOPE, Ti vs Pt): Delta k_body = d_fe * (k_e - k_N) [+ Coulomb term if alpha also moves], k_i = s_i * beta.")
for nm, M, xe, xm, xt, xN, tied, untied in rowsA:
    b_e_tied = ETA_BOUND / (d_fe * tied)
    b_e_untied = ETA_BOUND / (d_fe * untied)
    # if alpha_em also follows d: 1/alpha ~ d => d ln alpha / d ln d = -1; Coulomb energy fraction responds: Delta k = d_fc * (-1) * beta
    b_c = ETA_BOUND / abs(d_fc * 1.0)
    b_all = ETA_BOUND / abs(-d_fe * tied - d_fc)     # electron term and Coulomb term have opposite signs and partly cancel
    R(f"  M0 = {nm:11s}: |beta| < {b_e_tied:.1e} (electron term, nucleon follows d), < {b_e_untied:.1e} (nucleon does not), "
      f"< {b_c:.1e} (Coulomb term alone, alpha ~ 1/d); all three together (tied): < {b_all:.1e}")
R("  Other tests of the same beta (typed):")
bcl = 2.5e-5 / (rowsA[1][2] - 0.5)
R(f"    clock redshift (Galileo 5/6, |Z| < 2.5e-5, frequencies scale with m_e): |beta| < {bcl:.1e} at M0 = 1 TeV (x_e = {rowsA[1][2]:.1f})")
R(f"    drift of m_p/m_e (|d ln mu / d ln a| < 1.4e-7): |d ln d / d ln a| < {1.4e-7 / rowsA[1][6]:.1e} per e-fold of expansion (nucleon follows d), "
  f"{1.4e-7 / rowsA[1][7]:.1e} (it does not)")
R(f"    laboratory drift (|d ln mu/dt| < 1e-16 / yr, typed): |d ln d / dt| < {1e-16 / rowsA[1][6]:.1e} / yr = {1e-16 / rowsA[1][6] / 7.0e-11:.1e} H0")
R("  So the hidden size must not respond to gravitational potentials at the level 1e-11 to 1e-12 per unit phi (Earth: phi = 7e-10, Sun at Earth: 1e-8),")
R("  i.e. it is a rigid property of the medium, not a field that gravity and matter can push around.")

# ---------------------------------------------------------------------------------------------------------------------
R.section("C. If the hidden size is a dynamical modulus (radion) with gravity-strength coupling, what must its mass be?")
R("  Coupling to matter: a scalar sourced by T^mu_mu with beta ~ O(1) in gravity units gives a force between bodies A, B of strength alpha_AB * G m_A m_B,")
R("  alpha_AB ~ (s_A - s_ref)(s_B - s_ref) beta^2 / 4 (up to an O(1) normalisation, [guess]).  The composition-dependent piece involves the electron / nucleon difference.")
dif = rowsA[1][6]
for beta in (1.0, 0.1, 1e-3):
    alpha = (dif * beta / 2) ** 2
    R(f"  beta = {beta:g}: composition-dependent coupling ~ {alpha:.2g} x gravity")
R("  The torsion-balance limit alpha < 1 for ranges above about 50 micrometres [typed] and alpha < 1e-4..1e-9 composition-dependent at cm to km (Eot-Wash [typed])")
R("  would then force the modulus to be heavy: m_mod >~ hbar c / 50 um = " + f"{HBARC_EV_M / 50e-6 * 1e3:.1f} meV (a range under ~50 micrometres) at beta ~ 1.")
R("  Alternatively beta must be tiny (section B), i.e. no gravity-strength modulus: the hidden size is a rigid input of the medium.")
R("  Either way the exponent M0 d is a number fixed once; the requirement is stiffness, which the E71 'what fixes the circle's size' (Goldberger-Wise) must supply.")

R.section("C2. Thermal and cosmic robustness (guess)")
for nm, T in (("BBN, 1 MeV", 1.0), ("electroweak epoch, 100 GeV", 1e5), ("recombination, 0.26 eV", 2.6e-7)):
    for M in (1e6,):
        eps = (T / M) ** 2
        R(f"  T = {nm:28s}: thermal shift of the condensate ~ (T/M0)^2 = {eps:.1e} at M0 = 1 TeV  ->  delta ln m_e ~ x_e * eps = {rowsA[1][2] * eps:.1e}")
R("  [guess] a thermal correction of order (T/M0)^2 to the condensate is negligible from BBN on (1e-11 and below) but is 14 % in m_e at the")
R("  electroweak epoch for M0 = 1 TeV (the wall melts at T ~ M0): the electron mass was not a constant before BBN, which nothing tests.")

# ---------------------------------------------------------------------------------------------------------------------
R.section("D. The same bound for a plain Higgs-vev mass (m_e = y v, nucleon mass nearly independent of v)")
R("  m_e ~ v (x = 1); nucleon m_N has d ln m_N / d ln v ~ 0.07 (quark-mass fraction of the nucleon mass, [typed], sigma-term-like).")
dv = 1.0 - 0.07
bv = ETA_BOUND / (d_fe * dv)
R(f"  |d ln v / d phi| < {bv:.1e}  (compare E262: |k_e - k_N| < {ETA_BOUND / d_fe:.1e}).")
R("  The vev picture is {:.0f} times less constrained than the exponential overlap with M0 = 1 TeV, but equally 'rigid': any such field must be a constant of the medium.".format(rowsA[1][7] / dv))
R("  Not covered: mu and tau couple to ordinary matter only through loops; their sensitivities x_mu, x_tau are untested by free fall.")
R.save()

# ---------------------------------------------------------------------------------------------------------------------
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, ax = plt.subplots(figsize=(8, 4.2))
labs = [r[0] for r in rowsA]
xs = np.arange(len(rowsA))
ax.bar(xs - 0.2, [ETA_BOUND / (d_fe * r[6]) for r in rowsA], 0.4, color=S1, label="nucleon follows d (difference ln(m_N/m_e) = 7.5)")
ax.bar(xs + 0.2, [ETA_BOUND / (d_fe * r[7]) for r in rowsA], 0.4, color=S2, label="nucleon does not follow d (x_e in full)")
ax.axhline(bv, color=INK_2, lw=1)
ax.text(0, bv * 1.5, "plain Higgs-vev picture", fontsize=8, color=INK_2)
ax.set_yscale("log")
ax.set_xticks(xs)
ax.set_xticklabels(labs)
ax.set_ylabel("upper bound on |d ln d / d phi|")
ax.set_xlabel("wall scale M0")
ax.set_title("How rigid the hidden size must be (MICROSCOPE, electron term)")
ax.legend(fontsize=8)
save_fig(fig, NAME, "bounds")
