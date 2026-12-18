# Check of the new research results r57–r67 and r75 (entries E52–E62, E70)

Date: 2026-12-13. Method: copied the folder to scratch (nothing in the project was edited). Re-ran all 12
scripts (r57, r58, r59, r60, r61, r62, r63, r65, r66, r67, r75) and diffed each regenerated results file
against the saved one. r62 was re-run **without its data cache**: by default it reuses
`results/r62_..._data.npz`, so a plain run only re-prints the cached numbers. Then each decimal number
in every E-entry was looked up in its script's results file, and the missing ones were checked by hand.
A few key numbers were recomputed independently.

## Result

* **All 12 scripts reproduce their saved results exactly** (only run-time lines differ). r62 from scratch
  takes 23 min and matches too.
* **Every number checked in E52–E62 and E70 matches its script's output.** Recomputed by hand:
  - the Kerr inner-horizon e-folding time, 39 µs for 10 M☉ at a = 0.7 (E62);
  - the Crab mean free path, 27 pc at a = 3.25 ℓ_P and 0.93 kpc at a = ℓ_P (E57);
  - the 2×10⁶ σ limit on weightless binding energy, 1/4.4×10⁻⁷ (E61).

## Caveats worth carrying into THEORY_CURRENT.md

1. **Most scorecard passes are not evidence for the medium.**
   - These rows are GR's own predictions re-expressed:
     - Mercury 42.99″ (r58 says so itself: "the same number because the flow metric is Schwarzschild");
     - GP-B 6606.1 / 39.2 mas/yr (r63 takes them from the GP-B team's GR calculation);
     - black-hole shadows;
     - binary pulsar decay.
   - They show that the medium language is **consistent** with GR. They cannot favour the medium over GR.
   - The **discriminating** rows are the ones that rule out alternatives: no swirl (5.2σ), undragged medium, retarded pull, density-and-flow GW, Galilean binding, cubic crystal, Poisson substrate.
   - The scorecard should say which rows are which.
2. **"Inertia = trapped energy to 0.2 %" (THEORY_CURRENT §1) overstates the test.**
   - 0.2 % is the ratio of total mass to total energy at A = 0.5 (1.0021), and the bare kink dominates it.
   - The test of the trapped oscillation energy alone is the slope, **1.011, i.e. 1.1 %** (r66 line 9).
3. **The E57 "kill" of a Poisson substrate rests on a long extrapolation.**
   - B = 0.0085 in Γ = B c k⁴ a³ was fitted at k·a ≈ 1.2–2.5, where the fitted power is k^4.13–4.18, not 4. It is then used at k·a ~ 10⁻¹³.
   - At N_s = 100 the margin is 74× (27 pc vs 2 kpc), so the kill is robust to an O(1) error in B.
   - At N_s = 10 the margin is only 2.3×, and the Lloyd-relaxed case (about 40× less scattering, about 1.1 kpc) is genuinely borderline.
   - The photon is also treated as a scalar wave (marked [guess] in r62).
4. **E57's "direction-free" 3D result is based on 4 samples.**
   - The (110) and (111) ratios are 1.018 ± 0.014 and 1.023 ± 0.013, i.e. 1.3σ and 1.8σ above 1. That is consistent with isotropy, but weakly.
   - Compared with the cubic lattice's +27 % the conclusion is safe, but "0 within noise" should carry the noise level (±1.5 %).
5. **r62's cache:** a default run silently reuses the cached data. To reproduce it, delete
   `results/r62_isotropy_random_substrate_data.npz` first. r66's cache is only used with `--replot`, as intended.

Trivial: r58 labels c_sig = 200 as "v/c = 0.003" (it is 0.0025, as E53 says).
