# E231: Can time be read off from change alone? Barbour's timeless mechanics on the real Solar System (r236)

*Date: 2026-12-14. Standalone entry (not merged into `LAB_NOTEBOOK.md`). Block E230–E239 / r235–r244. One of five computations on "time is only a way to measure change" (E230–E234); the verdict is in [E235](E235_time_verdict.md).*

**Files:**
- script: [`r236_ephemeris_time_from_shape.py`](r236_ephemeris_time_from_shape.py) (about 1 min; needs numpy, scipy, matplotlib, astropy, and the DE421 coefficient files from the PyPI package `de421`)
- results: [`results/r236_ephemeris_time_from_shape.txt`](results/r236_ephemeris_time_from_shape.txt)
- figure: ![r236](figures/r236_ephemeris_time_from_shape_overview.png)

**Question (Shivam, via the coordinator).** "Time is not absolute and necessary since it's just a way to measure change for something based on something else in correlation." Test the strong form: if time is only the correlation of one change with another, then the changing *shape* of a closed system should already contain its own time, with no clock supplied.

Labels: **[established]** published · **[computed here]** · **[assumed]** · **[guess]**.

---

## Plain summary (for Shivam)

1. **Yes, in a closed system the shape of the change fixes the time.** I gave a program only the sequence of positions of the Sun and the planets (with the "time" label deliberately scrambled), plus the planets' masses. With no clock, it recovered the time elapsed over 150 years to a rate error of **2 parts in a billion** (10 seconds in 150 years) using the four outer planets, and **8 parts in a billion** (38 seconds) using all eight.
2. **The recipe is old and exact.** For a closed gravitating system with total energy E, the time between two nearby arrangements is dt = √(Σ m·|dx|² / 2(E − V)). It needs one unknown number, E, and the planets' own shape pins E down: it is the value for which Newton's second law holds when you use the recovered time. This is Jacobi's principle (1837), the way astronomers define "ephemeris time", and the core of Barbour's "timeless" mechanics.
3. **A clock is good exactly when it makes the laws simple.** In a toy five-body system, the recovered time follows the true one to 1.5 × 10⁻¹⁰ of the span. A clock that is only 0.1 % wobbly already breaks Newton's second law at the 6 % level; a clock that runs at 1 + 10⁻⁶ breaks it at 2 × 10⁻⁶.
4. **Of the three real clocks I compared, the rotating Earth is the worst.** Over 1962–2026 Earth's rotation lost **1.8 × 10⁻⁸** (36 seconds) against atomic time. The planets' shape clock agrees with the ephemeris time 2 to 8 times better than that.
5. **Honest limits.** This shows time is *redundant* (recoverable from change), not that atomic clocks are checked independently: the ephemeris is itself a fit made with atomic time. It needs a closed system, the mass ratios, and one unit of time (set here by the Sun's GM). And it was done in the inertial frame of the distant stars, which Barbour would also remove.

---

## 1. Method

**The rule (Jacobi / Barbour–Bertotti) [established].** A closed system of N bodies with kinetic energy T = ½ Σ mᵢ vᵢ², potential V and total energy E moves on a geodesic of the Jacobi metric (E − V) Σ mᵢ dxᵢ². Equivalently the elapsed time is

dt = √( Σ mᵢ |dxᵢ|² / (2 (E − V)) ).

The configurations alone (the curve in configuration space, in any parametrisation) give dt up to the unknown constant E.

**The algorithm [computed here].**
1. Input: positions xᵢ on the curve, their first and second derivatives with respect to an *arbitrary* curve parameter σ, masses mᵢ. The parameter is distorted on purpose (in the Solar System, d(true time)/dσ ranges 0.956 to 1.044), so no time information is passed in.
2. For a trial E, compute dt/dσ and integrate to get t(σ). Then compute the planets' accelerations with respect to t and compare with Newton's law, body by body.
3. Choose E to minimise the mean squared relative residual (successive parabola fits; the residual is a smooth function of E).
4. Compare the recovered t with the true time (which the algorithm never saw).

**Data [computed here].**
- **A. Toy:** five gravitating bodies (masses 10, 1, 0.6, 0.3, 0.1), random start, integrated to rtol 10⁻¹³ (DOP853). Curve parameter σ with t = σ + 3 sin(σ/4) + 0.01 σ².
- **B. Real:** the JPL DE421 planetary ephemeris (1900–2050 used, the file runs to 2200), Chebyshev coefficients evaluated at 219 136 curve points. Bodies: Sun, Mercury, Venus, Earth+Moon (one body), Mars, Jupiter, Saturn, Uranus, Neptune, Pluto; masses = DE421's GM values. Checked: the array layout reproduces the DE421 header's initial conditions to 10⁻¹⁶ AU; the barycentre and total momentum come out at 10⁻⁹ AU and 10⁻¹⁵.
- **C. Real clocks:** UT1 − TAI from the IERS tables in `astropy` (1962–2026).

## 2. Results

### A. Toy [computed here]

| Quantity | Value |
|---|---|
| Energy conservation of the data | 3 × 10⁻¹¹ |
| E found from the shape alone, E_fit/E_true − 1 | +8 × 10⁻¹² |
| Largest error of the recovered time, over a span of 60 | 8.8 × 10⁻⁹ (1.5 × 10⁻¹⁰ of the span; shortest orbital period is 2.0) |

Newton's second law tested with different "clocks" on the same states (rms relative residual over four bodies):

| Clock | Residual |
|---|---|
| true time | 0 |
| rate 1 + 10⁻⁶ (a slightly fast clock) | 2 × 10⁻⁶ |
| rate wobbling by 0.1 % | 5.8 × 10⁻² |
| rate wobbling by 5 % | 2.8 |
| a clock driven by the outermost body's speed | 10³ |

### B. The real Solar System [computed here]

| E fitted from | E_fit/E_true − 1 | Rate of recovered time − rate of ephemeris time | Accumulated over 149.8 yr | Wobble left after removing the linear drift |
|---|---|---|---|---|
| Jupiter, Saturn, Uranus, Neptune | −4.7 × 10⁻⁹ | −2.3 × 10⁻⁹ | −10.9 s | 0.10 s |
| all eight planets | −1.6 × 10⁻⁸ | −8.0 × 10⁻⁹ | −37.7 s | 0.10 s |

- **Newton's second law with the recovered time** holds to 10⁻⁸ to 2 × 10⁻⁷ per body (Mercury 7 × 10⁻⁸, Earth+Moon 1.5 × 10⁻⁷, Neptune 1.9 × 10⁻⁷). That is the size of what a Newtonian model leaves out: first-order relativity, asteroids, the Sun's flattening. The fit is not at noise level, it is at the level of the missing physics.
- **How sharply the shape picks E.** With the outer-planet fit, a wrong E by a factor (1 + d) gives a residual of 1.1 × 10⁻⁷ at d = 0 and 10⁻⁸, 1.5 × 10⁻⁷ at 10⁻⁷, 1.0 × 10⁻⁶ at 10⁻⁶, 1.0 × 10⁻⁴ at 10⁻⁴. So the shape fixes the unit of time to about 10⁻⁷ cleanly, and the finer 10⁻⁹ numbers above are limited by the unmodelled relativity.
- The rate offsets (2 to 8 × 10⁻⁹) are the same size as relativistic differences between time scales (TCB vs TDB differ in rate by 1.55 × 10⁻⁸ [established]). I did not model them; I flag the match as plausible, not proved.

### C. Three clocks compared as rates [computed here, IERS data]

| Pair | Rate disagreement |
|---|---|
| atomic time (TT) vs ephemeris time (TDB) | none on average, by definition |
| planets' shape clock vs ephemeris time | 2.3 × 10⁻⁹ (outer four), 8.0 × 10⁻⁹ (all eight) |
| Earth rotation (UT1) vs atomic time, 1962–2026 | 1.78 × 10⁻⁸ (TT − UT1: 33.2 s in 1962, 69.1 s in 2025; the day averaged 1.5 ms over 86 400 s) |

## 3. Interpretation

- **Time is recoverable from change.** For a closed, mass-known system, Newton's laws plus the sequence of shapes contain the time: no clock needed. This is the content of Shivam's idea in its strongest classical form. It was already known to astronomers as ephemeris time (Newcomb, Clemence 1948) and is the technical core of Barbour–Bertotti and Barbour's *The End of Time*.
- **What "time" is, operationally.** The clock that is accepted is the one that makes the laws simple (Poincaré). The rotating Earth was the accepted clock until it was found to disagree with the planets, the Moon and, later, atoms.
- **What it does not do.** It does not show that the unit of time is physical: here the unit comes from the Sun's GM, i.e. from one dynamical constant. It does not remove the arrow: the formula gives |dt|, the direction is a convention (see E230, where the backward clock gives infidelity 0.97, and E24).
- **For the medium [guess, an analogy].** Here the clock rate is not a free field: it is fixed by the shape and by one energy constraint (dt/dσ = √(Σ m|x′|² / 2(E − V))). That has the same structure as the repo's finding that the medium's flow and clock rate are constraint fields, not independent variables (E150 P1/P2, E54). I have not derived the one from the other.

## 4. Honest limits

- **The ephemeris is a fit.** DE421 was fitted to observations time-stamped by atomic clocks and has TDB as its variable. The shape clock agreeing with it shows that Newton + the shape fixes the time scale to ~10⁻⁸, not that atomic clocks have been independently verified.
- **Not truly relational in space.** The positions are in the barycentric frame fixed by distant stars. Barbour's best-matching would remove position, orientation and scale, and then the total angular momentum matters (the real Solar System's is not zero).
- **Closed system.** All the pulls must be inside the system. For a subsystem (one body in an outside field) E is not conserved and the method fails.
- **Newtonian.** Including first-order relativity would likely shrink the 10⁻⁸ floor.
- **The date labels** of the DE421 arrays were checked against the DE header; durations do not depend on them.

## References

- **Jacobi** (1837, *Vorlesungen über Dynamik*); **Barbour & Bertotti**, Proc. R. Soc. A 382, 295 (1982); **Barbour**, *The End of Time* (1999) [established].
- **Clemence**, Rev. Mod. Phys. 20, 129 (1948) (ephemeris time) [established].
- **Folkner, Williams & Boggs**, JPL IPN Progress Report 42-178 (2009) (DE421) [established]. Coefficients from the PyPI package `de421` (Skyfield/jplephem data).
- **IERS** Earth orientation data, via `astropy`.
- Repo: E23/r17 (Page–Wootters, time dilation), E24 (arrow), E150 (no preferred "now" ⇒ λ = 1), E54 (lapse = wave speed).
