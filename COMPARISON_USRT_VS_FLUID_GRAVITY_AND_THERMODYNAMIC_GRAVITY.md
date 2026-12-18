# USRT beside fluid/gravity duality, the membrane paradigm, Verlinde and Padmanabhan

*Comparison note, 2026-12-13. A new file, so no existing file was changed. Status labels follow the lab notebook's convention: **established** (in the literature), **derived here** (short calculation in this note, worth re-checking in a script), **open**, **ruled out**.*

## 1. Why this comparison

The lab notebook leaves USRT's "gravity as a flow of the medium" programme with two open problems:

1. **What drives the flow.** The escape-speed ("river", Painlevé–Gullstrand) flow v = √(2GM/r) reproduces the full Schwarzschild light bending to 6×10⁻⁶ (E45, r34). The medium's own equations do not produce it, though. A source-free steady flow chokes at a sonic throat and falls as 1/r² outside it. Keeping the river flowing needs a sink in every volume element (the drain grows as R^(3/2)) and a body force on the medium at least as strong as gravity, which makes the argument circular (E49, r53). The geometric half of Jacobson's argument works exactly *if the flow is imposed*, so "the missing piece is a field equation for the flow".
2. **Range: 1/r² rather than screened.** A density dip in the medium is screened as e^(−1.41 r) (audit a04, r01). The superfluid's own gapless sound is a Goldstone mode that couples through gradients and gives no static 1/r pull (r09). Long-range gravity needs a protected gapless mode (E13, E17; E9 open problem 1).

Four bodies of established work also link fluids or thermodynamics to gravity. Each is set beside USRT below, with what it supports, what it contradicts and what it could repair. Section 6 draws a conclusion that ties the two open problems together.

---

## 2. The fluid/gravity correspondence (Bhattacharyya, Hubeny, Minwalla, Rangamani 2008)

**What it says (established).** Take Einstein's equations with a negative cosmological constant in d+1 dimensions, and consider black-brane solutions whose temperature and boost velocity vary slowly in space and time. Order by order in a derivative expansion, Einstein's equations become *exactly* the relativistic Navier–Stokes equations of a conformal fluid living on the d-dimensional boundary. The transport coefficients are computed, not fitted. For d = 4 the shear viscosity is η/s = 1/4π (in units ħ = k_B = 1), the Policastro–Son–Starinets / Kovtun–Son–Starinets value. Second-order coefficients come out as well. Bredberg, Keeler, Lysov and Strominger (2011) found a flat-space version with no AdS. Near a Rindler horizon, with a cutoff surface just outside it, the (p+2)-dimensional vacuum Einstein equations reduce to the *incompressible* Navier–Stokes equations in p+1 dimensions.

**Supports USRT:**
- A precise, computable sense exists in which the dynamics of spacetime *is* fluid dynamics. Nothing in it is a loose analogy. "Gravity and fluids are one thing at some level" is a defensible statement, provided it is made in this specific sense.
- The Rindler version needs only a horizon, not string theory or AdS. That is the closest match to USRT's "the medium near a horizon behaves like a fluid" (E45 analogue horizons, E48/E49 Jacobson tests).

**Contradicts USRT's literal picture:**
- **The fluid is not the 3D medium in which gravity acts.** It lives on a boundary or cutoff surface, one dimension *lower* than the gravitating spacetime. It describes the slow dynamics of a horizon, not the space between two masses. The duality never produces a Newtonian 1/r² pull between two lumps from a fluid flow.
- **The map runs from gravity to the fluid.** Einstein's equations are assumed, and Navier–Stokes is derived. So it cannot supply USRT's missing field equation for the flow. It *is* that field equation, rewritten for one sector.
- **The fluid is dissipative** (η > 0, entropy production). The river flow of r34 is ideal and steady. These are different objects.

**What it could repair:**
- **A sharp numerical test for any "space is a fluid" model.** If the medium's horizons are to behave like gravitational ones, their effective fluid must have η/s = 1/4π. Superfluid helium sits roughly an order of magnitude above that, and unitary Fermi gases and the quark–gluon plasma a few times above it (Schäfer & Teaney 2009). A USRT medium could be checked against this number. Its stage-1 equations (Gross–Pitaevskii, r33) are a starting point: compute η/s of the normal component near an analogue horizon. *(Open; not computed.)*
- **A holographic loophole for range.** In AdS/CFT the long-range graviton lives in the bulk while the fluid lives on the boundary. This is one of the three loopholes E9 lists for Weinberg–Witten ("spacetime emerges from entanglement/holography"). USRT would have to accept an extra emergent dimension, which r36 (hyper-dimensional medium) already flirts with.

