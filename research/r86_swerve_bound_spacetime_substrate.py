"""
r86 - Does a substrate of points random in spacetime survive the 'swerve' limit?  (standalone note: research/E81_swerve_bound_spacetime_substrate.md)

E80 (r85) found that a substrate with a rest frame needs its species speeds tuned to 1e-23, while points scattered at random in
SPACETIME (a causal set) single out no frame.  Its known cost is 'swerves': a particle hopping along a causal set receives random
kicks that add up, on large scales, to a Lorentz-invariant diffusion in momentum (Dowker, Henson & Sorkin 2004; Philpott,
Dowker & Sorkin 2009).  The diffusion constant k has mass dimension 3 (GeV^3).

Measured limit used here (Kaloper & Mattingly 2006, abstract): k <~ 1e-61 GeV^3, from relic neutrinos (m_nu > 0.01 eV), about
17 orders of magnitude stronger than earlier bounds.  I could not read the full paper (the fetched page stops before the
derivation), so ONLY this number is taken from it; everything else below is a dimensional estimate and is labelled so.

  P1  Naive estimate: k = c * E_d^3, with E_d the discreteness energy scale and c a dimensionless coefficient.  What c, or
      what E_d, does the limit allow?
  P2  Side-by-side tension table for the two surviving pictures (A: rest frame, B: spacetime-random).

Runs in about 1 s; needs numpy and matplotlib.
"""
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r86_swerve_bound_spacetime_substrate"
rep = Report(NAME)
E_P = 1.220890e19          # GeV
K_BOUND = 1e-61            # GeV^3, Kaloper & Mattingly 2006

rep.section("P1. Dimensional estimate: what does k <~ 1e-61 GeV^3 allow?   [guess: k = c E_d^3 is a dimensional estimate, not the papers' derivation]")
rep(f"    Limit: k <~ {K_BOUND:.0e} GeV^3  [Kaloper & Mattingly 2006].   Planck energy E_P = {E_P:.3e} GeV.")
rep("    With c = 1, the allowed discreteness scale is E_d <~ k^(1/3):")
Ed_max = K_BOUND ** (1 / 3)
rep(f"      E_d <~ {Ed_max:.1e} GeV = {Ed_max * 1e9:.1e} eV   (length > {1.97327e-16 / Ed_max:.1e} m)   -> far larger than any lab scale")
rep("    For a discreteness scale E_d, the coefficient c must satisfy c <~ k_bound / E_d^3:")
rep("      E_d                          E_d^3 (GeV^3)    required c")
rows = [("Planck energy", E_P), ("Jacobson spacing 3.2 l_P (E59)", E_P / 3.2), ("bounce spacing 2.27 l_P (E65)", E_P / 2.27),
        ("GUT scale 1e16 GeV", 1e16), ("1 TeV", 1e3), ("1 GeV", 1.0)]
for lab_, E in rows:
    rep(f"      {lab_:30s} {E ** 3:14.2e}    {K_BOUND / E ** 3:10.1e}")
gap = math.log10(E_P ** 3 / K_BOUND)
rep(f"    So a Planck-scale causal set with an O(1) swerve coefficient overshoots the limit by about {gap:.0f} orders of magnitude.")
rep("    [guess] The escape routes are a hugely suppressed coefficient, a non-local wave operator that does not swerve, or fields that")
rep("    do not move as point particles on the set.  None has been derived here; Dowker et al. and Philpott et al. discuss the")
rep("    non-locality route, and I have not re-derived it.")

rep.section("P2. The two surviving pictures, side by side (E80, E140, this entry)")
rep("    Picture A: spatial substrate with a rest frame (E57/E59/E140)")
rep("      + isotropy and photon scattering pass with cell-geometry couplings (E59)")
rep("      - species speeds must be tuned equal to ~1e-23 (E80, computed)")
rep("      - UHE photon threshold: ruled out if a proton component exists above 1e19 eV; open otherwise (E140)")
rep("    Picture B: points random in spacetime, a causal set (E80, E140)")
rep("      + one light cone by symmetry, rapidity statistics frame-free p = 0.61 (E80, computed)")
rep("      + dark energy comes out without tuning of its order, but wanders: disfavoured ~1.5-2 sigma by DESI DR2 (E140)")
rep(f"      - swerves: naive Planck-scale coefficient overshoots the relic-neutrino limit by ~{gap:.0f} orders (this entry, dimensional estimate)")
rep("    Neither is established.  Each has one unresolved cost: A's tuning or UHE photons, B's swerves.")

style(plt)
fig, ax = plt.subplots(figsize=(7.4, 4.3))
Es = np.logspace(-21, 19.5, 400)
ax.loglog(Es, K_BOUND / Es ** 3, color=S1, label="largest allowed coefficient c")
ax.axhline(1, color=MUTED, ls="--", lw=1.1)
ax.text(1e-9, 30, "c = 1 (no suppression)", fontsize=8, color=INK_2)
ax.axvline(E_P, color=S2, lw=1.2, ls=":")
ax.text(E_P / 6, 1e-60, "Planck\nenergy", fontsize=8, color=S2, ha="right")
ax.plot([E_P], [K_BOUND / E_P ** 3], "o", color=S2)
ax.plot([Ed_max], [1], "o", color=S3)
ax.text(Ed_max * 3, 1e-9, "largest scale with c = 1", fontsize=8, color=S3)
ax.set(xlabel="discreteness energy scale E_d (GeV)", ylabel="coefficient c allowed by k < 1e-61 GeV^3",
       title="Swerve limit on a spacetime-random substrate", ylim=(1e-125, 1e8))
ax.legend(fontsize=8, loc="lower left")
save_fig(fig, NAME, "overview")
rep.save()
