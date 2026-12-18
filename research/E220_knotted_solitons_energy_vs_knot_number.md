<a id="e220"></a>
## E220 — Same energy tied in different knots? A knot's mass grows only like Q^(3/4), and its size times mass is a million times too big for a point-like lepton (2026-12-14)

*Standalone entry; block E220–E229 / r225–r234. Follows E190–E193 (the bag) and E71. Script `r225`. Part of the thread "Test lepton families as medium knots".*

**Question (Shivam).** "Mass is energy, and energy can be trapped in a medium, and the medium can be folded or warped around an energy. So are the electron, muon and tau different energies trapped...?" Leptons exist free with the same mass, so they are not energy trapped near a proton. The surviving version: the *same* trapped energy tied in three topologically different knots. In this entry the mass **is** the knot's energy. How does that energy grow with the knot number, and does a lepton-sized knot fit the point-like limit?

**Method (r225).**
- Model: the Faddeev–Skyrme field theory, the standard field theory with knotted solitons (hopfions). A unit vector n(x) with E = (1/32π²)∫[(∂ᵢn)² + ½F_ij²]d³x, F_ij = n·(∂ᵢn × ∂ⱼn). The Hopf number Q counts how often any two field lines link. This is the field-theory version of "a trapped line of energy folded into a knot".
- Axially symmetric states (m,n) have Q = m·n and reduce to a 2D problem, n = R_z(mφ)·N(ρ,z). Each is relaxed from a Hopf-map start by L-BFGS on a lattice with a stencil that cannot hide grid-scale modes. (A first stencil let the knot collapse through a lattice zero mode; the energy fell below 0.01 with the Hopf number gone. That was a lattice artefact, caught and removed.)
- Checks: Q is kept (the half-plane degree is 0.99 at h = 0.09, 0.994 at h = 0.07 for Q = 1); the virial balance E₂/E₄ = 0.98 to 1.02; and the published values (Sutcliffe 2007).
- Inputs: none fitted. Outputs: E(Q), the energy-weighted rms radius R(Q), and M·R.

**Results (computed here).**
- **Code check.** E₁ = 1.7387 (h = 0.09), 1.7390 (h = 0.07), 1.7394 extrapolated. Sutcliffe's E₁ = 1.204 in units of 1/(32π²√2) is 1.703 here (he says his number is about 1 % low; earlier work gives 1.21, i.e. 1.711). We are 1.6 to 2.2 % above. The axial ring (1,2) lies 14 % above the axial (2,1) at Q = 2, against his 13 %.
- **Energy and size, best axial state per Q** (upper bounds on the true minimum; for larger Q knotted or linked states can be about 2 to 5 % lower):

| Q | state | E | E/E(1) | rms radius | E/Q^(3/4) |
|---|---|---|---|---|---|
| 1 | (1,1) | 1.739 | 1.00 | 1.87 | 1.74 |
| 2 | (2,1) | 2.825 | 1.62 | 2.15 | 1.68 |
| 3 | (3,1) | 3.984 | 2.29 | 2.55 | 1.75 |
| 4 | (2,2) | 4.977 | 2.86 | 2.40 | 1.76 |
| 6 | (3,2) | 6.798 | 3.91 | 2.63 | 1.77 |
| 9 | (3,3) | 9.806 | 5.64 | 2.84 | 1.89 |
| 12 | (4,3) | 12.41 | 7.14 | 3.05 | 1.93 |
| 16 | (4,4) | 16.25 | 9.35 | 3.26 | 2.03 |

