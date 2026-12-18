# E59: An evenly spread (hyperuniform) substrate, and a correction to E57 (2026-12-13)

*A stand-alone notebook entry, like E52–E58. To merge it, append it to `LAB_NOTEBOOK.md` and add a row to the index. It carries a correction to E57, and that correction is also appended at the end of E57.*

**Question.** Shivam asked to "continue and refine our theory till it's the definite thing … with concrete evidence, proofs, equations, calculations and charts". E57 left one option open: a random substrate whose points are *evenly spread* (hyperuniform). The coordinator asked for a full 3D test of that option:
- does it stay the same in every direction?
- does it cut scattering enough to pass the bound from PeV photons of the Crab Nebula?

**Files:**
- Script: [`r64_evenly_spread_substrate.py`](r64_evenly_spread_substrate.py)
- Results: [`results/r64_evenly_spread_substrate.txt`](results/r64_evenly_spread_substrate.txt)
- Data cache: `results/r64_evenly_spread_substrate_data.npz`
- Figure: ![r64](figures/r64_evenly_spread_substrate_overview.png)
- A full run takes 20 min on 4 cores and needs numpy, scipy, matplotlib and finufft. `--replot` uses the cache.

Status labels: **[established]** published · **[computed here]** from r64 · **[assumed]** put in by hand · **[guess]** untested.

---

## Verdict

1. **PASS.** An evenly spread 3D substrate stays direction-free and lets PeV photons through.
   - **Entanglement:** the area coefficient for (110) and (111) cuts is within 0.5 % of (100). The cubic lattice is +18 % and +30 %; Poisson was +2 %.
   - **Wave speed:** the speed varies with direction about 200× less than on the cubic lattice, and that remainder is only sample noise.
   - **Scattering:** 300× below the Poisson value at the longest waves computed, and still falling as k^7.5.
   - **Spacing:** even under the worst-case assumption, the spacing allowed by the Crab is 43 ℓP. Jacobson's G needs 3.2 ℓP.
2. **CORRECTION to E57.** E57's kill of the Poisson substrate was an extrapolation error.
   - With geometry-consistent couplings (Voronoi/CFL), a Poisson substrate has **no Rayleigh (k⁴) scattering at long wavelengths**. The rate falls as about k^7.4.
   - E57 extrapolated k⁴ from ka = 1.2–2.5, which is pre-asymptotic.
   - Corrected: even the worst-case bound allows up to 382 field species, against ~100 needed. The Poisson CFL substrate **passes**.
   - What *is* killed is the **naive random graph** (equal bonds and masses). Its Rayleigh scattering is about 10–20× stronger than E57 assumed.
3. **The deciding property is geometric consistency, not evenness.** The couplings must come from the substrate's own geometry: each cell's stiffness and mass are set by its facets and volume. Evenness (hyperuniformity) then buys another 2–3 orders of magnitude.

## 1. Point sets [computed here]

**Stealthy hyperuniform sets:** S(k) = 0 for every 0 < |k| ≤ K.
- Built by minimising Σ_{|k|≤K} |ρ(k)|² over positions, with non-uniform FFTs (finufft) and L-BFGS. This is the collective-coordinate method [established: Uche, Stillinger & Torquato 2004; Batten, Stillinger & Torquato 2008].
- Box: 32³ = 32 768 points.

| χ (constrained fraction of degrees of freedom) | K | Residual S inside |
|---|---|---|
| 0.10 | 3.29/a | 1.5e-28 |
| 0.25 | 4.46/a | 4.4e-28 |
| 0.40 | 5.22/a | 1.1e-27 |

- For χ < 0.5 these sets are disordered and statistically isotropic [established].
- In a stealthy set, a wave k cannot scatter **once** by any momentum transfer |q − k| ≤ K. That covers every direction when k < K/2.

## 2. A scattering method without the finite-box limit [computed here]

**The limit in r62.** r62 could only resolve rates larger than the box's level spacing, so it reached down only to ka ≈ 1.2.

**The method here.** Box plane waves with the same |n|² are exactly degenerate (n is the integer wave vector, k = 2πn/L), for example (3,0,0) and (2,2,1). Fermi's golden rule for the wave equation is evaluated on those pairs:

  Γ(k) = Vol · ⟨|H_qk|²⟩_{q≠k, |q|=|k|} / (4π c³),  H_qk = ⟨ψ_q|(K′ − E_k)|ψ_k⟩,  ψ_k = √M e^{ik·x}/norm,

