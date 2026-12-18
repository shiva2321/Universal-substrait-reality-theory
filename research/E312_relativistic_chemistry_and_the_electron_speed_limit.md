<a id="e312"></a>
## E312 — Relativistic chemistry as a speed limit on the electron (2026-12-14)

*Standalone entry; block E310–E319 / r315–r324. Thread "Mine chemistry for clues about electrons". Revisits E160 and E80.*

**Question.** Gold's colour, mercury's liquidity and the lead battery are relativistic effects: the 6s electrons move at about half the speed of light. If the electron's limiting speed c_e differed from light's c by a fraction δ, how would chemistry change, and how tightly is δ bounded by chemistry and by hydrogen-like ions?

**Method (r317).** Scaled the speed of light in a quantum-chemistry code (PySCF, X2C Hamiltonian, PBE0, Dyall v2z basis) from non-relativistic (c = 10⁴) through real c = 137.036 to ±1%, for Au, Au⁺, Hg (singlet and triplet) and Hg⁺. Separately solved the Dirac equation for hydrogen-like ions with c_e = c(1+δ) at fixed Coulomb coupling (in atomic units only α_e = e²/ħc_e enters; the Rydberg energy does not contain c).

**Results.**
- **How relativistic is gold?** Au ionisation energy 7.108 eV (non-relativistic) → 9.157 eV (real c); experiment 9.226 eV. The relativistic part is +2.05 eV and the 6s orbital shrinks from 1.90 Å to 1.64 Å (0.26 Å). Hg: 8.205 → 10.119 eV (exp 10.438); Hg 6s² → ³P excitation 3.203 → 5.034 eV (exp ≈5.15). The sensitivity is dX/d ln c = −5.7, −5.5 and −5.2 eV; the leading 1/c² rule gives −2R_X (−4.1 for gold), the rest is higher order.
- **Chemistry bounds c_e/c only at the percent level.** With this model's own error (0.07–0.3 eV) the bounds are 1.2% (Au), 5.8% (Hg), 2.2% (Hg excitation); a perfect 0.1 eV theory gives about 1.8%. So **|δ| < ~3%** is what chemistry can say.
- **Hydrogen-like ions are far sharper.** U⁹¹⁺ 1s binding: dE/dδ = +46.2 keV, agreement with Dirac+QED+size to 4.6 eV → |δ| < 1.0×10⁻⁴ (v/c = 0.67). Si¹³⁺ bound-electron g: dg/dδ = 1.4×10⁻², experiment 1.99534895910(80) vs theory 1.9953489580(17) [checked, arXiv:1508.00392] → |δ| < **1.2×10⁻⁷** (assuming α_γ is taken from other sources and no conspiring terms). Hydrogen 2P fine structure ∝ 1/c_e²: ~10⁻⁵ [typed].
- **The ladder of limits on c_e − c_γ.** 3×10⁻² chemistry; 10⁻⁴ U⁹¹⁺; 10⁻⁵ H fine structure; 1.2×10⁻⁷ Si¹³⁺; 1.2×10⁻¹¹ colliders (no vacuum Cherenkov, photon decay) [checked, Hohensee 2009]; 3.7×10⁻¹⁴ clocks (E313); 6×10⁻²⁰ UHE photons (E160); version A needs 1×10⁻²³. Chemistry is 17 to 21 orders too blunt to test A's tuning.

**Plain English.**
- Relativity is not an add-on in chemistry: about 2 eV of every heavy atom's binding rides on the electron's speed limit being the same as light's. Chemistry confirms they match to a few percent, and single-electron ions confirm it to a part in 10 million.
- That is far weaker than the cosmic-ray bound (one part in 10²⁰), so chemistry cannot test the rest-frame idea. It simply agrees with it.

**Status:** Dirac solutions and ion bounds **computed here** (exact); heavy-atom numbers **computed with X2C/PBE0** (a good but not coupled-cluster-quality level; errors quoted); experimental values from NIST/papers **[typed]** except Si¹³⁺ and the collider limit **[checked]**; H fine-structure limit **[typed from memory]**.

**Files:** [`r317_relativistic_chemistry_and_the_electron_speed_limit.py`](r317_relativistic_chemistry_and_the_electron_speed_limit.py) (several minutes on a first run, cached in `data/r317_cache.json`; needs pyscf), results [r317](results/r317_relativistic_chemistry_and_the_electron_speed_limit.txt), figure ![E312](figures/r317_relativistic_chemistry_and_the_electron_speed_limit_overview.png)
