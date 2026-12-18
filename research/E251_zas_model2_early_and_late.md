# E251 — Zwane–Afshordi–Sorkin "Model 2" through the early and late tests: about 1 in 10⁷ at best

*2026-12-14 · thread "Build a dark-energy model for version B" · script r256 (`research/r256_zas_model2.py`, shared library `lam_bench.py`, `late_data.py`) · results `results/r256_zas_model2.txt`, figure `figures/r256_zas_model2_overview.png` · block E250–E259 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question
E184 said: run the published variants of everpresent Λ through the early-universe test. Zwane, Afshordi and Sorkin (2018, arXiv:1703.06265) built "Model 2", where the dark-energy share is a smooth random function of ln a. Does a history from this process pass the nucleosynthesis, CMB and low-redshift tests, and how often?

## Plain summary
- **No setting of Model 2 passes everything often.** The best random-history success rate is **1.8 × 10⁻⁸** (amplitude α̃ = 0.4, coherence μ = 3), using the lenient early limits and the "within 30 % of constant at z = 0.25 to 1.5" rule. With the real supernova + DESI shape test instead of the 30 % rule it is about **7 × 10⁻⁸** (at the authors' own best-fit values). So roughly **1 history in 10⁷** looks like ours.
- **At the authors' own best-fit values** (α̃ = 0.8824, μ = 0.9804) the pieces are: early limits 5.8 × 10⁻⁴, strict early limits (two nucleosynthesis epochs, tight CMB) 1.4 × 10⁻⁵, *quiet at every step* 7.5 × 10⁻¹⁵, late steadiness 3.4 × 10⁻⁶. Their fit is one lucky seed, and the seed is part of the fit; it is not a prediction of the process.
- **Why it sits there.** A small amplitude helps early but then Ω_Λ ≈ 0.69 today becomes rare (at μ = 10 the chance falls from 3.6 × 10⁻³ to 1.1 × 10⁻⁷ when α̃ goes from 0.3 to 0.15). A long coherence helps late steadiness but costs the early epochs. The two demands never meet.
- **Agrees with the authors' later experience.** Das et al. (arXiv:2307.13743) report that fits of Model 2 to Pantheon+SH0ES and Planck do not converge: the chains run to α̃ < 0.1 (no dark-energy dynamics) or to Ω_m > 0.9. That is what a process that mostly fails does when forced to pass.

## What was done
- Process: Ω_de(λ) = tanh Ω̂(λ), λ = ln a, Ω̂ a stationary Gaussian process with ⟨Ω̂(λ) Ω̂(λ′)⟩ = α̃² exp(−μ (λ − λ′)²/2). I sample it with a Fourier-feature construction (period 80 in λ); the kernel matches the formula to 10⁻⁴ (check at Δλ = 0, 1, 3: 0.7786, 0.4769, 0.0094).
- Tests, written once and used for every entry of this block (limits in E250):
  - *L1* nucleosynthesis: average |H/H_std − 1| < 0.025 over the window; CMB: sound-horizon-weighted |H_std/H − 1| < 0.00435.
  - *L2*: |Ω| < 0.05 at both nucleosynthesis epochs and the CMB weighted average < 0.0018.
  - *L3*: |Ω| < 0.05 at every step of both windows.
  - Late: Ω_Λ(today) in 0.65 to 0.72; ρ_Λ(z)/ρ_Λ(0) within 30 % of 1 at z = 0.25, 0.5, 1, 1.5; mean |Ω| < 0.02 for z = 9 to 49.
- Rare events (10⁻⁸) are found by **subset simulation** (a chain of nested conditioned samples, 20 000 per level, median of 3 runs). Check against brute force: α̃ = 0.5, μ = 0.98, early L1: subset 2.20 × 10⁻³, brute force 1.85 × 10⁻³ (7396 hits); α̃ = 0.8824, late: 3.88 × 10⁻² vs 3.80 × 10⁻²; α̃ = 0.5, μ = 0.2, late: 2.59 × 10⁻² vs 2.56 × 10⁻².
- The process is a function of ln a only, so the early and late parts are almost independent for μ ≥ 1 (correlation e^{−μΔλ²/2} ≈ 0.07 across the gap a = 10⁻³ to 10⁻² at μ = 1, less for larger μ), and I multiply them.

## Results (probability that one random history passes; median of three runs)

| α̃ | μ | early L1 | early L2 | early L3 | Ω_Λ today only | late (30 %, z<50) | **joint L1** |
|---|---|---|---|---|---|---|---|
| 0.3 | 3 | 7.0e-3 | 2.5e-4 | 1.6e-13 | 3.6e-3 | 2.8e-6 | 1.6e-8 |
| 0.4 | 3 | 4.0e-3 | 9.4e-5 | 1.3e-15 | 1.5e-2 | 7.1e-6 | **1.8e-8** |
| 0.3 | 10 | 1.2e-2 | 4.2e-4 | 0 | 3.6e-3 | 1.3e-6 | 1.1e-8 |
| 0.5 | 3 | 2.7e-3 | 6.5e-5 | 6.5e-17 | 2.7e-2 | 8.7e-6 | 9.5e-9 |
| 0.8824 | 0.98 | 5.8e-4 | 1.4e-5 | 7.5e-15 | 3.8e-2 | 3.4e-6 | 2.0e-9 |
| 0.2 | 10 | 2.5e-2 | 1.2e-3 | 3.7e-17 | 5.3e-5 | 6.6e-8 | 1.6e-9 |
| 0.15 | 10 | 4.5e-2 | 2.7e-3 | 6.5e-14 | 1.1e-7 | 2.7e-10 | 1.8e-11 |
| 1.5 | 0.98 | 2.0e-4 | 7.5e-7 | 0 | 3.0e-2 | 1.1e-6 | 1.5e-10 |

Best joint L2 (strict early): 9.6 × 10⁻¹⁰ (α̃ = 0.3, μ = 10). Best joint L3 (quiet at every step): 3.1 × 10⁻¹⁵ (α̃ = 0.88, μ = 0.2). Three-run spread is a factor 1.1 to 2.3 at the best points (44 at one very rare point, so the grid's optimum is only good to about a factor 3).

**With the real data test (E252, r258).** Probability that a history has Ω_Λ(today) in range and fits supernovae + DESI DR2 BAO within Δχ² < 4 of the best flat ΛCDM, per history: (0.3, 3) 5.7 × 10⁻⁶; (0.5, 3) 2.3 × 10⁻⁵; (0.8824, 0.98) 1.2 × 10⁻⁴; (0.3, 10) 1.3 × 10⁻⁶. Times the early L1: **4 × 10⁻⁸, 6 × 10⁻⁸, 7 × 10⁻⁸, 2 × 10⁻⁸**. So the data test is slightly kinder than the 30 % rule for this process (the tanh keeps the share bounded and the process is smooth), and the answer stays near 10⁻⁷.

## Against flat ΛCDM
ΛCDM with a flat prior on Ω_Λ passes everything by construction and only has to land in a window of width about 0.07: probability 0.07. So Model 2 against it: K ≈ 7 × 10⁻⁸ / 0.07 = 10⁻⁶ (ln K = −14). *If ΛCDM is instead given a natural Planck-scale prior for Λ, its probability is about 10⁻¹²³ and B wins by a huge factor.* Both framings are fair and are stated in E255; neither is a measurement of B.

## Status of claims
[computed] all numbers (script r256, subset simulation validated against brute force at three points). [guess] that the optimum is known to better than a factor 3 (the grid is coarse: α̃ = 0.15 to 1.5, μ = 0.05 to 100). [established] the model definition and best-fit values are from ZAS 2018 and the non-convergence from Das et al. 2023.
**Limits of the test.** Background only (no perturbations), the early limits are published constant-fraction limits applied to a fluctuating share (a lower bound on the cost), and the ZAS paper does not give a Bayesian evidence to compare with.
