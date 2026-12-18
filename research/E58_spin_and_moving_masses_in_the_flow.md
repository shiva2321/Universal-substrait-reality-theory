# E58: Spin and moving masses in the substrate flow (r63, agenda Q3)

*Date: 2026-12-13. This is a standalone entry and has not been merged into `LAB_NOTEBOOK.md` (threads write new files only). It follows [E53](E53_gravity_from_simple_setups.md), [E54](E54_wave_speed_inside_matter.md), [E55](E55_can_a_fluid_make_gravity.md), [E56](E56_vanishing_law_and_gravitational_waves.md) and [the agenda](RESEARCH_AGENDA_v1.md). Numbering: E57/r62 belong to the direction (isotropy) thread.*

*Files:*
- *script: [`r63_spin_and_moving_masses_in_the_flow.py`](r63_spin_and_moving_masses_in_the_flow.py)*
- *results: [`results/r63_spin_and_moving_masses_in_the_flow.txt`](results/r63_spin_and_moving_masses_in_the_flow.txt)*
- *figure: [`figures/r63_spin_and_moving_masses_in_the_flow_overview.png`](figures/r63_spin_and_moving_masses_in_the_flow_overview.png)*

*The script runs in about 15 s and needs sympy, numpy, scipy and matplotlib.*

## Question

This is agenda Q3: how do spinning masses and pairs of masses work if space is a flowing medium? Shivam's framing:

> "The dynamics of gravity are the dynamics of the fluid ... gravity is the outcome of those interactions and dynamics which is experienced by the object ... the space itself is like a fluid."

E53 had already shown two things. Rivers from two masses do not simply add. And a pull aimed at where a source *used to be* is ruled out by the binary pulsar, so the medium must carry momentum. This entry asks what that momentum looks like, and whether it gives the measured frame dragging and correct moving-mass dynamics.

**Model.** Everything that moves feels the flow geometry `ds² = −α²c²dt² + |dx − s dt|²`. Here space is flat, s is the substrate's flow and α is its clock rate (wave speed, from E54).

## Method

- **P1 (exact, sympy).** One spinning mass is modelled as inflow plus swirl, `s_φ = (2GJ/c²r²) sin θ`. This is the Painlevé–Gullstrand form of Lense–Thirring (Baines, Berry, Simpson & Visser 2021). Compute its full Ricci tensor.
- **P2 (numerical).** Integrate geodesics and parallel-transport a gyroscope's spin through that flow on a polar orbit. Compare with the analytic GR rates, then with Gravity Probe B.
- **P3 (exact, sympy, first order in speed W).** Lorentz-boost the one-mass river. Put it on the medium's own time slices, chosen to be exactly flat. Read off the flow and clock fields that GR requires around a *moving* mass.
- **P4.** The "undragged medium": the mass slides through the medium, its river is simply translated, and clocks are unchanged. Derive the exact slow-motion force law. Size it for the Moon and the Earth in every possible rest frame of the medium. Simulate the Moon's orbit.
- **P5.** Superpose the P3 drag flow of every moving piece of a spinning ball and compare with Lense–Thirring.
- **P6 (conditional algebra).** Can a Bernoulli medium, whose clocks follow its local flow speed, make the clock pattern that P3 requires?

## Results

**P1. Inflow plus swirl is exact GR to first order in spin. Exact, computed here.**
- The Ricci tensor vanishes identically at order J, for any mass and down to the horizon.
- At order J² a residue remains, for example `R_rr = 18 M²a² sin²θ / r⁶` (with J = Ma). The swirl's own shear acts as a source. For the Earth this is about 10⁻²⁷ and irrelevant.
- For a fast-spinning black hole it matters. Kerr admits no slicing with flat space (Visser & Liberati 2022, arXiv:2210.11057, summarising Valiente Kroon 2004 and Garat & Price 2000), not even a conformally flat one. **So an exactly rotating black hole is not "flat space + flow + clock".** The medium needs a strain (tensor) part. E56 reached the same conclusion independently from gravitational-wave polarisations.

