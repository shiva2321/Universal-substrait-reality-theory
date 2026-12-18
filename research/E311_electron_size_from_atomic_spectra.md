<a id="e311"></a>
## E311 — How small is the electron according to atoms? (2026-12-14)

*Standalone entry; block E310–E319 / r315–r324. Thread "Mine chemistry for clues about electrons". Revisits E191, E245, E267 and E181.*

**Question.** If the electron had a size, its charge would spread over a small ball and shift the lowest atomic levels. Atoms are measured to enormous precision, so how small must the electron be, and how does that compare with the collider limit (2.8×10⁻¹⁹ m)? Does it say anything about version B's smearing length?

**Method (r316).** Wrote my own Dirac solver for hydrogen-like ions (shooting method, uniform-sphere nucleus). Checks: point-nucleus energies match the exact formula (U⁹¹⁺ 1s −132.279933 vs −132.279934 keV); finite nuclear size for U⁹¹⁺ gives 199.2 eV against about 198 eV in the literature [typed]. Then computed dE/d⟨r²⟩, the shift of the 1s level per extra mean-square radius, for Z = 10 to 92. An electron with rms radius r_e adds r_e² to the nuclear ⟨r²⟩, so measured agreement bounds r_e.

**Results.**
- **Sensitivity grows with Z.** dE/d⟨r²⟩ = 1.0×10⁻⁴ eV/fm² (Z=10), 1.2×10⁻³ (20), 1.6×10⁻² (36), 0.084 (50), 0.41 (66), 1.76 (82), 4.23 (92). Hydrogen: 6.5×10⁻⁹ eV/fm² = 1.57 MHz/fm² (the proton's 0.84 fm gives 1.11 MHz).
- **Bounds on the electron's rms radius.** Hydrogen: <0.16 fm = **1.6×10⁻¹⁶ m** (using the proton-radius spread 0.025 fm² as the uncertainty [typed estimate]; no firm number while the proton radius is argued). U⁹¹⁺ Lamb shift (460.2 ± 4.6 eV [typed]): <1.04 fm = **1.0×10⁻¹⁵ m**. The g−2 rule of thumb δa ~ (m/Λ)² gives Λ > 0.93 TeV, size <2.1×10⁻¹⁹ m, but a chirally protected structure escapes it, so it is not a bound on every model. LEP: 2.8×10⁻¹⁹ m. Atoms alone are about **1000 times weaker** than the collider.
- **The old candidates, again.** The pressure bag (7.7×10⁻¹³ m, E191) would shift hydrogen's 1S by 9.3×10⁵ MHz (10¹⁰ times the 10 Hz measurement error), the closed string loop (3.3×10⁻¹³ m, E245) by 1.7×10⁵ MHz. They are excluded by factors of 2×10³ to 5×10³ in radius by atoms alone, as they are by scattering. The point-defect scale of E267 (2.8×10⁻¹⁹ m) shifts 1S by 1.2×10⁻⁷ MHz, far below the error.
- **Version B.** B's smearing length L enters like an extra ⟨r²⟩ = 3L². So atoms give L < 9×10⁻¹⁷ m (H), 6×10⁻¹⁶ m (U⁹¹⁺), about a thousand times looser than the collider. B's allowed window (10⁻²⁸ to 2×10⁻¹⁹ m, E181) is untouched.

**Plain English.**
- Atoms can tell us the electron is smaller than about a thousandth of a nucleus. The collider already says it is 1000 times smaller still. So atoms confirm but do not improve the size limit.
- They do kill, once more, the idea of an electron as a sizeable bag or loop (those are thousands of times too big). The electron is a point to everything we can measure.

**Status:** solver validated against the exact formula and the uranium finite-size shift **computed here**; hydrogen bound rests on a **typed estimate** of the proton-radius uncertainty; U⁹¹⁺ value, LEP bound and g−2 scaling **[typed]**.

**Files:** [`r316_electron_size_from_atomic_spectra.py`](r316_electron_size_from_atomic_spectra.py) (a few minutes; needs scipy), results [r316](results/r316_electron_size_from_atomic_spectra.txt), figure ![E311](figures/r316_electron_size_from_atomic_spectra_overview.png)
