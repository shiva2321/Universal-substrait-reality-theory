<a id="e287"></a>
## E287 — Koide's own potential makes u² = 2 an exact minimum, but loops destroy the relation behind it (2026-12-14)

*Standalone entry; block E280–E289 / r285–r294. Thread "Find the principle behind Koide's pattern". Completes E263 D with a minimiser and a loop test.*

**Question.** E263 D showed that a quartic potential with the right coupling relation (B = −3C) puts the lepton roots exactly on Koide's cone. Sumino's 2018 review (a page fetch of arXiv:1809.00425) builds on such a potential, V = μ²[ΦΦ] + λ(quartic) + λ′[Φ₈Φ₈][Φ]², where the traceless part Φ₈ makes the relation automatic. Is that a real principle, i.e. does it survive quantum corrections?

**Method (r292).** Hermitian nonet Φ, roots = eigenvalues. Quartic invariants I₁ = [Φ]⁴, I₂ = [Φ]²[Φ²], I₃ = [Φ²]², I₄ = [Φ][Φ³] (four are enough for 3×3: [Φ⁴] follows from Cayley–Hamilton). With N = [Φ²] and q = (2/3)[Φ]² − [Φ²] (q = 0 is Koide), V = −μ²N + αN² + εNq + κq² + γI₄. (A) algebra; (B) 40 random-start minimisations; (C) one-loop beta functions from μ dV/dμ = (1/32π²) Tr[(V″)²] on the nine real components; (C2) the gauge-loop contribution if Φ carries the family coupling.

**Results (computed here).**
- A. q* = −εN/(2κ); u² − 2 = 2ε/κ. One sigma on u² is 3.06×10⁻⁵, so **|ε/κ| < 1.5×10⁻⁵** (16 bits). In terms of E263's couplings, ε = 0 is B = −3C. The phase is a flat direction: V depends on e₁ and p₂ only. The only other quartic (γI₄ ∝ cos 3δ) puts the minimum at two equal roots (E268).
- B. 40 of 40 random starts end on the cone (signed relation Σz² = (2/3)(Σz)² to 1.6×10⁻⁸; V_min identical). Only 2 of 40 have all three roots of the same sign (the physical arc; random Hermitian eigenvalues are not uniform on the phase circle). Mass ratios of those two: (4.0×10⁻⁴, 0.0574, 1) and (6.3×10⁻⁴, 0.0542, 1): lepton-like but accidental.
- C. The scalar loop generates ε: β_ε = −112, −224, −448 and −1120 in units of κ²/(32π²) for α/κ = 0.5, 1, 2, 5; it generates no γ (the loop of a function of [Φ] and [Φ²] never builds [Φ³]). To keep |ε/κ| below the window over 37 e-folds (Planck to TeV) one needs κ < 1.2×10⁻⁶ (α/κ = 0.5) down to 1.2×10⁻⁷ (α/κ = 5); even with no running, κ ≲ 4×10⁻⁵ to 4×10⁻⁶.
- C2. If Φ carries the family gauge coupling, the Landau-gauge gauge loop adds Tr M_V⁴ = (9g⁴/16)(N − q)² (identity checked: Σ_{i<j}(z_i − z_j)⁴ = (9/2)b²), generating ε ≈ −(27/8) g⁴/(32π²) = −1.5×10⁻³ per e-fold at g² = 0.375, independent of κ. Keeping ε/κ below 1.5×10⁻⁵ would need κ > 98 per e-fold: non-perturbative. Normalisation of the vector masses is my convention; the order of magnitude (g⁴/16π² ~ 10⁻³ against 10⁻⁵) is not.

**Plain English.**
- This is the one potential route that truly gives Koide as a minimum: the "singlet part" and "octet part" of the field carry equal weight because the potential is a product of the two, and a product is largest at an equal split. Forty out of forty starts land exactly on the cone.
- But it only works if one coupling relation holds to one part in 10⁵, and quantum loops break that relation immediately unless the scalar self-coupling is smaller than about 10⁻⁶ and the field has no family gauge force. Sumino's model has the force. So the tuning is moved from "the masses" to "a coupling", not removed.
- The phase is also not fixed: in this potential all phases cost the same energy.

**Status:** algebra **proved (sympy)**; minimisation and one-loop beta functions **computed here** (scalar-only loops; closure residual 1.6×10⁻¹⁵); gauge loop **my estimate, convention-dependent**; Sumino 2018 potential **from a garbled page-fetch extraction**, so the exact form of its quartic term is not confirmed (my reconstruction reproduces the "parameter-independent" Koide condition only if the quartic is a function of [Φ²]).

**Files:** [`r292_koide_potential_radiative_stability.py`](r292_koide_potential_radiative_stability.py) (about 1 min), results [r292](results/r292_koide_potential_radiative_stability.txt), figure ![E287](figures/r292_koide_potential_radiative_stability_overview.png)
