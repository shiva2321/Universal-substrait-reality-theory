# E180 — Define a wave on a causal set by its retarded propagator and the heating of E82 goes away; what is left is a slow linear error that grows with mass (2D)

*2026-12-14 · script `r185_green_function_waves_2d.py` · results `results/r185_green_function_waves_2d.txt` (cache `results/r185_green_function_waves_2d_data.pkl`, `--replot` rebuilds in seconds; full run about 40 min on 4 cores, `--extend` adds missing configurations) · figure `figures/r185_green_function_waves_2d_overview.png` · block E180–E189 · follows E82 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question (Shivam, via the coordinator)
Version B (points random in spacetime, a causal set) pays a cost in E82: a wave on a random sprinkling is heated, and keeping it stable over the age of the Universe needs a nonlocality length about 2×10⁴ times beyond the collider bound. Is that cost built into B, or into the way E82 defined the wave dynamics?

## Plain summary
- **It was the definition, not B itself.** E82 let the wave obey the smeared Benincasa–Dowker equation B_ε φ = 0 and solved it point by point. Its weights alternate in sign, so tiny sampling errors get amplified into a growing field around the packet. Here I define the massive wave by its **retarded propagator** instead (Johnston's causal-set propagator, K = ½C(1 + (m²/2ρ)C)⁻¹ in 2D, all weights positive). Then the heating does not appear.
- **What happens instead (measured, 2D scalar).** The sprinkled wave is exact on average at every mass (a theorem, below). The scatter around the average grows **linearly in time, like a diffusion**, not exponentially: fitted s² ∝ t^p with p = 0.93 to 1.11 for all 12 runs with m ≤ 0.15 (m = 0.01 to 0.15 per Planck length, up to t = 2400). s² is the power of the error divided by the power of the packet.
- **The rate follows a clean law: rate = s²/t = 0.26 m³ (Planck units),** from m = 0.01 to 0.1 (rate/m³ = 0.259, 0.253, 0.255, 0.267, 0.256 for m = 0.01, 0.02, 0.03, 0.06, 0.1; fit exponent 3.09). It does **not** depend on the packet's width (exponent −0.09 over a factor 4) or wavenumber (exponent +0.01 over a factor 15). Long waves are not spared and short waves are not hit harder.
- **A massless wave is exact, by construction.** The free solution needs no mass term, so the sprinkled field is just the continuum solution sampled at the points. That part is not a finding; the substance is the massive case and (E181) the sourced case.
- **Reading it for the real world [guess: a 2D toy extended].** With rate = 0.26 (mℓ)²·(m c) per unit time, the error power after 13.8 Gyr is about 1.6×10⁻⁷ for an electron and 1.5×10⁻²⁵ for a 0.05 eV neutrino. E82's local rule needed fine tuning to 10⁻⁴¹ for the same job. A field of proton mass would be scrambled (10³), so the result is safe only for fields light enough; composite masses are not the field mass (guess), and unstable heavy particles live too briefly to matter (W: 4×10⁻³⁴).
- **What it does not settle.** It is 2D and scalar. The 3+1 D massive wave could not be evolved in this container (E181 tests the 3+1 D sourced field instead).

## Method (r185)
- **Rule.** On a Poisson sprinkling (density ρ = 1) the massive field obeys φ_i = φ⁰_i − (m²/2) Σ_{j≺i} φ_j, where φ⁰ is the exact massless solution with the same initial data (Johnston's 2D retarded propagator expanded in the mass). A Fenwick tree over the u = t − x ranks makes it O(N log N), so runs of about 10⁶–3×10⁶ points per sprinkle are possible.
- **Reference.** The exact continuum massive packet (Fourier sum), a right-moving Gaussian: width σ = 30, wavenumber k0 = 0.12 unless varied, region |x| ≤ 5σ + t.
- **Error measure.** s²(t) = (power of field − continuum solution) / (power of the continuum packet) per time slab; also binned in x, and the overlap with the exact packet.
- **Runs.** 14 configurations of 3 to 8 sprinklings each: m = 0.01 (T = 2400), 0.02 (T = 1600), 0.03, 0.06 (T = 800 and 2400), 0.1, 0.15, 0.25 (T = 800); width σ = 15, 60; k0 = 0.02, 0.06, 0.3; and a massless control.

## Results

**P0. The mean is exact [proved] and the massless case is exact [by construction].**
- φ_j depends only on points in the past of j. By the Campbell/Palm theorem for a Poisson process the average over sprinklings of Σ_{j≺i} φ_j is ρ∫φ over the past cone, so the mean field solves the exact continuum Volterra equation for every m.
- Massless: error power 10⁻²⁹ (rounding).
- Check on the seed-averaged error in 53 x-bins: χ² = 155, 301, 155 for 106 dof at m = 0.1, 0.06, 0.15. The excess over 106 is expected because the bins are correlated (the error is long-wavelength), so the test is not an independent confirmation; the theorem is.

**P1. Linear growth in time [computed].** Fitted exponents p of s² ∝ t^p, m ≤ 0.15: 1.03, 1.01, 1.04, 1.04, 1.04, 0.99, 1.01, 1.06, 1.07, 1.00, 1.11, 0.93. (m = 0.25 has s² ≈ 18 and p = 1.59: already beyond the linear regime.) The T = 2400 run at m = 0.06 has s² = 0.143 against 0.0439 at T = 800: ratio 3.25 for a factor 3 in time. The overlap with the exact packet stays 0.99–1.02.

**P2. Mass law [computed].**

| m | T | seeds | s²(T) | rate s²/T | rate/m³ |
|---|---|---|---|---|---|
| 0.01 | 2400 | 4 | 5.96×10⁻⁴ | 2.59×10⁻⁷ | 0.259 |
| 0.02 | 1600 | 5 | 3.11×10⁻³ | 2.03×10⁻⁶ | 0.253 |
| 0.03 | 800 | 8 | 5.23×10⁻³ | 6.89×10⁻⁶ | 0.255 |
| 0.06 | 800 | 8 | 4.39×10⁻² | 5.77×10⁻⁵ | 0.267 |
| 0.06 | 2400 | 4 | 0.143 | 6.20×10⁻⁵ | 0.287 |
| 0.10 | 800 | 8 | 0.194 | 2.56×10⁻⁴ | 0.256 |
| 0.15 | 800 | 8 | 0.920 | 1.21×10⁻³ | 0.358 |
| 0.25 | 800 | 8 | 17.8 | 2.35×10⁻² | 1.50 |

Weighted fit over m = 0.01 to 0.15: rate = 0.358 m^3.09. Local slopes: 2.97, 3.02, 3.07, 2.91, then 3.83 (the last step is entering the nonlinear regime). **My own first guess, s² = c m⁴ σ t from a first-order variance, failed on both counts (m⁴ and the factor σ)**; the measured law is m³ with no width dependence. I have no derivation of the m³ law, only the measurement.
- Width: s²(σ = 15, 30, 60) = 0.218, 0.194, 0.193. Wavenumber: s²(k0 = 0.02, 0.06, 0.12, 0.3) = 0.202, 0.203, 0.194, 0.212.
- Where the error sits in k: 77 % of its power at |k| < 0.5, 18 % within 0.1 of the packet's k0, mean k = 0.00. (The point-sampled error has a flat floor from sampling the wave itself, so the 77 % is a lower bound on the long-wavelength share.)

**P3. Real-world reading [guess].** Using rate = 0.26 m³ in Planck units (ℓ = 1) and t = 8.1×10⁶⁰ Planck times, s² = 0.26 (mℓ)²(m c t): electron (m = 4.2×10⁻²³ m_P) 1.6×10⁻⁷; neutrino 0.05 eV 1.5×10⁻²⁵; a field of proton mass (7.7×10⁻²⁰ m_P) 10³. If the rate were m⁴ instead (my first guess) the electron figure would be 10⁻²⁸ and the proton 10⁻¹⁵, which shows how much the small-mass exponent matters; that is why the extra runs at m = 0.01 and 0.02 were done.

## What this does NOT show
- It is 1+1 D, scalar. In 3+1 D the propagator has support only on the light cone (δ(s)) instead of the whole cone, so the coefficient and possibly the exponents differ. Nothing here fixes them.
- The "massless is exact" statement is a property of how the field is defined (the continuum solution sampled at the points). This is how causal-set free fields are normally built, but it means the causal set only enters through the mass term (and through sources, E181).
- A propagator is not an action. This route gives free-field propagation without heating; it does not give a Lagrangian, interactions or a quantum state. Interactions feed the noisy field back into the sources, and that feedback is exactly what amplified the noise in E82. I did not test it.
- The comparison with E82 is between two *definitions* of the dynamics, not between two measurements of one thing. Which is "the physics" is a modelling choice.
- The extrapolation to 13.8 Gyr uses a rate measured up to t = 2400 and m ≥ 0.01, a factor 10⁶⁰ in time and 10²¹ in mass, and a 2D coefficient. Treat the real-world numbers as orders of magnitude at best.
- 3 to 8 sprinklings per configuration; errors are standard errors of those.

## Status of claims
[proved] the mean is exact (Campbell/Palm). [computed] the linear growth in time, the 0.26 m³ law over m = 0.01–0.1, no dependence on width or wavenumber, the spectrum. [established] Johnston's 2D retarded propagator (Johnston, "Quantum Fields on Causal Sets", arXiv:1010.5514); Poisson sprinkling and swerves (Dowker–Henson–Sorkin, gr-qc/0311055; Philpott–Dowker–Sorkin, arXiv:0810.5591). [guess] the real-world numbers.

## Next
1. A 3+1 D massive evolution (needs the link matrix with infinite valency; a smarter neighbour search or a bigger machine). E181 tests the sourced massless 3+1 D field instead.
2. Interactions: a self-coupled field built from the propagator, to see whether feedback re-creates the E82 growth.
3. A derivation of the m³ law (and why the packet width drops out), which would also give the 3+1 D exponent.

## References
Johnston, arXiv:1010.5514 (thesis) and PRL 103, 180401 (2009); Dowker, Henson, Sorkin, gr-qc/0311055; Philpott, Dowker, Sorkin, arXiv:0810.5591; Benincasa, Dowker, PRL 104, 021301 (2010); Sorkin, gr-qc/0703099. In this repo: E80, E81, E82.
