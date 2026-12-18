<a id="e341"></a>
## E341 — Typed-input ledger and a re-run of the scripts from r76 up (2026-12-14)

*Standalone entry; block E340–E349 / r345–r354. Thread "Audit the whole theory for weak links". Supports [E340](E340_referee_audit_of_the_whole_theory.md). Scripts: [`r345_independent_spot_checks.py`](r345_independent_spot_checks.py), [`r346_rerun_all_scripts.py`](r346_rerun_all_scripts.py).*

**Question.** Which numbers typed from memory carry weight in the theory's verdicts, and are they right? Do the scripts from r76 upward still reproduce their saved results? (The earlier verification note covers r57–r75.)

## A. Typed inputs: checked against the source

| Input | Used in | Value in repo | Source I opened | Result |
|---|---|---|---|---|
| DESI DR2 BAO, 13 numbers (7 tracers) | E252–E255 (kills B's dark energy) | Table IV values | arXiv:2503.14738 Table IV | **all 13 match** (z 0.295 to 2.330, D_M/r_d, D_H/r_d, errors and correlations) |
| DESI DR2 + CMB neutrino mass sum | E272 | 0.064 eV (ΛCDM), 0.16 eV (w₀wₐ) | arXiv:2503.14744 | **match** (0.0642 and 0.163 eV, 95 %) |
| Electron size limit | E191, E271 (the "wall") | 2.8×10⁻¹⁹ m | hep-ph/0002172 (Bhabha, ALEPH+L3+OPAL, 183 and 189 GeV) | **match**, 95 % CL; it is a 1999–2000 compositeness/contact-interaction limit and later data are stronger, so every shortfall is conservative. Muon and tau sizes are *assumed* equal to it (flagged in E271) |
| Sumino cancellation α(m_τ) = α_F/4; residual δm_τ/m_τ ≈ 5×10⁻⁵, ΔQ ≈ 3×10⁻⁶ | E273 | same | arXiv:0812.2103 (ar5iv) | **match**; the paper calls it a speculation tied to U(3)×SU(2) unification at 10²–10³ TeV |
| GW-memory stack | E204, §4 | SNR 0.9, ~166 events | arXiv:2607.04909 | **match** (SNR 0.89 +0.29/−0.11; 166 +82/−55, called "optimistic"). A GWTC-5.0 hierarchical analysis (arXiv:2605.27500, Mitman–Isi–Farr) forecasts about 2000 detections for a 1σ constraint on the memory amplitude: a different statistic, so the 166 should carry "optimistic" |
| μ → eγ limit | E267 | < 4.2×10⁻¹³ | arXiv:2504.15711 (MEG II) | **outdated**: now < 1.5×10⁻¹³ (90 %); stricter, so E267's suppression requirement is larger still |
| Tau mass | E260, E266 | 1776.93 ± 0.09 MeV | PDG live | **match**. Individual results: Belle II 1777.09 ± 0.14, BESIII 1776.91 ± 0.15, KEDR 1776.69 +0.17/−0.19 ± 0.15, BaBar 1776.68 ± 0.43, Belle 1776.61 ± 0.37; full spread about 0.5 MeV, so E266's "scatter within 0.1–0.2 MeV" holds only for the precise ones. Koide's 1776.969 sits inside the spread (+0.43σ of the average, −0.1 MeV from Belle II) |
| Neutron 4π rotation | E110 | 704 ± 38° (Rauch 1975) | Rauch et al. 1975 PDF (OCR garbled) | **consistent**: the paper quotes a period of 144 ± 8 G·cm; 8/144 × 704° = 39°, matching ±38° |
| Planck N_eff = 2.99 ± 0.17 | E250, E271 | same | quoted in E250 from arXiv:2407.03508; recalled Planck 2018 | consistent, not re-fetched |
| ΔN_eff of two massless bosons at T_CMB | E210 | 4.40 | recomputed | **4.403** |
| Planck early dark energy limits | E250 | Ω_e < 0.0087 or 0.0036; z < 50: < 2 % | arXiv:1502.01590 abstract | abstract confirms the 2 % at z < 50; the per-combination numbers (section 5.1) were not retrievable. **Partly checked** |
| MS-bar lepton masses at M_Z (Xing–Zhang–Zhou 2012) | E261, E264 | typed from memory in the repo | I typed the values from memory independently (0.48657, 102.718, 1746.24 MeV) | both give Q(M_Z) − Q(pole) = +1.26×10⁻³; two recalls agree, **source not fetched** |
| Hawking viscous damping bound η ≲ 10⁹ Pa·s | E211 | GW170817 | recomputed damping exponent 8πGηd/c³ | η = 10⁹ Pa·s damps the amplitude 7.7 % over 40 Mpc; consistent, a factor 3–10 looser would also be defensible |

**Not checked (still typed):** Auger photon limits and the |η| < 0.0149 scenario (E141 cites arXiv:2112.06773, 2210.12959); Burkert et al. 2018 pressure map; Kaloper–Mattingly's 10⁻⁶¹ GeV³ (E81); neutrino weak size 10⁻¹⁸ m (E271); NuFIT 6.0 splittings (E264, E272; my arithmetic 7.49×10⁻⁵ / 2.513×10⁻³ = 0.0298 agrees with the repo); NANOGrav strain; MICROSCOPE, Rainville, Storz, GP-B, LVK m_g values (standard, recalled).

**Net.** No typed input I opened was wrong; one is out of date in a direction that helps the repo's argument (MEG II); one carries a hedge it needs (the 166 events). The inputs that carry the dark-energy verdict (DESI numbers) are right. The inputs that carry less weight than their prominence suggests are the Auger photon limit (one scenario only) and the electron-size limit applied to muon and tau.

## B. Re-run of scripts r76 and up

**How.** `r346_rerun_all_scripts.py` copies the scripts and data to a scratch folder (the saved results are never touched), runs each script with a 150 s limit (three at a time), and compares the new text output with the saved text after dropping run-time lines. A second pass gave the slowest scripts 900 s. Scripts numbered 300 and up belong to threads that were still running tonight and are excluded. Full list: [`results/r346_rerun_summary.txt`](results/r346_rerun_summary.txt).

**Result for the 80 scripts r76 to r279:**

| Outcome | Count | Which |
|---|---|---|
| Identical to the saved results | **46** | everything not listed below, including r167 (quantum leak), r175 (after 482 s), r196, r197, r205, r206, r210, r227, r235, r248, r262, r265 to r277, r279 |
| Finished, differences found | **9** | none physical, see next table |
| Did not finish in the time box | **21** | r87, r95, r165, r185, r186, r187, r195, r207, r208, r209, r237, r239, r246, r247, r251, r255, r256, r257, r258, r260, r261 |
| Failed to start | **4** | r217 (camb import failed even after pip install camb, not investigated), r225 (needs jax), r236 (needs JPL DE421 data), r240 (summarises r236) |

**The nine that differ (all explained, no physical number changed):**

| Script | Difference | Cause |
|---|---|---|
| r115 | 2.4e-31 vs 4.9e-31 (Schmidt weight) | floating-point roundoff |
| r145 | one line prints nan instead of +0.7 | r145 reads `results/r146_everpresent_lambda_summary.json`; it does not exist in a fresh scratch folder (ordering artefact) |
| r147 | third digit of one table (24.2 vs 24.0, 0.0108 vs 0.0109) | Monte Carlo noise |
| r166, r198 | `(45 runs, 50s)`, `[total time 11 s]` | run-time lines |
| r177, r179 | zero-mode mass 1.9e-16 vs 9.1e-17; 9.4e-12 vs 6.3e-12 | roundoff in numbers that are zero |
| r259 | section 1b missing | the saved output was made with the `--mc` flag |
| r278 | printed threshold "θ_min = 0 for r < 73.7" became "r < 0.7" | **latent bug**: the θ grid `np.linspace(0, 2π, 49)` contains both 0 and 2π, so `argmin` breaks the tie by roundoff. I checked: with `endpoint=False` the threshold is 73.7 again. The physics (analytic ratio 73.0, interior minima only for r in [72.93, 73.00]) is unchanged, so E274 stands; the saved line was right by luck |

**What this does and does not say.** 55 scripts (46 identical, 9 explained) reproduce their saved results in a clean folder. **The scripts that carry the heaviest verdicts are in the not-finished list**: B's wave tests (r87, r185, r186), the early-universe and late-data dark-energy runs (r187, r255 to r261), the E90 Unruh-temperature run (r95), the E202–E204 Monte Carlo (r207 to r209), and the pressure-bag scan (r195). They are long numba or Monte Carlo jobs designed to run for tens of minutes, not broken. The three-line check I could do on the dark-energy side (E340 M3) covers `late_data.py` only. **A two-hour overnight re-run of just those 21 scripts, three at a time, would close this.** The command is in the script's docstring (`--only r87,r95,... --timeout 7200`).


## C. What the re-run does and does not show

- A script that reproduces its saved text is evidence that the *code and the quoted number agree*, not that the physics is right. It would catch a stale number, a changed library, or a result pasted from an earlier version.
- Scripts that read another script's output file (r145 reads r146's summary) give a different line when run alone in a fresh folder; those differences are an ordering artefact of my scratch copy, noted where they occur.
- Long runs (the Monte Carlo of E202 and E203, the dark-energy histories of E250–E255, B's wave tests) were not completed in the time box; they are listed as "did not finish", not as failures.

**Status:** inputs **looked up**; re-run **computed here**. **Files:** [`r345_independent_spot_checks.py`](r345_independent_spot_checks.py), [`r346_rerun_all_scripts.py`](r346_rerun_all_scripts.py), results [r345](results/r345_independent_spot_checks.txt), [r346](results/r346_rerun_summary.txt).
