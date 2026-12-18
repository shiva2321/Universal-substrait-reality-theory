## E110 — Is quantum behaviour fluid behaviour? (agenda Q5) (2026-12-13)

*Standalone entry, not yet merged into `LAB_NOTEBOOK.md`. Numbering block E110–E119 / r115–r124, assigned by the coordinator.*

**Question (Shivam, agenda Q5):** are fluid dynamics and quantum behaviour one and the same? Test the hydrodynamic (Madelung) form of quantum mechanics in the substrate picture, and find where it holds and where it breaks: quantum pressure, quantised vortices, Bell/CHSH (audit a03), many particles, spin.

**Method.** Units ħ = m = 1; numpy only. Five tests, each with a verdict:
- **A** one particle;
- **B** quantisation;
- **C** two particles;
- **D** spin;
- **E** Bell.

**The equations [established, Madelung 1926].** Write ψ = √ρ e^{iS/ħ} and v = ∇S/m. The Schrödinger equation then becomes exactly two fluid equations:

  ∂ρ/∂t + ∇·(ρv) = 0,  m(∂v/∂t + v·∇v) = −∇(V + Q),  with the quantum pressure Q = −(ħ²/2m) ∇²√ρ / √ρ.

For N particles the same equations hold with ρ, v and Q defined on configuration space (x₁, …, x_N), which has 3N dimensions. Spin-½ (Pauli) has an exact fluid form too, with a spin-vector field and an extra spin pressure (Takabayasi 1955; Bohm, Schiller & Tiomno 1955).

### Results

**A1. One particle: the fluid is exact [computed].** A Gaussian of width 0.25 breathes in a harmonic trap (ω = 1). Compare the split-step Schrödinger solution with the fluid's own width equation σ'' = ħ²/(4m²σ³) − ω²σ:
- the two widths agree to 4.2×10⁻⁷ over a full period;
- the maximum width is 1.99994 against the analytic 1/(2ωσ₀) = 2;
- without the quantum pressure (dust) the width collapses to zero at t = π/2.

So the quantum pressure is a real force, and it is what stops the collapse.

**A2. Interference [computed].** Two packets with momenta ±3 overlap and make fringes:
- continuity holds to the time-step error, 1.5×10⁻⁷;
- the Euler equation holds where ρ > 20 % of the peak, to the differencing error, 5×10⁻³ (it is an identity there);
- at the nodes the quantum pressure reaches |Q| ≈ 370 against ≈ 6 in the bulk, and the phase jumps by π.

The fluid's variables are singular exactly where the density vanishes.

**B. The fluid alone does not quantise [computed; Wallstrom 1994].** Take a 2D oscillator and the stationary fluid ρ = r^{2|λ|}e^{−r²}, v_φ = λħ/(mr). These fields solve the stationary fluid equations (Bernoulli constant to 10⁻¹³) for **every real λ**, including λ = 0.37, 0.5 and 1.73. Their energy is E = ħω(|λ| + 1): a continuous spectrum. The Schrödinger equation allows only whole-number λ, because ψ must be single-valued. The fluid needs the extra rule "circulation = 2πnħ/m", put in by hand. Measured spectra are discrete, so the rule is real. A superfluid supplies it only because its order parameter is itself a single-valued complex wavefunction.

**C. Two particles: the flow lives in configuration space [computed].**
- **Setup.** An entangled state of two particles in 1D + 1D, with Schmidt weights 0.503 and 0.497 (a product of two fluids would have one weight equal to 1). At t = 0 a local operation acts on particle 2 only: a phase plate (phase π on the x₂ > 0 side, smooth edge of width 0.5).
- **No signal.** Particle 1's density changes by at most 1.4×10⁻¹⁴ over the whole run.
- **But particle 1's fluid element moves.** 400 starting configurations were drawn from |ψ|² and each was run twice, with and without the plate. In **11.0 %** of them particle 1 ends in the *other* branch: the branches are 19 apart at t = 8, the median shift is 0.65 and the largest is 16.
- **Control.** A uniform momentum kick on particle 2 (a Galilean boost) moves particle 1 by only 3×10⁻⁴, as covariance requires. The effect is not a numerical artefact.

What particle 1's fluid does depends at once on an operation on particle 2, while nothing measurable at particle 1 changes. This is Bohmian non-locality, and it is not a flow in 3D space.

**D. Spin returns after 720°, not 360° [measured + established].** In a neutron interferometer the spin in one arm was rotated by a field. The count rate repeats with a period of **704 ± 38°** (Rauch et al. 1975: field period 144 ± 8 G·cm against 149 G·cm expected for 720°). The two candidate media give:
- a medium whose local variables (density, velocity, spin vector) return after 360°: **−9.1σ**;
- a spinor medium (720°): **+0.4σ**.

