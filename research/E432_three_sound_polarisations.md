## E432 — Three generations as the medium's three sound polarisations (2026-12-15)

*Standalone entry; r437. Idea: a solid carries one longitudinal and two transverse sound modes; three modes could give three families with mass ratios from the elastic constants.*

**Method (r437).** (1) Isotropic solid: c_L²/c_T² = (K + 4G/3)/G = 2(1−ν)/(1−2ν). (2) Cubic crystal (C11, C12, C44), random stable constants, random direction (200 000 draws): three distinct speeds, mass ∝ c^s with s = 1, 2; count fits to 207 and 3477 (5 %) and Koide.

**Results (computed here).**
- **Isotropic: only two speeds** (the two transverse modes are degenerate), so at most one ratio. 207 needs K/G = 4.3×10⁴ (s = 1) or 206 (s = 2), a near-incompressible solid (ν = 0.49999 or 0.4976); 3477 needs K/G = 1.2×10⁷ or 3476. Both at once is impossible.
- **Cubic, generic direction: three speeds, but huge ratios are rare.** The largest speed ratio in 200 000 draws is 113; none exceeds 3477 (needed for s = 1); 0.4 % exceed 59 (needed for s = 2). Both 207 and 3477: 0 hits for s = 1, 3 for s = 2 (1.5×10⁻⁵), and none passes Koide to 10⁻³. Reaching them needs two near-instability tunings, about 19.5 bits. Five free numbers fit three targets trivially, so a tuned fit would not be a prediction.
- **Structural kills (not computed).** (i) Acoustic phonons are Goldstone modes: ω = ck with zero rest energy, so the three sound branches are massless; a mass needs a gap the elastic constants do not provide. (ii) Three speeds mean three light cones; E = mc² needs one (E80) and gravitational waves vs light agree to ~10⁻¹⁵. (iii) Sound polarisations are spin 0 and spin 1-like, not spin 1/2. (iv) Elastic or solid space is already ruled out (section 7).

**Plain English.** A solid's three sound waves are three speeds, not three masses, and they are massless. Even forcing them to stand in for masses needs a nearly unstable crystal tuned twice, and then the "prediction" has more knobs than targets. Dead.

**Status:** **computed here** (isotropic exact, cubic Monte Carlo); structural points are textbook.

**Files:** [`r437_three_sound_modes.py`](r437_three_sound_modes.py) (about 30 s), results [r437](results/r437_three_sound_modes.txt)
