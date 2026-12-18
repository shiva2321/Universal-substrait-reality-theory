## E434 — Does the filled-sea gap survive on a random graph? (2026-12-15)

*Standalone entry; r438. Follow-up to E430: the electron as a quasi-hole needs a gap of 4×10⁻²³ of the hopping. Is that gap stable in a disordered, version-B-like medium?*

**Method (r438).** Honeycomb tight-binding lattice (24×24 cells, 1152 sites, Dirac cones) with a sublattice mass Δ as the gap. Two kinds of disorder: random bond strengths (chiral-safe, keeps the two sublattices) and random next-nearest-neighbour hops plus on-site energies (chiral-breaking). Plus a triangle count on a random geometric graph.

**Results (computed here).**
- **Chiral-safe disorder does not move the gap.** With Δ = 0.1 and bond disorder 0, 0.1, 0.3, 0.5, the smallest |E| is 0.1000, 0.1000, 0.1002, 0.1006.
- **Chiral-breaking disorder moves the zero level linearly.** For ε = 10⁻⁴ to 10⁻¹ the shift is 0.012 to 0.036 times ε (log-log slope 0.95), about 1/√N (0.029 for N = 1152): the first-order average over an extended zero-energy state.
- **So protection is an exact symmetry, not an average.** A gap of 4×10⁻²³ survives only if chiral-breaking terms are below about 4×10⁻²³·√n of the hopping (n = sites the mode covers).
- **A random graph is not bipartite.** A random geometric graph (400 points, mean degree 6.8) has 1923 triangles, and a bipartite graph has none. A causal-set or random-graph medium (version B) therefore does not give the symmetry for free; the growth rule must enforce it. Version A's regular lattice can.

**Plain English.** A hole in a filled sea can have a tiny gap, but only if one exact symmetry holds. Random bond strengths are harmless; any symmetry-breaking noise shifts the level by about its own size. On a random graph with triangles the symmetry is absent unless it is built in. That is one extra requirement for B and a small point for A.

**Status:** **computed here** (L = 24 only, exact diagonalisation, 3 to 6 samples per point, honeycomb as the stand-in for a Dirac medium). The triangle count is one graph.

**Files:** [`r438_filled_sea_on_random_graph.py`](r438_filled_sea_on_random_graph.py) (about 1 min), results [r438](results/r438_filled_sea_on_random_graph.txt)
