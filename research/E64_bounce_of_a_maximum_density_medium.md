# E64: Does a medium with a maximum density make a collapsing star bounce into a white hole? (r69)

*Date: 2026-12-13. This is a standalone entry and has not been merged into `LAB_NOTEBOOK.md`. It follows [E62](E62_black_hole_whirlpool_and_white_holes.md) and is the proposed agenda item Q9. Numbering: this thread uses E63–E69 and r68–r74.*

*Files:*
- *script: [`r69_bounce_of_a_maximum_density_medium.py`](r69_bounce_of_a_maximum_density_medium.py) (about 3 s; needs sympy, numpy, scipy, matplotlib)*
- *results: [`results/r69_bounce_of_a_maximum_density_medium.txt`](results/r69_bounce_of_a_maximum_density_medium.txt)*
- *figure: [`figures/r69_bounce_of_a_maximum_density_medium_overview.png`](figures/r69_bounce_of_a_maximum_density_medium_overview.png)*

## Question

Shivam asked to "continue to explore, research and brainstorm until we land on specific and clear final results". E62 left one version of his white-hole idea alive: the black hole becomes a white hole **at the same place, later**. Its guess was that a conserved substrate with a maximum density cannot keep flowing in, so it must bounce.

This entry tests that guess. Units are Planck units (G = c = ħ = 1) unless SI is stated.

## Results

**P1. Matter alone cannot stop the collapse. Exact; Penrose 1965.**
- For a homogeneous ball in GR, H² = (8πG/3)ρ. A bounce needs H = 0, which needs ρ = 0. So no equation of state can make it turn round, not even the stiffest causal matter (p = ρ).
- Pressure gravitates. A hard core makes collapse worse, not better.
- **A bounce therefore requires the medium's own flow law to change, not just the matter inside it.**

**P2. A lattice medium bounds the compression rate, and that gives a maximum density. Exact (sympy); the lattice reading is ours.**
- Take the volume v and its conjugate b. Classically b is proportional to the compression rate H.
- On a lattice of spacing λ, b can enter only through shifts e^{iλb}. It therefore lives on a circle, like a phonon's crystal momentum in a Brillouin zone. The constraint becomes `−3v sin²(λb)/(8πGγ²λ²) + M = 0`.
- Hamilton's equations then give, exactly (sympy residual 0):

  **H² = (8πG/3) ρ (1 − ρ/ρ_c),  with ρ_c = 3/(8πGγ²λ²).**
- As λ → 0 (a continuum medium), GR returns.
- The compression rate is capped at H_max² = 2πGρ_c/3. **A bounded compression rate is the same thing as a maximum density.**
- This is the effective equation of loop quantum cosmology (Ashtekar, Pawłowski & Singh 2006; Taveras 2008). It also follows from "limiting-curvature" mimetic gravity, a theory built on a preferred time field (Chamseddine & Mukhanov 2017). That field is the substrate clock (khronon) that E60 found the medium needs.
- The loop-quantum-gravity value is ρ_c = 0.41 ρ_Planck ≈ 2×10⁹⁶ kg/m³, using the area gap with γ = 0.2375. Nuclear density is 2×10¹⁷ kg/m³.

**P3. A collapsing dust ball bounces into an expanding one, at the same place. Exact (sympy) for dust; numerical for radiation and stiff matter.**
- GR dust: ρ = 1/(6πGτ²), which diverges.
- Lattice medium: **ρ = ρ_c/(1 + 6πGρ_c τ²)**. This is smooth and symmetric in time: contraction, a maximum at ρ_c, then re-expansion. The second half is the time-reverse of black-hole collapse, which is a **white-hole explosion**.
- Radiation (w = 1/3) and stiff matter (w = 1) bounce the same way, at exactly ρ_c.
- In the ball's own time the bounce lasts 0.36 t_P ≈ 2×10⁻⁴⁴ s, whatever the mass.

**P4. Outside the ball, the river of space gets a floor. Exact (sympy).**
- The ball's surface rides a radial geodesic of `f(r) = 1 − 2M/r + βM²/r⁴`, with β = 3/(2πρ_c) = 1.166 l_P². This is the "quantum Oppenheimer–Snyder" exterior (Lewandowski, Ma & Yang, PRL 130, 101501 (2023)).
- In the river language of E53 the change is one factor:

  **r u² = 2GM (1 − ρ̄(r)/ρ_c)**, where ρ̄ = 3M/(4πr³) is the mean density inside r.

  The inflow stops where the mean enclosed density reaches ρ_c. Inside that radius u² < 0: the medium pushes outward and no inflow is possible.
- **Two horizons.** The outer one is at ≈ 2GM/c², as usual. The inner one is at the bounce radius: r₋/r_b = 1.000000 for all astrophysical masses, because r_b³ = βM/2.
- Bounce radius for a solar-mass collapse: **6×10⁻²³ m**. That is far smaller than a proton (8×10⁻¹⁶ m) and far larger than the Planck length. For Sgr A\* it is 1×10⁻²⁰ m.
- **Smallest black hole:** M_min = √(16β/27) = 0.83 m_P = 1.8×10⁻⁸ kg. A collapsed object lighter than this has no horizon. This is the horizonless Planck-scale remnant that Rovelli & Vidotto propose as a dark-matter candidate.

