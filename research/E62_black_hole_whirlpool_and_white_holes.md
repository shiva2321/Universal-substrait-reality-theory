# E62: Is a black hole a whirlpool in the medium, with a white hole on its other side? (r67)

*Date: 2026-12-13. This is a standalone entry and has not been merged into `LAB_NOTEBOOK.md` (threads write new files only). It builds on [E53](E53_gravity_from_simple_setups.md) (river), [E55](E55_can_a_fluid_make_gravity.md) (drain), [E58](E58_spin_and_moving_masses_in_the_flow.md) (swirl) and [E60](E60_fluid_plus_tensor_texture.md) (texture). Numbering: r66/E61 belong to the trapped-waves thread.*

*Files:*
- *script: [`r67_black_hole_whirlpool_and_white_holes.py`](r67_black_hole_whirlpool_and_white_holes.py) (runs in about 3 s; needs sympy, numpy, scipy, matplotlib)*
- *results: [`results/r67_black_hole_whirlpool_and_white_holes.txt`](results/r67_black_hole_whirlpool_and_white_holes.txt)*
- *figures: [`figures/r67_black_hole_whirlpool_and_white_holes_whirlpool.png`](figures/r67_black_hole_whirlpool_and_white_holes_whirlpool.png), [`figures/r67_black_hole_whirlpool_and_white_holes_white_holes.png`](figures/r67_black_hole_whirlpool_and_white_holes_white_holes.png)*

## Question (Shivam's words, lightly cleaned)

> "Black holes are not a tear in reality. They wrap space/time around the singularity, and it's a whirlpool, like the ones that happen in a body of water — inside the water, not on the surface. So there are things behind them which we can see if their light is curved round the horizon. They can move, so they are not tears in reality. On the other end of the black hole there is a white hole, in the same place where the singularity is, spitting raw energy and radiation out, and we can't see them because their light can't pass through the event horizon of the black hole."

Inspiration: Veritasium, *Something Strange Happens When You Follow Einstein's Math* (19 June 2024; advisers include A. Hamilton, C. Rovelli, H. Haggard, F. Vidotto, J. Maldacena). The video walks through the Schwarzschild solution, the river (waterfall) model of Hamilton & Lisle, Penrose diagrams of the eternal black hole with its white hole and second universe, Einstein–Rosen bridges, and the rotating (Kerr) solution, whose interior leads past an inner horizon into white holes and an infinite tower of universes. It ends with the caveat that white holes, traversable wormholes and parallel universes are, on current understanding, unlikely to exist.

The idea splits into seven claims. Each is tested separately below.

## Method

- **P1 (exact, sympy).** Kerr's "river": space falling from rest at infinity with no angular momentum (E = 1, L = 0), in the equatorial plane, written in ingoing Kerr coordinates, which are smooth through the horizon. Twist law, streamlines, total twist, horizon spin rate.
- **P2.** A real water whirlpool: the draining-bathtub acoustic metric (Visser 1998). Its horizon and ergoregion; what plays the role of the "other end".
- **P3.** Light rays from behind a Schwarzschild hole (u'' + u = 3Mu²). Shadow size against the Event Horizon Telescope, using masses measured independently (stellar dynamics for M87\*, the GRAVITY stellar orbits for Sgr A\*).
- **P4.** The eternal (Kruskal) solution: where its white hole sits; the Einstein–Rosen throat; an Oppenheimer–Snyder collapsing star drawn in the same diagram.
- **P5.** White-hole instability (Eardley 1974): survival time against CMB photons falling in (order-of-magnitude estimate).
- **P6.** The Kerr "tunnel" to a white hole: blueshift e-folding at the inner horizon (mass inflation).
- **P7.** Timescales: Hawking evaporation (∝ M³) against the black-to-white bounce of Haggard & Rovelli (τ = 4kM², k ≈ 0.05).

## Results

