# E160: Why light and matter share one speed, and why moving observers can't see the medium (2026-12-13)

*A stand-alone notebook entry like E52–E80 (not merged into `LAB_NOTEBOOK.md`). Block: E160–E169 / r165–r174.*

**Question (Shivam, via the coordinator).** Show from the substrate itself why all fields share one speed c and why observers moving through it cannot detect it. Or quantify what is left over against Michelson-Morley, SME and cosmic-ray limits.

**Files** (all in `research/`):
- [`r165_light_on_the_cells.py`](r165_light_on_the_cells.py), [`results/r165_light_on_the_cells.txt`](results/r165_light_on_the_cells.txt), ![r165](figures/r165_light_on_the_cells_overview.png). ~12 min on 4 cores, needs numpy, scipy, matplotlib, finufft.
- [`r166_moving_rods_and_clocks.py`](r166_moving_rods_and_clocks.py), [`results/r166_moving_rods_and_clocks.txt`](results/r166_moving_rods_and_clocks.txt), ![r166](figures/r166_moving_rods_and_clocks_overview.png). ~1 min.
- [`r167_quantum_leak_and_bounds.py`](r167_quantum_leak_and_bounds.py), [`results/r167_quantum_leak_and_bounds.txt`](results/r167_quantum_leak_and_bounds.txt), ![r167](figures/r167_quantum_leak_and_bounds_overview.png). ~1 min.

Labels: **[established]** published · **[computed here]** · **[assumed]** · **[guess]**.

---

## Plain summary (for Shivam)

1. **Classically, one speed of light comes out of the cell geometry, with no tuning.** If every cell's stiffness and mass come from its own shape, then light (a two-polarisation field) and scalar waves have the same long-wave speed to 4×10⁻⁴ or better. That was checked on random cells and on evenly spread cells. If the couplings are set by hand instead (all equal), light runs at 0.28 of the scalar speed. So "one speed" is a property of geometry-consistent cells, not an accident.
2. **Moving observers can't tell, to the accuracy the simulation can see.** A knot of waves moving through the substrate gets shorter and its internal clock slows by exactly Lorentz's factor. The leftover error falls as (grain size / knot size)², on regular, jittered and random grains alike. For an electron on a Planck-size grain that is about 10⁻⁵⁰.
3. **But quantum loops spoil it, if the substrate has a rest frame.** Any grid that cuts off waves using its own rest frame makes a speed difference of at least g²/(24π²) between species, however fine the grid. I recomputed this independently. For electrons and light that is about 4×10⁻⁴. The measured limit is 6×10⁻²⁰. Protons against light need 10⁻²³, and the leak is about 2×10⁻². So a substrate with a rest frame needs its bare constants tuned to 10⁻¹⁶ to 10⁻²².
4. **Together with E80, the verdict is firm.** A substrate with a rest frame fails by 15 to 21 orders of magnitude unless tuned. Two independent routes, E80's running of couplings (10⁻²³ tuning) and this loop calculation, say the same thing. What survives is a substrate with no rest frame, or one where the cutoff itself is Lorentz-invariant.

---

## 1. Light on the same cells as scalar waves [computed here, r165]

**Setup.** Discrete exterior calculus on the periodic Delaunay/Voronoi complex. Potentials A sit on edges, flux B on faces. Hodge stars come from the circumcentric dual: star₁ = |dual facet|/|edge|, star₂ = |dual edge|/|face|, star₀ = cell volume. Light obeys ⋆₁A″ = −d₁ᵀ⋆₂d₁A, the scalar obeys ⋆₀φ″ = −d₀ᵀ⋆₁d₀φ. Gauge modes are lifted by an exact term, which is possible because d₁d₀ = 0. Box L = 16, 4096 points, exact lowest eigenvalues (shift-invert).

**Exact identities** (Poisson and stealthy, 27 000 tetrahedra):