- Fit over Q ≤ 16: E ∝ Q^0.81, R ∝ Q^0.19, so **M·R ∝ Q^1.00**. The proven large-Q law is E ≥ c·Q^(3/4) (c = (3/16)^(3/8) in Sutcliffe's units; Vakulenko & Kapitanskii), the power 3/4 is optimal (Lin & Yang), and minimal solutions up to Q = 7, including a trefoil knot at Q = 7, lie about 20 % above Ward's conjectured bound (Sutcliffe 2007). So the knotted shape changes the energy by tens of percent, never by orders of magnitude. Torus knots in particular: Sutcliffe finds the trefoil (a (3,2) torus knot, Q = 7) to be the lowest state at its charge, about 20 % above the Q^(3/4) line, which puts it near 4.3 times the Q = 1 energy (my estimate from his 20 %, not computed here). A knot at Q = 7 is not special compared with a link or ring at the same Q.
- **Ratios needed.** With the electron at Q = 1 and m ∝ Q^p:

| p | μ/e = 206.8 | τ/e = 3477 | τ/μ = 16.8 |
|---|---|---|---|
| 1 (BPS-like) | Q = 207 | 3 477 | 16.8 |
| 0.81 (fit) | 727 | 23 800 | 32.7 |
| 3/4 (large Q) | 1 223 | 52 680 | 43.1 |

  In the computed range, Q = 2, 3, 4 give masses 1.6, 2.3 and 2.9 times the electron's.
- **Size times mass.** Dimensional analysis: with b the dimensionless coefficient of the quartic term, **M·R/ħc = 32π²·b·Ê·r̂ = 1025·b** for Q = 1 (Ê·r̂ = 3.25; it is 52.9 at Q = 16). That is also the soliton's action in units of ħ, so a knot is semiclassical only if it is ≫ 1. Real solitons have 1.99 (bag, E191) or 4.0 (the proton). A point-like lepton needs, with R < 2.8×10⁻¹⁹ m (E191, LEP; assumed the same for μ and τ): M·R/ħc ≤ **7.3×10⁻⁷** (electron), 1.5×10⁻⁴ (muon), 2.5×10⁻³ (tau).
  - Reaching those would need b ≤ 7×10⁻¹⁰, 1.5×10⁻⁷ and 2.5×10⁻⁶. Even b = 0.01 (strongly coupled, the nucleon's regime) gives M·R/ħc = 10 for the Q = 1 hopfion. The knot's action would be a millionth of ħ: there is no classical knot to speak of.

**Interpretation, in plain English.**
- **Tying the same energy in different knots barely changes its weight.** A knot with Q = 2, 3, 4 weighs 1.6, 2.3, 2.9 times a Q = 1 knot. A muon would need a knot linked about a thousand times and a tau about fifty thousand times. Those are not three "kinds" of knot, they are three huge integers. A topological label that big is no simpler than writing down the masses.
- **The size problem is worse and is general.** A knot heavy enough to be a classical object is about as large as its own Compton wavelength or larger. The electron is a million times smaller than that, so its mass cannot be the energy of anything knotted in it. This is the same wall E191 hit for a bag; it is not about the shape. The only way around it is a nearly perfect cancellation, or a mass that is not the knot's energy (E70/E71, tested in E221 and E222).
- **What the knot idea does give.** A conserved integer (Hopf number), a family with no free continuous shape, and for the proton a plausible picture (Skyrmions). That is why it fits baryons and not leptons.

**Status:** computed here (axial states only; non-axial minima, the trefoil and other links were not computed and are taken from Sutcliffe 2007). Mass = energy of a knotted soliton as the origin of the lepton masses: **ruled out** (ratios 1.6 to 9 reachable, 207 and 3477 need Q ~ 10²–5×10⁴; size × mass too small by 10⁶ to 10⁷).

**References** (from memory unless marked): Faddeev & Niemi, Nature 387, 58 (1997); Battye & Sutcliffe, PRL 81, 4798 (1998); Sutcliffe, Proc. R. Soc. A 463, 3001 (2007) (normalisation, E₁ = 1.204, bound constant, axial vs ring Q = 2: read from the arXiv text 0705.1468 in this session); Lin & Yang, Commun. Math. Phys. 249, 273 (2004); Vakulenko & Kapitanskii, Sov. Phys. Dokl. 24, 433 (1979); Skyrme (1961); LEP Bhabha limit as quoted in E191.

**Files:** [`r225_hopfion_energy_vs_charge.py`](r225_hopfion_energy_vs_charge.py) (about 17 min, jax + scipy), results [r225](results/r225_hopfion_energy_vs_charge.txt), table cache [r225_hopfion_table.json](results/r225_hopfion_table.json), figure ![E220](figures/r225_hopfion_energy_vs_charge_overview.png)
