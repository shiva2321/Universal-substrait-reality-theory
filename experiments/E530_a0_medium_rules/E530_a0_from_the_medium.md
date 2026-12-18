# E530: Can the medium make galaxies' a0? (r535, 2026-12-16)

## Verdict (plain)
- No medium rule found that gives a0 and the RAR shape without typing in a number. The scale cH0 is easy; the factor 1/(2 pi) is not.
- Every "horizon temperature" route lands on cH0, 2 pi cH0 or cH0/6, never cH0/(2 pi). Tested against 2696 SPARC points with no tuning of anything but a_s:
  - Deser-Levin thermal inertia (Unruh + de Sitter): natural a_s = cH0 = 6.8e-10; data want 4e-11 (17x lower); scatter 0.145 dex (worse than 0.133).
  - Unruh modes cut off at the Hubble length: needs the cutoff at 268 Hubble radii (natural scale is 270x too high), shape also worse (0.164 dex). Wrong direction.
  - Verlinde/elastic form g = gb + sqrt(a gb): fits as well as the RAR (0.133 dex) with a_s 1.84 x cH0/2pi (about cH0/3.4; Verlinde's cH0/6 is in the band). The coefficient is typed in, not derived.
  - Zero-parameter cH0/2pi RAR stays the best summary (0.92 x, 0.133 dex), as in E370.
- B's Lambda fluctuations cannot act on galaxies: a local cell of size R carries fluctuation energy ~ c^4/(G R^2), which at 10 kpc is 1e8x too large, so B's noise must be one global number (E250-E255). It gives Lambda-like pull, not a0. A's rest-frame and grain-count effects are 1e-5..1e-23 of a0 (E371).
- One new number: the energy density of the a0 gradient scale, a0^2/(8 pi G), is 1/(12 pi^2 Omega_L) = 1.2% of dark-energy density. So a0 is tied to Lambda only through the same cosmic length (age^2) as E300-E306; the 1/81 is not derived.
- Clusters (inputs recalled): RAR with a0 = 1.06e-10 leaves a shortfall of x1.3-x2 in dynamical mass. Known MOND problem; the medium rule would inherit it (needs extra mass such as neutrinos or the DM sector from E390).
- CMB (CAMB, same baryons, same H0): baryon-only gives third-to-second peak ratio 0.51 (LCDM 0.98) and second-to-first 0.77 (0.45). A galaxy-scale a0 rule does nothing at z=1100 (gravity there is not at a0 and a0 is constant for B), so the CMB still needs a CDM-like component. This is the same status as E390.
- Net: a0 is a measured input for both A and B. Idea survives as "a0 = cH0/2pi, unexplained"; does not separate A from B; nothing here can be called a prediction beyond E400's high-z test (a0 constant vs H(z)).

## What would change this
A medium rule where the grains' horizon response carries a 1/(2 pi) from a closed orbit/phase (not from the Unruh temperature), plus a relativistic extension that also gives lensing, clusters and CMB. None found.

Results: r535_a0_rules_results.txt. Cluster inputs recalled, not checked. Not done: lensing, EFE on dwarfs, wide binaries.
