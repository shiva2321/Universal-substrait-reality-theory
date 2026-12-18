# E54 — Inside a star: the substrate's wave speed as the missing clock-rate field (r59)

*Date: 2026-12-13. Standalone entry, follow-up to [E53](E53_gravity_from_simple_setups.md). Not yet merged into `LAB_NOTEBOOK.md` (new files only).*
*Files: [`r59_wave_speed_inside_matter.py`](r59_wave_speed_inside_matter.py), [`results/r59_wave_speed_inside_matter.txt`](results/r59_wave_speed_inside_matter.txt), [`figures/r59_wave_speed_inside_matter_overview.png`](figures/r59_wave_speed_inside_matter_overview.png). The script runs in about 10 s.*

## Question

r58 found that a flow obeying `r v² = 2Gm(r)` pushes particles **outward**, at −2× Newton, inside a star held up by pressure. Something else is needed wherever matter resists the flow. Shivam chose to test the natural medium candidate: let the substrate's **local wave speed** vary. In the acoustic metric of a flowing medium, `ds² ∝ −c_s² dt² + (dx − v dt)²` (Unruh 1981; Visser 1998), the wave speed c_s plays the role of GR's lapse (clock rate) and the flow v plays the shift.

## Method

1. Take the exact GR interior of a uniform-density star (Schwarzschild 1916). Change the time coordinate so that space is flat, and read off c_s(r) and v(r).
2. Check both of GR's constraints, and its stationarity (lapse) equation, on that solution numerically.
3. Measure which terms source c_s.
4. Toggle whether pressure feeds the clock rate.
5. Evaluate real bodies.

All field equations are GR's, rewritten in medium variables. **Nothing is derived from the substrate yet.**

## Results

**P1. Two fields make the river exact inside matter too.**
- The rewritten metric is `c_s = e^Φ / √(1−2m/r)` and `v = c_s √(2m/r)`.
- The Mach number `u = v/c_s` obeys `r u² = 2Gm(r)` exactly. So r58's law was right all along, but for the Mach number, not the flow speed.
- **Outside matter, c_s = c exactly.** All exterior gravity (bending, precession) is in the flow.
- Inside matter c_s < c:

| 2GM/Rc² | c_s(0)/c | u(R) | p_c/ρ |
|---|---|---|---|
| 0.01 | 0.9925 | 0.100 | 0.0025 |
| 0.30 | 0.7550 | 0.548 | 0.108 |
| 0.60 | 0.4487 | 0.775 | 0.410 |
| 0.85 | 0.0809 | 0.922 | 3.78 |

- Both constraints hold numerically: the Hamiltonian constraint to ≤ 2×10⁻⁷ and the **momentum constraint to ≤ 3×10⁻⁷**. The momentum constraint failed identically in r58. Its left side is now `−(2v/r) c_s'/c_s²`, so the **gradient of the wave speed is exactly what balances the momentum of matter that refuses to fall with the flow**.
- In the Newtonian limit, the push on a particle carried by the flow is `∇(u²c²/2) − c²∇(c_s/c) = 2GMr/R³ − 3GMr/R³ = −GMr/R³`. That is Newton's interior pull, so r58's failure is repaired.

**P2. The law the wave speed obeys.** GR's stationarity equation, read as a medium law:

  `∇²c_s = c_s [ K_ijK^ij + 4πG(E + S)/c⁴ ] + v·∇K`

It is verified with the `+` sign; the `−` sign fails at the 30–75% level. Here K_ij is the flow's strain rate divided by c_s, E + S → ρ + 3p/c² for slow matter, and v·∇K is the advection of the flow's expansion rate.

Term sizes at r = R/2, in units of 4πGρc_s:

| 2GM/Rc² | mass | pressure (+ motion) | flow shear | advection | sum = ∇²c_s |
|---|---|---|---|---|---|
| 0.01 | 1 | 0.011 | 2.005 | 0.005 | 3.02 |
| 0.30 | 1 | 0.418 | 2.187 | 0.185 | 3.79 |
| 0.85 | 1 | 6.99 | 4.39 | 1.27 | 13.65 |

- In the weak field, the wave speed is sourced one part by mass and **two parts by the flow's own shear**.
- Outside matter, the shear and advection terms cancel exactly, which is why c_s = c there.
- For a uniform star in the Newtonian limit: `c_s/c − 1 = −(3/2)(GM/Rc²)(1 − r²/R²)`.

**P3. The pressure term creates the collapse limit.**
- **With pressure counted (GR):** the central pressure diverges and the **central wave speed reaches zero at 2GM/Rc² = 0.88889**, which is Buchdahl's 8/9.
- **If the clock rate ignored pressure:** there is no divergence below the horizon. At 0.99999, p_c/ρ is still 16.8.
- Medium reading: squeezing a star raises its pressure, which lowers the central wave speed, which deepens the well, which needs more pressure. At 8/9 no pressure wave can cross the centre, and nothing can hold the star up.
- This toy uses uniform density and gives only the compactness limit, not a maximum mass. Real neutron-star masses up to about 2.1 M☉ (PSR J0740+6620: 2.08 ± 0.07, Fonseca et al. 2021) are modelled with GR's pressure term.

**P4. Real bodies.**

| body | wave-speed dip at the centre |
|---|---|
| Earth (uniform) | 1.0×10⁻⁹ |
| Sun (n = 3 polytrope) | 9.4×10⁻⁶ |
| Sirius B (uniform) | 3.9×10⁻⁴ |
| 1.4 M☉, 12 km neutron star (exact uniform GR) | 29% below c |

Outside each body the dip is zero. This is **GR's time dilation inside matter, re-read**. It is not a new prediction. A test would appear only if the substrate's law differed from the equation above, for example the ρ-only variant or lattice anisotropy (E52).

## Interpretation and status

- The medium picture now has two fields, a flow and a local wave speed, and it reproduces GR exactly for static spherical stars, inside and out. **Computed here.**
- The open problem from r53 and E53 is now sharper. A substrate theory must explain why its wave speed obeys `∇²c_s = c_s[K² + 4πG(ρ + 3p)] + v·∇K`:
  - why pressure counts three times;
  - why the flow's own shear feeds the wave speed;
  - why the shear and advection terms cancel outside matter so exactly.

  A real superfluid's sound speed depends on its own density (c_s² = gn/m in a BEC), not on the density of *other* matter. That gap is **open**.
- Two items from E53 are still not addressed: two moving masses (the momentum part) and the seam.

## References

- Schwarzschild 1916 (interior).
- Buchdahl, *Phys. Rev.* 116, 1027 (1959).
- Tolman 1939; Oppenheimer & Volkoff 1939.
- Unruh, *PRL* 46, 1351 (1981).
- Visser, *CQG* 15, 1767 (1998).
- Hamilton & Lisle 2008.
- Misner, Thorne & Wheeler 1973 (3+1 sign conventions).
- Fonseca et al., *ApJL* 915, L12 (2021).
- Eddington 1926 (n = 3 standard model).
