"""
r321 / E316 -- Molecules and atoms as probes of the electron's shape, its spin's relation to the medium, and Angstrom-scale forces.

Three precise results come from molecular and atomic experiments:
 (1) The electron's electric dipole moment: |d_e| < 4.1e-30 e cm (HfF+ ions in an effective field of ~23 GV/cm, JILA 2023) [checked].
 (2) The spin of the electron does not couple to a preferred direction/frame: |b~_X,Y| <= 1.5e-31 GeV, |b~_Z| <= 4.4e-30 GeV (torsion pendulum
     with polarised electrons, Heckel et al. 2008) [checked, arXiv:0808.2673].
 (3) The hydrogen molecule's dissociation energy agrees with QED theory to 14 Hz-class precision: D0(ortho-H2) = 35 999.582 834(11) cm^-1 against
     theory 35 999.582 820(26) [checked, arXiv:1902.09471].  That bounds any extra force between nucleons/electrons at 0.1-1 nm.

For each I ask what it demands of the medium picture, and in particular of the two candidates and of the electron-as-defect ideas.

Run: python3 research/r321_electron_roundness_spin_frame_and_short_range_forces.py   (instant)
"""
import math
import os
import sys

import numpy as np
from scipy import constants as sc

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r321_electron_roundness_spin_frame_and_short_range_forces"
R = Report(NAME)
ME_GEV = sc.physical_constants["electron mass energy equivalent in MeV"][0] * 1e-3
HBARC_GEV_M = sc.hbar * sc.c / sc.e / 1e9          # GeV m
LP = 1.616255e-35
LAMBDA_C = sc.hbar / (sc.m_e * sc.c)               # m
R_E = 2.8e-19                                      # point-like limit used in E191 (m)

# ---------------------------------------------------------------------------------------------------------------
R.section("A. The electron's roundness: |d_e| < 4.1e-30 e cm")
# ---------------------------------------------------------------------------------------------------------------
d_e = 4.1e-30 * 1e-2                               # e m
R(f"  d_e/e < {d_e:.1e} m: the centre of the electron's charge is displaced from its spin axis by less than this.")
R(f"    compared with the Compton length {LAMBDA_C:.2e} m: {d_e/LAMBDA_C:.1e}")
R(f"    compared with the electron size limit {R_E:.1e} m (LEP): {d_e/R_E:.1e}   -> any structure of size R >~ 1e-19 m must be round to 1 part in {R_E/d_e:.0e}")
R(f"    compared with the Planck length {LP:.2e} m: {d_e/LP:.1e} Planck lengths")
R("  Standard-model prediction (CKM phase, four loops) is ~1e-44 to 1e-38 e cm [typed]: unobserved, 8+ orders below the bound.")
R("")
R("  What the medium picture says:")
R("   * An EDM along the spin needs parity AND time-reversal violation (CP) at the electron: d.S is odd under both.")
R("   * Candidate A's flow (a polar, T-odd vector) coupled to the spin (axial, T-odd) gives S.v, which is P-odd but T-EVEN: it is not an EDM.  The medium")
R("     itself is not CP-odd; the electron's roundness is not a problem for A or B unless the electron-as-defect (E267) is CP-odd by construction.")
R("   * E267's point/orientation defect has a preferred axis; its charge centre would sit on the axis only if CP-odd terms exist.  Round to 1e-13 of its size: natural.")
R("   * The effective field 23 GV/cm in HfF+ is a RELATIVISTIC-chemistry number.  Schiff's theorem: in a non-relativistic system of point charges the electron's")
R("     EDM is completely screened and has no observable effect; it is unscreened only because the valence electron moves at a sizeable fraction of c near the heavy")
R("     nucleus (Hf: Z alpha = 0.53; the enhancement grows like Z^3 alpha^2, the same relativistic physics that makes gold yellow, r317).")
r_enh = 23e9 / 1e5       # V/cm over lab V/cm
R(f"     Compared with the best laboratory field (~1e5 V/cm) the molecule's effective field is {r_enh:.0e} times larger: molecules are the best electron-shape probes BECAUSE the electron is relativistic in them.")

