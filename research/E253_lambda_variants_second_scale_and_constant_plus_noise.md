# E253 — Variants of B's Λ dynamics: Das's notch, noise from matter or structure, noise switched on late, constant plus noise

*2026-12-14 · thread "Build a dark-energy model for version B" · scripts r257 (`research/r257_lambda_variants.py`), r260 (`r260_early_free_variants_data_test.py`), r261 (`r261_const_plus_noise.py`); library `lam_bench.py`, `late_data.py` · results `results/r257_lambda_variants.txt`, `results/r260_early_free_variants_data_test.txt`, `results/r261_const_plus_noise.txt`, figure `figures/r257_lambda_variants_overview.png` · block E250–E259 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question
E252 proved that a Λ built from the past volume V alone has no way to be quiet early and large late. So a working Λ for version B needs a **second scale or a second ingredient** that is already in B's own rules. Brainstorm from those rules and test each idea through the same early and late tests as E250.

## Plain summary
- **Seven ideas tested; none gives a Λ that fits the late data, except one that gives up the idea.**
  1. **Das et al.'s "notch"** (switch Λ off around recombination): **no help.** At the amplitudes that matter (α ≈ 0.2) the nucleosynthesis limit, not the CMB one, is the binding early limit. The notch changes the early pass chance from 1.7 × 10⁻³ to 1.8 × 10⁻³.
  2. **Noise proportional to the matter fraction** (a coupling to the trace of the matter): early pass 4 × 10⁻² at α = 0.26 (the best of the "partly early-free" ideas), but the data test fails.
  3. **Noise proportional to the collapsed fraction** (only structure makes noise) **4. noise ∝ a²,** **5. noise switched on at z = 330, 6. at z = 32:** these are quiet early *by construction*: the early universe passes with probability **0.4 to 0.9**. They even pass the lenient "within 30 % of constant" rule: up to **1.6 × 10⁻⁴** (noise ∝ a², α = 0.7).
  7. **Constant Λ₀ plus the noise:** passes everything easily when the noise coupling is small (below). But then Λ₀ is an input and B explains nothing about its size.
- **The real supernova + DESI shape test kills every pure-noise version.** For each of the four early-free ideas I ran **3 × 10⁷** late histories: **none** lands within Δχ² < 4 of the best flat ΛCDM. The best of any of them is **Δχ² = 5.9** (noise ∝ a²). Within Δχ² < 9: 2, 0, 1, 2 histories in 3 × 10⁷; within 25: 42, 1, 14, 17. Median Δχ² about 1000 to 1700. So the per-history pass rate is **below 1 × 10⁻⁷** (95 % limit), and multiplying by the early factor (≤ 1) gives at most about **7 × 10⁻⁸**: the same order as the best measured value for ZAS (E251), and a thousand times below the lenient 30 % rule.
- **Why zero-mean noise cannot do it** (explained in E252): Λ = α S/V declines like 1/√V on a typical path, and V grows by about 245 between z = 1.5 and today, so if N = S/√V stayed put, Λ would change by √245 ≈ 15 over the range the data probe, while the data accept a few per cent (a heuristic; the measured pass rates above are the evidence). The only way to be steady is for S to *grow* like V, i.e. for Λ to have a **mean**.
- **Constant plus noise:** see the table below. In short, the data and the early universe together allow the noise coupling α up to about 0.01 (joint 0.5; 0.15 at 0.016, 0.024 at 0.03); that is 20 to 40 times below the amplitude (0.2 to 0.4) the noise would need to make Ω_Λ ≈ 0.69 by itself, so the noise is then just a small ripple on a constant.

## What was tested
Same engine as E250 (exact full-feedback simulation in two stages, early tests L1 to L3, late tests: Ω_Λ today in 0.65 to 0.72, 30 % steadiness at z = 0.25 to 1.5, z < 50 limit, and the supernova + DESI DR2 BAO shape test of E252). Variants change only the noise: dS = g(a) √dV ξ.

| variant | what it is | g(a) |
|---|---|---|
| notch | Das et al. (arXiv:2307.13743): Λ seen by the CMB window × (1 − exp(−½((z − 1100)/Δz)²)), Δz = 100 | 1 |
| matter | noise only from non-conformal matter (a coupling to T) | ρ_m / (ρ_m + ρ_r) |
| collapsed | noise only from structure: Press–Schechter collapsed fraction with σ(M) = 5 D(a) [guess for halos of about 10¹⁰ M☉] | F_coll(a) |
| pow2 | smallest power law | a² |
| step 330 / step 32 | no noise before a = 3 × 10⁻³ (z = 330) or 0.03 (z = 32) | 0 then 1 |
| const | constant Λ₀ (Ω_Λ = 0.685 without noise) + the noise | 1 |

Dropped for time: noise ∝ a, noise on at z = 3000 and z = 9, notch Δz = 200.
Caveat for the four early-free variants: the process was started at a = 5 × 10⁻¹¹ with S drawn from its stationary distribution, and its initial Λ then fades as 1/V. When α is large (0.7) this initial draw already kills 10 to 30 % of the histories (H² < 0 at the very start, an artefact). So "early pass 0.7" is really about 1.

## Results: early universe and the lenient late rule (r257)

