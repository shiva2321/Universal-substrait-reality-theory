---
name: Electron medium in 4D (E490-E491)
description: Verdict: one light cone on random 3D mesh holds; no growth rule gives 4D; causal-set fermion not built
---
- Thread 2026-12-16, files E490/E490_electron_medium_4D_verdict.md, r495-r497 (block E490-E499 / r495-r504; used E490-E491, r495-r497; E492-E499/r498-r504 free).
- E490: shared-complex photon + Dirac-Kahler scalar sector on random 3D Delaunay: speed ratio 0.983 at N=1000 (0.976 at 500), closing with N; N=2000 eigensolve too slow (not finished). NOT built: Pauli statistics, doublers, 3D string-net fermion (3D flux is a loop; fermionic charge must be put in), causal-set version.
- E491: growth rules (percolation, frontier-parent, recency window, graph-local branching) never give 4D: collapse to chains, or layered (interval d=1), or inhomogeneous (d drifts 4.2->6.5). "3+1" stays an input; matches E470/E475.
- Next: faster solver (LOBPCG/AMG) for N>=4000; Lorentzian wave check on a sprinkled causal set with fermion; maybe a rule using explicit link-counting feedback.
- Env: cloud needs pip install scipy numba.
