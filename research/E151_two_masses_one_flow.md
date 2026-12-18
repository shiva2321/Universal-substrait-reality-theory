# E151: Can one flow carry two masses? How rivers combine (r156)

*Date: 2026-12-13. Standalone entry, not yet merged into `LAB_NOTEBOOK.md`. Follow-up to [E150](E150_medium_flow_rule.md) (agenda step 2). Numbering block E150–E159 / r155–r164.*

*Files:*
- *script: [`r156_two_mass_flow.py`](r156_two_mass_flow.py) (about 1 minute; needs sympy, numpy, scipy, matplotlib)*
- *results: [`results/r156_two_mass_flow.txt`](results/r156_two_mass_flow.txt)*
- *figure: [`figures/r156_two_mass_flow_overview.png`](figures/r156_two_mass_flow_overview.png)*

## Question

E150 gave the medium's flow rule for one mass: a Gauss law for the inflow, an Ampère law for swirl, and an Euler law. How does the flow of **two** masses combine? E53 had found that simply adding two single-mass rivers is wrong (95 % force error). Is there a correct combination law, or is something deeper missing?

## Method

The test is whether a "flat now" exists, meaning time slices on which space is exactly flat, which is where the river picture lives. To leading order in G this reduces to one exact equation (sympy):

- A weak-field static spacetime has `ds² = −(1−2U)dt² + (1+2U)dx²`.
- A new time `t' = t + T(x)` gives slices with metric `δ_ij + 2Uδ_ij − ∂_iT∂_jT`.
- The slice is flat (up to relabelling positions) iff its linearised Einstein tensor vanishes. Both pieces are exact identities:
  - `G[∂T∂T] = −cof(Hess T)`;
  - `G[2Uδ] = −(Hess U − I∇²U)`.
- **Flat-slice condition: `cof(Hess T) = Hess U − I∇²U`.** That is 6 equations for 1 unknown function. Its trace is E150's Hamiltonian constraint. A single mass solves it exactly (T = 2√(2GMr), the Kepler river).

## Results

**P1. The condition is exact and reproduces the one-mass river. [proved]** See above.

**P2. For two masses there is no solution at all. [proved numerically, pointwise]**
- Wherever the field's tidal tensor M = Hess U has one positive and two negative eigenvalues (nearly everywhere), the only candidate is `H = −adj(M)/√det M`. A flow exists only if H is a Hessian, i.e. `∂_kH_ij = ∂_iH_kj`.
- Relative defect at 2000 random points:

| Case | Median defect |
|---|---|
| one mass (control) | 9×10⁻¹⁰ (rounding) |
| second mass 0.001× | 4.5×10⁻⁴ |
| second mass 0.01× | 4.4×10⁻³ |
| second mass 0.1× | 3.8×10⁻² |
| equal masses | 1.1×10⁻¹ (90th percentile 0.39) |

- The defect grows as (m₂/m₁)^0.96, i.e. linearly in the second mass.
- Conclusion: **no flat slice exists through the spacetime of two masses, to leading order in G.** This is the two-body version of the Kerr result of Visser & Liberati (2022). The one-mass case works only because 6 equations collapse to 1 by spherical symmetry.

**P3. How much strain does the best flow leave behind? [computed; upper bound]**
- Axisymmetric least squares, with unknown T(ρ, z) on a grid and masses on the axis.
  - The residual changes by less than 2 % between grid spacing 0.3 and 0.2.
  - The single-mass floor falls 2.4× (second-order convergence).
  - Starting from the sum of two rivers gets stuck at 0.91, so the best of the starts is taken.
  - A larger box lowers the average (4.6 %) because it includes more far field; a larger mask gives 5.9 %.
- Best rms residual of the curvature equation, relative to the field:

| Second mass | Residual |
|---|---|
| 0.01× | 0.9 % |
| 0.03× | 2.2 % |
| 0.1× | 4.0 % |
| 0.3× | 5.4 % |
| equal | 6.1 % |

- Close to the pair, the local residual is 35 % (median); it falls to 4 % at 4–6 separations out.
- So even the best flow leaves a few percent of the two-body field to be carried by strain of space, concentrated near the pair. This is an upper bound on the minimum, since a better flow may exist. P2 proves the minimum is not zero.
- Rough size of the texture needed: about the same fraction of 2U, i.e. about 6 % of the weak-field strain for equal masses. *[estimate: a curvature ratio, not a solved texture field]*

