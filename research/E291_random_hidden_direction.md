<a id="e291"></a>
## E291 — Is a tiny mass natural in a random medium? Yes in a layered (hidden) direction, no in three visible dimensions (2026-12-14)

*Standalone entry; block E290–E299 / r295–r304. Thread "Give the electron mass through coupling". Follows E290 (r295).*

**Question.** E290 gives a mass e^(−M₀d) for a wall pair at a chosen distance. A random medium has random walls. Does a random medium give exponentially small masses without a tuned distance, how many walls does the electron need, and does the same chiral structure work in the three visible dimensions?

**Method (r296).** Walls along the hidden direction at random spacings, alternating handedness L, R, L, R. Neighbouring zero modes couple with t_i = 2M₀ e^(−M₀d_i) (E290); the light masses are the singular values of that chain (a random-hopping chain, Dyson 1953, Fisher 1994/95). (A) Check the chain against the real Dirac operator on random profiles. (B) Scaling of the lightest mass with the number of walls N, for several spacing widths and for an imbalance of the condensate. (C) N needed for the electron. (D) Density of light modes. (E) Census: how often neighbouring light modes match the lepton exponent spacing. (F) Control: random hopping bipartite cubic lattice in three visible dimensions.

**Results (computed here).**
- **(A)** The chain reproduces the Dirac exponents to 0.01 e-fold on random 6-wall profiles.
- **(B) The exponent grows like √N at balance.** Spacing of sd 2/M₀: mean ln(1/E_min) = 20.8, 27.6, 39.7, 54.4, 79.2, 123.6 for N = 64 … 2048 (ratio 5.9 over a factor 32 in N, √32 = 5.7; fit 2.73√N). This is Fisher's infinite-randomness scaling: the lightest mass is an alternating product of overlaps, a random walk in log space. With a net imbalance of the condensate (δ = 0.5) it turns linear in N (0.25 per wall).
- **(C) Walls needed.** Median lightest mass reaches the electron (ln 1/E = 14.5 at M₀ = 1 TeV) at N ≈ 46 walls (hidden length about 180/M₀); the Planck-wall electron (51.5) at N ≈ 413 walls (about 1650/M₀). At N = 64 the chance is 0.71 (TeV); at N = 256, 0.20, and at N = 1024, 0.85 (Planck).
- **(D) Many light modes, not one.** Modes with ln(1/E) above 3 / 6.3 / 9 / 14.5 / 20: 304 / 88 / 46 / 19 / 10 per 1000 walls (a 1/x² tail). A medium that makes the electron light also makes tens of lighter fermions unless N is small.
- **(E) The lepton spacing pattern is not typical.** Neighbouring light modes with x_e − x_μ and x_μ − x_τ within 5 % of 5.332 and 2.822: 0.15 % of random media (1 in 700); within 2 %: 0.03 %. The measured precision is 6×10⁻⁹ and 2×10⁻⁵ on those two spacings, so the real numbers need two wall parameters tuned to that level, about 10⁻¹³ of media.
- **(F) Three visible dimensions: no exponential.** Random-hopping cubic lattice, L = 6 to 16, hopping sd 0.5 to 3: ln(1/E_min) = 1.0 to 1.7 ln V, i.e. the lowest mode falls as a power of the volume. Reaching e^(−51) would take e^30 to e^51 grains.

**Plain English.**
- **A random medium makes exponentially small masses naturally, but only along a layered direction.** The lightest mass is a long alternating product of overlaps, and such products wander in log space: no distance has to be tuned. About 46 walls give an electron-sized mass for a TeV wall, 413 for a Planck-scale wall.
- **The visible three dimensions cannot do this.** There the lowest mode only falls as a power of the number of grains. The exponential needs a hidden, one-dimensional, alternating structure.
- **The same medium also makes many other light fermions, and it does not make the lepton ratios.** The 1 : 207 : 3477 pattern shows up in about 1 medium in 700 at 5 % precision, and at the measured precision it needs tuned walls. So the random medium supplies a hierarchy, not these numbers.

**Caveats.** The chain model neglects next-neighbour overlaps (checked small). The spacing law (an exponential spread above a minimum of 2/M₀) is a choice. The 3-D control is a regular cubic lattice with random hopping strengths, not a Poisson-random grain set. "Light" modes here include modes far lighter than the electron, which a real theory would have to identify with neutrinos or exclude.

**Status:** **computed here (r296).** Verdict: **small masses are natural (log-flat, √N) in a layered hidden direction; three visible dimensions give only power laws; the lepton pattern is typical of nothing in particular.**

**References:** Dyson, Phys. Rev. 92, 1331 (1953); Fisher, PRB 50, 3799 (1994) and PRB 51, 6411 (1995) (from memory); E175, E269, E290.

**Files:** [`r296_random_hidden_direction.py`](r296_random_hidden_direction.py) (about 45 s), results [r296](results/r296_random_hidden_direction.txt), figure ![E291](figures/r296_random_hidden_direction_overview.png)
