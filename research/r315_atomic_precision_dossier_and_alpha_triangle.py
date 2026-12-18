"""
r315 / E310 -- What atomic and molecular precision data say about the electron: a dossier, and the alpha triangle.

Shivam's idea: chemistry and atomic physics may give clues about the electron.  This first script does two jobs.

(A) The alpha triangle.  Three independent routes give the fine-structure constant to ~1e-10:
      Cs atom recoil (Berkeley 2018), Rb atom recoil (Paris 2020), and the electron g-2 (Harvard 2023) read through QED.
    I rebuild the QED series for a_e (coefficients typed from the literature), CHECK that it turns the Harvard a_e into the
    published alpha, then ask how far each alpha's prediction sits from the measured a_e.  This is a real, open 5-sigma
    spread in atomic physics (Cs vs Rb), so it is the first candidate for "an inconsistency a medium could address".
(B) The dossier: for each precisely measured property of the electron, the number, where it comes from, and what it
    demands of a model of the electron or the medium.  Numbers marked [typed] come from the literature (checked against the
    papers during this session where noted) and are not re-derived here.

Run: OMP_NUM_THREADS=1 python3 research/r315_atomic_precision_dossier_and_alpha_triangle.py   (instant)
"""
import math
import os
import sys

import numpy as np
from scipy import constants as sc
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r315_atomic_precision_dossier_and_alpha_triangle"
R = Report(NAME)

# ---------------------------------------------------------------------------------------------------------------
R.section("A. The alpha triangle: Cs recoil, Rb recoil and the electron g-2")
# ---------------------------------------------------------------------------------------------------------------
# inverse alpha, value and 1-sigma (checked on arXiv:2506.18328 during this session)
ainv = {
    "Cs recoil (Berkeley 2018, Parker)": (137.035999046, 27e-9),
    "Rb recoil (Paris 2020, Morel)": (137.035999206, 11e-9),
    "electron g-2 + QED (Harvard 2023)": (137.035999166, 15e-9),
}
names = list(ainv)
R("  1/alpha  values [typed, checked against arXiv:2506.18328]:")
for n in names:
    v, s = ainv[n]
    R(f"    {n:38s} {v:.9f} +- {s*1e9:.0f}e-9   (relative {s/v:.1e})")
R("")
R("  Pairwise differences (in 1/alpha), with combined 1-sigma:")
pairs = [(0, 1), (0, 2), (1, 2)]
for i, j in pairs:
    d = ainv[names[j]][0] - ainv[names[i]][0]
    s = math.hypot(ainv[names[i]][1], ainv[names[j]][1])
    R(f"    {names[j][:12]:12s} - {names[i][:12]:12s} = {d*1e9:+7.1f}e-9  +- {s*1e9:4.1f}e-9   = {d/s:+5.2f} sigma  (relative {d/137.036:+.2e})")

# QED series for a_e.  Coefficients of (alpha/pi)^n (Aoyama-Kinoshita-Nio 2019; typed).
C = {1: 0.5, 2: -0.328478965579193, 3: 1.181241456587, 4: -1.9122457649, 5: 6.737}
C5_ERR = 0.159
# mass-dependent pieces (typed): muon and tau loops
A2_mu = {2: 5.19738668e-7, 3: -7.37394164e-6, 4: 9.16197071e-4}
A2_tau = {2: 1.83798e-9, 3: -6.5830e-8, 4: 7.42e-6}
A3_6 = 1.9e-13 / (1.0)  # (alpha/pi)^3 coefficient of the mu-tau term, tiny [typed, order of magnitude only]
A_HAD = 1.705e-12      # hadronic vacuum polarisation + light-by-light [typed, ~1% uncertain]
A_EW = 0.0297e-12      # electroweak


def a_e_theory(alpha):
    x = alpha / math.pi
    a = sum(C[n] * x**n for n in C)
    a += sum(A2_mu[n] * x**n for n in A2_mu) + sum(A2_tau[n] * x**n for n in A2_tau)
    a += A3_6 * x**3
    a += A_HAD + A_EW
    return a


