---
name: Lepton families as knots (E220-E223)
description: Verdict on "e, mu, tau = same trapped energy tied in different knots"; read before more lepton-mass work
---
- Thread "Test lepton families as medium knots" (2026-12-14), block E220-E223 / r225-r227 (E224-E229/r228-r234 free). Origin: Shivam asked if e, mu, tau are energy trapped near a proton; coordinator said no (free leptons same mass; hydrogen binding 13.6 eV is 2.7e-5 of m_e) and proposed same energy in three knots.
- Verdict: knots as SOURCE of lepton masses ruled out; knots as LABELS fine but give no numbers. E223 has the scoreboard.
- E220 (r225, hopfions, Faddeev-Skyrme, axial (m,n), Q=m*n): E(Q)/E(1) = 1.62, 2.29, 2.86, 3.91, 5.64, 7.14, 9.35 for Q=2,3,4,6,9,12,16; fit E~Q^0.81, rms R~Q^0.19, so M*R ~ Q. 207 and 3477 need Q~200..1200 and 3500..52 000 (p=1..3/4). M*R/hbar c = 1025*b (Q=1) vs <=7e-7 (electron), 1.5e-4 (mu), 2.5e-3 (tau) from R<2.8e-19 m; proton is 4.0. i.e. knot action must exceed hbar and the electron's is 1e-6 of it.
- E221 (r226): winding class (p,q) of a fold on a hidden torus, mass = M_P e^-x, y=1/(4x^2) linear in p^2,q^2. Best integer choice for tau 13 sigma off at p,q<=8; leptons rank 25-47% among random mass triples (null = E175). 8 natural patterns miss by x12 to x1e8.
- E222 (r227): x = kappa Q^p, one kappa: best integers Q<=300 give 0.4-1.8% mass error, measured precision is 5e-5; leptons typical (one cell of six at 5%).
- Open, not computed: neutrino oscillations mean a flavour label cannot be an exactly conserved winding; Finkelstein-Rubinstein spin-1/2 for hopfions; non-axial minima (trefoil Q=7 etc. taken from Sutcliffe 2007).
- Non-obvious for reruns: Sutcliffe's energy unit is 1/(32 pi^2 sqrt2) (E_1=1.204), ours is 1/(32 pi^2) so E_1=1.739 (+1.6..2.2% vs published, grid converged). Central-difference or cell-averaged derivative stencils have a checkerboard null mode and the knot "collapses" to E~0; r225 uses a corner-edge stencil. r225 needs jax+scipy, ~17 min (cache results/r225_hopfion_table.json, --reuse re-prints).
