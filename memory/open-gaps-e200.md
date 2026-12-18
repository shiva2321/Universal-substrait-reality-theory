---
name: Open gaps verdicts E200-E204 (2026-12-14)
description: Verdicts on dark energy, quark thirds, EM forces, Born rule/signalling, GW memory; read before reopening these
---
- Files: research/E200-E204_*.md, scripts r205-r210 (all standalone, in research/). Summarised in THEORY_CURRENT.md (sections 0, 1, 4, 5, 7, 8, 9).
- E200 dark energy (r205, Klinkhamer-Volovik q-theory): removes the 10^123 mismatch (any bare constant, checked 0-1000) IF the medium has P=0 (assumed, not derived). Leftover is dust-like (q=+0.50 vs measured -0.55, ~10 sigma); start disturbance must be ~1e-14 (extrapolated) or radiation era breaks. Not dark energy. Only live Lambda idea left = version B everpresent Lambda (E140).
- E201 thirds (r206): Z_N-modulated chain gives exact 1/N kinks (N=3: 0.33287, 0.2% from 1/3); free phase gives any fraction, so a Z3 lock is required. Sympy anomaly cancellation gives Q_u=(Nc+1)/2Nc, so thirds = 3 colours. The 3 is an input (same as E172 winding 6).
- E202 forces (r207): flow-source (Bjerknes) forces attract like with like = gravity sign, so EM needs a separate flux channel. Cubic Gauss-law flux Monte Carlo: +/- pair attracts entropically, K=1.094+-0.030 vs vacuum 1.110, chi2 46/29 vs 720/27 for no force (only 4 chains: rough errors; like charges not simulated). alpha, SU(2), SU(3), parity open.
- E203 quantum (r208, r209): pilot-wave flow relaxes to Born rule (16 modes H falls x10 in 4pi, 25 modes x115, 4 modes x1.2); equilibrium control signal 0.0146+-0.0030, non-equilibrium 0.075 falling to floor as H falls. dt 0.01 was too coarse for kicked trajectories (error 2x floor); 0.004 fine. Needs preferred frame (E80 cost, favours A).
- E204 GW memory (r210): lost only to a restoring/mass term (J0 then Yukawa), friction only delays it (diffusive); reach gains over m_g bound: LIGO none, ET x2, LISA x190, PTA x2e4; cannot separate A from B ((ka)^2 <1e-42). LVK GWTC-4.0 stack SNR 0.9, ~166 events needed (E120's 45 was optimistic); NANOGrav 15yr no detection.
- Not covered by this thread (other threads own them): version B, particle masses, Shivam's mass-from-pressure idea.
- Dependencies: pip numpy scipy sympy matplotlib numba. r207 (~10 min) and r208 (~30 min, 1e6 particles) cache to results/*_data.npz; use --replot. r209 ~9 min.
