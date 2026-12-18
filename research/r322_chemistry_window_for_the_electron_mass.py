"""
r322 / E317 -- How much room does chemistry leave for the electron's mass?  (A counterfactual window, not a derivation.)

The medium ideas (E70/E71) write the electron's mass as m = M e^(-x) with x ~ 51.  If chemistry (and the existence of hydrogen)
only works for m_e inside a narrow window, the exponent x is tuned to that window; if the window is wide, x needs only mild
accuracy.  This script computes the window from published thresholds and says what it does and does not imply.

Criteria (each labelled hard [physics] or soft [assumption]):
 1. HARD  hydrogen is stable only if m_e < m_n - m_p - (binding) = 1.293 MeV: above it a proton captures an orbiting electron (p + e -> n + nu).
 2. HARD  free neutrons / stable nuclei need the same inequality for beta-stability; no nuclei decay pattern as we know it above ~1.3 MeV.
 3. SOFT  molecules and solids have definite shapes only if the nuclei's zero-point motion is small: amplitude/bond ~ (m_e/m_p)^(1/4) (0.15 now);
          the Lindemann limit for melting is 0.1-0.2, so a 16x heavier electron doubles the ratio (0.30) and would melt most molecular order.
 4. SOFT  chemical bonds (Rydberg x m/m_e = 13.6 eV x m/m_e) must exceed ~30 kT at 300 K (0.78 eV) for stable chemistry at the temperature of liquid water: m > 0.057 m_e.
Other counterfactual windows (alpha, quark masses) are not treated.

Run: python3 research/r322_chemistry_window_for_the_electron_mass.py   (instant)
"""
import math
import os
import sys

import numpy as np
from scipy import constants as sc

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r322_chemistry_window_for_the_electron_mass"
R = Report(NAME)
ME = sc.physical_constants["electron mass energy equivalent in MeV"][0]
MP = sc.physical_constants["proton mass energy equivalent in MeV"][0]
MN = sc.physical_constants["neutron mass energy equivalent in MeV"][0]
MMU = sc.physical_constants["muon mass energy equivalent in MeV"][0]
MTAU = sc.physical_constants["tau mass energy equivalent in MeV"][0]
MPL_MEV = sc.physical_constants["Planck mass energy equivalent in GeV"][0] * 1e3   # 1.22e22 MeV
KT_EV = sc.k * 300 / sc.e
RY = 13.605693

dnp = MN - MP
R("  Inputs (CODATA 2022 / PDG, from scipy.constants):")
R(f"    m_e = {ME:.6f} MeV, m_p = {MP:.3f}, m_n = {MN:.3f}, m_n - m_p = {dnp:.4f} MeV, M_Planck = {MPL_MEV:.3e} MeV")

R("")
R("  Window for m_e (units of the real m_e):")
hi_hard = (dnp - 13.6e-6) / ME
R(f"    1+2. HARD upper limit  m_e < m_n - m_p = {dnp:.3f} MeV = {hi_hard:.2f} x the real m_e.")
lo = 30 * KT_EV / RY
R(f"    4.   SOFT lower limit  Rydberg x m/m_e > 30 kT(300 K) = {30*KT_EV:.2f} eV: m > {lo:.3f} x the real m_e = {lo*ME:.3f} MeV")
bo_now = (ME / MP) ** 0.25
R(f"    3.   SOFT BO check: (m_e/m_p)^(1/4) = {bo_now:.3f} now; for m = {hi_hard:.2f} x it is {(hi_hard*ME/MP)**0.25:.3f}; for 16x it is {(16*ME/MP)**0.25:.3f} (Lindemann 0.1-0.2).")
R(f"  => allowed: {lo:.2f} x  <  m_e  <  {hi_hard:.2f} x real, a factor of {hi_hard/lo:.0f} in mass = {math.log(hi_hard/lo):.1f} e-folds = {math.log10(hi_hard/lo):.2f} decades.")

x_now = math.log(MPL_MEV / ME)
x_lo = math.log(MPL_MEV / (hi_hard * ME))
x_hi = math.log(MPL_MEV / (lo * ME))
R("")
R(f"  In the exponent form m = M_P e^(-x):  x_now = {x_now:.2f};  chemistry needs x between {x_lo:.2f} and {x_hi:.2f}   (width {x_hi-x_lo:.1f}, i.e. x to +-{(x_hi-x_lo)/2/x_now*100:.0f}% of itself).")
R(f"  A broad prior on x (0 to 100) puts {(x_hi-x_lo)/100*100:.0f}% of its weight in the window (a flat prior in m_e itself is meaningless over 22 decades).")
R("  So: the electron is NOT in a razor-thin chemical window.  The exponent x needs only ~4 e-folds of freedom (8% of 51), which is what E71 found (no fine tuning of M l).")
R(f"  What chemistry does NOT do: it does not explain why x is ~51 rather than 5 or 500.  x = 40 gives m = {math.exp(x_now-40):.0e} x today's electron mass (no hydrogen); x = 60 gives {math.exp(x_now-60):.0e} x (bonds 5000x too weak).")
R("")
R("  Other leptons in the same test:")
for name, m, life in (("muon", MMU, "the muon lives 2.2 us"), ("tau", MTAU, "the tau lives 2.9e-13 s")):
    R(f"    if the lightest charged lepton were the {name} ({m:.1f} MeV = {m/ME:.0f} x m_e): above the hydrogen-stability limit by x{m/dnp:.0f} -> no hydrogen, no atoms as we know them (muonic atoms exist only briefly: {life}).")
R("  So the ordering e << mu << tau is not only 'three generations': the LIGHTEST charged lepton has to sit below 1.3 MeV for atomic chemistry, and the e/mu/tau gaps (207, 3477) then")
R("  play no role in chemistry at all: chemistry sees only the lightest state, which is why chemistry says nothing about generations.")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

style(plt)
fig, ax = plt.subplots(figsize=(9.5, 3.8))
ax.axvspan(math.log10(lo * ME), math.log10(hi_hard * ME), color=S3, alpha=0.25, label="chemistry works (this script's thresholds)")
for name, m, col in (("electron", ME, S1), ("muon", MMU, S2), ("tau", MTAU, S2)):
    ax.plot([math.log10(m)], [0.5], "o", color=col, ms=10)
    ax.text(math.log10(m), 0.62, name, ha="center", fontsize=9, color=INK_2)
ax.axvline(math.log10(dnp), color=MUTED, ls="--")
ax.text(math.log10(dnp) + 0.05, 0.12, "m_n - m_p = 1.29 MeV\n(hydrogen unstable above)", fontsize=8, color=INK_2)
ax.axvline(math.log10(lo * ME), color=MUTED, ls="--")
ax.text(math.log10(lo * ME) - 0.05, 0.12, "bonds weaker than 30 kT\nat 300 K below", fontsize=8, color=INK_2, ha="right")
ax.set_ylim(0, 1)
ax.set_yticks([])
ax.set_xlabel("log10 of the lightest charged lepton's mass (MeV)")
ax.set_title("Chemistry allows a factor ~45 in the electron's mass, not a razor-thin window")
ax.legend(loc="upper right", fontsize=8)
fig.tight_layout()
save_fig(fig, NAME, "overview")
R.save()
