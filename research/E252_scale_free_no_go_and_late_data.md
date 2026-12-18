# E252 — A scale-free Λ cannot be quiet early and large late; and the supernova + DESI shape is the harder test

*2026-12-14 · thread "Build a dark-energy model for version B" · script r258 (`research/r258_scale_free_no_go_and_late_data.py`; library `lam_bench.py`, `late_data.py`) · results `results/r258_scale_free_no_go_and_late_data.txt`, figure `figures/r258_scale_free_no_go_and_late_data_overview.png` · block E250–E259 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question
Two things were left open by E182. (1) Is the early-universe failure of the simple everpresent Λ a detail of that model, or something any Λ built from the spacetime volume alone must suffer? (2) How well do the *late-time data themselves* (Pantheon+ supernovae and DESI DR2 BAO), and not only a "30 % steady" rule, constrain such a Λ?

## Plain summary
- **Proved: a Λ that depends only on the past volume V has no way to be small early and large late.** Its share of the energy budget, Ω_Λ, has a fixed typical size inside each era: 2.725 α in the radiation era and 1.812 α in the matter era (α is its one coupling). Between the two eras it changes by only a factor 0.66. The amplitude that gives Ω_Λ ≈ 0.69 today therefore gives 0.2 to 0.55 at nucleosynthesis and recombination. Nothing in V alone can switch it off early.
- **The early limit is 10 to 100 times lower than the model's own size.** Real limits (E250): |Ω| < 0.05 at nucleosynthesis (0.025 on the average of H/H_std), < 0.0087 (loose) or 0.0036 (tight) at the CMB epoch. The model's rms size at α = 0.2 is 0.56 and 0.55 there.
- **The late data are tougher than the "30 % steady" rule.** Take histories of the simple model that have Ω_Λ(today) between 0.65 and 0.72. Their supernova + BAO fit is typically **Δχ² ≈ 800 to 1000 worse** than the best flat ΛCDM (median 772 at α = 0.20, 1036 at 0.25). Best of 3 × 10⁷ histories: +10 to +12. **Not one of 6 × 10⁷ histories fits within Δχ² < 9**; 26 and 39 histories (of 3 × 10⁷) get below 25. For comparison, the best two-parameter (w₀, w_a) model gains only 8 over ΛCDM on the same data.
- **A constant plus noise passes easily** (this is the only thing that does): with a fixed Λ₀ and the noise on top, 95 % of histories fit when the noise coupling is α = 0.003, 62 % at 0.01, 25 % at 0.03, 0.27 % at 0.1. So the data allow the noise only at α ≲ 0.03, about 7 to 8 times below the 0.2 to 0.25 that the noise needs in order to make Ω_Λ ≈ 0.69 by itself. Then Λ₀ is an input and the noise explains nothing (E253).

## 1. The no-go [proved + computed]
Everpresent Λ: Λ = α S / V, where S is a Wiener process in the past 4-volume V (so S has variance V; r146, r187). Write N = S/√V. Then N is an **Ornstein–Uhlenbeck process in u = ln V with rate ½**, exactly, and
  Ω_Λ = Λ/(3H²) = α N / (3 H² √V).
In a power-law era a ∝ tⁿ the past volume is V = cₙ t⁴ and H = n/t, so 3H²√V = 3n²√cₙ is a constant. So Ω_Λ is a stationary random variable with standard deviation

| era | σ(Ω_Λ) per unit α | from the numbers of the standard background |
|---|---|---|
| radiation (n = ½) | 2.725 | 2.776 (a = 10⁻⁹), 2.750 (10⁻⁵) |
| matter (n = ⅔) | 1.812 | 1.841 (a = 0.1), 1.838 (a = 0.5) |

(The numbers come from the standard background with both radiation and matter, so they differ a little from the pure-era constants, mostly near the radiation-matter change.) **Two consequences:** (i) *no rule that uses only V can make the share small early and large late*: inside an era it does not change at all, between the eras by a factor 0.66; (ii) a *steady* Λ needs S to grow like V, which is a drift (a mean Λ₀), and the zero-mean noise has none.
With the noise switched off, Λ = α S/V falls as 1/V: ρ_Λ(z)/ρ_Λ(0) = 3.8, 11.5, 64.5, 245 at z = 0.25, 0.5, 1, 1.5 (steady would be 1). With the noise, the share keeps a memory of only about one Hubble time: the correlation between today's Ω_Λ and its value at redshift z is 0.51, 0.29, 0.12, 0.06 at z = 0.25, 0.5, 1, 1.5.