| Check | Result |
|---|---|
| max abs(d₁d₀) | 0 |
| Euler characteristic (3-torus) | 0 |
| Σ cell volumes / L³ | 1.000000000000 |
| Negative dual measures | none |
| Σ_e abs(e) abs(e\*) t tᵀ / V − I (permittivity = 1) | 2–4×10⁻¹⁵ |
| Σ_f abs(f) abs(f\*) n nᵀ / V − I (permeability = 1) | 6–9×10⁻¹⁵ |

**Why this gives one speed.** Permittivity and permeability both equal the identity, exactly and cell by cell (the same cell identity E59 used to kill Rayleigh scattering). So the long-wave light speed is √(1/(εμ)) = the scalar speed, set only by geometry. [argument; consistent with the numbers below]

**Spectrum** (the lowest four box shells):

| | Poisson | Evenly spread (stealthy) | Poisson, all stars = 1 |
|---|---|---|---|
| modes in lowest shell (light / scalar) | 12 / 6 | 12 / 6 | 12 / 6 |
| zero modes (light / scalar) | 3 / 1 | 3 / 1 | 3 / 1 |
| c_light / c_scalar at k = 0.39 | 1.0018 | 1.0023 | **0.277** |
| fitted c₀ light / c₀ scalar − 1 | +3.8×10⁻⁴ | +1.3×10⁻⁴ | −0.73 |
| fitted dispersion β (c² = c₀²(1 − βk²)) light / scalar | 0.063 / 0.083 | 0.033 / 0.061 | 0.118 / 0.194 |
| direction spread of c within a shell | 6×10⁻⁴ | 7×10⁻⁵ | 1.5×10⁻² |

- Two polarisations come out exactly (2× the scalar shell sizes), and exactly 3 harmonic zero modes, as on a 3-torus.
- The differences in c₀ of order 10⁻⁴ come from fitting four shells in a small box. They are not resolved as real violations. The shell-by-shell ratio grows like k², so it is a difference of dispersion (β), not of the limiting speed.
- The light and scalar dispersion coefficients differ by about 25 % (Poisson) to 45 % (stealthy). That is a Planck-scale correction of order (ka)², see the table in section 4.

**Not tested here:** fermions (spinors), the tensor texture (E60), and boxes bigger than 16³ (k below 0.39).

## 2. Moving rods and clocks [computed here, r166]

**Model.** φ⁴ field with a kink (the "rod") on a 1D substrate with CFL couplings (mass = cell length, stiffness = 1/gap). The kink's internal shape mode is the "clock" (rest frequency √3). Substrates: uniform, jittered (±0.35 a), random gaps (Gamma(4)). Kinks are launched with the exact boosted profile at v = 0.3–0.85 c and absorbed at the ends by sponges. Rod length W = Σ mᵢ(1 − φᵢ²) (continuum 2/γ). 45 runs.

**Result.** Rod length and clock rate follow 1/γ at every v. Deviation of (measured / Lorentz) − 1 at v = 0.85 c:

| a / kink width | rod, uniform | rod, jittered | rod, random | clock, uniform | clock, random |
|---|---|---|---|---|---|
| 0.125 | 9.8×10⁻³ | 1.2×10⁻² | 1.4×10⁻² | 7.6×10⁻² | 0.45 |
| 0.0625 | 2.4×10⁻³ | 3.3×10⁻³ | 4.8×10⁻³ | 1.3×10⁻² | 3.6×10⁻² |
| 0.03125 | 6.0×10⁻⁴ | 8.2×10⁻⁴ | 1.3×10⁻³ | 3.1×10⁻³ | 8.2×10⁻³ |

