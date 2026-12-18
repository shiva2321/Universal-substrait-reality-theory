<a id="e263"></a>
## E263 — No flavour symmetry puts the lepton mass roots on Koide's cone (2026-12-14)

*Standalone entry; block E260–E269 / r265–r274. Thread "Find a route to lepton masses". Tests the flavour-symmetry-breaking and "U(3) equipartition" routes of the koide_anomaly folder.*

**Question.** Can a symmetry, or the minimum of a symmetric potential, place the vector of mass roots (√m_e, √m_μ, √m_τ) at Koide's 45° cone (Q = 2/3) without fine-tuning?

**Method (r268).**
- **A.** All isolated symmetry axes of the cube group O_h (signed permutations, which contains S₃, A₄, S₄, Z₃) and of the icosahedral group A₅ (axes from its 12 vertices, 20 faces and 30 edges). Q = Σv²/(Σ|v|)².
- **B.** Random O_h-invariant potentials on the unit sphere. The invariants are e₂ = Σv_i²v_j² and e₃ = (v₁v₂v₃)²; degree ≤ 6 is linear in (e₂, e₃). 20 000 random couplings at degree ≤ 6, ≤ 8 and ≤ 12 on a 130×130 octant grid.
- **C.** Is Brannen's phase 2/9 rad a rational multiple of π (a quantised flux)?
- **D.** The package's "equipartition" (singlet norm = octet norm) as a U(3) quartic potential.

**Results (computed here).**
- **A.** Cube group: Q = 1/3 (body diagonal), 1/2 (face diagonal), 1 (axis). A₅: 0.5279 (5-fold), 1/3 and 0.6000 (3-fold), 0.3820 and 1 (2-fold). **No axis has Q = 2/3**; the nearest value is 0.6, a miss of 0.067 (13 000 measurement precisions).
- **B.** Up to degree 6 the minimum was a symmetric point (Q = 1/3: 45 %, Q = 1/2: 7 %, Q = 1: 48 %) in all 20 000 cases, never a generic direction. Generic directions appear from degree 8 on (6.5 % of cases) and then Q is spread over (1/3, 1) with a smooth density 0.11 per unit Q near 2/3: the chance to land within the measured precision of 2/3 is about 1×10⁻⁶, no better than a random triple.
- **C.** Rational multiples of π with denominator ≤ 60 miss δ = 2/9 by at least 0.8 % (best: 4π/57); the required precision is 2.7×10⁻⁵ (E175). **2/9 rad is not a topological (Z_N) flux.**
- **D.** For a general U(3) quartic V₄ = A(TrΦ²)² + B(TrΦ)²TrΦ² + C(TrΦ)⁴, at fixed TrΦ² the minimum sits at x* = −B/(6C) (x = singlet share). **Koide needs B = −3C exactly**, a relation that U(3) does not impose; the "equipartition" potential is a perfect square λ((4/3)(TrΦ)² − TrΦ²)² that does it by construction. Random couplings land within the measured precision about 3×10⁻⁶ of the time.

**Plain English.**
- **Symmetry selects 1/3, 1/2 or 1, never 2/3.** The three-fold symmetric points, where all three masses are equal (Q = 1/3), or two are equal (1/2), or only one is heavy (1), are the points symmetry can single out. Koide's value sits between them and needs a relation among coupling constants that nothing in the symmetry demands.
- **The "equipartition" story is a restatement.** "The singlet part and the octet part share the weight equally" is exactly Q = 2/3, and the potential that forces it has a coefficient relation put in by hand.
- **Why a phase of 2/9 is odd.** An angle protected by a symmetry is a rational multiple of π. 2/9 radians is not close to one with a small denominator, so the phase is a number of the medium, not a symmetry angle.

**Status:** axes **computed here**; random-potential statistics **computed here (20 000 couplings per class, grid minima)**; algebra of D **proved**.

**References:** Foot (1994); Brannen (2006); koide_anomaly/algebra/u3_casimirs.py and vacuum_potential/ (the package's claims, audited in E51).

**Files:** [`r268_symmetric_vacuum_alignment.py`](r268_symmetric_vacuum_alignment.py) (about 10 s), results [r268](results/r268_symmetric_vacuum_alignment.txt), figure ![E263](figures/r268_symmetric_vacuum_alignment_overview.png)
