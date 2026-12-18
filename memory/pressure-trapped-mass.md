---
name: Mass from trapped energy + medium pressure (E190-E193)
description: Verdict on Shivam's "mass = trapped energy held by the medium's pressure"; read before mass/bag work
---
- Thread 2026-12-14 (block E190-E199 / r195-r204; used E190-E193 / r195-r198; E194+/r199+ free). Files research/E190..E193, r195..r198; folded into THEORY_CURRENT.md.
- Works exactly (E190, E193): bag with false-vacuum medium: M = E_wave + BV = 4BV, wave pressure = B, M ~ B^(1/4) (N x)^(3/4); von Laue, Tolman mass = E, dM/dN = omega, net pressure = -dE/dlnR verified (3D radial, 1+1D evolved: equal fall 0.9999, boost E = gamma M to 4e-4).
- Needs a VACUUM-LIKE pressure (rho+P=0, no rest frame), not a fluid: fluid cavity weight/inertia = 1/(1+1.5 kappa) <= 0.67; MICROSCOPE needs |rho+P| < ~1e-12 B (scaling estimate; E192). Mild extra point against version A, favours B; not decisive.
- Real for hadrons (E191): proton bag with M_p only input: rms 0.88 fm (Z0=1.84) vs 0.84; central pressure 13x below Burkert 2018 1e35 Pa; ~99% of proton mass is not quark mass.
- Dead for leptons: M R_rms >= 1.99 hbar c; electron bag 7.7e-13 m vs limit 2.8e-19 m (LEP Bhabha, arXiv 2506.02450) = 2.7e6 too big; mu 1.3e4, tau 7.9e2 (limit assumed). Ratios 207/3477 need N x ratios 1223/52683. Dark-energy bag (B=rho_Lambda) = 9.6 meV, 56 um: numerology (~6% chance), not point-like.
- Lepton route left: protected zero mode with overlap mass (E70/E71). Not done: 3+1D moving bag, Dirac dynamic bag, E82 cut-off noise on a bag.
- Random-medium scan (r195, 120 media x N=1,3,10,30,60): a SINGLE quantum never forms a bag (0/120); ~3 quanta minimum (smallest M R_rms = 10.4 at N=3). So electron-as-one-trapped-quantum fails even before the size limit.
- Caveats: dynamic model uses a scalar wave in place of a spinor; EP bound is a scaling estimate; mu/tau size limit assumed equal to the electron's, not checked.
- Practical: r195 needs scipy+matplotlib (pip); set OMP_NUM_THREADS=1 (else threads oversubscribe); its random scan takes ~4 min and is cached in results/r195_..._scan.npz (--rescan to redo).