A_EXP = 1.15965218059e-3   # Harvard 2023  [typed; arXiv:2209.13084]; sigma 1.3e-13
A_EXP_ERR = 1.3e-13
alpha_from_ae = brentq(lambda al: a_e_theory(al) - A_EXP, 1 / 137.1, 1 / 136.9, xtol=1e-18)
R("")
R(f"  Self-check of the series: the Harvard a_e = {A_EXP:.11e} gives 1/alpha = {1/alpha_from_ae:.9f}")
R(f"  (published 137.035999166(15)): difference {(1/alpha_from_ae-137.035999166)*1e9:+.1f}e-9, i.e. {(1/alpha_from_ae-137.035999166)/15e-9:+.2f} of the quoted sigma.")
R(f"  Series pieces at alpha = 1/137.036: ", ", ".join(f"C{n}:{C[n]*(1/137.036/math.pi)**n:+.3e}" for n in C))

R("")
R("  a_e predicted from each alpha, minus the Harvard measurement (units 1e-14; sigma from alpha's error and a_e error):")
da_dalpha = (a_e_theory(1 / 137.036 * 1.000001) - a_e_theory(1 / 137.036)) / (1e-6 * (1 / 137.036))
for n in names:
    v, s = ainv[n]
    al = 1 / v
    pred = a_e_theory(al)
    s_a = abs(da_dalpha) * al * (s / v)
    tot = math.hypot(s_a, A_EXP_ERR)
    R(f"    {n:38s} a_e(pred) - a_e(exp) = {(pred-A_EXP)*1e14:+8.1f}e-14   (sigma {tot*1e14:5.1f}e-14)  -> {(pred-A_EXP)/tot:+5.2f} sigma")
R("  (the 10th-order coefficient 6.737 +- 0.159 adds +-1 e-14; hadronic term +-1e-14: both far below these differences)")

R("")
R("  What would be needed to heal the Cs-Rb split?  Relative gap in alpha:")
gap = (ainv[names[1]][0] - ainv[names[0]][0]) / 137.036
R(f"    Cs and Rb 1/alpha differ by {gap:.2e} of itself.  Recoil measures h/m_atom, so a species-dependent change in the recoil")
R(f"    velocity of {gap/2:.1e} (alpha ~ sqrt of it) between Cs and Rb would do it.  Compare the best bound on any species-")
R("    dependent inertia/weight difference: eta(Ti,Pt) = 1.5e-15 (MICROSCOPE final, [typed]) and, for the electron against a nucleon,")
R("    |k_e - k_n| < 2.1e-10 (E262).  Atoms-in-free-fall (Rb vs K, 1e-9 level) are comparable in size but are weight tests, not recoil tests.")
R("    => a medium effect acting on Cs and Rb differently at the 1e-9 level would be a new kind of effect (not EP-type); nothing in")
R("       the medium picture predicts one.  Most likely an experimental systematic (wavefront/phase, as Parker et al. discuss).")

# ---------------------------------------------------------------------------------------------------------------
R.section("B. The electron dossier: precise numbers, and what each demands")
# ---------------------------------------------------------------------------------------------------------------
dos = [
    # (property, value, status, demand)
    ("Charge neutrality of atoms |q_p + q_e|/e", "< 1e-21 [typed]", "measured",
     "all electrons carry the same charge to 1e-21 (E71 used it); gauge-wave zero mode must be exactly flat"),
    ("Electron mass universality, free vs bound in H-like 12C5+, 28Si13+ (Penning trap g-factor)", "agree to ~1e-11 [typed]", "measured",
     "binding energy up to 2e-4 m c^2 (Si: Z alpha = 0.10) adds inertia exactly as E=mc^2: needs ONE light cone"),
    ("Electron g-2 vs QED+SM (using Rb alpha)", f"theory(Rb alpha) - exp = {(a_e_theory(1/ainv[names[1]][0])-A_EXP)*1e14:+.0f}e-14 (+-16e-14); with Cs alpha {(a_e_theory(1/ainv[names[0]][0])-A_EXP)*1e14:+.0f}e-14 (+-26e-14)", "computed above",
     "no room for structure: a_e agrees at 1e-10 relative; a compositeness scale Lambda gives delta_a ~ (m/Lambda)^2"),
    ("H 1S-2S frequency", "2 466 061 413 187 035(10) Hz = 4e-15 relative [typed]", "measured",
     "QED + electron/proton masses; theory limited by the proton radius (other thread)"),
    ("Positron vs electron: charge/mass/g", "|m+ - m-|/m < 8e-9, g-factors equal to 2e-12 [typed]", "measured",
     "particle and antiparticle exactly mirror: CPT-exact structure in the medium"),
    ("Electron EDM", "|d_e| < 4.1e-30 e cm (HfF+, 90%, E_eff ~ 23 GV/cm) [checked]", "measured (molecular ion)",
     "no CP-odd orientation: a defect with an axis (E267) must not shift charge along its spin: length 4e-32 m"),
    ("Pauli exclusion for electrons", "beta^2/2 < 4.2e-29 (VIP-2, copper) [checked]", "measured",
     "exchange antisymmetry holds to 29 digits: must be algebraic (fermion statistics), not an approximate overlap effect"),
    ("Drift of alpha, mu = m_p/m_e", "1.0(1.1)e-18/yr and -8(36)e-18/yr [checked, Lange 2021]", "measured (clocks)",
     "constants of the medium are constant: any m_e set by a changing medium variable has coupling < ~1e-6 (see r319)"),
    ("Electron's Lorentz-violating coefficients (c_XY etc.)", "about 1e-20 in space-space components (Yb+, 2019) [checked]", "measured (clocks)",
     "a rest frame in the medium must not show up in the electron's kinetic term to ~1e-20 (see r318)"),
    ("Electron's size", "< 2.8e-19 m [typed; LEP contact-interaction bound as used in E191]", "measured (scattering)",
     "the wall behind five kills (E271); atomic data alone give only ~1e-16..1e-15 m (see r316)"),
]
for p, v, st, d in dos:
    R(f"  * {p}")
    R(f"      value: {v}  [{st}]")
    R(f"      demands: {d}")

