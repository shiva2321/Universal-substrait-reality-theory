# E301 — Look-elsewhere and prior test of the size match: worth 0 to 4 bits, nothing against other horizon rules

*2026-12-14 · thread "Test why grain counting fits dark energy" · script r306 (`research/r306_look_elsewhere_and_priors.py`) · results `results/r306_look_elsewhere_and_priors.txt`, figure `figures/r306_look_elsewhere_and_priors_overview.png` · block E300–E309 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question
E300 showed the size match is Λ_obs √V = 0.72 (a pure cosmic number). How likely is a match like that by chance, how many natural formulas would have counted as a hit, and how many bits is it worth against other explanations?

## Plain summary
- **Look-elsewhere.** I took 8 natural cosmic lengths (Hubble radius, age, particle horizon, event horizon, de Sitter radius, V^(1/4) of the cone for the real history and for the Λ = 0 background, Hubble 4-volume^(1/4)) and 12 natural coefficients k from 1/8π to 8π, and asked how many of the 96 formulas Λ = k/L² land near the observed Λ. **5 of 96 (5 %) are within 17 %, 15 (16 %) within 50 %, 21 (22 %) within a factor 2.** The 17 % hits are: k = 2 with the Hubble radius (0.97), k = 2 with the age (1.08), k = 3 with the event horizon (1.11), k = 3 with the de Sitter radius (1.00), k = 4 with the Hubble 4-volume^(1/4) (0.95). A theory free to pick its length and its coefficient from this list hits within 17 % one time in twenty. A 17 % hit by one pair is worth at most log₂(20) = 4.3 bits, and the pair is chosen after the fact.
- **Bayes factors for "Λ = α N/√V", α log-uniform in [1/8π, 8π], N a unit normal variable.** Its probability density at the observed value is 0.175 per decade (0.468 if α is only "about one"). Against a null that spreads log Λ evenly over W decades: **W = 10: K = 1.7 (0.8 bit); W = 30: 5.2 (2.4 bits); W = 122: 21 (4.4 bits)**; with "α about one" the numbers are 4.7, 14, 57 (2.2, 3.8, 5.8 bits). A null that spikes at the Planck value (the usual expectation) would add about 120 decades, but that is the part E300 already explains (age²), so it is not credit for the counting.
- **Against other explanations the size is worth nothing.** Any horizon rule Λ = k/L² has the same density per decade (K = 1). An anthropic estimate (a flat prior on Λ cut where galaxies stop forming; Weinberg 1987, Martel–Shapiro–Weinberg 1998; the observed value is within about a factor of 3 of the middle of that distribution, **recalled, not recomputed**) gives 0.1 to 0.8 per decade, so K(B / anthropic) = 0.2 to 1.7.
- **Chance that a randomly timed observer sees the match for a constant Λ.** The window where Λ_obs √V(t) is within a factor 2 (3) of 1 is 0.83 to 1.77 (0.67 to 2.27) of today's age. For an observer log-uniform in t over 0.1 to 10 t₀ that is **16 % (27 %)**, over 0.01 to 100 t₀ it is 8 % (13 %); within 17 % it is 3.7 % (1.8 %). This is the coincidence problem expressed in time.

## Table
| quantity | value |
|---|---|
| natural (L, k) pairs within 17 % / 50 % / factor 2 of Λ_obs | 5 / 15 / 21 of 96 |
| median log₁₀(Λ_formula / Λ_obs) over the 96 | −0.32 (16–84 %: −1.36 to +0.65) |
| density of model B at the observed value | 0.175 per decade (0.468 if α ∈ [0.5, 2]) |
| K against log-uniform nulls of 5 / 10 / 30 / 122 decades | 0.9 / 1.7 / 5.2 / 21 (bits −0.2 / 0.8 / 2.4 / 4.4) |
| K against any other horizon rule | 1 |
| K against anthropic selection | 0.2 to 1.7 [recalled] |
| P(random observer sees ξ within factor 2), window 0.1–10 t₀ | 16 % |

## Reading
The size match deserves the credit E300 gives it for removing the 122 orders (age²), and no more. As evidence for **counting grains** it is worth zero against other horizon rules and about zero against anthropic selection; against a broad naive null it is 1 to 4 bits. The look-elsewhere penalty alone (5 %) removes most of any "17 %" claim.

## Status of claims
[computed] the table (r306; MC with 4 × 10⁶ draws for the densities). [assumed, stated] the coefficient range [1/8π, 8π], the null widths, the list of lengths and coefficients (mine, 96 pairs). [recalled] the anthropic density per decade.
**Limits:** a different list of "natural" formulas changes the 5 % (it is a count, not a measurement); the Bayes factors depend on the stated priors and are orders of magnitude, not measurements.