**P1. A spinning black hole is a whirlpool of falling space, but a gentle one. Exact, computed here.**
- For the river, the twist rate is dφ̃/dr = 2Mar / [s(2Mr + s)], with s = √(2Mr(r² + a²)) (sympy residual 0). It is finite at the horizon. The river crosses the horizon smoothly while swirling: nothing tears there.
- Total twist from infinity to the outer horizon: 0.015 turn at a = 0.3M, 0.053 turn at a = 0.9M, 0.070 turn at a = 0.998M. Outside the horizon the "whirlpool" is mostly a waterfall with a small swirl. Most of the rotation shows up as frame dragging of everything near the hole rather than as spiralling streamlines.
- The horizon itself turns. One turn takes 1.5 ms for a 10 M☉ hole with a = 0.7, about 7 minutes for Sgr A\* and about 7 days for M87\* (both at an illustrative a = 0.9).
- A non-rotating hole has no swirl at all: it is a pure waterfall.
- From E58: Kerr cannot be written as flat space plus flow plus clock rate. **The whirlpool needs the medium's strain (texture) as well** (Valiente Kroon 2004; Visser & Liberati 2022).

**P2. A water whirlpool has the same outer anatomy. Established.**
- The draining bathtub v = (−A/r, B/r) has a sonic horizon at r = A/c_s and an ergoregion out to √(A² + B²)/c_s. Superradiance from it has been measured in water (Torres et al. 2017).
- **A white hole has also been made in water.** The circular hydraulic jump in a kitchen sink is a hydrodynamic white hole (Jannes et al. 2011). Flume experiments show Hawking-like mode conversion at white-hole flows (Weinfurtner et al. 2011; Euvé et al. 2016).
- The difference is in where things go. A real whirlpool's water leaves through a drain pipe: the "other end" lies in a dimension outside the sheet of flow. A fluid white hole is stable only because it is fed by a pump and damped by friction and dispersion.

**P3. Light from behind can be seen, bent round the hole. Established, and checked here.**
- Rays with impact parameter b < 3√3 M = 5.196 M are captured. Rays just above it wrap round the hole (deflection 6.5 rad at b = 1.001 b_c), so light from sources behind reaches us as rings.
- The size of the dark shadow agrees with a horizon plus a photon sphere:

| Object | Prediction (independent mass) | EHT | σ |
|---|---|---|---|
| M87\*, θ_g = GM/(c²D) | 3.64 ± 0.22 µas (stellar dynamics) | 3.8 ± 0.4 µas | +0.35σ |
| Sgr A\*, shadow diameter | 53.3 µas (GRAVITY orbits) | 48.7 ± 7.0 µas | −0.65σ |

**P4. In Einstein's eternal solution, the white hole is in the past, not at the far end. Established.**
- In Kruskal coordinates the regions are: I (our outside), II (black hole), III (a second outside) and IV (the white hole).
- IV lies to the *past* of our region. Everything that enters II ends at II's own singularity.
- The Einstein–Rosen throat pinches off: radius 2M at T = 0, 1.03M at T = 0.9, 0.37M at T = 0.99, and zero at T = 1. A light ray from the throat can at best ride the horizon (Fuller & Wheeler 1962).
- A black hole formed by a collapsing star (Oppenheimer–Snyder; green in the figure) has no region III or IV at all. The star's interior replaces them.

**P5. White holes do not last. Order-of-magnitude estimate; the mechanism is established (Eardley 1974).**
- Anything falling onto a white hole's horizon is blueshifted by e^{κt}. Count the time for a single CMB photon to carry energy ~Mc²:
  - 3 ms for 1 M☉;
  - 4 hours for Sgr A\*;
  - about 270 days for M87\*.
- A long-lived astrophysical "fountain" is not stable in classical GR (see also Barrabès, Brady & Poisson 1993).

