<a id="e269"></a>
## E269 — Exponential ratios from tunnelling or overlap, and the combined verdict on the point-defect / strain-triple picture (2026-12-14)

*Standalone entry (reasoning plus r274, with E267 and E268); block E260–E269 / r265–r274 (full). Thread "Find a route to lepton masses".*

**Question (Shivam, point 5).** Ratios like 207 and 3477 usually come from tunnelling barriers or overlap integrals between a defect and the surrounding grains, not from simple standing waves. Does that give the lepton masses?

**What was computed (r274).**

**A. The exponents.** Write m = M e^(−x). Differences do not depend on M: ln(m_μ/m_e) = 5.33160 ± 2×10⁻⁸ and ln(m_τ/m_μ) = 2.82243 ± 5×10⁻⁵. With M the Planck mass, x = 51.5, 46.2, 43.4 (e, μ, τ); with M = 10¹⁶ GeV, x = 44.4, 39.1, 36.3; with M the Higgs vev (246 GeV), x = 13.1, 7.8, 4.9.
- An exponential amplifies: a geometry parameter must be known to 6×10⁻¹², 5×10⁻¹⁰ and 10⁻⁶ of itself (e, μ, τ) for x ≈ 50. The differences are not simple numbers (16/3 is 8×10⁴ σ off).

**B. Law and site census.** An exponent x = κ f(n) with f = n, n² (Gaussian overlap) or √n (WKB), integer sites 0 to 7, and free M and κ tests exactly one ratio, R = 1.889. The best of 168 combinations misses by 5 % (√n with sites 5, 2, 1; or linear with 3, 1, 0 at 5.9 %). **80 % of random mass triples fit this menu at least as well as the leptons**, and 35 % fit within 1 % (look-elsewhere factor about 20). Leptons are typical (E222 found the same).

**C. Do the exponents have Koide structure?** Treating x_k = c(1 + u cos(φ + 2πk/3))^p, the amplitude u² runs from 0.001 to 1.1 with the reference scale and law, never near 1/2, 1 or 2. For p = 1 the phase does not depend on M: φ = 0.1107π, 0.4 % from π/9 against a precision of 10⁻⁵. The exponents themselves have no Koide structure (Koide is about √m, not ln m).

**D. Scorecard of the whole picture (E267–E269).**

| Idea | Result | Verdict |
|---|---|---|
| 1. Electron = point defect, mass = stressed cloud | point-like and light (7×10⁻⁷ of the mass inside the size limit); but K must be 10⁻⁴⁶ of gravity's, no spin-½ point defect in a frame field | size solved, mass not |
| 2. e, μ, τ = one defect at three vibration levels | 2×10⁷ levels below the muon; photon decay needs suppression 10⁻¹⁷ to 10⁻²⁸ | label only |
| 3. 3×3 strain triple, 45° lock | circulant form is an identity; isotropic energy to degree 5 gives ≤ 2 distinct masses; 45° is a 5×10⁻⁶ window | Koide stays an input |
| 4. Cutoff after mode three | 3.5 bits; levels do not give 207 and 17 (miss 1.5 to 2.3 e-folds) | an integer input |
| 5. Tunnelling / overlap exponents | one testable ratio, 5 % fit, 80 % of random triples do as well | no better than random |

**In plain English.**
- The picture is a good *way to talk about* what the leptons might be: a point flaw (electron-like) is light and point-like, three principal strains give three values, and exponentials can produce a big hierarchy.
- **But taken together it has about as many inputs as outputs**: scale, the strain's shape-to-volume ratio (u²), its Lode angle, the stiffness K (46 orders below gravity's), and the integer 3. It outputs three masses and Koide. No new number is predicted, and the only part that looks like a prediction (Koide's 45°) is one more input.
- So **the lepton masses are still not derived from the medium.** What this round adds to E266: the point-defect and strain pictures are consistent with the data and with point-likeness, and the open piece is the same single principle as before (why u² = 2, i.e. why volume and shape carry equal weight), now with three translations of it (circulant, singlet/doublet, bulk/shear).

**What would change the verdict (ordered).**
1. A principle for u² = 2 and the Lode angle 12.7° (or δ ≈ 2/9): a duality between the volume and shape parts, or a sum rule fixing the doublet-to-singlet weight.
2. A law of the medium that gives the orientation stiffness 10⁻⁴⁶ of gravity's (or the e⁻⁵¹ exponent of E71) from something else.
3. The one-loop family-boson calculation (E266, step 2) and the tau mass at ±0.01 MeV.

**Caveats.** The census prior is log-uniform on the lepton spread; the menu (168 law/site combinations) is mine. M_ref choices are illustrative. The scorecard summarises E267 and E268 (see their caveats).

**Status:** computed (r274) plus summary. Verdict: **no route; exponentials fit as well as for random triples; the combined picture needs about as many inputs as outputs.**

**References:** E70, E71, E221, E222, E260, E265–E268; Froggatt–Nielsen (1979); Arkani-Hamed–Schmaltz (2000) for overlap-integral hierarchies.

**Files:** [`r274_exponential_ratios_and_combined_census.py`](r274_exponential_ratios_and_combined_census.py) (a few seconds), results [r274](results/r274_exponential_ratios_and_combined_census.txt), figure ![E269](figures/r274_exponential_ratios_and_combined_census_exponents_and_census.png).
