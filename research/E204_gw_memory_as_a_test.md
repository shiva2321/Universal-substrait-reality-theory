# E204 — Gravitational-wave memory as a test: what could erase it, and can it tell A from B? (r210)

*Date: 2026-12-14. Follow-up to E120 (agenda Q7, Shivam's "history of disturbances" idea). Standalone entry.*
*Files: [`r210_gw_memory_as_a_test.py`](r210_gw_memory_as_a_test.py), [`results/r210_gw_memory_as_a_test.txt`](results/r210_gw_memory_as_a_test.txt), [`figures/r210_gw_memory_as_a_test_overview.png`](figures/r210_gw_memory_as_a_test_overview.png). Runs in about 5 seconds.*

## Question

E120 showed the medium's texture keeps a permanent displacement after a wave passes (memory). Three things were left open:
1. What property of a medium would make it *forget*, and is that something we can test?
2. How hard is the measurement now?
3. Can memory separate the two surviving candidates (A: rest-frame substrate, B: random in spacetime)?

## What I computed

**A. Exact step response with a restoring term (scalar toy, computed here).** For a field with a mass-like restoring term μ, the step response at distance r is exactly
R(τ) = 1 − rμ ∫₀^W J₁(μw)/√(r²+w²) dw, with W = √((r+τ)² − r²).
At large distance this becomes J₀(μ√(2rτ)). Checked numerically: the two agree to 10⁻⁴ to 10⁻³ for μr = 200 (a few 10⁻² at μr = 20, as expected). At late times it tends to the Yukawa value e^(−μr) (checked at μr = 3: 0.0498 vs 0.0498). So a restoring term does not delete the step instantly. It lets it ring away over a time τ_c ≈ 1/(2rμ²).

**B. Friction vs a restoring force (finite-difference run, computed here).** Radial equation u_tt + Γu_t + μ²u = u_rr, source switched on at the centre, watched at r = 100.

| case | h at +20 | +100 | +300 | +1500 | late value |
|---|---|---|---|---|---|
| no friction, no mass | 1.03 | 1.01 | 1.00 | 1.00 | 1 |
| friction Γ = 0.02 | 0.41 | 0.50 | 0.63 | 0.80 | → 1, slowly |
| mass μ = 0.02 | 0.67 | −0.01 | 0.20 | 0.14 | Yukawa 0.135 |

- Friction run matches the diffusion law erfc(r/2√(t/Γ)) to 1% (0.626 vs 0.617 at t = 400, 0.804 vs 0.803 at t = 1600).
- So **friction does not erase the final displacement, but it dims the sharp step and turns the arrival into a slow diffusive tail** (time ~Γr²/c²). Over a real observation window strong friction looks like "no memory".
- A **restoring (mass-like) term removes the displacement for good.**
- Friction strong enough to matter would also dim the waves by e^(−Γr/2c). Standard-siren distances (GW170817) agree with the light distance to tens of percent, so Γr/2c ≲ 0.2. [Rough, my reading of that result, not recomputed here.]

**C. Reach (order of magnitude, computed here).** Criterion: τ_c ≥ 1/ω, i.e. μ_max = √(ω/2r).

| band / source | largest mass a memory step tolerates | vs present bound 1.27×10⁻²³ eV (LVK GWTC-3) |
|---|---|---|
| LIGO 10 Hz, 410 Mpc | 1.8×10⁻²³ eV | 1.4× looser: no gain |
| Einstein Telescope 3 Hz, 1 Gpc | 6.3×10⁻²⁴ eV | 2× tighter |
| DECIGO, supernova at 10 kpc | 3.6×10⁻²² eV | 29× looser: no gain |
| LISA 1 mHz, 3 Gpc | 6.6×10⁻²⁶ eV | ~190× tighter |
| pulsar timing 1/(10 yr), 100 Mpc | 6.5×10⁻²⁸ eV | ~2×10⁴ tighter |

Rescaling E150's shear-modulus bound (1.0×10¹⁰ Pa at 1.27×10⁻²³ eV, scaling as m_g²) gives about 26 Pa at the pulsar-timing reach. [That rescaling is only as good as E150's.]

**Where the measurements stand (from the literature as fetched on 2026-12-14).**
- NANOGrav 15-year memory search (arXiv:2502.18599): no detection, maximum Bayes factor 3.1, limits not below h ~ 10⁻¹⁴ in the best sky regions.
- LVK stacking of 84 binary black holes (GWTC-4.0, arXiv:2607.04909): log₁₀ B = 1.38 ± 0.79 for the (2,0) mode, memory-only SNR 0.9 (1.4 with six more events); about 166 (+82/−55) events needed for decisive evidence.
- **This corrects E120**, which said about 45 stacked events would give 3σ. The measured stack needs several times that.

**D. Can memory separate A from B?** The grain corrections (ka)² at memory frequencies (10 Hz) are 10⁻⁸² for A (3.15 ℓP) and 7×10⁻⁴³ for B (the 4×10⁻¹⁵ m nonlocality of E82's toy). Memory probes wavelengths of 10⁴ to 10²⁶ m; the difference between A and B lives at the Planck-to-collider scale. **Memory cannot tell A from B.**

## Verdict (plain words)

- The medium's long-wavelength texture keeps the displacement, as GR says. That is now quantified, with the one clear way to lose it: a mass-like or shear-stiffness term.
- Memory is **a far-infrared rigidity test**. It only adds to what we know if a memory step is seen at low frequency (pulsar timing or LISA), where it would improve the graviton-mass-type bound by 2–4 orders of magnitude. In the LIGO band it adds nothing.
- Nobody has measured memory yet, so the test is not decisive today. A detection at the GR size would be a pass; a clear absence of a step well above sensitivity at low frequency would point to a restoring term.
- It does **not** help choose between A and B. The deciding tests stay as before: the UHE photon fraction (A) and dark-energy steadiness and the 3+1D causal-set wave test (B).

Status label: **test defined, not decisive; cannot separate A from B**. Scalar toy for the time profile, so the tensor (Fierz–Pauli) case differs in detail (prior art, arXiv:1805.02240: the Yukawa factor e^(−m_g r)/r and a finite shift of the tensor structure).

## References

- Zel'dovich & Polnarev 1974; Braginsky & Thorne 1987; Christodoulou 1991 (memory).
- arXiv:1805.02240, "Graviton mass and memory".
- arXiv:2502.18599 (NANOGrav 15-year memory), arXiv:2607.04909 (LVK GWTC-4.0 memory stacking).
- E120 (memory in the medium picture), E150 (shear-modulus bound from LVK m_g).
