# E235: Time as "a way to measure change against something else": verdict, scorecard, and what it means for A and B (r240)

*Date: 2026-12-14. Standalone entry (not merged into `LAB_NOTEBOOK.md`). Block E230–E239 / r235–r244. Synthesis of [E230](E230_relational_time_real_clocks.md), [E231](E231_ephemeris_time_from_shape.md), [E232](E232_wheeler_dewitt_clock_choice.md), [E233](E233_thermal_time_tolman.md), [E234](E234_counting_clock_noise.md).*

**Files:**
- script: [`r240_time_scorecard.py`](r240_time_scorecard.py) (seconds; reads the result files of r235–r239)
- results: [`results/r240_time_scorecard.txt`](results/r240_time_scorecard.txt)
- figure: ![r240](figures/r240_time_scorecard_overview.png)

**Question (Shivam, via the coordinator).** "Time is not absolute and necessary: it is just a way to measure change of something based on something else in correlation." Test this concretely with the standard relational pictures (Page–Wootters, Barbour, Wheeler–DeWitt, thermal time, counting in a causal set), against clock and time-dilation data, and say what it means for versions A and B. (The "strings are waves" half is a separate thread: E240–E248.)

Labels: **[established]** published · **[computed here]** · **[assumed]** · **[guess]**.

---

## Plain summary (for Shivam)

**Verdict in one line: your idea is right, exact, and already inside the theory, but it cannot be tested apart from ordinary time, so it does not settle A against B. It does tilt the story toward B.**

1. **Time can be rebuilt from change alone, and I did it.** From the positions of the planets only (no clock, scrambled time label) a program recovered the elapsed time over 150 years to 2 to 8 parts in a billion (10 to 38 seconds). Earth's own rotation is 2 to 8 times worse against atomic time (36 seconds over 1962 to 2026). In a toy system the recovery is accurate to 10⁻¹⁰. (E231)
2. **A frozen universe can still show change.** A "universe with no time in it" (total state never changes) gives normal evolution when you ask "what does the system do when the clock reads t?", with error 4 × 10⁻¹⁶. The direction of time is not in it; that comes from the low-entropy start. (E230)
3. **Not every variable is a good clock.** In a toy quantum universe the matter field works as a clock (probability conserved to 10⁻¹⁴); the size of the universe does not, because after the turn-around the universe passes each size twice and the net flow cancels (0 against a gross 50). A clock must change in one direction. (E232)
4. **Heat reads the same clock as atoms.** On a lattice, a thermal state has local temperature T₀/N(x) (N = local clock rate) to 1 %. A medium where only the wave speed changes has no such redshift, matching its failure against the satellite clock data. The real universe agrees: the microwave background's temperature follows the light redshift to β = 0.016 ± 0.012. (E233)
5. **In the causal set, time is literally counting.** A second counted in ticks is stable to about 10⁻⁴⁷ if the measured trend holds (a guess, extrapolated 170 orders); the best clock is 10⁻¹⁶. (E234)
6. **What it does to the A versus B question.** A needs an absolute time that nothing can see, and anything that couples to it must hide below 10⁻¹⁵ (gravitational-wave speed) and 10⁻²³ (species speeds). Relational time removes the *reason* to want such a time but does not make A impossible. B has no such label; its ticks are counted. So B is the more natural home for your idea. The deciding tests are still the same three (ultra-high-energy photons E141, dark-energy steadiness E182, the 3+1 D wave test E181).

---

## 1. Scorecard [computed here + established data]

**(a) What each picture was shown to do.**

