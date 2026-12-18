# E68: Does the inner horizon destroy the bounce picture? (r73)

*Date: 2026-12-13. Standalone entry, not merged into `LAB_NOTEBOOK.md`. It follows [E67](E67_evaporating_whirlpool_with_a_floor.md) and answers agenda item Q9e. Item Q9d (why the volume term has the opposite sign) is already settled by [E150](E150_medium_flow_rule.md), which gives b = −a/5 from "no preferred now". Numbering: this thread uses E63–E69 and r68–r74.*

*Files:*
- *script: [`r73_inner_horizon_with_a_floor.py`](r73_inner_horizon_with_a_floor.py) (about 2 s; needs mpmath, numpy, scipy, matplotlib)*
- *results: [`results/r73_inner_horizon_with_a_floor.txt`](results/r73_inner_horizon_with_a_floor.txt)*
- *figure: [`figures/r73_inner_horizon_with_a_floor_overview.png`](figures/r73_inner_horizon_with_a_floor_overview.png)*

## Question

The bounce geometry of [E64](E64_bounce_of_a_maximum_density_medium.md) has two horizons: an outer one at about 2M and an inner one at about the bounce radius. Classical black holes with an inner horizon (Reissner–Nordström, Kerr) are known to be unstable there. Infalling radiation piles up at the inner horizon (blueshift), and the mass parameter grows without limit ("mass inflation", Poisson & Israel 1990). If the same happens to the floor geometry, the quiet core that E66 and E67 assumed is gone. Does the density floor stop it?

## Method