**P2. Gyroscopes in the flow reproduce Gravity Probe B. Computed here.**
- Numerical and analytic GR rates agree. The ratio tends to 1 as GM/(c²r) goes to 0: at 10⁻⁴, geodetic is 1.00008 and frame dragging is 0.99991. The residues scale like GM/(c²r), as next-order GR terms should. At the GP-B orbit, GM/(c²r) ≈ 6×10⁻¹⁰.
- Against GP-B (Everitt et al. 2011): geodetic 6601.8 ± 18.3 mas/yr, frame dragging 37.2 ± 7.2 mas/yr. Figures below are prediction minus measurement.

| Swirl model | Frame dragging predicted | σ vs GP-B |
|---|---|---|
| No swirl (rotation drags nothing) | 0 | **−5.2σ, ruled out** |
| GR swirl (the flow of P1) | 39.2 | +0.28σ |
| No-slip viscous drag (Stokes rotlet) | 2.2×10⁹ × GR | **ruled out** |
| Geodetic, from the inflow (all three models) | 6606.1 | +0.23σ |

- The no-slip rotlet has *exactly* the GR shape, sin θ / r². Both are solutions of the vector Laplace equation. Its strength, however, is 2×10⁹ too large. The medium is dragged by rotation, but only by about GM/(c²R) ≈ 10⁻⁹ of full sticking.

**P3. What GR demands around a moving mass. Exact, computed here; this is GR rewritten, not a substrate derivation.**

Take the medium's own time slices, made exactly flat by a relabelling (verified symbolically). Besides the translated river β(x − Wt), GR then requires two extra fields:
- **A clock dipole:** `α = 1 − β·W/c² = 1 + √(2GM/r) (r̂·W)/c²`. The medium's wave speed is slightly higher in front of a moving mass than behind it.
- **A drag flow:** `δs = (2GM/(c²r)) [2(W·r̂)r̂ − W]`. The medium is partly carried along.

**P4. A mass sliding through an undragged medium is ruled out. Exact.**
- The slow-motion equation of motion is `ẍ = ∂ₜs + ∇(|s|²/2) − ∇α − ẋ × (∇×s)`.
- For the translated river this gives Newton plus an extra dipole force `−∇(β·W)`. Its size relative to Newton is 2W/√(2GM/r).
- The medium's rest frame is unknown, so scan all of them. The Earth and Sun differ by 29.8 km/s. **The best possible frame still puts an extra force of 1.37× Newton on both the Moon's orbit and the Earth's orbit.**
- In the simulation, the Moon's distance swings from 406,000 km down to about 1,000 km, inside the Earth, within 90 days. With the P3 clock dipole the extra force cancels exactly, and the orbit stays circular to 10⁻¹².
- Lunar laser ranging excludes this by more than ten orders of magnitude. Binary pulsars do too, with relative speeds of hundreds of km/s.
- So the momentum the medium carries has a specific form: a clock dipole at order √(GM/r)·W, which is needed already at the first order involving motion, plus a drag at order GM·W/r.

**P5. Adding the drag of each moving piece gives exactly half of frame dragging. Computed here.**
- The superposed swirl divided by the Lense–Thirring swirl is 0.50000 at r = 10 and r = 20. Analytically, `∇×δs = 2GM W×r/(c²r³)`, which is half of linearised GR's 4.
- The φ-component is used because a relabelling of time cannot change it.
- "Drags simply add" would predict 19.6 mas/yr: −2.4σ against GP-B, and about −5σ against LAGEOS/LARES at 10 %.
- The other half must come from the way the pieces' inflows combine. That is the E53 non-additivity again. *[Interpretation is a guess.]*