**P6. The Kerr tunnel to a white hole is sealed by mass inflation. Established; the final state is open.**
- The inner horizon blueshifts infalling radiation with an e-folding time of 39 µs for 10 M☉ (a = 0.7), 0.23 ms for a GW250114-like remnant (63 M☉, a ≈ 0.68) and 55 s for Sgr A\* (a = 0.9).
- After one hour of infall the factors are e^(9×10⁷), e^(1.6×10⁷) and e^66.
- Late-time tails fall only as powers of time, so the exponential wins. The smooth passage to a white hole and another universe in the video is replaced by a singular layer (Penrose 1968; Poisson & Israel 1990; Ori 1991; Marolf & Ori 2012 for the outgoing shock).
- Whether anything passes through a weak (Ori-type) singularity is open.

**P7. If a black hole turns into a white hole at the same place, it does so later, not now. Computed here, using published models.**
- Hawking evaporation (photons only) is ∝ M³. It takes 2×10⁶⁷ yr for 1 M☉. Holes of 1.7×10¹¹ kg evaporate today.
- The black-to-white bounce (Haggard & Rovelli 2015; τ = 4kM² in Planck units, k = 0.05) takes 3×10²⁴ yr for 1 M☉ and 5×10³⁷ yr for Sgr A\*. The mass bouncing today is 1.4×10²³ kg (radius 0.02 cm), as in Barrau, Rovelli & Vidotto 2014.
- Every known black hole is far too young to have bounced.
- Proposed signals of bouncing primordial holes (fast radio bursts, TeV gamma bursts) are not confirmed.
- The outward "raw radiation" that *is* predicted is Hawking radiation. It is emitted from the horizon outward, at 6×10⁻⁸ K for a solar mass, which is colder than the CMB.

## Verdict, claim by claim

| Claim | Status | Basis |
|---|---|---|
| A black hole is not a tear; space is smooth at the horizon | **Supported** [established, P1 exact] | The river crosses the horizon smoothly. Only the central singularity is a breakdown, and it is widely expected to be replaced by quantum gravity [open]. |
| It is a whirlpool *inside* the medium (3D, not on a surface) | **Supported as a picture** [established + computed] | Hamilton–Lisle river with swirl. The swirl is small outside the horizon (≤ 0.07 turn), and non-rotating holes have none. In USRT terms it needs flow + swirl + texture (E58, E60), not flow alone. |
| Things behind it can be seen, because light curves round it | **Supported** [established, P3] | Photon ring and Einstein rings. EHT shadows agree with the prediction (+0.35σ, −0.65σ). |
| It moves, so it is not a tear | **Supported** [measured] | Black holes orbit, merge and recoil. The GW200129 remnant was kicked at about 1500 km/s (Varma et al. 2022). In GR a horizon is a moving object, not a hole in spacetime. |
| On its other end is a white hole **at the same place, now**, spitting energy we can't see | **Ruled out in this form** | (1) A white hole's horizon lets light *out*, so a white hole in our space would be visible. A black hole's horizon cannot hide it, because the emission would be inside the black hole and fall to its singularity (P4). (2) Observed shadows are dark (P3). (3) In the eternal solution the white hole is in the *past* (P4). (4) Real collapse has no white-hole region (P4). (5) White holes are unstable (P5). |
| …a white hole into **another universe** (Kerr tunnel; baby universe) | **Open, but disfavoured classically** | It is present in eternal Kerr but sealed by mass inflation (P6). Baby-universe ideas (Smolin's cosmological natural selection; Popławski's torsion bounce) are not ruled out, and are currently barely testable. |
| …the same place **later**: black hole → bounce → white hole | **Open; this is the surviving version** [published models] | Haggard–Rovelli: the bounce is quick for the infalling matter but delayed by time dilation for us (≥ M²). It is too slow for any stellar or galactic hole (P7). Barceló, Carballo-Rubio & Garay (2016) argue the instability forces it to be fast or not happen. Testable only with primordial holes of about 10²³ kg. |

## Interpretation for the substrate (medium) theory

- **What carries over cleanly.** The river/whirlpool is exactly the medium picture already in [THEORY_CURRENT](THEORY_CURRENT.md):
  - **inflow** (E53) inside the horizon outruns the wave speed, like supersonic flow;
  - the **swirl** (E58) is frame dragging;
  - for a fast-spinning hole the medium must also carry **texture** (E60).

  Shivam's "a whirlpool, not a tear" is therefore what the theory already says.
