# E56: The law for where the substrate vanishes, and why no density-and-flow medium can carry gravitational waves (r61, agenda Q1, part 2)

*Date: 2026-12-13.*
- *This is a standalone entry, not merged into `LAB_NOTEBOOK.md`.*
- *It follows [E55](E55_can_a_fluid_make_gravity.md).*
- *Files:*
  - *[`r61_vanishing_law_and_gravitational_waves.py`](r61_vanishing_law_and_gravitational_waves.py)*
  - *[`results/r61_vanishing_law_and_gravitational_waves.txt`](results/r61_vanishing_law_and_gravitational_waves.txt)*
  - *[`figures/r61_vanishing_law_and_gravitational_waves_overview.png`](figures/r61_vanishing_law_and_gravitational_waves_overview.png)*
- *The script runs in about 7 s. It also re-runs r60 quietly, which gives identical outputs.*

## Question

E55 found the following:
- A conserved fluid cannot produce a mass's gravity.
- A Galilean fluid whose substance vanishes at a rate Γ reproduces Schwarzschild exactly. These solutions form a one-parameter family labelled by κ > 0.

Shivam chose, on 2026-12-13, to look for the law that fixes Γ. That is, "the dynamics of the fluid decide where it vanishes".

## Results

### P1. One still mass cannot pick the law (computed here)

Five simple local laws were tested on the exact family:
- Γ = ρ∇·v
- ρNK, the shrink rate of a volume carried by observers at rest in the slices
- ρK
- ρ∇·v / c_s
- ρ∇·v · c_s

None holds exactly for any κ. The best is Γ = ρ∇·v: it holds to 2–4 % for κ ≤ 1 and is exact only in the weak field.

The deeper point is that Bernoulli makes Γ/ρ = ∇·v − v·∇(v²/2)/c_s² an *identity* on every member of the family. Every κ is also an exact Schwarzschild solution. So a static, spherical mass cannot tell any two vanishing laws apart: any law that selects some κ passes. **The law can only be tested where the geometry is not spherical: moving masses and waves.**

### P2. No density-and-flow medium carries gravitational waves (computed here; the reason is standard)

To first order, the acoustic metric is
- h₀₀ = −(ω + 2γ)
- h₀ᵢ = −vᵢ
- hᵢⱼ = ω δᵢⱼ

ω, γ and v are general functions of space and time. This covers any equation of state, any vorticity and any Γ law.

For a wave travelling along z, the two polarisations that GR predicts, + = (E_xx − E_yy)/2 and × = E_xy, come out **identically zero**. The ansatz is rotation-covariant, so this holds for every direction. What remains is a breathing (scalar) mode, −ω̈/2, and vector modes (E_xz, E_yz).

A control GR wave, h_xx = −h_yy = A(t − z), gives a nonzero + polarisation, so the test can detect a real wave.

The general reason is that the transverse-traceless part of h_ij cannot be changed by any change of coordinates, and ωδ_ij has none. No vanishing law can add it.

### P3. A medium with one preferred direction (a uniaxial texture, like helium-3 A)

- Two polarisations exist, except for waves travelling along the texture axis, where there are none.
- The coupling grows with the angle between the wave and the axis.
- So gravitational waves would be strongly direction-dependent.

### P4. An elastic solid whose metric comes from its displacement field

- Out of 2000 random plane waves, longitudinal or shear, the largest transverse-traceless component was 4×10⁻¹⁵, which is zero to rounding.
- Strain that comes from a displacement field is "compatible" (Saint-Venant). It has no + or × curvature.
- A crystal can only be curved by *incompatible* strain, which means a density of defects (Kröner 1981; Kleinert's world crystal, E20).

### P5. Measurements

| Test | Result |
|---|---|
| LIGO–Virgo polarisation tests (ln Bayes factor, pure tensor over pure scalar / pure vector) | GW170814: 3.0 / 2.3. GW170817: 23.1 / 20.8. A reanalysis with the host galaxy fixed gives 44.5 / 21.1 (Takeda et al. 2021). ln B = 23 means odds of about 10¹⁰ to 1. |
| Hulse–Taylor pulsar | Orbital decay is 0.998 ± 0.002 of the tensor (quadrupole) prediction. |
| GW170817 | Wave speed equals light speed to within 10⁻¹⁵. |

## Verdict

| Claim | Verdict |
|---|---|
| A law for Γ can be found from one still mass | **No**. Every κ passes, so spherical symmetry cannot decide (P1). |
| Space as a fluid described by density and velocity (with any vanishing law) gives all of gravity | **Ruled out** by observed gravitational-wave polarisations and the binary pulsar (P2, P5). |
| Space as an elastic solid, with gravity from its displacements | **Ruled out** for waves (P4). Curvature needs defects. |
| Space with one preferred texture direction | **Strongly disfavoured** (P3). The size of the bound has not been computed. |

**What survives, and what the substrate must have.** Shivam's picture, that objects move as the medium's dynamics dictate, still holds for one still mass (E55). For waves and for moving masses, the medium needs a degree of freedom beyond density and flow:
- it must be an independent **symmetric tensor**, with two transverse polarisations moving at c;
- it cannot be built from displacements or from one direction.

Known candidates are:
- defect (incompatible-strain) densities in a world crystal (E20);
- a tetrad or metric-like order parameter, as in Volovik's helium-3 picture;
- the tensor-gauge construction of r12 (E17).

In fluid language, the substrate is not a simple fluid. It is closer to a fluid with a **tensor-valued internal state** (like a liquid crystal or a superfluid with an anisotropic order parameter), whose texture waves are the gravitational waves.

**[guess]** The natural next step is a "fluid + tensor texture" substrate. The flow carries the scalar part found in E55 (Schwarzschild). A symmetric-tensor texture carries the waves. That raises two questions:
- Does one consistent set of equations for both reproduce linearised GR, that is, Fierz–Pauli with the right coupling?
- Do the texture waves travel at exactly the flow's sound speed (the single-light-cone problem again, agenda Q8)?

## Status

- P1, P3 and P4: computed here.
- P2: computed here. The underlying fact, that a conformally flat spatial metric has no transverse-traceless part, is standard.
- P5: established measurements, cited.

## References

- Takeda et al., PRD 103, 064037 (2021), [arXiv:2010.14538](https://arxiv.org/abs/2010.14538), quoting LIGO–Virgo PRL 119, 141101 (2017) for GW170814, and the GW170817 polarisation tests.
- Weisberg & Huang, ApJ 829, 55 (2016).
- LIGO/Virgo/Fermi, ApJL 848, L13 (2017).
- Kröner, "Continuum theory of defects" (Les Houches 1980), cited from memory.
- Kleinert, *Multivalued Fields* (2008), cited from memory.
- Volovik, *The Universe in a Helium Droplet* (2003).
- Garat & Price, PRD 61, 124011 (2000): no conformally flat slicing of Kerr. Cited from memory and not used in the computation.
- Repo: E17 (r12), E20, E55 (r60).
