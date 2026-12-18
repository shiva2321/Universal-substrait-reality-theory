<a id="e221"></a>
## E221 — Can the winding class of a protected fold fix the lepton masses? The leptons are not special (2026-12-14)

*Standalone entry; block E220–E229 / r225–r234. Follows E70, E71, E172–E175. Script `r226`. Part of the thread "Test lepton families as medium knots".*

**Question (Shivam).** "Electron, muon and tau are the different energy trapped around the proton in the space/medium between them?" Free leptons have the same mass in a wire, a beam or an atom, so that exact picture fails. The surviving version (coordinator): the *same* trapped energy folded or wound in three topologically different ways, like one string tied three ways. This entry tests the version where the winding class is only the **label** and the mass is the exponentially small overlap of a pinned spin-½ mode (E70/E71). Does the class fix the masses?

**Method (r226).**
- A spin-½ mode is pinned to a fold and its anti-fold on a hidden rectangular 2-torus with sides a and b. Its mass is m = M_P·e^(−x), x = M·d, d = fold separation (E70 measured slope 1.01, prefactor 1.00 M).
- A fold wound (p,q) times is a closed line of length |v|, v = (pa, qb), with gcd(p,q) = 1. A wall and its anti-wall sit as far apart as the torus allows, d = Area/(2|v|) (E71: wound folds space themselves evenly).
- With y = 1/(4x²) the exponent becomes **linear in the integers squared**: y_i = p_i² A + q_i² B, with A = 1/(Mb)² and B = 1/(Ma)². So the two geometry numbers (A,B), fixed by m_e and m_μ, make one prediction, the tau mass, for every choice of three classes.
- Inputs: the Planck mass (scale) and (A,B) (fitted to e and μ). The choices of (p,q) for the three generations are free integers. Output: m_τ.
- Look-elsewhere test: scan every ordered assignment of distinct classes with p,q ≤ N, take the best, and ask how often a *random* lepton-like mass triple (electron fixed, the other two log-uniform up to the tau; E175's null) does as well (600 triples; 300 for N = 8).

**Results (computed here).**
- Exponents: x_e = 51.528, x_μ = 46.196, x_τ = 43.374 (ratios 0.8965 and 0.8418). m_τ is known to 5×10⁻⁵ in ln m; m_e and m_μ to 2×10⁻⁸.

| classes with p,q ≤ N | classes | ordered assignments | leptons' best miss in ln m_τ | random triples that do as well |
|---|---|---|---|---|
| 2 | 5 | 60 | 6.65 (a factor 770) | 0.99 |
| 3 | 9 | 504 | 0.161 | 0.25 |
| 4 | 13 | 1 716 | 0.069 | 0.33 |
| 6 | 25 | 13 800 | 0.0102 | 0.47 |
| 8 | 45 | 85 140 | 6.7×10⁻⁴ (13 σ of the tau mass) | 0.25 |

- At no N does any assignment come within the measurement precision (assignments within 10⁻⁴ in ln m: 0 of 85 140). The best (N = 8) is e = (1,6), μ = (8,1), τ = (2,7), 13 σ off; the mirror assignment (swap p and q) is the same solution, so every count above is doubled by that symmetry for leptons and random triples alike.
- **Eight "natural" patterns with no integer freedom** (for example generation k ↔ (1,k), (k,1) or (1,0),(1,1),(2,1)) predict a tau between 2.1×10⁴ and 1.7×10¹¹ MeV (one pattern has no solution with positive A, B). The least bad, (1,2),(1,3),(1,4), gives 2.1×10⁴ MeV for the tau (measured 1777): a miss of 2.5 in ln m, a factor 12.
- The leptons' best miss sits at the 25 to 47 % point of the random distribution for every N ≥ 3. **They are a typical random triple.**

**Interpretation, in plain English.**
- **Topology fixes the exponent only if we say which winding each particle has.** That is a free integer per particle. A few dozen winding classes already give a dense set of possible exponents, so some triple always lands close to any target. Random mass sets do exactly as well as the real leptons.
- **Natural choices fail.** If the generations are the simplest windings in order, the tau comes out a factor 12 to 10⁸ off.
- **What survives.** Winding classes are good *labels*: they give a protected count of three (E172) and block flavour-changing decays (E70). They do not give the three numbers.

**Status:** computed here. Generations as winding classes of folds: **label only, predicts no masses (no better than chance)**. Natural integer patterns: **ruled out**.

**References** (from memory): Jackiw & Rebbi, PRD 13, 3398 (1976); Kaplan, PLB 288, 342 (1992); Arkani-Hamed & Schmaltz, PRD 61, 033005 (2000); Froggatt & Nielsen, Nucl. Phys. B147, 277 (1979); PDG 2024.

**Files:** [`r226_winding_class_overlap_masses.py`](r226_winding_class_overlap_masses.py) (about 2 s), results [r226](results/r226_winding_class_overlap_masses.txt), figure ![E221](figures/r226_winding_class_overlap_masses_overview.png)