---

## 3. The membrane paradigm (Damour 1978–79; Thorne, Price & Macdonald 1986; Parikh & Wilczek 1998)

**What it says (established).** To an observer who stays outside a black hole, the horizon can be replaced by a fictitious two-dimensional membrane on a "stretched horizon". The membrane has ordinary material properties: a surface resistivity of 377 Ω (the impedance of free space), a surface shear viscosity η = 1/16πG and a *negative* bulk viscosity ζ = −1/16πG. It obeys a Navier–Stokes-like equation (Damour's equation) and Ohm's law. Parikh and Wilczek derived all of this from an action, by splitting the Einstein–Hilbert action at the stretched horizon. With the Bekenstein–Hawking entropy density s = 1/4G, the shear value gives η/s = 1/4π, the same number as in Section 2. That match was one of the clues that led to the fluid/gravity correspondence.

**Supports USRT:**
- Horizons really do carry fluid-like dissipative properties, and the numbers are fixed by GR alone. USRT's acoustic-horizon work (κ = c/2r_h and T = ħκ/2πk_B in r53) is the analogue-gravity half of the same story.

**Contradicts USRT:**
- **The membrane is fictitious and has no flow through space.** It is an accounting device for boundary conditions at the horizon, valid only for an outside observer. No substance drains into the hole. That directly undercuts the reading of r53 that a sink must remove 10⁹⁰ times the Sun's mass per second. In GR nothing is drained.
- **The negative bulk viscosity** means the membrane is not a normal stable fluid (it is teleological: its evolution depends on future boundary conditions). A literal physical medium with ζ < 0 would be unstable. Any USRT medium that claims to *be* the membrane would inherit that problem.

**What it could repair:**
- **The drain problem disappears if the river is read as a frame and not as a substance.** The river model is explicit about this (Hamilton & Lisle 2008). The "river velocity" is the velocity of freely falling observers relative to a flat spatial slicing. It is a property of the geometry, not a flux of matter. On this reading USRT's r53 calculation shows that **a material medium cannot be the river**, not that gravity needs a sink everywhere. That is a clear and useful negative result. *(Re-interpretation; the numbers in r53 stand.)*

---

## 4. Verlinde's entropic gravity (2010, 2016)

**What it says (established as a proposal, contested).** Verlinde (2010) derives Newton's law from thermodynamics on holographic screens:
- a screen of area A holds N = Ac³/(Għ) bits;
- its energy is shared by equipartition, E = ½ N k_B T, and E = Mc²;
- a test mass approaching the screen by Δx changes its entropy by ΔS = 2πk_B mcΔx/ħ;
- the entropic force F = TΔS/Δx is then F = GMm/R².

**The 1/r² comes from the screen's area A = 4πR²**, which is Gauss's law in thermodynamic dress. Verlinde (2016) added a volume-law "elastic" entanglement contribution that is meant to explain galaxy dynamics without dark matter, with an acceleration scale a₀ ~ cH₀.

**Supports USRT:**
- Gravity can be a *statistical* force of an underlying medium with microscopic degrees of freedom. That is USRT's core intuition, with the medium's degrees counted on surfaces.
- It ties directly to the repo's own results: the area-law entanglement of the lattice vacuum (r14, G within 17 % of the Sakharov value) and the Clausius half of Jacobson verified on a lattice (r47). Verlinde's screens are what those area laws would count.

**Contradicts or warns:**
- **No flow is involved.** The force comes from an entropy gradient, not from a velocity field of the medium. Adopting Verlinde means dropping the river as the *cause* of gravity.
- **The derivation assumes what it needs.** The bit density c³/Għ and the holographic principle are inputs, so G is not predicted. Critics argued that a purely entropic force would decohere neutron interference in Earth's field (Kobakhidze 2011; disputed), and that conservative forces need special temperature assumptions (Visser 2011).
- **The 2016 version has mixed observational support.** It was broadly consistent with stacked galaxy–galaxy lensing in KiDS (Brouwer et al. 2017), but in tension with the radial acceleration relation of rotation curves (Lelli, McGaugh & Schombert 2017). Later KiDS-1000 lensing also gave mixed results (Brouwer et al. 2021).

**What it could repair:**
- **The driver of gravity becomes an entropy gradient rather than a sink.** That removes both the drain and the circular body force of r53. The price: USRT would need an explicit count of the medium's surface degrees of freedom that gives N = A/ℓ_P² *and* a temperature that equals the Unruh temperature. r14 and r47 are halfway there. A concrete test: on the r14 lattice, displace a lump near a surface and check whether ΔS = 2πk_B mcΔx/ħ (Verlinde's key step) holds. *(Open; not computed.)*