- **P1: linear blueshift.** Surface gravity κ₋ of the inner horizon of the E64 metric f = 1 − 2M/r + βM²/r⁴. A quantum of energy E falling in is blueshifted by e^(κ₋v). It reaches Mc² after N = ln(Mc²/E) e-folds, in time N/κ₋. Two reference quanta: a mean CMB photon (6.3×10⁻⁴ eV) and one Hubble-rate quantum (1.2×10⁻³³ eV).
- **P2: two crossing null shells (Ori's model).** An ingoing shell (energy d₁) and an outgoing shell (d₂) cross at radius r = r₋(1 + ε). The Dray–'t Hooft–Redmount relation f_A f_C = f_B f_D gives the metric function after the crossing, and from it the mass parameter m_C. ε → 0 means later and later advanced time. Run for Reissner–Nordström (the textbook case) and for the E64 floor geometry, in 300-digit arithmetic (the numbers get down to 10⁻¹⁵⁰).
- **P3: how long the inflation runs** before the floor stops it, for a solar-mass hole, Sgr A\* and a 10²³ kg hole, for several influx energies.

## Results

**P1. The inner horizon is unstable within about 10⁻⁵⁴ s for a solar-mass hole. Computed.**
- κ₋ = 1.9×10¹³ per Planck time at 1 M☉, so one e-fold takes 2.8×10⁻⁵⁷ s.
- A CMB photon needs 159 e-folds (4.4×10⁻⁵⁵ s) to reach Mc². A Hubble-rate quantum needs 228 e-folds (6.4×10⁻⁵⁵ s). The exponent is ln(Mc²/E), so it is 115 to 243 for every hole from 10¹¹ kg to Sgr A\* and every realistic quantum.
- Times: 2×10⁻⁵⁵ s (10 M☉), 3×10⁻⁵⁷ s (Sgr A\*), 1×10⁻⁵² s (10²³ kg), 9×10⁻⁴⁹ s (10¹¹ kg).
- Near the end of evaporation κ₋ → 0, because the two horizons merge (κ₋ ∝ √Δ, with Δ = M − M_min). To survive the age of the universe the hole would need κ₋ < 2.9×10⁻⁵⁹ per Planck time. That is Δ ~ 3×10⁻¹¹⁷ m_P, far below the quantum scale Δ\* = 0.0165 m_P of E67. So the inner horizon is unstable at every stage until the quantum step at the very end.

**P2. In the two-shell toy, the floor stops the mass inflation, but by running out of solutions, not by a smooth end. Computed in a toy model.**
- Test case: M = 10⁴ m_P, both shells 10⁻⁶ M.
- Reissner–Nordström: m_C/M grows like 1/ε, to 2.3×10¹⁸ at ε = 10⁻³⁰. This is mass inflation.
- Floor geometry: m_C/M stays at 1.000 down to ε ~ 10⁻⁸, drops slightly (0.9967 at ε = 10⁻¹⁰), and then **no real solution exists below ε_min = 1.33×10⁻¹²** (blueshift 7.5×10¹¹). There m_C/M = 0.5005.
- Reason, in one line: f_C = f_B f_D / f_A would need a compression rate u/r above c/√β, and the floor of E64 caps it there. At ε_min the rate reaches 100.0000 % of the cap (the figure's lower left panel).
- The other sign (an outgoing shell with negative energy) would need a density above ρ_c. The floor excludes it, so it is not an inflating branch.

**P3. The same few hundred e-folds happen, in the same ~10⁻⁵⁴ s. Computed in the toy.**

| Hole | Quantum | ε_min | e-folds | Time |
|---|---|---|---|---|
| 1 M☉ | CMB photon | 4×10⁻¹³⁹ | 319 | 8.9×10⁻⁵⁵ s |
| 1 M☉ | Hubble-rate quantum | 2×10⁻¹⁹⁸ | 456 | 1.3×10⁻⁵⁴ s |
| 1 M☉ | 10⁻⁶ M (huge quantum) | 1.3×10⁻¹² | 27 | 7.6×10⁻⁵⁶ s |
| Sgr A\* | CMB photon | 2×10⁻¹⁵² | 349 | 6.0×10⁻⁵⁷ s |
| 10²³ kg | CMB photon | 2×10⁻¹²⁴ | 285 | 2.2×10⁻⁵² s |

The e-fold count is about 2 ln(M/d), twice the linear estimate because two shells are involved.

## Verdict

| Claim | Status |
|---|---|
| The floor geometry has a nondegenerate inner horizon, and it is unstable to infalling quanta within ~10⁻⁵⁴ s (solar mass) | **computed** (P1); matches the general result for regular black holes (Carballo-Rubio et al. 2018, 2021) |
| The floor makes the inner horizon stable | **ruled out** (P3) |
| The floor cuts off the mass-inflation divergence in the two-shell toy | **computed in a toy** (P2); it is built into the metric form, because the E64 f cannot reach a rate above c/√β |
| What happens at ε_min (the core reorganises, a Planck-scale transition, something else) | **open** |
| The outside picture of E66 and E67 (horizon exists until M < M_min, delay ~M³, Hawking radiation) | **unchanged**: the instability acts inside the inner horizon, in a region that is hidden from us |
| The interior is quiet until the end | **ruled out**: it is rearranged within ~10⁻⁵⁴ s of formation |

What this means for Shivam's picture: the core of the whirlpool is not a calm "white hole waiting at the centre". It is a violently reorganised region, and the toy says the reorganisation stops at the Planck compression rate. Whether what remains can still emit a Planck-mass white-hole event at the end (E67) is not answered here. The outside observables do not depend on it.

## Caveats

- **Thin-shell toy.** Two infinitely thin null shells, spherical symmetry, no back-reaction beyond the junction, no pressure. Real infall is continuous and the full problem is a double-null numerical evolution, which has not been done.
- **The metric form is assumed in every region.** I used f(r; m) of E64 in regions A, B, C and D. The cap on the compression rate is a property of that form (u² ≤ r²/β at fixed r, reached at m = r³/β), so "bounded" is partly built in. What the toy really shows is that the junction has no solution beyond ε_min. It does not say what physics takes over there.
- **Sign pattern.** Both shells carry positive energy. Negative-energy outgoing flux is excluded by the density cap here, but quantum fields can produce it, which could matter near the quantum step.
- **Bonanno, Khosravi & Saueressig (2021) found a bounded mass function** for some regular black holes. Carballo-Rubio and co-authors dispute it. The result here is of the same type and has the same weakness: it depends on the assumed metric form.
- **Inner-extremal geometries (κ₋ = 0)** avoid the exponential growth (Carballo-Rubio et al. 2022). The E64 geometry has κ₋ > 0 until the final merger, so it is not one. Whether a different floor law gives a degenerate inner horizon is untested.
- Quantum gravity is expected to matter well before ε_min. Here ε_min is reached at a compression rate of one over the square root of β, which is the Planck scale by construction.

## What follows

1. A continuous-flux version (Ori's model with a thick shell, or a double-null evolution) with the floor, to see whether the solution continues through ε_min or ends there.
2. Ask whether a floor law with κ₋ = 0 exists. Candidates are the exterior forms with an extremal inner horizon, which would remove the instability instead of capping it.
3. Link to Q9c: does the rearranged core still hold a conserved mass M_min plus a bounded interior at the end of evaporation?

## References

- E. Poisson and W. Israel, "Internal structure of black holes", *Phys. Rev. D* 41, 1796 (1990).
- A. Ori, "Inner structure of a charged black hole: an exact mass-inflation solution", *Phys. Rev. Lett.* 67, 789 (1991).
- R. Carballo-Rubio, F. Di Filippo, S. Liberati, C. Pacilio, M. Visser, "On the viability of regular black holes", *JHEP* 07, 023 (2018).
- R. Carballo-Rubio et al., "Inner horizon instability and the unstable cores of regular black holes", arXiv:2101.05006 (2021).
- R. Carballo-Rubio et al., "Regular black holes without mass inflation instability", arXiv:2205.13556, *JHEP* 09, 118 (2022).
- A. Bonanno, A.-P. Khosravi, F. Saueressig, "Regular black holes with stable cores", arXiv:2010.04226 (2021). Disputed by the previous group.
- S. A. Hayward, "Formation and evaporation of nonsingular black holes", *Phys. Rev. Lett.* 96, 031103 (2006).
- E64 (floor geometry), E66 (delay), E67 (evaporation), E150 (negative volume term from "no preferred now").
