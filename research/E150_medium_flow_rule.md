# E150: The medium's own flow rule, derived from what the substrate must be (r155)

*Date: 2026-12-13. Standalone entry, not yet merged into `LAB_NOTEBOOK.md`. Agenda step 2 of 4 ("derive the medium's own flow rule, so it's no longer borrowed from Einstein"). Numbering block: E150–E159 / r155–r164.*

*Files:*
- *script: [`r155_medium_flow_rule.py`](r155_medium_flow_rule.py) (about 20 s; needs sympy, numpy, matplotlib)*
- *results: [`results/r155_medium_flow_rule.txt`](results/r155_medium_flow_rule.txt)*
- *figure: [`figures/r155_medium_flow_rule_overview.png`](figures/r155_medium_flow_rule_overview.png)*

## Question

Until now the medium's flow law was GR's Hamiltonian constraint, typed in by hand (E53–E56, E60). E65 also left an unexplained negative "volume" term. Can both be **derived** from properties of the substrate, or shown impossible in a given class?

## Method

Instead of guessing a Lagrangian, classify substrates by two yes/no properties and derive what each one forces:

- **No memory of place** (spatial relabelling): the medium's energy does not care which element sits where. It has no reference shape and no reference volume, as an ideal fluid has no reference shape.
- **No preferred "now"** (time relabelling): each element's clock may be relabelled freely, with the light cone c. A substrate of points random in spacetime (E80, the favoured candidate) has this by construction.

The general linearised medium is `A(K_ijK_ij − λK²) + C·φR⁽¹⁾ + D·(√γR)⁽²⁾ + memory terms (shear μ, volume B)`, with flow n_i (shift) and clock rate φ (lapse). Everything is done in sympy, then checked numerically.

## Results

**P1. No memory of place ⇒ the flow is a constraint, not a fluid variable. [proved]**
- The kinetic term and the curvature energy are invariant under relabelling for every λ. Shear memory (an elastic solid) and volume memory (a fluid whose elements are counted) are not.
- By Noether's second theorem the flow's equation is then exactly the momentum constraint.
- Memory does not add wave modes (the flow and clocks stay auxiliary), but shear memory gives gravitational waves a mass, ω² = k² + μ. Shear and volume memory together add a potential growing like r beyond the graviton's Compton length.

**P2. No preferred "now" ⇒ λ = 1 and gravitational waves at light speed. [proved, linearised]**
- Invariance under clock relabelling (δφ = ∂_tξ, δn_i = −c²∂_iξ) has a unique solution: **λ = 1 exactly** and clock coupling C = A c².
- If each element's clock rate multiplies that element's whole energy (lapse × energy), the same functional gives both terms, so D = C and **c_gw² = c²**.
- This is the old result of Hojman–Kuchař–Teitelboim (1976), read as a property of the medium.
- So Q8's ξ = 1 is not a separate miracle. It follows if the substrate has no preferred "now".

**P3. A substrate action that is a spacetime scalar gives λ = 1. [proved, Bianchi I]**
- √−g R = N√γ(K·K − λK²) + d/dt(2√γK), with λ = 1, for any lapse N(t) and any three scale factors.

**P4. The flow rule in plain fluid language (flat "now"). [proved, exact identities]**
- **Gauss law:** `div F = 8πGρ + |ω|²/4`, with `F = ½[v(div v) − (v·∇)v]`. The flux of F through any closed surface counts the mass inside, plus swirl energy. Locally: the sum of pairwise products of the flow's principal stretch rates equals 8πGρ.
- **Ampère law:** `curl ω = 16πG j`. Moving matter drags swirl, which reproduces E58's frame dragging.
- **Euler law** (free-falling clocks, dust): `D S_ij/Dt + θ S_ij = 4πGρ δ_ij`. Equivalently, the medium obeys Euler's equation Dv/Dt = −∇P, whose pressure Hessian is set by its own strain, Hess P = θS − S·S − 4πGρ I. Its trace gives **∇²P = 4πGρ exactly**: Newton's law, with no weak-field approximation. Verified exactly on inhomogeneous collapse (LTB): all residuals are 0.
- **Theorem: the Kepler river exists iff λ = 1.** On a flat "now", the momentum constraint reads (1−λ)∇(div v) − ½ curl ω = −8πG j. For λ ≠ 1, radial flows must be v = ar + b/r², and the Hamiltonian then forces b = 0. The Kepler inflow r v² = 2GM has residual −(9√2/4)(λ−1)√M r^(−5/2).
- **So "gravity is flow through flat space" REQUIRES the exact negative volume coefficient.** With λ ≠ 1 gravity can exist only as a medium at rest in curved space, not as a flow.

**P5. 3D grid check, no symmetry used. [computed]**
- Exact inhomogeneous dust collapse (LTB) was sampled on 64³–128³ Cartesian grids.
  - Gauss law error: 5×10⁻⁵ to 3×10⁻³, shrinking with resolution.
  - Newton trace error: 9×10⁻⁵ to 1×10⁻².
- Flux of F through cubes equals 8πG × enclosed mass to 10⁻⁴ (ratios 0.9999–1.0007).
- The inflow first reaches light speed at t = 4.18 GM/c³; the final horizon is at 2GM/c².

