# E182 — Version B's wandering dark energy is also restless in the early universe, and the simple model pays 3 to 30+ orders of magnitude for it

*2026-12-14 · script `r187_everpresent_lambda_early_universe.py` · results `results/r187_everpresent_lambda_early_universe.txt` (cache `results/r187_everpresent_lambda_early_universe_data.pkl`, 11 MB, `--replot` rebuilds in seconds, full run about 15 min on one core) · figure `figures/r187_everpresent_lambda_early_universe_overview.png` · block E180–E189 · follows E140 (r146) · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question (Shivam, via the coordinator)
Version B (points random in spacetime, a causal set) gives dark energy "for free": a Λ that wanders, of the size 1/√(volume of the past). E140 tested it only at low redshift and found it 1.5–2σ less steady than DESI DR2 (E140, r146). But the wandering does not switch on at late times. What does the same model do in the early universe, at nucleosynthesis and at recombination, where data allow almost no dark energy at all?

## Plain summary
- **The dark energy of the simple version of B is random at every epoch, not only today.** In the radiation era its share of the background, Ω_Λ, is a stationary random process with a typical size σ = 2.86 α, where α is the model's one number. The amplitude that makes Ω_Λ ≈ 0.69 today (α ≈ 0.15–0.25) therefore also makes it of order 0.3 at nucleosynthesis and at recombination.
- **Universes that look like ours today were not quiet early.** Among 8×10⁶ simulated histories, 384 landed on 0.65 < Ω_Λ < 0.72 today. For α ≥ 0.15 (382 of them) the median |Ω_Λ| was 0.2–0.36 at nucleosynthesis and at recombination (and at every other epoch recorded, a = 10⁻⁹ to 10⁻¹), against about 0.05 allowed at nucleosynthesis and about 0.01 at recombination (round numbers, not looked up). None of the 384 stayed below 0.2 at all eight early epochs, and only 4 were below 0.05 at both nucleosynthesis and recombination.
- **The price.** Landing on 0.69 today costs about 1×10⁻⁴ to 3×10⁻⁴ (E140 found 10⁻⁴). Requiring a quiet early universe at only two epochs (nucleosynthesis < 0.05, recombination < 0.01) multiplies that by about 10⁻³: joint probability 1.5×10⁻⁷ to 2.6×10⁻⁷ at α = 0.15 to 0.2 (measured). Requiring it at *every* epoch from nucleosynthesis to recombination makes it ≲ 10⁻³³ even for a loose bound of 0.2, and ≲ 10⁻⁶⁴ for 0.1 (upper bounds; they use the most generous extrapolation I could justify).
- **The low-redshift steadiness test is worse than E140 said, not better.** With about 100× more histories, none of the 382 histories like ours with α ≥ 0.15 stays within 30 % of constant at all of z = 0.25, 0.5, 1, 1.5 (95 % limit < 1 %). At z = 1 alone, 4–8 % stay within 30 %, in line with E140's 6–9 %. The median dark-energy density at z = 1 is 3.1–4.0 times today's, against 1.02 for the DESI DR2 + DES-Y5 fit in E140.
- **Verdict [computed, for the simplest model only].** The simple everpresent-Λ version of B is disfavoured much more strongly than "1.5–2σ at low z": the early universe, not DESI, is where it fails. This is a statement about the one-random-walk closure that E140 used, not about causal sets as such. It agrees in direction with Das, Nasiri and Yazdi (arXiv:2307.13743), who found the same family "does poorly on CMB data". What is new is the size of the penalty and the reason (a stationary process, so no epoch is spared).
- **What survives.** The size of Λ (≈ 1/√V, the Sorkin estimate) and the idea that Λ fluctuates. What would have to change is the *dynamics*: the model needs fluctuations that are large only when the universe is old (for example the tanh-of-Gaussian-process version of Zwane, Afshordi and Sorkin 2018 or a different closure). I did not test those.