The Takabayasi fluid keeps the 720° only through its phase, with a half-integer version of rule B. So a substrate needs a spinor-valued order parameter. Such media exist: superfluid ³He and spinor condensates host half-quantum vortices (Autti et al. 2016). This fits E70, where the surviving matter modes are spinors on domain walls.

**E. Bell [measured].** Any medium whose state lives in 3D space and acts locally has S ≤ 2 (the audit's a03 local model gives 1.999). Loophole-free measurements:
- Hensen et al. 2015: S = 2.42 ± 0.20 (2.1σ above 2);
- Storz et al. 2023: S = 2.0747 ± 0.0033 (**22.6σ** above 2).

The configuration-space fluid of C reproduces quantum predictions (it is Bohmian mechanics), and it is non-local in exactly the way C shows.

### Interpretation, in plain English
- **For one particle, quantum behaviour *is* fluid behaviour, exactly.** The extra ingredient is the quantum pressure, which is measured directly in Bose condensates: it sets the healing length and the size of vortex cores.
- **It stops being an ordinary fluid in four places:**
  1. Whole-number quantisation is an *extra rule*, not a consequence (B).
  2. Spin needs a 720° (spinor) medium (D).
  3. For two or more particles the fluid lives in 3N dimensions, not in 3D space (C).
  4. That 3N-dimensional fluid is non-local, and Bell experiments demand it (E: 22.6σ against any local 3D medium).
- **What this means for the substrate.** A classical 3D fluid cannot be the origin of quantum behaviour. Three options remain:
  - **(a)** The substrate is itself a *quantum* medium (its state is a vector in Hilbert space, as E9 already assumed), and the fluid picture is its one-particle or condensate limit. This is the conventional reading, and nothing here contradicts it.
  - **(b)** A non-local substrate with a preferred frame (Bohm-like). Bell allows it, and the substrate's rest frame (E55, E60) would provide the "now". It must then also explain the 3N-dimensional configuration space and the Born-rule distribution.
  - **(c)** Superdeterminism. Not pursued.
- **The same ħ for every species.** Each species' Madelung fluid has circulation quantum h/m_species. A single condensate substrate made of constituents of mass m_s has quanta h/m_s. Particle wavefunctions therefore cannot be the substrate's own superflow. They must be collective quantum fields of it, which again points to option (a).

**Status:**
- A: **computed here**; the Madelung equivalence is **established**.
- B: **computed here**; the argument is **established** (Wallstrom 1994).
- C: **computed here** (a new illustration of established Bohmian non-locality).
- D: **measured** (704 ± 38°); the 360° medium is **ruled out (9.1σ)**.
- E: **measured**; a local 3D medium is **ruled out (22.6σ)**.
- A classical 3D fluid as the origin of quantum behaviour: **ruled out**. A quantum substrate with a fluid limit: **survives**. A non-local preferred-frame substrate: **open** (it needs the configuration space and the Born rule).

**Next (proposed, not done):**
1. Can a substrate with a rest frame plus a non-local link (a03 model B) give the configuration-space flow of C *and* the Born distribution, |ψ|² equilibrium (Valentini relaxation), in a 2D toy?
2. A spinor-condensate substrate: half-quantum vortices as candidate spin-½ defects (link to E70).

**References:**
- **Madelung**, Z. Phys. 40, 322 (1927) (submitted 1926).
- **Wallstrom**, Phys. Rev. A 49, 1613 (1994).
- **Takabayasi**, Prog. Theor. Phys. 14, 283 (1955); **Bohm, Schiller & Tiomno**, Nuovo Cim. Suppl. 1, 48 (1955) (from memory).
- **Bohm**, Phys. Rev. 85, 166 (1952).
- **Rauch, Zeilinger, Badurek, Wilfing, Bauspiess & Bonse**, Phys. Lett. A 54, 425 (1975).
- **Hensen et al.**, Nature 526, 682 (2015), arXiv:1508.05949.
- **Storz et al.**, Nature 617, 265 (2023).
- **Autti et al.**, PRL 117, 255301 (2016) (half-quantum vortices in ³He; from memory).
- **Couder & Fort**, PRL 97, 154101 (2006), and **Bush**, Annu. Rev. Fluid Mech. 47, 269 (2015): walking droplets, a classical pilot-wave analogue that reproduces single-particle effects but not entanglement (from memory).
- **Valentini**, Phys. Lett. A 156, 5 (1991) (from memory).

**Files:** [`r115_quantum_as_fluid.py`](r115_quantum_as_fluid.py) (runs in about 30 s); results [`results/r115_quantum_as_fluid.txt`](results/r115_quantum_as_fluid.txt); figure ![E110](figures/r115_quantum_as_fluid_overview.png)
