# E490-E491: electron medium in 4D (2026-12-16)

Plain words: two jobs. (1) Can the "fermion = string-net charge" medium share one light cone with light in 3D? (2) Can a simple grain growth rule make a 4D world?

## E490 (part 1): one light cone, 3D random mesh (r497, same code as r428, edges vectorised)
- Shared complex (photon curl-curl and the fermion's 0-form Hodge Laplacian from the same mesh): N=1000 repeats E422: speed ratio 0.983, mode errors 3% scalar, 0.5% photon, anisotropy about 0.1-0.2%. Ratio moved 0.976 -> 0.983 from N=500 -> 1000, i.e. closing as the grain shrinks (a k^2 effect), so one cone comes free from sharing one complex.
- N=2000 shift-invert eigensolve did not finish in the time I gave it (see r497_output.txt if it later completes). Not done: Dirac-Kahler Pauli statistics, doublers, 3D string-net bosonization, a causal-set (Lorentzian) version. None of these was built, so "fermions + light on a causal set in 3+1D" is NOT shown, only the Euclidean-mesh part.
- Known theory point (not tested here): in 3D the Z2 flux is a loop, not a point, so e x m is not a fermion as in 2D; a fermionic charge has to be put in (Levin-Wen string-net / fermionic Z2 gauge theory). So "spin-1/2 from qubits only" is a 2D result.

## E491 (part 2): growth rule for 4D (r495, r496; N=1500)
Families: transitive percolation, m random frontier parents, each frontier element w.p. q, recency window, and a graph-local branching rule (seed + frontier cousins, no geometry typed in).
- Frontier-parent rules (FM, RW) collapse to a chain (d_MM = 1.00, height = N): every parent drags in its whole past.
- FQ and percolation reach d_MM 4.0 only with intervals that are chains (interval d_MM = 1.00): a thin layered world, same fake as E470/E475.
- Local branching: d_MM 4.4-6.1, but first-half vs second-half d_MM drifts 4.2 -> 6.5 (not homogeneous), height 11-43, intervals tiny (almost none with 20-60 elements, none bigger). Not a 4D manifold.
- Reason: a new element's causal past must be a narrow cone, but any graph-local rule merges pasts through transitivity. Locality in space has to come from the order itself, and these rules do not make it.
- Verdict: no simple growth rule gives 4D. "3+1" stays an input. Consistent with E470/E475 (lowest-action posets are layered).

Caveats: N=1500 only, one seed, a handful of rules; absence of success is not proof. Dimension estimator is Myrheim-Meyer on whole poset and on sampled intervals.
Files: r495, r496, r497 + outputs in /mnt/project-files/E490/.
