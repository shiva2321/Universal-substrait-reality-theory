<a id="e313"></a>
## E313 — Do atomic-clock Lorentz tests see a rest frame in the medium? (2026-12-14)

*Standalone entry; block E310–E319 / r315–r324. Thread "Mine chemistry for clues about electrons". Revisits E160 (version A's rest frame).*

**Question.** Version A has a preferred frame. The lab moves through it at about the CMB speed (370 km/s). Atomic clocks and resonators look for any direction dependence of the electron's kinetic term at 10⁻²⁰. Do they bound A's electron-versus-light speed difference δ better than the cosmic-ray test (6×10⁻²⁰)?

**Method (r318).** Took the CMB dipole (369.82 km/s toward RA 167.9°, Dec −6.9°) as the lab's velocity through the substrate frame, giving β = 1.234×10⁻³ and Sun-centred components (−1.198, +0.256, −0.149)×10⁻³. Mapped the Yb⁺ 2019 limits on the electron's c_jk, c_TJ coefficients (arXiv:1809.10742, Table 2) to δ using c_jk ≈ δ β_j β_k and c_TJ ≈ δ β_J, and compared with E160's natural leak α/(6π) = 3.9×10⁻⁴ [O(1) factors in the δ ↔ c mapping not tracked].

**Results.**
- **Best bound |δ| < 3.7×10⁻¹⁴** (from c_X−Y with boost factor 6.8×10⁻⁷). Other coefficients give 4.9×10⁻¹⁴ to 2.7×10⁻¹². Ca⁺ (2015) mapped: 3.7×10⁻¹².
- **A's leak is excluded.** E160's floor 3.9×10⁻⁴ is 1.1×10¹⁰ times the clock bound and 6.5×10¹⁵ times the cosmic-ray bound. Agrees with E160: A cannot let the electron differ from light by its natural loop size.
- **Clocks do not beat cosmic rays.** The suppression is the boost: space-space terms see δ only through β² = 1.5×10⁻⁶. Matching 6×10⁻²⁰ would need c_X−Y ~ 4×10⁻²⁶, 4×10⁵ times better than Yb⁺ 2019. An isotropic shift of all speeds is unobservable by clocks; only anisotropy is.

**Plain English.**
- Atomic clocks are among the most precise instruments built, and they agree there is no sign of a preferred direction for the electron. They are still about a million times less sensitive than the highest-energy cosmic rays for this particular question, so they leave the A-or-B decision where it was.

**Status:** mapping and comparison **computed here**; Yb⁺ coefficient values **[checked, arXiv:1809.10742 Table 2]**; Ca⁺ 2015 values and the CMB-frame choice **[typed]**; caveat O(1) factors.

**Files:** [`r318_atomic_clock_lorentz_tests_and_a_rest_frame.py`](r318_atomic_clock_lorentz_tests_and_a_rest_frame.py) (instant), results [r318](results/r318_atomic_clock_lorentz_tests_and_a_rest_frame.txt), figure ![E313](figures/r318_atomic_clock_lorentz_tests_and_a_rest_frame_overview.png)