where:
- K′ = M^−½ L M^−½ is the substrate's wave operator;
- the 4π c³ comes from the rate 2π|H|²/(4ω²) times the density of states Vol k²/(2π²c);
- Γ is the decay rate of the intensity.

**Checks.**
- On Poisson CFL at k = 1.4–2.0 it gives Γ/k⁴ = 0.0066–0.0083. r62's exact dynamics gave 0.0085.
- This reaches ka = 0.2 in a 32³ box.
- An intermediate attempt was abandoned: KPM spectral densities of the residual underestimated Γ at small k, because the KPM resolution was coarser than the shell.

## 3. Long-wave scattering laws [computed here]

The table shows Γ/(c k⁴) against k. A flat line would be Rayleigh scattering.

| Substrate | k = 0.20 | k = 0.28 | k = 0.34 | Power fit, k ≤ 0.6 |
|---|---|---|---|---|
| Poisson, **unit graph** | 0.17 | 0.15 | 0.12 | k^3.5: **Rayleigh or stronger** |
| Poisson, **CFL** (3 samples) | 1.6e-5 | 4.1e-5 | 1.4e-4 | **k^7.4** |
| Stealthy χ = 0.1, CFL | 7.9e-7 | 1.4e-6 | 2.3e-6 | k^7.5 |
| Stealthy χ = 0.25, CFL | 1.6e-7 | 3.7e-7 | 1.2e-6 | k^7.5 |
| Stealthy χ = 0.4, CFL | 4.9e-8 | 1.8e-7 | 4.2e-7 | k^7.5 |

**Why CFL has no Rayleigh term.** [argument; consistent with the numbers]
- Rayleigh scattering needs white-noise fluctuations of the local long-wave stiffness or mass.
- With CFL couplings, every single Voronoi cell obeys Σ_facets (A/l) e eᵀ = V_cell · 1.
- Linear fields are *exact* discrete solutions: Σ_j A_ij n_ij = 0 for a closed cell.
- So the local long-wave stiffness is exactly the identity everywhere, and the total mass is exactly the volume.
- The first disorder that survives is the dipole field of cell-centroid offsets, which is one power of the momentum transfer higher. That gives Γ ∝ k⁶ at most.
- The measured k^7.4 is faster still. The reason for the extra suppression is not worked out (open).

**The naive graph.** It has no such identity. Its local stiffness fluctuates as white noise, so it scatters like fog. One sample was used for it.

## 4. Direction independence [computed here]

**(a) Wave speed.** The relative spread of ω² over the directions of one |k| shell (up to 30 directions; 3 Poisson samples):

| k | 0.20 | 0.65 | 1.13 | 1.94 |
|---|---|---|---|---|
| Cubic lattice (2000 random directions) | 5.6e-4 | 6.2e-3 | 1.9e-2 | 5.6e-2 |
| Poisson, CFL | 7.8e-6 | 8.5e-5 | 2.4e-4 | 7.3e-4 |
| Stealthy χ = 0.4 | 3.8e-6 | 3.1e-5 | 9.0e-5 | 2.9e-4 |

- The cubic spread is about 0.016 (ka)², built into the lattice.
- The random substrates show only sample noise, about 70–190× below the cubic lattice.
- The stealthy set is a further 2–3× quieter.
- (r62 already showed that the k → 0 speed is exactly isotropic per sample for CFL.)

**(b) Entanglement area coefficient.** Settings: 16³, m² = 0.25, 4 stealthy χ = 0.4 samples, the same as r62's E2.

| | (100) | (110) | (111) |
|---|---|---|---|
| Cubic | 1 | 1.176 | 1.302 |
| Poisson (r62) | 1 | 1.018 ± 0.014 | 1.023 ± 0.013 |
| **Stealthy** | 1 | **1.000 ± 0.005** | **0.997 ± 0.001** |

- Within-sample spread across 11 cut orientations: 1.2 % (Poisson 3.7 %).
- η(stealthy) = 0.0200, against cubic 0.0196 and Poisson 0.0211.

## 5. The Crab bound with the spacing fixed by gravity

**Inputs.**
- Jacobson: G = 1/(4ħ N_s η₁/a²), so a = ℓP √(4 N_s η₁).
- η₁ per massless scalar = 0.0242 × (substrate/cubic ratio). This gives 0.0260 (Poisson) and 0.0247 (stealthy).
- For N_s = 100 (Standard-Model-like): a = 3.2 ℓP.
- LHAASO sees ≥ 1.1 PeV photons from the Crab at ~2.0 kpc [established].
- Mean free path ℓ = 1/(B_p k^p a^(p−1)). The Crab needs ℓ > D.

