<a id="e282"></a>
## E282 — A point defect on a three-site ring gives Koide exactly when its depth equals the hopping (2026-12-14)

*Standalone entry; block E280–E289 / r285–r294. Thread "Find the principle behind Koide's pattern". Follows E265 ("ring Green function μ² = 1+√2") and E267 (point defect).*

**Question.** E265 found that a wave function on a three-site ring with profile (1, x, x) gives Koide when x = 1/√2. Where does that profile come from?

**Method (r287).** Ring of three sites with hopping t and a point defect of depth V on one site. The ground state is the profile (1, x, x); the mass roots are its square-circulant. Then switch on a hopping phase φ (flux) and see where Koide moves.

**Results (computed here; sympy and numerics).**
- Profile x = [(ρ+1) + √((ρ+1)² + 8)]/4 with ρ = V/t and u² = 4x². Table: V/t = 0 → u² = 4; −0.5 → 2.84; **−1 → exactly 2**; −1.5 → 1.41; −2 → 1; −3 → 0.536. The bound-state energy at V = −t is −(1+√2)t.
- E265's "ring Green function μ² = 1+√2" is exactly G(0,0) = 1, which is the same statement as V = −t.
- Sensitivity du²/dρ = 1.414, so |V/t + 1| < 1.1×10⁻⁵ is needed (about 16.5 bits) unless something sets V = −t.
- Taking the element-wise square root of the tetrahedron's static response G = (I+J)/4 gives the same profile (1, 1/√2, 1/√2). This is a "Born-type" step and has no derivation here.
- With a hopping phase φ per link, the Koide point moves: V*/t goes from −1 (φ = 0) to −0.126 at δ = 2/9, where φ = 0.9996 rad per link (loop flux 2.9989). That "1.000 rad" is a 6×10⁻³ near-coincidence among about ten nice numbers; no reason for 1 rad. The pair (u, δ) is one-to-one with (V/t, flux): no extra prediction.

**Plain English.**
- On a three-site ring, a single defect whose depth equals the hopping gives the Koide pattern exactly. That is the most natural single-sentence picture of Koide so far: "the electron-like defect binds as strongly as it hops".
- But it only moves the question: why is the depth equal to the hopping, to one part in 10⁵? Nothing in the medium picture sets that. And once the phase is turned on, the same picture gives no second prediction.

**Status:** algebra **proved**; ring numerics **computed here**; the ring and defect are **a toy**, flux value **[guess]**.

**Files:** [`r287_defect_ring_profile.py`](r287_defect_ring_profile.py) (seconds), results [r287](results/r287_defect_ring_profile.txt), figure ![E282](figures/r287_defect_ring_profile_overview.png)
