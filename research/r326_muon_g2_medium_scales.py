"""
r326 / E321 -- The muon g-2 puzzle against the medium picture (status December 2026).

Question: after Fermilab's final result and the 2025 theory White Paper, is there still a g-2 anomaly, and does the
medium (A, B, texture, family bosons from the lepton thread, the bag picture of hadrons) shift a_mu by an amount that
matters?

What this script does
  1. Types the experimental and theoretical numbers (sources in E321) and computes the size of the gap under each
     choice of the hadronic vacuum polarisation (lattice-based WP25, old data-driven WP20).
  2. Computes the shift in a_mu from the medium's candidate sources:
       - a generic dipole from a scale Lambda: delta a = C (m_mu/Lambda)^2, C from 1 (tree-like) to alpha/pi (loop),
         applied to version A's grain (3.15 l_P) and to version B's smearing window (1e-28 to 2e-19 m);
       - texture (graviton) exchange: G m^2/(hbar c);
       - the lepton thread's family bosons (E273, Sumino): couplings g_F^2 = 4 pi alpha_F, masses >= 55 TeV, with the
         one-loop neutral-vector formula and the chirality-enhanced tau term;
       - the hadronic vacuum polarisation as a place the bag/flux-tube picture could enter: needed accuracy.
  3. Reports how far each is from the 63e-11 theory error and the 14.5e-11 experimental error.

Plain claim being tested: the medium has no handle on a_mu at the 1e-10 level.

Run: python3 research/r326_muon_g2_medium_scales.py   (a few seconds; numpy, scipy, matplotlib)
"""
import math
import os
import sys

import numpy as np
from scipy.integrate import quad

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r326_muon_g2_medium_scales"
R = Report(NAME)

ALPHA = 1 / 137.035999
HBARC_GEV_M = 1.973269804e-16        # GeV m
MMU, MTAU, ME = 0.1056583755, 1.77686, 0.000510998950   # GeV
G_N, C, HBAR = 6.67430e-11, 299792458.0, 1.054571817e-34
LP = 1.616255e-35
MP_GEV = 1.220890e19

E11 = 1e-11
R.section("1. Where the puzzle stands (units of 1e-11)")
EXP, EXP_S = 116592071.5, 14.5          # world average (Fermilab final, 127 ppb alone 116592070.5(14.8))
WP25, WP25_S = 116592033.0, 62.0        # WP25, lattice HVP
WP20, WP20_S = 116591810.0, 43.0        # WP20, data-driven (from memory, pre-CMD-3)
EXP20, EXP20_S = 116592061.0, 41.0     # 2021 world average (from memory)
d25, s25 = EXP - WP25, math.hypot(EXP_S, WP25_S)
d20, s20 = EXP20 - WP20, math.hypot(EXP20_S, WP20_S)
R(f"  experiment (final, 2026):        {EXP:.1f} +- {EXP_S}")
R(f"  Standard Model, White Paper 2025: {WP25:.0f} +- {WP25_S:.0f}   (lattice HVP 7132 +- 61)")
R(f"  difference:                       {d25:.0f} +- {s25:.0f}  = {d25 / s25:.2f} sigma")
R(f"  old (2020-21) data-driven puzzle: {d20:.0f} +- {s20:.0f}  = {d20 / s20:.1f} sigma   [numbers from memory]")
R(f"  95 % window for new physics today (lattice HVP): {d25 - 1.96 * s25:+.0f} to {d25 + 1.96 * s25:+.0f}")
R("  The e+e- data themselves now disagree: CMD-3 vs KLOE above 5 sigma (WP25 Sec 4.4), so the old puzzle moved from the")
R("  measurement to the hadronic input. WP25 leaves e+e- out of its LO HVP.")
R(f"  HVP LO needs to be right to {s25 / 7132 * 100:.2f} % to matter; 1 sigma of HVP = {61 / 7132 * 100:.2f} %")

R.section("2. Shift in a_mu from the medium's candidate sources (units of 1e-11; theory error 63, experiment 14.5)")
tot_err = s25


def shift_dipole(Lam_GeV, Cc):
    return Cc * (MMU / Lam_GeV) ** 2 / E11


# (a) generic scale
R("  (a) Generic dipole  delta a = C (m_mu/Lambda)^2")
rows = {
    "A: grain 3.15 l_P (Lambda = hbar c / grain)": HBARC_GEV_M / (3.15 * LP),
    "B: E82 toy length 4e-15 m": HBARC_GEV_M / 4e-15,
    "B: collider edge 2e-19 m": HBARC_GEV_M / 2e-19,
    "B: window floor 1e-28 m": HBARC_GEV_M / 1e-28,
}
Cs = {"C=1": 1.0, "C=alpha/pi": ALPHA / math.pi, "C=1/(16pi^2)": 1 / (16 * math.pi ** 2)}
R(f"      {'scale':46s} {'Lambda (GeV)':>12s}   " + "   ".join(f"{k:>12s}" for k in Cs))
for k, L in rows.items():
    R(f"      {k:46s} {L:12.3g}   " + "   ".join(f"{shift_dipole(L, v):12.3g}" for v in Cs.values()))
R("      (a value above ~160 would already be excluded; above 63 it is more than 1 sigma of today's theory)")
Lmin = {k: MMU * math.sqrt(v / (1.96 * s25 * E11)) for k, v in Cs.items()}
R("      Lambda needed for a 2-sigma shift of the theory error (C = 1 / alpha/pi / 1/16pi^2): "
  + ", ".join(f"{v:.0f} GeV" for v in Lmin.values()) + f"  = lengths {', '.join(f'{HBARC_GEV_M / v:.1e} m' for v in Lmin.values())}")