- **Where the medium idea adds something** *[guess]*. In a real fluid, a whirlpool's water has to go somewhere (the drain pipe). E55 showed that exact Schwarzschild on flat slices needs the substrate to vanish. E60 showed that this vanishing can be re-read as a choice of time slicing.
  - If the substrate is microscopically **conserved and has a maximum density** (Planck), inflow cannot continue forever. It has to stop and reverse. That is a **bounce**: the black hole turns into a white hole **at the same place, later**.
  - This is the medium version of the Haggard–Rovelli/loop-quantum-gravity bounce. It is also the only version of Shivam's white hole that survives the checks above.
  - "We can't see it" then becomes "we can't see it **yet**". Time dilation makes the outside wait at least ~M² Planck times.
- **What would test it.**
  - bursts from primordial holes of ~10²³ kg (infrared/millimetre with a TeV component; Barrau et al. 2014);
  - Planck-mass white-hole remnants as a dark-matter component (Rovelli & Vidotto 2018, 2024);
  - deviations in ringdowns or echoes. None has been seen: GW250114 (SNR 80) shows a Kerr ringdown, with the fundamental mode and first overtone, within ±30 %, and the area law holds.

## Status

- Supported/established: smooth horizon, river/whirlpool picture, lensing of light from behind, black-hole motion.
- Ruled out: a white hole at the same place *now*, hidden by the black hole's horizon.
- Disfavoured classically: the Kerr tunnel to another universe (mass inflation).
- Open: a bounce to a white hole later (quantum gravity / maximum-density substrate), and baby universes.
- The substrate link (conservation + maximum density ⇒ bounce) is a **guess**, to be derived. Candidate agenda item: "Q9 — What happens to inflow at maximum substrate density? Bounce time from the medium."

## References

- Veritasium (2024), *Something Strange Happens When You Follow Einstein's Math*, https://www.veritasium.com/videos/2024/6/19/something-strange-happens-when-you-follow-einsteins-math
- Hamilton & Lisle (2008), *The river model of black holes*, Am. J. Phys. 76, 519; arXiv:gr-qc/0411060
- Visser (1998), *Acoustic black holes*, CQG 15, 1767; Torres et al. (2017), Nature Phys. 13, 833
- Jannes, Piquet, Maïssa, Mathis & Rousseaux (2011), PRE 83, 056312 (circular jump as a white hole); Weinfurtner et al. (2011), PRL 106, 021302; Euvé et al. (2016), PRL 117, 121301
- Event Horizon Telescope (2019), ApJL 875, L6 (M87\* θ_g); EHT (2022), ApJL 930, L12 (Sgr A\*); Gebhardt et al. (2011), ApJ 729, 119; GRAVITY (2022), A&A 657, L12
- Oppenheimer & Snyder (1939), Phys. Rev. 56, 455; Fuller & Wheeler (1962), Phys. Rev. 128, 919
- Eardley (1974), PRL 33, 442; Barrabès, Brady & Poisson (1993), PRD 47, 2383
- Penrose (1968); Poisson & Israel (1990), PRD 41, 1796; Ori (1991), PRL 67, 789; Marolf & Ori (2012), PRD 86, 124026
- Haggard & Rovelli (2015), PRD 92, 104020; Barrau, Rovelli & Vidotto (2014), PRD 90, 127503 (arXiv:1409.4031); Barceló, Carballo-Rubio & Garay (2016), arXiv:1511.00633; Rovelli & Vidotto (2024), arXiv:2407.09584
- Varma et al. (2022), PRL 128, 191102 (GW200129 recoil); LVK (2025), *GW250114: testing Hawking's area law and the Kerr nature of black holes*, arXiv:2509.08054
- Smolin (1992), CQG 9, 173; Popławski (2010), PLB 694, 181
- Visser & Liberati (2022), arXiv:2210.11057 (Kerr has no flat slices)
