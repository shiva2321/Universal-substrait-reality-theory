# E300 — The size match of grain counting is a cosmic number: real as "122 orders = the age squared", no evidence beyond the coincidence problem

*2026-12-14 · thread "Test why grain counting fits dark energy" · script r305 (`research/r305_size_match_is_h0_squared.py`; library `de_rules.py`) · results `results/r305_size_match_is_h0_squared.txt`, figure `figures/r305_size_match_is_h0_squared_overview.png` · block E300–E309 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question
E255 called the √N size of Λ "the one success" of version B: the past light cone holds 1.7 × 10²⁴³ Planck four-volumes, so 1/√V = 2.4 × 10⁻¹²² against an observed Λ of 2.8 × 10⁻¹²². Is that match real, or the old statement "Λ is about H₀²" in new clothes?

## Plain summary
- **The match is a pure cosmic number.** Λ [1/length²] times √V [length²] has no Planck length in it. So "Λ √V ≈ 1" says only that Λ is of the order of 1/(size of the universe)². The 122 orders of magnitude are just the age of the universe in Planck times, squared (8 × 10⁶⁰ squared). That part is **real and robust**: every cosmic length gives it (Hubble radius, horizon, V^(1/4)). It is shared by all horizon-type rules and by plain "Λ ~ H₀²". It is not luck, and it is not specific to grain counting.
- **The "17 % match" of E255 was a background accident.** E255 took V from the universe with the same matter and Λ = 0 (that universe has H = 0.56 H₀ today). The V that version B actually has is the past cone of the real history: **0.123 H₀⁻⁴ = 6.4 × 10²⁴² Planck 4-volumes, 1/√V = 3.95 × 10⁻¹²²**, so **Λ_obs √V = 0.72**, not 1.20 (E255's 1.7 × 10²⁴³ is also 3 % low: lam_bench's integrator gives 0.3315 where quadrature gives 0.3408). Other natural definitions of "the volume" give 4.2 (Hubble 4-volume), 5.1 (event horizon ball × age), 6.1 (de Sitter horizon), 15 (Euclidean S⁴) and 23 (particle-horizon ball × age): a spread of a factor 32. The coefficient in front (8π l_P²/l_d² in a counting picture) is known only to a factor 25 either way. **The observed size sits inside the natural range, at 45 % of its logarithmic width. That is all that can be said.**
- **It is exactly the coincidence problem.** The identity Λ √V = 3 Ω_Λ(t) · [H² √V] holds at every time, and the bracket depends only on the shape of the expansion history: 0.122 (radiation era), 0.183 (matter era), 0.213 (z = 1), 0.351 (today). So "Λ √V is of order one" and "Ω_Λ is of order one today" are the same sentence. For a Λ that does not move, Λ_obs √V(t) crosses 1 once, at t = 16.5 Gyr (1.2 times today's age); it is within a factor 2 of 1 for 11.4 to 24.4 Gyr (0.83 to 1.77 of today's age).
- **What the counting picture gives for the scale.** α = 8π (l_P / l_d)² with α = 0.72 means l_d = 5.9 l_P: the discreteness length would be a few Planck lengths. That is a reasonable number, not a derived one.

## Results

### 1. V today, three histories (quadrature check agrees to 10⁻⁵)
| history | V [H₀⁻⁴] | V [Planck] | 1/√V [Planck] | Λ_obs √V |
|---|---|---|---|---|
| real ΛCDM (Ω_m 0.315) | 0.1230 | 6.4 × 10²⁴² | 3.95 × 10⁻¹²² | **0.72** |
| Λ = 0, same matter (E255) | 0.3408 | 1.77 × 10²⁴³ | 2.38 × 10⁻¹²² | 1.20 |
| matter only, H₀ = 1 | 0.0338 | 1.76 × 10²⁴² | 7.5 × 10⁻¹²² | 0.38 |
(Λ_obs = 2.85 × 10⁻¹²² in Planck units, H₀ = 1.178 × 10⁻⁶¹.)

### 2. Other definitions of "the volume"
| definition | V [H₀⁻⁴] | ξ = Λ_obs √V |
|---|---|---|
| past light cone, real ΛCDM | 0.123 | 0.72 |
| past light cone, Λ = 0 background | 0.341 | 1.20 |
| Hubble 4-volume (4π/3) H₀⁻⁴ | 4.19 | 4.2 |
| Hubble ball × age | 3.98 | 4.1 |
| event-horizon ball × age | 6.05 | 5.1 |
| de Sitter horizon 4-volume | 8.93 | 6.1 |
| Euclidean S⁴ of the Λ universe (24π²/Λ²) | 56.1 | 15.4 |
| particle-horizon ball × age | 128 | 23.3 |

### 3. A constant Λ against a growing V
ξ(t) = Λ_obs √V(t) along the ΛCDM history: 0.018 at z = 3, 0.137 at z = 1, 0.325 at z = 0.43, 0.72 today, 1.45 at 20 Gyr, 3.1 at 32 Gyr. It crosses 1 once. Version B with Λ following V has no crossing (no coincidence) but fails the shape (E252, E253); a steady Λ has the crossing (the coincidence). Both cannot hold.

## What this changes
| earlier statement | now |
|---|---|
| E255 / THEORY_CURRENT: "1/√V = 2.4 × 10⁻¹²² against 2.8 × 10⁻¹²²" (17 % match) | with the real history it is 3.95 × 10⁻¹²² against 2.85 × 10⁻¹²² (Λ_obs √V = 0.72). The two-digit agreement came from the Λ = 0 background and from dropping the 8π; it is an order-of-magnitude statement. The V of E182, E250 to E254 (lam_bench, Λ = 0 background) stays in use for the random-walk simulations; only the size comparison is corrected. |
| "the √N size is the one success" | the 122 orders are explained (age² in Planck units), as by every horizon-type rule; the factor of order 1 and the "now" are the coincidence problem |

## Status of claims
[proved] Λ √V is unit-free; the identity Λ √V = 3 Ω_Λ H² √V (algebra). [computed] every number above (r305; cone volumes by two methods agree to 10⁻⁵). [convention, not derived] the range [1/8π, 8π] for the coefficient (ΔΛ ΔV ≥ 8π l_P² from the conjugacy with Λ/8πG; Ahmed–Dodelson–Greene–Sorkin astro-ph/0209274 use 8πG = 1 and run α = 0.01 to 0.02, which differs from E250's 0.15 to 0.25 by a factor of the order of 8π, as expected from the unit change).
**Limits:** flat ΛCDM with Ω_m = 0.315, H₀ = 67.4, background only; "natural volumes" are my list, not exhaustive.
