# E82 — Do waves on a causal set "swerve"? The smeared wave equation heats waves, and only a huge nonlocality length stops it

*2026-12-13 · script `r87_wave_swerve_causal_set.py` · results `results/r87_wave_swerve_causal_set.txt` (cache `results/r87_wave_swerve_causal_set_data.pkl`, `--replot` rebuilds in seconds, full run about 12 min on 4 cores) · figure `figures/r87_wave_swerve_causal_set_overview.png` · block E80–E89 · follows E80 and E81 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question (Shivam, via the coordinator)
Candidate B is a substrate of points scattered at random in spacetime (a causal set). It has one light cone by symmetry, but E81 could only estimate its known cost, "swerves" (random momentum kicks that add up), with a dimensional guess that overshoots the measured limit by about 118 orders. Put the question to a wave instead of a particle: does a wave on a random sprinkling drift, spread or get scrambled, and how fast?

## Plain summary
- **Yes, a wave on a causal set is disturbed, and the disturbance is heating, not a gentle sideways push.** I sprinkled points at random in 1+1 dimensions and evolved a wave packet with the standard causal-set wave operator (the smeared Benincasa–Dowker d'Alembertian), one point at a time, using only the past. The packet itself survives (its overlap with the exact packet stays near 1), but the field **around** it grows exponentially, at a rate κ ≈ 1.17 ε^1.5 per Planck-like length. ε is the smearing: small ε means the operator looks far out in space and time (nonlocality length ℓ_k = ℓ/√ε).
- **Making ε small helps, but the rate never reaches zero** and falls only as ε^1.4 to ε^1.5 (fit 1.43 ± 0.08 over the eight values ε = 0.018–0.2; nine ε values in all, three random sprinklings each).
- **It does not switch off for long waves.** From wavenumber 0.48 down to 0.015 (a factor 32) the rate stays between 0.020 and 0.033. So very long waves, like light, are hit just as hard as short ones in this toy.
- **The scrambled power piles up at long wavelengths** (median 85 % at |k| < 0.5, centred on k = 0, width about 0.2). Average momentum shift is zero, the spread grows. That is the wave version of a swerve: no preferred direction, random growth.
- **The average is perfect, the fluctuation is the problem.** The operator reproduces the ordinary wave operator exactly on average, at every ε (proved in 2D, and in 3+1 D to 1 %). The trouble is the scatter around that average, which comes from a Lorentz-invariant sprinkling having infinitely many "far-away near-light-cone" ancestors. In 2D their noise grows like the log of the depth; in 3+1 D it grows as a power (std ∝ T^1.2–1.3 over the range tested).
- **What it means for A versus B [guess, from a 2D toy].** Keeping a wave stable across the age of the Universe would need ε ≲ 10⁻⁴¹, i.e. a nonlocality length of about 3×10²⁰ Planck lengths (4×10⁻¹⁵ m, energy scale about 50 MeV). Collider-type tests of locality already reach about 2×10⁻¹⁹ m. So the toy is off by a factor of about 2×10⁴ in length. **B's selling point, "no tuning", is gone: it also needs one large ratio (about 10²⁰), the same size as the 10⁻²³ species tuning that hurts A.** Neither candidate wins, and this does not by itself rule B out, because the toy is 1+1 D, scalar and retarded.

## Method (r87)
- **Operator.** In 2D, B_ε φ(x) = 2ερ[−φ(x) + Σ_{y≺x} W(n_y) φ(y)], with n_y the number of points between y and x, and W(n) = ε[2(1−ε)ⁿ − 4nε(1−ε)ⁿ⁻¹ + n(n−1)ε²(1−ε)ⁿ⁻²]. The equation B_ε φ = 0 then gives the retarded rule φ(x) = Σ W(n_y) φ(y), computed with a Fenwick tree in numba. Density ρ = 1, so the discreteness length is 1.
- **Set-up.** A right-moving Gaussian packet (σ = 30, wavenumber 0.12) is given exactly on the first slab (t from −20 to 0), then evolved over the future cone of its support (75 000–130 000 points per sprinkle, three seeds per setting).
- **Scrambling measure.** s(t) = rms of (field − best multiple of the exact packet) / rms of the packet on a time slab, point by point and after averaging in x-bins of width 12 (the two agree, so it is not point-sampling noise). κ is the slope of ln s for t ≥ 30.
- **Checks.** Mean operator (P0), one-step noise vs depth (P1), frequency and slab depth (P3), spectrum by non-uniform Fourier transform (P4), 3+1 D one-step noise (P5).

## Results

**P0. The mean is exact [proved, computed].**
- 2D: Σ_n W(n) = 0, and the expected number of ancestors with n points between is ln(ρL²/2) − ψ(n+1). So the mean of Σ W(n_y) on a constant is −Σ W ψ(n+1) = 1.000000000000 for ε = 0.5, 0.2, 0.1, 0.05, 0.02. That is exactly what B_ε 1 = 0 requires.
- 3+1 D: the exact mean of the smeared operator on cos(κz), from a hyperboloid integral (Bessel K₁), equals ε^(−1/2) times the ordinary wave operator for the prefactor 4/√6. The correct smeared prefactor is therefore √ε·4/√6 = 4/(√6 ℓ_k²) with ℓ_k = ℓ ε^(−1/4). With it the mean is the wave operator to 0.4–1.2 % (the residue is the nonlocal form factor). So the weights I used for the 3+1 D noise test reproduce the known coefficients (1, −9, 16, −8 at ε = 1).

**P1. One-step noise in 2D [computed].** Noise V = Σ W(n_y) − 1 on a constant has mean 0 (−0.016, −0.012, +0.006) and variance growing like ln D with the depth D of past collected: for ε = 0.1, 0.26, 0.35, 0.50, 0.61, 0.74, 0.82 at D = 5…160. Var V ∝ ε^1.42, so the noise per point scales as ε^0.71.

**P2. Retarded evolution [computed].**

| ε | κ per ℓ (mean ± s.e.m., 3 seeds) | time for scrambled = packet |
|---|---|---|
| 0.3 | 0.201 ± 0.006 | 2 |
| 0.2 | 0.100 ± 0.005 | 6 |
| 0.14 | 0.061 ± 0.003 | 6 |
| 0.1 | 0.041 ± 0.005 | 14 |
| 0.07 | 0.0204 ± 0.0008 | 18 |
| 0.05 | 0.0128 ± 0.0029 | 42 |
| 0.035 | 0.0075 ± 0.0023 | 34 |
| 0.025 | 0.0049 ± 0.0018 | 82 |
| 0.018 | 0.0039 ± 0.0009 | not reached by t = 240 |

Fit κ = A ε^p over ε ≤ 0.2: p = 1.43 ± 0.08. With p fixed to 1.5, κ = 1.17 ε^1.5. The same law holds point-level and coarse-grained, so the scrambling is real long-wavelength field, not UV noise.

**P3. Wavelength and slab depth [computed].** At ε = 0.07, κ = 0.025 (k0 = 0.015, one seed), 0.033 ± 0.006 (0.03), 0.027 (0.06), 0.020 (0.12), 0.022 (0.24), 0.022 (0.48). No fall at long wavelength. Changing the initial slab depth from 10 to 40 changes κ by about 1.5×, consistent with the logarithmic depth dependence in P1.

**P4. Spectrum [computed].** The scrambled part has a median 85 % of its power in |k| < 0.5, only 28 % within 0.1 of the packet's k0, mean k = 0.00, width about 0.2. It is a random long-wavelength field.

**P5. Three space dimensions, one step [computed + known].** In 3+1 D the standard deviation of the bracket on a constant grows with depth T (3 to 8) as T^1.2–1.3, against a logarithm in 2D. At T = 8 the B_ε noise is 13–15 ε^1.5 (T/ℓ) ℓ⁻² for ε = 0.3, 0.1, 0.03. This matches the known fact that a point in a Lorentz-invariant sprinkling has infinitely many near-light-cone ancestors (Bombelli–Lee–Meyer–Sorkin 1987).

## What this means for A versus B (all [guess]: a 2D toy extended to the real world)
- If the 2D law κ = 1.17 ε^1.5/ℓ held with ℓ = ℓ_P, then requiring that wave energy not grow by more than a factor e over 13.8 Gyr (8×10⁶⁰ ℓ_P) gives ε ≲ 1.4×10⁻⁴¹ and ℓ_k = ℓ ε^(−1/2) ≳ 2.7×10²⁰ ℓ_P = 4.3×10⁻¹⁵ m.
- A nonlocal wave operator with that length alters propagation at energies about ħc/ℓ_k, i.e. around 50 MeV. Collider-type tests of locality reach about 2×10⁻¹⁹ m, so the toy asks for ℓ_k about 2×10⁴ times too long.
- A cruder 3+1 D point-noise comparison (std taken linear in T, which is over-strict) asks for ℓ_k ≳ 6×10⁻¹⁶ m for visible light and ≳ 8×10⁻²⁰ m for 1 TeV gamma rays. The pattern is the same: low-frequency waves set the bound.
- **Bottom line.** The smearing that makes the average exact does not make the fluctuation small unless the nonlocality length is far above the spacing. So B also carries a large dimensionless number, about 10²⁰ in this toy. A's is a tuning of 10⁻²³ in species speeds (E80), plus the one-loop leak (E160). **Both survivors need one tiny number; the toy does not pick a winner.**

## What this does NOT show
- It is 1+1 D, scalar and retarded. A 3+1 D evolution is too large for this container. The 3+1 D numbers above are one-step noise only.
- Photons are derivative-coupled (a constant potential is pure gauge). The k ≈ 0 growth seen here may be a property of a non-derivative scalar and may not appear for gauge fields. Not tested.
- Other regularisations (a different operator, a finite-volume or non-retarded solution, a sprinkling that is not Poisson) could behave differently. The literature on causal-set field theory uses the ensemble average, where the mean is exact; swerves are exactly the fluctuation effect.
- Only 3 seeds per setting (errors are standard errors of 3 numbers; the exponent 1.43 ± 0.08 is from a weighted fit with a 10 % error floor). Growth rates depend weakly (logarithmically) on box depth, so extrapolating the 2D law to cosmic distances could change the numbers by a factor of several.
- The result concerns waves; Dowker–Henson–Sorkin and Kaloper–Mattingly (k ≲ 10⁻⁶¹ GeV³) concern point particles. I did not convert κ into a swerve coefficient k, because the heating here is not a steady momentum diffusion.

## Status of claims
[proved] weight sum rules and the exact 2D mean. [computed] the 3+1 D mean to 1 %, the 2D growth law, its independence of wavelength, the spectrum, the noise-versus-depth scalings. [established] infinite valency of causal sets. [guess] every number in the "What this means" section.

## Next
1. A 3+1 D evolution (needs a larger machine or a smarter neighbour search), to get κ(ε) in the real dimension.
2. Repeat with a gauge field on the causal set (derivative-coupled), to see whether the k ≈ 0 growth survives.
3. A non-retarded (global) solution of B_ε φ = 0, and the finite-volume version.
4. Until then A versus B stays open; the deciding observations are still the proton fraction above 10¹⁹·⁵ eV (A, E141) and dark-energy steadiness (B, E140).
