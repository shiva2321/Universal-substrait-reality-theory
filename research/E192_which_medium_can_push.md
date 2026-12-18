<a id="e192"></a>
## E192 — Which kind of medium can supply the pressure? A fluid cannot, a vacuum-like state can (2026-12-14)

*Standalone entry; block E190–E199 / r195–r204. Script `r197`.*

**Question (Shivam).** "The pressure applied from the medium on them." The medium could press in two quite different ways. It could be a *fluid at rest* pressing on an empty cavity from outside (like water on a bubble). Or it could have two *states* (phases) of different energy density, so that making a region of the higher state costs energy per volume, B, which is the pressure on whatever sits inside (like the false-vacuum bag of E190). Does it matter which? It does, once the object moves or falls.

**Method (r197).**
- **A.** Added mass of a sphere in an ideal fluid. Laplace's equation for the velocity potential is solved numerically on an axisymmetric finite-volume grid (outer boundary φ = 0 at 150 radii), and the kinetic energy gives the added mass.
- **B.** Energy bookkeeping. Object energy relative to the background: M = E_w + (ρ_in − ρ_out)V. Pressure balance: P_out − P_in = E_w/(3V) for a massless trapped gas.
- **C.** The equivalence principle (MICROSCOPE) as a bound on how much a fluid medium may contribute.

**Added mathematics.**
1. A cavity of volume V in a fluid of enthalpy density w = ρ + P (ρ for a slow, non-relativistic fluid) at rest, moved slowly: inertia = m_c + ½wV, where m_c is the mass of what is inside. Weight in a gravitational field with the fluid in hydrostatic equilibrium = (m_c − wV)g (buoyancy). An empty bubble (m_c = 0) therefore rises with acceleration 2g, the textbook result.
2. Write the object's excess energy as M = m_c − wV. Then weight = M and inertia = M + (3/2)wV, so m_g/m_i = 1/(1 + 1.5κ) with κ = wV/M.
3. Vacuum-like medium: T^μν ∝ g^μν, so w = ρ + P = 0 and κ = 0. There is no preferred frame, so no added mass and no buoyancy.

**Results (computed here, r197).**

*A. Added mass.* The numerical potential flow gives M_added/(ρV) = 0.5022, 0.5005 and 0.5002 on grids of 80×60, 160×120 and 240×180 (exact: ½, Lamb).

*B. Fluid against vacuum-like* (fluid outside, empty inside: E_w = 3PV, M = (3P − ρ)V, so ρ < 3P is needed for a positive mass):
| medium outside | κ = wV/M | weight / inertia |
|---|---|---|
| vacuum-like (ρ + P = 0), E190 | **0** | **1** (Tolman mass / E = 1.0003 in E190) |
| fluid, ρ ≪ P (the minimum) | 1/3 | 0.667 |
| fluid, ρ = P/2 | 0.60 | 0.526 |
| fluid, ρ = P (stiff) | 1.00 | 0.400 |
| fluid, ρ = 2P | 3.00 | 0.182 |
| fluid, ρ → 3P | → ∞ | → 0 (the object's mass goes to zero: a buoyant void) |

- **For any fluid, inertia exceeds weight by at least 50 %.** A cavity pressed on by a fluid at rest cannot have inertia = E/c² and weight = E/c² at the same time. A vacuum-like medium can.

*C. Equivalence principle.*
- A *universal* κ (the same for all bags in one medium) would only rescale G, since V/M = 1/(4B) for every bag. What is measured is composition dependence: energy that is not held in bags of this medium (nuclear binding energy, electron-sector energy, field energy) has κ = 0.
- The two test masses differ in that fraction by Δf ≈ 10⁻³ (binding energy 8.7 against 7.9 MeV per nucleon, over 931 MeV). MICROSCOPE measured η(Ti, Pt) = (−1.5 ± 2.3 stat ± 1.5 syst)×10⁻¹⁵ (Touboul et al. 2022). So κ ≲ 3×10⁻¹² (2σ statistical) for Δf = 10⁻³, or 3×10⁻¹¹ for Δf = 10⁻⁴.
- **The fluid reading fails by about 12 orders of magnitude.** Equivalently, the enthalpy density of the pressing medium must satisfy |ρ + P| < about 10⁻¹² B: its stress tensor must be proportional to the metric to 12 digits, which is to say Lorentz invariant. *This is a scaling estimate. It assumes the binding energy lives outside the bags, and was not simulated.*

**Interpretation, in plain English.**
- **Shivam's idea survives, in one specific form.** The medium does not press like water on a bubble. It has states of different energy density, and the price of making a region of the higher state is what holds the trapped waves in. That kind of pressure is a property of the vacuum itself, it has no rest frame, and it gives the right inertia and the right weight.
- **Why the bubble-in-water picture fails.** A bubble in water is heavier to push than it weighs, because it drags water with it, and it floats because the water it displaces weighs more than it does. A medium that actually behaves like that would show up as a violation of the equivalence principle by a huge margin, in torsion balances and in the MICROSCOPE satellite.
- **For the two candidates.** Version B (points random in spacetime, no preferred frame) matches a vacuum-like pressure naturally. Version A (a substrate with a rest frame) would have to be tuned so that its enthalpy density is below 10⁻¹² of B, or keep a second, Lorentz-invariant sector for the pressure. In that second case the matter would not be made of the substrate's own waves, which is the E80 problem again. So this adds a little to the case against A. It does not decide it.
- **What was not tested.** The cut-off noise of version B acts on the bag too (the heating of E82). Whether a bag survives it is open.

**Status:** added mass **computed here** (agrees with the textbook to 4×10⁻⁴); inertia ≠ weight for a fluid **proved (textbook hydrodynamics) plus a numerical check of the added mass**; equivalence-principle bound **scaling estimate, assumes binding energy is outside the bags**; version A/B consequence **partial** (a hint, not a verdict).

**References** (from memory unless linked): Lamb, *Hydrodynamics* (1932) (added mass); Landau & Lifshitz, *Fluid Mechanics*; Touboul et al., PRL 129, 121102 (2022), "MICROSCOPE mission: final results of the test of the equivalence principle" ([abstract](https://ui.adsabs.harvard.edu/abs/2022PhRvL.129l1102T)); Tolman, *Relativity, Thermodynamics and Cosmology* (1934).

**Files:** [`r197_which_medium_can_push.py`](r197_which_medium_can_push.py) (about 30 s), results [r197](results/r197_which_medium_can_push.txt), figure ![E192](figures/r197_which_medium_can_push_overview.png)