R.section("C. Open discrepancies in atomic data and whether the medium could address them")
disc = [
    ("Cs vs Rb recoil alpha", f"{(ainv[names[1]][0]-ainv[names[0]][0])/math.hypot(27e-9, 11e-9):.1f} sigma", "computed above",
     "needs a species-dependent recoil effect 6e-10; no medium mechanism predicts it; experimental systematic more likely"),
    ("a_e(SM, Cs alpha) vs a_e(exp)", f"{(a_e_theory(1/ainv[names[0]][0])-A_EXP)/math.hypot(abs(da_dalpha)*(1/ainv[names[0]][0])*(27e-9/137.036), A_EXP_ERR):+.1f} sigma", "computed above",
     "same as above; a_e from Rb alpha is fine"),
    ("Yb+ / Yb King-plot nonlinearity", "4.3 sigma second source after nuclear structure (Hur 2022) [checked]", "measured",
     "a new boson coupling electrons to neutrons is allowed, not required; the medium makes no such force (E202: EM-like channel only)"),
    ("Proton radius, muon g-2, Hubble, lithium", "separate anomalies thread", "-", "not treated here"),
]
for p, s, st, d in disc:
    R(f"  * {p}: {s} [{st}] -> {d}")

# ---------------------------------------------------------------------------------------------------------------
style_ok = True
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

style(plt)
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
base = 137.035999166
xs = [0, 1, 2]
cols = [S2, S1, S3]
for k, n in enumerate(names):
    v, s = ainv[n]
    ax[0].errorbar([(v - base) * 1e9], [k], xerr=[s * 1e9], fmt="o", color=cols[k], capsize=4, ms=7)
    ax[0].text((v - base) * 1e9, k + 0.22, n.split(" (")[0], ha="center", fontsize=9, color=INK_2)
ax[0].set_yticks([])
ax[0].set_xlabel("1/alpha - 137.035999166   (units of 1e-9)")
ax[0].set_title("Three routes to alpha: Cs and Rb differ by 5.5 sigma")
ax[0].axvline(0, color=MUTED, ls="--", lw=1)
ax[0].set_ylim(-0.6, 2.8)

rel = {"|d_e| (cm)\n4e-30 e cm": 4.1e-30, "Pauli violation\nbeta^2/2": 4.2e-29, "alpha drift\n/yr": 1.0e-18, "mu drift\n/yr": 3.6e-17,
       "Lorentz c_XY": 8e-21, "bound-e mass\nuniversality": 1e-11, "a_e vs SM\nrelative": 1.1e-10, "H 1S-2S\nrelative": 4e-15}
labs = list(rel)
vals = [rel[k] for k in labs]
ax[1].barh(range(len(labs)), np.log10(vals), color=S1, height=0.6)
ax[1].set_yticks(range(len(labs)))
ax[1].set_yticklabels(labs, fontsize=8)
ax[1].set_xlabel("log10 of the precision / bound (dimensionless or as labelled)")
ax[1].set_title("Precision or bound, log scale (units differ per bar)")
ax[1].invert_xaxis()
fig.tight_layout()
save_fig(fig, NAME, "overview")
R.save()
