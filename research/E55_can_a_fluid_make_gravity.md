# E55: Can the substrate's own fluid equations produce the gravity of a mass? (r60, agenda Q1)

*Date: 2026-12-13. This is a standalone entry and has not been merged into `LAB_NOTEBOOK.md` (this thread writes new files only). It follows [E53](E53_gravity_from_simple_setups.md), [E54](E54_wave_speed_inside_matter.md) and [the agenda](RESEARCH_AGENDA_v1.md).*

*Files:*
- *script: [`r60_can_a_fluid_make_gravity.py`](r60_can_a_fluid_make_gravity.py)*
- *results: [`results/r60_can_a_fluid_make_gravity.txt`](results/r60_can_a_fluid_make_gravity.txt)*
- *figure: [`figures/r60_can_a_fluid_make_gravity_overview.png`](figures/r60_can_a_fluid_make_gravity_overview.png)*

*The script runs in about 6 s and needs sympy, numpy, scipy and matplotlib.*

## Question

This is agenda Q1. Shivam's framing:

> "The dynamics of gravity are the dynamics of the fluid. Gravity is the outcome that objects experience from those dynamics. Space itself is like a fluid."

E53 and E54 showed that a flow v and a local wave speed c_s *can* reproduce Schwarzschild's geometry, inside and outside a star. However, both profiles were copied from GR. This entry tests something harder.

**Setup.** The medium obeys only its own equations:
- continuity: `∂ρ/∂t + ∇·(ρv) = −Γ`, where Γ = 0 means the substrate is conserved;
- Bernoulli: `v²/2 + h(ρ) = const`, with any equation of state P(ρ) and no external force.

**Assumption.** Everything that moves in the medium feels the acoustic metric of that flow (Unruh 1981; Visser 1998).

**The question.** Is that acoustic metric the geometry of a mass?

## Method

- **Exact symbolic algebra (sympy).** Write down the Ricci tensor of a general stationary, spherically symmetric acoustic metric. Impose the fluid's equations and demand vacuum (Ricci = 0). By Birkhoff's theorem, vacuum means Schwarzschild.
- **If substrate is allowed to vanish.** Build exact Schwarzschild with a general time slicing whose space slices are conformally flat (the form the acoustic metric demands). Impose Bernoulli and solve the resulting ODE numerically.

## Results

**P1. A conserved substrate cannot do it. Exact result, computed here.**
- The three vacuum equations for the one unknown, the density profile ρ(r), are mutually consistent only for:
  - a uniform density, which gives flat space;
  - ρ ∝ r⁻², which has zero sound speed and is degenerate.
- The elimination (a resultant) leaves a polynomial whose roots fail the other two equations.
- **So no conserved, barotropic, irrotational, force-free steady medium has the acoustic geometry of a mass, whatever its equation of state.** A static medium fails too, because Bernoulli makes it uniform.
- The river form that E53 used needs an *external* force of −GM/r² on the medium, which means gravity has been put in by hand.
- Visser (1998) states the special case: an acoustic metric "identical to the Schwarzschild metric" is impossible, and only a conformally related one can be reached. Here the result holds for any slicing and any equation of state.

