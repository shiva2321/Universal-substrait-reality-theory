# E590: brainstorm of the four puzzles (Shivam's ideas + grow/relax test)
Date 2026-12-16. Scripts r595-r599 in this folder. Used E590/r595-r599; E591-E599/r600-r604 free.

## Verdict in one line
No idea gives a number the medium FORCES with no free knob. Two are real, checkable yes/no tests (a0 vs redshift, m_e/m_p near strong gravity); both are tests of an input, not predictions. Grow-then-relax did NOT pick a dimension.

## 4. Dimension (z=6 Maxwell rigidity, grow-relax) -- r595-r598
- Vedic grow-then-relax (r595-r597, graph only): attach k nodes, then triadic/clustering rewire. Random attach stays small-world (radius 6-8 at N=3000: no finite dimension). Clustering relax collapses to hubs (radius 2). Degree-preserving relax: k=2 gives d~3.3 but k>=3 stays unresolved (window too short). No value stable against k. **Not a dimension selector** (inconclusive at N<=3000, weak fit window; stated as a limit).
- z=6 Maxwell idea (r598): Maxwell counting z=2D is exact for central-force nets, but z=6 <=> D=3 only if you already put z=6. Put grains in 4D with ~z 3.7-7 springs, relax 20 cycles: PCA eigenvalues stay [3.9,3.9,3.8,3.7]. **No collapse 4D -> 3D**; a floppy net just stays floppy.
- Measurement warning: the 4D z~7 graph (N=4000) reads d_H=2.99 and d_S -> 3.0 at t~128. So "d_H,d_S ~ 3 at N~1e3-1e4" does not prove 3D. Finite-size reading is ambiguous.
- Small-step drop of d_S to 1-2 happens on a plain cubic lattice too (1.56 at t=1 -> 3.0). Generic discreteness, not a medium prediction.
- Not built: wave-load pruning (Huygens/knot) rule. Argument (2D has wakes, 4D unties knots) is a known anthropic-type selection, not a growth rule. One time direction = causal order: fine, an input in B.

## 3. Galaxies (a0 ~ cH(z)/2pi, EFE, wide binaries) -- r599
- cH0/2pi = 1.04e-10 (H0 67.4). If a0 ~ H(z): BTFR zero point shifts -0.12 / -0.25 / -0.48 / -0.54 dex at z=0.5/1/2/2.3 (lower baryonic mass at fixed v). Ubler+2017 (KMOS3D, arXiv 1703.04321): stellar TFR no evolution z 0.9-2.3; baryonic TFR zero point goes UP with z (gas rich). Opposite sign to the H(z) prediction. (I read the abstract only; sample small; a0 const stays fine.) With E400 (Milgrom 2017): a0 ~ H(z) is disfavoured, constant a0 ok. Number not forced either way.
- EFE: follows from any rule where pull depends on TOTAL acceleration (nonlinear, QUMOND-like). A consequence of "pull follows acceleration" (E370), which is an input. Not forced by the medium. Wide binaries: E-memory says Newton favoured (2602.24035), so the 15-20 % boost is under pressure.

## 2. Dark energy -- r599
- Rate: Vdot=3H V=A c is an identity: grains per Planck tick = A_H/lP^2 = 9.06e122 = 4 x horizon entropy (2.27e122 nats). Per grain per tick 3.5e-61. Nice link, no content: it restates H0.
- 1/sqrt(N) noise: (lP/R_H)^2 = 1.4e-122 vs rho_L/rho_P = 1.2e-123 (x12 off; E300 handles definition of V). Size only; E250-E255: no dynamics fits.
- l_L = (hbar c/rho_L)^(1/4) = 88 um. Eot-Wash 2020 (arXiv 2002.11761): Newton fits 52 um-3 mm; gravity-strength Yukawa excluded for range < 38.6 um. So an order-one deviation at 85 um is excluded by >2x in range; only alpha << 1 survives. Medium gives no reason for coupling strength: no forced number. (Exact alpha limit at 85 um not read.)
- "drift w(z)" and "faster void expansion": B gives const + small noise (E255); void-ISW not computed here.

## 1. Electron
- Wrong physics fixed: ln(m_p/m_e)=7.515 is the PROTON-to-electron ratio; m_p is QCD (dimensional transmutation), so d/xi=7.5 mixes two origins. For the medium the relevant ratios: ln(m_e/v_EW) = -13.08, ln(m_e/M_Pl) = -51.5 (E550). Exponential overlap just moves the hierarchy into d/xi (E290): one number from one number.
- Shift of m_e/m_p near strong gravity: if d/xi responds to potential with strength eps, k_mu = (d/xi)*eps. White dwarfs (Bagdonaite+2014, arXiv 1409.1000): GD133 -2.7+-4.7e-5, G29-38 -5.8+-3.8e-5 => k = -3.9+-6.8, -4.2+-2.7. So |eps| < ~1.5 (d/xi 7.5), <~1 (13), <~0.3 (51). eps is free. Yes/no test real, strength not forced. In a medium where all lengths scale together, d/xi is fixed and the shift is zero.
- Koide for neutrinos (r599): with measured splittings, Q ranges 0.333-0.581 (NO) and 0.333-0.498 (IO). **Q=2/3 is impossible for neutrinos.** So "same lattice symmetry gives Koide for neutrinos" is dead as stated. (Koide itself: E280-E288.)
- 3 copies from a finite shallow well / 3 principal axes: no integer-fit or rule (E510, E267). Axes: 3 axes of a stiffness tensor are not 3 masses; random graph has no axes.

## Ranking by "forced + testable" (best first)
1. a0 vs z (BTFR/JWST kinematics): clean yes/no for horizon-temperature a0 (disfavoured), not a forced number.
2. m_e/m_p near white dwarfs: bound on eps; zero if all lengths scale.
3. 85 um gravity: alpha free, mostly excluded for order-one.
4-. Everything else restates an input.

## Limits
Dimension runs N<=4000 (finite size); grow-relax rules tried: 3 (not exhaustive); high-z numbers from abstracts, not tables; eps/k mapping is a toy.
