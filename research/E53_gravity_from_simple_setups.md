# E53 — Gravity from the simplest setups in an empty medium (r58)

*Date: 2026-12-13. Standalone entry; not yet merged into `LAB_NOTEBOOK.md` (this thread was told to write new files only).*
*Files: [`r58_gravity_from_simple_setups.py`](r58_gravity_from_simple_setups.py), [`results/r58_gravity_from_simple_setups.txt`](results/r58_gravity_from_simple_setups.txt), [`figures/r58_gravity_from_simple_setups_overview.png`](figures/r58_gravity_from_simple_setups_overview.png). Runs in about 20 s (needs numpy, scipy, matplotlib, scikit-fmm).*

## Question (Shivam's words, shortened)

"Schwarzschild came up with the solution by imagining simple things in nothingness. We should take that route: add things, simulate, observe, calculate." And: "Nothing is static. Things move because something affected the surrounding substrate earlier (a supernova before the Sun, the galaxy's black hole), and then the Sun added its own effect."

## Method

The medium's field law is a **guess**: GR's Hamiltonian constraint written for a flow (river / Painlevé–Gullstrand form), `(1/r²) d(r v²)/dr = 8πGρ`, so `r v² = 2G m(r)`. It is taken from GR, not derived from the substrate. Four setups follow, each simulated and checked against an exact result or a measurement.

| Setup | What was done |
|---|---|
| S1 one mass | Push on a particle that drifts with the flow, `(v·∇)v`, compared with Newton inside and outside a uniform star. Then timelike geodesics in the flow's acoustic metric, with the perihelion advance compared with exact Schwarzschild. |
| S2 explosion | A star sheds a fraction f, either suddenly or slowly. A planet's orbit is integrated through it. |
| S3 two masses | Vector sum of two single-mass rivers versus the zero-energy Hamilton–Jacobi (eikonal) river of the pair, on a 1201² grid using fast marching. |
| S4 history | A binary where each body is pulled toward the other's **retarded** position, versus its extrapolated present position, versus an instantaneous pull. Scaled to PSR B1913+16. Then the galaxy → Sun → Earth chain in numbers. |

## Results

**S1. One mass: works outside matter, fails inside.**
- **Outside:** the flow gives Newton's 1/r² law exactly (the remaining 2.5×10⁻⁴ is finite-difference error). The particle's own mass never enters, so the universality of free fall comes for free.
- **Acoustic metric:** orbits match exact Schwarzschild perihelion advance to 1×10⁻⁶ at r = 8–200 r_s. Mercury comes out at 42.99″ per century (observed GR part: 42.98 ± 0.04). This is GR's own metric, so it is a consistency check, not a derivation.
- **Inside a star held up by pressure, the constraint-law flow pushes outward, at −2.0 × Newton.** (New observation.) A river with v²/2 = −Φ_Newton (a body falling from rest at infinity) is correct inside. The cause, worked by hand in 3+1 GR with flat slices and lapse 1: the momentum constraint vanishes identically for any radial river, so it allows only j = 0. Matter must fall *with* the flow, as in dust collapse (Oppenheimer–Snyder), where `r v² = 2Gm` is exact. A star that stands still needs a **second field, the lapse (the local clock rate)**. In medium language, wherever matter resists the flow the substrate needs a clock-rate field as well as a velocity. Schwarzschild's own second paper (1916) was exactly this interior problem.