## 2. The corridor at α = 0.2 (rms of Ω_Λ against what is allowed)

| epoch | model rms | limit |
|---|---|---|
| nucleosynthesis, a = 3 × 10⁻¹⁰ to 3 × 10⁻⁹ | 0.56 | 0.05 (2σ, instant), 0.025 (average of H/H_std) |
| CMB, z = 10⁵ to 1100 | 0.55 | 0.0087 loose / 0.0036 tight (constant fraction, sound-horizon average) |
| z = 50 to 9 | 0.37 | 0.02 |
| today | 0.37 | Ω_Λ 0.65 to 0.72 and steady to 30 % over z < 1.5 |

## 3. The late-time data test
Data: Pantheon+ (1580 supernovae, z ≥ 0.01, non-calibrators, diagonal errors) and the 13 DESI DR2 BAO numbers (D_M/r_d, D_H/r_d at 6 redshifts and D_V/r_d at z = 0.295, typed from Table IV of arXiv:2503.14738, taken as uncorrelated between bins but with each bin's own correlation r). H₀, r_d and the supernova offset M are marginalised analytically. The reference is the best flat ΛCDM on the same data: Ω_m = 0.307, χ² = 711.2 (supernovae 699.4, BAO 11.8). For orientation, the best CPL (w₀, w_a) on the same data gains Δχ² = −8.4 (w₀ = −0.85, w_a = −0.2).
Histories are tested only if they land at Ω_Λ(today) in 0.65 to 0.72.

**Simple everpresent Λ (full feedback, started from fresh states at a = 0.01):**

| α | histories | P(today) | hits | median Δχ² | min Δχ² | P(Δχ² < 4) | < 9 | < 25 |
|---|---|---|---|---|---|---|---|---|
| 0.20 | 3.0 × 10⁷ | 2.2 × 10⁻³ | 65 400 | 772 | 11.9 | 0 | 0 | 8.7 × 10⁻⁷ (26) |
| 0.25 | 3.0 × 10⁷ | 8.6 × 10⁻³ | 258 493 | 1036 | 10.3 | 0 | 0 | 1.3 × 10⁻⁶ (39) |

So **P(fits the data like ΛCDM within Δχ² < 4) < 3 × 10⁻⁸ per history** for both couplings.

**ZAS Model 2** (late part only; early part in E251): P(Δχ² < 4) per history = 5.7 × 10⁻⁶ at (α̃, μ) = (0.3, 3), 1.5 × 10⁻⁶ at (0.3, 1), 2.3 × 10⁻⁵ at (0.5, 3), **1.2 × 10⁻⁴ at (0.8824, 0.98)**, 1.3 × 10⁻⁶ at (0.5, 10) and (0.3, 10). Medians 600 to 1800.

**Constant Λ₀ plus noise** (Λ₀ chosen to give Ω_Λ = 0.685 without noise):

| noise α | histories | P(today) | P(Δχ² < 4) |
|---|---|---|---|
| 0.003 | 4 × 10⁶ | 1.00 | 0.95 |
| 0.010 | 4 × 10⁶ | 1.00 | 0.62 |
| 0.030 | 4 × 10⁶ | 1.00 | 0.25 |
| 0.100 | 4 × 10⁶ | 0.76 | 0.0027 |

## What this changes
- E182's early-universe cost for the simple model was stated for an extreme "quiet at every epoch" requirement (≤ 10⁻³³). That was too strict for what the data probe. With the real published limits the early cost is 10⁻⁴ to 10⁻² (E250). **The late data, not the early universe, are what kill the simple model.**
- The reason ZAS does better late (10⁻⁶ to 10⁻⁴ against < 3 × 10⁻⁸) is that its share is bounded by tanh and it varies smoothly; it does not change the verdict.

## Status of claims
[proved] sections 1's OU structure and the era amplitudes (analytic constants 2.725, 1.812; the numerical profile agrees to 2 to 3 %). [computed] sections 2 and 3 (script r258; 3 × 10⁷ histories each). [typed from literature] BAO numbers (checked against the arXiv listing), the limits of E250.
**Caveats:** supernova errors are diagonal (the Pantheon+ covariance is not used; with it the supernovae constrain the shape less, so every pass rate here is a *lower* bound, most of all for the near misses at Δχ² 10 to 25), BAO taken from D_M, D_H only (no Lyα-specific corrections), background only, the "today" window (0.65 to 0.72) and the Δχ² < 4 threshold are my choices. The simple model's failure is large (typical Δχ² ~ 10³) so it does not depend on them; ZAS's 10⁻⁶ to 10⁻⁴ does.
