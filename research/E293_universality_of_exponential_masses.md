<a id="e293"></a>
## E293 — A mass made by overlap is exponentially sensitive: free fall needs a rigid hidden size (2026-12-14)

*Standalone entry; block E290–E299 / r295–r304. Thread "Give the electron mass through coupling". Follows E262 (power-law coupling) and E290 (the exponent).*

**Question.** E262 bounded a lepton mass that depends on the medium as a power law: |k_e − k_nucleon| < 2.1×10⁻¹⁰ (MICROSCOPE). An overlap mass m = c M₀ e^(−M₀d) is different: it is exponentially sensitive to the hidden geometry (E290 section D: d ln m / d ln d = −(M₀d − ½)). If anything in the medium (gravity, matter) shifts the hidden size, the electron mass moves x = ln(M₀/m) times as much as the size, 14 to 51 times. How rigid must the size be?

**Method (r298; experimental limits typed from memory).** Let β = d ln d / d φ, with φ the Newtonian potential, so that m_i changes as exp(−x_iβφ). Sensitivities for e, μ, τ at wall scales from 0.7 TeV to the Planck mass, and for the nucleon under two assumptions: *tied* (the gauge coupling at the wall scale is set by the same geometry, 1/g² ∝ d, so the nucleon mass m_N ~ M₀ e^(−x_N) moves with d too and only the difference ln(m_N/m_e) = 7.5 counts) and *untied* (the nucleon does not respond, x_e counts in full). Bounds from free fall (Ti against Pt, electron mass fraction difference 3.28×10⁻⁵, Coulomb-energy fraction difference −1.98×10⁻³ if α ∝ 1/d), clock redshift, and drift of m_p/m_e.

**Results (computed here from the exact E290 sensitivities and typed limits).**
- **Free fall.** |β| < 2.8×10⁻¹¹ (electron term, tied); < 1.5×10⁻¹¹ (untied, M₀ = 0.7–1 TeV) and < 4×10⁻¹² (untied, Planck); the Coulomb term alone, if α also follows 1/d, gives < 3.5×10⁻¹²; electron and Coulomb terms together (tied) < 4.0×10⁻¹² (they partly cancel). The Earth's own potential is 7×10⁻¹⁰ and the Sun's at the Earth 10⁻⁸, so the hidden size may change by less than 3×10⁻²¹ of itself in the Earth's potential.
- **Other tests of the same β.** Clock redshift (Galileo 5/6, |Z| < 2.5×10⁻⁵): |β| < 1.8×10⁻⁶ at M₀ = 1 TeV. Drift of m_p/m_e (|d ln μ / d ln a| < 1.4×10⁻⁷): |d ln d / d ln a| < 1.9×10⁻⁸ (tied) or 1.0×10⁻⁸ (untied) per e-fold of expansion. Laboratory drift (< 10⁻¹⁶ per year, typed): |d ln d / dt| < 1.3×10⁻¹⁷ per year, 1.9×10⁻⁷ of the Hubble rate.
- **A gravity-strength radion would have to be heavy.** For β ~ 1 the composition-dependent coupling is about 14 times gravity (a factor ((7.5 β)/2)², O(1) normalisation guessed); with the torsion-balance limit α < 1 above about 50 µm (typed) the modulus would need a mass above about 4 meV.
- **Thermal and cosmic.** A thermal shift of the condensate of order (T/M₀)² moves ln m_e by 1.4×10⁻¹¹ at BBN (M₀ = 1 TeV) but by 14 % at the electroweak epoch: the electron mass was not a constant before BBN, which nothing tests (a guess).
- **Comparison.** A plain Higgs-vev mass (m_e ∝ v, nucleon almost independent) is bounded by |d ln v / dφ| < 2.3×10⁻¹⁰, 15 times looser than the exponential overlap at 1 TeV, and equally a rigid constant.

**Plain English.**
- **Exponential smallness has a price: the electron mass becomes extremely sensitive to the medium's hidden geometry.** A change of a part in 10¹¹ in the hidden size per unit gravitational potential would already make a titanium mass and a platinum mass fall differently by more than MICROSCOPE allows.
- **So the hidden size has to be rigid, a fixed property of the medium rather than a field that gravity and matter can push.** If it were a dynamical modulus with gravity-strength coupling, it would have to be heavy (about 4 meV or more), the usual "stabilised radius" requirement (E71, Goldberger–Wise).
- **This is not a new kill.** It turns "what fixes the circle's size?" into a number: stiffness at 10⁻¹¹ to 10⁻¹² per unit potential.
- **Muon and tau are untested by free fall** (they enter ordinary matter only through loops); their sensitivities x_μ, x_τ are 9 and 6 at 1 TeV.

**Caveats.** All bounds assume one modulus and the tied or untied nucleon response; the Coulomb term uses a liquid-drop formula; MICROSCOPE, Galileo, drift and torsion-balance numbers are typed from memory; the radion coupling strength is a guess; the thermal estimate is a guess.

**Status:** sensitivities **computed here (exact, from E290)**; bounds **computed here from typed experimental limits**. Verdict: **the overlap mass is consistent with free fall only if the hidden size is rigid to about 3×10⁻¹² per unit potential; no contradiction, a stiffness requirement.**

**References:** Touboul et al. (MICROSCOPE), PRL 129, 121102 (2022); Delva et al., PRL 121, 231101 (2018); Damour & Donoghue (2010); E262, E290 (from memory).

**Files:** [`r298_universality_of_exponential_masses.py`](r298_universality_of_exponential_masses.py) (instant), results [r298](results/r298_universality_of_exponential_masses.txt), figure ![E293](figures/r298_universality_of_exponential_masses_bounds.png)
