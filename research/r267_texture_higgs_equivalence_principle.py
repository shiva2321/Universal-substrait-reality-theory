"""
r267 / E262 -- A "Higgs-like" coupling of lepton masses to the medium's texture or clock rate:
how much can a lepton mass depend on the local state of the medium?

Idea tested.  In the medium picture the fields are the flow, the clock rate N (the lapse) and the texture.  If a
lepton mass were set by a medium field phi (Higgs-like: m_i = m_i0 * N^{k_i}, or a bag constant B that depends on
the local state, E190), then (i) different species would fall differently (universality of free fall, UFF),
(ii) clocks would show an anomalous redshift, (iii) mass ratios would drift as the medium evolves.
All three are measured.  Bounds below are scaling estimates, with experimental limits typed from memory
(MICROSCOPE final 2022; Galileo-5/6 redshift 2018; molecular-hydrogen mu = m_p/m_e limits; Cassini gamma).

Run: python3 research/r267_texture_higgs_equivalence_principle.py   (instant)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r267_texture_higgs_equivalence_principle"
U_MEV = 931.49410242
ME = 0.51099895069


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r267 / E262 -- how much can a lepton mass depend on the local medium state?")
    R("  model: m_i(N) = m_i0 N^{k_i}, N = local clock rate (lapse); in a potential phi (|phi| = GM/rc^2 << 1) N = 1 + phi.")
    R("  A body A of mass fractions f_i,A then has k_A = sum_i f_i,A k_i, and falls with a_A = g (1 + k_A) at fixed inertia.")

    R.section("A. UFF (MICROSCOPE): species-dependent coupling of the ELECTRON mass")
    bodies = {"Ti (alloy ~Ti)": (22, 47.867), "Pt (alloy Pt-Rh ~Pt)": (78, 195.084)}
    fe = {}
    for name, (Z, A) in bodies.items():
        fe[name] = Z * ME / (A * U_MEV)
        R(f"    {name:22s}: electron rest-mass fraction = {fe[name]:.4e}")
    d_fe = fe["Ti (alloy ~Ti)"] - fe["Pt (alloy Pt-Rh ~Pt)"]
    R(f"    difference Ti - Pt = {d_fe:.3e}")
    eta_meas = (-1.5, math.hypot(2.3, 1.5))
    eta95 = abs(eta_meas[0]) + 1.96 * eta_meas[1]
    R(f"    MICROSCOPE final: eta(Ti,Pt) = (-1.5 +- 2.3 stat +- 1.5 syst)e-15 -> 95 % bound |eta| < {eta95:.1f}e-15")
    k_e_bound = eta95 * 1e-15 / d_fe
    R(f"    => |k_e - k_nucleon| < {k_e_bound:.1e}   (if the electron were the only species coupled)")
    R("    In words: the electron's mass may depend on the gravitational potential at most 2e-10 differently from a nucleon's.")
    R("    Muon and tau do not sit in ordinary matter; they enter only through loops (not computed): UFF does not bound them.")

    R.section("B. Bounds from clocks and from time variation, for the same coupling")
    R("    (a) Clock redshift (Galileo 5/6, 2018): |Z| < 2.5e-5 -> any k that scales atomic frequencies: |k_e| < ~2.5e-5.")
    R("    (b) Drift of m_p/m_e (molecular hydrogen, z ~ 0.7-3, Delta mu/mu < ~1e-7 at 1 sigma) over ln(a) ~ 0.7:")
    R(f"        |d ln(m_p/m_e) / d ln a| < {1e-7 / 0.7:.1e}")
    R("    (c) Scalar-tensor universal coupling: Cassini |gamma - 1| < 2.3e-5 -> alpha^2 < ~1.2e-5 -> |k_universal| < ~3e-3.")
    R("    (d) Bag picture (E190): hadron mass ~ B^(1/4).  A medium whose B depends on the local clock rate as B ~ N^{kB}:")
    R(f"        |k_p - k_e| = kB/4 < {k_e_bound:.1e}  ->  |kB| < {4 * k_e_bound:.1e}  (UFF), and from (b) |d ln B / d ln a| < {4 * 1e-7 / 0.7:.1e}.")
    R("        So the medium's vacuum-like energy density B must be constant to better than ~6e-7 per e-fold of expansion.")

    R.section("C. What this means for the lepton mass ratios")
    R("  * A texture/clock coupling can fix at most ONE overall scale for the leptons: a universal factor N^k with k <~ 1e-5")
    R("    (clocks) or 1e-3 (scalar-tensor). That makes the scale a constant of the medium, not a field.")
    R("  * It cannot generate RATIOS m_mu/m_e, m_tau/m_mu: if the electron's mass differed from the nucleon's in how it")
    R("    couples to the medium by more than 2e-10, free fall would differ between Ti and Pt.  A coupling that depends on")
    R("    species through O(1) numbers (like a Yukawa pattern) is therefore not 'read from the texture'; it must come")
    R("    from a species label hidden from gravity (consistent with E71: labels are topological, not textural).")
    R("  * Loophole (not closed): mu and tau couple to matter only at loop level, so UFF does not bound their k_i; no direct")
    R("    bound on them was found here (the loop-level coupling to ordinary matter is not computed).")

    style(plt)
    fig, ax = plt.subplots(figsize=(7, 3.8))
    labels = ["UFF: electron vs nucleon\n(MICROSCOPE)", "drift of m_p/m_e\n(per e-fold)", "clock redshift\n(Galileo)", "scalar-tensor\n(Cassini)"]
    vals = [k_e_bound, 1e-7 / 0.7, 2.5e-5, 3e-3]
    ax.barh(labels, vals, color=[S1, S2, S3, MUTED])
    ax.set_xscale("log")
    ax.invert_yaxis()
    ax.set_xlabel("upper bound on |k| (mass changes as N^k)")
    ax.set_title("A lepton mass can hardly depend on the medium's state")
    save_fig(fig, NAME, "bounds")
    R.save()


if __name__ == "__main__":
    main()
