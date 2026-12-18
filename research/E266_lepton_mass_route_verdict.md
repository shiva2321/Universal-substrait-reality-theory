<a id="e266"></a>
## E266 — Verdict: is there a route from the medium to the lepton masses? Not yet; the target is now one number (2026-12-14)

*Standalone entry (reasoning plus E260–E265 and a census, r271); block E260–E269 / r265–r274 (E267–E269 and r272–r274 free). Thread "Find a route to lepton masses".*

**Question (Shivam, via the coordinator).** Brainstorm new mechanisms inside the medium picture for the electron, muon and tau masses (Higgs-like coupling to the texture, radiative or seesaw hierarchies, Sumino-type cancellation, the Clifford and U(3) structures of the koide_anomaly folder, flavour-symmetry breaking, what neutrino oscillations say about labels), rank them, compute them, and count the look-elsewhere effect.

**Census (r271): how much does each class explain?** 300 000 random mass triples with the lepton spread; each class gets its own natural freedom (O(1) coefficients between 1/3 and 3, a loop factor up to 1/4π, integer charges up to 6). "Bits" = −log₂ of the fraction of random triples the class can accommodate.

| Class | Accommodates random triples | Bits | Real leptons? | Entry |
|---|---|---|---|---|
| Froggatt–Nielsen ladder (integers ≤ 6, one ε) | 98 % | 0.0 | yes | E175, r271 |
| Circulant-square with u free | 96 % | 0.1 | yes | E260, r271 |
| Radiative ladder (tree, 1 loop, 2 loops) | 27 % | 1.9 | yes | r271 |
| Even Z₃ fold ring, any hopping and flux | 14 % | 2.9 | **no** | E173 |
| Uneven fold ring (7 inputs) | 100 % | 0 | yes | E172 |
| Scale-only coupling to texture or clock | 100 % (ratios untouched) | 0 | no | E262 |
| **Circulant-square with u = √2 (Koide)** | **1.2×10⁻⁵** | **16.3** | yes | E260 |
| Koide and the phase δ ≈ 2/9 | ≈ 6×10⁻⁸ (families mine) | ≈ 24 | yes (δ not exact) | E260 part E |

**The ranking of the new routes, with verdicts.**
1. **"Mass = the square of a Z₃-symmetric circulant" (E260, E265): the best target, not a derivation.** It is the only class with content (16 bits, or about 10 after look-elsewhere), it makes the electron's lightness a 2 % window in one angle, it gives the flavour label for free (an exact Z₃ whose charges are the three Fourier modes), and it arises naturally from a left-right symmetric universal seesaw or from mass ∝ (profile height)². But u = √2 (to 7.6×10⁻⁶) and δ ≈ 2/9 are inputs, the symmetry must be exact to about 10⁻⁵, and no profile width that gives u = √2 is a number the medium supplies.
2. **Koide as a statement about the dressed (pole) masses (E261).** A relation fixed at the grain and dressed by QED would miss by 226σ (shift +1.15×10⁻³ at any cutoff). So the relation is naturally an on-shell statement, matching "mass = total trapped energy", or it needs a family-boson cancellation with f = 1 to 0.44 %. This kills the plain UV-Yukawa-pattern route; it does not give a mechanism.
3. **Sumino-type family bosons (E261): open.** The one decisive check is a real one-loop family-boson self-energy; the repository's version is an identity (E51). Needs its own thread.
4. **Radiative and Froggatt–Nielsen ladders (r271): no content.** They accommodate 27 to 98 % of random triples. The leptons fit, so does everything else.
5. **Flavour-symmetry alignment and the "U(3) equipartition" (E263): ruled out as a source of 2/3.** No symmetry axis of the cube or icosahedral group has Q = 2/3 (nearest 0.6); equipartition needs B = −3C among U(3)-unrelated couplings; 2/9 rad is not a rational multiple of π.
6. **Higgs-like coupling to the texture or clock (E262): can set one overall scale at most.** The electron's coupling may differ from a nucleon's by less than 2×10⁻¹⁰ (MICROSCOPE); ratios cannot be read from gravity's fields. Muon and tau at loop level not computed.
7. **Universality (E264): Koide is a charged-lepton fact.** Neutrinos reach at most Q = 0.585 (normal) or 0.50 (inverted) with the measured splittings (Koide would need Δm²₂₁/Δm²₃₁ = 0.0052, measured 0.030); up quarks give 0.89, down quarks 0.74. A mechanism must single out charged leptons; the flavour label must be exact for them and broken at O(1) for neutrinos.

**What this says, in plain English.**
- **We still cannot get the lepton masses from the medium.** Nothing computed here predicts a mass that was not already known. The overall scale, the electron-to-muon and muon-to-tau ratios remain three inputs; with Koide's relation they are two plus one coincidence.
- **But the question has been narrowed to one number.** Of everything tried, only one structure has any explanatory content: the three charged-lepton mass roots are three values of a smooth profile at three symmetric points, with the profile's two-term shape fixed by a single ratio that equals √2 to eight parts in a million. If a principle gives that ratio (and the 2/9 phase), the hierarchy follows without tuning. If not, the lepton masses are inputs, as in the Standard Model.
- **Many popular routes are now ruled out by number:** a ring of equal folds, a pressure bag, knots, a grain-scale pattern dressed by QED, a pattern read from the texture, any symmetric-point alignment, and any universal "three generations" statement.
- **A chance the pair of relations is real remains.** With the families I chose, Koide plus the phase is a roughly 10⁻⁷ to 10⁻⁸ coincidence (a ten times larger family still gives below 10⁻⁶), but neither relation is exact together with the other (the muon would be off by 10⁻⁵), and no mechanism exists.

**What would change this verdict (ordered by value for effort).**
1. A principle that fixes u² = 2. Candidates to test: a self-duality or fixed-point condition (equal weight of singlet and doublet), a sum rule of a profile that gives w² = ln 2 or μ² = 1 + √2 as an equation of the medium, an anomaly condition. Each must also give δ ≈ 2/9 or the electron's 2 % window, otherwise it buys one coincidence with another.
2. The real one-loop family-boson calculation (Sumino-type), which must give f = 1 to 0.44 % with a coupling the medium can supply.
3. A measurement: the tau mass. The prediction is 1776.969 MeV; the PDG value is 1776.93 ± 0.09, and the recent direct measurements scatter within about 0.1 to 0.2 MeV (typed from memory, unchecked). A tau-charm factory at ±0.01 MeV tests the exactness of Koide to about 6×10⁻⁶. Mu3e and μ → eγ test the exact Z₃; vector-like leptons at 1 to 20 TeV test the universal-seesaw reading.
4. Not done: the muon and tau couplings to the medium at loop level (E262), a real 3+1 D ring (E172 is 1D), and neutrino masses from the same structure with a Majorana term.

**Status:** reasoning plus computed results from E260–E265 and r271 (census). Lepton masses from the medium: **no route found**; best-defined target **one amplitude ratio u = √2 in a Z₃ circulant-square**, charged-lepton-specific, with exact symmetry to 10⁻⁵ required.

**References:** as in E260–E265, E170–E175, E190, E191, E220–E223; Koide (1982); Foot (1994); Brannen (2006); Sumino (2009).

**Files:** [`r271_mechanism_census_natural_freedom.py`](r271_mechanism_census_natural_freedom.py) (3 s), results [r271](results/r271_mechanism_census_natural_freedom.txt), figure ![E266](figures/r271_mechanism_census_natural_freedom_census.png); the rest in E260 (r265) to E265 (r270).