## Method (r187)
- **Model.** The same as r146 (E140): Λ = α S/V, with V the 4-volume of the causal past and S a Wiener process in V (variance dV); Friedmann's first equation closes the loop, with Ω_m = 0.315 and Ω_r = 9.1×10⁻⁵. Starting at a = 10⁻⁹. (The Raychaudhuri closure is unstable, E140.)
- **Histories.** 10⁶ per α for α = 0.15, 0.2, 0.25; 2×10⁶ for 0.12; 3×10⁶ for 0.10 (5 α values, 8×10⁶ histories in all). For each, Ω_Λ at 14 epochs from a = 10⁻⁹ to 1 and ρ_Λ at z = 0.25, 0.5, 1, 1.5, 2.
- **Exact process.** N = S/√V obeys dN = −N du/2 + dW with u = ln V, so in the radiation era Ω_Λ = σN is an Ornstein–Uhlenbeck process of rate 1/2. The chance that it stays inside ±δ for a stretch of U units of u comes from an eigenvalue expansion of the OU Fokker–Planck operator on a Dirichlet interval (checked against erf(δ/σ√2) at U = 0 to 0.5 %).
- **Checks.** Stationary width and decorrelation time measured in a separate run (α = 0.05, 2×10⁵ histories).

## Results

**D0. The process is an Ornstein–Uhlenbeck process [proved + computed].**
- Standard deviation of Ω_Λ at a = 10⁻⁹…10⁻⁵ (α = 0.05): 0.148, 0.143, 0.144, 0.144, 0.143: flat to 3 % over four decades, σ = 2.86 α (the closed form gives 2.72 α; the 5 % excess is the run's and is not used for any claim beyond the table).
- Correlation time: corr(Ω(10⁻⁵), Ω(a)) = 0.813, 0.663, 0.458, 0.185, 0.056, 0.016 at u-separations 0.39, 0.76, 1.46, 3.24, 5.55, 8.79; rate-1/2 OU predicts 0.823, 0.683, 0.482, 0.198, 0.062, 0.012. Agreement to about 5 %. Far-apart epochs are uncorrelated (|corr| < 0.006 at 18 to 55 units of u), so the early and late walks are independent.

**D1. What histories that look like ours had earlier [computed].**

| α | histories | fraction alive | P(0.65 < Ω_Λ < 0.72 today) | hits | median \|Ω_Λ\| at a = 10⁻⁹ | at recombination |
|---|---|---|---|---|---|---|
| 0.10 | 3×10⁶ | 0.999 | 0 (< 10⁻⁶) | 0 | — | — |
| 0.12 | 2×10⁶ | 0.975 | 1.0×10⁻⁶ | 2 | 0.11 | 0.30 |
| 0.15 | 10⁶ | 0.753 | 8.7×10⁻⁵ | 87 | 0.27 | 0.21 |
| 0.20 | 10⁶ | 0.118 | 2.7×10⁻⁴ | 270 | 0.34 | 0.25 |
| 0.25 | 10⁶ | 0.002 | 2.5×10⁻⁵ | 25 | 0.36 | 0.33 |

("alive" = no recollapse. At α = 0.25 almost every history recollapses, so P falls.) Of the 270 hits at α = 0.2, 3 have \|Ω\| < 0.05 at both nucleosynthesis and recombination, and none keeps \|Ω\| < 0.2 at all eight epochs a ≤ 9.1×10⁻⁴.

**D2. Chance of a quiet early universe, exact for the OU process [computed].** P(|Ω_Λ| < δ at every epoch from a = 10⁻⁹ to recombination; 110 units of u, about 55 correlation times):

| α | σ | δ = 0.05 | δ = 0.1 | δ = 0.2 |
|---|---|---|---|---|
| 0.02 | 0.057 | 7×10⁻⁶⁷ | 2×10⁻¹⁰ | 0.73 |
| 0.03 | 0.086 | 4×10⁻¹⁶³ | 2×10⁻³³ | 1×10⁻³ |
| 0.05 | 0.143 | < 10⁻³⁰⁰ | 4×10⁻¹¹⁰ | 1×10⁻²⁰ |
| 0.10 | 0.286 | < 10⁻³⁰⁰ | < 10⁻³⁰⁰ | 4×10⁻¹¹⁰ |

Over a shorter window (the last 2.2 e-folds before recombination) the numbers are milder (for α = 0.05, δ = 0.1: 10⁻¹⁸) but still tiny at the α that gives 0.69 today.

**D3. Joint probability, today ≈ 0.69 AND a quiet early universe [computed + extrapolated].**
- *Measured, no extrapolation, two epochs only* (nucleosynthesis < 0.05, recombination < 0.01):

  | α | P(today) | P(two epochs quiet) | joint | joint found in the simulation |
  |---|---|---|---|---|
  | 0.12 | 1.0×10⁻⁶ | 2.7×10⁻³ | 2.7×10⁻⁹ | 0 of 2×10⁶ |
  | 0.15 | 8.7×10⁻⁵ | 1.7×10⁻³ | 1.5×10⁻⁷ | 0 of 10⁶ |
  | 0.20 | 2.7×10⁻⁴ | 9.7×10⁻⁴ | 2.6×10⁻⁷ | 2 of 10⁶ |

- *Every epoch*, product P(today)·P(quiet), with P(today) extrapolated to small α by ln P = −6.76 − 0.058/α² (a two-point fit through α = 0.15 and 0.20). The simulation at α = 0.12 and 0.10 lies *below* this line (2 hits seen against 41 expected at α = 0.12; 0 against 10 at α = 0.10), so every number below is an upper bound: best case over α is 10⁻³³ (δ = 0.2, α = 0.05), 10⁻⁶⁴ (δ = 0.1, α = 0.03), 10⁻¹⁹⁴ (δ = 0.05).

**D4. Steadiness at low redshift, histories that look like ours [computed].**
- Median ρ_Λ(z)/ρ_Λ(0) at α = 0.2 (270 hits): 1.39 (z = 0.25), 1.85 (0.5), 3.08 (1), 4.84 (1.5), 5.86 (2). Similar at α = 0.15 and 0.25.
- Fraction within 30 % of constant at z = 1 alone: 4.6 % (α = 0.15), 4.4 % (0.2), 8 % (0.25). Fraction within 30 % at all of z = 0.25, 0.5, 1, 1.5: 0 of 87, 0 of 270, 0 of 25.
- For comparison, E140 computed ρ_Λ(z = 1)/ρ_Λ(0) = 1.02 from the DESI DR2 + DES-Y5 CPL values; I did not recompute it for the other data combinations.

## What this does NOT show
- It is the *simplest* model: one random walk, first-Friedmann closure, a single α. Other everpresent-Λ versions (Zwane–Afshordi–Sorkin 2018 "Model 2", Das–Nasiri–Yazdi) were built to do better and I did not run them. So this is **not** "B is ruled out"; it is "the version with Λ = αS/V and no extra structure fails by a wide margin".
- The "quiet" thresholds (0.05, 0.01) are round numbers near published early-dark-energy limits that I did not look up. The two-epoch result (3 orders of magnitude) uses them directly; the every-epoch result is an extreme case (about 100 independent epochs).
- The extrapolation of P(today) to small α is a fit through two points; the data at α = 0.10 and 0.12 say the true value is lower, so the "every epoch" numbers are upper bounds, not estimates.
- The model leaves a 5 % unexplained excess in σ (2.86 α measured, 2.72 α from the closed form). The probabilities use the measured width (the larger one, so slightly kinder to B).
- Nothing here depends on A.

## Status of claims
[proved] Ω_Λ is an OU process of rate 1/2 in ln V when σ is constant. [computed] D0 to D4 (simulation and exact OU confinement probabilities). [established] Prior art: Sorkin 1987/1991; Ahmed–Dodelson–Greene–Sorkin 2004 (astro-ph/0209274); Zwane–Afshordi–Sorkin 2018 (arXiv:1703.06265); Das–Nasiri–Yazdi 2023 (arXiv:2304.03819, 2307.13743). [guess] the round-number early-dark-energy limits.

## Next
1. Run the other published versions (Model 2 with a tanh of a Gaussian process, and the Das et al. variants) through the same early-universe test. If one of them passes both the early and the late test, B's dark-energy story survives; if none does, B has no working dark-energy story.
2. Replace my round-number limits with the actual Planck/BBN early-dark-energy bounds, and fit the full CPL (w₀, w_a) posterior instead of the three-point shape test.
3. Ask whether a causal set with a dynamical (non-Poisson) volume growth, which would remove the stationarity, is consistent with one light cone.

## References
Sorkin, Int. J. Theor. Phys. 36, 2759 (1997) and 1987/1991 talks; Ahmed, Dodelson, Greene, Sorkin, PRD 69, 103523 (2004), astro-ph/0209274; Zwane, Afshordi, Sorkin, Class. Quantum Grav. 35, 194002 (2018), arXiv:1703.06265; Das, Nasiri, Yazdi, arXiv:2304.03819 and 2307.13743; DESI Collaboration DR2 (2025). Earlier in this repo: E140 (r146).
