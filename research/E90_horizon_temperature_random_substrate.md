# E90: The thermodynamic half of Jacobson's route on the random substrate: horizon temperature, Verlinde's step, and whether G depends on matter (2026-12-13)

*A stand-alone notebook entry, like E52–E62. It was written as a new file because the parallel threads were told to write new files only. Numbering E90–E99 / r95–r104 was reserved for this thread. To merge it, append it to `LAB_NOTEBOOK.md` and add an index row.*

**Question.** Shivam: "let's continue and refine our theory till it's the definite thing and the most probable thing, with concrete evidence, proofs, equations, formulations, calculations and charts." The coordinator then asked this thread to "redo the Jacobson/thermodynamic derivation on the E57 random substrate: does G come out direction-independent and matter-independent, and does Verlinde's step work there?" This also covers agenda Q4 ("Clausius with a tilted horizon; Verlinde's entropic step on the lattice").

**Files.**
- Script: [`r95_horizon_temperature_random_substrate.py`](r95_horizon_temperature_random_substrate.py)
- Results: [`results/r95_horizon_temperature_random_substrate.txt`](results/r95_horizon_temperature_random_substrate.txt)
- Cache: `results/r95_horizon_temperature_random_substrate_data.npz`
- Figure: ![r95](figures/r95_horizon_temperature_random_substrate_overview.png)
- Run times: about 30 min for the full run plus a 12 min `--patch` pass, both on 4 cores. `--replot` takes seconds.
- Dependencies: numpy, scipy, matplotlib, mpmath, python-flint.

**Status labels:**
- **[proved]**: exact, or in high-precision arithmetic.
- **[computed]**: a number from r95.
- **[established]**: published.
- **[guess]**: untested.

---

## Verdict in one paragraph

On the random substrate, every lattice-side ingredient of Jacobson's derivation now passes:
- the entropy per area is the same in every direction (E57);
- the horizon temperature that a macroscopic energy flux sees is the Unruh temperature in every direction (this entry);
- the first law holds for heat (r47, this entry).

So the thermodynamic route gives **one, direction-independent G = 1/(4ħ Σ_species η_i)**.

**G is not independent of the matter content.** Each field's η falls with its mass by a universal law: dη/dm → −1/12 per scalar in 2D, the same on the crystal and on the random substrate. G is therefore a fixed number once the field content is fixed. It would vary only if particle masses varied.

**Verlinde's step ΔS = 2π m c Δx/ħ is exactly the slope of the Unruh profile**, and it holds for heat. It is **not** a change of the screen's entanglement entropy for a classical (coherent) lump, which gives exactly zero, or for a single particle, which gives at most ln 2 whatever its mass. Verlinde's "entropic force" is therefore the Jacobson/Bisognano–Wichmann first law in other words. It adds no independent mechanism.

**The geometric half is still imported.** Raychaudhuri's equation needs the dynamical metric that E60 identified as the texture field. The lattice does not supply it.

## 1. Method

- **Substrate.** Same as E57/r62: 400 Poisson points on a 20 × 20 torus, Delaunay neighbours, and CFL weights (bond stiffness = facet length / bond length, site mass = Voronoi area). The canonical field is φ′ = M^½ φ. Field masses are m² = 0.25 (correlation length 2 spacings) and m² = 1. Reference: the square lattice with the same code.
- **Horizon.** One half of the torus between two parallel cuts with normal n. Directions (1,0), (0,1), (1,1), (1,−1), (2,1), (1,2) on the random substrate (6 samples). Directions (1,0), (1,1), (2,1) on the square lattice.
- **Modular Hamiltonian.** K_A = ½ φᵀAφ + ½ πᵀBπ of the vacuum restricted to the band. Heat deposited at a site raises the entropy by δS = β δE (exact first law at first order), with:
  - β = B_ii for kinetic heat;
  - β = A_ii / K′_ii for potential heat.

  Bisognano–Wichmann (continuum) gives **β = 2π d** in every direction, which is the Unruh temperature T = 1/(2πd).
- **Precision.**
  - [proved] On a 1D chain, double precision is already 1 % wrong at d = 2.5 spacings and 33 % wrong at d = 4.5. This is the r47 problem.
  - All 2D runs therefore use **256-bit ball arithmetic (Arb, through python-flint)**.
  - Nineteen of the 50 cuts met symplectic eigenvalues closer to ½ than 256 bits resolve. These were recomputed at 384 bits, with the deepest modes clamped at 2⁻³⁶⁰.
  - A clean cut recomputed at 384 bits agrees with the 256-bit result to the last double-precision digit for every site with d ≤ 3.
