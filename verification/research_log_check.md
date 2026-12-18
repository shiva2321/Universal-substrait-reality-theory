# Check of the README research log (r01–r55) and the audit against their scripts

Date: 2026-12-13. Method: copied `Reality_theory/` to a scratch folder (no project file was edited), ran
`audit/run_all.py`, every `research/rNN_*.py` (default settings, plus r46 and r48 again at the larger grids the notebook records), and the seven archive scripts the
audit says it fixed. Each regenerated `results/*.txt` was diffed against the committed one. Then every number
in each README "Research log" row and in the audit section was searched for in the committed results file
of that script, and every number that was not found was looked up by hand.

## Bottom line

* **The code reproduces its own committed outputs.** The 4 audit modules regenerate their results byte for
  byte. Every research script run at its committed settings (all except r50 and r54; r48 at half size) regenerates a results file matching the committed one except
  for runtime lines and floating-point noise at the 1e-12 to 1e-16 level (r01 "-0.000" vs "0.000", r05,
  r12 eigenvalue ordering, r17, r23, r29 null variances, r43 5th decimal, r47's deliberately-imprecise
  double-precision column, r52, r55's noise floor). No physics number changed.
* **The README summaries match the results files.** No headline claim is contradicted by its script. The
  issues below are wording, rounding and one counting slip.
* **The fixed archive scripts reproduce the audit's "after" numbers:** 1.7513″ (cauchy_tensor_gravity),
  ω_e = 4395.9 cm⁻¹ (chemical_bonds), GPP eigenvalue 0.0814, force 8.0e-3 vs 6.25e-2 at r = 8
  (universe_simulation), Mercury 14.33″/cy and Bell S = 2.000 (master_theory_synthesis), HCP 0.943–1.117 c.

## Mismatches found (none changes a conclusion)

| Where | README / report says | Script output says | Severity |
|---|---|---|---|
| README audit item 4; audit report §6.4 row | 5 + 3/8 "shares that with **seven other** simple fractions" | a02 lists **7 fractions in total** inside 1σ, *including* 43/8 itself (53/10, 16/3, 59/11, 43/8, 27/5, 65/12, 38/7): six others | Counting slip |
| r17 | "infidelity < 10⁻¹⁵" | committed file: max infidelity **1.3e-15** (re-run: 7.8e-16) | Wording |
| r24 | "BD action on KR posets **is** −0.204 N²" | −0.204 is the asymptotic theory value; the computed values are −0.158, −0.170, −0.193, −0.199 at N = 32–256 (approaching it) | Wording |
| r27 | "Re-run: all 24 scripts reproduce" | not printed by r27; the claim comes from the notebook (E37), so this script does not check it | Unsupported by its own script |
| r31 | "its **patch count** is measured from today (0.54, not 1.6×10⁻⁸)" | 0.537 and 1.639e-08 are **suppression factors** 1/√N, not patch counts (the counts are 3.5–5) | Wording |
| r35 | "a medium 10⁸–10¹⁰ times less dense"; "Gμ/c² ≈ 10–900" | 6e7 to 6e9; 9–889 | Rounding (upward by ~1.7×) |
| r40 | "an electron-sized lump would weigh 10⁴⁸–10⁶⁸ electron masses" | that is the α = 1, nξ³ = 1 case only; across the four parameter sets the table runs 8e47 to 2.3e73 | Understates the range |
| r45 | "~10²⁹ would be needed" | λ₀ = 5.6e29 (≈ 6e29) | Rounding (down by ~6×) |
| r55 | "largest growth rate 8×10⁻¹³" | re-run gives 4.1e-12; it is a numerical noise floor and moves between runs | Noise, not a result |
| r13 | "only if μa < 3×10⁻⁸" | the script itself says this is an extrapolation of a fit over 6–7 decades, "an assumption, not a computation" | Caveat missing in README |

Everything else checked: every other number in r01–r55's README rows appears in its script's results
in the stated context (spot-checked in context for r06, r08, r09, r10, r13–r16, r19–r31, r35, r37, r40,
r43–r55).

## The GPU and large-grid scripts

The committed r42, r46, r48, r50 and r54 runs used a GPU or a larger grid than the script defaults.
Here they ran on a 4-core CPU.

* **r42** (128³, numba): **reproduces exactly** (only the runtime lines differ).
* **r48**: at the CPU default 96³ (box 48) the box is smaller than the horizon and the result is
  meaningless (ξ = 1.89 ± 0.44, drift +0.43, "NOT CLEARLY"). Re-run at **256³** (box 128, `R48_N=256`):
  **ξ = 1.46 ± 0.08, d ln ξ/d ln η = −0.13, range 1.34–1.59, Ω_s = 15.8 Gμ**, the same as the committed
  512³ GPU result to every printed digit of the summary, with independent per-η string counts. Confirmed.
* **r46**: at the default 256³ (`R46_T` default): length/volume ∝ t^−0.85 (committed 512³: t^−0.84),
  loops ℓ^(−1.22 ± 0.06) from 325 loops (committed: −1.18 ± 0.02 from 2655). The log-corrected fit is
  worse in the small box (7 % vs 0.6 %). Re-run at the committed **512³** settings
  (`R46_N=512 R46_T=20,40,80,160,320,640 R46_SEEDS=1,2`, 38 min on CPU): **reproduces the committed file**
  apart from one plaquette count (252140 vs 252139) and the runtime.
* **r50**: at the CPU default 128² (box 51) the two weakest couplings never fragment (the spin-quantum
  wavelength, 2π/(m/c_r) ≈ 45–63, does not fit in the box), so the table has "nan" there. The committed
  512² run is not contradicted. **But note a script fragility:** the verdict line still prints
  "fragmentation after 8-10 periods at every Omega" because it uses `nanmin/nanmax`, and the sentence
  "happens after 8.5-10 periods at every Omega" (line 380) is a fixed string, not computed. If a future
  run fails to fragment, the text will still say it did.
* **r54**: at the CPU default 96³ the drift fit returns `nan` for two of three core widths (box too
  small). Not re-run at 512³ (estimated several hours on this CPU), so r54's numbers (−0.138, −0.125,
  −0.086) are **not independently checked**.

## Not checked

* Correctness of the physics itself beyond "the script prints what the README says". The scripts' own
  internal checks (analytic limits, convergence) were left as written.
* The LAB_NOTEBOOK entries (only README rows and the audit were in scope).
* r56 (Koide package audit) is outside r01–r55; it ran and matched.
