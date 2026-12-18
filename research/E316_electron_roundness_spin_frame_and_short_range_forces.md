<a id="e316"></a>
## E316 — Electron roundness, a spin–rest-frame coupling, and forces at 0.1–1 nm (2026-12-14)

*Standalone entry; block E310–E319 / r315–r324. Thread "Mine chemistry for clues about electrons". Revisits E160, E202 and E267.*

**Question.** Three precise atomic/molecular tests touch the medium: the electron's electric dipole moment (how round is it?), the electron's spin coupling to a preferred frame (does version A's frame show up?), and extra forces at nanometre ranges (H₂'s dissociation energy). What do they allow?

**Method (r321).** (a) Turn |d_e| into a length and compare with the size limit, the Compton length and the Planck length. (b) For a rest frame with 4-velocity u, allow a CPT-odd term b_μ = ε m_e u_μ; in the lab, moving at β = 1.23×10⁻³ through the CMB frame, b_J = ε m_e β_J, and Heckel et al. bound b̃ ≤ 1.5×10⁻³¹ GeV (arXiv:0808.2673). (c) Take H₂ D₀ experiment 35 999.582 834(11) cm⁻¹ vs theory 35 999.582 820(26) cm⁻¹ (arXiv:1902.09471) as a window for any extra Yukawa force between the protons.

**Results.**
- **(a) Roundness.** |d_e| < 4.1×10⁻³⁰ e·cm (HfF⁺, 90% [checked, arXiv:2212.11841]) means the charge centre is within **4.1×10⁻³² m** of the spin axis: 1.1×10⁻¹⁹ of the Compton length, 1.5×10⁻¹³ of the 2.8×10⁻¹⁹ m size limit, 2.5×10³ Planck lengths. Any structure of size ≳10⁻¹⁹ m must be round to 1 part in 7×10¹². The medium itself need not violate CP: flow·spin gives S·v (P-odd, T-even), not an EDM. E267's point/orientation defect has an axis and must therefore be CP-even by construction. The molecule's enormous effective field (23 GV/cm vs ~10⁵ V/cm in the lab, 2×10⁵ times) is the Schiff-theorem effect: an electron's EDM is completely screened in a non-relativistic system and is released only because the valence electron is relativistic near a heavy nucleus (Hf: Zα = 0.53). Molecules are the best shape probes *because* the electron is relativistic in them (E312).
- **(b) Spin–frame coupling.** **ε < 1.5×10⁻³¹ GeV/(5.11×10⁻⁴ GeV × 1.23×10⁻³) = 2.4×10⁻²⁵.** The operator is dimension-3 and violates only CPT; nothing forbids it in a Lorentz-breaking rest frame, so for version A it is one more tuning of the same kind as the species-speed tuning (E80, E160). Version B has no frame and no b_μ. Caveat: the mapping from b_μ to b̃ has O(1) factors not tracked; comagnetometer and torsion-pendulum bounds use different combinations.
- **(c) Short-range forces.** D₀ difference 14×10⁻⁶ ± 28×10⁻⁶ cm⁻¹ = 3.5×10⁻⁹ eV. An extra Yukawa force between the protons has strength α₅ < 2.2×10⁻⁹ (range 0.1 Å), 1.6×10⁻¹¹ (0.3 Å), 2.8×10⁻¹² (1 Å), 1.4×10⁻¹² (10 Å), against EM α = 7.3×10⁻³ and gravity between protons 5.9×10⁻³⁹. Any medium-mediated nucleon force at ångström ranges is below ~10⁻¹⁰ of EM; gravity-like couplings sit 29 orders below the bound. Nothing for either candidate.

**Plain English.**
- The electron is perfectly round to a precision of 1/700 trillion of the smallest size we know it can have. A defect with a built-in axis has to be built so that its charge sits exactly on that axis.
- If the medium has a preferred frame (version A), the electron's spin must feel it less than 2 parts in 10²⁵. That is a new price for A, comparable to the ones already counted. Version B has no frame and pays nothing here.
- Atomic forces at nanometre scales leave no room for a medium-made extra force.

**Status:** length conversions and bounds **computed here**; EDM and Heckel bounds **[checked]**; H₂ D₀ numbers **[checked, arXiv:1902.09471]**; SM EDM prediction (~10⁻⁴⁴–10⁻³⁸ e·cm) **[typed]**; ε carries untracked O(1) mapping factors.

**Files:** [`r321_electron_roundness_spin_frame_and_short_range_forces.py`](r321_electron_roundness_spin_frame_and_short_range_forces.py) (instant), results [r321](results/r321_electron_roundness_spin_frame_and_short_range_forces.txt), figure ![E316](figures/r321_electron_roundness_spin_frame_and_short_range_forces_overview.png)
