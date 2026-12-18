# E255 — Verdict: version B has no dark-energy dynamics of its own that fits the data; its Λ is an input, as in A

*2026-12-14 · summary entry of the thread "Build a dark-energy model for version B" · uses E250 (r255), E251 (r256), E252 (r258), E253 (r257, r260, r261), E254 (r259); scoreboard figure r262 (`figures/r262_dark_energy_scoreboard_overview.png`) · block E250–E259 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question (Shivam, via the coordinator)
"Find or rule out a Λ dynamics for B that passes early-universe (nucleosynthesis, CMB) and late-time (DESI, supernova) tests. Run Zwane–Afshordi–Sorkin's Model 2, Das et al.'s variants and any other well-motivated variant; brainstorm new ones from B's own rules; be quantitative and honest." Later Shivam added three ideas of his own: keep the √N fluctuation positive, a steady creation of new grains in voids, and the residual stress of a random packing with p = −ρ.

## Plain summary
- **Answer: ruled out, with one exception that gives the idea up.** I found no Λ dynamics built from B's own rules (a random walk with zero mean, in any of the forms tried) that is small early, steady late, and fits the supernova and DESI data. Everything tried falls below about **10⁻⁷** (per random history). The only thing that passes is a **constant Λ₀ plus a small ripple** (noise coupling up to about 0.01), and then Λ₀'s size is an input, as it is in A.
- **What was a real success:** the *size*. The past light cone holds 1.7 × 10²⁴³ Planck four-volumes, so 1/√V = 2.4 × 10⁻¹²² against an observed Λ of 2.8 × 10⁻¹²² (Planck units). This is Sorkin's estimate and it needs no tuning.
- **What fails is the time dependence**, and it fails for a reason that can be proved (E252): a Λ built from the past volume alone has a fixed share of the energy budget inside each era (2.7 α in radiation, 1.8 α in matter, only a factor 0.66 between them). So the amplitude that gives Ω_Λ ≈ 0.69 today gives 0.2 to 0.55 at nucleosynthesis and recombination, where less than 0.05 and 0.01 is allowed. A second scale is needed.
- **A second scale fixes the early universe but not the late one.** If the noise is switched off early (coupling to matter, to collapsed structure, as a², or only after z = 32 or 330) the early universe passes with probability 0.4 to 0.9. Under the lenient "within 30 % of constant" rule these even reach 10⁻⁴. But the real supernova + DESI shape test finds **none of 3 × 10⁷ histories per variant within Δχ² < 4 of ΛCDM** (best Δχ² = +5.9, typical 1000 to 1700): zero-mean noise makes Λ fall like 1/√V, and the data want a constant to a few per cent.
- **The published variants do no better.** ZAS Model 2: best about 2 × 10⁻⁸ to 7 × 10⁻⁸ (about 1 in 10⁷); Das et al.'s notch: no change.
- **Shivam's three ideas** (E254): (1) a positive √N Λ without noise gives Ω_Λ = 0.97 at nucleosynthesis when it gives 0.685 today; with the sign removed from the noise it is worse than signed noise (none of 8 × 10⁶ histories passes the early windows at any α from 0.03 to 0.25); (2) steady matter creation in the voids is Δχ² = +75 worse than ΛCDM with its rate as an input; creation proportional to H is exactly ΛCDM; (3) w = −1 comes for free in B (Lorentz invariance) but not the size.
- **What this does to A versus B.** Dark energy no longer favours or disfavours either: both have Λ as an input. B loses the claim to *explain* Λ (the 1.5 to 2σ "less steady" of E140 is replaced by a flat failure for the pure-noise version), and keeps its other advantages (one light cone by symmetry, E80; no tuned ratio for waves, E181). B's honest status: **not ruled out, not preferred.**

## Scoreboard (probability that a random history passes the early limits and the late tests; best amplitude)
Figure: `figures/r262_dark_energy_scoreboard_overview.png`. "Lenient" = Ω_Λ today in 0.65 to 0.72, within 30 % of constant at z = 0.25 to 1.5, z < 50 limit. "Data" = supernova + DESI shape test, Δχ² < 4 against the best flat ΛCDM (< = upper limit, no hit).

