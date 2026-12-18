<a id="e476"></a>
## E476 — Retry: does a causal set have an area-law count of horizon links? (2026-12-15)

*Script [r482](r482_horizon_molecules_area_law.py), results `results/r482_horizon_molecules_area_law.txt`. Retry of the check that failed in E472.*

### Short answer (plain words)
**One definition out of five reproduces the area law within about 0.05 to 0.07 in the exponent; the other four do not.** So an area-law memory for version B is now *plausible, not shown*, because I picked among definitions after seeing the results.

Counts on flat sprinklings of dimension 2, 3, 4 (N = 200 to 3200), fitted as N^α [computed]:
- **Links between a maximal element of the outside set E and a minimal element of the far side F** (both ends on the boundary; this is the Dou–Sorkin-like "horizon molecule"): α = −6 (counts fall to 0–2, noise) for d = 2, **0.38** for d = 3 (area law 0.333), **0.57** for d = 4 (area law 0.5). The counts are small (29 and 118 at N = 3200).
- Maximal elements of E alone: 0.15, 0.53, 0.65 (hypersurface elements would be 0.5, 0.67, 0.75).
- Links from maximal-E to F or from E to minimal-F: 0.17–0.23 (d = 2), 0.87–0.92 (d = 3), 1.13–1.22 (d = 4): **too steep**; all links across the plane: 1.0, 1.4, 1.6: **volume-like or worse** (E472's result).

### What this means
- The area law appears only when **both** endpoints are boundary elements, which is the right physical idea (a molecule is a link bridging the two boundaries). That makes it a *test of a definition*, not a measurement of black-hole entropy: the horizon here is a flat null plane, not a black hole; no Bekenstein–Hawking coefficient (¼) was computed, and the finite-size exponents carry an uncertainty of roughly ±0.1.
- Look-elsewhere: five definitions tried, one fits. Treat as **encouraging, unconfirmed**.
- For the Page curve (E472): B has a candidate area-law memory; A still has volume capacity unless a cap is added. Nothing here shows information actually leaves.

### Status
exponents **computed here** (flat null plane, finite diamond); coefficient, curved horizon, dynamics **not done**.
