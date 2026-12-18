# E57: Is the substrate the same in every direction? A random substrate (agenda Q2) (2026-12-13)

*A stand-alone notebook entry, like E52–E56. It was written as a new file because the parallel threads were told to write new files only. To merge it, append it to `LAB_NOTEBOOK.md` and add a row to the index.*

**Question (agenda Q2; the owner asked to run Q1–Q3 "all 3 simultaneously"):** E52 found that on a cubic lattice the entanglement area coefficient η, and so Jacobson's G = 1/(4ħη), depends on the direction of the horizon: (110) is 16 % higher and (111) is 27 % higher. Does a *random* substrate (points scattered at random, as in a causal set) remove that direction dependence?
- Measure η against the cut direction and the wave speed against the direction of travel.
- Measure how fast any leftover anisotropy shrinks with size.
- Compare the results with experimental bounds.

**Files:**
- Script: [`r62_isotropy_random_substrate.py`](r62_isotropy_random_substrate.py)
- Results: [`results/r62_isotropy_random_substrate.txt`](results/r62_isotropy_random_substrate.txt)
- Data cache: `results/r62_isotropy_random_substrate_data.npz`
- Figure: ![r62](figures/r62_isotropy_random_substrate_overview.png)
- The full run takes about 23 min on 4 cores (numpy, scipy, matplotlib). `--replot` rebuilds the report and figure from the cache in a few seconds.

Status labels: **[established]** published physics · **[computed here]** a number from r62 · **[assumed]** put in by hand · **[guess]** an untested conjecture.

---

## Verdict in one paragraph

**Rotations: PASS.** On a random substrate the direction dependence is gone.
- The long-wavelength wave speed is *exactly* isotropic in every sample.
- The short-wave dispersion is the same in all directions to 0.5 %.
- The area coefficient η shows no direction dependence: χ² = 30.7 for 32 degrees of freedom, p = 0.53. The cubic lattice is 27 % off.
- The cusp of the square lattice is disfavoured at 2.6σ.
- The only leftover is position noise, which shrinks with size. Every isotropy bound is passed by more than 25 orders of magnitude.

**Disorder: KILL for a Poisson substrate at the Planck spacing.** The randomness that removes the directions also scatters short waves, the way fog scatters light (Rayleigh, Γ ∝ k⁴).
- Jacobson's formula ties the spacing to G and to the number of fields. With the Standard Model's ~100 field degrees of freedom the spacing is a ≈ 3 ℓP.
- At that spacing, PeV photons from the Crab Nebula would be scattered within 27 pc. LHAASO sees them from 2 kpc away.
- A crystal fails on direction, and a Poisson gas fails on scattering.
- The window left open is a random substrate whose points are *evenly* spread (locally ordered or hyperuniform). A 2D test cut the scattering ~40×, which puts that version on the borderline. That window is the next question.

**Boosts: NOT TESTED.** Any spatial substrate has a rest frame.

## 1. Set-up

- **Field:** a free scalar on N random points in a periodic box (torus). Lattice units: density 1, so the mean spacing a = 1, and ħ = 1.
- **Neighbours:** Delaunay. Two choices of coupling:
  - **unit graph:** stiffness 1 per bond and mass 1 per site (the naive random graph);
  - **CFL** (Christ, Friedberg & Lee 1982): bond stiffness = (Voronoi facet area)/(bond length) and site mass = Voronoi cell volume. This is the finite-volume Laplacian, and the wave speed is c = 1.
- **Lloyd-20 (2D):** Poisson points moved 20 times to their cell centroids. This gives a more evenly spread random set with small-k structure factor S ≈ 0.82 (Poisson: 1).
- **Entanglement:** Gaussian ground-state entropy of half the torus between two parallel cuts with integer normal n, so the total cut area is 2L^(d−1)|n|. This is the same routine as r57 [computed here]. The CFL masses are absorbed by φ′ = M^½ φ, which does not change the entropy of a set of sites.
- **Reference:** the square/cubic lattice with the same code. It reproduces E52 exactly: η(θ)/η(0) = 1.103, 1.120, 1.111.

