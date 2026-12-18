<a id="e294"></a>
## E294 — Mass by coupling and the Z₃ circulant: the exact seesaw bends Koide by m/M_F, the Gram structure gives squares for free, and a random medium cannot supply the ring (2026-12-14)

*Standalone entry; block E290–E299 / r295–r304. Thread "Give the electron mass through coupling". Follows E260, E265 and E290–E293.*

**Question.** E260 and E265 found that Koide's relation is "√m_k = a(1 + u cos(δ + 2πk/3)) with u² = 2", i.e. the mass is the square of a Hermitian Z₃ circulant, either a universal left-right seesaw m = M_D M_F⁻¹ M_D† or a profile squared at three sites. Does mass-by-coupling connect to this structure, and what does the exact (not leading-order) seesaw do to the relation?

**Method (r299; PDG 2024 masses, σ(m_τ) = 0.09 MeV).** (A) Exact universal seesaw: heavy partner of common mass M_F, light masses m_n = (√(M_F² + 4g_n²) − M_F)/2 with g_n = A(1 + u cos(δ + 2πn/3)); refit (A, u, δ) to the measured masses for each M_F and compare u² with 2; the m_τ that "u = √2 exactly at the g level" predicts from m_e and m_μ. (B) The Gram structure: mirror left- and right-handed zero modes and a positive condensate at three sites give a mass matrix FᵀF; check that its eigenvalues are the squared singular values of the profile matrix F. (C) Chance that three random family sites form a Z₃ ring to E265's tolerance. (D) A budget of three routes.

**Results (computed here).**
- **(A) Data and the exact seesaw.** The measured masses give u² = 1.99998678 (deficit 1.3×10⁻⁵ against 2; one σ from m_τ is 3.0×10⁻⁵, so 0.4σ) and δ = −0.22222 = −2/9 in the ordering (τ, μ, e). The exact seesaw needs u²(M_F) = u²_data + 1.010×10⁻³ × (1 TeV / M_F): a shift of relative size m_τ/M_F, linear in 1/M_F (u² − 2 = +10⁻³, +8.8×10⁻⁵, +4.6×10⁻⁵, −8×10⁻⁸, −1.2×10⁻⁵ at M_F = 1, 10, 17, 77, 1000 TeV). So exact Koide *for the g's* is not exact Koide for the light masses unless M_F is very large.
  - **Conditional lower bound on the partners.** If the circulant of Dirac couplings is exactly Koide (u² = 2 at the g level), the data need M_F = 76 TeV (central), at least 23 TeV at +1σ and 14 TeV at +2σ of m_τ. The E265 range 1 to 20 TeV is out under that assumption (it would need u² off 2 by 4×10⁻⁵ to 10⁻³ at the g level). With M_F = y²·17 TeV, M_F = 76 TeV means y = 2.1.
  - **Prediction of m_τ** from u = √2 at the g level with m_e, m_μ as inputs: 1776.67 MeV (M_F = 10 TeV, −2.9σ), 1776.79 (17 TeV, −1.5σ), 1776.87 (30 TeV, −0.7σ), 1776.930 (77 TeV, 0.0σ), 1776.959 (300 TeV), 1776.9687 (10⁴ TeV, E260's leading-order value 1776.969).
- **(B) Squares for free.** If the right-handed zero modes mirror the left-handed ones and the condensate coupling them is positive and sits at three symmetric points, the mass matrix is FᵀF and its eigenvalues equal the squared singular values of F to 7×10⁻¹⁶ (three-site check). The squares need no heavy partner. What the structure still needs is the symmetric points (Z₃); with reflection symmetry the circulant is real-symmetric and has a degenerate pair, so a third distinct mass needs a flux phase (δ ≈ 2/9 rad) that nothing here supplies.
- **(C) A random medium cannot be the ring.** E265: the Z₃ symmetry must hold to 1.1×10⁻⁵. Two independent spacings of three random sites on a ring each hit 120° to that level with probability about (2×1.1×10⁻⁵)² = 4.8×10⁻¹⁰. The ring must be an exact symmetry of a compact hidden space (an orbifold or a regular hidden lattice), and that symmetry must be exact for the whole medium (it is also the label that forbids μ → eγ, E71, E221).
- **(D) The budget.**

| route | what it costs | what it predicts |
|---|---|---|
| 1. overlap of walls (E290–E293) | three exponents (scale + 2 ratios) = 3 inputs; 14.5 e-folds (1 TeV) to 51.5 (Planck); hidden size rigid to 3×10⁻¹²; 40–150 protected layers; pockets rarer than 10⁻²³ | heavy partners at M₀ ≥ ~1 TeV; no number |
| 2. Z₃ circulant seesaw (E260, E265, here) | u² = 2 (~16 bits), δ ≈ 2/9 (~8 bits), Z₃ exact to 10⁻⁵, mirror L/R to 3×10⁻⁵, common M_F to 4×10⁻⁵; electron lightness a 1.7 % cancellation inside the circulant plus v²/M_F, no exponential | common-mass partners M_F ≳ 23 TeV (central 76 TeV) if the Dirac circulant is exactly Koide |
| 3. plain Yukawas m = y v | y_e = 2.9×10⁻⁶, y_μ = 6.1×10⁻⁴, y_τ = 1.0×10⁻²: three inputs | nothing; technically natural |

**Plain English.**
- **The seesaw version of Koide has a measurable side effect.** The light masses are slightly smaller than the leading-order formula by a fraction m/M_F. If the underlying couplings obey Koide exactly, the heavy partners cannot be lighter than about 23 TeV, and 76 TeV matches the measured masses best. This is a conditional statement about an input, not a derivation, but it is a sharper number than the 1–20 TeV E265 quoted.
- **A mass that is a square comes without a seesaw** if the left and right zero modes are mirror images and the coupling condensate is positive. The symmetric three sites and the phase still have to be given.
- **A random medium cannot hold the ring.** The Koide route needs the three families on an exactly symmetric hidden structure, to 10⁻⁵. That is a regular hidden space, not the random layers of E291. Two exits, two kinds of medium: random layers give exponentially small masses and no pattern; a regular ring gives a pattern, if its symmetry is exact, and no exponential.
- **Nothing here predicts a lepton mass.** u² = 2 stays an input.

**Caveats.** The exact seesaw has one common heavy mass and a Hermitian circulant; E265's tolerances are random-breaking Monte Carlo. The 23–76 TeV figure assumes exact Koide at the g level and takes the PDG m_τ with its quoted error. The Gram identity is algebra, checked on three sites.

**Status:** exact-seesaw shift and conditional M_F **computed here (r299)**; Gram identity **checked**; Z₃ probability **estimated**; budget **summary of E260–E265, E290–E293**. Verdict: **mass by coupling connects to the circulant through the Gram structure, adds a conditional partner-mass bound, and still leaves u² = 2 and the ring as inputs.**

**References:** E260, E265, E266, E290–E293; Berezhiani (1983), Chang & Mohapatra (1987), Davidson & Wali (1987) (from memory).

**Files:** [`r299_seesaw_koide_and_the_budget.py`](r299_seesaw_koide_and_the_budget.py) (about 10 s), results [r299](results/r299_seesaw_koide_and_the_budget.txt), figure ![E294](figures/r299_seesaw_koide_and_the_budget_overview.png)