| variant | α | early L1 | early L2 | P(today) | 30 % + z < 50 | joint L1 (lenient 30 % rule) |
|---|---|---|---|---|---|---|
| (E250 base) | 0.18 | 1.7e-3 | 2.8e-5 | 8.3e-4 | 1.5e-7 | 2.5e-10 |
| notch Δz = 100 | 0.18 | 1.8e-3 | 2.9e-5 | 8.4e-4 | 2.0e-7 | 3.6e-10 |
| matter | 0.26 | 4.1e-2 | 1.7e-2 | 1.0e-2 | 1.2e-6 | 5.0e-8 |
| collapsed | 0.43 | 0.80 | 0.80 | 1.4e-2 | 4.2e-5 | 3.4e-5 |
| **pow2** | 0.70 | 0.70 | 0.69 | 4.5e-2 | **1.6e-4** | **1.2e-4** |
| step 330 | 0.26 | 0.87 | 0.87 | 1.0e-2 | 1.4e-6 | 1.2e-6 |
| step 32 | 0.26 | 0.92 | 0.92 | 1.2e-2 | 1.0e-6 | 9.2e-7 |

Read this table with care: under the *lenient* rules the early-free ideas look like a rescue (best 1.2 × 10⁻⁴, a hundred thousand times better than the simple model). That is the trap of the 30 % rule: 30 % is much looser than what supernovae and BAO tolerate (a few per cent). The next table is the real test.

## Results: the supernova + DESI shape test with 3 × 10⁷ histories each (r260)

| variant | α | P(today) | P(30 % rule) | median Δχ² | min Δχ² | < 4 | < 9 | < 25 | < 100 |
|---|---|---|---|---|---|---|---|---|---|
| pow2 | 0.70 | 4.5e-2 | 1.7e-4 | 1090 | 5.9 | 0 | 2 | 42 | 5555 |
| collapsed | 0.70 | 4.7e-2 | 3.2e-5 | 1694 | 12.4 | 0 | 0 | 1 | 320 |
| step 32 | 0.264 | 1.2e-2 | 1.3e-5 | 1115 | 8.1 | 0 | 1 | 14 | 1067 |
| step 330 | 0.264 | 1.0e-2 | 1.1e-5 | 1122 | 8.2 | 0 | 2 | 17 | 914 |

(Counts of histories in 3 × 10⁷. Δχ² is against the best flat ΛCDM on the same data, 711.2; the best two-parameter (w₀, w_a) gains 8.4.) The notch and matter variants were checked with 5 × 10⁶ histories and also gave none below 4.

## Constant Λ₀ plus noise (r261)
Λ = Λ₀ + α S/V with Λ₀ = 2.056 H_ref² (Ω_Λ = 0.685 without noise). Stage 1 (early, exact full feedback, 4 × 10⁶ histories per α) and stage 2 (from the stage-1 survivors, 10⁶ histories). "Joint" = early level × P(Δχ² < 4 and z < 50 limit).

| noise α | early L1 | L1b | L2 | L3 | P(Δχ² < 4) | z < 50 ok | **joint L1** | joint L1b | joint L2 |
|---|---|---|---|---|---|---|---|---|---|
| 0.0005 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 0.001 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 0.002 | 1.00 | 0.93 | 0.93 | 1.00 | 0.995 | 1.00 | 0.995 | 0.93 | 0.93 |
| 0.004 | 0.97 | 0.64 | 0.64 | 1.00 | 0.89 | 1.00 | 0.86 | 0.57 | 0.57 |
| 0.008 | 0.73 | 0.35 | 0.34 | 0.10 | 0.68 | 0.98 | **0.49** | 0.24 | 0.23 |
| 0.016 | 0.42 | 0.18 | 0.10 | 0 | 0.48 | 0.76 | 0.15 | 0.066 | 0.037 |
| 0.030 | 0.20 | 0.083 | 0.020 | 0 | 0.25 | 0.47 | 0.024 | 0.0099 | 0.0024 |
| 0.100 (E252) | not run | | | | 0.0027 | | | | |

**Reading.** A noise coupling up to about **α ≈ 0.01** costs almost nothing (joint 0.5 to 1); at 0.03 the cost is a factor 40; at 0.1 the data test alone costs 400 (E252). The amplitude that the noise would need *to make Ω_Λ ≈ 0.69 by itself* is 0.15 to 0.4 (E250, E254), so with a constant in place the noise must be **20 to 40 times smaller than its natural size**. Nothing in B's rules says why.

## What this means
- **Every dynamics for B that starts from "Λ is a random walk with zero mean" fails the late data**, whatever second scale is added to quiet the early universe. The reason is the 1/√V decline (E252), not the early universe.
- **What passes is a constant.** A constant Λ₀ with a small noise on top is simply ΛCDM; the noise amplitude must be small, so B's own mechanism contributes a ripple that is small and, as far as these tests go, undetectable, while Λ₀'s size is put in by hand (as it is in A).
- **Brainstorm items from B's rules that were not run** (each has the same scale-free problem unless it brings a drift): an Ahmed–Sorkin closure other than the first Friedmann equation (E252's no-go covers any closure that uses V only); a different past (the Hubble volume instead of the causal past) and a "Λ conjugate to the volume of the *future*" version; noise from the number of *links* rather than elements. None of them contains a mean, and the mean is what steadiness needs.

## Status of claims
[computed] all tables (r257 for early and lenient late; r260 for the large data-test samples; r261 for constant + noise). [guess] σ(M) = 5 D(a) in the collapsed variant, the choice of α for each variant (a small scan, not an optimum), and the identification of "noise ∝ a²" and "step" as B-motivated (they are the smallest second scale, not derived from B).
**Limits:** background only, Pantheon+ diagonal errors (the pass rates are lower bounds), a start-up artefact for the early-free variants (see above), early limits are constant-fraction limits applied to a flickering share, and each variant was tested at two or three amplitudes only.