- Log-log slopes are 1.7–2.1 for rods and 2.1–3.9 for clocks. The leftovers go as a² (the clock numbers at the coarsest random spacing are not yet in the asymptotic range).
- No measurable drag: the deceleration of the kink is at most ~10⁻⁶ in units of c per kink-light-crossing time, and 10⁻⁸ or less on the finer grids.
- Honest reading: the continuum equation is exactly Lorentz-invariant, so this is a convergence test. The content is the size of the leftovers and that randomness does not make them worse than a lattice does (rod within 2× of uniform).
- Scaling to an electron: leftover ≈ (a/λ_C)² (v/c)² with a = 3.2 ℓP and λ_C = 3.9×10⁻¹³ m gives about 3×10⁻⁵⁰. [assumed: the same a² law holds in 3D with fermions]

**Caveat.** 1D, scalar kink, one substrate sample per row.

## 3. The quantum leak [computed here, r167; published result confirmed]

**Published claim** [established: Collins, Perez, Sudarsky, Urrutia, Vucetich, PRL 93, 191301 (2004), eq. A.2]. In Yukawa theory, if the fermion propagators are multiplied by a smooth cutoff f(abs(k_space)/Λ) that acts on spatial momentum only, the scalar self-energy gets different coefficients for p_space² and p₀². The difference is ξ = g²/(6π²)[1 + 2∫₀^∞ x f′(x)² dx] and does **not** vanish as Λ → ∞.

**Independent check (Euclidean one-loop integral, 4 cutoff shapes, Λ/M = 30–1000).** The difference Z_space − Z_time is constant in Λ to 0.1 % above Λ = 300 M, and its ratio to (1 + 2I_f)/(6π²) is the same for all four shapes (−0.4992 to −0.4996, with I_f = 0.4, 0.5, 1, 2). So the Λ-independence and the shape law are confirmed. The overall constant is 1/2 of the published formula; I take this as a convention (my δc/c = (Z_space − Z_time)/2 and a different normalisation of the field) but did not trace it. It does not matter for the conclusion, and I use the smaller number.

**Consequence.** Since I_f ≥ 0, **no choice of cutoff shape can remove the leak**: δc/c ≥ g²/(24π²).

| Pair | Leak (floor) | Limit | Verdict |
|---|---|---|---|
| light vs electrons (g² = 4πα, order of magnitude stand-in for QED) | ≥ α/(6π) = 3.9×10⁻⁴ | κ̃_tr < 6×10⁻²⁰ (Auger, 98 % CL, Klinkhamer & Schreck 2008) | fails by ~10¹⁶ |
| protons vs light (α_s ≈ 0.3) | ≥ 1.6×10⁻² | < 10⁻²³ (Coleman & Glashow 1999, via E80) | fails by ~10²¹ |
| tree level species mismatch | 0 (section 1) | | passes |
| light dispersion, quadratic (β ≈ 0.05, a = 3.2 ℓP) | E_QG,2 ~ 1.4 E_Pl | > 6×10⁻⁸ E_Pl (LHAASO GRB 221009A, 95 %) | passes by ~10⁷ |

Bare parameters would have to cancel the loop to about 2×10⁻¹⁶ (photon vs electron) and 6×10⁻²² (proton vs light).

**Michelson-Morley / resonator bridge.** In a cavity moving at 370 km/s (CMB frame) a speed mismatch δc/c gives dT/T = (v/c)² δc/c, which is 5.9×10⁻¹⁰ for 3.9×10⁻⁴. Nagel et al. 2015 reach 9.2 ± 10.7 ×10⁻¹⁹ in frequency, but their page says this is a combination of photon and electron effects, and Klinkhamer & Schreck quote the direct isotropic lab bound as only 2×10⁻⁷. So the resonator comparison is indicative (about 10⁸ above sensitivity); **the decisive bounds are the cosmic-ray ones**, which do not depend on how the experiment is read.

**Caveats.**
- The Yukawa loop with g² = e² is a stand-in for QED and QCD, correct only in order of magnitude. The floor g²/(24π²) holds for the scalar-fermion loop; a full SM calculation would change the number, not the sign or the Λ-independence. [guess]
- The argument assumes a sharp preferred frame for the cutoff. A cell substrate's "cutoff" is not literally f(abs(k)/Λ), but Collins et al.'s point is that any regulator that picks a frame leaks, and the floor is shape independent.

