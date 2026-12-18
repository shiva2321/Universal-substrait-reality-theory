## E436 — A tongue ladder from a real wave equation (Mathieu) (2026-12-15)

*Standalone entry; r440. E431's circle map had the wrong curvature. A real driven wave equation, y″ + (a − 2q cos 2x) y = 0, has instability tongues at a = n², with exact widths from `scipy.special.mathieu_a/b`.*

**Results (computed here).**
- **The curvature is right.** The ln steps between neighbouring tongues grow with n (q = 1: 1.47, 2.70, 3.57, 4.16, 4.60, 4.97; q = 0.5: 2.10 to 5.66). That is the leptons' direction: a small step between the heavy pair, a big step between the light pair (needed 2.82 vs 5.33).
- **It fits, with two knobs.** For 8 tongue triples (n_τ < n_μ < n_e, n up to 8) some q gives the step ratio 0.529, for example n = (1,4,6) q = 4.94, (2,5,8) q = 4.19, (1,3,5) q = 1.09, (1,2,3) q = 1.18. The exponent s in mass ∝ width^s then follows from the muon ratio and ranges 0.42 to 2.9.
- **It predicts nothing.** The tau ratio and Koide's Q follow from the two fitted ratios (Q = 0.66666 for every hit), so Koide is not a check. (This also corrects E431: Koide's Q is not independent of the two ratios.) Natural exponents appear (s = 0.983 for (1,4,6), 0.507 for (2,5,8)), but 8 random exponents hit s within 0.03 of 1/2, 1, 2 in 60 % of trials.
- Widths below 10⁻¹⁰ are lost to cancellation and were discarded.

**Plain English.** A driven wave in the medium does give a ladder of locking strengths with the right shape, and some rungs fit the muon and tau. But two adjustable numbers fit two measured numbers, and nothing says which rungs or what q is. Alive as an idea, not a result: it needs a rule that picks the rungs and the drive strength, and a prediction for something else (quark rungs or neutrino masses).

**Status:** **computed here** (exact Mathieu functions, q 0.02 to 6, triples n ≤ 8, only the a_n − b_n tongue width).

**Files:** [`r440_mathieu_tongue_ladder.py`](r440_mathieu_tongue_ladder.py) (about 1 min), results [r440](results/r440_mathieu_tongue_ladder.txt)
