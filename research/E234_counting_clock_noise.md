# E234: Time as counting: how noisy is a clock made of counted causal-set elements? (r239)

*Date: 2026-12-14. Standalone entry (not merged into `LAB_NOTEBOOK.md`). Block E230–E239 / r235–r244. Verdict for the whole thread: [E235](E235_time_verdict.md).*

**Files:**
- script: [`r239_counting_clock_noise.py`](r239_counting_clock_noise.py) (about 25 min on 4 cores; numpy, numba, matplotlib; `--replot` rebuilds the figure from the cache in seconds)
- results: [`results/r239_counting_clock_noise.txt`](results/r239_counting_clock_noise.txt), cache `results/r239_counting_clock_noise_data.npz`
- figure: ![r239](figures/r239_counting_clock_noise_overview.png)

**Question (Shivam, via the coordinator).** "Time is just a way to measure change for something based on something else." Version B (causal set) says this in its purest form: the only thing that exists is a partial order of events, and the proper time between two events is *the number of ticks on the longest chain between them*. E25 already showed the mean is right (twin paradox from counting). New here: how *noisy* is that count, and could the noise be seen by a real clock?

Labels: **[established]** published · **[computed here]** · **[assumed]** · **[guess]**.

---

## Plain summary (for Shivam)

1. **Counting ticks gives a time that is exact on average and very quiet.** I scattered random points in a diamond-shaped region of spacetime (the standard causal-set recipe) in 2, 3 and 4 dimensions, up to 100,000 points, and counted the longest chain from the bottom tip to the top tip. The count is time. Its relative noise falls steadily as more points are counted: about N^−0.31 (2D), N^−0.28 (3D), N^−0.27 (4D).
2. **My 2D check matches the exact mathematics.** In 2D the exact result (Baik–Deift–Johansson) is mean 2√N and spread 0.9018 N^(1/6). I get 0.981 × the mean and 0.926 × the spread coefficient at N = 100,000, which is the known slow approach from below. So the code is right.
3. **In 3D and 4D the spread of the count barely grows at all** (spread ∝ N^0.05 ± 0.02 in 3D and N^−0.02 ± 0.06 in 4D). Because the count itself grows as N^(1/d), the relative noise falls fast.
4. **For a real one-second clock this would mean the counting noise is far below anything measurable, *if* the trend keeps going for 170 more orders of magnitude.** One second at one element per Planck volume is N = 1.6 × 10¹⁷² elements. With the measured 4D trend the count is stable to about 6 × 10⁻⁴⁷. The best clock ever built has 4.8 × 10⁻¹⁷ at one second. The bound would only be reached if the exponent were below 0.095; I measure 0.266 ± 0.055, so about 3σ above that. This is an extrapolation from 10⁵ to 10¹⁷², and I call it a guess.
5. **What this does not cover:** a real clock is made of matter, and matter coupled to the random order is a different (harder) problem. E82/E180/E181 found that this coupling, not the counting, is where B's noise cost lives. This entry shows only the floor set by geometry.

---

## 1. Method [computed here]

**Setup.** Causal diamond (Alexandrov interval) in d-dimensional Minkowski space, c = 1. N points drawn from a uniform Poisson process (N is the fixed number used for each sample), sorted by time. The causal relation is the light cone. The proper time between the bottom and top tips is estimated by L = number of points on the longest chain, the standard causal-set proper-time estimator [established: Brightwell & Gregory 1991]. L ≈ c_d N^(1/d) on average.

**Algorithm.** Longest-chain dynamic programme O(N²) in d = 3, 4 (numba, parallel over samples); patience-sorting longest increasing subsequence in d = 2 (rotate to light-cone coordinates, so the order is the product order and L is an LIS).

**Sampling.** d = 2: N = 10² to 10⁵ with 4000 down to 300 samples. d = 3 and 4: N = 100, 316, 10³, 3162, 10⁴, 2×10⁴, 5×10⁴, 10⁵ with 1500, 800, 600, 400, 200, 120, 80 and 48 samples. Exponents are log–log fits over the last five N.

## 2. Results [computed here]

| d | N = 10³ | N = 10⁴ | N = 10⁵ | spread σ_L ∝ | relative noise ∝ |
|---|---|---|---|---|---|
| 2 | σ/⟨L⟩ = 0.0451 | 0.0204 | 0.0102 | N^0.186 ± 0.008 (exact: 1/6 = 0.167) | N^−0.314 |
| 3 | 0.0613 | 0.0330 | 0.0162 | N^0.052 ± 0.022 | N^−0.282 |
| 4 | 0.0796 | 0.0462 | 0.0205 | N^−0.016 ± 0.055 | N^−0.266 |