## 4. Verdict

| Question | Answer |
|---|---|
| Why do light and scalar waves share c? | Geometry-consistent couplings give ε = μ = 1 exactly, so one speed [computed + argued]. Needs no tuning, but needs the couplings to come from the cell geometry. All-equal couplings give 0.28. |
| Can moving observers see the medium with rods and clocks? | Not classically: Lorentz factor to (a/size)², any grain type [computed, 1D]. |
| Do quantum loops keep it that way? | **Not on a substrate with a rest frame.** Leak ≥ 4×10⁻⁴ vs limit 6×10⁻²⁰ [computed + published]. |
| What survives? | A substrate with no rest frame (E80: spacetime-random points, one light cone by symmetry), or a Lorentz-invariant cutoff. |

**What this changes.**
1. E59's open item "boosts" is now answered for a spatial substrate: it passes every classical test and fails the quantum one by 15–21 orders unless tuned.
2. E80 reached the same verdict by a different route (RG running left 75 % of a mismatch, needing 10⁻²³ tuning). Two independent calculations now disfavour a rest frame.
3. The vector sector asked for in E59 is built (Maxwell on the Voronoi complex) and works at tree level.

**Related findings from other threads, not verified here.**
- E150 (flow-rule thread): if clocks can be relabelled locally (no preferred "now"), the linearised gravity coefficient λ is forced to 1 and gravitational waves travel at exactly c. This fits the frame-free conclusion.
- E170 (quantum-medium thread): in a critical Ising chain with a small field, the two lightest particles share their limiting speed to 1.9 %, a heavier one to 6.9 %. That is emergent Lorentz invariance at one critical point. Caution: E80 computed that with several species and QED-size couplings the speeds do not converge under running, so this alone does not make a spatial substrate safe.

## 5. Open
1. **Spacetime-random substrate:** does the leak vanish if the regulator is Lorentz-invariant (a causal set)? Needs its own loop calculation with a sprinkled cutoff; swerves (Dowker-Henson-Sorkin) are the known cost.
2. **Do fermions share c?** Dirac field on the same complex (spinors on a Voronoi complex are hard). Untested.
3. **3D moving knot** (a trapped-wave soliton in 3D) for the rod/clock test, and with the E70 spinor domain-wall pair.
4. **Larger boxes** (L = 24–32) to pin c₀ light vs scalar to 10⁻⁵ (needs a better eigen-solver than shift-invert LU).

## References
- Collins, Perez, Sudarsky, Urrutia & Vucetich, PRL 93, 191301 (2004), [gr-qc/0403053](https://arxiv.org/abs/gr-qc/0403053). Eq. A.2 quoted from the ar5iv page.
- Klinkhamer & Schreck, PRD 78, 085026 (2008), [arXiv:0809.3217](https://arxiv.org/abs/0809.3217). κ̃_tr < 6×10⁻²⁰ at 98 % CL (Auger); direct lab bound 2×10⁻⁷.
- Nagel et al., Nat. Commun. 6, 8174 (2015), [arXiv:1412.6954](https://arxiv.org/abs/1412.6954). Δν/ν = (9.2 ± 10.7)×10⁻¹⁹.
- LHAASO, [arXiv:2402.06009](https://arxiv.org/abs/2402.06009): E_QG,2 > 6×10⁻⁸ E_Pl (95 %).
- Coleman & Glashow, PRD 59, 116008 (1999). Bell, "How to teach special relativity" (1976) (cited from memory). Desbrun et al., discrete exterior calculus (cited from memory).
- Repo: E59/r64, E80/r85, E60/r65, E61/r66, E70/r75; code from r64 (stealthy points).