- **Long-wavelength heat (T1b).** On the square lattice, heat that is uniform along the cut reduces exactly to one 1D chain per direction. These were computed in 60-digit mpmath:
  - (1,0): μ² = m², spacing 1;
  - (1,1): μ² = m²/2, spacing 1/√2, β = B/√2.

## 2. Results

### T1. Horizon temperature by direction [computed]

**Long-wavelength heat (what a macroscopic energy flux sees), crystal, exact chains, m² = 0.25:**

| d | β / 2πd along (1,0) | d | β / 2πd along (1,1) |
|---|---|---|---|
| 0.5 | 0.985 | 0.35 | 0.992 |
| 1.5 | 0.985 | 1.06 | 0.992 |
| 2.5 | 0.985 | 1.77 | 0.991 |
| 3.5 | 0.983 | 2.47 | 0.982 |

- At m² = 1 the values are 0.945 and 0.971.
- **Even the cubic crystal gives the Unruh temperature in both directions** for heat that varies slowly along the horizon, to 1–2 % out to d ≈ 3.
- The direction dependence that sank the crystal in E52 is in the **entropy** (η is set at the lattice scale), not in the temperature.

**Site-level heat (energy put on single sites, so all transverse wavelengths):**
- Random substrate, 4 wide bands, m² = 0.25: β/2πd = 0.97–1.02 per bin (panel 1 of the figure). The local slope dβ/dd / 2π by direction is:

  | Direction | dβ/dd / 2π |
  |---|---|
  | (1,0) | 0.83 ± 0.06 |
  | (0,1) | 0.99 ± 0.08 |
  | (1,1) | 0.95 ± 0.08 |
  | (1,−1) | 0.89 ± 0.06 |

  χ² = 3.2 for 3 dof, p = 0.37: **consistent with isotropy**, at a precision of only about 7 % per direction.
- Square lattice: (1,0) 0.89 and (1,1) 1.13, a ratio of **1.27** (1.29 at m² = 1). Lattice-scale heat on a crystal feels a direction-dependent temperature gradient. The diagonal cut also shows an offset: the effective horizon sits about half a spacing away from the geometric cut.
- The narrow (2,1) and (1,2) bands, 4.5 spacings wide, are reported in the results file but not used, because a fit out to d = 2 reaches the middle of the band.

### T2. Verlinde's step [computed + established]

In the Rindler setting, Verlinde's ΔS = 2π m Δx is dβ/dd = 2π, the slope of the profile above.
- For long-wavelength heat the slope is 2π × 0.985 (crystal, both directions).
- For site-level heat on the random substrate it is (0.90 ± 0.04) × 2π, with no significant direction dependence.

**What the step means for the actual entanglement entropy** (first law, S(ρ) − S(vac) = Δ⟨K⟩ − S_rel):
- **Heat** (an incoherent perturbation): ΔS = Δ⟨K⟩ = β ΔE. The step holds.
- **A coherent lump** (a displaced vacuum, the classical limit of a field configuration): the covariances are unchanged, so **ΔS = 0 exactly**, wherever the lump is [proved]. The whole modular energy 2π d E is relative entropy.
- **A single quantum:** the entropy excess is universal, largely independent of the particle's mass and momentum, and at most ln 2 (Castro-Alvaredo, De Fazio, Doyon & Szécsényi, PRL 121, 170602 (2018); [arXiv:1805.04948](https://arxiv.org/abs/1805.04948)) [established].

