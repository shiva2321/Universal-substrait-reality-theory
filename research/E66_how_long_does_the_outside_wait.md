# E66: How long does the outside wait before the white hole shows? (r71)

*Date: 2026-12-13. Standalone entry, not merged into `LAB_NOTEBOOK.md`. It follows [E64](E64_bounce_of_a_maximum_density_medium.md) (bounce) and [E65](E65_direction_free_bounce.md) (direction-free cap), and answers agenda item Q9a. Numbering: this thread uses E63–E69 and r68–r74.*

*Files:*
- *script: [`r71_how_long_does_the_outside_wait.py`](r71_how_long_does_the_outside_wait.py) (about 1 s; needs numpy, scipy, matplotlib)*
- *results: [`results/r71_how_long_does_the_outside_wait.txt`](results/r71_how_long_does_the_outside_wait.txt)*
- *figure: [`figures/r71_how_long_does_the_outside_wait_overview.png`](figures/r71_how_long_does_the_outside_wait_overview.png)*

## Question

Shivam asked to continue. E64 showed that a medium with a maximum density turns a collapse into an expansion at the same place, in a Planck time for the matter. But a white hole in *our* space is a different thing: how long does the outside wait, and what do the data already allow?

## Results

**P1. If the river simply reversed after the bounce, every black hole would turn white within microseconds to days. That is excluded by about 19 orders of magnitude. Computed.**
- The medium's own clock is Painlevé–Gullstrand time, which is the proper time of rain observers and equals the distant observer's time at large r. The river of E64 carries matter from the horizon to the bounce radius in (4/3)GM/c³ (the floor changes this by about 10⁻⁶ at M/r_b = 10⁴ in the numerical check, and by far less for real holes).
- Infall time, with the round trip being twice that if the flow reverses at once:

| Hole | Infall | Round trip |
|---|---|---|
| 1 M☉ | 6.6 µs | 13 µs |
| 10 M☉ | 66 µs | 131 µs |
| 63 M☉ (GW250114-like) | 0.41 ms | 0.83 ms |
| Sgr A\* | 28 s | 56 s |
| M87\* | 12 h | 24 h |

- Observed holes stay black for at least 10⁸–10¹⁰ yr. This is the "fast" bounce of Barceló, Carballo-Rubio & Garay (2016).
- **The simplest whirlpool-reverses-into-a-white-hole picture is ruled out.**

**P2. A re-expanding shell cannot leave through the horizon into our space. Reasoned from the E64 geometry; the sliver size is computed.**
- In the river with a floor, u² = 1 − f(r) (E64). The river runs slower than light only between the bounce radius r_b and the inner horizon r₋. For 1 M☉, that zone is a fraction **7×10⁻²⁷ of r_b** thick (about 4×10⁻⁴⁹ m).
- Beyond r₋ the river flows inward faster than light all the way to r₊ = 2GM/c². Matter moves at most at c relative to the medium, so it is dragged inward. No outgoing signal crosses r₊ in the exterior geometry.
- In the extended geometry the shell would pass into an anti-trapped region and come out into a *second* exterior. To come out into **ours**, the geometry must change near the horizon: either a quantum transition, or the horizon going away (evaporation).
- The river's speed is fixed by the enclosed mass (a constraint), and |u| > 0 everywhere above r_b. The river therefore cannot flip sign smoothly anywhere between r_b and r₊. Reversal needs a front where the Schwarzschild exterior fails. **That front is the missing physics.** [reasoned]

**P3. What "still black today" allows. Computed from stated assumptions.**
- Published delay laws, with τ the exterior delay and M in Planck units:

| Law | Scaling | Source |
|---|---|---|
| fast | ∼ M | Barceló, Carballo-Rubio & Garay 2016 (arXiv:1511.00633) |
| Haggard–Rovelli | 4kM², k ≈ 0.05 | dimensional estimate of the tunnelling time |
| Hawking first, then a Planck-size remnant | ∼ M³, then ∼ M⁵ | arXiv:2504.05492 (2025) |
| larger | M eᴹ; M e^(ξM²) | Frolov–Vilkovisky; Christodoulou–D'Ambrosio (spinfoam) |

- Barceló et al. also argue that long transitions are "pathologically unstable" (Eardley accretion), so the choice is fast or none. This is disputed; I report it, not endorse it.
- Assumed minimum ages for holes seen to be black *[assumed, conservative]*: 10⁸ yr for a 10 M☉ hole, 10⁹ yr for Sgr A\* and 10⁹ yr for M87\*.
- Results:

| Hole | Fast | Haggard–Rovelli (k = 0.05) | Hawking first |
|---|---|---|---|
| 10 M☉ | 4×10⁻¹² yr (**out**) | 3×10²⁶ yr (ok) | 2×10⁷⁰ yr (ok) |
| Sgr A\* | 2×10⁻⁶ yr (**out**) | 5×10³⁷ yr (ok) | 2×10⁸⁷ yr (ok) |
| M87\* | 3×10⁻³ yr (**out**) | 1×10⁴⁴ yr (ok) | 6×10⁹⁶ yr (ok) |

