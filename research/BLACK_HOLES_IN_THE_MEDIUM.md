# Black holes in the medium: the picture so far

*Written 2026-12-13 from [E62](E62_black_hole_whirlpool_and_white_holes.md), [E64](E64_bounce_of_a_maximum_density_medium.md), [E65](E65_direction_free_bounce.md), [E66](E66_how_long_does_the_outside_wait.md), [E67](E67_evaporating_whirlpool_with_a_floor.md), [E68](E68_inner_horizon_with_a_floor.md) and [E150](E150_medium_flow_rule.md). Status labels: **[established]** published physics, **[proved]** exact algebra here, **[computed]** numerical here, **[assumed]** put in by hand, **[guess]** untested, **[open]** not settled.*

## Shivam's idea

> A black hole is not a tear in reality. It wraps space/time around the singularity, like a whirlpool inside the water, not on the surface. Things behind it can be seen because light curves round it. It moves, so it is not a tear. On the other end there is a white hole in the same place as the singularity, spitting out raw energy and radiation that we can't see because light can't pass the event horizon.

## What the research says, in nine statements

1. **Not a tear.** Space flows smoothly through the horizon. The Kerr river's twist law is finite there (exact). Only the central singularity is a breakdown, and the medium's maximum density (statement 4) removes it. [proved, E62; E64]
2. **A whirlpool inside the medium.** The outside is flow (the river), plus swirl if the hole spins, plus strain. The swirl is gentle: a hole with a = 0.9 M twists the river by about 0.05 turn before the horizon. A non-spinning hole is a pure waterfall. A rotating hole needs the medium's strain as well, because Kerr has no flat slicing. [proved/computed, E58, E62]
3. **Things behind it are visible.** Light from behind is bent round the hole (photon ring). The dark shadows imaged by the Event Horizon Telescope have the predicted size: +0.35σ for M87\*, −0.65σ for Sgr A\*. And black holes move (one recoil of about 1,500 km/s). [established + computed, E62]
4. **The core has a floor.** Pressure cannot stop a collapse in GR (Penrose, any equation of state). A medium whose compression rate is bounded can: H² = (8πG/3)ρ(1 − ρ/ρ_c). The river's law becomes r u² = 2GM(1 − ρ̄/ρ_c). For a solar-mass collapse the turnaround is at about 6×10⁻²³ m. The lightest hole with a horizon is about 0.8 Planck masses (1.8×10⁻⁸ kg). [proved within the model, E64; the lattice origin of ρ_c is a **guess**]
5. **The floor can be direction-free.** A crystal-style cap makes the bounce depend on the hole's orientation (factor 4 in curvature). A cap on the volume rate is direction-free by construction, and a cap on random links averages out as 0.57/√N (about 10⁻¹⁹ for a stellar hole). Einstein's flow energy needs a separate volume term of opposite sign. [proved/computed, E65] That term is now derived: no preferred "now" and a free clock reset give b = −a/5 of the link term, which is exactly the 15/2 and −3/2 of E65 (the other thread's [E150](E150_medium_flow_rule.md)). [derived, E150]
6. **The other end is a white hole at the same place, but not now.**
   - A white hole hidden behind the black hole's horizon, there now, is ruled out: its light would escape, the shadows are dark, and in the full solution the white hole lies in the past. [established, E62]
   - A white hole in the other universe of the Kerr tunnel is sealed by mass inflation. [established, E62, E64]
   - If the whirlpool simply reversed after the bounce, every black hole would turn white within microseconds to days of forming: excluded by about 19 orders of magnitude. [computed, E66]
   - After the bounce the river outruns light almost everywhere inside the horizon, so the matter cannot get out into our space until the horizon itself goes away. [reasoned, E66]
7. **The delay is long, and the "raw energy" is Hawking radiation.**
   - The horizon disappears only when the mass falls below 0.83 m_P (exact). The smooth Hawking flow slows to a stop near that mass. [proved/computed, E67]
   - Delay for a 1 M☉ hole: 3×10¹¹ yr for the CMB to cool below the hole's temperature, then 2×10⁶⁷ yr of evaporation. Any delay growing faster than about the 1.5th power of the mass passes the "still black today" test. [computed, E66, E67]
   - By then all but about a Planck mass has been radiated away. What comes out is the Hawking radiation, slowly, and a Planck-mass event at the end. [computed, E67]
8. **The quiet core is not quiet.** The inner horizon of the floor geometry is unstable like every classical inner horizon: infalling quanta are blueshifted to the full mass in 160 to 240 e-folds, which takes about 10⁻⁵⁴ s for a solar-mass hole and cannot be stopped by the density floor. In a two-shell toy model, Reissner–Nordström's mass inflation diverges like 1/ε, while the floor's version has no solution beyond a finite blueshift (7.5×10¹¹ in the test case), where the compression rate reaches its cap. So the core is rearranged within ~10⁻⁵⁴ s of the bounce; what happens at the cap is open. The outside picture (statements 6 and 7) does not depend on it. [computed in a toy, E68]
9. **Observable only in small primordial holes, or remnants.** If the Haggard–Rovelli delay (4kM²) holds, holes of about 10²³ kg bounce now. Matching the CHIME fast-radio-burst rate would limit them to f ≲ 4×10⁻¹² of the dark matter. [computed with an assumed mass-function width, E66]

## Scorecard

| Claim | Status | Entry |
|---|---|---|
| Smooth horizon, no tear | proved | E62 |
| Whirlpool = flow + swirl (+ strain for spin) | proved | E58, E62 |
| Light from behind visible; shadows as predicted | established + computed | E62 |
| Black holes move | measured | E62 |
| White hole hidden behind the horizon now | **ruled out** | E62 |
| Immediate reversal / fast bounce | **ruled out** (19 orders) | E66 |
| Kerr tunnel to another universe | disfavoured (mass inflation) | E62, E64 |
| Pressure alone stops collapse | **ruled out** | E64 |
| Bounded compression rate gives a maximum density and a bounce | proved in the effective model | E64 |
| Direction-free cap | shown (volume cap; random substrate) | E65 |
| Horizon exists iff M > 0.83 m_P | proved | E67 |
| Delay ≈ M³ plus CMB wait; end state a cold Planck-mass remnant | computed (semiclassical) | E66, E67 |
| Quantum step at the end; remnant lifetime | **open** | E67 |
| Medium has a lattice-type maximum density ρ_c | **guess** | E64, E65 |
| Opposite-sign volume term from substrate physics | derived (b = −a/5, no preferred "now") | E65, E150 |
| Inner horizon of the floor geometry is stable | **ruled out** (unstable in ~1e-54 s for 1 Msun) | E68 |
| The floor bounds the mass inflation | computed in a toy (two shells); metric form assumed | E68 |
| What happens at the compression-rate cap inside | **open** | E68 |

## What would test it

- Primordial holes near 10²³ kg: radio/TeV bursts at a very low rate (E66).
- Planck-mass remnants as a dark-matter component (Rovelli & Vidotto): very hard to detect.
- Ringdown or echo deviations: none seen. GW250114 (SNR 80) shows a Kerr ringdown within ±30 % and obeys the area law.
- A statement about the medium: a maximum compression rate means no singularity, so any observed breakdown of GR at a horizon scale would contradict it.

## Open problems

1. (Done by the flow-rule thread: the opposite-sign volume term, E150.)
2. What happens at the compression-rate cap inside the inner horizon: continuous flux or a double-null evolution with the floor; a floor law with a degenerate inner horizon (E68).
3. The last quantum step below M_min, and the remnant lifetime (published estimate ~M⁵).
4. What sets ρ_c? The bounce spacing 2.3 ℓP is close to the 3.2 ℓP that gives G (E65); this match is not derived.
5. Whether the medium can hold a maximum compression rate and still give one light cone (Q8).

## What stays of the original idea

Kept: not a tear; a whirlpool in the medium; things behind can be seen; black holes move; a white hole in the same place as the singularity.
Changed: the white hole is not there now. It comes after the hole has radiated almost everything away (about 10⁶⁷ yr for a solar-mass hole), and what it releases is a Planck-mass remnant event. The "raw energy and radiation" we receive is Hawking radiation. The core in between is not a calm waiting room: its inner horizon is unstable and the core is rearranged within about 10⁻⁵⁴ s of the bounce (E68).
