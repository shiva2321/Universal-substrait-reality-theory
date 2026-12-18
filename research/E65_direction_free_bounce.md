# E65: Can the lattice cap that makes black holes bounce be the same in every direction? (r70)

*Date: 2026-12-13. This is a standalone entry and has not been merged into `LAB_NOTEBOOK.md`. It follows [E64](E64_bounce_of_a_maximum_density_medium.md) and is agenda item Q9b, chosen by Shivam on the decision card. Numbering: this thread uses E63–E69 and r68–r74.*

*Files:*
- *script: [`r70_direction_free_bounce.py`](r70_direction_free_bounce.py) (about 10 s; needs sympy, numpy, scipy, matplotlib)*
- *results: [`results/r70_direction_free_bounce.txt`](results/r70_direction_free_bounce.txt)*
- *figure: [`figures/r70_direction_free_bounce_overview.png`](figures/r70_direction_free_bounce_overview.png)*

## Question

E64 made collapse bounce by capping the medium's compression rate. In E64 the cap came from a lattice: the compression momentum lives on a circle, as in a Brillouin zone. But a lattice has preferred directions, and E52, E57 and E59 showed that the substrate must look the same in every direction. A direction-dependent bounce would bring that problem back.

There is a further complication. A real black-hole interior collapses unevenly: near the centre, Schwarzschild's interior is a Kasner collapse with exponents (−1/3, 2/3, 2/3), squeezing in two directions and stretching in the third.

## Results

**P1. A crystal cap is lopsided for black holes. Computed, with the exact range.**
- Suppose a cubic lattice caps the compression rate along its three axes. The cap is first reached when the largest axis rate hits 1/λ.
- For the black-hole interior, that largest rate, relative to the mean rate, runs from **1 to 2** depending on orientation. Twenty thousand random orientations gave 1.011–2.000. The exact range follows from the Schur–Horn theorem.
- So the bounce onset differs by a factor 2 in rate, and a factor 4 in curvature, depending on how the hole happens to sit relative to the crystal.
- An evenly collapsing (isotropic) ball is unaffected, which is why E64 did not see this.
- **A crystal-style cap is ruled out on the same grounds as the crystal itself (E52).**

**P2. GR's flow energy can be built from randomly oriented links plus one volume term. Exact (sympy), with a Monte-Carlo check.**
- Average a link's squared compression rate over all directions:

  ⟨(n·K·n)²⟩ = (K² + 2K_ijK^ij)/15

- From this, exactly:

  **K_ijK^ij − K² = (15/2)⟨(n·K·n)²⟩ − (3/2)K²**

- Links alone cannot do it. Their sum is positive for every K, while GR's flow energy is *negative* for pure volume change (−6k² for K_ij = kδ_ij). This is DeWitt's indefinite metric.
- **So the substrate needs a separate volume (trace) term with the opposite sign.** E64's bounce came from capping exactly that term. The volume rate is a scalar, so a cap on it is direction-free by construction.

**P3. Capping the links instead: a random substrate is direction-free, a crystal is not. Computed.**
- At the bounce scale, the orientation dependence of the averaged, capped link term falls as **0.57/√N** for N random link directions. The fit is good from N = 30 to N = 10⁴.
- A crystal stays lopsided however much of it is averaged, because every cell has the same orientation: 19 % with 3 axis links, 2.3 % with 13 directions.
- Number of links inside the bounce region, at 15.5 links per cell and spacing 2.27 ℓP:
  - solar mass: about 7×10³⁷ links, so a direction dependence of about **7×10⁻²⁰**;
  - a 10²³ kg primordial hole: about 3×10⁻¹⁶;
  - the smallest hole (about 0.8 m_P): about 10 links, so about 17 %.
- **Only Planck-size remnants would be measurably lopsided.** *[guess: this is a possible signature of graininess, but not an observable one]*

**P4. A direction-free cap on the volume rate alone also bounces uneven collapse. Exact within the effective model.**
- In an unevenly collapsing (Bianchi I) region, the shear energy scales as V⁻². That is exactly the behaviour of stiff matter (w = 1; Misner 1968).
- With only the volume rate capped:
  - the volume bounces (V_min = 0.032 of its start value in the run);
  - the shear energy peaks at 0.97 ρ_c and then falls.
- In GR the volume goes to zero and the shear energy diverges (past 10⁸ ρ_c, still climbing).
- Full loop-quantum-cosmology Bianchi I also finds bounded expansion and shear (Ashtekar & Wilson-Ewing 2009).

**P5. The bounce spacing fits the other limits. Comparison, computed.**
- The bounce needs λ = √(4√3πγ) ℓP = **2.27 ℓP** (ρ_c = 0.41 ρ_P).
- Newton's G from Jacobson's route on a random substrate with about 100 field species needs **3.2 ℓP** (E59).
- PeV photons from the Crab (worst case, E59) allow up to 6.3 ℓP for a Poisson substrate with geometry-consistent couplings, and up to 43 ℓP for an evenly spread one.
- **The spacing that makes black holes bounce matches the one that makes G to within a factor 1.4, and both are inside the transparency limits.** The near-match is a coincidence until derived. Equating λ with the substrate spacing is a *guess*.

## Verdict

| Claim | Status |
|---|---|
| A crystal (cubic) cap makes the bounce depend on the hole's orientation (factor 2 in rate, 4 in curvature) | **Ruled out as the mechanism** (P1) |
| GR's flow energy = (15/2)⟨link rate²⟩ − (3/2)(volume rate)² | **Proved** (P2, exact) |
| Links alone cannot make GR: a separate volume term is required | **Proved** (P2) |
| A cap on the volume rate is direction-free and bounces even uneven (black-hole-interior) collapse, with finite shear | **Shown** in the effective model (P4) |
| A cap on random links is direction-free to 0.57/√N, which is about 10⁻¹⁹ for stellar holes | **Computed** (P3) |
| Bounce spacing 2.3 ℓP ≈ the 3.2 ℓP that gives G; both pass the photon tests | **Consistent** (P5); the identification is a guess |

**Answer to Shivam's question: yes, the cap can be the same in every direction**, under one condition. The substrate must be random (not a crystal), or the cap must act on the medium's volume rate, which has no direction. Both options pass. The crystal option fails.

## How this changes the substrate picture

The medium now needs two ingredients in its flow energy:
1. **Randomly oriented links** that carry the shape changes. These give gravitational waves, as the texture of E60.
2. **One volume term of the opposite sign** that carries compression. Its cap at about 2.3 ℓP sets the maximum density and gives the black-hole bounce (E64).

This matches the E60 structure (texture plus constraint fields). It adds one new, specific property: **a bounded volume-compression rate.**

## Still open

- **Q9a:** how long the outside waits before the white hole appears (E62/E64).
- **Q8:** one light cone. The cap acts on space's compression rate, not on how matter waves propagate, so it neither helps nor harms Q8.
- **Derive the volume term's opposite sign from substrate physics.** In a fluid, compression energy is normally positive. A negative-sign volume mode is the conformal-factor puzzle of gravity, and here it becomes a concrete question about the medium.

## References

- Ashtekar & Wilson-Ewing (2009), PRD 79, 083535 (LQC Bianchi I)
- Misner (1968), ApJ 151, 431 (shear behaves as stiff matter)
- DeWitt (1967), Phys. Rev. 160, 1113 (indefinite supermetric)
- Horn (1954); Schur (1923) (the Schur–Horn theorem)
- E52, E57, E59 (isotropy and transparency of the substrate); E60 (texture plus constraint fields); E64 (bounce)
