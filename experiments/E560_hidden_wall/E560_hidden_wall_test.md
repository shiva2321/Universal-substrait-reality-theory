# E560: Hidden wall test (light cone + light electron + left-only weak force), 2026-12-16
Scripts r560-r566 with outputs in this folder. Block E560-E569 / r560-r569 (E567-E569, r567-r569 free).

## Plain verdict
The hidden wall survives as a MODEL (one wall pair gives a light electron and a chirality-protected weak coupling on a clean 3D x layers medium). It does NOT yield a testable prediction. Three things break the stronger claim:
1. Random 3D disorder adds a chirality-leak FLOOR ~0.4 x jitter^2 (r562) that does not shrink with the wall mass. Jitter 0.05/0.10/0.15/0.30 gives eps_R = 9e-4/5e-3/1e-2/2e-2, same for 4^3 and 5^3 boxes, while the clean medium gives 1e-7 at the same wall mass. So (m/M)^2 is only reached if the 3D medium is regular at the wall scale. Fine-mesh limit not tested (r563: lowering the 3D Wilson term brings in doublers/bulk modes, E0 jumps to 1e-2, inconclusive).
2. K in eps_R = K (m/M)^2 is not a number. eps_R = c * exp(2 kappa w) * E^2 with w = width of the weak-field region around wall A (r560). K = 4e1 (w=1), 5e3 (w=4), 1e10+ (w=16); kappa 0.2-1.7 changes it too. The old K=5.5e3 was one choice of w=4 at kappa 0.8.
3. One light cone is NOT free (r564, r565). Wall-mode speed / scalar-wave speed on the same graph is 0.33-0.69 depending on wall mass profile (0.49 at the standard wall); disorder moves levels by 5-25% and splits the scalar shell. Matching the photon speed needs the fermion and boson built from one shared operator (as in E422), not from the wall.

## What is solid (clean 3D x L=26 layers, 4^3, r561)
Light zero-mode pair: E = 1.1e-3, 2.3e-4, 4.1e-5 for D = 8, 10, 12 (exp(-0.8 D)), 4-fold degenerate. eps_R/E^2 = 42 (w=1), matches 1D. Chirality right by construction (gamma5 from the hidden-direction term).

## Data bounds (fetched today; electron has no decay test)
PDG RPP2024 tau review (95% CL): |g^V_RR| < 0.17 (tau->e), < 0.18 (tau->mu). PDG RPP2020 muon decay (90% CL): |g^V_RR| < 0.017, Q_RR+Q_LR < 8.2e-4. r566: M_min = m sqrt(K/eps_max):
- K=40: 67 GeV (tau weight), 24-40 GeV (muon)
- K=5.5e3: 775 GeV (tau), 270-460 GeV (muon)
- K=1e5: 3.3 TeV (tau), 1.2-2 TeV (muon)
Tau is the strongest, muon second. Bound is 30 GeV to a few TeV depending only on the unknown K, i.e. on the width of the weak field.
Predicted leaks at M=1 TeV: electron 1e-11..1e-9, muon 5e-7..6e-5, tau 1e-4..2e-2; mass^2 ratios tau:e 1.2e7, mu:e 4.3e4 (fixed).

## Testable prediction? No.
Only a lower bound on M with a prefactor uncertain by 4 orders, plus a floor from disorder that is not mass-tied. A real test needs eps_tau >~ 1e-2 (M <~ 115 GeV for K=40, 1.3 TeV for K=5.5e3); above that the leak is far below any Michel-parameter reach. Not claimed. Also not done: electron bound, 4D vs 3+1 bulk mismatch (E490), orientation input for B, SU(2), Higgs.
No A/B split. Numerology guard: no number was fitted to data here.