# ---------------------------------------------------------------------------------------------------------------
R.section("B. The electron's spin and the medium: |b~| <= 1.5e-31 GeV")
# ---------------------------------------------------------------------------------------------------------------
btil = 1.5e-31     # GeV, X,Y components (torsion pendulum)
beta = 1.234e-3
R("  If the medium has a rest frame with 4-velocity u (candidate A), the electron's spin may couple to it through the CPT-odd term b_mu = eps m_e u_mu.")
R(f"  In the lab, which moves at beta = {beta:.2e} through the CMB frame, b_J = eps m_e beta_J.  Heckel et al. bound b~ <= {btil:.1e} GeV (1 sigma).")
eps = btil / (ME_GEV * beta)
R(f"  eps < {btil:.1e} / ({ME_GEV:.3e} GeV x {beta:.2e}) = {eps:.1e}.")
R("  So A's rest frame may couple to the electron's spin at no more than 2e-25 of m_e.  No symmetry forces this to vanish (the operator has dimension 3 and violates CPT only;")
R("  a Lorentz-breaking rest frame has no reason to respect CPT's selection), so it is one more tuning for A, of the same kind as the species-speed tuning (E80, E160).")
R("  B has no frame and no b_mu.  The test cannot be improved much by chemistry; the strongest results come from comagnetometers (He-Xe, Rb), also atomic physics.")
R("  [Not computed: the mapping from b_mu to b~ has O(1) factors, and torsion-pendulum and clock bounds use different combinations; check Kostelecky-Russell data tables for the latest.]")

# ---------------------------------------------------------------------------------------------------------------
R.section("C. Forces at 0.1-1 nm: the H2 dissociation energy")
# ---------------------------------------------------------------------------------------------------------------
d_cm = 35999.582834 - 35999.582820
tot = math.hypot(11e-6, 26e-6)
R(f"  D0(H2): experiment 35 999.582 834(11) - theory 35 999.582 820(26) = {d_cm*1e6:.0f}e-6 cm^-1 +- {tot*1e6:.0f}e-6  (relative {d_cm/36000:.1e} +- {tot/36000:.1e}).")
dE = tot * 1.239842e-4       # eV
R(f"  Energy window for any extra interaction: |dE| < {dE:.1e} eV (1 sigma).")
# a Yukawa-type extra potential V = -alpha5 hbar c e^{-r/lam}/r between the two H nuclei at R = 0.74 A (approximation: pure R-dependence)
Rb = 0.7414e-10
lam_list = [0.1e-10, 0.3e-10, 1e-10, 3e-10, 1e-9]
HBARC_EV_M = sc.hbar * sc.c / sc.e
R("  Strength alpha_5 of an extra attractive Yukawa force between the two protons at the equilibrium distance (crude: V(R)-V(inf) at R = 0.74 A, electron terms ignored):")
for lam in lam_list:
    V1 = HBARC_EV_M * math.exp(-Rb / lam) / Rb
    R(f"    range {lam*1e10:5.1f} A: alpha_5 < {dE/V1:.1e}   (EM alpha = 7.3e-3; gravity between two protons: alpha_G = {sc.G*sc.m_p**2/(sc.hbar*sc.c):.1e})")
R("  So any medium-mediated force between nucleons at Angstrom ranges must be below ~1e-10 of the strength of electromagnetism: the flux channel of E202 (a Gauss-law, charge-coupled force) is")
R("  already EM itself and is included in QED; gravity-like couplings sit 29 orders below the bound.  Nothing to see here for either candidate.")

# ---------------------------------------------------------------------------------------------------------------
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

style(plt)
fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.3))
items = [("Planck length", LP, MUTED), ("electron dipole length d_e/e", d_e, S1), ("size limit (LEP)", R_E, S1), ("Compton length", LAMBDA_C, MUTED)]
for k, (lab, v, col) in enumerate(items):
    ax[0].plot([math.log10(v)], [k], "o", color=col, ms=10)
    ax[0].text(math.log10(v) + 0.5, k, f"{v:.0e} m", va="center", fontsize=8, color=INK_2)
ax[0].set_yticks(range(len(items)))
ax[0].set_yticklabels([i[0] for i in items], fontsize=9)
ax[0].invert_yaxis()
ax[0].set_xlim(-37, -8)
ax[0].set_xlabel("log10 length (m)")
ax[0].set_title("The electron is round to 1e-13 of its size limit")
lam = np.logspace(-11, -8.5, 60)
bound = dE / (HBARC_EV_M * np.exp(-Rb / lam) / Rb)
ax[1].loglog(lam * 1e10, bound, color=S1)
ax[1].axhline(7.3e-3, color=S2, ls="--")
ax[1].text(0.15, 1.2e-2, "electromagnetism", color=S2, fontsize=8)
ax[1].axhline(sc.G * sc.m_p**2 / (sc.hbar * sc.c), color=MUTED, ls="--")
ax[1].text(0.15, 2e-38, "gravity between two protons", color=INK_2, fontsize=8)
ax[1].set_xlabel("range of an extra force (Angstrom)")
ax[1].set_ylabel("largest allowed strength alpha_5")
ax[1].set_title("H2 dissociation energy limits extra forces at Angstrom range")
fig.tight_layout()
save_fig(fig, NAME, "overview")
R.save()
