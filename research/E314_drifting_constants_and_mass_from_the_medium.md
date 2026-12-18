<a id="e314"></a>
## E314 — Drifting constants: can the electron's mass follow the medium? (2026-12-14)

*Standalone entry; block E310–E319 / r315–r324. Thread "Mine chemistry for clues about electrons". Revisits E190/E191 (mass as pressure), E70/E71 (m = M e^(−x)) and E250–E255 (B's Lambda).*

**Question.** E191 noticed that a bag of pressure B = ρ_Λ has a neutrino-like mass, and E71 writes the electron mass as m = M e^(−x) with x ≈ 51. If the electron's mass (or the exponent) is set by something the medium does over cosmic time, atomic clocks and quasar spectra limit how fast it can change. How hard?

**Method (r319).** Took the drift bounds: α̇/α = 1.0(1.1)×10⁻¹⁸/yr and μ̇/μ = −8(36)×10⁻¹⁸/yr (clocks, arXiv:2010.06620), the methanol bound Δμ/μ = (−1.0 ± 0.8 ± 1.0)×10⁻⁷ at z = 0.89 (arXiv:1311.3438), and the clock bounds on coupling to the gravitational potential (c² d ln μ/dΦ = 7(45)×10⁻⁸, c² d ln α/dΦ = 14(11)×10⁻⁹). Expressed them in units of H₀ = 6.89×10⁻¹¹/yr and applied them to (a) m_e ∝ ρ_Λ^p with d ln ρ/dt = −3H(1+w), (b) the E71 exponent, (c) the lapse.

**Results.**
- **Allowed drift** (1σ + |central|): α̇ ≤ 2.1×10⁻¹⁸/yr = 3×10⁻⁸ H₀; μ̇ ≤ 4.4×10⁻¹⁷/yr = 6.4×10⁻⁷ H₀; quasar average 4.4×10⁻⁷ H₀.
- **(a) Mass tied to a dynamical dark energy is excluded.** p < 4.4×10⁻¹⁷/(3 H₀ |1+w|). The bag's natural p = 1/4 (B = ρ_Λ) needs |1+w| < **8.5×10⁻⁷** (clock) or 5.9×10⁻⁷ (quasar). For |1+w| = 0.1–0.3 it is excluded by about 5 orders; for B's "constant plus a ripple of 0.01" (E250–E255) p < 6.4×10⁻⁵, the natural 1/4 is excluded by 4×10³. DESI-like w₀ = −0.7…−0.9 [typed] would exclude it by ~5 orders. For an exact cosmological constant there is no drift and no bound: a constant Λ-like term may set a mass, a dynamical one may not.
- **(b) E71's exponent amplifies drift.** d ln m/d ln l = −x = −51, so |d ln l/dt| < 8.6×10⁻¹⁹/yr = 1.3×10⁻⁸ H₀ and |Δ ln l| < 4.5×10⁻⁹ over 7.5 Gyr. A hidden modulus with Hubble-scale drift (mass < H₀) is excluded by 8 orders: the loop must be stabilised by a modulus heavier than a few H₀ that does not respond to matter density at 10⁻⁸ (no chameleon). The same holds for dimensional transmutation (exponent ~51): the coupling must be constant to 5×10⁻⁹. This is a real constraint on E70/E71's mechanism, not a prediction.
- **(c) Lapse coupling.** |k_μ| < 5.2×10⁻⁷ and |k_α| < 2.5×10⁻⁸, which are 100 to 2500 times weaker than E262's MICROSCOPE bound 2.1×10⁻¹⁰: clocks add nothing there, they agree.

**Plain English.**
- If the electron's mass were tied to a changing dark energy, atoms would have drifted visibly. They have not (to a part in 10⁷ over 7.5 billion years), so the mass cannot follow a dynamical dark energy. A truly constant one is allowed.
- The exponent route to the electron mass magnifies any wobble 51 times, so whatever sets it must be nailed down to about one part in a billion. That is a cost for E70/E71, not a refutation.

**Status:** bounds in units of H₀ **computed here**; clock and quasar numbers **[checked]** (sources above); DESI w₀ range and H₀ value **[typed]**; natural p = 1/4 assumes the E191 bag scaling.

**Files:** [`r319_drifting_constants_and_mass_from_the_medium.py`](r319_drifting_constants_and_mass_from_the_medium.py) (instant), results [r319](results/r319_drifting_constants_and_mass_from_the_medium.txt), figure ![E314](figures/r319_drifting_constants_and_mass_from_the_medium_overview.png)