| Picture | What I computed | Against data | Verdict |
|---|---|---|---|
| Page–Wootters (E230) | frozen state, clock + system gives Schrödinger evolution, infidelity 4 × 10⁻¹⁶; backward label 97 % mismatch | coarse clock dephases coherence as exp(−ΔE²σ²/2); Sr bound σ_t < 5.2 × 10⁻¹⁶ s; Planck-scale models 6 to 13 orders below | exact; indistinguishable from ordinary time |
| Barbour / Jacobi (E231) | time from shape alone; toy 1.5 × 10⁻¹⁰ of span | real planets (DE421, 1900–2050): rate error 2.3 × 10⁻⁹ (outer four) and 8.0 × 10⁻⁹ (all eight); Earth rotation vs atomic 1.8 × 10⁻⁸ | works; the ephemeris is itself a fit, so not an independent check of atomic time |
| Wheeler–DeWitt (E232) | no t in Ψ; matter clock gives unitary evolution through the turn; size clock fails | quantum delay about 1/(3p²), about 10⁻²⁴² for our universe | consistent; "clock must be monotonic" |
| Thermal time (E233) | T_loc ∝ N^−s with s = +1.000 (covariant), −0.004 (wave-speed-only medium) | T(z) law β = 0.016 ± 0.012 (Luzzi 2015); −0.007 ± 0.027 (Noterdaeme 2011) | same covariance condition as E23; no new constraint |
| Causal-set counting (E234) | longest chain; 2D matches exact result; spread exponents 3D 0.05, 4D −0.02 | 1 s count noise about 6 × 10⁻⁴⁷ (extrapolated, guess) against 4.8 × 10⁻¹⁷ | quiet; geometric floor only |

**(b) How well do data say that "now" is relabelable** (bounds on any absolute-time structure) [established data]:

| Test | Bound |
|---|---|
| Light speed differs between species (ultra-high-energy cosmic rays; Coleman–Glashow) | < 10⁻²³ |
| Cavity/clock anisotropy (frequency) | < 10⁻¹⁸ (Nagel 2015: (9.2 ± 10.7) × 10⁻¹⁹) |
| Gravitational-wave speed vs light (GW170817) | −3 × 10⁻¹⁵ to +7 × 10⁻¹⁶ |
| Time dilation, Li⁺ ions at 0.338 c (Botermann 2014) | γ√(1−β²) = 1 within ±2.3 × 10⁻⁹; Ives–Stilwell |α| ≤ 2 × 10⁻⁸ |
| Gravitational redshift, Galileo 5/6 (Delva 2018) | (0.19 ± 2.48) × 10⁻⁵ |
| CMB temperature redshift, |β| (2σ) | < 0.04 |

These are bounds on departures from "time is only a relabelable measure of change". An absolute "now" that couples to anything must hide below these numbers. (The cavity, Galileo and cosmic-ray rows are carried from E23, E80 and E160, not re-fetched here.)

## 2. Reading for A and B [reasoned; items marked guess]

**Core result (computed):** relational time is not a different theory of clocks. In every formalism tried it reproduces ordinary time up to a clock-noise effect that is 6 to 13 orders below the best measurement (E230) or far smaller (E232, E234). So **no existing measurement can tell relational time from ordinary time, and no relational formalism separates A from B.**

**Link to the theory skeleton.** E150 derived that with "no preferred now" the flow rule has λ = 1 and gravitational waves travel at c. "No preferred now" and "time is only relational" are the same statement in two vocabularies. So the relational view is not a new input; it is the *symmetry* that the working GR-in-medium reading already rests on [reasoned].

**Version A (spatial substrate with a rest frame).**
- Its substrate time t is an extra label that no clock needs: relational time says physics can be written without it. [reasoned]
- It removes the *argument for* A's absolute time. It does not remove A: A can still carry a preferred slicing built from matter (a CMB frame, "volume time", York time), which is itself a relational time, and E150 already has a volume term of exactly that type (b = −a/5, York-time clock).
- It sharpens A's existing cost: the preferred slicing may not couple to any matter or gravity at the level of 10⁻²³ (species speeds, E80/E160) and 10⁻¹⁵ (GW speed). [reasoned]