## 2. Results

### W1. Long-wavelength wave speed [computed here]

The homogenised stiffness tensor D comes from an exact corrector solve on the torus. The speed² along n is n·D·n.

| | 2D, N = 400 → 25 600 | 3D, N = 343 → 8000 |
|---|---|---|
| Unit graph, anisotropy of D | 8.5 % → 1.0 % | 8.3 % → 1.9 % |
| Fit | 1.43 N^−0.498 | 1.43 N^−0.493 |
| CFL weights | 0 (≤ 1e-15, rounding) in every sample | same |

**Why the CFL result is exactly 0 [exact identity].**
- Over any Voronoi tessellation, Σ_facets (A/l) e eᵀ = V · 1.
- Every closed cell has Σ A n = 0, so linear fields are exact solutions and the corrector vanishes.
- So the long-wavelength speed is isotropic *sample by sample*, not only on average.
- The naive graph is isotropic only on average, with central-limit noise ∝ N^−½.

### W2. Short waves: dispersion and scattering [computed here]

These come from the exact spectrum, by projecting plane waves e^{ik·x} onto the eigenmodes.

**Dispersion:** 1 − ω/ck = β(ka)².

| Substrate | β by direction class | Spread |
|---|---|---|
| 2D Poisson | 0.0658 / 0.0656 / 0.0655 | 0.5 % |
| 3D Poisson | (100)-like 0.0406, (111)-like 0.0408 | 0.5 % |
| 2D Lloyd | 0.0364 (all classes) | 0.3 % |
| Square lattice (reference) | 1/24 (axis) vs 1/48 (diagonal) | a factor 2 |
| Cubic lattice (reference) | (100) vs (111) | a factor 3 |

**Scattering by the disorder:**
- 3D Poisson: Γ ∝ k^4.13±0.04 over ka = 1.2–2.5, against Rayleigh's k⁴. With the k⁴ law fixed, **Γ = 0.0085 c k⁴ a³**. The same value comes out at N = 4096 and N = 2744.
- 2D Poisson: k^4.15 against Rayleigh's k³. The range ka = 0.7–1.7 is not yet asymptotic in 2D.
- Lloyd-20 against Poisson at the same k (2D): Γ ratio 0.013 at k = 1.2 and 0.026 at k = 1.5. The Lloyd values sit near the resolution limit, so they are upper bounds.
- Γ has no direction dependence beyond noise.
- Only rates above 3× the level spacing are used. Lower k cannot be resolved at these sizes.

### E1. 2D area coefficient against cut direction [computed here]

Set-up: m² = 0.04, as in E52; 9 directions; L = 30 (12 samples), 45 (8), 60 (6) and 80 (3).

- **Ensemble mean is flat.** η(θ)/⟨η⟩ at L = 60 lies between 0.976 and 1.023 at all 9 angles. The pooled test gives χ² = 30.7 for 32 dof, p = 0.53. The square lattice is 10–12 % off at every tilted angle.
  - The noise model is σ_L/√|n| per cut, with σ_L taken from all cuts at that size. The raw 3–12-sample standard deviations were too erratic to use as error bars: a first pass gave χ² = 57 for 8 dof purely from one under-estimated error.
- **Noise of one cut**, scaled to a |n| = 1 cut: σ_L = 9.6 %, 7.9 %, 6.7 % and 5.1 % for L = 30, 45, 60 and 80, about ∝ L^−0.6. Independent boundary pieces would give L^−½.
- **Two parallel cuts of the same direction** differ by about as much: 9.7, 7.7, 7.7 and 7.4 %. The flattening at L = 80 comes from only 6 pairs, with heavy tails (single pairs reach 30 %).
- **Reading:** the within-sample variation is *position noise* (which random sites happen to sit at the cut), not a direction dependence.
- The mean η = 0.0616 is within 1 % of the square lattice's 0.0623 at equal density.

