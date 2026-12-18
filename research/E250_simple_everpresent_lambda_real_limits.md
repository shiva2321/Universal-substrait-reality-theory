# E250 — The simple everpresent Λ again, with the real published limits instead of round numbers

*2026-12-14 · thread "Build a dark-energy model for version B" · script r255 (`research/r255_simple_lambda_real_limits.py`; library `lam_bench.py`) · results `results/r255_simple_lambda_real_limits.txt`, figure `figures/r255_simple_lambda_real_limits_overview.png` · block E250–E259 · standalone entry, corrects E182's strictness, not yet merged into LAB_NOTEBOOK.md*

## Question
E182 tested the simple everpresent Λ (one random walk, first-Friedmann closure) with round numbers (0.05 at nucleosynthesis and recombination) and a "quiet at every epoch" rule (≤ 10⁻³³). What do the *published* limits say, and how much of E182's verdict survives?

## Plain summary
- **The early universe costs 10⁻⁴ to 10⁻² for this model, not 10⁻³³.** The strict "quiet at every epoch" rule was far stricter than anything the data probe. With the limits that are actually measured, and an amplitude α in the range that can give Ω_Λ ≈ 0.69 today (0.15 to 0.25), the chance that the early universe passes is **7 × 10⁻³ at α = 0.15, 3.6 × 10⁻⁴ at 0.20 and 1.2 × 10⁻⁶ at 0.25** (lenient early limits, L1). With the strict limits (two nucleosynthesis epochs, tight CMB, L2) it is 1.4 × 10⁻⁴, 5.2 × 10⁻⁶ and below 10⁻⁷.
- **The price of landing on today's value goes the other way.** The chance that Ω_Λ(today) is between 0.65 and 0.72 rises with α: 8 × 10⁻⁵ (0.15), 2.2 × 10⁻³ (0.20), 8.7 × 10⁻³ (0.25). So the two demands pull in opposite directions and the product is flat and tiny: **best joint 2.5 × 10⁻¹⁰ at α = 0.18** (lenient early limits, the "30 % steady" rule), against 0.07 for ΛCDM with a flat prior on Ω_Λ (ln K = −19).
- **Which part is the killer?** Not the early universe alone (10⁻³), not today's value alone (10⁻³), but the late steadiness: only 3 to 9 hits in 2 × 10⁷ fresh histories pass the 30 % steadiness rule *and* the z < 50 limit (4.5 × 10⁻⁷ at α = 0.2). E252 shows the supernova + DESI shape test is harsher still (not one of 6 × 10⁷ histories within Δχ² < 9).
- **Agreement with E182.** Starting from a = 10⁻⁹ as E182 did, P(alive) × P(today) is 6.1 × 10⁻⁵ (α = 0.15) and 2.4 × 10⁻⁴ (α = 0.20); E182 measured 8.7 × 10⁻⁵ and 2.7 × 10⁻⁴ (different integrator and step; within a factor 2).

## Limits used (typed from the literature; every number depends on them)
- **Nucleosynthesis:** N_eff = 2.99 ± 0.17 (Planck, as quoted in arXiv:2407.03508). One neutrino species is 0.163 of the radiation at 1 MeV, so |ΔN_eff| < 0.3 (2σ) means |δρ/ρ_r| < 0.05, i.e. |H/H_std − 1| < 0.025. Epochs: weak freeze-out T = 0.8 MeV (a = 2.10 × 10⁻¹⁰), deuterium bottleneck T = 0.07 MeV (a = 3.35 × 10⁻⁹).
- **CMB:** early dark energy as a constant fraction: Ω_e < 0.0087 (Planck 2015 TT+lowP+lensing+WL) or < 0.0036 (TT,TE,EE+lowP+BSH), arXiv:1502.01590, Table 3. Dark energy acting only at z < 50: < about 2 % (same paper). Das et al. (arXiv:2307.13743) find a pre-recombination fraction of 0.6 ± 0.6 % at z ~ 5000 and 1.0 ± 1.5 % at z ~ 20000, consistent with these.
- **Late:** Ω_Λ(today) in 0.65 to 0.72; ρ_Λ(z)/ρ_Λ(0) within 30 % of 1 at z = 0.25, 0.5, 1, 1.5.
- **Weak points, stated:** a *flickering* Ω_Λ is not a *constant* fraction (a flicker that averages out is less harmful than a constant of the same size, so the test is lenient there); the sound-horizon weighting (weights c_s/(aH_std) with c_s = 1/√(3(1 + R)), R = 705a) is mine; E182's every-step rule L3 is a stand-in for "no spike anywhere".

