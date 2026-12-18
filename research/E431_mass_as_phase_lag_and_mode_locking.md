## E431 — Mass as a phase lag, families as mode-locking ratios (2026-12-15)

*Standalone entry; r436. Idea: a particle is a standing wave slightly out of step with the medium's ticks; the three families are three stable lock-in ratios (Arnold tongues, a devil's staircase).*

**Method (r436).** The sine circle map θ → θ + Ω − (K/2π) sin 2πθ is the standard model of a wave locked to a periodic drive. Tongue widths for rotation number 1/q are computed exactly from the q-fold map. Then: if mass ∝ width^s with K and s free, can any three tongues give 1 : 206.768 : 3477.15? Koide's Q is the only check left. A null uses random triples.

**Results (computed here).**
- **Tongues form a geometric ladder.** At K = 0.5 the widths of 1/2, 1/3, … 1/8 are 1.95×10⁻², 4.2×10⁻³, 1.2×10⁻³, 4.3×10⁻⁴, 1.8×10⁻⁴, 8.2×10⁻⁵, 4.2×10⁻⁵: each step in q divides by 4.6, 3.5, 2.8, 2.4, 2.2, 1.9 (ln steps 1.53, 1.24, 1.05, 0.89, 0.77, 0.66, shrinking slowly).
- **The leptons have the opposite curvature.** Ordering by size, the ladder step between the heavy pair is bigger than between the light pair (ratio 1.2), but the leptons need ln(τ/μ) = 2.82 and ln(μ/e) = 5.33, ratio 0.53. No three consecutive tongues fit.
- **Hand-picked tongues fit but predict nothing.** Of 4902 (ordered triple, K) trials, 1 reproduces both ratios within 5 %: tongues (1/6, 1/5, 1/2) at K = 0.47, s = 0.71, giving Q = 0.6677 (miss 1.6×10⁻³ against the measured 1.5×10⁻⁵). The model has two parameters (K, s) for two numbers. *Correction made in E434–E436:* Koide's Q is a function of the two mass ratios, so it is not an independent check; the 1.6×10⁻³ miss is just the tau ratio being 1 % off (3514 vs 3477). There is no extra check in this route at all. In a null of random log-width triples the same two-step test passes at 1740/200000, and 224 of those also pass Koide to 10⁻³ (13 % of the ones that fit), so even a pass would be weak.
- **Lag as mass:** the lag inside a tongue ranges over the whole interval ±K/2π; it is tunable by the offset Ω, not locked to a number. Only the tongue width is a robust, protected quantity.

**Plain English.** Mode locking does give an exponential ladder, which looks like the lepton hierarchy at first sight. But the ladder has equal-ish steps that shrink with q, while the leptons need a big step then a small one, and with a free exponent any picked tongues can be fitted to two numbers. There is no independent check left. Dead as a source of the masses; the ladder idea survives only as another way to produce an exponential (E269, E293).

**Status:** **computed here**; tongue widths are numerical (q-fold map, 6001-point Ω scan, 801-point θ grid); only rotation numbers 1/q tried; only the circle map, not a full wave-medium model.

**Files:** [`r436_phase_lag_mode_locking.py`](r436_phase_lag_mode_locking.py) (about 1 min), results [r436](results/r436_phase_lag_mode_locking.txt)