**Two estimates per substrate.**
- (i) **Worst case:** assume a hidden Rayleigh term with B₄ equal to the measured Γ/(c k⁴) at the smallest k. This is an upper bound wherever Γ/k⁴ is still falling.
- (ii) **Measured law**, extrapolated.

| Substrate | (i) B₄ bound | (i) a_max | (i) max N_s | (ii) law | (ii) a_max | (ii) ℓ at N_s = 100 |
|---|---|---|---|---|---|---|
| Unit graph | 0.17 | 0.29 ℓP | **1** | k^3.5 | 6e-4 ℓP | 1e-9 kpc: **killed** |
| Poisson CFL | 1.6e-5 | 6.3 ℓP | **382** | k^7.4 | 8e6 ℓP | 2e41 kpc: **passes** |
| Stealthy χ = 0.1 | 7.9e-7 | 17 ℓP | 2966 | k^7.5 | 2e7 ℓP | passes |
| Stealthy χ = 0.25 | 1.6e-7 | 29 ℓP | 8623 | k^7.5 | 2e7 ℓP | passes |
| Stealthy χ = 0.4 | 4.9e-8 | 43 ℓP | **19 057** | k^7.5 | 2e7 ℓP | passes |

**Caveats.**
- [guess] Photons are vector waves, not scalars. The consistency argument needs the vector field's couplings to be geometry-consistent too: discrete exterior calculus on the same Voronoi–Delaunay complex is the natural candidate.
- [assumed] η₁ for χ = 0.1 and 0.25 is taken equal to χ = 0.4.
- [assumed] The unit graph uses the Poisson η₁.
- Long-wave behaviour below ka = 0.2 is extrapolated.

## 6. Interpretation

- The question in E57, "order or disorder?", is resolved, and it is a third option. **A random substrate whose couplings are fixed by its own geometry** is direction-free and transparent to long waves. An evenly spread one is more so.
- Nothing needs fine-tuning: CFL couplings are simply "stiffness = facet area / distance, mass = cell volume". This is the discretisation a medium *made of cells* would have.
- The remaining walls for a spatial substrate are now outside the rotation question:
  1. **boosts / rest frame**: Bombelli–Henson–Sorkin; Collins et al. 2004; the E55 Galilean substrate;
  2. a geometry-consistent **vector/tensor** sector: photons, and the tensor texture of E56/E60.

**Status.**

| Claim | Status |
|---|---|
| Stealthy hyperuniform 3D substrate is direction-free (speed, entanglement) | **computed here** |
| CFL random substrates have no long-wave Rayleigh term (Γ ~ k^7.4 down to ka = 0.2) | **computed here** + argument (k⁶ bound) |
| Poisson CFL substrate passes the Crab bound | **computed here**: corrects E57 |
| Naive random graph is ruled out | **computed here** |
| Boosts, vector fields | **open** |

**Catches.**
- (i) The first KPM estimate evaluated the residual's spectral density *at* E_k, where it vanishes identically, because ⟨n|r⟩ = (E_n − E_k)⟨n|k⟩. Fixed by reading the plateau away from the peak.
- (ii) It was then still resolution-limited at small k, which led to the degenerate-pair method.
- (iii) A second-order T-matrix trial was dropped, because resonant denominators near the shell made it unreliable. First-order Born is reported.
- (iv) The cubic dispersion spread was first computed on box shells. Those contain only cubic-equivalent directions at small n, which falsely gives 0. It was replaced by random directions.

**Next.**
1. A Maxwell field on the random Voronoi–Delaunay complex (discrete exterior calculus). Does it keep the k^7 transparency?
2. Boosts.
3. The reason for k^7.4 rather than k⁶.
4. Larger boxes to push below ka = 0.2.

**References.**
- Christ, Friedberg & Lee, Nucl. Phys. B 202, 89 (1982).
- Uche, Stillinger & Torquato, PRE 70, 046122 (2004).
- Batten, Stillinger & Torquato, J. Appl. Phys. 104, 033504 (2008).
- Torquato, Phys. Rep. 745, 1 (2018) (hyperuniformity review).
- Leseur, Pierrat & Carminati, Optica 3, 763 (2016).
- LHAASO Collaboration, Science 373, 425 (2021).
- Jacobson, PRL 75, 1260 (1995).
- Bombelli, Henson & Sorkin, MPLA 24, 2579 (2009).
- Collins et al., PRL 93, 191301 (2004).
- Repo: E52/r57, E57/r62, E55, E56, E60.
