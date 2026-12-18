# E52: Einstein's equation from dQ = T dS on the substrate lattice, and the horizon's viscosity (2026-12-13)

*A stand-alone notebook entry. It was written as a new file because this session was asked not to modify existing files. To merge it, append it to `LAB_NOTEBOOK.md` and add a row to the index.*

**Question (from the project's setup card, started by the owner):** "Finish research step r47 into a full Jacobson-style derivation of Einstein's equations from thermodynamics (dQ = T dS) on the substrate lattice. Then add the non-equilibrium version (Eling, Guedens, Jacobson 2006), where the horizon gains viscosity, and test whether η/s = 1/4π emerges. Make a first version, mark guesses, and report what holds and what fails."

**Files:**
- Script: [`r57_jacobson_from_lattice_thermodynamics.py`](r57_jacobson_from_lattice_thermodynamics.py)
- Results: [`results/r57_jacobson_from_lattice_thermodynamics.txt`](results/r57_jacobson_from_lattice_thermodynamics.txt)
- Figure: ![r57](figures/r57_jacobson_from_lattice_thermodynamics_jacobson.png)
- The script runs in 12 s and needs only numpy, scipy and matplotlib.

Status labels used below:
- **[established]**: published physics.
- **[computed here]**: a number from r57 (or from r14/r47, where named).
- **[assumed]**: put in by hand.
- **[guess]**: a conjecture that has not been tested.

---

## 1. The derivation, step by step, and where the lattice enters

Jacobson (PRL 75, 1260 (1995)). Take any point p and any null direction k there, and build the local Rindler horizon through p.

| Step | Statement | What supplies it on the substrate | Status |
|---|---|---|---|
| 1 | Heat crossing the horizon: δQ = ∫ T_ab χ^a dΣ^b = −κ ∫ λ T_kk dλ dA | Definition (boost energy flux) | [established] |
| 2 | Temperature T = ħκ/2π (Unruh). Equivalently, the vacuum modular Hamiltonian is the boost generator (Bisognano–Wichmann). | r47: in 110-digit arithmetic, B_ii = 2πx(1−x/L) to within 9.7 %. Localised heat gives δS/δQ = 1/T to 1–17 %. | [computed here, r47] for a 1D chain and for heat. It fails for a mass lump in a nearly massless field. |
| 3 | Entropy ∝ area: δS = η δA, with **one** constant η for every p and every k | r14 and r57 J1–J3 | [computed here]. Holds for each orientation separately, but **η depends on the orientation** (section 2) |
| 4 | Raychaudhuri: θ = −λ(R_kk + σ²) near p, with θ = σ = 0 at p, so δA = −∫ λ R_kk dλ dA | Needs a dynamical metric. The lattice has none. | [assumed]. This is geometry, not something the lattice computes (r53 showed that the medium's flow does not supply it). |
| 5 | δQ = T δS for all k ⇒ R_kk = (2π/ħη) T_kk ⇒ R_ab + Φ g_ab = 8πG T_ab, with G = 1/(4ħη) | Needs step 3 to hold with the same η **for every null k** | **Fails** on a cubic lattice (section 2) |
| 6 | Bianchi identity and ∇·T = 0 ⇒ Φ = −R/2 + Λ ⇒ the Einstein equation with an undetermined Λ | Algebra | [established] |

So the Clausius half (step 2) is lattice physics and was checked in r47. Step 3 is lattice physics and is checked here. Step 4 is imported geometry. The step that turns the result into a *tensor* equation (5) is where the lattice fails.

## 2. Equilibrium results (r57 J0–J3)

**J0. Building block [computed here].** For a flat cut, a transverse Fourier transform splits the lattice into independent 1D chains. Each chain's half-line entropy depends only on μ² = a/t − 2. The small-μ fit is S = −0.0833 ln μ² + 0.0006, and the conformal-field-theory slope is −1/12 = −0.0833. This is exact for an infinite flat cut, with no finite-size fit.

**J1. Orientation [computed here].**

*3D cubic lattice, one massless scalar, entropy per unit area:*

| Cut | η | Ratio to (100) |
|---|---|---|
| (100) | 0.02418 | 1 |
| (110) | 0.02798 | 1.157 |
| (111) | 0.03068 | 1.268 |

- The (100) value matches r14's independent fit, 0.02421, to 0.1 %.
- The grid check agrees to 0.02419.
- The anisotropy grows a little with mass: 1.200 and 1.347 at m = 1/a.

*2D square lattice, m² = 0.04:*
- Real-space strips on a 60² torus give η(θ)/η(0) = 1.103 (18.4°), 1.120 (26.6°) and 1.111 (45°).
- Real space and Fourier agree to 0.2 %.

What this means:
- The area coefficient is set at the cutoff, so **the anisotropy does not fade for large horizons**.
- In Jacobson's formula G = 1/(4ħη), the induced Newton constant depends on the direction of the horizon normal relative to the lattice. Per scalar, G(100) : G(110) : G(111) = 10.3 : 8.9 : 8.2 a², a 27 % spread.
- Step 5 then gives R_kk = 8πG(n) T_kk, which is not of the form (tensor)·k·k for all k. **Einstein's equation does not follow.** This is the entanglement-side version of the anisotropy that the audit found for light speed on the lattice.

**J2. Matter dependence [computed here].** In 3D (100), η changes by −1.6 % (m = 0.1/a), −10 % (m = 0.32/a) and −44 % (m = 1/a). G is a constant only once the field content and the masses are fixed. A field whose mass varies in space would make G vary in space: a scalar–tensor theory, not GR. This is the same lesson EGJ found for f(R). [The continuum version is established: Susskind–Uglum 1994, Jacobson 1994.]

**J3. Curved cuts and a cusp [computed here].**
- A wavy cut y = round(h sin 2πx/N) on the 2D torus changes the entropy **linearly** in h: δS = 0.243 per unit h for h = 1–8. A smooth continuum area law would change it **quadratically** (the green curve in the figure).
- Each extra step of the pixelated cut carries w = 0.49 of the entropy of an axis-aligned cut bond.
- The one-parameter form η(θ) = η(0)(cos θ + 0.49 |sin θ|) predicts the strip values at 18.4° and 26.6° to better than 1 % (1.104 vs 1.103, and 1.114 vs 1.120). It undershoots at 45° (1.054 vs 1.111).
- So the lattice area law is **local but orientation-dependent, with a cusp at lattice planes**, like the surface tension of a crystal at a facet (the Wulff construction). Integrating the measured η(θ) along the curve gives δS to within 3–35 %. The 35 % is at the smallest h, where the coarse interpolation through the cusp matters most.
- [guess] Every rational orientation has its own cusp, as crystal surface energies do. Only θ = 0 was resolved here.

## 3. Non-equilibrium version (Eling, Guedens & Jacobson 2006) and η/s

**The argument [established, gr-qc/0602001].** Do not set the shear σ to zero at p. Raychaudhuri's −σ_ab σ^ab term then makes the area shrink faster than the heat flux alone accounts for. The balance becomes dS = δQ/T + d_iS, where the internal entropy production comes from a horizon shear viscosity

  η_shear = Tα/2 = ħα/4π = 1/(16πG)  ("just as for a black hole horizon"),

with α the entropy per area and T = ħ/2π for the unit-normalised boost. Hence

  **η_shear / s = η_shear / α = T/(2ħ) = 1/4π**, for *any* α.

**What the lattice can and cannot test [computed here and reasoning].**
1. **The ratio is an identity of the argument, not an emergent number.** It does not depend on the area coefficient η (or α), so the lattice's η, its anisotropy and its matter dependence all drop out. It depends only on two things:
   - (a) the Unruh normalisation of T;
   - (b) the entropy responding to the second-order (shear) area change with the same α.
2. **On (a):** r47's lattice temperatures give T_lattice/T_Unruh = 0.96–0.99 (potential heat) and 0.86–0.95 (kinetic heat) for d = 1.5–9.5 sites. This becomes η_shear/s = (0.86–0.99) × 1/4π, approaching 1/4π at the cut. That is "1/4π within lattice corrections". It is inherited from the Unruh check, not a new test.
3. **On (b): it fails near lattice planes.** For a horizon aligned with a lattice plane, J3 shows that a small transverse deformation changes the entropy at **first** order in its amplitude (the cusp, w = 0.49). Raychaudhuri's shear term is **second** order. The EGJ production term d_iS ∝ σ² therefore has no lattice counterpart of the right form there: the horizon "fluid" of a cubic substrate is not a Newtonian viscous fluid near facets, and η_shear is not defined. Away from facets the local orientation-dependent law holds, so EGJ goes through orientation by orientation, but with an orientation-dependent G.
4. **The medium's own η/s is far from 1/4π [established numbers, applied here].** For a weakly coupled scalar fluid (λφ⁴/4!), η = 3033.54 T³/λ² at leading order (Jeon 1995; Moore 2007, arXiv:0706.3692). With s = 2π²T³/45, this gives η/s ≈ 6900/λ². It reaches 1/4π only at λ ≈ 295, far outside the regime where the formula holds. A weakly coupled substrate is a poor fluid, while its horizons sit exactly at η/s = 1/4π. The 1/4π comes from T = ħκ/2π plus Raychaudhuri, not from collisions in the medium. [guess] A strongly coupled substrate could approach 1/4π, as the quark–gluon plasma and unitary Fermi gases do, but nothing here computes that.

## 4. What holds and what fails

| Claim | Verdict |
|---|---|
| Clausius half: δQ = T δS with T = 1/(2πd) | **Holds** for localised heat on a 1D chain (r47). Fails for a mass lump in a nearly massless field (r47). |
| Area law δS = η δA | **Holds** for each orientation and field content. η(100) = 0.0242 per a² per massless scalar. |
| One η for all horizon orientations (needed for every null k) | **Fails** on the cubic lattice: +16 % (110), +27 % (111). Does not fade with size. |
| One η for all matter | **Partly**: fixed only after the field content is fixed (−44 % at m = 1/a). |
| Local area law on curved cuts | **Holds** as an orientation-dependent law, with a cusp at lattice planes (first order in tilt). |
| Einstein's equation from the lattice | **Not derived.** Raychaudhuri is assumed, and the anisotropic η breaks the tensor step. |
| EGJ η_shear/s = 1/4π | **An identity** (T/2), not a prediction. With the lattice T: (0.86–0.99)/4π. Undefined near facets because of the cusp. |
| The medium as a fluid has η/s = 1/4π | **No** at weak coupling (≈ 6900/λ²). |

**Interpretation.** On a regular lattice, Jacobson's thermodynamic route gives a *direction-dependent* gravitational coupling. It gives Einstein's equation only if the substrate's entanglement is isotropic at the cutoff scale.

[guess] Three possible rescues, none tested:
- (i) a random or causal-set substrate (r19, r24), whose orientation average is isotropic;
- (ii) many species on differently oriented sublattices;
- (iii) the coarse-grained horizon averaging over orientations.

Rescue (iii) is doubtful, because the cusp makes the averaged response non-analytic. Observational bounds on an anisotropic or preferred-frame G are tight, far below the per-cent level, so a 27 % anisotropy is excluded unless it is removed. The size of those bounds has not been checked here (open).

**Catches during the work.**
- (i) The first strip run reported S = 0 because an edit dropped the line that computed the entropy. This was fixed before any number was used.
- (ii) The first fit of the step weight divided by η once too often and gave w = 0.98. Corrected to 0.49, which then matches the strips at 18–27°.
- (iii) A 2D legend overlapped the data and was moved.

**Next steps.**
- Compute η(θ) on a random (Poisson-sprinkled) lattice to see whether the anisotropy averages out.
- Repeat the r47 Clausius test in 2D or 3D with a tilted cut, to see whether T is also orientation-dependent. If T and η scale together, G could still come out direction-dependent while T δS stays consistent.
- Look up the current bounds on preferred-frame or anisotropic G (PPN α₁, α₂; lunar laser ranging; pulsars).
- Find a strongly coupled lattice fluid with a computable η/s.

**References.**
- Jacobson, PRL 75, 1260 (1995).
- Eling, Guedens & Jacobson, PRL 96, 121301 (2006), [gr-qc/0602001](https://arxiv.org/abs/gr-qc/0602001).
- Chirco, Eling & Liberati, "Hydrodynamics of spacetime and vacuum viscosity", [arXiv:0806.3165](https://arxiv.org/abs/0806.3165).
- Kovtun, Son & Starinets, PRL 94, 111601 (2005).
- Bisognano & Wichmann (1975).
- Susskind & Uglum (1994).
- Jacobson, gr-qc/9404039.
- Jeon, PRD 52, 3591 (1995).
- Moore, [arXiv:0706.3692](https://arxiv.org/abs/0706.3692).
- Peschel, J. Phys. A 36, L205 (2003).
- Srednicki, PRL 71, 666 (1993).
- Wulff construction (crystal surface energy).
- Earlier steps in this repo: r14 (area-law coefficient), r47 (Clausius half), r53 (missing field equation for the flow).
