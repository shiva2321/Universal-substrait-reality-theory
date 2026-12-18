<a id="e265"></a>
## E265 — "Mass = the square of a Z₃-symmetric circulant": how exact the symmetry must be, and what profile it asks for (2026-12-14)

*Standalone entry; block E260–E269 / r265–r274. Thread "Find a route to lepton masses". Tests the seesaw and the "mass ∝ profile²" realisations of E260's structure.*

**Question.** E260 found that Koide's relation is "√m_k = a(1 + u cos(δ + 2πk/3)) with u = √2", so the physical mass is the square of the eigenvalue of a Hermitian circulant matrix. Two natural origins of a square are (i) a left-right symmetric universal seesaw, m = m_D m_D†/M_F with one heavy partner mass M_F, and (ii) a mass proportional to the squared height of a profile at three symmetric sites of a hidden ring. How exactly must the symmetries behind these hold, and does either origin explain u = √2?

**Method (r270).**
- **A.** Start from the exact structure (u = √2, δ = 2/9). Break it by a relative amount ξ in four ways: unequal heavy-partner masses, unequal hopping to the two neighbours (a non-Hermitian circulant), a random left-right mismatch of m_R = m_L†, and a random Z₃-breaking Hermitian term. Measure the rms change of Q over 400–4000 draws per ξ and find the ξ that keeps it below the measured precision 5.1×10⁻⁶.
- **B.** Profiles on the ring, with all aliased harmonics (n and n + 3 are indistinguishable at three sites): wrapped Gaussian, ring Green's function, von Mises. Solve u = √2 for the width.
- **C.** Scale of the seesaw reading.

**Results (computed here).**
- **A. Tolerances (ξ that keeps ΔQ < 5.1×10⁻⁶):** heavy partners degenerate to **3.8×10⁻⁵**; hopping to the two neighbours equal to **1.5×10⁻⁵**; left-right symmetry to 3.2×10⁻⁵; Z₃ symmetry inside the circulant to **1.1×10⁻⁵**. Each effect is linear in ξ (a single sign-changing amplitude gives the electron the largest sensitivity).
- **B. Profiles.** Wrapped Gaussian of standard deviation w: without aliasing u = 2e^(−w²/2) = √2 gives w² = ln 2, w = 47.7°; with aliasing w = 58.4° (0.49 of the 120° site spacing), w² = 1.039. Ring Green's function with mass μ: μ² = 1 + √2 without aliasing, μ = 1.061 with it. Von Mises exp(κ cos x): κ = 1.406. In every case the profile centre is 12.73° (0.106 of a spacing) from the heaviest site, and the three heights are 1 : 0.2438 : 0.0170 (the squares are the masses). None of these is a number the medium has been shown to supply.
- **C. Scales.** With v = 174 GeV, m_τ = y²v²/M_F gives M_F = y²·17.0 TeV. Direct searches exclude vector-like leptons below roughly 1 TeV (typed from memory), so y_τ ≳ 0.24, with partners between 1 and 20 TeV.

**Plain English.**
- **The structure is stable only if its symmetry is essentially exact.** Both the equality of the heavy partners and the Z₃ symmetry must hold to about one part in 10⁵. A discrete symmetry that is exactly unbroken gives that for free (the mass of the heavy partner then comes from one heavy mode, the same for all three sites). A symmetry that is broken by anything, even slightly, does not.
- **It gives a clean story for the label.** An exact Z₃ whose charges are the Fourier modes is the flavour label: it forbids μ → eγ (E71, E221) and makes the three masses the three eigenvalues of one operator.
- **It does not explain u = √2.** Turning it into a width of a profile gives numbers like w² = ln 2 or κ = 1.41 that have no special status. This is a translation, not a prediction.
- **A side prediction of the seesaw reading, not of the medium:** vector-like partners with one common mass between about 1 and 20 TeV.

**Status:** tolerances **computed here (random-breaking Monte Carlo)**; profile numbers **computed here**; no new relation.

**References:** Berezhiani (1983), Chang & Mohapatra (1987), Davidson & Wali (1987) for the universal seesaw (from memory); E70, E71, E172, E173, E260.

**Files:** [`r270_square_of_circulant_tolerances.py`](r270_square_of_circulant_tolerances.py) (about 20 s), results [r270](results/r270_square_of_circulant_tolerances.txt), figure ![E265](figures/r270_square_of_circulant_tolerances_tolerances.png)
