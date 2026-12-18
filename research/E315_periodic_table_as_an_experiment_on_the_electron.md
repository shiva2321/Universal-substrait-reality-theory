<a id="e315"></a>
## E315 — The periodic table as an experiment on the electron's internal states (2026-12-14)

*Standalone entry; block E310–E319 / r315–r324. Thread "Mine chemistry for clues about electrons". Touches E170 (fermions from a qubit ring), E173 and E267.*

**Question.** The periodic table is the largest experiment ever run on the electron. If we change only the electron's internal structure (how many degenerate internal states it has, or whether it obeys exclusion), does the table survive? What does that demand of the electron in the medium?

**Method (r320).** Wrote my own central-field atom code (log radial grid, Hartree plus local-density exchange with the exchange term scaled for g internal states, Fermi smearing, ΔSCF ionisation energies). Checked it on H (−0.406 Eh, known LDA −0.405) and He (−2.719). Then ran real electrons (g = 2) for Z = 1–55 against measured first ionisation energies, and counterfactual electrons with g = 1, 3, 4 and with no exclusion (bosons). A "cliff" is an element whose ionisation energy exceeds 2.5 times that of the next one (a closed shell followed by a new one).

**Results.**
- **Real electrons work.** Correlation with measured ionisation energies 0.989, rms error 1.0 eV (mean −0.8 eV, the usual LDA underbinding). **Cliffs at Z = 2, 10, 18, 36, 54 for both the measurements and the code: all five noble gases found, no false ones.**
- **Change g and the table changes.** g = 1: closures at Z = 1, 5, 9, 18 (shells hold 1, 3, 5); g = 3: 3, 15, 27, 36 (Madelung prediction 3, 15, 27); g = 4: 4, 20, 24, 36 (prediction 4, 20, 36). Helium, neon, argon are then different elements in different places. The real table needs **exactly two** internal states.
- **Bosonic electrons have no chemistry.** Without exclusion the ionisation energy rises monotonically (14, 23, 36, 50 … 614 eV for Z = 1–20): no shells, no valence, every atom a bigger hydrogen.
- **What this demands.** (1) Exactly two degenerate internal states per electron; any further label (generation index, ring phase, knot number) must not be an independently occupiable quantum number or be split from the ground state by ≫10 eV. e, μ, τ are split by 100 MeV and 1.8 GeV: fine. (2) Exclusion exact to 29 digits (VIP-2: β²/2 < 4.2×10⁻²⁹): it must be algebraic. An overlap-type exclusion of size ξ gives exp(−2d/ξ): for a bag-sized electron (7.7×10⁻¹³ m) it would be 2×10⁻⁶⁰ for atomic spacings but 9×10⁻³ for K-shell electrons in copper (d = 1.8×10⁻¹² m), which VIP-2 would see. (3) Hydrogen's levels fix a 1/r potential in three space dimensions.
- **Nothing here separates A from B or says anything about the mass**; it is a statement about degrees of freedom.

**Plain English.**
- We tested the electron by building fake electrons with one, three or four internal states: the table breaks each time, and a force-free "boson electron" makes all atoms boring copies of hydrogen. The real electron has exactly two states and obeys an exact exclusion rule. Any picture of the electron in the medium must come with those two facts built in, not as approximate effects.

**Status:** atom code validated on H, He and ionisation energies **computed here** (LDA, two transition-metal cases needed smoothing and are flagged in the cache); overlap estimates are order-of-magnitude **[guess-level]**; VIP-2 bound **[checked, arXiv:1705.02165]**.

**Files:** [`r320_periodic_table_as_an_experiment_on_the_electron.py`](r320_periodic_table_as_an_experiment_on_the_electron.py) (cached in `data/r320_cache.json`; first run several minutes), results [r320](results/r320_periodic_table_as_an_experiment_on_the_electron.txt), figure ![E315](figures/r320_periodic_table_as_an_experiment_on_the_electron_overview.png)
