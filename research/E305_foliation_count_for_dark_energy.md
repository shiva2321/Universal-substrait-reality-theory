# E305 — Counting grains on a preferred foliation (version A, Bohmian foliation) instead of in the light cone: the early universe is fixed, the size needs a small universe, the late data still fail

*2026-12-14 · thread "Test why grain counting fits dark energy" · scripts r310 (`research/r310_foliation_count_vs_cone_count.py`) and r311 (`research/r311_foliation_noise_high_stats.py`) · results `results/r310_foliation_count_vs_cone_count.txt`, `results/r311_foliation_noise_high_stats.txt`, `results/r311_beta025_first_run.txt`, figure `figures/r310_foliation_count_vs_cone_count_overview.png` · block E300–E309 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question
Version A has a preferred spatial slicing; Dürr–Goldstein–Norsen–Struyve–Zanghì (arXiv:1307.1714, "Can Bohmian mechanics be made relativistic?") let the wave function fix the foliation. If the grains of the medium are counted along that foliation, V_fol = V_c ∫a³dt (V_c = comoving volume of the whole universe), instead of in the past light cone, does the size or the timing of Λ change? A finite V_c is a second scale, so E302's fixed-share theorem no longer applies.

## Plain summary
- **Size: the foliation count needs a small universe.** For V_c equal to the particle-horizon ball, V_fol is 294 times the cone volume (Λ_obs √V_fol = 12.3, so the coefficient needed is α = 12). The coefficient range [1/8π, 8π] is reproduced only for **V_c ≤ 4 V_obs, a universe at most about 1.6 times the observable radius**. For an infinite or large universe (V_c/V_obs = 10² to 10³⁰) the foliation count gives Λ → 0 (ξ = 120 to 10¹⁶). **The size success belongs to the light-cone (causal patch) count, not to a foliation of the whole universe.** A preferred foliation does not help unless the universe is compact and small.
- **Timing, mean field.** ρ_Λ = β/(3√I), I = ∫a³dt: best fit Δχ² = **+2117** (H₀ = 48, Ω_Λ = 0.50): ρ_Λ falls like a^(−9/4) in the matter era (ρ(z=1)/ρ(0) = 4.5, the data allow 0.7 to 1.3). Early shares are small (4 × 10⁻³ at the CMB epoch, 7 × 10⁻¹¹ at nucleosynthesis).
- **Early universe, noise version.** With a finite V_c the share is no longer fixed: the rms of Ω_Λ per unit coupling is 2.4 × 10⁻¹² at nucleosynthesis, 8 × 10⁻⁷ at a = 10⁻⁶, 7.3 × 10⁻³ at the CMB epoch, 0.05 at a = 0.01, 0.3 at 0.1, 1.0 at z = 1, 1.7 today; today/BBN = 10¹⁰, today/CMB = 230 (cone count: 0.66 to 1.5). **For the coupling β that makes Ω_Λ ≈ 0.7 today, the early universe passes** (rms 2 to 3 × 10⁻³ at the CMB epoch for β = 0.3 to 0.4; probability of |Ω| < 0.0036 about 0.9 to 0.78, a lower bound).
- **Late data, noise version (full feedback, fresh stationary state at a = 0.01; same pipeline as E252):**

| β | histories | P(Ω_Λ today 0.65–0.72) | + steady within 30 % | + z<50 limit | P(Δχ² < 4) | hits | min Δχ² |
|---|---|---|---|---|---|---|---|
| 0.25 | 3.0 × 10⁷ | 1.4 × 10⁻⁴ | 2.2 × 10⁻⁶ | 1.1 × 10⁻⁶ | 6.7 × 10⁻⁸ | 2 | −1.1 |
| 0.30 | 3.0 × 10⁷ | 1.2 × 10⁻³ | 1.2 × 10⁻⁵ | 5.7 × 10⁻⁶ | 1.3 × 10⁻⁷ | 4 | 2.8 |
| 0.40 | 3.0 × 10⁷ | 1.1 × 10⁻² | 4.1 × 10⁻⁵ | 1.4 × 10⁻⁵ | 1.3 × 10⁻⁷ | 4 | −1.4 |
| 0.50 | 2.0 × 10⁶ | 2.9 × 10⁻² | 5.8 × 10⁻⁵ | 1.7 × 10⁻⁵ | 0 | 0 | 16.6 |
(β = 0.2, 0.3 … 0.8 from the r310 pilot, 2 × 10⁶ histories each, gave the same shape: P(steady) ≤ 6 × 10⁻⁵, P(Δχ² < 4) ≤ 5 × 10⁻⁷.)
  **About one history in 10⁷ fits the data like ΛCDM, a handful of hits per 3 × 10⁷.** The early universe is fixed, the late steadiness is not: this is the same wall as E253's early-free variants (best 5.9 there, no hit in 3 × 10⁷). It is a little better than the cone count (< 3 × 10⁻⁸) and at ZAS's level (about 10⁻⁷), not a solution. A few histories at Δχ² ≈ −1 are ordinary: that is the scatter of a one-parameter shape, not evidence.
- **Honest scale of β.** β = α/√V_c: for V_c = V_obs, β = 0.3 means α = 3.5, inside the natural range; the best coupling is therefore natural for a universe of about one observable volume (and tens of times smaller α is needed for larger ones, outside the range).

## What this changes
| earlier statement | now |
|---|---|
| E270 / THEORY_CURRENT open item: "whether a Bohmian foliation fixed by the wave function would remove E203's preferred-frame cost for B" | not answered here (that is the Born-rule/signalling cost). For **dark energy**, a foliation count does not help: it breaks the size unless the universe is compact, and does not fix the late steadiness. |
| E255: "dark energy no longer separates A from B" | the *counting* matters: the light-cone count reproduces the size, a foliation count of the whole universe does not. A can still take Λ as an input (as before), so this does not rule A out; it says A cannot borrow B's counting. |

## Status of claims
[computed] all numbers (r310: size, mean-field fit, profiles, 2 × 10⁶ histories per coupling; r311: 3 × 10⁷ per coupling for β = 0.25, 0.3, 0.4; the β = 0.25 line is from the first, interrupted run saved in `results/r311_beta025_first_run.txt`). [approximate] the CMB passing probability (Gaussian of the profile at one epoch, lower bound).
**Limits:** late-only simulation started at a = 0.01 from a stationary state (as E252); the early-universe limits are applied analytically from the profile, not to a joint simulation; Pantheon+ with diagonal errors; V_c is a free comoving volume (flat, finite, e.g. a torus).
