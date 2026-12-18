<a id="e175"></a>
## E175 — How special are the lepton mass relations, and what has each mass mechanism cost? (2026-12-13)

*Standalone entry; block E170–E179 / r175–r184. Closes this round of the mass question.*

**Question.** Koide's relation and integer "ladders" are often quoted as hints. How likely would a random set of three masses be to look this good? And which of the mass mechanisms we tried (E170–E174) has any predictive power?

**Method (r180).**
- **A.** 2×10⁷ random mass triples per case, with ln m drawn uniformly over a width W (8.2 = the lepton spread, up to 46 = electron to Planck). Count those with |Q − 2/3| < 5×10⁻⁶ (the measured precision). The same for Brannen's phase δ = 2/9.
- **B.** Integer ladders m_i = M ε^(n_i) with one ε and integer steps ≤ 6. Compare how well the leptons and 4000 random triples with the same spread are matched.
- **C.** A table of every mechanism tried.

**Results (computed here).**
- **A. Koide.** Q = 0.6666645 ± 0.0000051 (−0.4σ from 2/3). A random triple lands on 2/3 this closely with probability **1.2×10⁻⁵** (1 in 82 000) at the lepton spread, and about 6×10⁻⁶ to 1.5×10⁻⁵ for wider ranges. Brannen's phase δ = 0.222225 matches 2/9 within 0.4σ (probability 1.7×10⁻⁵ for a random triple; the two are not independent).
- **B. Ladders.** The best ladder for the leptons is steps (2, 1) with ε = 0.064, off by 2.9 %. **46 %** of random triples with the same spread have an equally good ladder, and the median random triple is off by 3.1 %.
- **C. Scorecard**, with the number of free inputs and the verdict against the charged leptons:

| Mechanism (entry) | Inputs | Result | Verdict |
|---|---|---|---|
| Critical Ising ring, E8 ratios (E170) | 0 | m₂/m₁ = 1.6188(9), m₃/m₁ = 1.978(10), as E8 predicts | ratios O(1); leptons need 207 and 3477 |
| Small mass from the critical point (E170) | 1 | needs \|h−J\| ~ 10⁻²³ | tuning |
| Casimir energy fixes the loop size (E171) | 0 | M l ≤ 12.2; electron needs 103 | ruled out (10⁴⁰ fields) |
| Running coupling (E171) | 1 (≈0.1) | gives a scale 10⁻²² (as in the proton) | a scale, not 3 ratios |
| Even ring of 6 folds (E172) | 2 | τ off by 18 564σ | ruled out |
| Any Z3-symmetric nearest-hop ring (E173) | 3 | m_max²/Σm² ≤ 2/3; leptons 0.9965 | ruled out (proved) |
| Uneven ring (E172) | 7 | fits, gaps up to 3.8/M | possible, predicts nothing |
| Ring chooses its own flux and spacing (E174) | 2 | masses (1,1,2) or (0,1,1) | ruled out in this model |
| Integer ladder (E175) | 1 + 3 integers | fits any triple equally well | no evidence |
| Koide (E173, E175) | 0 | Q to 5×10⁻⁶; chance 10⁻⁵ before look-elsewhere | no mechanism |

**Interpretation, in plain English.**
- **Koide is a real puzzle, ladders are not.** The chance of a random triple hitting Koide's value this closely is about 1 in 80 000. People have searched through many relations, which leaves it perhaps 1 in 1000 to 1 in 10 000: suggestive, not proof. The integer ladders are no evidence at all: nearly half of random mass sets fit one equally well.
- **Where the mass question stands.** A quantum medium gives us several real things: fermions, a shared top speed, fixed O(1) mass ratios, a loop size (but the wrong one), tiny masses from a running coupling, and exactly three light states from six folds. It does **not** give the pattern of the three lepton masses. Every mechanism that predicts something fails, and the only one that fits needs 7 inputs for 2 numbers. So the lepton masses remain inputs.

**What would change this** (not done): several fermion species with different masses sharing the ring; interactions among the three light states; a mechanism that makes the mass operator the square of a circulant (which would give Koide); and a real three-dimensional version.

**Status:** chance of Koide and ladders **computed here**; scorecard **summary of E170–E175**; lepton masses from a quantum medium **open (inputs)**.

**References** (from memory): Koide, Lett. Nuovo Cim. 34, 201 (1982); Brannen (2006); Froggatt & Nielsen, Nucl. Phys. B147, 277 (1979); Arkani-Hamed & Schmaltz, PRD 61, 033005 (2000); PDG 2024.

**Files:** [`r180_how_special_are_lepton_relations.py`](r180_how_special_are_lepton_relations.py) (about 10 s), results [r180](results/r180_how_special_are_lepton_relations.txt), figure ![E175](figures/r180_how_special_are_lepton_relations_overview.png)
