<a id="e173"></a>
## E173 — A symmetric ring of folds can never give the lepton masses; they need uneven folds (2026-12-13)

*Standalone entry; block E170–E179 / r175–r184. Continues E172.*

**Question (Shivam, via the coordinator):** get the electron, muon and tau masses from the quantum medium without tuning. E172 showed that an evenly spaced ring fails by 18 564σ. Is that a quirk of one set-up, or a general rule for any ring with that symmetry? And how uneven must the folds be?

**Method (r178).**
- With winding 6 there are 3 walls and 3 anti-walls. If the folds are evenly spaced, shifting the ring by two folds changes nothing (a Z3 symmetry), so the tunnelling matrix is circulant: A = t_a·I + t_b·S, with a flux θ, giving singular values s_k = |t_a + t_b e^{i(θ+2πk)/3}|.
- **A.** Exact bound, plus a 2 million point scan over (t_b/t_a, θ).
- **B.** Added next-neighbour hops t_2 = κ t² (κ ≤ 10).
- **C.** Random uneven rings: six gaps = mean + ε × (random pattern, unit spread), flux random, 4000 rings for each ε.
- **D.** Koide's Q over the symmetric family and its structure.

**Results (proved, then computed here).**
- **A. Bound.** s_k² = a + 2b cos φ_k with a = t_a² + t_b² and 2b = 2t_a t_b ≤ a, and the cosines sum to zero. So Σ s² = 3a and **s_max² ≤ 2a, i.e. m_max²/Σm² ≤ 2/3 for any t_a, t_b, θ.** The scan reaches 0.666667 and no more. The leptons have m_τ²/Σm² = **0.99648**, which is 1.49 times the bound. If the physical mass is s² instead of s, the same bound applies to m_max/Σm: the leptons give 0.9436 against 2/3.
- **B. Next-neighbour hops.** They can break the bound only when the tunnelling is not small. The excess is 0.26 at exponent Mg = 3, 0.04 at 5, 0.002 at 8 and 4×10⁻⁵ at 12. At the electron's exponent (about 50) the bound is exact to about 10⁻²⁰.
- **C. How uneven.** The median random ring reaches the lepton value 0.9965 when the gaps differ by about **3.3 decay lengths (1/M)**. A lucky 10 % of rings need less. At an exponent of about 50, that is a few percent of the spacing, which confirms E172's 8 %.
- **D. Koide.**
  - Q = 0.6666645 ± 0.0000051, which is −0.4σ from 2/3.
  - The symmetric ring gives Q only between 0.333 and 0.487 (mass = s) or 0.4996 (mass = s²), so it never reaches 2/3.
  - Koide's relation is the statement √m_k = a + 2b cos(δ + 2πk/3) with **2b/a = √2 (1.41421 measured)**. In the ring the same cosine form holds for s² with 2b/a ≤ 1.
  - Brannen's phase from the data is δ = 0.222225 ± 0.000006, against 2/9 = 0.222222 (+0.4σ).

**Interpretation, in plain English.**
- **A rule, not a fluke.** Whatever the hopping strengths and whatever the flux, a ring with even spacing can never make one particle carry almost all of the mass-squared. The leptons do exactly that: the tau carries 99.6 %, and the rule allows at most 66.7 %. So any theory where the generations are the three Fourier modes of one even ring is dead.
- **The hierarchy needs uneven folds.** Different generations must sit at places that differ by a few decay lengths. That is not fine-tuning in the usual sense, because the spread is only a few percent of the spacing. It just means the symmetry must be broken, and the breaking has to be put in.
- **Koide.** The lepton masses do obey Koide's relation to 5 parts in a million (E175 estimates the chance of that by luck at about 1 in 10⁵ before counting how many relations people tried). But nearest-neighbour tunnelling in a ring cannot produce it. It would need a mass operator that is the square of a circulant matrix, and no mechanism in this medium does that.

**Status:** bound **proved** and **computed here**; symmetric ring **ruled out** (1.49 × the bound); required unevenness **computed here** (about 3.3/M); Koide mechanism **open**.

**References** (from memory): Koide, Lett. Nuovo Cim. 34, 201 (1982); Brannen (2006, circulant form, unpublished note); Arkani-Hamed & Schmaltz, PRD 61, 033005 (2000); PDG 2024.

**Files:** [`r178_ring_symmetry_bounds.py`](r178_ring_symmetry_bounds.py) (about 10 s), results [r178](results/r178_ring_symmetry_bounds.txt), figure ![E173](figures/r178_ring_symmetry_bounds_overview.png)