**P6. Path independence. [computed]**
- Linear 3D evolution with the clock rate chosen freely (zero, or random in space and time):
  - **λ = 1:** the constraints stay at 10⁻¹⁴ for any clock choice.
  - **λ = 1.05 and 0.9:** they drift to order 1.
- A λ ≠ 1 medium therefore needs one special clock law, i.e. a physical preferred "now" (E60 constrains that).
- Nucleosynthesis allows 0.926 < λ < 1.095 even then (G_cosmo/G_N = 2/(3λ−1)).

**P7. Space has no shape memory. [computed vs measured]**
- LVK GWTC-3 bounds the graviton mass to m_g < 1.27×10⁻²³ eV/c², so the **shear stiffness of space is below 1.0×10¹⁰ Pa**.
- That is softer than steel (7.9×10¹⁰ Pa), and 2×10⁻¹⁰⁴ of the Planck pressure.
- **A Planck-scale crystal or solid is ruled out a third way.**

**P8. The negative volume term, derived. [proved + computed]**
- Links give a⟨(n·K·n)²⟩. Adding a volume term bK² gives λ_eff = −(a + 15b)/(2a). The time-relabelling symmetry (λ = 1) forces **b = −a/5**: negative, and exactly one fifth of the link coefficient. E65's 15/2 and −3/2 are exactly this ratio.
- It is a *rate* (kinetic) term, not compression energy. The medium's volume change acts as its internal clock (York time), as −E² sits in a particle's mass shell because its proper time can be relabelled.
- The term is not a runaway ghost because the volume mode is constrained, not free (P1/P2: no scalar mode).
- Random links per cell give λ_eff = 1.000 ± 0.019 at N = 768, with cell-to-cell scatter ∝ N^−0.53.

## Verdict

| Claim | Status |
|---|---|
| Flow = constraint ⇐ medium has no memory of place (no reference shape or volume) | **proved** |
| λ = 1 (the exact negative volume term) and c_gw = c ⇐ no preferred "now" + clock × energy | **proved** (linear); HKT 1976 nonlinear |
| Gauss law div F = 8πGρ (+swirl), Ampère curl ω = 16πG j, Euler law with ∇²P = 4πGρ exact | **proved**; 3D grid check to 10⁻⁴ |
| Gravity as flow through flat space exists only if λ = 1 | **proved** (theorem) |
| Space is elastic (has shape memory) | **ruled out**: μ < 10¹⁰ Pa |
| A preferred "now" with λ ≠ 1 | constrained (0.93–1.10 BBN; E60), and kills the flow picture |

**In plain words:**
- The flow rule is no longer borrowed. It follows from two properties of the medium: it forgets which bit is where, and it has no special "now".
- With those two properties, Einstein's equations are the only simple outcome. The negative volume term comes out with exactly the right size.
- The rule itself reads like fluid physics: a Gauss law for the inflow, swirl dragged by moving matter, and an Euler equation whose pressure is exactly Newton's potential.

**Honest limits:**
- This derives GR from symmetries, so it predicts nothing new beyond GR. That is the price of the symmetry.
- Flat "now" slices do not exist for spinning holes or gravitational waves; there the texture (E60) is needed.
- The nonlinear uniqueness step (that only ³R + Λ survives) is cited from Hojman–Kuchař–Teitelboim and Kuchař, not re-derived.
- "Clock × energy" is an assumption about the substrate.

## Still open

- Show that a causal-set (spacetime-random) substrate actually realises clock × energy (Benincasa–Dowker action → Einstein–Hilbert).
- The two-mass flow: the linearised flow operator around a river is elliptic, so the combination law can now be solved. That is the next concrete calculation.
- *[guess]* The E55 "drain" is the birth of substrate elements at a rate ∝ spacetime volume (causal-set growth), not a loss of conserved fluid.

## References

- Hojman, Kuchař & Teitelboim, Ann. Phys. 96, 88 (1976); Kuchař, J. Math. Phys. 15, 708 (1974); Teitelboim (1973)
- Barbour, Foster & Ó Murchadha, CQG 19, 3217 (2002)
- DeWitt, Phys. Rev. 160, 1113 (1967); York, PRL 28, 1082 (1972)
- Salmon, Ann. Rev. Fluid Mech. 20, 225 (1988) (particle relabelling and circulation)
- Rubakov (2004) hep-th/0407104; Dubovsky, JHEP 0410:076 (2004) (Lorentz-violating massive gravity)
- LVK, Tests of GR with GWTC-3, arXiv:2112.06861 (m_g bound)
- Hořava, PRD 79, 084008 (2009); Blas, Pujolàs & Sibiryakov (2010); Carroll & Lim (2004) (BBN)
- Hamilton & Lisle (2008) (river model); E53–E58, E60, E64, E65, E80

## Correction note (2026-12-13, from E151)

- "The combination law can now be solved" in *Still open* is **wrong as stated.** [E151](E151_two_masses_one_flow.md) shows that no flat slice exists through two masses (defect ∝ the second mass), so the two-mass flow cannot be solved on flat slices. It needs a texture, which carries about 6 % of the field for equal masses.
- The claim "reproduces E58's frame dragging" in P4 was asserted here and is **verified in E151 (P5)**.
- The Euler law in P4 assumes lapse 1; this holds for one mass but not generally.
