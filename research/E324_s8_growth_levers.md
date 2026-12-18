<a id="e324"></a>
## E324 — The S8 tension: A's flow sector can only make it worse, and gains a tighter bound; B scatters it at random (2026-12-14)

*Standalone entry; block E320–E329 / r325–r334. Thread "Test the theory on known physics puzzles". Revisits E60 (aether couplings), E210 (bulk-flow excess), E253–E255 (B's ripple).*

**Question.** Weak-lensing and clustering surveys have asked for a few per cent less clumping than the CMB predicts. Does the medium shift the growth of structure, and which way?

**Method (r329).** Linear growth of matter perturbations from z = 1000 in flat ΛCDM (Ω_m = 0.3153), same initial data for every case, so S8 ∝ D(a = 1) at fixed Ω_m.
- **A (Einstein-aether).** Friedmann's constant is G_cos = G_N/(1 + 3c₂/2) while clumping follows G_N in the quasi-static limit (aether-perturbation corrections of order c₁₄ ~ 10⁻⁷ dropped; a full aether perturbation calculation was **not** done). Source term (3/2)Ω_m(a)(1 + ε)δ with ε = 3c₂/2.
- **Texture-wave radiation:** CAMB at ΔN_eff = 0.30 with the other parameters refit along E322's degeneracy.
- **B's ripple:** the zero-mean share of E322 (early part clipped to 0.0087), growth recomputed, 60 histories per α.

**Status of the tension (typed; as retrieved 2026-12-14).** CMB combined (Planck + ACT DR6 + SPT-3G): S8 = 0.836 ± 0.0125. DES Y6 3×2pt: 0.789 ± 0.012 (2.6σ in S8, 1.8σ in the full parameter space; arXiv:2601.14559). HSC + BOSS lensing: 0.8294 ± 0.011. KiDS-Legacy: 0.815 (+0.016 −0.021) [from memory; consistent with the CMB at < 1σ]. eROSITA clusters: 0.86 ± 0.01 (above the CMB). The weighted weak-lensing mean is 0.8116 ± 0.0074, 2.9 ± 1.7 % below the CMB (1.7σ). The tension is smaller than in 2021–24 and is carried mainly by DES (review: arXiv:2602.12238).

**Results (computed here).**
- **Growth sensitivity:** d ln D/dε = 3.7 (matter-era maximum 4.1); ε = +1 % raises S8 by 3.7 %; ε = −1 % lowers it by 3.6 %. Starting at z = 10⁴ instead of 1000 changes this by about 25 %.
- **Direction:** the data want 3 % less growth, i.e. ε = −0.008, c₂ = −0.005. A negative c₂ makes the aether's scalar mode unstable (c_S² < 0, E60). The stable sign (c₂ > 0) **raises** S8: c₂ = 0.01 gives +5.7 % above the CMB value, which is 8.6 % above the lensing mean (about 5σ of its error).
- **New bound on A:** if S8 may not exceed the CMB value by more than its own 1.6σ error, c₂ ≤ 0.0044; taken against the lensing mean, c₂ ≲ 0. That is ~20× tighter than E60's 0.093 and 14× tighter than deuterium's 0.06 (E323). (Conditional on the quasi-static assumption.)
- **Texture-wave radiation (ΔN_eff = 0.30):** σ₈ rises 1.6 % and Ω_m falls 3 % along the degeneracy, so S8 changes by +0.1 %. No help.
- **B's ripple:** zero-mean scatter of S8, rms 2.1 % (α = 0.01) and 5.2 % (α = 0.03). B has no systematic effect (Lorentz invariant, G_cos = G_N) and predicts the CMB's S8.
- The large-scale bulk-flow excess found in E210 (387 ± 28 km/s at 150 Mpc/h, against about 140–170 expected) is a different measurement and is not helped either.

**Plain English.**
- The late-time surveys now lean toward less clumping than the CMB, by about 3 % on average and 5.6 % in the one survey (DES Y6) that is furthest off.
- B predicts exactly the CMB's number, so it neither helps nor hurts. Its dark-energy ripple adds random scatter of a couple of per cent, which is comparable to the tension and is not a mechanism.
- A's rest-frame flow sector can only raise clumping if it is stable, so it makes the tension worse. This gives a new, tighter limit on A's coupling c₂ (≲ 0.004).
- So S8 is another puzzle where the medium offers nothing. The S8 data are also in flux (KiDS-Legacy and HSC agree with the CMB), so little should be read into it.

**Status:** growth integrals **computed here** (numerical ODE, ΛCDM background); the aether growth mapping is an **assumption** (quasi-static; c₁₄ terms dropped); KiDS-Legacy number **from memory**.

**Files:** [`r329_s8_growth_levers.py`](r329_s8_growth_levers.py) (~1 min; needs camb and r327's cache), results [r329](results/r329_s8_growth_levers.txt), figure ![E324](figures/r329_s8_growth_levers_overview.png)
