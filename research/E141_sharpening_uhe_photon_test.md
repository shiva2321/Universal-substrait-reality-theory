# E141 — Sharpening the ultra-high-energy photon test: light on the grain, and what decides it

*2026-12-13 · scripts `r147_light_on_the_grain.py`, `r148_sharpening_uhe_photon_test.py` · results `results/r147_*.txt`, `results/r148_*.txt` · figures `figures/r147_*_overview.png`, `figures/r148_*_overview.png` · follows E140 (which assumed the photon slows like the scalar wave) · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question (Shivam)
Take the one real test from E140, ultra-high-energy photons and candidate A (a grain with a rest frame), and sharpen it: simulate light itself on the grain instead of assuming scalar-wave dispersion, then check it against current Auger data and what the coming upgrades can reach.

## Plain summary
- **Light on the grain behaves like the simple wave, only 20 % less slowed.** I put Maxwell's equations on the same random grain (a random cell complex, using discrete exterior calculus). Its short-wavelength slowdown coefficient is β = 0.0339 ± 0.0002, against 0.0426 ± 0.0001 for the scalar wave on the same samples. It is stable, with no runaway modes, and it recovers the speed of light at long wavelengths.
- **At the spacing Jacobson's G needs (about 3.15 Planck lengths) light is slowed by a coefficient η = −0.67.** E140 had −0.83. That is still **45 times** Auger's bound.
- **The test turns out to be on or off, not graded.** The pair-production threshold grows as E³, while the CMB thins out exponentially. So the universe becomes transparent to photons at 10¹⁹ eV for any grain bigger than about 0.2 Planck lengths. Jacobson's grain overshoots that by a factor of about 300. The answer does not depend on the exact slowdown coefficient, the electron's behaviour (unless it cancels the photon's), or the exact spacing.
- **What decides it is cosmic-ray composition.** If space is a rest-frame grain, photons from the ultra-high-energy sources would be roughly **50 times brighter at 10 EeV** (toy estimate, uncertain by a factor of 2). They are excluded today if Einstein's picture already predicts a photon fraction above about **0.03 %** at 10 EeV (band 0.015–0.06 %). A proton fraction of 13–31 % above 10¹⁹·⁵ eV and a mid-range proton-photon yield put the substrate right at today's limit. A 3× better limit excludes it unless protons are rarer than about 10 %.
- **So the next step in the real world is a measurement:** the proton fraction at 10¹⁹·⁵–10²⁰ eV, which AugerPrime's muon-resolving upgrade is built to deliver.

## Method and results

### R1 — Light on the grain (r147)
Maxwell's equations as a discrete theory on a random (Poisson) Delaunay–Voronoi complex in a periodic box:
- the potential A lives on edges, the field B = dA on triangles;
- electric "mass": ⋆₁ = (Voronoi facet area)/(edge length);
- magnetic stiffness: ⋆₂ = (Voronoi edge length)/(triangle area);
- ω²⋆₁A = dᵀ⋆₂dA, with c = 1.

**Checks passed** (N = 1100 points per sample, 4 samples; 8 497 edges, 14 794 triangles and 7 397 tetrahedra per sample):
- Euler characteristic V − E + F − T = 0 on the torus;
- the Voronoi cell volumes sum to the box volume (error 0);
- dd = 0 (max |d₁d₀| = 0);
- shell multiplicities are exactly 12, 24, 16, 12 for light and 6, 12, 8, 6 for the scalar wave;
- long-wave speed is c to the dispersion term;
- all dual lengths are positive (0.0 % negative), as Delaunay duality guarantees, so the operator is positive. A dense N = 300 check shows no negative ω².

**Result** (`results/r147_light_on_the_grain.txt`):

| Quantity | Scalar wave | Light (Maxwell) |
|---|---|---|
| β in 1 − v/c = β(ka)² | 0.0426 ± 0.0001 | **0.0339 ± 0.0002** |
| ratio | | 0.80 |
| spread of 1 − v/c inside a shell (polarisation and direction) | 0.004–0.014 | 0.004–0.014 |

r62's scalar value was 0.0407; the difference is within the range of substrates measured there (0.0365–0.0658) and comes from the smaller box here (ka ≥ 0.6).

### R2 — Allowed grain size today (r148, U1)
Auger (JCAP 01 (2022) 023, arXiv:2112.06773) bounds the photon coefficient at δ_γ,2 > −10⁻⁵⁸ eV⁻², i.e. |η_γ| < 0.0149 at 5σ. This holds only in its alternative scenario, with protons above 10¹⁹ eV (31 % integral proton fraction above 10¹⁸·⁷⁵ eV). In the reference scenario (13 % H) there is no bound, even for δ → −∞.
- Auger varied the photon alone. When the electron shares the substrate's coefficient (r = η_e/η_γ), the threshold shift is (1 − r/4) times as large, so |η_γ| < 0.0149/(1 − r/4).
- With β_γ = 0.034 and η = −2β(a/ℓ_P)², **a_max = 0.47 ℓ_P (r = 0), 0.54 (r = 1), 0.66 (r = 2), 0.94 (r = 3), 1.32 (r = 3.5).** Jacobson's 3.15 ℓ_P is excluded in every row. The bound allows at most about 2–4 field species in Jacobson's G for r ≤ 2, against about 100 in the Standard Model.
- Electrons on the grain have not been simulated; r = 1 is a guess.
- If r reaches 4 the threshold shifts cancel and the test has no power. That needs an electron four times more slowed than the photon.

### R3 — The test is binary (r148, U3)
Smallest |η| that makes the CMB transparent at energy E, defined as the threshold exceeding 10 kT_CMB:

| E (eV) | \|η\| onset | grain a (ℓ_P) | substrate at 3.15 ℓ_P (η = 0.67) is |
|---|---|---|---|
| 6×10¹⁸ | 8.6×10⁻³ | 0.36 | 78× above |
| 10¹⁹ | 1.9×10⁻³ | 0.17 | 361× |
| 2×10¹⁹ | 2.3×10⁻⁴ | 0.06 | 2 900× |

So at ≥10 EeV every grain larger than about 0.2 ℓ_P gives a fully transparent universe, and the result is the same. The photon flux simply jumps by the factor B below.

### R4 — How much brighter would the photons be? (toy, r148 U2)
B(E) = Φ_γ(substrate)/Φ_γ(Einstein) = (1/ℓ_loss + 1/ℓ_γ,GR)/(1/ℓ_loss + 1/ℓ_γ,substrate), for uniformly distributed sources, with photons born where protons interact. ℓ_γ,GR comes from r145 (CMB only; adding the radio background would make B larger). ℓ_loss is the proton energy-loss length at E_p = 10 E_γ, **typed as approximate standard values, uncertain by 2×**.

| E_γ (eV) | ℓ_γ,GR (Mpc) | ℓ_loss(10E) (Mpc) | B |
|---|---|---|---|
| 6×10¹⁸ | 1.6 | 400 | 250 |
| 10¹⁹ | 2.5 | 130 | **53** |
| 2×10¹⁹ | 4.6 | 45 | 11 |
| 4×10¹⁹ | 8.5 | 23 | 3.7 |
| 8×10¹⁹ | 16 | 14 | 1.9 |

Consistency check: Auger's reference scenario shows no photon bound even for δ → −∞, and arXiv:2210.12959 says the mixed-composition prediction sits 1–1.5 orders below the limit. That requires B_max ≲ 10–30. The toy gives 53 at 10 EeV (27 with half the energy-loss length), at the high edge of that range, so the toy is slightly generous.

### R5 — What Einstein must predict for the substrate to be excluded
Using Auger SD-1500 integral limits (95 % CL, arXiv:2210.12959): >10 EeV 1.6 %, >20 EeV 1.2 %, >40 EeV 3.2 %. The substrate is excluded if f_GR(E)·B(E) > limit(E)/X (X = improvement of the limit):

| E | Required baseline f_GR for exclusion today | with l_loss ×2 … ×0.5 |
|---|---|---|
| >10 EeV | **3.0×10⁻⁴** | 1.5×10⁻⁴ … 5.9×10⁻⁴ |
| >20 EeV | 1.1×10⁻³ | 5.8×10⁻⁴ … 2.0×10⁻³ |
| >40 EeV | 8.7×10⁻³ | 5×10⁻³ … 1.4×10⁻² |

f_GR = f_p × φ₁, with f_p the proton fraction above ~10¹⁹·⁵ eV and φ₁ the photon fraction for a pure-proton population. Gelmini et al. (arXiv:0706.2181) give φ₁ = 10⁻⁴ to a few % above 10 EeV for all proton models; nuclei give 2–3× less at the top and less than 10⁻⁵ for iron. The exclusion map is in the middle panel of the r148 figure. Examples (X = 1 / 3 / 10):

| f_p | φ₁ | f_GR | today | ×3 | ×10 |
|---|---|---|---|---|---|
| 0.13 | 10⁻³ | 1.3×10⁻⁴ | allowed | excluded | excluded |
| 0.31 | 10⁻³ | 3.1×10⁻⁴ | excluded | excluded | excluded |
| 0.31 | 10⁻⁴ | 3.1×10⁻⁵ | allowed | allowed | excluded |
| 0.05 | 10⁻³ | 5×10⁻⁵ | allowed | allowed | excluded |

How much a future photon limit improves is a guess here: AugerPrime's added exposure by roughly 1.5–3× (background-free scaling), and a proposed array ten times larger by about 10×. I did not find published photon-sensitivity numbers for GRAND or AugerPrime's radio detector.

## Status
- [computed] β_photon = 0.0339 ± 0.0002 on the Poisson complex. [guess] Same order on the stealthy-hyperuniform substrate and with discrete spinor electrons.
- [computed] Light on a Delaunay–Voronoi complex is stable. The signed and absolute dual stars coincide.
- [computed] The substrate's η at Jacobson's spacing is −0.67, 45× the Auger number. Allowed spacing is 0.5–1.3 ℓ_P for r = 0–3.5.
- [toy] The flux boost B(E), good to about a factor of 2–3: no cascades, no radio background, no source evolution, no magnetic fields.
- **Rest-frame grain at Jacobson's spacing: ruled out if f_GR(>10 EeV) exceeds about 3×10⁻⁴ (band 1.5–6×10⁻⁴). Open otherwise. The decisive quantity is the proton fraction at 10¹⁹·⁵–10²⁰ eV.**

## Caveats and an unresolved point
- **My transparency onset and Auger's published edge differ.** I find the universe transparent at 10 EeV for |η| above 2×10⁻³. Auger quotes its edge at |η| = 0.015. Their scan grid is in decades and their photon spectra include cascade photons, which I did not model, so I cannot tell where their actual edge lies. This does not change the verdict at Jacobson's spacing, where |η| = 0.67.
- **Limits are integral fractions** used here at single energies. A proper test needs the full flux model (CRPropa/EleCa with LIV), which this toy does not replace.
- **The photon was simulated on a Poisson complex with 4 samples of 1 100 points**, fitted through ka = 0.6–1.2. The β for a stealthy substrate (E59) was not remeasured for light.

## What it means for the theory
The rest-frame grain (A) now has a sharp, falsifiable consequence that depends on one external quantity, and on nothing the theory can adjust (spacing, β, the electron). Either the highest-energy cosmic rays have too few protons to show the photons, or A is excluded. This is stronger than E140's "conditional on protons" because it says exactly how many protons, and what the upgrades need to reach.

## References
- Pierre Auger Collaboration, JCAP 01 (2022) 023, arXiv:2112.06773 (LIV bounds, scenarios).
- Pierre Auger Collaboration, arXiv:2210.12959 (photon limits, Table 1).
- Gelmini, Kalashev & Semikoz, arXiv:0706.2181 (GZK photons above 10 EeV).
- Galaverni & Sigl, PRL 100, 021102 (2008) (pair-production kinematics with LIV).
- Hirani (2003), Desbrun et al. (2005) (discrete exterior calculus).
- E140, E59, E57, E80.