**P2. A Lorentz-invariant medium whose sound speed is c cannot do it either. This is established; the reading is computed here.**
- The relativistic acoustic metric is `G ∝ η + (1 − c_s²) u u` (Moncrief 1980; Bilić 1999).
- With c_s = c it equals the background metric for **any** flow, so the sound cones cannot tilt.
- E54 found c_s = c outside matter. The substrate must therefore be **Galilean underneath, with a rest frame**, and c is an emergent sound speed (Volovik's picture). That rest frame must stay hidden from experiments, which feeds agenda Q2.

**P3. If substrate is allowed to vanish, exact Schwarzschild works. Computed here.**
- Bernoulli becomes one first-order ODE: `dF/dR = [M(2F^{5/2} − 3F²) − R(F^{5/2} − F²)]/R²`, where F is the slice's radial metric. Its solutions form a **one-parameter family**, labelled by a dimensionless constant κ.
- Far from the mass:
  - `v² = √(κM)/(2√r)`;
  - `ρ − 1 = −¼√(κM/r)`.
- Because κ is dimensionless, **one value of κ gives the same equation of state for every mass**, so the medium has one universal law.
- Only κ > 0 is allowed. At κ = 0 the density goes above its far value and comes back down, which would need a double-valued P(ρ).
- In every member, the acoustic horizon (where the flow speed equals the local sound speed) lies exactly at r = 2GM/c².

**The price: the substrate must vanish everywhere, not at the mass.**
- The inflow through a sphere grows outward, roughly as r^{7/4}.
- In weak fields the required loss rate is `Γ = ρ ∇·v` to better than 0.3 %. In other words, the substrate disappears just as fast as the converging flow would squeeze it, so its density stays nearly uniform.
- This is not an exact law. Near the horizon it is off by 3–25 % (κ = 0.01–100), and as an exact law it would force ρ = const, which P1 excludes.

**The flow is not the escape-speed river.** Far away v ∝ r^{−1/4}, faster than Painlevé–Gullstrand; close in it is slower. The gravity is shared between the flow, the sound speed and the density.

**P4. Numbers (far-field formulas, × κ^{1/4}).**

| Place | Substrate flow | Fraction of substrate lost per second |
|---|---|---|
| Earth's surface | 1100 km/s | 0.30 |
| Sun's surface | 8100 km/s | 0.020 |
| Earth's orbit, Sun's flow | 2100 km/s | 2.5×10⁻⁵ |
| *For comparison: cosmic expansion, 3H* | | *6.6×10⁻¹⁸* |

Matter that feels only the acoustic metric cannot see any of these flows, because the geometry is exactly Schwarzschild. They become observable only if something couples to the substrate's own rest frame.

## Interpretation

| Claim | Verdict |
|---|---|
| Space is a conserved fluid, and its flow, obeying its own equations, makes gravity | **Ruled out** (P1, exact) |
| The medium is relativistic underneath with sound speed c | **Ruled out** as a source of gravity (P2) |
| A Galilean medium whose stuff is destroyed (or created) throughout space | **Survives**: exact Schwarzschild outside the mass, horizon in the right place, one universal equation of state (P3) |
| The substrate's own fluid dynamics decide where it vanishes | **Open**. The loss rate Γ(x) is now the unknown. A law for Γ is the gravitational field equation in disguise. Weak field: Γ ≈ ρ∇·v. |

**For Shivam's framing.** Half of it holds:
- Once the medium's flow, density and sound speed are set, everything that moves in it behaves exactly as GR says. Orbits, light bending and the horizon all come from the fluid's own Bernoulli dynamics. That part is "gravity as the outcome of fluid dynamics".
- What the fluid's own equations cannot do is decide *how a mass disturbs the medium*. An ordinary conserved fluid gives the wrong answer. The medium must lose (or gain) substance at every point, at a rate tied to how strongly its flow converges there.

**This moves the open problem of r53 and E53 to a sharper place.** Which microscopic process destroys substrate at the rate Γ ≈ ρ∇·v, everywhere around a mass?

**[guess]** It could be the same process that makes space in cosmology (Hubble flow, ∇·v = 3H), run in reverse around masses. That would tie local gravity to cosmic expansion. It has not been tested.

## Not done here (next on the ladder)

- **Interior.** Rung 3 (a star in this medium) needs to know how matter enters the medium's equations. It is blocked on the Γ law.
- **Two masses (Q3).** The fluid equations are nonlinear and Γ is free, so whether two-body GR comes out is open.
- **The relativistic stiff case.** Only c_s → c was checked. A relativistic medium with c_s slightly below c tilts cones by a factor ∝ (1 − c_s²); not computed.

## Status

- P1 and P3: computed here (exact algebra and numerics).
- P2: established (Bilić 1999); its consequence for USRT is computed here.
- The Γ law: open.

## References

- Unruh, PRL 46, 1351 (1981).
- Visser, "Acoustic black holes: horizons, ergospheres and Hawking radiation", CQG 15, 1767 (1998), [gr-qc/9712010](https://arxiv.org/abs/gr-qc/9712010). The quote is from its introduction.
- Moncrief, ApJ 235, 1038 (1980), cited from memory.
- Bilić, "Relativistic acoustic geometry", CQG 16, 3953 (1999), [gr-qc/9908002](https://arxiv.org/abs/gr-qc/9908002), cited from memory.
- Barceló, Liberati & Visser, "Analogue Gravity", Living Rev. Rel. (2005/2011), [gr-qc/0505065](https://arxiv.org/abs/gr-qc/0505065).
- Volovik, *The Universe in a Helium Droplet* (2003).
- Birkhoff 1923.
- Painlevé 1921; Gullstrand 1922.
- Repo: E53 (r58), E54 (r59), E49 (r53), agenda Q1/Q2.