**S2. Explosion: the field follows the matter, and the motion keeps the record.**
- Under the constraint law, the field outside a spherical shell is unchanged (Birkhoff's theorem). The news of the explosion travels with the ejecta, not as a wave.
- A mass cannot "appear from nothing": the momentum constraint ties dm/dt to the matter flux.
- Non-spherical changes do radiate at c (GW170817: |c_gw/c − 1| ≲ 10⁻¹⁵).
- The planet ends with the same final star mass (1 − f) in every case, but its orbit differs:

| f | sudden loss | slow loss (200 orbits) |
|---|---|---|
| 0.3 | a = 1.750, e = 0.4286 (theory e = f/(1−f), exact) | a = 1.4286, e ≈ 0 (adiabatic 1/(1−f)) |
| 0.6 | **unbound** (theory: f ≥ ½) | a = 2.500, e ≈ 0.007 |

The history is stored in the **motion of bodies**, not in the field. Real examples are binaries unbound by supernova mass loss (the Blaauw kick) and runaway OB stars.

**S3. Two masses: rivers do not add.**
- **Vector sum:** median force error 0.95, because |v₁+v₂|²/2 = −Φ + v₁·v₂, and the cross term is about the same size as |Φ| itself.
- **Eikonal river:** Newton to 0.2% (median) wherever it is smooth, because a curl-free flow has (v·∇)v = ∇(v²/2).
- **The seam:** the eikonal river has a seam on the segment between the masses. The flow arrives from above and below at ±2.06 and converges there (divergence +22 against 0.06 elsewhere), and the force error on the seam is 18×. A real fluid would pile up there, or the seam would have to be a sink sheet.
- So the medium's law is nonlinear in v. In full GR, two bodies have no flat river slicing at all: you need a curved spatial metric plus lapse and shift, or for spin a "twisting river" (Hamilton & Lisle 2008).

**S4. History as a delayed pull: excluded as stated; needs a momentum part.**
- **Retarded pull:** the orbit expands at an initial rate of 1.59, 0.88 and 0.47 ×10⁻² per unit time for v/c = 0.01, 0.005 and 0.0025. That scales as 1/c and matches the first-order estimate 4v²/(ca) to about 20%. At v/c = 0.01 the separation doubles in 12 orbits. This is Laplace's 1805 argument.
- **Extrapolated pull:** the first-order term cancels. The small leftover growth, about (v/c)³, is an artefact of this toy rule.
- **PSR B1913+16:**

| rule | dP/dt |
|---|---|
| retarded pull | **+1.4×10⁻²** (the orbit doubles in about 24 days) |
| GR quadrupole (Peters–Mathews) | −2.4036×10⁻¹² |
| observed | −2.398 ± 0.004 ×10⁻¹² |

The retarded rule has the wrong sign and is about 6×10⁹ too large. GR comes out at 1.002 of the observed value (eccentricity was ignored for the retarded rule). So changes do propagate at c, but the medium must carry the source's **momentum** (a gravitomagnetic, velocity-dependent part), so that the pull points at the present position.

**Nested flows, in numbers.**

| quantity | value |
|---|---|
| Sun's pull at the Earth | 5.9×10⁻³ m/s² |
| Sgr A*'s pull at the Sun | 8.7×10⁻¹⁵ m/s² (river speed 2.1 km/s) |
| whole Galaxy's pull at the Sun | 2.1×10⁻¹⁰ m/s² (24 000× the black hole's) |
| Galactic tide across 1 AU | 5×10⁻¹⁹ m/s² (8×10⁻¹⁷ of the Sun's pull) |
| distance where tide equals the Sun's pull | about 2×10⁵ AU (1.1 pc), the outer Oort cloud |

By the equivalence principle, the uniform part of an outer flow has no local effect, however fast it is. Only its gradient (the tide) and the initial conditions it left behind act on us. The pre-solar supernova survives as gas motion and as ²⁶Al/⁶⁰Fe in meteorites, not as a lingering field.

## Interpretation: which parts of the person's ideas survive

- **Survives:**
  - motion is a record of past disturbances (S2), as long as "record" means the motions of bodies and gas;
  - outer structures (the galaxy, the Oort-cloud scale) do drive inner motion, through tides;
  - changes propagate at c.
- **Fails as stated:**
  - a pull that comes "from where the source was" (S4);
  - single-mass flows simply adding up (S3);
  - one velocity field being enough inside matter (S1).
- **What the medium needs**, in addition to a flow velocity:
  1. a clock-rate field (the lapse; possibly the local wave speed of the substrate, since the acoustic metric has the sound speed as its lapse; Unruh 1981, Visser 1998);
  2. a momentum (vortical, gravitomagnetic) part;
  3. a nonlinear law for combining sources.

GR has all three, in its lapse, its shift, and the nonlinearity of its equations. **No field law for the flow has been derived from the substrate yet.** That is the open problem r53 found, now narrowed to these three pieces.

**Status:**
- S1 outside, S2 and S4: established physics, reproduced here.
- S1 inside and S3: computed here.
- The substrate field law: open.

## References

- Schwarzschild 1916 (exterior; interior).
- Painlevé 1921; Gullstrand 1922.
- Hamilton & Lisle, *Am. J. Phys.* 76, 519 (2008).
- Unruh, *PRL* 46, 1351 (1981).
- Visser, *CQG* 15, 1767 (1998).
- Birkhoff 1923.
- Oppenheimer & Snyder 1939.
- Laplace 1805.
- Carlip, *Phys. Lett. A* 267, 81 (2000).
- Peters & Mathews 1963.
- Weisberg & Huang, *ApJ* 829, 55 (2016).
- LIGO/Virgo/Fermi, *ApJL* 848, L13 (2017).
- Blaauw 1961.
- Heisler & Tremaine 1986.
- GRAVITY Collaboration 2022/2023.
- Eilers et al. 2019.
- Piffl et al. 2014.