- **2D check:** ⟨L⟩/(2√N) = 0.9814 and σ/N^(1/6) = 0.9263 at N = 10⁵; the limits are 1 and 0.9018. Approach from below is the known slow finite-size correction.
- **Means:** ⟨L⟩/N^(1/d) is still drifting upward with N (3D: 1.65 → 2.11, 4D: 1.52 → 2.07), so the fitted mean exponents (0.355 in 3D, 0.280 in 4D) are above 1/d. That is finite size, not a finding. I do not quote the asymptotic constants c₃, c₄; I did not verify them.
- **Statistical caution:** each σ_L comes from 48 to 4000 samples (relative error 1/√(2n): 10 % at 48 samples). The 4D σ_L is flat within that scatter, hence the ±0.055.

## 3. Extrapolation to a real clock [guess]

- Planck time 5.391 × 10⁻⁴⁴ s. A 4D diamond of proper time 1 s has volume (π/24)(1 s)⁴, i.e. **N = 1.55 × 10¹⁷²** at one element per Planck 4-volume. [assumed: density 1 per Planck volume]
- Straight-line extrapolation of the measured relative-noise exponent: **d = 4: 5.7 × 10⁻⁴⁷; d = 3: 1.3 × 10⁻⁴⁹.**
- **Sensitivity** (relative noise of a 1 s count against the assumed exponent γ, anchored at the measured 0.05 at N = 10⁴ in 4D):

| γ | 0.05 | 0.08 | **0.095** | 0.12 | 0.15 | 0.20 | 0.25 |
|---|---|---|---|---|---|---|---|
| 1 s count noise | 1.9 × 10⁻¹⁰ | 1.8 × 10⁻¹⁵ | **5.3 × 10⁻¹⁸** | 3.3 × 10⁻²² | 3.0 × 10⁻²⁷ | 1.2 × 10⁻³⁵ | 4.5 × 10⁻⁴⁴ |

- The best 1 s clock stability is 4.8 × 10⁻¹⁷ (Oelker et al., Nature Photonics 13, 714 (2019)) [measured], reached at γ ≈ 0.095. In 4D, γ = 1/4 − β with β the growth exponent of the spread; the bound is reached only for β ≥ 0.155. I measure β = −0.016 ± 0.055 (3.1σ away); in 3D β = 0.052 ± 0.022 against a threshold of 0.238 (8σ).
- The 2D exact β = 1/6 = 0.167 is above the 4D threshold 0.155. The data show β falling with dimension (0.19, 0.05, −0.02), which is why 4D passes; I have no proof it keeps falling, nor that it settles at a value below 0.155 for N → 10¹⁷².

## 4. Interpretation

- **Order is primitive, duration is counted.** B has no time label at all, only before/after. "How long" is a count; it is relational by construction. This is the sharpest version of "time is a way to measure change against something else".
- **The count is a geometric floor, not a clock.** Real clocks are matter. B's real noise cost (E81, E82, E180, E181) is from matter and fields interacting with the random order, and was found to be a window in smearing length rather than a tuned number (E184). This entry adds that the *pure counting* part is not a problem.
- **Does not decide A vs B.** A has an absolute substrate time that is not counted, so it has no such noise; it pays instead in the 10⁻²³ tuning (E80, E160). The numbers do not compete.

## 5. Honest limits

- Flat-space causal diamonds only; no curvature, no matter, no interactions.
- One estimator (longest chain). Other proper-time estimators (e.g., Myrheim–Meyer dimension, Riemannian-corrected counts) would have different noise.
- The extrapolation is 167 orders of magnitude beyond the data; the exponent could change (2D shows slow convergence to its exact value).
- The relation of "noise across random sprinklings" to "jitter of a real clock" is assumed: a clock sees one sprinkling, and the noise is a fixed pattern in the geometry (not necessarily random in time).
- 4D data are the noisiest (48 to 200 samples at the largest N).

## References

- **Brightwell & Gregory**, Phys. Rev. Lett. 66, 260 (1991) (length of the longest chain) [established]; **Baik, Deift & Johansson**, J. Amer. Math. Soc. 12, 1119 (1999) (2D exact) [established]; **Sorkin**, causal-set reviews [established].
- **Oelker et al.**, Nat. Photon. 13, 714 (2019) [measured].
- Repo: E25 (counted time, twin paradox, 2D noise), E81, E82, E180, E181, E184 (version B), E235.