**Version B (spacetime-random / causal set).**
- Time is the count of ticks along a chain; order (before/after) is primitive, number of ticks is derived. No absolute label exists to hide. [established framework]
- Count noise for a 1 s clock about 6 × 10⁻⁴⁷ (4D trend, 167-order extrapolation [guess]); reaches the clock bound only if the exponent drops below 0.095 (I measure 0.266 ± 0.055).
- B's real costs (matter coupling, dark-energy dynamics E182) are not affected by this.

**Where "time is not necessary" overreaches** [reasoned, supported by E230–E232]:
- You still need *some* subsystem that changes monotonically (E232: the size of the universe fails), and *some* state of low entropy for the direction (E230, E24).
- You need a closed system with fixed mass ratios and one unit (E231).
- The recovered time agrees with atomic clocks to 10⁻⁸ to 10⁻⁹, not 10⁻¹⁸: Barbour's time is a *definition* consistent with the data, not a better measurement.

## 3. Verdict

| Claim | Result |
|---|---|
| Time is a derived/relational quantity, not an extra ingredient | **Supported** (exact in E230–E232; the theory's own symmetry E150) |
| It conflicts with any measured clock behaviour | **No**: all agree within the numbers above |
| It makes a new, testable prediction | **No**: only a clock-noise effect 6 to 13 orders below the best bound (E230); counting noise far lower (E234, extrapolated) |
| It decides A vs B | **No.** It removes A's motivation for absolute time and fits B's structure naturally; A's cost (10⁻²³ decoupling) is unchanged |
| It changes the deciding tests | **No**: still UHE photon proton fraction (E141), dark-energy dynamics (E182), 3+1 D massive/interacting propagator for B (E181) |

## 4. What would change this verdict

- An unexplained loss of coherence in long-lived clock superpositions that grows with the energy gap (the signature of a coarse clock, σ_t of about 5 × 10⁻¹⁶ s or more, E230). The Salecker–Wigner limit for a lone atom as the reference clock (1.7 × 10⁻¹³ s) is already 317× above that bound, so the reference clock has to be heavier than about 2 × 10⁻²⁰ kg (E230); a bound that moves that number is what to watch.
- A preferred-frame signal in any row of the bounds table.
- A causal-set clock measurement in the 3+1 D interacting case.

## 5. Honest limits

- Every computation is Newtonian or non-relativistic quantum (E231, E230), a 1+1 D scalar (E233), a minisuperspace (E232), or flat-space sprinklings (E234). No spin, no gauge fields, no full gravity.
- The real-data comparisons for Barbour time use an ephemeris that was fit with atomic time (E231).
- The extrapolation in E234 is a guess.
- The bounds table is not a likelihood: each row tests a different coupling. I did not verify the PPN α₁, α₂ preferred-frame bounds and left them out.
- No result here depends on whether A or B is right; the A vs B discussion above is reasoning from the computed pieces, not a calculation.

## References

- **Page & Wootters**, Phys. Rev. D 27, 2885 (1983); **Barbour**, *The End of Time* (1999) and Barbour & Bertotti (1982); **Jacobi**, *Vorlesungen über Dynamik* (1866/1884); **DeWitt**, Phys. Rev. 160, 1113 (1967); **Connes & Rovelli**, CQG 11, 2899 (1994); **Bisognano–Wichmann** (1975); **Unruh** (1976) [established].
- **Abbott et al.**, ApJ 848, L13 (2017) (GW170817 speed); **Botermann et al.**, PRL 113, 120405 (2014); **Norcia et al.**, Science 366, 93 (2019); **Oelker et al.**, Nat. Photon. 13, 714 (2019); **Luzzi et al.**, ApJ 814, 12 (2015); **Noterdaeme et al.**, A&A 526, L7 (2011) [measured].
- Repo: E23/r17, E24, E25, E80, E90, E141, E150, E160, E180–E184, E210, E240–E248 (strings thread).