**P4. Rivers add as energies, not speeds. [follows from the quadratic Hamiltonian; checked on the axis]**
- Far from the pair, the Hamiltonian constraint sees only the total mass, so v² = Σ vᵢ² (not v = Σ vᵢ). Two equal masses flow at √2× one mass's speed, not 2×.
- On the symmetry axis beyond the upper mass, the best flow follows the Bernoulli speed √(2U) (about 10 % above it near the pair) and the single river of the total mass; the sum of two rivers is 30–40 % too fast.
- The best flow's lapse N² = 1 − 2U + v² is not 1 in general, which is why it differs from Bernoulli.

**P5. Swirl is the additive part. [proved]**
- **Frame dragging verified.** A rigidly rotating uniform ball, solved exactly (sympy ODE for curl curl v = 16πG j), gives `v_φ = 2GJ sin θ/r²` outside. It matches E58's gyroscope flow exactly (difference 0). E150 asserted this; it is now checked.
- **Moving mass.** On a flat slice with lapse α, the momentum constraint is `∂_j[(S_ij − δ_ijθ)/α] = −8πG j_i`.
  - E58's moving-mass solution (translated river + drag `ds = (2GM/r)[2(W·n)n − W]` + clock dipole `α = 1 − v·W`) satisfies it with a residual of 4×10⁻¹⁶.
  - Without the dipole, the residual is 0.43; with the wrong sign, 0.86; the dipole alone gives 0.43.
  - The flux through a sphere around the mass is −8πGMW (computed −13.07, 26.14, −16.34, matching the expected values to 4 digits). The solution carries exactly the mass's momentum.
  - The drag's curl is exactly **½** of the α = 1 Ampère solution (A_C = 4GMW/r). The other half comes from the clock dipole multiplying the river's own strain. **This explains E58's open "1/2".**
- For bodies at rest (α = 1) Ampère's law is linear in v, so the swirl of several spinning bodies adds exactly.

## Verdict

| Claim | Status |
|---|---|
| Flat-slice condition `cof(Hess T) = Hess U − I∇²U` | **proved** (exact identities) |
| No flat slice exists through two masses, to leading order | **proved** (non-integrable, defect ∝ second mass) |
| Best flow leaves about 6 % (equal masses) to strain of space | **computed**, upper bound |
| Inflow adds in energy (v² = Σvᵢ²); swirl adds linearly | **proved** (Hamiltonian quadratic, momentum constraint linear) |
| E58's moving-mass solution satisfies the momentum constraint with a clock dipole | **proved** (4×10⁻¹⁶); source strength exact |

**In plain words:** the one-mass river is a special case. Two masses cannot be carried by any flow through flat space. The flow does most of the work (94 % in the equal-mass test), but space must also be strained a little near the pair. This is the same message as for spinning holes: the texture of E60 is needed, and it is not optional. The part of gravity that is a flow adds in two clean pieces: swirl adds exactly, and inflow adds as energy.

**Honest limits:**
- Leading order in G only (Newtonian masses).
- Axisymmetric test with the masses on the axis.
- The "6 %" is a curvature ratio over a box, not a solved texture field.
- Moving two-body (1PN) needs the texture too, so it is not solved here.

## Correction to E150 (appended, nothing overwritten)

- E150 said the combination law "can now be solved" (linearised operator elliptic) and suggested the two-mass flow was the next step. E151 shows it **cannot** be solved on flat slices. The flow must be combined with a texture; this is the E60 picture, now with a number attached.
- E150 asserted that the Ampère law reproduces E58's frame dragging. That is now verified (P5).
- E150's Euler law assumed lapse 1 (free-falling clocks). That holds for the single-mass river, but for two masses the lapse of a flat slice is not 1.

## Still open

- Solve the full two-body flow plus texture in 3D (not only axisymmetric), then the moving case (EIH).
- Find the minimal static strain field the texture must carry near a pair, and its energy.
- Does the strain contribution change anything measurable? Presumably not (it is GR in another slicing), but it fixes how much of gravity the "medium flow" can ever claim.

## References

- Visser & Liberati (2022) (no flat slicing of Kerr)
- Hamilton & Lisle (2008) (river model); E53, E58, E60, E150
- Will (2018) / Blanchet (2014) (g₀ᵢ = −4ΣmⱼWⱼ/r in post-Newtonian gauge)
- Lense & Thirring (1918); Everitt et al. (2011) (Gravity Probe B)
