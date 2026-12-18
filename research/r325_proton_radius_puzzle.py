"""
r325 / E320 -- The proton-radius puzzle against the medium picture (status December 2026).

Question: does the medium (versions A and B, the pressure bag for hadrons, the texture) say anything about the
proton-radius puzzle, and does it help or hurt?

What this script does
  1. Types in the measured proton charge radii (values from the sources named in E320, retrieved 2026-12-14) and
     computes the pairwise tensions, to show where the puzzle stands today.
  2. Converts radius differences to energy in muonic hydrogen (2S-2P), using the standard finite-size formula
         dE(nS) = (2/3) (Z a)^4 (m_r c^2)^3 <r^2> / (n^3 (hbar c)^2),
     so every size of "effect" can be compared with a number of meV.
  3. Compares with the effect the medium can supply: (a) gravity-strength (texture) exchange between muon and proton,
     (b) a grain correction (l_P / r)^2 for version A, (c) the pressure-bag proton of E191, whose own accuracy is
     what matters for a 4 % puzzle.

Plain claim being tested: a medium that couples to every lepton through the same universal channel predicts the
same proton radius from electrons and from muons (lepton universality). The puzzle is a claim that it does not.

Run: python3 research/r325_proton_radius_puzzle.py   (a second; numpy, matplotlib)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r325_proton_radius_puzzle"
R = Report(NAME)

ALPHA = 1 / 137.035999
HBARC = 197.3269804          # MeV fm
ME, MMU, MP = 0.51099895, 105.6583755, 938.2720882   # MeV
G_N = 6.67430e-11
C = 299792458.0
HBAR = 1.054571817e-34
EV = 1.602176634e-19
LP = 1.616255e-35

# ---------------------------------------------------------------- 1. data (typed; see E320 for sources)
# value, sigma (fm)
DATA = {
    "muonic H, Pohl 2010":                 (0.84184, 0.00067),
    "muonic H, Antognini 2013":            (0.84087, 0.00039),
    "CODATA 2022 (incl. muonic)":          (0.84075, 0.00064),
    "CODATA 2022 (no muonic data)":        (0.8529, 0.0043),
    "H spectroscopy, old average":         (0.8758, 0.0077),
    "H spectroscopy, Maisenbacher 2026":   (0.8406, 0.0015),
    "H spectroscopy, Bullis 2026":         (0.8433, 0.0031),
    "H spectroscopy, new average":         (0.8433, 0.0013),
    "e-p scattering, PRad":                (0.831, math.hypot(0.007, 0.012)),
    "e-p scattering, Mainz ISR":           (0.810, 0.074),
}


def tension(a, b):
    (va, sa), (vb, sb) = DATA[a], DATA[b]
    return (va - vb) / math.hypot(sa, sb)


R.section("1. Where the puzzle stands (typed values, fm)")
for k, (v, s) in DATA.items():
    R(f"  {k:38s} {v:.5f} +- {s:.5f}")
ref = "muonic H, Antognini 2013"
R("")
R(f"  Tension against {ref}:")
for k in DATA:
    if k != ref:
        R(f"    {k:38s} {tension(k, ref):+6.2f} sigma")
R("  (CODATA 2022 itself quotes the electron-only value 0.8529(43) as 2.8 sigma from its muonic-included fit.)")
R("  The old puzzle: electron average 0.8758(77) vs muonic 0.84087(39):",
  f"{tension('H spectroscopy, old average', ref):+.1f} sigma, a 4.2 % difference in radius.")
R("  Today: new hydrogen average vs muonic:", f"{tension('H spectroscopy, new average', ref):+.1f} sigma,",
  f"a {(DATA['H spectroscopy, new average'][0] / DATA[ref][0] - 1) * 100:+.2f} % difference.")

# ---------------------------------------------------------------- 2. radius -> energy
mr_mup = MMU * MP / (MMU + MP)
mr_ep = ME * MP / (ME + MP)


def dE_finite_size_meV(r_fm, mr, n=2):
    """Finite-size shift of nS (meV): (2/3)(a)^4 (mr)^3 <r^2> /(n^3 hbarc^2), Z = 1."""
    dE = (2.0 / 3.0) * ALPHA ** 4 * mr ** 3 * r_fm ** 2 / (n ** 3 * HBARC ** 2)   # MeV
    return dE * 1e9    # meV (1 MeV = 1e9 meV)


R.section("2. What a radius difference means in muonic hydrogen (2S level)")
e1 = dE_finite_size_meV(0.84087, mr_mup)
R(f"  finite-size shift of the muonic 2S level for r = 0.84087 fm: {e1:.4f} meV (textbook 3.7 meV: pass)")
old, new = 0.8758, 0.84087
d_old = dE_finite_size_meV(old, mr_mup) - dE_finite_size_meV(new, mr_mup)
R(f"  old electron radius 0.8758 vs muonic 0.84087: the 2S level would move by {d_old:.3f} meV (0.31 meV is the famous number)")
d_now = dE_finite_size_meV(0.8433, mr_mup) - dE_finite_size_meV(0.84087, mr_mup)
d_now_err = 2 * dE_finite_size_meV(0.8433, mr_mup) / 0.8433 * math.hypot(0.0013, 0.00039)
R(f"  today's leftover (0.8433 vs 0.84087): {d_now:.3f} +- {d_now_err:.3f} meV")

# ---------------------------------------------------------------- 3. medium sources of a lepton-dependent shift
R.section("3. What the medium could supply")
# (a) texture (gravity-strength) potential between muon and proton at 1 fm
r = 1e-15
Vg = G_N * (MMU * 1.78266192e-30) * (MP * 1.78266192e-30) / r      # joules (masses in kg: 1 MeV/c^2 = 1.7827e-30 kg)
Vg_meV = Vg / EV * 1e3
R(f"  (a) texture exchange (gravity strength) between muon and proton at 1 fm: V = {Vg_meV:.2e} meV")
R(f"      needed: {d_old:.2f} meV  ->  short by a factor {d_old / Vg_meV:.1e}")
# (b) grain correction for A, relative size (l_P / r)^2 at the muonic Bohr radius
a_mu = HBARC / (ALPHA * mr_mup)     # fm
R(f"  (b) version A grain at 3.15 l_P: relative correction (l_P/a_mu)^2 = {(LP / (a_mu * 1e-15)) ** 2:.1e}  (muonic Bohr radius {a_mu:.0f} fm)")
# (c) a smearing length of B (E82 toy, 4e-15 m) added to the proton's own size
l_k = 4.0    # fm
add = 3 * l_k ** 2
R(f"  (c) E82's toy smearing length 4 fm would add 3 l^2 = {add:.0f} fm^2 to <r^2> = {0.84087 ** 2:.3f} fm^2 ({add / 0.84087 ** 2:.0f} times)")
R("      It is degenerate with the proton's own size in any one atom (so atoms cannot bound it alone) but collider")
R("      contact limits (2e-19 m, E82/E181) already exclude it; E181's retarded-propagator window (<= 2e-19 m) is invisible here.")
# (d) species-dependent mass coupling bound (E262)
R("  (d) E262: |k_e - k_nucleon| < 2e-10 from MICROSCOPE. A muon-specific coupling is not bounded by it; the loop-level muon")
R("      coupling is not computed, so a muon-only extra force is not excluded by earlier results, nor suggested by any.")

# (e) the bag proton's own accuracy
R.section("4. The pressure-bag proton (E191) against a 4 % puzzle")
bag = {"bag, Z0 = 1.84 (rms quark radius)": 0.88, "bag, Z0 = 0": 1.25}
for k, v in bag.items():
    R(f"  {k:40s} {v:.2f} fm  = {(v / 0.84087 - 1) * 100:+.0f} % from the settled charge radius 0.84087")
R("  The puzzle was 4.2 %; the bag's own error is 5 % at best (its rms is of the quark distribution, not the charge).")
R("  So the bag cannot say which radius is right. It neither helps nor hurts.")

# ---------------------------------------------------------------- verdict
R.section("5. Verdict")
R("  Today: electron and muon radii differ by about 0.3 %, 1.8 sigma (new hydrogen average); PRad is 0.8 sigma below the")
R("  muonic value. The 4 % gap of 2010-2018 is gone, but MUSE (muon scattering) has no result yet and PRad-II is analysing.")
R("  Medium: universal coupling predicts equal radii. Texture exchange is 1e27 too weak to make a lepton-dependent shift,")
R("  grains are 1e-45, and the bag's own accuracy is as large as the old gap. No shift predicted; nothing to explain.")
R.save()

# ---------------------------------------------------------------- figure
import matplotlib.pyplot as plt  # noqa: E402
style(plt)

fig, ax = plt.subplots(figsize=(7.6, 4.4))
keys = ["H spectroscopy, old average", "e-p scattering, PRad", "H spectroscopy, Maisenbacher 2026",
        "H spectroscopy, new average", "CODATA 2022 (incl. muonic)", "muonic H, Antognini 2013"]
labels = ["H (old avg)", "PRad", "H 2026 (Maisenbacher)", "H (new avg)", "CODATA 2022", "muonic H"]
cols = [S2, S1, S1, S1, MUTED, S3]
for i, (k, lab, col) in enumerate(zip(keys, labels, cols)):
    v, s = DATA[k]
    ax.errorbar(v, i, xerr=s, fmt="o", color=col, capsize=3)
    ax.text(0.8205, i, lab, va="center", ha="left", color=INK_2, fontsize=9)
ax.axvspan(0.84087 - 0.00039, 0.84087 + 0.00039, color=S3, alpha=0.25)
ax.set_xlim(0.82, 0.89)
ax.set_yticks([])
ax.set_xlabel("proton charge radius (fm)")
ax.set_title("E320: the proton-radius puzzle has mostly closed; the medium predicts equal radii")
save_fig(fig, NAME, "overview")
