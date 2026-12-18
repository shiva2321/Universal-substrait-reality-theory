<a id="e290"></a>
## E290 — Mass by coupling, not by trapping: a chiral zero mode beats the Compton wall, and its mass is an overlap (2026-12-14)

*Standalone entry; block E290–E299 / r295–r304 (this thread: E290–E295, r295–r299; r300–r304 free). Thread "Give the electron mass through coupling". Builds on E70, E71, E271.*

**Question.** E271 showed that a point-like electron cannot get its mass from energy it confines: M c² R ≥ ~2 ħc, and the electron is short by 2.7×10⁶. The exits named were symmetry-protected small numbers. Build the first one explicitly: a Higgs-like condensate of the medium, W(y), that flips sign at a wall in a hidden direction y, and a spin-½ wave coupled to it. Does the wave get a protected zero mode, does it beat the wall, and what sets its mass when it does get one?

**Method (r295).** Hidden direction y, visible momentum k: H = σₓk + K with K = σ_y p_y + σ_z W(y), so E² = k² + λ² with λ an eigenvalue of K (exactly relativistic, E70). With c = a + b and e = a − b, K is block off-diagonal, [[0, A],[Aᵀ, 0]] with A = d/dy + W(y); λ are the singular values of A, and a zero mode of A is exp(−∫W), exact. Computed: (A) one wall, the scalar field in the same condensate against the chiral mode; (B) a ring of length 36/M₀ with two walls and random smooth wiggles on W (24 draws), plus a control with no sign change; (C) two walls (kink = left-handed mode, antikink = right-handed mode): exact solution for square walls (transfer matrices, 120 digits) and smooth tanh walls (singular values of the discretised A, computed without cancellation, to any exponent); (D) the derivative of ln m with respect to the condensate between and outside the walls; (E) e-folds each lepton needs for a wall scale M₀ from 0.1 TeV to the Planck mass.

**Results (computed here).**
- **(A) The chiral mode pays no confinement energy.** In the same tanh wall, a scalar has lowest ω = 0.786 M₀ (Pöschl–Teller). The spin-½ zero mode ψ = sech(M₀y) has λ = 0 exactly: ⟨p²⟩ = 1/3, ⟨W²⟩ = 1/3, and the spin term −⟨W′⟩ = −2/3 in units of M₀², sum −1.6×10⁻⁷ (grid). Its rms width is 0.907/M₀. The first excited states (a continuum) start at M₀, so the heavy partners sit at the wall scale. The Compton wall is for confined energy; this mode has none to pay.
- **(B) Protection is topological, not tuned.** Any smooth wiggle of W that keeps its sign change leaves the mode: ln λ_min against −∫|W| over the short arc has slope 1.000 and rms residual 0.028 over 24 random profiles; the wiggles moved the exponent by up to 5.7 e-folds, none removed the mode. Control: W of one sign gives λ_min = 0.87–0.98 M₀ (a gap, no light mode). A light fermion needs a sign change of the condensate, not a particular profile.
- **(C) The mass of a pair of walls is an overlap.** Square walls: m = M₀ e^(−M₀d) exactly (fit exponent 1.0005 from d = 1 to 60, to 10⁻²⁷ M₀). Smooth tanh walls: m = 2 M₀ e^(−M₀d) (asymptotic prefactor 1.9995 at d = 32), checked against the lattice. This reproduces E70's fit m ≈ M e^(−1.01 ML) and E71's l ≈ 55.
- **(D) The exponent is set by the condensate between the walls.** d ln m / d M_between = −(M₀d − ½) and d ln m / d M_outside = +½ (prefactor √(M_i M_o)), checked by finite differences at M₀d = 14.4, 30 and 51.5. A 1 % shift of the condensate between the walls moves the mass by about (M₀d) %. This is the amplification used in E293.
- **(E) E-folds for each lepton.** The ratios are fixed (E269): x_μ − x_e = −5.332, x_τ − x_μ = −2.822. Only the overall number changes with the wall scale:

| wall scale M₀ | x_e | x_μ | x_τ | hidden length d_e |
|---|---|---|---|---|
| 0.1 TeV (LEP excited-lepton limit, typed) | 12.2 | 6.9 | 4.0 | 2.4×10⁻¹⁷ m |
| 0.7 TeV (ħc / 2.8×10⁻¹⁹ m) | 14.1 | 8.8 | 6.0 | 4.0×10⁻¹⁸ m |
| 1 TeV (LHC vector-like limit ~1 TeV, typed) | 14.5 | 9.2 | 6.3 | 2.9×10⁻¹⁸ m |
| 10 TeV | 16.8 | 11.5 | 8.6 | 3.3×10⁻¹⁹ m |
| 1e16 GeV | 51.3 | 46.0 | 43.2 | 1.0×10⁻³³ m |
| Planck mass (E70/E71) | 51.5 | 46.2 | 43.4 | 8.3×10⁻³⁴ m |

**Plain English.**
- **Yes, mass can come from coupling instead of trapping, and the wall that killed five trapping ideas does not apply.** A spin-½ wave pinned to a sign flip of the medium's condensate has exactly zero energy however tightly it is held: the cost of squeezing it is cancelled by its spin term. Its mass appears only when two walls of opposite handedness sit near each other, and it is the overlap of their tails, e^(−M₀d).
- **Nothing special has to be tuned for the zero mode.** It survives any smooth roughness of the condensate. What it needs is the sign change, and the wall scale M₀ ≥ ~0.1 to 1 TeV so that the heavy partners have not been seen.
- **It does not give the masses.** Three exponents (an overall scale and two ratios) are three inputs. If the wall scale is the Planck mass, the electron needs 51.5 e-folds; at 1 TeV it needs 14.5. What fixes M₀ is the same question as before (a TeV wall is its own hierarchy).

**What would change this verdict.** A law that sets M₀d or the ratios x_μ − x_e, x_τ − x_μ from something else. None found (E269, E291).

**Caveats.** One hidden direction with a scalar condensate; the mass-limit 0.1–1 TeV for heavy partners is typed from memory; the 3+1 D Dirac field with a real random medium is not simulated here (E291, E292 do the random hidden direction and a rough lattice). The point-size limit 2.8×10⁻¹⁹ m is a limit on visible size; a hidden width of 1/M₀ is not tested by it, but contact-interaction and compositeness limits on the heavy partners were not computed.

**Status:** zero mode, protection, exact two-wall mass and wall-scale table **computed here**. Verdict: **mass by coupling is a real, protected exit from the Compton wall; it moves the hierarchy into M₀d and does not predict any mass.**

**References:** E70, E71, E269, E271; Jackiw & Rebbi, PRD 13, 3398 (1976); Kaplan, PLB 288, 342 (1992); Arkani-Hamed & Schmaltz, PRD 61, 033005 (2000) (from memory).

**Files:** [`r295_zero_mode_beats_the_wall.py`](r295_zero_mode_beats_the_wall.py) (about 45 s), results [r295](results/r295_zero_mode_beats_the_wall.txt), figure ![E290](figures/r295_zero_mode_beats_the_wall_overview.png)