### E2. 3D cuts at L = 16, m² = 0.25 [computed here]

| | (100) | (110) | (111) |
|---|---|---|---|
| Cubic | 1 | 1.176 | 1.302 |
| Random, 4 samples | 1 | 1.018 ± 0.014 | 1.023 ± 0.013 |

- For comparison, E52's massless cubic values were 1.157 and 1.268.
- Random noise: 3.7 % across the 11 orientations and 6.3 % between two positions of the same cut.
- η(random)/η(cubic, 100) = 1.09 at equal density.

### E3. Wavy cut: is there a cusp? [computed here]

Set-up: a band bounded by y = y₀ + h sin(2πx/L + φ) on a 60² torus. For each sample, 4 phases and both signs of h are averaged; 6 random samples.

| | Linear coefficient (cusp) | Quadratic coefficient |
|---|---|---|
| Square lattice | 0.230 (E52: 0.243) | — |
| Random | 0.074 ± 0.061 | 0.0089 ± 0.0102 |
| Smooth area law, 2ηπ²/L | — | 0.0201 |

- The random substrate is 2.6σ below the square lattice's cusp and consistent with the smooth law. This **favours** a smooth area law but is not decisive.
- **Every single cut carries ~0.4 nats of site noise.** The area law of a random substrate is smooth on average but grainy cut by cut.

## 3. Comparison with measurements

The photon is treated as a substrate wave with spacing a. ℓP = 1.616e-35 m.