R("      So g-2 would cut B's collider-edge window (2e-19 m) only if the smearing reaches the muon dipole at order one.")
R("      How the smearing enters the dipole is NOT computed: C is unknown. Version A's grain gives about 1e-39 in absolute terms, 1e-30 of today's theory error.")

# (b) texture exchange
g_tex = G_N * (MMU * 1.78266192e-27) ** 2 / (HBAR * C) / E11
R(f"  (b) Texture (graviton) exchange: G m_mu^2/(hbar c) = {g_tex:.1e} x 1e-11 (the GR value is of this order; unobservable)")

# (c) family bosons (E273)
aF = 0.02987
gF2 = 4 * math.pi * aF


def delta_a_vector(M, g2, mF, gv_only=True):
    """Neutral vector, vector coupling g between mu and fermion F (Leveille; Queiroz & Shepherd form).
    delta a = m_mu^2/(8 pi^2 M^2) g^2 Int_0^1 P_v(x)/((1-x)(1-lam^2 x)+eps^2 lam^2 x) dx, lam = m_mu/M, eps = mF/m_mu."""
    lam, eps = MMU / M, mF / MMU
    f = lambda x: (2 * x * (1 - x) * (x - 2 * (1 - eps)) + lam ** 2 * (1 - eps) ** 2 * x ** 2 * (1 + eps - x)) / (
        (1 - x) * (1 - lam ** 2 * x) + eps ** 2 * lam ** 2 * x)
    val, _ = quad(f, 0, 1, limit=200)
    return MMU ** 2 / (8 * math.pi ** 2 * M ** 2) * g2 * val


# check against the textbook limit g^2 m^2/(12 pi^2 M^2) for F = mu
M_chk = 1000.0
chk = delta_a_vector(M_chk, 1.0, MMU) / (MMU ** 2 / (12 * math.pi ** 2 * M_chk ** 2))
R(f"  (c) Family bosons: code check, diagonal vector coupling / textbook g^2 m^2/(12 pi^2 M^2) = {chk:.4f} (expect 1)")
R(f"      Sumino coupling alpha_F = {aF} -> g_F^2 = {gF2:.3f}   (E273; the repository script's value is 2.7x smaller)")
R(f"      {'M (TeV)':>9s}  {'internal e':>12s} {'internal mu':>12s} {'internal tau':>13s}   (shift in units of 1e-11)")
for M_TeV in (1.7, 10, 55, 210, 900):
    M = M_TeV * 1e3
    vals = [delta_a_vector(M, gF2, m) / E11 for m in (ME, MMU, MTAU)]
    R(f"      {M_TeV:9.1f}  {vals[0]:12.3g} {vals[1]:12.3g} {vals[2]:13.3g}")
need = None
for M_TeV in np.geomspace(0.5, 100, 300):
    if abs(delta_a_vector(M_TeV * 1e3, gF2, MTAU) / E11) < tot_err:
        need = M_TeV
        break
R(f"      The tau-loop term falls below the 63e-11 theory error at M = {need:.2f} TeV; the family bosons the lepton thread needs")
R("      (>= 55 TeV now, 550-900 TeV for Mu3e) change a_mu by <= 1e-12. Invisible. (These are estimates; signs and the full")
R("      flavour structure of Sumino's sector are not computed.)")

# (d) hadronic input
R("  (d) The bag / flux-tube picture of hadrons as a replacement for the HVP:")
R(f"      the HVP is 7132 +- 61; the whole comparison hangs on {61 / 7132 * 100:.2f} %. The bag of E191 gets a proton radius to 5-49 %")
R("      and the Regge tube gets meson masses to 5-16 %. A model good to 1 % over a dozen resonances is needed. No contribution.")

R.section("3. Verdict")
R(f"  The experimental number is settled (127 ppb). The theory number is settled only if lattice HVP is right: against it the gap is")
R(f"  {d25:.0f} +- {s25:.0f} ({d25 / s25:.1f} sigma); against the old e+e- data it was {d20:.0f} ({d20 / s20:.1f} sigma). The dispute is among hadronic inputs.")
R("  The medium predicts: universal coupling, no lepton-specific term, texture 1e-40, grain 1e-39, family bosons <= 1e-12 (units of 1e-11).")
R("  It neither helps nor hurts. It can bound B's smearing (below ~1e-19 to 1e-18 m) only once the dipole coefficient is computed.")
R.save()

# ---------------------------------------------------------------- figure
import matplotlib.pyplot as plt  # noqa: E402
style(plt)

fig, ax = plt.subplots(figsize=(7.6, 4.2))
labs = ["new physics\nneeded (WP20\ndata-driven)", "gap today\n(WP25, lattice)", "theory\nerror", "experiment\nerror",
        "B edge 2e-19 m\n(C = alpha/pi)", "family bosons\n55 TeV"]
vals = [d20, d25, s25, EXP_S, shift_dipole(HBARC_GEV_M / 2e-19, ALPHA / math.pi),
        abs(delta_a_vector(55e3, gF2, MTAU)) / E11]
cols = [MUTED, S2, S1, S1, S3, S3]
bars = ax.bar(range(len(vals)), vals, color=cols)
ax.set_yscale("log")
ax.set_xticks(range(len(vals)))
ax.set_xticklabels(labs, fontsize=8)
for i, v in enumerate(vals):
    ax.text(i, v * 1.15, f"{v:.3g}", ha="center", fontsize=8, color=INK_2)
ax.set_ylabel("a_mu shift (units of 1e-11)")
ax.set_title("E321: the medium's sources are far below the g-2 theory error")
save_fig(fig, NAME, "overview")
