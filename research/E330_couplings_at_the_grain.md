# E330 — The three measured couplings, run up to the grain scale (r335)

*Date: 2026-12-14. Forces thread (E330–E339). Standalone entry.*
*Files: [`r335_couplings_at_the_grain.py`](r335_couplings_at_the_grain.py), [`results/r335_couplings_at_the_grain.txt`](results/r335_couplings_at_the_grain.txt), [`figures/r335_couplings_at_the_grain_overview.png`](figures/r335_couplings_at_the_grain_overview.png). Runs in about 10 seconds.*

## Question

If the medium has one grain scale (taken as the Planck mass), what do the electromagnetic, weak and strong couplings look like *there*, and do they meet? A derivation of one grain coupling would fix all three low-energy couplings (and the weak mixing angle) if they started equal. This is the cleanest "derive rather than fit" test for the strengths of the forces.

## What I did

Standard Model gauge couplings at two loops (Machacek–Vaughn), with the top Yukawa (its one-loop running), hypercharge in GUT normalisation (g₁² = (5/3) g′²), started at M_Z from PDG-style inputs (1/α = 127.951 ± 0.009, sin²θ_W = 0.23122 ± 0.00004, α_s = 0.1180 ± 0.0009, y_t = 0.95 ± 0.02). Monte Carlo over the input errors. Top and Higgs thresholds are neglected (checked: moves 1/α at the grain by under 0.1). Two look-elsewhere tests follow in sections F and H of the script.

## Results (computed here)

**A. Values at the Planck mass (1.22×10¹⁹ GeV).** 1/α₁, 1/α₂, 1/α₃ = 33.05, 49.15, 52.90 (two loops; one loop gives 33.29, 49.46, 52.41). Experimental error is 0.01, 0.01, 0.06. In the standard hypercharge normalisation (g′) the first value is 55.08. So g² ≈ 0.23, 0.26, 0.24: all three are weak at the grain.

**B. Pairs cross at different scales.** α₁ = α₂ at 1.1×10¹³ GeV (1/α = 42.2); α₁ = α₃ at 1.7×10¹⁴ GeV (40.4); α₂ = α₃ at 2.9×10¹⁶ GeV (46.1). The three crossings are spread over 7.9 e-folds.

**C. No single meeting point.** The closest approach is at 1.7×10¹⁴ GeV with 1/α = 40.4, 43.6, 40.4 (spread 3.2). To meet, the three would have to move by 1.5, −1.7, 1.5 in 1/α: a threshold correction of that size is possible with new heavy states, but the Standard Model alone does not unify. The formal χ² (about 10⁵) is huge only because α_em and sin²θ_W are known to 10⁻⁵. At the Planck mass itself the spread is 20 in 1/α (44 %).

**D. The hypercharge normalisation is a convention.** With the standard g′ (k = 1) the three are 55.1, 49.2, 52.9 (spread 11 % of the mean, max − min). With the SU(5) factor (k = 5/3), 33.1, 49.2, 52.9 (44 %). With k = 4 or 36 the spread is 100–150 %. The 11 % is a feature of one convention.

**E1. The textbook test.** Take α₁ = α₂ at 1.1×10¹³ GeV and give α₃ the same value there. Running down predicts α_s(M_Z) = 0.074 against 0.1180 ± 0.0009 (49σ off). This is the standard failure of the Standard Model to unify.

**E2. All three equal at the Planck mass, run down.** Two normalisations tried; one common value scanned to minimise the relative misfit of 1/α_em, sin²θ_W and α_s:

| normalisation | 1/α_G | 1/α_em(M_Z) | sin²θ_W | α_s |
|---|---|---|---|---|
| SU(5), k = 5/3 (3/8 at the grain) | 52.6 | 164 (28 % off) | 0.2015 (−13 %) | 0.1226 (+4 %) |
| standard g′, k = 1 | 52.8 | 129.3 (1 % off) | 0.2570 (+11 %) | 0.1195 (+1 %) |

So with k = 1 and one number, 1/α_G = 52.8, the electromagnetic and strong couplings come out within 1 % and the weak mixing angle 11 % high.

**F. Remark "g² ≈ 1/4 at the grain".** The mean g² is 0.240 (3.8 % from 1/4). A random number in (0.1, 0.5) lies within 4 % of some p/q with q ≤ 8 in 52 % of cases. No evidence.

**H. How surprising is the near-equality?** Null: each 1/α_i(M_Z) drawn log-uniform within a factor 2 of its measured value (my choice of prior), one-loop running, best of the two normalisations k ∈ {1, 5/3}. Chance that random couplings are as equal as observed: 23 % if any scale between M_Z and M_Pl is allowed (2.1 bits), 4.0 % if only the Planck mass is allowed (4.6 bits). Further normalisation or scale choices would cost more.

## Verdict (plain words)

- **Established:** at the grain the three couplings are all weak and roughly equal (1/α between 33 and 53; with the standard hypercharge convention within 11 %). That is why every low-energy strength is built by running, not by the grain value itself (E331, E332).
- **Does not work:** the three do not meet at one point in the Standard Model alone, and 3/8 at the grain gives the wrong sin²θ_W (0.20 against 0.231). A derived unified coupling is not available.
- **A hint, not a derivation:** one common value 1/α_G = 52.8 in the standard hypercharge convention reproduces α_em and α_s to 1 %. Counting the normalisation choice it is a 1-in-25 coincidence (4.6 bits). It cannot be promoted without a reason for the normalisation and the scale.

Status label: **computed; no derivation of a coupling value**.

## References

- Machacek & Vaughn, Nucl. Phys. B 222, 83 (1983); B 236, 221 (1984) (two-loop gauge and Yukawa β functions). Coefficients typed from memory and reproduced standard crossing scales (1×10¹³, 3×10¹⁶ GeV) and y_t(M_Pl) ≈ 0.39.
- (from memory) Georgi, Quinn & Weinberg, PRL 33, 451 (1974) (couplings as a unification test).
- Look-elsewhere method: audit/a02_numerology.py; E336 (this thread).
