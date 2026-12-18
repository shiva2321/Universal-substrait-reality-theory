<a id="e174"></a>
## E174 — Does the quantum ring choose its own flux and spacing? (2026-12-13)

*Standalone entry; block E170–E179 / r175–r184. Continues E172 and E173.*

**Question.** E173 says the leptons need uneven folds and a particular flux. In a quantum medium the folds are not placed by hand: the fermions' own zero-point energy (the "Dirac sea") pushes on them. Does that energy choose the flux and the spacing, and does it choose the lepton pattern?

**Model and method (r179).** One fermion species, 6 same-sign sine-Gordon kinks on a circle, units M = 1.
- The scalar part has a kink repulsion of 32 m e^(−m g), which I verified from the exact static solution (pressure/(m² e^(−mg)) = 30.8, 31.95, 31.999 at g = 6, 10, 14).
- The fermion has the Jackiw–Rebbi mass μ(y) = M cos(φ/2) and a flux θ.
- The sea energy is −Σ s_i, with the singular values s_i of D = d/dy + μ.
- I solved D exactly in a Fourier basis, which avoids a lattice artefact I found (the lattice operator of E172 has a term linear in ∫μ, which spoils *energy* differences; E172's masses and sum rule used only singular values of a mean-subtracted profile and are not affected). The gap size is 10/M.
- The model has two numbers: m/M and the gap g.

**Results (computed here).**
- **A. The flux.** The sea prefers the flux with no light state: masses **(1, 1, 2)·t**. The flux with an electron-like light state, masses (0, 1, 1), is the energy **maximum** (by 4.9×10⁻⁵ M, which is 0.54 of the lightest mass). Every species in the ring has the same V(θ) shape, so adding bosons only flips min ↔ max. The vacuum flux is 0 or π and never generic.
- **B. Is the 3×3 tunnelling model of E172 right?** The sum of the three light masses, full solver vs the 3×3 model, for the three Z3 sectors, at displacements of 0.05–0.4/M: agreement to **0.4 %** at worst. The heavy states change by 10× more, but that part grows with the mode cut-off (log-divergent). It is the fermion loop's correction to the kink repulsion, which has the same exponential form and is absorbed into the coefficient of the repulsion.
- **C. Stability of the even ring.** The curvature of the sea energy in each Fourier sector of gap displacements is exactly −2/3 (m = 1, 5), −8/9 (m = 2, 4) and −5/3 (m = 3), in units of the tunnelling energy per (1/M)². The repulsion adds α ρ², with α = (32ρ/c₀) e^((1−ρ)g) and ρ = m/M. The hopping amplitude c₀ = 5.77, 2.83, 2.000, 1.65, 1.46, 1.27 at m/M = 0.5, 0.75, 1, 1.25, 1.5, 2 (full solver). So:
  - **The first mode to go unstable as attraction wins is m = 3, the alternation of gaps.** It dimerises the ring but keeps Z3 intact.
  - The Z3-breaking modes go unstable only later. At the electron's exponent g = 43.4/M the three thresholds are m/M = 1.057, 1.073 and 1.080. For m/M below 1.057 the ring is stable and exactly even.
  - A multiplicity of 45 fermion species shifts the window by about 0.09 but does not widen it.
- **D. Ground states.** A global search over gaps and flux at 42 parameter points (14 random starts each):
  - Fermion-dominated: either an exactly even ring (masses 1, 1, 2), a dimerised ring with Z3 intact (masses like 0.77, 0.77, 1) or a collapse of the folds.
  - Boson-dominated: an even ring with masses (0, 1, 1).
  - **0 of 42 points have a Z3-broken ground state, and none has a lepton-like hierarchy.**

**Interpretation, in plain English.**
- **Letting the medium decide does not help.** When the six folds are free to move and the flux is free, the quantum energy settles on the most symmetric pattern, in which the three masses are nearly equal. The pattern the leptons need (almost all the mass in one state) is never the lowest-energy one.
- **The window is narrow.** The folds only misbehave when the kink mass is within about 8 % of the fermion mass (m/M ≈ 1.06 at the electron's exponent). Below that the ring is rigid and even. Above it, the folds attract and collapse into pairs.
- **What is assumed.** One fermion species; the light-state sea energy (checked against the full solver); point-like kink repulsion (exact at this separation); the heavy-state correction treated as a renormalisation of the repulsion coefficient. Many species with different masses, or interactions between the three light states, are not covered.

**Status:** flux choice **computed here** (no-light-state flux, masses (1,1,2)); 3×3 model **checked (0.4 %)**; dimerisation before Z3 breaking **computed here** (exact fractions); lepton hierarchy from vacuum dynamics **ruled out in this model** (0 of 42 points).

**References** (from memory): Hosotani, PLB 126, 309 (1983) (flux as a dynamical variable); Jackiw & Rebbi, PRD 13, 3398 (1976); Su, Schrieffer & Heeger, PRL 42, 1698 (1979) (dimerisation); Manton & Sutcliffe, *Topological Solitons* (2004) (sine-Gordon kink force 32 m e^(−md)); Coleman & Weinberg, PRD 7, 1888 (1973).

**Files:** [`r179_ring_vacuum_dynamics.py`](r179_ring_vacuum_dynamics.py) (about 70 s), results [r179](results/r179_ring_vacuum_dynamics.txt), figure ![E174](figures/r179_ring_vacuum_dynamics_overview.png)
