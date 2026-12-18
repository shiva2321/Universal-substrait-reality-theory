# E450-E453: can the medium give Newton's G? (2026-12-15, scripts r455-r457, results/r455-r457*.txt)

## Verdict in plain words
G is not derived. Every counting route turns "G" into "the grain size a in Planck lengths" and lands at a = 0.6-6 l_P (no hierarchy). The 1e-38 weakness of gravity is then the exponential smallness of m_p a/(hbar c), which needs the grain strong coupling 1/alpha_G = 53.0 +- 1.1 (+-2%) for a factor 2 in G. Nothing here derives that number.

## E451 transmutation (r455)
- SM-only 2-loop alpha_s running with thresholds, m_p = 2.83 Lambda3: 1/alpha_G = 53.02 gives m_p exactly and alpha_s(MZ)=0.1180 (consistency with E330).
- d ln m_p / d(1/alpha_G) = -0.63. Window for m_p within x2: +-1.1 (2%); x10: +-3.7 (7%); x1e3: +-11 (21%). Below 1/alpha_G ~51.5 the coupling blows up before 1 GeV (no proton-like state): the allowed window is one-sided sharp.
- Natural-looking values: 17 pi = 53.4 gives m_p = 0.73 GeV; 16 pi = 50.3 gives a Landau pole; 4 pi^2 *4/3 = 52.6 gives 1.19 GeV; 6 pi^2 = 59.2 gives 15 MeV.
- Look-elsewhere (204 forms p/q pi^e): 2 hit the x2 window, 2.9 expected by chance (0 bits); 7 vs 9.4 for x10. Pure numerology, no evidence.

## E452 counting routes (r456) as a / l_P
1. Sakharov heat-kernel: 1/G = N_eff L^2/(12 pi). SM content N_eff = 25 (Higgs xi=0; 21 conformal; 28 with nu_R), a = 0.75-0.86 l_P. Gauge bosons enter with a NEGATIVE weight, Higgs xi dependence large, and the coefficient is scheme dependent (O(1), sign can flip). Order-of-magnitude only.
2. Area law (Jacobson / entanglement): 1/(4G) = s/a^2, one bit per cell gives a = 1.67 l_P, one nat 2.0, trit 2.1. Same equation as route 1 (Frolov-Fursaev), not independent.
3. Everpresent Lambda: Lambda sqrt(V) = 0.72 (E300). In Planck units with l = l_P the size match is independent of l; the amplitude alpha (free in the model) sets l/l_P = sqrt(8 pi alpha/0.72): alpha 0.01-0.02 gives 0.6-0.8, alpha ~ 1 gives 5.9. (8 pi convention recalled from the E300 note, not re-derived.) So the "dark energy size match" carries NO information about G.
Net: the three agree only on "a is within a factor ~6 of l_P", which is expected from dimensional analysis. Causal-set horizon-molecule counts (Dou-Sorkin) not redone: links across a null plane are boost-infinite per area (recalled, unchecked), so a clean coefficient needs a finite horizon.

## E453 large-number relations (r457)
- Weinberg: (H0 t_P)^(1/3) M_Pl = 60 MeV, m_pi/that = 2.3, m_p/that = 15.7 (in m^3: 13 and 3850). p = 1/2 gives 4.2 meV (rho_L^(1/4) x1.8), p = 1/4 gives 7 TeV (nothing).
- Holds only near today (at recombination the same formula gives 27x higher mass for fixed m_p), a coincidence of epoch like Lambda ~ H0^2 (E300). Random epoch + 3 exponents + 5 mass scales hits within x2.3 with chance 0.47: ~1 bit. Not evidence, no mechanism. Using it to fix 1/alpha_G would give ~52, a 10% "hit" that is the same coincidence again.

## What this changes
- M5 (G is input): stays, but sharper: G -> (a/l_P)^2 (O(1), three routes) x exp(-4 pi/(b0 alpha_G)) (one number, 53.0 +-2%).
- In version A the grain size becomes testable in metres: a ~ 0.6-6 l_P vs the UHE-photon test (E141/E360). In B no independent handle on a.
- Ideas that would actually derive 1/alpha_G: a lattice-gauge fixed point/ crossover scale at the grain, or a grain action that fixes N_eff and the coupling together. Neither is available in the repo; E332 already killed induced couplings.
- THEORY_CURRENT.md is not on the mounted folder copy (only research/E350+ and scripts); change-log line not added there.
