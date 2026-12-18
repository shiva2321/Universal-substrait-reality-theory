# E181 — In 3+1 D the propagator route works for a sourced field: exact mean, noise falls as 1/√N_eff, and a few smeared layers remove the femtometre limit

*2026-12-14 · script `r186_layered_propagator_3plus1.py` · results `results/r186_layered_propagator_3plus1.txt` (cache `results/r186_layered_propagator_3plus1_data.pkl`, `--replot` rebuilds in seconds, full run about 25 min on 4 cores) · figure `figures/r186_layered_propagator_3plus1_overview.png` · block E180–E189 · follows E82 and E180 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question (Shivam, via the coordinator)
E180 showed in 1+1 D that a causal-set wave defined by its retarded propagator is not heated. Does the same route work in 3+1 D, the real dimension, where a point has infinitely many near-light-cone ancestors? And what nonlocality length does it need?

## Plain summary
- **I built a "layered propagator" (my own construction, labelled as such) and tested it on a random sprinkling in 3+1 D.** The field at a point is a sum over its ancestors y of the source J(y), but only over ancestors with at most N_s other points between y and the point (N_s = 0 is exactly Johnston's link propagator; larger N_s smears over a few layers). All weights are positive. A single normalisation, derived analytically, makes the average exactly the ordinary retarded field.
- **The average is right and the noise is what the counting says.** Over 16 settings (150 or 100 random sprinklings each; static and oscillating Gaussian sources; distances D = 30 and 60, source widths σ = 3 and 5, N_s = 0, 3, 15, 60) the mean agrees with the exact field to −4.6 % to +1.5 % (most within 2 standard errors). The scatter falls as 1/√N_eff, from 22 % (plain links, σ = 3, D = 30) to 3 % (σ = 5, N_s = 60, N_eff = 995). The measured N_eff is 1.2 to 2.4 times *below* my Poisson prediction, so the noise is a bit worse than predicted.
- **Scaling.** N_eff falls as 1/D (ratio 1.9 for D 30 → 60), grows as √N_s (8.0 against 8.8 for N_s 0 → 60), and grows as σ^2.2 where the estimate says σ³ (σ/D = 0.1 to 0.17, not yet the asymptotic regime).
- **What it means for the real world [guess, extrapolated 40 orders].**
  - *Plain links (no smearing)* carry a source across the Hubble radius with 10 % noise only if it is larger than about 4×10⁻¹⁵ m (1×10⁻¹⁵ m for N_eff = 1). That is the same femtometre scale as Sorkin's (ℓ_P² R)^(1/3) = 3.2×10⁻¹⁵ m (gr-qc/0703099) and as E82's 4.3×10⁻¹⁵ m. All three follow the same scaling, (ℓ_P² × distance)^(1/3). So the femtometre in E82 is not peculiar to its local operator: the same scale reappears here for unsmeared links, as a limit on *source size* instead of a required smearing length (two different statements with one origin, not one number).
  - *With smeared layers* the threshold collapses. A source of 10⁻¹⁹ m (TeV light) reaches us from the Hubble radius with 10 % noise if the smearing length is ℓ_k ≳ 1.4×10⁻²⁸ m (≈ 9×10⁶ Planck lengths; multiply by 1.28 using the measured rather than the analytic constant). That is **one-sided and far below** the collider reach of locality (about 2×10⁻¹⁹ m). Any ℓ_k from 10⁻²⁸ m to 10⁻¹⁹ m works: a window of 9 orders, not a tuned number. E82's local route needed 4×10⁻¹⁵ m, 2×10⁴ above the collider bound.
- **Verdict for B's wave cost.** In this formulation B does not need the 10²⁰ ratio of E82. It needs either no smearing at all (accepting that sources below a femtometre are noisy at cosmic distances) or any smearing in a wide window. The price moves elsewhere: B has to be formulated through retarded propagators and not through a local action, and interactions are untested (see below).

## Method (r186)
- **Setting.** Poisson sprinkling, density ρ = 1 (discreteness length ℓ = 1) in the causal diamond between an apex and the observation point at distance D along the time axis, with a Gaussian source of width σ cut off at 4σ, static or oscillating (ωσ = 1).
- **Estimator.** φ_cs(x) = A_N Σ_{y ≺ x, n(y,x) ≤ N_s} J(y), with n the number of sprinkled points strictly between y and x. A_N = 1/[2π √(24ρ/π) g_N] and g_N = Γ(N_s + 3/2)/Γ(N_s + 1), derived from the coarea identity (interval volume πs²/24, retarded Green's function θδ(s)/(2π)). For N_s = 0, A_0 = 0.065 ρ^(−1/2), Johnston's link propagator.
- **Reference.** The exact retarded field G J and the exact G J² by 3D quadrature. Predicted N_eff = (G J)²/(A_N G J²).
- **Numerics.** numba, parallel over candidate ancestors, points sorted by time; layer counts capped at 60. About 2 to 8 s per sprinkling.

## Results

**P0–P2. Mean and noise [computed].**

| σ | D | source | N_s | exact φ | mean / exact − 1 (±s.e.m.) | std/φ | N_eff measured | N_eff predicted |
|---|---|---|---|---|---|---|---|---|
| 3 | 30 | static | 0 | 0.797 | +0.2 % ± 1.8 | 0.217 | 21 | 35 |
| 3 | 30 | static | 15 | 0.797 | +0.1 % ± 0.9 | 0.108 | 87 | 155 |
| 3 | 30 | static | 60 | 0.797 | −0.5 % ± 0.6 | 0.076 | 170 | 305 |
| 3 | 60 | static | 0 | 0.398 | −4.6 % ± 2.3 | 0.287 | 11 | 17 |
| 3 | 60 | static | 60 | 0.398 | −0.9 % ± 0.7 | 0.086 | 132 | 152 |
| 5 | 30 | static | 0 | 3.69 | −1.9 % ± 1.2 | 0.121 | 66 | 160 |
| 5 | 30 | static | 60 | 3.69 | −0.7 % ± 0.3 | 0.031 | 995 | 1410 |
| 3 | 30 | oscillating | 0 | 0.621 | −2.2 % ± 1.9 | 0.234 | 17.5 | 26 |
| 3 | 30 | oscillating | 60 | 0.621 | −0.3 % ± 0.6 | 0.076 | 173 | 231 |

(The full 16-row table is in the results file.) The small negative bias at plain links is of the size of the finite-density corrections and 1 to 2 standard errors; the mean is exact only to the order of the O(s_max) terms in the derivation.

**P3. Real-world reading [guess].** N_eff ≈ C g_N σ³/(D ℓ²) with C = 43.5 analytic and 26.6 ± 1.8 measured (so all required ℓ_k below should be multiplied by about 1.28). Required smearing length ℓ_k for N_eff = 100 (analytic C):

| source size σ | D = 1 kpc | D = Hubble radius |
|---|---|---|
| 1 m, atom (10⁻¹⁰ m) | Planck length | Planck length |
| nucleus (10⁻¹⁵ m) | Planck length | 1.4×10⁻³⁴ m |
| TeV photon (10⁻¹⁹ m) | 7×10⁻³² m | 1.4×10⁻²⁸ m |
| 10⁻²² m (electron size bound) | 2×10⁻²⁷ m | 4.5×10⁻²⁴ m |
| 10⁻²⁵ m | 7×10⁻²³ m | 1.4×10⁻¹⁹ m |

Plain links: N_eff = 1 at σ = 9×10⁻¹⁶ m for D = Hubble radius. σ_min at the Hubble radius falls from 4×10⁻¹⁵ m (ℓ_k = ℓ_P) to 2.7×10⁻²⁰ m (ℓ_k = 10⁻²⁷ m) and 1.3×10⁻²⁵ m (ℓ_k = 10⁻¹⁹ m).

**P4. A massive packet in 3+1 D [guess; do not rely on it].** A first-order calculation of the noise from the mass term gives, for a tube-shaped packet of radius s⊥, a relative amplitude noise δ = 4×10⁻²¹ (electron, s⊥ = 10⁻¹⁰ m), 4×10⁻¹¹ (1 m), 4×10⁻²⁵ (neutrino 0.05 eV, 1 m). If it adds up incoherently over 13.8 Gyr, the error power is 2×10⁻⁵ (electron, atomic size), 0.2 (electron, 1 micrometre), 2×10⁵ (electron, 1 m), 2×10⁻³³ to 2×10⁻²³ (neutrino). **But the same first-order reasoning predicted a wrong scaling in 2D (E180: it predicted m⁴ × width; the measurement is m³ with no width dependence), so the packet-size factor here is probably wrong too.** The safer reading is the 2D law: error power ≈ 0.26 (mℓ)²(m c t) = 1.6×10⁻⁷ (electron). The conversion to the swerve coefficient k of Kaloper and Mattingly (k < 10⁻⁶¹ GeV³) is ambiguous by about 24 orders (scattered momentum m or ħ/s⊥) and I claim no pass or fail from it.

## What this does NOT show
- It is a scalar, *massless*, *sourced* field with *known* sources. Spin ½ and spin 1 (derivative coupling, gauge invariance), self-interaction and the quantum state (the Sorkin–Johnston vacuum) are untested. The massive 3+1 D evolution is untested (P4 is a guess).
- A propagator is not an action. This is a way to define free retarded fields; there is no variational principle here. A feedback (interacting) theory is where E82's amplification came from, and it is not tested.
- The layered propagator is my construction. Its mean is a Lorentz-invariant nonlocal kernel with scale ℓ_k = ℓ N_s^(1/4); the equation it solves may have extra poles or ghosts, and microcausality holds only because the support is on ancestors. Not checked.
- Sizes tested are σ = 3 and 5, D = 30 and 60 in units of the discreteness length, with N_eff from 11 to 1000. The real-world table extrapolates by 40 orders of magnitude using the σ³/D law, which is only approximately confirmed (σ^2.2 at σ/D = 0.1–0.17).
- "10 % noise" (N_eff = 100) is my round number; a stricter observational limit would move the required ℓ_k up as the inverse square root.
- Nothing here touches candidate A.

## Status of claims
[derived by me, not published] the layered-propagator normalisation and the N_eff estimate. [computed] the 16-setting table: exact mean to within a few %, noise 1/√N_eff within 1.2 to 2.4×, scalings with D and N_s. [guess] all real-world numbers and the P4 estimate. [established] Sorkin's femtometre scale (gr-qc/0703099); the infinite valency of causal sets (Bombelli–Lee–Meyer–Sorkin 1987).

## Next
1. A 3+1 D massive wave (a link matrix for 10⁶ points) to measure the exponent and coefficient that E180 found in 2D.
2. A self-interacting field built from the propagator, to look for feedback growth; and a derivative-coupled (gauge) field.
3. Test the layered propagator's equation of motion for extra poles.

## References
Johnston, arXiv:1010.5514; Sorkin, "Does locality fail at intermediate length-scales?", gr-qc/0703099; Dowker–Henson–Sorkin, gr-qc/0311055; Philpott–Dowker–Sorkin, arXiv:0810.5591; Kaloper–Mattingly, astro-ph/0607485; Bombelli–Lee–Meyer–Sorkin, PRL 59, 521 (1987); Belenchia–Benincasa–Liberati, arXiv:1411.6513. In this repo: E81, E82, E180.