| model | early universe | lenient late rule (joint) | data test (joint) | entry |
|---|---|---|---|---|
| simple everpresent Λ (α = 0.18) | 1.7e-3 (L1) | 2.5e-10 | < 1e-10 (none in 6e7 within Δχ² < 9) | E250, E252 |
| + Das notch (Δz = 100) | 1.8e-3 | 3.6e-10 | < 1e-9 | E253 |
| ZAS Model 2 (best of grid) | 4e-3 to 6e-4 | 1.8e-8 | ≈ 7e-8 (measured) | E251 |
| noise ∝ matter fraction (α = 0.26) | 4e-2 | 5e-8 | < 2.5e-8 | E253 |
| noise on after z = 330 / 32 | 0.87 / 0.92 | 1.2e-6 / 9.2e-7 | < 1e-7 | E253 |
| noise ∝ collapsed fraction (α = 0.7) | 0.70 | 3.4e-5 | < 7e-8 | E253 |
| noise ∝ a² (α = 0.7) | 0.70 | **1.2e-4** | < 7e-8 (min Δχ² 5.9) | E253 |
| positive size, no noise Λ = α/√V | 39 to 274 × too big | excluded | excluded | E254 |
| positive noise Λ = α\|S\|/V | none of 8e6 passes, α 0.03 to 0.25 (L1 < 4e-7) | – | – | E254 |
| steady matter creation (constant Γ) | trivial | – | Δχ² = +75 vs ΛCDM, rate is an input | E254 |
| **constant Λ₀ + noise, α = 0.008** | 0.73 | – | **0.49** | E253 |
| flat ΛCDM with a flat prior on Ω_Λ | – | – | 0.07 | E250 |

## Two fair ways to read the Bayes factor
- **Against flat-prior ΛCDM** (which only has to land Ω_Λ in a window about 0.07 wide): B's best pure-noise rows are about 10⁻⁷ to 10⁻¹⁰, so K = 10⁻⁶ to 10⁻⁹ (ln K = −14 to −21): clearly disfavoured.
- **Against ΛCDM with a natural Planck-scale prior for Λ** (which makes the observed value a 10⁻¹²³ coincidence): B's size estimate wins by more than 100 orders. But that win belongs to the *size* statement, which any version of B shares, including constant + noise; it is not evidence for the *dynamics*.
Neither is a measurement of B. They bracket how one frames the question.

## What this changes in earlier entries
| earlier statement | now |
|---|---|
| E140: B's dark energy is "1.5–2σ less steady than DESI" | superseded for the pure-noise version: it is a failure by Δχ² ≈ 10³ typical, not a 2σ effect. For constant + noise it is not a test at all (the ripple α ≲ 0.03 is allowed) |
| E182: the early universe kills the simple model (≤ 10⁻³³ at every epoch) | too strict. Real limits cost 10⁻⁴ to 10⁻²; **the late data are the killer** (E250, E252) |
| E184 gap 1: "a dark-energy dynamics that passes both early and late tests" | answered: none from B's own rules; constant + noise passes by giving up the explanation |
| E200: "the only live Λ idea left is B's everpresent Λ" | that idea has now been tested in 7 variants of my own, in ZAS Model 2 and in Shivam's three versions, and fails; Λ stays an open input for both candidates |
| THEORY_CURRENT "decisive tests: B: dark-energy steadiness" | dark energy no longer separates A from B. The decisive tests are UHE photons (A) and, for B, interactions and 3+1 D massive waves |

## What is still lacking for B (re-ranked after this round)
1. **An interacting theory in propagator form** (E184 gap 2), the place where E82's heating came from.
2. **3+1 D massive wave and spin ½ / spin 1 fields** (E184 gaps 3 and 4).
3. **The swerve limit** (E81) with the correct momentum scale (E184 gap 5).
4. **Why the noise coupling is small** (new): if B's Λ is a constant plus a ripple, the ripple α must be about 0.01, 20 to 40 times below the value the noise would need on its own. Nothing in B's rules says so. A prediction survives: the ripple is bounded (α ≲ 0.03) and later surveys can tighten it.
5. **Not done, cheap to add:** other closures (Ahmed–Sorkin's HCEq, AccEq; E252's no-go covers any closure that uses V only), noise switched on at z = 3000 and z = 9, a different past volume, noise counting links rather than elements, the full Pantheon+ covariance (every pass rate here is a lower bound for it), and the CMB itself instead of the BAO + SN background.

## Status of claims
[proved] the era-amplitude constants (E252), Γ ∝ H equals ΛCDM, w = −1 for a Lorentz-invariant mean (E254). [computed] every number in the tables (scripts r255 to r262; 10⁶ to 6 × 10⁷ histories per row; subset simulation validated against brute force for ZAS). [established] the cited limits and models (Planck, BBN, DESI DR2, ZAS 2018, Das et al. 2023, Bombelli–Henson–Sorkin 2009). [guess] the σ(M) = 5 D(a) collapsed-fraction model, the choice of amplitude per variant (a scan, not an optimum), and the identification of the early-free noise laws as B-motivated.
**Limits of the whole round:** background-level tests only (no perturbations); constant-fraction early limits applied to a flickering share (lenient, so early costs are lower bounds); Pantheon+ with diagonal errors and 13 typed DESI numbers (pass rates are lower bounds); the early-free variants started at a = 5 × 10⁻¹¹ with a spurious start-up loss of 10 to 30 %.