## Method (new against E182)
- Exact **two-stage simulation with full feedback** (Λ enters H², V is recomputed from the actual expansion every step, 108 steps per e-fold, a = 5 × 10⁻¹¹ to 1). Stage 1 runs the early universe to a = 0.01 with early exit once both windows have failed; stage 2 runs a = 0.01 to today from fresh stationary states or from the stored stage-1 survivors.
- The two stages may be multiplied: the early windows end at a = 9.1 × 10⁻⁴, at least 14 units of ln V before a = 0.01 (correlation e⁻⁷), and the check "late test started from survivors vs from fresh states" agrees (P(today) at α = 0.2: 2.26 × 10⁻³ [2.2, 2.3] vs 2.24 × 10⁻³).
- A shortcut I tried and dropped: treating the early universe as a pure Ornstein–Uhlenbeck process in the standard background. It gave 2 × 10⁻⁴ survival against 6.2 % with full feedback, because near H → 0 the feedback stretches time (the "barrier" is soft). Only full feedback is used.

## Results

Stage 1 (early universe; 2 × 10⁷ histories per α; hits in brackets):

| α | L1 (BBN average, CMB loose) | L1b (CMB tight) | L2 (BBN two epochs, CMB tight) | L3 (|Ω| < 0.05 at every step) |
|---|---|---|---|---|
| 0.15 | 7.4e-3 (147 269) | 3.1e-3 | 1.4e-4 | < 1e-7 |
| 0.18 | 1.7e-3 | 7.1e-4 | 2.8e-5 | < 1e-7 |
| 0.20 | 3.6e-4 | 1.5e-4 | 5.2e-6 | < 1e-7 |
| 0.22 | 5.1e-5 | 2.1e-5 | 8.0e-7 | < 1e-7 |
| 0.25 | 1.2e-6 (24) | 6.5e-7 | < 1e-7 | < 1e-7 |

Stage 2 (late universe; fresh states; 2 × 10⁷ histories per α):

| α | P(alive) | P(Ω_Λ today in 0.65–0.72) | + steady 30 % | + steady 50 % | + z < 50 limit | all (30 %, z < 50) |
|---|---|---|---|---|---|---|
| 0.15 | 1.000 | 8.1e-5 | 2.0e-7 | 1.0e-6 | 8.7e-6 | < 1e-7 |
| 0.18 | 0.993 | 8.3e-4 | 1.0e-6 | 6.3e-6 | 6.6e-5 | 1.5e-7 |
| 0.20 | 0.972 | 2.2e-3 | 3.1e-6 | 2.0e-5 | 1.6e-4 | 4.5e-7 |
| 0.22 | 0.927 | 4.4e-3 | 5.1e-6 | 3.9e-5 | 2.9e-4 | 4.0e-7 |
| 0.25 | 0.807 | 8.7e-3 | 8.7e-6 | 6.6e-5 | 4.9e-4 | 3.5e-7 |

**Joint (stage 1 × stage 2):**

| α | L1 | L1b | L2 |
|---|---|---|---|
| 0.18 | **2.5e-10** | 1.1e-10 | 4.2e-12 |
| 0.20 | 1.6e-10 | 6.7e-11 | 2.3e-12 |
| 0.22 | 2.0e-11 | 8.3e-12 | 3.2e-13 |
| 0.25 | 4.2e-13 | 2.3e-13 | 0 |

Best: L1 2.5 × 10⁻¹⁰ (α = 0.18, ln K = −19.4 against flat-prior ΛCDM); L1b 1.1 × 10⁻¹⁰ (−20.3); L2 4.2 × 10⁻¹² (−23.5); L3 no hit. With the supernova + BAO test of E252 in place of the 30 % rule the simple model has no hit at all (P < 3 × 10⁻⁸ per history), so these numbers are **upper bounds** for it.

## What this changes in E182
| E182 | now |
|---|---|
| "quiet at every epoch" ≤ 10⁻³³ | that rule is far stricter than anything measured. Real early limits cost 10⁻⁴ to 10⁻² (L1 to L2, α = 0.15 to 0.2). |
| landing on Ω_Λ ≈ 0.69 today: 10⁻⁴; quiet at two epochs: 10⁻³ more | confirmed: early (3.6 × 10⁻⁴) times today's value (2.2 × 10⁻³) is about 8 × 10⁻⁷ at α = 0.2; the late steadiness rules then cost 10⁻³ to 10⁻⁴ more. |
| none of 382 matching histories within 30 % at four redshifts | confirmed and sharpened: 4.5 × 10⁻⁷ pass the 30 % + z < 50 rules at α = 0.2, and none pass the data shape test (E252). |
| the early universe is the main problem | **no: the late steadiness and the late data are.** The early universe is a 10⁻⁴ to 10⁻² factor. |

## Status of claims
[computed] all rows (script r255; 2 × 10⁷ histories per stage and α; the validation against E182 reproduces its P(today) to a factor 2). [established] the cited limits. [guess] the weighting of the CMB window and treating a flickering share like a constant one (lenient).
Limits of the test: background only (no perturbations), amplitude α scanned only from 0.15 to 0.25 (the range where Ω_Λ(today) can be 0.69 at all), the "today" window and the 30 % rule are my choices (E252 replaces the 30 % rule with data).