---

## 5. Padmanabhan's thermodynamic gravity (2004–2012)

**What it says (established as a programme).** Padmanabhan treats gravity as the thermodynamic limit of "atoms of spacetime":
- **Einstein's equations as a first law.** For static horizons the field equations take the form TdS − dE = PdV.
- **Equipartition.** In any static spacetime the energy inside a surface equals ½N_sur k_B T, with N_sur = A/ℓ_P² surface degrees of freedom. This gives spacetime an "Avogadro number".
- **Field equations from an entropy functional** maximised over all null surfaces, with no metric varied (2004–2010 review).
- **Cosmic expansion as a departure from holographic equipartition**: dV/dt = ℓ_P²(N_sur − N_bulk) reproduces the Friedmann equation (2012).
- **Gravity as the elasticity of spacetime** (2004).

**Supports USRT:**
- This is the most medium-friendly of the four. Spacetime has a temperature, a microscopic count of degrees of freedom and an elasticity, much as a solid or a fluid does. USRT's "space is a medium" fits naturally.
- **Expansion driven by a degree-of-freedom imbalance** speaks directly to the repo's "what drives the stretching" question (r39). In Padmanabhan's picture space grows because the surface and bulk counts are not equal. No force on a substance is needed.

**Contradicts USRT:**
- The atoms of spacetime are *counted*, not *modelled*. No velocity field, no density and no sound speed appear. Padmanabhan's results are statements about horizons and null surfaces, not about a superfluid's hydrodynamics. A USRT medium has to *derive* N_sur = A/ℓ_P² and the equipartition law; the programme cannot hand them over.
- The formulation is about horizons and their entropy, so it is silent on what happens between two ordinary masses far from any horizon. That is where USRT's 1/r² problem lives.

**What it could repair:**
- **Replace "flow driven by a sink" with "equilibrium of surface and bulk degrees".** Static gravity is the state in which equipartition holds, and expansion is the approach to it. A concrete test for the medium: does a Gross–Pitaevskii or lattice medium relax towards ½N_sur k_BT on closed surfaces? *(Open; not computed.)*

---

## 6. A thread through all four: the missing field equation is a constraint, and it fixes the range

**Derived here (short calculation; should be checked in an rNN script).** Write a spherical spacetime in river (flat-slice) form, ds² = −α²dt² + (dr + β dt)² + r²dΩ², and set v = β/α. The flat 3-slice has zero intrinsic curvature, and the extrinsic curvature has K^r_r = β′/α and K^θ_θ = K^φ_φ = β/(αr). The Hamiltonian constraint of GR, ³R + K² − K_ijK^ij = 16πGρ, then reduces to

  **(1/r²) d(r v²)/dr = 8πG ρ, so v² = 2G m(r)/r, with m(r) = ∫₀ʳ 4πr′²ρ dr′.**

(Step: K² − K_ijK^ij = 2(rβ²)′/r² for α = 1.) Three consequences for USRT:

1. **This is the "field equation for the flow" that r53 found missing.** It is not a dynamical equation for a substance with sinks and body forces. It is an *instantaneous elliptic constraint* (Gauss's law) on v², sourced by the local energy density. The river is fixed by where the mass is, the way an electric field is fixed by Gauss's law. Nothing has to be pumped.
2. **The source is linear in v², not v.** That matches r34 exactly: the light bending scaled as ε² when the flow was scaled by ε, and flows linear in the source (v ∝ GM/r) failed. The medium variable that obeys Poisson is v²/2 = −Φ.
3. **The two open problems are one problem.** In a superfluid, Bernoulli's law gives v²/2 + h = const (h is the enthalpy). A Poisson equation for v² is therefore a Poisson equation for an enthalpy, or density, dip. The audit showed that a density dip of the medium is *screened* (e^(−1.41 r)). Unscreened 1/r for v² needs the same protected gapless mode that problem 2 needs. **What drives the flow and why it reaches 1/r² have the same answer:** the medium needs a Gauss-law *constraint*, not a dynamical, screened response.

**Where the repo already has such a constraint.** r09 (E13) showed exact Coulomb 1/r between two Gauss-law defects of an emergent lattice gauge field, the same in every direction to 0.4 %. A constraint gives long range for free, without fine-tuning. The repair this comparison points to is to make the river's v² (GR's shift vector) a constrained variable of the substrate, the way the electric field is in r09, rather than the velocity of a material fluid. That is the structure GR has: the Hamiltonian and momentum constraints. It is also how Jacobson, Verlinde and Padmanabhan get Gauss's law: from area counting on closed surfaces.

**Caveats.** Flat-slice (river) coordinates exist for Schwarzschild and Kerr (Doran 2000) but not for a generic spacetime, so this is a spherical, static-sector result. The constraint is quadratic in v, whereas the gauge-field Gauss law is linear in E, so r09 is a template, not a solution. And gravity's constraint algebra (the "hypersurface deformation algebra") is what Weinberg–Witten-style obstacles bite on, which E9 already ranks as the top open problem. *(Open.)*

---

## 7. Summary table

| Framework | Supports USRT | Contradicts USRT | Could repair |
|---|---|---|---|
| Fluid/gravity (BHMR 2008; Bredberg et al. 2011) | Exact sense in which spacetime dynamics is fluid dynamics | The fluid lives one dimension lower, on a horizon or boundary; it assumes Einstein's equations; no 1/r² from a flow | η/s = 1/4π as a test of the medium; a holographic loophole for range |
| Membrane paradigm (Damour; Thorne–Price–Macdonald; Parikh–Wilczek) | Horizons have fluid properties fixed by GR | The membrane is fictitious; nothing drains; ζ < 0 is unstable for a real fluid | Read the river as a frame, not a substance; r53's drain becomes a no-go for a material river |
| Verlinde (2010, 2016) | Gravity as a statistical force of microscopic degrees; ties to r14 and r47 | No flow; G and holography are inputs; mixed data for the 2016 version | Entropy gradient as the driver; test ΔS = 2πk_B mcΔx/ħ on the r14 lattice |
| Padmanabhan (2004–2012) | Spacetime has a temperature, an Avogadro number and an elasticity | The degrees are counted, not modelled; silent far from horizons | Equipartition as the static condition; expansion from N_sur ≠ N_bulk (r39) |
| Section 6 (derived here) | r34's v² scaling is exactly GR's constraint | A material sink/flow is the wrong reading | The flow equation is the Gauss-law constraint (1/r²)(rv²)′ = 8πGρ; problems 1 and 2 merge |

**On the project's broad question** (are fluid dynamics, thermodynamics, GR and quantum theory "one and the same"?), all four frameworks give a qualified yes, but in specific forms:
- the long-wavelength dynamics of horizons *is* hydrodynamics (exact, in a derivative expansion);
- Einstein's equations *are* an equation of state (Jacobson; Padmanabhan);
- Newton's law *can be written* as an entropic force (Verlinde).

None of them says that 3D space is literally a fluid whose flow causes attraction. Where USRT took that literal step, the repo's own tests (r34, r53, a04) found the obstacles these frameworks predict.

---

## 8. Suggested next steps for the lab notebook (none done here)

1. **rNN, constraint check:** verify (1/r²)(rv²)′ = 8πGρ symbolically for a uniform-density star with lapse α ≠ 1. Then test whether a lattice Gauss-law constraint quadratic in a velocity-like field gives unscreened 1/r for v².
2. **rNN, η/s of the medium:** compute η/s for the Gross–Pitaevskii medium of r33 (normal component, near an analogue horizon) and compare with 1/4π.
3. **rNN, Verlinde step on the lattice:** on the r14/r47 lattice, measure ΔS for a lump displaced by Δx towards a region boundary and compare with 2πk_B mcΔx/ħ.

