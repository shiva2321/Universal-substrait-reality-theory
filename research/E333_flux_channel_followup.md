# E333 — The flux channel for electromagnetism: like charges, what sets its strength, and a random substrate (r338)

*Date: 2026-12-14. Forces thread (E330–E339). Follow-up to E202 (the flux medium with a Gauss law gave an entropic 1/r force between one + and one − defect).*
*Files: [`r338_flux_channel_followup.py`](r338_flux_channel_followup.py), [`results/r338_flux_channel_followup.txt`](results/r338_flux_channel_followup.txt), [`figures/r338_flux_channel_followup_overview.png`](figures/r338_flux_channel_followup_overview.png), cache `results/r338_flux_channel_followup_data.npz` (`--replot` redraws in 4 s). Full run about 40 minutes on 4 cores.*

## Question

E202 left three holes in "electromagnetism is a flux medium with a Gauss law": (1) only an opposite pair was simulated, so repulsion of like charges was not shown; (2) the strength of the force (the coupling, α) was not tied to anything; (3) the medium was a cubic lattice, while the leading candidates (A and B) are random. This entry closes (1), measures how (2) depends on the medium, and tests (3).

## What I did

All runs use the E202 medium: an integer flux n ∈ {−m…m} on each link, every allowed configuration equally likely, with a hard Gauss-law constraint (flux in = flux out except at a defect, which is a charge ±1). The force on charges comes from entropy, not energy.

1. **Four defects (+,+,−,−) on an 8³ torus**, 4 chains × 10⁶ sweeps, compared with an exact Coulomb-gas simulation weight exp(−K Σᵢ<ⱼ qᵢqⱼ G(xᵢ−xⱼ)) (20 million steps per K, K = 0 … 1.8), K taken from the empty-vacuum value of E202 (1.110).
2. **The coupling against the flux alphabet:** the vacuum's K (from the flux fluctuation spectrum at three wavelengths) for m = 1, 2, 3, 4 on a 12³ lattice.
3. **A random substrate:** 512 points at random in an 8³ box (density 1), links between points closer than 1.35, the triangles of the resulting graph as the elementary flux moves. A + and a − defect hop between points with a Metropolis–Hastings correction for the uneven degree. Four graphs, 1.5×10⁶ sweeps each. Checked: Green function against the continuum, direction dependence, and the pair law against the graph's own Gaussian weight (fit by effective resistance, then split into the defects' self-terms and the pair term with a Poisson regression).

## Results (computed here)

**1. Like charges repel, unlike attract, with one coupling.** Probabilities of the closest pair shell, relative to uniform: like pairs 0.94 at distance 1 and 0.98 at √3, unlike pairs 1.07 at distance 1. Over all 30 shells the Coulomb gas at K = 1.1 gives χ² = 141 (like) and 181 (unlike) against 3327 and 4434 for no force. Fitting K separately gives 1.16 (like) and 1.02 (unlike). The two differ by more than their formal ±0.01, so the formal errors are too small (Monte Carlo correlation); both are within 7 % of the vacuum 1.11 and the model with one K matches the measured pair histograms to about 0.5 % in probability. Hole (1) is closed.

**2. The coupling is not fixed by the medium's structure: it is set by the alphabet.**

| flux alphabet {−m…m} | ⟨n²⟩ per link | K (vacuum, three wavelengths agree to 1 %) | K × ⟨n²⟩ |
|---|---|---|---|
| m = 1 | 0.604 | 1.106 | 0.668 |
| m = 2 | 1.741 | 0.384 | 0.669 |
| m = 3 | 3.447 | 0.193 | 0.665 |
| m = 4 | 5.724 | 0.116 | 0.664 |

K falls as the inverse of the flux fluctuation, K ≈ 0.667/⟨n²⟩ to 0.7 %. The coupling that a charge feels is α = K · T a/(ħ c) / (4π), where T is the medium's own temperature (the entropic force is proportional to it) and a its cell size. With T a/(ħc) = 1, α = 1/137 needs K = 0.092, between m = 4 (K = 0.116, 1/α = 108) and m ≈ 5. So **two numbers set α**: the alphabet and T a/(ħc). Neither is fixed by anything in the medium. An integer can land within a factor of about 1.5 of any target value, so a landing near 1/137 carries no evidence (guard rule of E336).

**3. A random substrate works, with a caveat.**
- The defect pair follows the Gaussian weight of the random graph's own Green function: fitted K = 0.97, 1.07, 0.99, 0.99 on the four graphs (mean 1.00 ± 0.02; cubic lattice 1.09 ± 0.03); ln P against effective resistance has correlation −0.98.
- Split into the two defects' own energies and the force between them (Poisson regression, deviance per degree of freedom 1.03–1.05): K_self = 1.01 ± 0.02 and **K_cross = 1.10 ± 0.07**. The force between the defects therefore has the Gaussian strength, to about 7 %. Only K_self and K_cross separately were checked against each other (both ≈ 1); the random graph's own empty-vacuum K was not measured, so "equal to the cubic 1.1" is not claimed.
- Direction dependence of the mean Green function (axis pairs against diagonal pairs): −2 %, −7 %, 0 %, +10 % on the four graphs (mean 0), against +32 % for a cubic lattice with the same link range.
- Caveat found while checking: in this small box the effective resistance R rises only from 0.27 to 0.31 between distances 1.5 and 3.5, while its spread at fixed distance is ±0.09. So R is mostly each point's local density (the defect's own energy), and the distance dependence is a small, noisy part. The force on one pair is a Gaussian-Green-function force with strong cell-to-cell scatter. A clean 1/r with small scatter needs larger boxes, not run.

## Verdict (plain words)

- **Closed:** the flux channel gives repulsion between like charges and attraction between opposite ones, from one coupling. The gap in E202 is closed.
- **Closed, and a sharper cost:** the strength of electromagnetism in this medium is **K ≈ 0.667/⟨n²⟩ times the medium's temperature factor**, so it is set by two free inputs (the flux alphabet and T a/(ħc)). The medium gives the *form* of the force (Coulomb, 1/r, Gauss law) but not the value of α.
- **A random medium does not break it:** the same Gaussian law holds on a random graph, with the right force strength to 7 %, no lattice needed and no systematic direction dependence. But the single-pair force is noisy on the cell scale and the 1/r tail was not isolated at this box size.
- **Not shown:** magnetism (moving charges), the photon as a dynamical wave rather than an entropic force, a 3+1 D test with time, and whether the temperature T a/(ħc) is tied to the medium's other scales.
- Does not separate A from B. It costs nothing in B beyond one more input; in A, the temperature the entropic force needs would naturally be a rest-frame quantity (not checked).

Status label: **[computed]**.

## References

- E202 (the first flux simulation, cubic lattice, one pair); E201 (Z₃ lock for charge thirds); E330–E332, E336 (couplings at the grain, induced couplings, numerology guard rule).
- (from memory) Coulomb-gas / lattice-gauge Gauss-law picture: Polyakov, Phys. Lett. B 59, 82 (1975) (compact U(1) confinement), Villain (1975); entropic electrostatics of integer flux: Hermele, Fisher and Balents (2004) (quantum spin ice emergent photon), Henley (2010) (Coulomb phase). Not looked up this session.
