<a id="e281"></a>
## E281 — Equal springs give Koide only as an average, never for one triple (2026-12-14)

*Standalone entry; block E280–E289 / r285–r294. Thread "Find the principle behind Koide's pattern".*

**Question.** If the three lepton folds are three oscillators coupled to the vacuum by springs of equal strength, does the average mass pattern come out at u² = 2?

**Method (r286).** Three folds tied to a vacuum spring k₀ and to each other by bonds κ (ρ = κ/k₀). Compute u² for (a) zero-point fluctuations, (b) a thermal state, (c) one quantum in each mode. Then a Monte Carlo of random states (10⁷ samples in 5 blocks) to see whether single samples also land on 2.

**Results (computed here).**
- Zero-point: u² = 4/√(1+3ρ), equal to 2 at ρ = 1 (equal springs; the tetrahedron/K₄ graph with the vacuum node fixed, stiffness 4I − J with eigenvalues 1, 4, 4). Thermal: u² = 4/(1+3ρ), equal to 2 at ρ = 1/3. One quantum in each mode: u² = 2/√(1+3ρ), equal to 2 only at κ = 0.
- Generalising to n sites needs ρ = n − 2, so equal springs singles out n = 3 (a curiosity; 10–20 % chance level).
- Monte Carlo: the ensemble average is u² = 2.0009 ± 0.0016. A single sample is spread widely: median 3.00, 16–84 % range 0.42–38. The fraction of single samples within 1.5×10⁻⁵ of 2 is 2.3×10⁻⁶ (18.7 bits).
- The result is democratic (no preferred phase): δ stays free.

**Plain English.**
- Equal springs do give 2 on average, which is a pretty fact. But the leptons are one triple, not an average over many universes. For one triple the chance of landing on 2 is the same tiny number as for any random mass set.
- So this route explains an ensemble, not our masses. Unless something forces the three folds to sit at their average, it does not help.

**Status:** formulas **proved (sympy)**; Monte Carlo **computed here**; the picture (folds as oscillators on a vacuum spring) is **a toy, not derived from the grain rules**.

**Files:** [`r286_equal_springs_ensembles.py`](r286_equal_springs_ensembles.py) (about 1 min), results [r286](results/r286_equal_springs_ensembles.txt), figure ![E281](figures/r286_equal_springs_ensembles_overview.png)
