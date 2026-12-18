<a id="e262"></a>
## E262 — A Higgs-like coupling to the medium's texture can set only one overall scale, not the lepton ratios (2026-12-14)

*Standalone entry; block E260–E269 / r265–r274. Thread "Find a route to lepton masses".*

**Question.** Suppose a lepton's mass is not a fixed number but is set by a field of the medium (a Higgs-like coupling to the clock rate N or the texture, or to the bag constant B of E190). How strongly may such a mass depend on the local state of the medium before free fall, clocks or cosmology object?

**Method (r267, scaling estimates, experimental limits typed from memory).** Let m_i(N) = m_i0 N^{k_i}, with N = 1 + φ in a gravitational potential φ. A body with mass fractions f_i then has k_body = Σ f_i k_i and a free-fall acceleration g(1 + k_body). Compared: MICROSCOPE (titanium against platinum), clock redshift, drift of m_p/m_e, scalar-tensor limits.

**Results (computed here).**
- Electron rest-mass fraction: Ti 2.521×10⁻⁴, Pt 2.193×10⁻⁴, difference 3.28×10⁻⁵. MICROSCOPE final result η = (−1.5 ± 2.3 stat ± 1.5 syst)×10⁻¹⁵ gives |η| < 6.9×10⁻¹⁵ at 95 %. So **|k_e − k_nucleon| < 2.1×10⁻¹⁰.**
- Clock redshift (Galileo 5/6, |Z| < 2.5×10⁻⁵): |k_e| ≲ 2.5×10⁻⁵. Drift of m_p/m_e (|Δμ/μ| ≲ 10⁻⁷ at z ≈ 0.7–3, ln a ≈ 0.7): |d ln(m_p/m_e)/d ln a| < 1.4×10⁻⁷. A universal coupling (scalar-tensor, Cassini |γ − 1| < 2.3×10⁻⁵): |k| ≲ 3×10⁻³.
- Bag picture (E190: hadron mass ∝ B^(1/4)): a B that depends on the clock rate as N^{k_B} needs |k_B| < 8×10⁻¹⁰, and B must be constant to about 6×10⁻⁷ per e-fold of expansion.

**Plain English.**
- **The medium's gravity fields cannot be where the lepton mass pattern is "read from".** If the electron's mass responded to gravity even a billionth differently from a proton's, a titanium and a platinum mass would fall differently. They do not, to better than that.
- **A coupling of this kind can at most give one common scale**, and then it is a constant of the medium, not a field.
- **Not closed.** Muons and taus sit in ordinary matter only through loops, so free fall does not bound their couplings; the loop-level size was not computed. The conclusion for the ratios rests on the electron, plus the fact that a label which differs between species by O(1) cannot be a texture.

**Interpretation (not a result).** The pattern has to sit in a species label that gravity does not see, in line with E71 and E221 (labels are topological, not textural).

**Status:** electron bound **computed here from a typed experimental limit**; clock, drift and scalar-tensor limits **typed, order-of-magnitude**; muon and tau **open**.

**References:** Touboul et al. (MICROSCOPE), PRL 129, 121102 (2022); Delva et al. (Galileo 5/6), PRL 121, 231101 (2018); Bertotti et al. (Cassini), Nature 425, 374 (2003); Damour & Donoghue (2010).

**Files:** [`r267_texture_higgs_equivalence_principle.py`](r267_texture_higgs_equivalence_principle.py) (instant), results [r267](results/r267_texture_higgs_equivalence_principle.txt), figure ![E262](figures/r267_texture_higgs_equivalence_principle_bounds.png)