**P6. A Bernoulli medium cannot make the clock dipole by itself. Conditional.**
- Suppose clocks follow the local wave speed, which follows the local density, which Bernoulli sets from the local flow speed in the mass's frame, |β − W|.
- Then `α = F(β² − 2β·W)`. A still mass outside requires F′(0) = 0, but P3 requires F′(0) = 1/2. **Contradiction.**
- Assumption: Painlevé–Gullstrand slicing outside the mass. E55's one-parameter family uses a different slicing (c_s ≠ c outside), so the test must be repeated there. *[open]*

## Interpretation

- **What maps one-to-one.** A spinning mass really is a swirling medium. The swirl has the shape of a viscous rotlet, it reproduces both Gravity Probe B numbers, and a medium with no swirl is ruled out at 5σ. Frame dragging *is* the substrate's vorticity, `∇×s`, to first order. Note that this means the substrate is not irrotational outside a spinning body. A superfluid could only do this with a smooth density of vortex lines.
- **What the medium must carry.** "The medium carries momentum" is now made precise (P3): a clock dipole plus a drag flow, both with fixed strengths. The naive version, where masses slide through the medium, fails at the very first order involving motion, not at some subtle post-Newtonian level.
- **The tension this exposes.** E55 found that the medium must be Galilean underneath. P3 and P6 show that the *coupling of a source* to the medium must transform like a Lorentz boost: the clock rate has to "know" the source's velocity. Any substrate theory must explain how a Galilean medium gives Lorentz-covariant source fields. *[guess: the sink law Γ and the source coupling are where Lorentz symmetry must enter]*
- **Two bodies at 1PN (Einstein–Infeld–Hoffmann) and the pulsar periastron advance.** These are not testable yet. Everything left depends on the rule that combines two flows, which is Q1's missing field law. The pieces any such rule must produce are now specified: the clock dipole, the drag flow, and the missing half of frame dragging.
- **Exact rotating black holes and gravitational waves both need strain of space (a tensor part), not just flow** (P1 here and E56).

## Status

- P1: computed here (exact); the Kerr no-flat-slice result is established in the literature.
- P2: computed here; passes GP-B.
- P3: computed here (exact; GR rewritten).
- P4: **ruled out** (undragged medium).
- P5: computed here; the interpretation is a guess.
- P6: conditional kill; open in E55's slicing.
- Two-body 1PN: open, blocked on Q1.

## References

- Everitt, C.W.F. et al. 2011, "Gravity Probe B: Final results", PRL 106, 221101 (arXiv:1105.3456).
- Baines, J., Berry, T., Simpson, A. & Visser, M. 2021, Painlevé–Gullstrand form of the Lense–Thirring spacetime (arXiv:2006.14258); "Darboux diagonalization of the spatial 3-metric in Kerr spacetime" (arXiv:2009.01397).
- Visser, M. & Liberati, S. 2022, "Painlevé–Gullstrand coordinates versus Kerr spacetime geometry", GRG (arXiv:2210.11057).
- Valiente Kroon, J.A. 2004, PRL 92, 041101 (no conformally flat slices of Kerr; maximal, non-boosted).
- Garat, A. & Price, R.H. 2000, PRD 61, 124011.
- Doran, C. 2000, PRD 61, 067503; Hamilton, A.J.S. & Lisle, J.P. 2008, Am. J. Phys. 76, 519 (river model; Kerr needs a twist).
- Ciufolini, I. & Pavlis, E. 2004, Nature 431, 958; Ciufolini, I. et al. 2019, EPJC 79, 872 (LAGEOS/LARES, about 2 % claimed, disputed by Iorio).
- Shao, L. & Wex, N. 2012, CQG 29, 215018 (preferred-frame α₁, α₂ bounds; arXiv:1209.5171).
- Kramer, M. et al. 2021, PRX 11, 041050 (double pulsar).
- Historical prior art: Stokes 1845 (fully dragged aether) and Fresnel 1818 (partial drag). P3's drag is a GR-fixed partial drag of order GM/(c²r).
