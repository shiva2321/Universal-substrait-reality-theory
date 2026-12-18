<a id="e193"></a>
## E193 — Does a pressure-balanced bag fall and move like a mass? Time-dependent test in 1+1 D (2026-12-14)

*Standalone entry; block E190–E199 / r195–r204. Script `r198`.*

**Question (Shivam).** If mass is trapped energy held by the medium's pressure, then the object should resist pushing by E/c² and should fall like a point mass of the same energy. E190 checked this for static bags with an exact stress integral. Here the full field equations are evolved in time, which also covers bags that are not exactly balanced and so breathe.

**Method (r198).**
- Medium: a real field σ with a false vacuum (energy density B above the true vacuum σ = v). Trapped wave: a complex field φ with mass g·σ, so it is light inside the bubble and heavy outside. Same model as E190, planar.
- A static bag with N = 8 quanta is found by minimising E[σ] = ∫(σ′²/2 + U) + N·ω₀[σ] (λ = 4, g = 3, B = 0.2, v = 1). The full equations are then evolved with velocity Verlet, dt = 0.02, dx = 0.05:
  - σ_tt = N ∂ₓ(N σₓ) − N²[U′(σ) + 2g²σ|φ|²]
  - φ_tt = N ∂ₓ(N φₓ) − N² g²σ²φ
  - N(x) = lapse (1 except in the fall test)
- Tests: (1) rest; (2) fall in the curved lapse N = √(1 + 2gx) with g = 0.0015, as in E61, for a balanced bag and for bags compressed or stretched by 30 % (they breathe); (3) an exact Lorentz-boosted bag (v = 0.6); (4) the integrated internal stress.

**Results (computed here, r198).**
- **The static bag.** ω = 0.2805, M = 4.941, bubble width 10.9. The wave carries 45 % of M. ∫T^xx = −1.2×10⁻⁴ (against M = 4.94), the von Laue condition. The charge is Q = N to 6×10⁻⁶. The thin-wall formula Nπ/L + BL + 2S gives 4.957 at this L, within 0.3 %.
- **At rest (T = 200).** Energy drifts by 4×10⁻¹⁰ and the charge by 2×10⁻¹⁵. The centroid wanders by 1×10⁻⁹. The bag does not radiate.
- **Weight.** Released at rest in the lapse, the centroid falls like a point mass of the bag's energy. The geodesic is X(150) = −16.592.
| bag | fall / geodesic | X(150) | internal stress, time average / E |
|---|---|---|---|
| balanced | 0.9999 | −16.590 | −4×10⁻³ (swing −0.01 to 0) |
| compressed 30 % (breathes) | 0.9985 | −16.572 | −8×10⁻³ (swing ±0.29) |
| stretched 30 % (breathes) | 0.9988 | −16.566 | +6×10⁻⁴ (swing ±0.23) |

  (Internal stress is ∫T^xx minus the momentum-flux term P²/E of the motion. A falling bag also carries that term, which is how a moving mass behaves.)
- **Inertia.** An exact Lorentz-boosted bag (v = 0.6, γ = 1.25) moves on:
  - E/(γM) = 0.99977, P/(γMv) = 0.99964, P/E = 0.59993 (v = 0.6);
  - the centroid speed from the evolution is 0.59985;
  - the inertial mass P/(γv) = 4.939, against M = 4.941;
  - after t = 90 the profile differs from the contracted static one by at most 0.9 % (σ/v), and the bubble is contracted to 0.80 of its rest width, which is 1/γ.

**Interpretation, in plain English.**
- **It behaves as a mass should.** A bag made of a trapped wave and a pressure-holding medium has inertia equal to its energy, falls exactly like a point mass of that energy, and keeps that behaviour when it moves. This is what the exact stress integral of E190 says, now seen in a time-dependent simulation.
- **Breathing does not break it.** A bag knocked out of balance swings in pressure by ±30 % of its energy every cycle. Averaged over a cycle the stress is nearly zero, and it still falls like a point mass to 0.15 %.
- **Caveats.**
  - It is a 1+1 D classical-field model, with N quanta in one mode treated as a classical field (a Bose condensate), not a quantised fermion.
  - The boosted data is exact in the continuum, so what is really tested is the numerical stability and that the bag moves as a rigid object without radiating. The fall of the breathing bags is the less trivial result.
  - Agreement is at the 10⁻³ to 10⁻⁴ level (grid error).

**Status:** weight = inertia = E/c² for a medium-pressure bag **computed here (1+1 D)**; breathing bags fall as point masses to 1.5×10⁻³ **computed here**; 3+1 D dynamics (the spherical bag moving) **not done**.

**References** (from memory): Friedberg & Lee, PRD 15, 1694 (1977) (non-topological solitons in a false vacuum); Lee & Pang, Phys. Rep. 221, 251 (1992); see also E61 (same fall test for kinks).

**Files:** [`r198_bag_dynamics_fall_and_boost.py`](r198_bag_dynamics_fall_and_boost.py) (about 12 s), results [r198](results/r198_bag_dynamics_fall_and_boost.txt), figure ![E193](figures/r198_bag_dynamics_fall_and_boost_overview.png)