- Any power-law delay τ = 4kMⁿ t_P needs **n ≳ 1.5**, with almost no dependence on the coefficient: n ≥ 1.55, 1.53, 1.50, 1.47 for k = 0.005, 0.05, 0.5, 5.
- Even assuming minimum ages that are 100 times shorter, the fast law stays excluded by 17 orders of magnitude.

**P4. If the Haggard–Rovelli law is right, a bounce signal needs a very small population of 10²³ kg primordial holes. Computed, with an order-of-magnitude rate formula.**
- The mass bouncing today is M_b = m_P √(t_H / 4k t_P) = 1.4×10²³ kg for k = 0.05 (4×10²³ for k = 0.005 and 4×10²² for k = 0.5). Its radius is 0.02 cm. Each bounce would release about 10⁴⁷ erg.
- Rate formula: R ≈ f n_b / (2 t_H), with n_b = ρ_DM/M_b and a mass function about one e-fold wide *[assumed]*.
  - For f = 1 (all dark matter) this is 2×10¹⁶ Gpc⁻³ yr⁻¹.
  - The observed fast-radio-burst rate is 7.3 (+8.8/−3.8)×10⁴ Gpc⁻³ yr⁻¹ above 10³⁹ erg (Shin et al. 2023, first CHIME/FRB catalog).
  - Requiring the bounce rate not to exceed the FRB rate gives **f ≲ 4×10⁻¹²** (1×10⁻¹¹ to 1×10⁻¹² across k = 0.005–0.5). This is generous: each bounce is 10⁵–10⁹ times brighter than a typical FRB.
- A 1.4×10²³ kg hole is *above* 4.5×10²² kg, where its Hawking temperature (0.89 K) drops below the CMB's. It absorbs more than it emits, so it grows slowly rather than evaporating *[established]*.

**P5. Evaporation waits for the CMB to cool. Computed.**
- For 1 M☉, net evaporation starts after 3×10¹¹ yr (the CMB must fall from 2.7 K to the hole's 6×10⁻⁸ K, cooling with the late-time Hubble rate). The evaporation itself then takes 2×10⁶⁷ yr.
- Sgr A\* starts after 6×10¹¹ yr and then takes 2×10⁸⁷ yr.

## What this does to Shivam's picture

| Statement | Status |
|---|---|
| The white hole is at the same place, and is *there now*, hidden by the horizon | **Ruled out** (E62; P2: nothing crosses the horizon) |
| The river reverses right after the bounce | **Ruled out** (P1: excluded by ~19 orders of magnitude) |
| The bounce happens in the medium, at about 10⁻²² m for a solar-mass hole | **Supported inside the E64 model** |
| The white hole appears in our space after a long delay | **Open, and allowed**: any delay law growing faster than M^1.5 passes, M² and M³ among them (P3) |
| That delay is Planck-time short in our own clock | **Ruled out** (P1, P3) |
| The delay is set by a quantum transition at the horizon (M²) or by evaporation (M³ then a remnant) | **Not derived by the medium**; the front where the reversal happens is the missing piece (P2) |
| Stellar and galactic holes would show a white hole within the age of the universe | **No**: 10²⁶–10⁹⁷ yr |
| A tiny population of ~10²³ kg primordial holes could be bouncing now | **Possible but constrained** (P4: f ≲ 10⁻¹¹ if M² holds) |

In one sentence: **in the medium picture the other end is a white hole at the same place, but for every real black hole the outside waits at least about 10²⁶ yr, so the white hole is not something we can see today.** Only primordial holes near 10²³ kg, or Planck-mass remnants at the end of evaporation, could give a signal.

## Caveats

- The minimum black-hole ages are assumptions; the conclusion that the fast law is excluded survives a factor 100 change.
- The rate formula is an estimate; f_max depends on the mass-function width and on treating every FRB-rate event as an allowed bounce.
- The Barceló et al. "fast or none" claim is contested. If it holds, then the only surviving option is *none*, plus the remnant scenario.
- The Haggard–Rovelli M² law is a dimensional estimate, not a derivation.

## Next steps (proposed)

- **Q9c.** Derive the reversal front from the medium: what happens to the river when the horizon evaporates (a Vaidya-type model with the E64 floor), and whether the evaporating hole's river reverses at M³.
- **Q9d.** Derive the opposite-sign volume term of E65 from substrate physics.
- A single consolidated "black holes in the medium" statement for the theory document: outside = river + swirl + strain; inside = floor at ρ_c; other end = white hole at the same place after ≥ M²; no observable white hole today.

## References

- Barceló, Carballo-Rubio & Garay (2016), *Black holes turn white fast, otherwise stay black: no half measures*, arXiv:1511.00633
- Haggard & Rovelli (2015), PRD 92, 104020; Barrau, Rovelli & Vidotto (2014), PRD 90, 127503
- arXiv:2504.05492 (2025), *The lifetime of white hole remnants is M⁵*
- Christodoulou & De Lorenzo (2016), PRD 94, 104002 (interior volume); Christodoulou & D'Ambrosio (spinfoam bounce time); Frolov & Vilkovisky (1981)
- Shin et al. (2023), ApJ 944, 105, arXiv:2207.14316 (FRB volumetric rate, CHIME/FRB catalog 1)
- Planck Collaboration (2020), A&A 641, A6 (ρ_DM, H₀, age)
- E62, E64, E65 (this thread)
