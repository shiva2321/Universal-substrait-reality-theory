# E304 — A frozen constant or a whole-history average gets the timing exactly right and moves the size problem to an epoch

*2026-12-14 · thread "Test why grain counting fits dark energy" · script r309 (`research/r309_frozen_epoch_and_global_average.py`) · results `results/r309_frozen_epoch_and_global_average.txt`, figure `figures/r309_frozen_epoch_and_global_average_overview.png` · block E300–E309 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question
A constant Λ has the right timing (it is ΛCDM, Δχ² = 0 in E303). Can a non-local rule give a constant whose *size* is still tied to the cosmic history: a value frozen at some time (unimodular integration constant, conjugacy with the volume), or an average over the whole history (the global constraint of vacuum-energy sequestering, Kaloper–Padilla arXiv:1309.6562, Λ = ¼⟨T^μ_μ⟩ with ⟨·⟩ the 4-volume average)?

## Plain summary
- **Frozen value, Λ = α/√V(t_f).** The observed Λ needs α = Λ_obs √V(t_f). Freezing time that works, by coefficient: α = 1/8π: 3.2 Gyr (0.23 t₀, z = 2.1); 1/4π: 4.5 Gyr; 1/4: 8.0 Gyr; 1/2: 11.4 Gyr; **1: 16.5 Gyr (1.20 t₀)**; 2: 24.6 Gyr; 4π: 113 Gyr; 8π: 233 Gyr (17 t₀). **A Λ frozen at any time from about a quarter of today's age to several times it has the observed size for some natural coefficient.** The value does not pick the time. The time of order t₀ (matter and Λ comparable) has to be put in, which is the coincidence again. The conjugate-variable version (ΔΛ ΔV ≥ 1 with V the *whole* 4-volume) is worse: an eternal de Sitter future has V = ∞, so Λ → 0; a finite value needs an end time of the same order.
- **Whole-history average, ρ_Λ = κ⟨ρ_m⟩.** For dust ⟨ρ_m⟩ = ρ_m0 t_end / ∫a³ dt, the observed history cut at t_end. It falls steeply with the end time because the 4-volume is dominated by the latest, emptiest epochs. For κ = ¼: at t_end = t₀ it gives 0.41 of the observed dark energy, 0.13 at 1.5 t₀, 0.046 at 2 t₀, 0.006 at 3 t₀. The observed Λ needs **t_end ≤ 0.68 t₀ for κ = ¼ (impossible: it is in the past) and ≤ 1.20 t₀ (16.5 Gyr) for κ = 1.** A long-lived future (Kaloper–Padilla's collapse in about 100 Gyr) gives a Λ 10³ or more too small by this rule (no collapse is modelled: a crunch adds matter-dense epochs at small volume, which raises the average only slightly). The rule gives w = −1 exactly and a prediction of a collapse, but the size comes from *when the history ends*, not from the history.
- **Averaging zero-mean noise over the whole history gives zero.** Λ̄ = (α/V_end) ∫ S dV/V has variance α²/3V_end: it only moves the fluctuation scale to the end of the history. No whole-history average of B's noise makes a positive constant.

## Table (frozen value)
| α | meaning | t_f [Gyr] | t_f / t₀ | z |
|---|---|---|---|---|
| 0.040 | 1/8π | 3.17 | 0.23 | 2.06 |
| 0.080 | 1/4π | 4.49 | 0.33 | 1.41 |
| 0.25 | ¼ | 8.00 | 0.58 | 0.58 |
| 0.5 | ½ | 11.43 | 0.83 | 0.19 |
| 1 | loose "Λ ~ 1/√V" | 16.51 | 1.20 | future |
| 2 | 2 | 24.56 | 1.78 | future |
| 12.6 | 4π | 113 | 8.2 | future |
| 25.1 | 8π | 233 | 16.9 | future |

## Reading
These are the only rules found in this block that fit the timing *and* tie Λ to the history. Both pay by moving the coincidence: to a freezing time of order t₀, or to an end time of order t₀. In neither is the size a count: it is an epoch input. The sequestering rule is the sharper of the two, because it makes a **testable claim**: a long future is excluded by its own size (a 100 Gyr collapse gives Λ about 10³ to 10⁴ too small), so it needs the end within about a present age. I did not model the collapse itself.

## Status of claims
[computed] the tables (r309: flat ΛCDM past, V from the moment formula, ∫a³dt by trapezoid). [from the literature, one formula read] Λ = ¼⟨T^μ_μ⟩ and "collapse in about 100 Gyr gives a naturally small constant" (arXiv:1309.6562, read through a web fetch of the paper's text, partly truncated; the sign convention of T and the full cosmology of the paper were not checked). [proved] the zero-mean average.
**Limits:** the whole-history average is evaluated on the observed history cut at t_end, not on a self-consistent collapsing universe; the "natural coefficient" range is E300's.
