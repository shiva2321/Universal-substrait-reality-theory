# E303 — Seven dark-energy rules fitted to supernovae + DESI DR2 + Planck: nothing that keeps the size idea fits better than a constant; the 1/√V-following part of Λ is below 0.3 %

*2026-12-14 · thread "Test why grain counting fits dark energy" · script r308 (`research/r308_rules_fit_sn_desi_cmb.py`; library `de_rules.py`) · results `results/r308_rules_fit_sn_desi_cmb.txt`, figure `figures/r308_rules_fit_sn_desi_cmb_overview.png` · block E300–E309 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question
E302 says a rule from the past and Planck units alone cannot work. Which rules with a second ingredient, or with a non-local piece, keep the idea "dark energy is set by the size of the cosmos" and fit supernovae, DESI BAO and the CMB, and pass the nucleosynthesis and CMB limits?

## Plain summary
- **The engine** (new, `de_rules.py`): Pantheon+ (1580 SNe, shape only, diagonal errors), the 13 DESI DR2 BAO numbers used absolutely (r_d from ω_m), the Planck 2018 matter density ω_m = 0.1430 ± 0.0011 and 100θ* = 1.04110 ± 0.00031 (typed from the A&A table), flat universe, background only. **Check: flat ΛCDM fits to Ω_m = 0.303, H₀ = 68.15, which is what DESI DR2 + CMB gives (0.3027 ± 0.0036, 68.17).** CPL (w₀, wₐ) gains Δχ² = −13.5 (w₀ = −0.81, wₐ = −0.66), in line with DESI's published preference. The engine therefore behaves.
- **Result table** (Δχ² against the best ΛCDM on the same data, early-limit flags for the best fit):

| rule | what it is | params | Δχ² | early limits (BBN / CMB / z<50) |
|---|---|---|---|---|
| ΛCDM | constant | 2 | 0 | pass |
| CPL | any smooth history (ceiling) | 4 | **−13.5** | pass |
| HDE-future | ρ = c²/L², L = future event horizon | 3 | **+62.4** (c = 0.715, Ω_m h² = 0.137) | pass (Ω_Λ(CMB) 7 × 10⁻⁵; z<50 max 0.019, just inside 0.02) |
| Ricci | ρ = α(Ḣ + 2H²) | 3 | +1465 (α = 0.33) | fails: Ω_Λ(CMB) = 0.12 |
| HDE-past | ρ = c²/R_p², particle horizon | 2 | +8371 | fails (share 1.0 at BBN) |
| tracker | ρ = α/(3√V) (B's mean field) | 2 | +7732 | fails (0.27 at BBN) |
| const + tracker | ρ = (Λ₀ + α/√V)/3 | 3 | 0 at α = 0 | pass at α → 0 |

- **How much of Λ may follow the cone volume?** For ρ_Λ = (Λ₀ + α/√V)/3 the data profile in α is: Δχ² = 1.0 at α = 0.0005, 2.0 at 0.001, **4.2 at 0.002**, 6.8 at 0.003, 12.9 at 0.005, 33 at 0.01, 97 at 0.02. So **α ≤ 0.002 at 2σ; the V-following piece is ≤ 0.27 % of today's dark energy**, and at that α it is 0.55 % of the energy at nucleosynthesis and 0.42 % at the CMB epoch (tight limit 0.36 %, loose 0.87 %). The zero-mean noise has a larger allowed amplitude (E252/E253: α ≲ 0.03), because its fluctuations average out in the distance integrals; a coherent V-following piece does not.
- **Holographic dark energy with the future horizon** is the one rule here that is quiet early by construction (Ω_Λ ∝ a² deep in the radiation and matter eras, 4 × 10⁻¹⁵ at nucleosynthesis) and keeps a horizon-sized Λ. With the Planck matter density imposed it is **excluded by Δχ² = +62**: the preferred c ≈ 0.7 wants Ω_m h² = 0.137, 5.6σ below the CMB value (that alone costs 29), and the BAO χ² rises from 14 to 39. **With the ω_m prior dropped it is only +2.4** (Ω_m h² = 0.130, 12σ below the CMB) and CPL is −10.6, so the verdict rests on the CMB matter density, which is measured independently of late dark energy. For c < 1 its w is below −1 today (−1.1) and heads for a big rip [Li 2004, recalled, not computed]; for c = 1 it is a constant. Its size is *c² times the future horizon*, so it keeps the "Λ ~ 1/L²" idea and still takes Ω_Λ(today) as an input (the amplitude of the a² mode).
- **Ricci dark energy** fails the CMB limit: its share is α/2 ≈ 0.17 (best α = 0.33) throughout the matter era (fixed share, E302), and the unphysical ω_m = 0.075 that makes it fit without the prior (Δχ² −8.8) shows that the data use it as a free fudge.
- **Control cases behave as expected:** the particle-horizon rule and B's mean-field tracker give H₀ = 42 and a share of 0.27 to 1.0 at nucleosynthesis.

## Method notes
- Each rule is a function ρ_Λ(a) (units h², 8πG/3 = 1). HDE-future solves Ω' = −2Ω(1+ε) + (2/c) Ω^{3/2} backwards from a = 1 with RK4; checked against its definition: L(1) = 1.27136 numerically (forward to a = e¹²) against c/(H √Ω) = 1.27121 (ratio 1.0001). Ricci solves a linear ODE for H². The tracker is a forward integration with the cone volume from the moment formula (as lam_bench), V recomputed from the actual expansion. Cone volume by this method agrees with quadrature to 10⁻⁵ (E300).
- r_d and r* scale as ω_m^(−0.24) around Planck's 147.09 and 144.43 Mpc; neutrinos are folded into matter and radiation; the same engine and priors are used for every rule, so Δχ² compares rules, not data sets.

## Status of claims
[computed] every number (r308, 14 s to 26 s per run). [typed from literature] Planck 2018 ω_m, ω_b, 100θ*, r*, r_drag (A&A 641 A6, Table 7), DESI DR2 BAO (E252), limits (E250). [assumed] r_s ∝ ω_m^(−0.24).
**Limits:** SN covariance not used (diag), CMB reduced to (ω_m, θ*) so rules that change the CMB without moving those two (lensing, ISW, growth) are untested; background only; the +62 for HDE-future depends on the ω_m prior as stated; two-parameter-like rules were fitted from 2 to 4 starting points, not exhaustively (a scan in c for HDE-future shows a single minimum at 0.7: Δχ² 219, 95, 63, 73, 105, 146, 237, 369 at c = 0.5 … 1.5).