---

## References

- S. Bhattacharyya, V. Hubeny, S. Minwalla, M. Rangamani, "Nonlinear Fluid Dynamics from Gravity", JHEP 02 (2008) 045, [arXiv:0712.2456](https://arxiv.org/abs/0712.2456).
- I. Bredberg, C. Keeler, V. Lysov, A. Strominger, "From Navier–Stokes to Einstein", JHEP 07 (2012) 146, [arXiv:1101.2451](https://arxiv.org/abs/1101.2451).
- G. Policastro, D. T. Son, A. O. Starinets, PRL 87, 081601 (2001); P. Kovtun, D. T. Son, A. O. Starinets, "Viscosity in strongly interacting quantum field theories from black hole physics", PRL 94, 111601 (2005), [arXiv:hep-th/0405231](https://arxiv.org/abs/hep-th/0405231).
- T. Schäfer, D. Teaney, "Nearly perfect fluidity: from cold atomic gases to hot quark gluon plasmas", Rep. Prog. Phys. 72, 126001 (2009), arXiv:0904.3107 (comparison of η/s across fluids; cited from memory).
- T. Damour, thesis (Paris, 1979) and PRD 18, 3598 (1978); R. H. Price, K. S. Thorne, PRD 33, 915 (1986); K. S. Thorne, R. H. Price, D. A. Macdonald (eds.), *Black Holes: The Membrane Paradigm* (Yale, 1986) (cited from memory).
- M. Parikh, F. Wilczek, "An Action for Black Hole Membranes", PRD 58, 064011 (1998), [arXiv:gr-qc/9712077](https://arxiv.org/abs/gr-qc/9712077).
- A. J. S. Hamilton, J. P. Lisle, "The river model of black holes", Am. J. Phys. 76, 519 (2008), [arXiv:gr-qc/0411060](https://arxiv.org/abs/gr-qc/0411060).
- C. Doran, "A new form of the Kerr solution", PRD 61, 067503 (2000) (cited from memory).
- T. Jacobson, PRL 75, 1260 (1995); C. Eling, R. Guedens, T. Jacobson, "Non-equilibrium thermodynamics of spacetime", PRL 96, 121301 (2006), [arXiv:gr-qc/0602001](https://arxiv.org/abs/gr-qc/0602001).
- E. Verlinde, "On the Origin of Gravity and the Laws of Newton", JHEP 04 (2011) 029, [arXiv:1001.0785](https://arxiv.org/abs/1001.0785); E. Verlinde, "Emergent Gravity and the Dark Universe", SciPost Phys. 2, 016 (2017), arXiv:1611.02269.
- A. Kobakhidze, PRD 83, 021502 (2011), arXiv:1009.5414; M. Visser, "Conservative entropic forces", JHEP 10 (2011) 140, arXiv:1108.5240 (cited from memory).
- M. Brouwer et al., "First test of Verlinde's theory of Emergent Gravity using Weak Gravitational Lensing measurements", MNRAS 466, 2547 (2017), [arXiv:1612.03034](https://arxiv.org/abs/1612.03034); F. Lelli, S. McGaugh, J. Schombert, "Testing Verlinde's Emergent Gravity with the Radial Acceleration Relation", MNRAS 468, L68 (2017), [arXiv:1702.04355](https://arxiv.org/abs/1702.04355); M. Brouwer et al., A&A 650, A113 (2021), [arXiv:2106.11677](https://arxiv.org/abs/2106.11677).
- T. Padmanabhan, "Thermodynamical Aspects of Gravity: New insights", Rep. Prog. Phys. 73, 046901 (2010), [arXiv:0911.5004](https://arxiv.org/abs/0911.5004); "Emergence and Expansion of Cosmic Space as due to the Quest for Holographic Equipartition", [arXiv:1206.4916](https://arxiv.org/abs/1206.4916) (2012); "Gravity as elasticity of spacetime", IJMPD 13, 2293 (2004), arXiv:gr-qc/0408051 (cited from memory).
- Repo internal: `research/LAB_NOTEBOOK.md` E9, E13 (r09), E19 (r14), E45 (r33–r36), E48 (r47), E49 (r53); `audit/USRT_AUDIT_REPORT.md` (a04).
