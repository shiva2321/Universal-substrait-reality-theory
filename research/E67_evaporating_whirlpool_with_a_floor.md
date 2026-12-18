# E67: What happens to the whirlpool as the hole evaporates? (r72)

*Date: 2026-12-13. Standalone entry, not merged into `LAB_NOTEBOOK.md`. It follows [E66](E66_how_long_does_the_outside_wait.md) and answers agenda item Q9c. Numbering: this thread uses E63–E69 and r68–r74.*

*Files:*
- *script: [`r72_evaporating_whirlpool_with_a_floor.py`](r72_evaporating_whirlpool_with_a_floor.py) (about 3 s; needs sympy, numpy, scipy, matplotlib)*
- *results: [`results/r72_evaporating_whirlpool_with_a_floor.txt`](results/r72_evaporating_whirlpool_with_a_floor.txt)*
- *figure: [`figures/r72_evaporating_whirlpool_with_a_floor_overview.png`](figures/r72_evaporating_whirlpool_with_a_floor_overview.png)*

## Question

E66 found that after the bounce the matter sits inside the inner horizon, held in by a river of space that flows inward faster than light between r₋ and r₊. The only classical way for it to reach our space is for the horizons to go away. Hawking evaporation shrinks the mass. With the density floor of E64 the hole has two horizons that approach each other. Does the horizon ever disappear, and what comes out?

## Results

**P1. The horizon exists if and only if M > M_min. Exact (sympy).**
- The river with a floor has u² = 1 − f(r) = M(2r³ − βM)/r⁴, with β = 3/(2πρ_c) = 1.166 ℓP² (E64).
- Its fastest point is at r_m = (2βM)^(1/3). There u_max² = (M/M_min)^(2/3), so **u_max/c = (M/M_min)^(1/3)** (sympy residual 0). M_min = √(16β/27) = 0.83 m_P = 1.8×10⁻⁸ kg, as in E64.
- A horizon is a place where the river outruns light. It exists exactly when M > M_min.
- For M < M_min the river is slower than light everywhere, so nothing is trapped.
- For 1 M☉, u_max/c = 4.8×10¹². The river must lose all but a Planck mass before the trapping ends.

**P2. Evaporation slows to a stop at M_min. Computed (semiclassical, photons only).**
- Model: Hawking temperature T = f′(r₊)/4π from the outer horizon of the E64 geometry. Power is blackbody emission from the horizon, P = (π³/15) r₊² T⁴. For Schwarzschild this reproduces 1/(15360π M²), which the script checks to five digits.
- As M falls toward M_min, the two horizons merge (r₋/r₊ → 1) and T goes to zero: T/T_Schwarzschild is 0.97, 0.62, 0.26 and 0.03 at M/M_min = 3, 1.1, 1.01 and 1.0001.
- Time to evaporate from M₀ down to M_min + Δ matches the Schwarzschild 5120π M₀³ (for example 1.609×10¹³ against 1.608×10¹³ at M₀ = 10³ m_P). Then there is a power-law tail.
- Near M_min, P ≈ Δ²/A, so **Δ ≈ A/t with A = 457** (Planck units; A(Δ) converges: 3065, 806, 543, 464, 457 for Δ = 10⁻¹ to 10⁻⁷). The smooth Hawking flow never reaches M_min in finite time.
- This is the known remnant behaviour of regular black holes (Hayward, PRL 96, 031103 (2006)).
- **The smooth tail stops being valid at Δ\* = 0.0165 m_P**, where the typical emitted quantum energy T equals the mass left above M_min. Below that, a single quantum can carry the hole through M_min, where no horizon exists. Reaching Δ\* takes A/Δ\* = 2.8×10⁴ Planck times after the M³ evaporation. *[semiclassical estimate; the step itself needs quantum gravity]*

**P3. Time budget for a solar-mass hole. Computed, except the remnant line.**

| Stage | Time |
|---|---|
| Wait for the CMB to cool below T_H = 6×10⁻⁸ K (E66) | 3×10¹¹ yr |
| Hawking evaporation, 5120π M³ | 2×10⁶⁷ yr |
| Tail to Δ\* | 1.5×10⁻³⁹ s |
| Remnant lifetime, published estimate ~M⁵ | 1×10¹³⁹ yr *(arXiv:2504.05492; not derived here)* |

- The exterior delay is therefore the M³ law of E66, plus the CMB wait. The tail adds nothing visible.
- By the time the horizon can disappear, all but about a Planck mass has left as Hawking radiation.

**P4. The river never reverses. Computed.**
- At fixed radius, the river speed falls as the hole shrinks. At r = 3r_b(M₀) for M₀ = 1000 m_P, u/c goes 8.8, 6.3, 4.0, 2.0, 0.9 as the mass drops to 1, 1/2, 1/5, 1/20, 1/100 of M₀.
- It stays above c somewhere until M < M_min.
- The outflow of the white hole is not the river running backwards. It is the hole letting go at the end.

## What this changes

| Statement | Status |
|---|---|
| The horizon disappears only when M < M_min (about 10⁻⁸ kg) | **Proved** within the E64 geometry (P1) |
| Evaporation of the E64 hole ends in a cold, near-extremal Planck-mass object | **Computed** (P2, semiclassical) |
| The outside delay is the evaporation time (M³) plus the CMB wait | **Supported** (P2, P3) |
| The raw energy "spat out" by the other end | **It is the Hawking radiation**, emitted slowly over ~10⁶⁷ yr for a solar-mass hole (P3) |
| What remains is released as a Planck-mass white-hole event | **Open**: the last quantum step and the remnant's life need quantum gravity (P2, P3) |
| The river reverses (flows outward) | **No**: the river weakens and the horizon goes away (P4) |

In one sentence: **the white-hole stage arrives after the hole has already radiated almost everything away, so it is a Planck-mass event at the end, not an outpouring of the star's energy.**

## Caveats

- Photons only. More particle species shorten the M³ time by a modest factor, not its scaling.
- The Hawking temperature is taken from the surface gravity of the effective metric. Greybody factors near extremality are not modelled.
- The inner-horizon instability (mass inflation, E64 P5) is not included. It could change the interior long before the end.
- The hole is treated as quasi-static. Near M_min the quantum step (Δ < Δ\*) is outside the model.
- The M⁵ remnant lifetime is a published estimate, not derived here.

## Next steps (proposed)

- **Q9d.** Derive the opposite-sign volume term of E65 from substrate physics.
- **Q9e.** Does the inner-horizon blueshift (E64 P5) end the story before the horizon does? A Vaidya-type run with the floor and an infalling flux.
- A consolidated statement for the theory document: [BLACK_HOLES_IN_THE_MEDIUM.md](BLACK_HOLES_IN_THE_MEDIUM.md).

## References

- Hayward (2006), *Formation and evaporation of non-singular black holes*, PRL 96, 031103
- Lewandowski, Ma & Yang (2023), PRL 130, 101501 (the exterior of E64)
- arXiv:2504.05492 (2025), white-hole remnant lifetime ~M⁵
- Hawking (1975), CMP 43, 199; Page (1976), PRD 13, 198 (photon-only emission power)
- E64, E65, E66 (this thread)
