<a id="e323"></a>
## E323 — The cosmological lithium problem: no lever of the medium has the right size, and the ones with the right sign spoil deuterium (2026-12-14)

*Standalone entry; block E320–E329 / r325–r334. Thread "Test the theory on known physics puzzles". Revisits E210/E271 (texture-wave radiation), E253–E255 (B's ripple), E60 (A's flow sector) and E190 (mass scale ∝ B^¼).*

**Question.** Standard nucleosynthesis predicts about three times more primordial ⁷Li than old halo stars show. Can anything the medium does during nucleosynthesis lower it, without spoiling deuterium and helium-4?

**Method (r328).** The published BBN power-law fits of Fields, Olive, Yeh & Young (arXiv:1912.01132, Eqs. 16–19, retrieved 2026-12-14): each abundance ∝ (η/η₀)^a (N_ν/3)^b (G/G₀)^c (τ_n/879.4 s)^d, with ⁷Li exponents a = 2.09, b = −0.28, c = −0.72, d = 0.43 and D/H exponents −1.60, 0.40, 0.95, 0.41. **No full network was run.** I tried to install and run a published BBN code (PRyMordial) and the environment refused to run the downloaded code, so the sensitivities are the paper's (accurate to a few per cent for changes of tens of per cent). Levers: texture-wave gas (ΔN_eff = 0.30, E210), B's ripple (a share s = ±0.02 of the budget at BBN, entered as G × 1/(1 − s)), A's flow sector (G_cos/G_N = 1/(1 + 3c₂/2)) and the neutron lifetime.

**Status of the problem (typed; as retrieved 2026-12-14).** Prediction at Planck's η = 6.129×10⁻¹⁰: Y_p = 0.2470, D/H = 2.56×10⁻⁵ (±5 % from rates), ⁷Li/H = 4.7 ± 0.7 ×10⁻¹⁰. Observed (halo stars): Y_p 0.2449 ± 0.0040, D/H 2.55 ± 0.03 ×10⁻⁵, ⁷Li/H 1.6 ± 0.3 ×10⁻¹⁰ (a 2026 paper quotes 1.3–1.6). Deviation: D/H +0.1σ, Y_p +0.5σ, ⁷Li **+4.0σ** (a factor 2.9; 2.9–3.6 with the lower range). A 2026 reanalysis of ⁷Be weak rates (arXiv:2601.12438) finds them 2.5–10× *lower* than earlier estimates and no cure; ⁷Be(n,p) and ⁷Be(d,p) were measured at n_TOF and LUNA without a cure. Standard suspects: stellar depletion in the halo stars, or new physics.

**Results (computed here).**
| lever | ⁷Li | D/H | Y_p |
|---|---|---|---|
| texture gas, ΔN_eff = +0.30 | −2.6 % | +3.8 % | +1.6 % |
| B ripple, share +0.02 / −0.02 | −1.4 % / +1.4 % | +1.9 % / −1.9 % | +0.7 % / −0.7 % |
| A, c₂ = 0.013 (G_cos/G_N 0.981) | +1.4 % | −1.8 % | −0.7 % |
| A, c₂ = 0.05 (0.930) | +5.3 % | −6.7 % | −2.6 % |
| A, c₂ = 0.093 (E60's crude bound, 0.878) | +9.8 % | −11.7 % | −4.6 % |
| neutron lifetime 888.0 s instead of 879.4 s | +0.4 % | +0.4 % | +0.7 % |

- Needed: −66 %. The best lever lowers ⁷Li by 2.6 %.
- **A cure through one knob** (others standard): G_N × 4.5 (D/H becomes 10.7×10⁻⁵, +61σ; Y_p 0.42), N_ν = 141 (D/H +69σ), η = 3.7×10⁻¹⁰ (⁷Li fixed but D/H +25σ and the CMB's baryon density contradicted), or no lifetime that works. The power laws are only reliable for tens of per cent, so these rows show direction and the size of the wreck, not exact values.
- **A bound on A from deuterium:** the 95 % limit on c₂ is 0.06 with the 5 % D/H rate error (E60's crude 0.093), 0.025 if that error were 1 %.
- The medium has no mechanism for changing nuclear rates or constants during nucleosynthesis: E190's masses scale as B^¼, a vacuum constant that does not change at MeV temperatures.

**Plain English.**
- Making less lithium means speeding up or slowing down the early universe, or changing the number of baryons. Every such change that lowers lithium raises deuterium, which is measured to 1 %. That is why this problem has resisted a hundred ideas.
- The medium offers only small changes of the expansion rate. The best of them takes 3 % off lithium and nothing more. The one real contribution is a tighter limit on A's flow sector from deuterium (c₂ ≲ 0.06).
- So the medium neither helps nor hurts. The lithium problem stays with stellar physics or with nuclear and atomic physics, and no claim about it follows from the medium.

**Status:** sensitivities **published fits (typed)**; levers **computed here**; no network run; the E60/E210/E253 inputs **inherited**.

**Sources (as retrieved 2026-12-14):** [Fields, Olive, Yeh, Young, arXiv:1912.01132](https://arxiv.org/pdf/1912.01132); [arXiv:2601.12438](https://arxiv.org/pdf/2601.12438).

**Files:** [`r328_lithium_problem_levers.py`](r328_lithium_problem_levers.py) (instant), results [r328](results/r328_lithium_problem_levers.txt), figure ![E323](figures/r328_lithium_problem_levers_overview.png)