| Test | Bound | Random substrate | Verdict |
|---|---|---|---|
| Light-speed anisotropy in the lab | \|δc/c\| < ~1e-18 (Nagel et al. 2015) | CFL: 0. Unit graph: 0.7 N^−½ ≈ 3e-49 for a 1 cm cavity at a = ℓP | PASS by ~31 orders |
| Direction-dependent G | \|α̂₂\| < 1.6e-9 (Shao et al. 2013) | Ensemble η isotropic. Patch noise ≈ 1.4 a/ℓ for a patch of side ℓ: ~2e-35 for 1 m | PASS by ~26 orders (the cubic lattice's 27 % fails by 8) |
| Time of flight, quadratic | E_QG,2 > 6e-8 E_P (LHAASO, GRB 221009A) | v_g = c[1 − 3β(ka)²], so E_QG,2 = 3.5 (ℓP/a) E_P | PASS unless a > 6e7 ℓP |
| Time of flight, linear | E_QG,1 > 10 E_P | No odd powers of k (parity-symmetric ensemble) | PASS |
| **Scattering (photon survival)** | ≥ 1.1 PeV photons from the Crab at ~2 kpc (LHAASO 2021) | Mean free path = 1/(B k⁴ a³) with B = 0.0085: 0.93 kpc at a = ℓP | **Needs a < 0.77 ℓP** |

**Jacobson self-consistency closes the scattering loophole** [computed here + assumed].
- G = 1/(4ħ N_s η₁/a²), with η₁ ≈ 0.026 per scalar. This is approximate: E52's massless cubic value times this script's random/cubic ratio. Then **a = ℓP √(4 N_s η₁)**:

| Field content | Spacing a | Crab mean free path | Result |
|---|---|---|---|
| N_s = 1 | 0.32 ℓP | 27 kpc | survives |
| N_s = 10 | 1.0 ℓP | 0.86 kpc | killed |
| N_s = 100 (Standard-Model-like) | 3.2 ℓP | 0.027 kpc | killed: survival e^−74 |

- The kill threshold is N_s > 5.7.
- **Robustness:** the bound on a scales as B^−⅓. A factor 10 error in B moves it by 2.2×. A factor ~100 would be needed to rescue N_s ≈ 100.
- **Locally ordered substrate:** apply the 2D Lloyd reduction to 3D (×0.026 in B) [guess]. Then a < 2.6 ℓP and the threshold becomes N_s > 65: **borderline**.
- [guess] The photon is a vector wave, not a scalar. Rayleigh scattering on the same disorder should have a B of the same order.
- [assumed] An elastically scattered photon is lost from a point source. At a mean free path far shorter than the distance, the Crab would be a diffuse, delayed glow, not the point source LHAASO sees.

## 4. Interpretation

1. **The direction problem of E52 is a problem of crystals, not of discreteness.**
   - A random substrate gives Jacobson's step 3 (one η for every horizon direction) in the ensemble.
   - With CFL couplings it also gives an exactly isotropic light cone at long wavelength, sample by sample.
   - The agenda's two kill criteria for Q2 are not met: the direction dependence is far below α̂₂, and sample noise does not make G lumpy at any measurable scale.
2. **But randomness has its own price.** Order versus disorder is a genuine dilemma for a Planck-spacing substrate:
   - a crystal gives anisotropy (E52, and the audit's light-speed result);
   - a Poisson gas gives Rayleigh scattering that the PeV sky rules out once Jacobson fixes a ≈ 0.3√N_s ℓP.
3. **The surviving option is "random but even".**
   - A point set with no long-wavelength density fluctuations is *hyperuniform*. Stealthy hyperuniform media are known to be transparent below a cutoff while statistically isotropic (Leseur, Pierrat & Carminati 2016) [established in optics].
   - Lloyd relaxation, which is only partly hyperuniform, already cut Γ ~40–75× in 2D.
   - [guess] Fully stealthy hyperuniform 3D point sets would remove single scattering of long waves entirely. That is the computation to do next.
   - Caveat: Lloyd sets in 2D tend toward small hexagonal grains. Isotropy is then an average over grains [guess, not checked here].
4. **Boosts are the next wall.**
   - Any spatial point set picks a rest frame. Only a Poisson sprinkling of *spacetime* (a causal set) is boost-invariant in distribution: Bombelli, Henson & Sorkin's theorem.
   - Loop corrections generically turn Planck-scale frame dependence into large low-energy effects unless a symmetry protects it (Collins et al. 2004).
   - The Q1 thread (E55) found that a fluid substrate must be Galilean, with a hidden rest frame. So the substrate's rest frame must be hidden from the PPN α₁ and α₂ tests and from matter-sector Lorentz tests. E56's uniaxial-texture anisotropy is constrained by the same α̂₂-type bounds.

## 5. Status

| Claim | Status |
|---|---|
| CFL random substrate: long-wavelength speed exactly isotropic per sample | **computed here** (and an exact identity) |
| Random substrate: dispersion β the same in all directions | **computed here** (0.5 %) |
| Random substrate: η independent of horizon direction | **computed here** (p = 0.53; cubic +27 %) |
| No cusp in the area law | **computed here**, favoured at 2.6σ against the square lattice's cusp, not decisive |
| Isotropy bounds (lab c, α̂₂, time of flight) | **passed** by > 25 orders |
| Poisson substrate with Jacobson spacing and Standard-Model content | **ruled out** by Crab PeV photons (needs B within ~100× and scalar → photon [guess]) |
| Hyperuniform random substrate | **open**: borderline from the Lloyd test, full test not done |
| Boost invariance | **open**: not tested; a spatial substrate has a rest frame |

**Catches during the work.**
- (i) The CFL corrector solve ran 100 000 conjugate-gradient iterations, because its right-hand side is zero to rounding and only a relative tolerance was set. Fixed with an absolute tolerance.
- (ii) Plane-wave projections cast a 6400² matrix to complex on every wave vector. Fixed by projecting the real and imaginary parts separately.
- (iii) The first full run lost its data because `results/` did not exist when saving. Fixed, and sections are now cached and seeded separately.
- (iv) A first χ² test (57 for 8 dof) was inflated by one tiny 6-sample error bar. It was replaced by the pooled noise model.
- (v) The first wavy-cut test was noise-dominated (linear term 0.08 ± 0.16). It was redone with 8 phase/sign versions per sample.

**Next steps.**
1. Stealthy-hyperuniform 3D substrate (collective-coordinate optimisation): Γ(k) and η(θ). This is the decisive test of the surviving option.
2. A vector (Maxwell-like) field on the random complex, to replace the scalar → photon [guess].
3. Boosts: entanglement of a moving cut, or a causal-set version (r19, r24).
4. Larger 2D sizes for the position-noise scaling (L = 80 had 3 samples).

**References.**
- Jacobson, PRL 75, 1260 (1995).
- Christ, Friedberg & Lee, Nucl. Phys. B 202, 89 (1982) (random lattice field theory).
- Bombelli, Henson & Sorkin, Mod. Phys. Lett. A 24, 2579 (2009), [gr-qc/0605006](https://arxiv.org/abs/gr-qc/0605006).
- Collins, Perez, Sudarsky, Urrutia & Vucetich, PRL 93, 191301 (2004), [gr-qc/0403053](https://arxiv.org/abs/gr-qc/0403053).
- Leseur, Pierrat & Carminati, Optica 3, 763 (2016), [arXiv:1510.05807](https://arxiv.org/abs/1510.05807).
- Nagel et al., Nat. Commun. 6, 8174 (2015).
- Shao et al., CQG 30, 165019 (2013), [arXiv:1307.2552](https://arxiv.org/abs/1307.2552).
- LHAASO Collaboration, PRL 133, 071501 (2024), [arXiv:2402.06009](https://arxiv.org/abs/2402.06009) (GRB 221009A).
- LHAASO Collaboration, Science 373, 425 (2021) (Crab Nebula above 1 PeV).
- Srednicki, PRL 71, 666 (1993).
- Peschel (2003).
- Repo: E52/r57 (cubic anisotropy), r14, r19, r24, E55, E56, audit (light-speed anisotropy of the lattice).

---

### Correction (2026-12-13, from r64 / E59)

The "KILL (disorder)" verdict above does **not** stand for the CFL (Voronoi-weighted) Poisson substrate.

**What went wrong.** The scattering rate Γ = 0.0085 c k⁴ a³ was measured only at ka = 1.2–2.5 and then extrapolated with Rayleigh's k⁴ law to PeV photons (ka ~ 1e-13).

**What r64 found.** A golden-rule method that is not limited by the box's level spacing reaches ka = 0.2. There, Γ/k⁴ keeps falling, and Γ ∝ k^7.4.
- Reason: with CFL couplings, every cell has exactly the identity long-wave stiffness, and the total mass equals the total volume. So no white-noise disorder survives at order k².

**Corrected numbers.**
- Even assuming a hidden k⁴ term as large as the smallest-k value allows, the Crab permits a < 6.3 ℓP, that is N_s up to ~380. That is more than the ~100 needed. The substrate **passes**.
- The kill holds for the **naive random graph** (unit bonds and masses), whose Rayleigh coefficient is ~0.12–0.17 (not 0.0085): N_s < ~1.

The order/disorder "dilemma" in section 4 is therefore replaced by: **geometry-consistent couplings make a random substrate both isotropic and transparent.** An evenly spread (stealthy hyperuniform) substrate is better still (E59).

### Check (2026-12-13): square-lattice cuts through sites

The agenda thread raised a question: in the square-lattice reference, cuts with p+q even (for example (1,1)) pass through a row of sites. Those sites are put on one side by the small offset (1e-3, 3e-3).

The check recomputed η on the 60² torus (m² = 0.04) in three ways:
- with the tied sites on one side;
- with them on the other side;
- with the cut moved half a layer.

For every orientation, (1,0), (1,1), (3,1) and (2,1), η agrees to 1e-13, and each half contains 1800 sites. Either way the cut is a staircase with the same bonds crossing it.

So the square-lattice ratios 1.103 / 1.120 / **1.111** in E57 (and E52) are **unaffected**.
