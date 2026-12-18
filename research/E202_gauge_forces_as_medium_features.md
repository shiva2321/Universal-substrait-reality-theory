# E202 — Electromagnetism-type forces as medium features: sign of the force and an entropic Coulomb law (r207)

*Date: 2026-12-14. Open gap "gauge forces (electromagnetism etc.)" (THEORY_CURRENT.md section 8). Standalone entry.*
*Files: [`r207_gauge_forces_as_medium_features.py`](r207_gauge_forces_as_medium_features.py), [`results/r207_gauge_forces_as_medium_features.txt`](results/r207_gauge_forces_as_medium_features.txt), [`figures/r207_gauge_forces_as_medium_features_overview.png`](figures/r207_gauge_forces_as_medium_features_overview.png). Full run about 10–12 minutes on 4 cores (numba); `--replot` rebuilds the figure and numbers from the cached data in seconds.*

## Question

Gravity is already "the medium's own flow and texture". Can the other forces, starting with electromagnetism, also be features of the medium, and what would that take?

## What I did

**A. Which sign does a flow-sourced force have? (analytic formula, checked numerically.)** Two pulsating spheres in an incompressible fluid (the secondary Bjerknes force, known since 1906 and Kelvin's fluid analogies). The mean force is ⟨F⟩ = −ρ ω² V₀² ε₁ε₂ cos(Δψ) / (8π d²). For 1 mm³ bubbles at 1 kHz, 2 mm apart, the numbers are:

| phase difference | mean force |
|---|---|
| in phase | −3.93×10⁻⁶ N (attract) |
| quarter period | about 0 |
| opposite | +3.93×10⁻⁶ N (repel) |

The numerical integral reproduces the formula (−3.927×10⁻⁶ N both ways). So **a source of flow attracts others of its own kind**. That is gravity's sign, and the opposite of electrostatics (like charges repel). This is the standard result that spin-0 and spin-2 exchange attract like with like and spin-1 exchange repels (Feynman, Weinberg). **Electromagnetism cannot be a flow-source channel.** It needs a vector channel (circulation, phase or flux) in addition to the texture and flow that carry gravity.

**B. Can a constrained flux medium give a Coulomb force with no field energy at all? (Monte Carlo, computed here.)** A cubic lattice of integer fluxes n ∈ {−1, 0, 1} on links, all configurations equally likely, with a Gauss-law constraint: net flux out of every site is zero except at the two defect sites, which carry charge +1 and −1 (flux ends). The Monte Carlo moves are plaquette flips (which keep the Gauss law) plus defect hops. Every allowed configuration has the same energy, so any force is entropic.

- **Vacuum stiffness (no defects, L = 16, four chains).** Transverse flux fluctuations give the stiffness K(k) = N/⟨|n_t(k)|²⟩. It is flat in k: 1.105 ± 0.006 (k = 0.39), 1.106 ± 0.003, 1.112 ± 0.003, 1.104 ± 0.002 (k = 1.57). The k → 0 extrapolation gives K₀ = 1.110.
- **Defect pair on an 8³ periodic box.** Four chains of 1.5×10⁶ sweeps, about 11,700 samples per displacement vector. The probability of the pair at separation d is expected to follow P ∝ exp(K G(d)), with G the exact periodic lattice Green function (about 1/4πd at large d). Result:

| fit | K | χ² |
|---|---|---|
| all shells, d ≥ 1 | 1.094 ± 0.030 | 46 for 29 |
| d ≥ 1.9 | 1.062 ± 0.041 | 44 for 26 |
| vacuum K₀ = 1.110 fixed, constant free | — | 48 for 27 |
| no force (constant) | — | 720 for 27 |

- **The Coulomb term improves χ² by about 676.** The coupling measured from the pair (1.09 ± 0.03) agrees with the coupling measured separately in the empty vacuum (1.11). The error bars come from only four independent chains, so they are rough (χ²/dof ≈ 1.7).
- The potential difference over the box is small (U changes by about 0.03 between d = 2 and d = 6), so this is a modest signal, but it is large against the sampling error and has no free parameter except one constant.
- The force is proportional to temperature (F = −T dS/dd) and the coupling is the medium's stiffness K per unit cell.

**What was simulated and what was not.** I simulated a plus-minus pair and it attracts. Like charges repelling follows from the same Gaussian structure but was not simulated.

**C. What this does and does not give.**
- A medium with a conserved-flux (Gauss-law) constraint gives a long-range 1/r potential between its defects, with no field energy at all. The mathematical structure is the same as gravity's constraint in E150 (div F = 8πGρ), a Gauss law. Established physical realisations: spin ice (Castelnovo–Moessner–Sondhi 2008), U(1) quantum spin liquids and string-net condensates (Levin–Wen 2005: emergent photons and electrons), and ³He-A (Volovik).
- A plain superfluid does not give point charges in 3+1 dimensions. In 2+1D a superfluid is exactly a U(1) gauge theory (vortices are the charges); in 3+1D its dual is a 2-form gauge field whose charged objects are vortex lines, not points, and it is not Maxwell. [Established duality, not recomputed here.] So the medium has to be flux-constrained or loop-condensed.

## Verdict (plain words)

- **Works:** the medium can carry a second, vector-type channel whose constraint (a Gauss law) produces an exact 1/r force between its ends with no field energy. This is an entropic force, the same family as Verlinde's gravity idea.
- **Forced by the signs:** electromagnetism and gravity cannot come from the same channel. Gravity attracts like with like (flow sources, spin-2). EM repels like with like (flux, spin-1). So the medium needs both a flow-and-texture channel and a flux channel.
- **Not delivered:** the strength of the coupling (α = 1/137 is an input, as is K here), the non-abelian groups SU(2) and SU(3), and parity violation. I did not find a way to get these from the medium.
- **Prediction:** none that differs from the Standard Model. This item does not discriminate between A and B.

Status label: **mechanism plausible (toy confirmed), coupling and non-abelian structure open**.

## References

- Bjerknes (1906) pulsating-sphere forces; Kelvin's hydrodynamic analogies.
- Castelnovo, Moessner & Sondhi, Nature 451, 42 (2008) (spin-ice monopoles); Levin & Wen, PRB 71, 045110 (2005); Volovik, *The Universe in a Helium Droplet*.
- E150 (flow rule, Gauss law for gravity), E140–E141 (A and B candidates).