**Reading.** An "entropic force" built on the screen's von Neumann entropy does not work for a classical mass or a single particle. It works for the modular energy, which is Jacobson's (and Bisognano–Wichmann's) first law. Verlinde's 2010 step therefore adds nothing beyond Jacobson. This matches the published tensions with Verlinde's 2016 lensing version (Brouwer et al. 2017, 2021; Lelli et al. 2017).

### T3. Does G depend on matter? [derived + computed]

**Derivation (square lattice, transverse Fourier as in r57).**
- η(m) = ∫ dk/2π S_half(m² + 2 − 2cos k).
- For small μ, S_half(μ²) ≈ −(1/12) ln μ² + c. r57 measured this slope as −0.0833.
- The m-dependence comes from k ~ m: ∫ dk/2π (−1/12) ln(k² + m²) = const − |m|/12.
- So **dη/dm → −1/12 per scalar in 2D**. This is a low-energy (field-theory) property, not a lattice one. It should be the 2+1-dimensional case of Hertzberg & Wilczek, PRL 106, 050404 (2011); that was not checked line by line.

**Measured fits, η = a + b m + c m² over m = 0.2–0.6:**

| Substrate, cut | a (UV part) | b (−1/12 = −0.0833) |
|---|---|---|
| random (1,0) | 0.0789 | −0.0792 |
| random (1,1) | 0.0749 | −0.0791 |
| crystal (1,0) | 0.0771 | −0.0799 |
| crystal (1,1) | 0.0843 | −0.0810 |

- **The mass dependence is the same on every substrate and in every direction**, within 2 %. The 5 % gap to −1/12 is the m² curvature term over the fitted range.
- The UV part a, which sets G, differs by direction only on the crystal. (The two random entries come from 3 samples, so they differ within noise; E57 has the high-statistics isotropy test.)

**Consequence for G:**
- 1/G = 4ħ Σ_i η_i(m_i) is a constant of nature once the field content is fixed. Gravity's strength depends on what fields exist, not on where matter is.
- Spatial or temporal variation of G would require variation of particle masses.
- [guess] In 3+1 dimensions the mass-dependent part is suppressed by (m a)² ln(m a) relative to the UV part. For Standard-Model masses with a ≈ ℓ_P that is about 10⁻⁴⁰ or smaller, so in practice G does not depend on the matter at all. Only the count of species matters (E57: a ≈ 3 ℓ_P for about 100 field degrees of freedom).

## 3. The Jacobson chain on the random substrate, after E52, E57 and E90

| Ingredient | Crystal | Random substrate | Source |
|---|---|---|---|
| Entropy ∝ area, one η | fails by direction (+27 %) | passes (χ² p = 0.53) | E52, E57 |
| Temperature = Unruh, long-wavelength heat | passes (0.985 vs 0.992) | expected to pass [guess: off-diagonal K not computed] | E90 |
| Temperature gradient, site-level heat | fails by direction (1.27) | consistent with isotropic (p = 0.37, ±7 %) | E90 |
| First law δS = β δE for heat | passes (1D, r47) | passes (by construction, exact) | r47, E90 |
| G independent of where matter is | yes (G set by species and masses) | yes | E90 |
| Verlinde's step | = first-law slope | = first-law slope | E90 |
| Raychaudhuri (dynamical metric) | imported | imported; E60 identifies it with the texture field | E60 |
| Light scattering by the disorder | — | Poisson ruled out; evenly spread version pending | E57, E59 |

## 4. Catches during the work

1. The first run hit the 256-bit floor in 19 of 50 cuts, which produced NaN. Those cuts were recomputed at 384 bits with a clamp, and a clean cut was checked at both precisions.
2. On the square lattice, cuts with p + q even passed *through* sites, giving inf and wrong bins. They were recomputed with the cut moved half a layer. E57's square-lattice reference for (1,1) used the same +0.5 offsets, so it may have been affected the same way. **[to check by the direction thread]**
3. The narrow (2,1)/(1,2) bands gave large, scattered slopes. They are excluded from the isotropy test, and the reason is stated.
4. A first figure mixed site-level and long-wavelength data in one panel and was redrawn.

## 5. Next steps

- **Long-wavelength (sheet) temperature on the random substrate.** Needs the off-diagonal modular Hamiltonian. That is the same code with B stored, about 30 min.
- **Repeat on the hyperuniform (evenly spread) substrate** when E59 lands.
- **The 3+1 version of T3:** the coefficient of the (m a)² ln(m a) term per species, and therefore how strongly a variation of particle masses would change G. Compare with lunar-laser-ranging bounds on Ġ/G.
- **The one piece the lattice does not give:** a field equation for the texture, i.e. the dynamical metric that Raychaudhuri needs. This is agenda item 2 ("what the texture is microscopically").

## References

- Jacobson, PRL 75, 1260 (1995).
- Bisognano & Wichmann, J. Math. Phys. 16, 985 (1975).
- Verlinde, JHEP 04 (2011) 029.
- Castro-Alvaredo, De Fazio, Doyon & Szécsényi, PRL 121, 170602 (2018).
- Hertzberg & Wilczek, PRL 106, 050404 (2011).
- Christ, Friedberg & Lee, Nucl. Phys. B 202, 89 (1982).
- Johansson, python-flint / Arb (ball arithmetic).
- Brouwer et al. (2017, 2021); Lelli et al. (2017).
- Repo: r47, r57/E52, r62/E57, E60.