**P5. The inner horizon is violently unstable, so the bounce must be quick. Computed; consistent with the literature.**
- The inner horizon's blueshift rate is κ₋ = 3M/r₋² ∝ M^{1/3}. One e-fold takes **3×10⁻⁵⁷ s for a solar mass**. The outer horizon's e-fold time is 2×10⁻⁵ s.
- Anything falling in after the star piles up at r₋. This is the mass-inflation problem of Kerr (E62), now in a "regular" black hole. It is a known general result (Carballo-Rubio, Di Filippo, Liberati, Pacilio & Visser, JHEP 07 (2018) 023).
- What this means:
  - The tidy, eternal picture (the white hole emerges into a new universe beyond an infinite chain of horizons, as in the Kerr tower of the Veritasium video) is unstable.
  - What can survive is a **short black-hole phase followed by a white-hole explosion in our own universe** (Barceló, Carballo-Rubio & Garay 2016; single-region geometry: Han, Rovelli & Soltani 2023).
  - The delay seen from outside is then set by quantum effects at the outer horizon (≳ M², E62). This classical metric does not set it. **[open]**

## The black-hole/white-hole picture, as it now stands

1. **Outside**, a black hole is a whirlpool of the medium: inflow, plus swirl if it spins, plus strain (E53, E58, E60, E62). Observations agree.
2. **Matter cannot stop the fall.** The medium can, if it has a maximum compression rate (a lattice with a Brillouin-zone-like bound). That single property turns r u² = 2GM into r u² = 2GM(1 − ρ̄/ρ_c).
3. **At the bottom**, the matter reaches ρ_c at r_b. For a solar mass this is about 10⁻²² m. The matter bounces there: **the black hole's "other end" is a white hole at the same place, later**. This is Shivam's intuition, made precise.
4. **"We can't see it"** because of time dilation. The bounce takes a Planck time for the matter, but the outside sees it delayed by at least about M² Planck times. That is longer than the age of the universe for every hole we know (E62). Primordial holes of about 10²³ kg would be bouncing now.
5. **The weak point** is the inner horizon (P5). The transition has to be fast and non-classical. The exterior delay is not derived yet.

| Claim | Status |
|---|---|
| Pressure or a hard core can stop collapse | **Ruled out** (P1, exact) |
| A lattice medium with bounded compression rate has a maximum density and makes collapse bounce | **Proved within the effective model** (P2, P3) |
| River law with a floor: r u² = 2GM(1 − ρ̄/ρ_c); exterior = quantum Oppenheimer–Snyder | **Proved** (P4) |
| Smallest black hole about 0.8 m_P; lighter ones are horizonless remnants | **Computed** (model-dependent: needs ρ_c ≈ 0.4 ρ_P) |
| Eternal white hole into another universe | **Unstable** (P5) |
| Bounce to a white hole in our universe after a delay ≳ M² | **Open** (needs the quantum transition) |
| That the real substrate is a lattice with this bound | **Guess** (it is what the lattice/Brillouin-zone reading would give) |

## What would test it

- **Bursts from bouncing primordial holes** of about 10²³ kg, with a ~0.02 cm (infrared/millimetre) component and a TeV component (Barrau, Rovelli & Vidotto 2014). Not seen so far.
- **Planck-mass remnants as dark matter.** They are very hard to detect directly.
- **Gravitational-wave echoes or ringdown deviations.** They would show only if the transition reached the outer horizon. GW250114 shows a Kerr ringdown, to ±30 %.

## Next steps (proposed)

- **Q9a.** Bounce delay from the medium: compute the tunnelling or transition time at the outer horizon in a lattice medium. Is it M² or M³?
- **Q9b.** Does the lattice bound that gives ρ_c also break the "one light cone" condition (Q8)? A Brillouin zone means a direction-dependent maximum frequency (E52, E57). Can the bound be isotropic?

## References

- Penrose (1965), PRL 14, 57
- Ashtekar, Pawłowski & Singh (2006), PRD 74, 084003; Taveras (2008), PRD 78, 064072; Ashtekar, Fairhurst & Willis (2003), CQG 20, 1031 (polymer quantisation)
- Chamseddine & Mukhanov (2017), JCAP 03, 009 and EPJC 77, 183 (limiting curvature, non-singular black hole)
- Lewandowski, Ma & Yang (2023), PRL 130, 101501 (quantum Oppenheimer–Snyder)
- Carballo-Rubio, Di Filippo, Liberati, Pacilio & Visser (2018), JHEP 07, 023 (inner-horizon instability of regular black holes)
- Barceló, Carballo-Rubio & Garay (2016), arXiv:1511.00633; Han, Rovelli & Soltani (2023), PRD 107, 064011; Haggard & Rovelli (2015), PRD 92, 104020
- Rovelli & Vidotto (2018), IJMPD 27, 1850136; (2024) arXiv:2407.09584 (white-hole remnants)
- Barrau, Rovelli & Vidotto (2014), PRD 90, 127503
