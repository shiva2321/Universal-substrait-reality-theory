<a id="e171"></a>
## E171 — Does the quantum vacuum energy fix the hidden loop's size (and so the electron's mass)? (2026-12-13)

*Standalone entry; block E170–E179 / r175–r184.*

**Question.** E71 left one number open. A pinned spin-½ wave has m ≈ M_f e^(−M_f ℓ/2), so the electron/Planck ratio (4.19×10⁻²³) needs M_f ℓ ≈ 103. What fixes the circumference ℓ of the hidden loop? A *quantum* medium has zero-point energy that depends on ℓ (the Casimir effect). Does that energy hold the loop at the right size? And more generally, how can a quantum medium make tiny masses without tuning?

**Method (r176).**
- **A.** The zero-point energy of a lattice field wrapped on a circle of N sites was computed directly on the lattice (sum over modes minus the extensive part), for D = 2, 3 and 5 spacetime dimensions. It was compared with the continuum Bessel-function formula.
- **B.** A scan of 1620 field contents:
  - massless bosons: 5 (the graviton), 8 or 41;
  - massless fermions: 0, 8 or 32;
  - massive fermion degrees of freedom: 4–4096;
  - massive boson degrees of freedom: 0–512;
  - periodic or antiperiodic boundary conditions.

  Every local minimum x* = M_h ℓ of the vacuum energy was recorded. No fitting was involved.
- **C.** Dimensional transmutation: the large-N Gross–Neveu gap equation on a 2D Wilson lattice (a medium of interacting fermions), plus a one-loop QCD calibration.

**Results (computed here).**

*A. The formula checks out.* Lattice and formula agree to 0.1–0.5 % for m ≤ 0.05 and to 2–5 % for m = 0.2, where the lattice dispersion differs. Values below about 10⁻¹² hit the quadrature floor and are not used.

*B. The vacuum energy does fix a loop size, but at the wrong value.*
- 364 of the 1620 contents have a stable loop size.
- The median is x* = 6.6 and the maximum is **12.2**: 4096 massive fermion degrees of freedom against the graviton.
- x* grows only like the logarithm of the ratio of degrees of freedom: 9.3 at a ratio of 10², 15.2 at 10⁴, 25.8 at 10⁸.
- Reaching 103 would need about 5×10³⁹ massive degrees of freedom per massless one.
- If M_f = M_h, the vacuum energy predicts m/M = e^(−x*/2) = 2×10⁻³ to 4×10⁻², which is wrong by a factor of 10¹⁹–10²¹.
- Read the other way, the electron needs M_f/M_h = 8.4–15.7. That is a mild input ratio, not a prediction.
- At every minimum the vacuum energy is negative, so a separate constant must still cancel the 4D cosmological constant.

*C. Transmutation turns a coupling of 0.1 into 10⁻²².*
- On the lattice, d(1/λ)/d ln m = −0.1596, against the continuum value −1/(2π) = −0.1592. So m = C e^(−2π/λ).
- The electron/Planck ratio needs λ = 0.118: a coupling of about 0.1, with nothing tuned.
- Real world [established]: α_s(M_Z) = 0.1180 ± 0.0009, run with one loop to the Planck scale, gives 1/α_s(M_P) = 52.5 ± 0.1. Its exponent, 2π/(7α) ≈ 47, makes the proton/Planck ratio 7.7×10⁻²⁰ = e^−44. That is how protons and neutrons get almost all of their mass.

**Interpretation, in plain English.**
- **The loop's size.** Making the medium quantum does give the hidden loop a preferred size: its zero-point "jitter" pushes and pulls on the loop, and many field contents have a stable size. But the size always comes out around 1 to 12 in natural units, never the ~100 the electron needs. To get 100 you would need an absurd number of fields (10⁴⁰). The vacuum energy does reduce "why 51?" to "why is one mass of the medium about 10 times another?", which is much milder, but it does not calculate it.
- **Tiny masses.** A quantum medium makes tiny masses without fine-tuning in exactly one known way: through a coupling that slowly changes with scale ("running"). A coupling of about 1/10 becomes a mass 10²² times smaller. This is not speculative: it is why the proton is 10¹⁹ times lighter than the Planck mass. The pinned-wave overlap of E70 is a second route with the same character. Both turn ordinary O(0.1) numbers into the huge hierarchy, so the hierarchy is **natural** in a quantum medium. But each still needs one medium number as an input.

**Status:**
- Casimir formula on the lattice: **computed here**.
- Loop size fixed by vacuum energy: **yes** (computed). At the electron's value: **ruled out** (it would need 10⁴⁰ fields).
- Transmutation: **established, reproduced on a lattice**.

**References** (from memory unless marked): Appelquist & Chodos, PRL 50, 141 (1983); Ponton & Poppitz, JHEP 06 (2001) 019, hep-ph/0105021 (checked: exists); Goldberger & Wise, PRL 83, 4922 (1999); Gross & Neveu, PRD 10, 3235 (1974); Wilczek, "Origin of mass" (2012); PDG 2024 α_s(M_Z) = 0.1180 ± 0.0009.

**Files:** [`r176_loop_size_from_vacuum_energy.py`](r176_loop_size_from_vacuum_energy.py) (about 25 s), results [r176](results/r176_loop_size_from_vacuum_energy.txt), figure ![E171](figures/r176_loop_size_from_vacuum_energy_overview.png)
