# E580: Is there one forced, testable prediction? Ranking of every candidate (2026-12-16)

Block E580-E589 / r585-r594. Detail for the best candidate is in E581 (script r585).
Rule used: a prediction counts only if (1) a medium rule fixes a number or a sign that GR + Standard Model + LCDM does not,
(2) no free knob can move it by more than a factor of a few, and (3) current or near-future data can check it.

## Plain answer
**No candidate passes all three tests today.** The closest one, A's ultra-high-energy photon test, turned out to depend on two
inputs the theory does not fix: the cosmic-ray proton fraction (known before) and, found in this thread, how strongly protons
share the photon's grain coefficient (new, E581). With a consistent treatment the test is not clean.

## Ranking (forced? / free knob / testable by / verdict)
| # | Candidate | Forced? | Free knob left | Checked by | Verdict |
|---|---|---|---|---|---|
| 1 | A: photons subluminal, eta = -2 beta (a/lP)^2 = -0.67 at 3.15 lP; universe transparent above ~1e18.5 eV (E140/E141/E360) | sign and size yes, once G is counted with Jacobson's N_s | proton fraction at top (not ours); NEW: hadron share kappa (E581) | Auger photon limits (1.6/1.2/3.2 % above 10/20/40 EeV, unchanged since 2022), AugerPrime muon data | Conditional. Needs kappa < ~6e-6 AND protons >= ~5-10 % at 1e19.5 eV. Not clean. |
| 2 | A, all species on the grain (E581): no photo-pion production by protons above ~1e19 eV, so no GZK photons or neutrinos from protons | yes if kappa > 1e-5; natural kappa is 0.03-0.3 | additive-composite assumption | cosmogenic neutrinos (GRAND200k: proton fraction to 5-10 %), photon limits | Forced but degenerate with "no protons". Not testable now. |
| 3 | Even ring for neutrinos: NO, sum 0.0772 eV, lightest 11.5 meV (E272/E473) | no; ring for neutrinos is a guess, only u = 1 predicts | choice p = 2, ring existence | cosmology (0.052 LCDM / 0.092 NH-prior), JUNO, 0vbb | A numerical hypothesis, not a result of A or B. |
| 4 | B: dark energy wanders (E146, E255) | no longer; simple model fails early universe, only constant + ripple (alpha <= 0.01) passes | ripple size | DESI, Euclid | Does not separate A from B any more. |
| 5 | a0 = cH0/2pi, a0 follows H(z) (E400, E530) | no; 1/(2pi) not derived | the whole relation | RAR at z ~ 1-2 | An input, not a prediction. |
| 6 | Wall scale M > 0.1-2.5 TeV, or 30 GeV-3 TeV (E550, E560) | no (bound from a toy) | K, jitter | tau/mu Michel parameters | Bound, no number. |
| 7 | Family bosons >= 3.4 TeV if Koide is exact via Sumino sector (E273, E284) | conditional | alpha_F = 4 alpha | flavour physics | Conditional on an unproven sector. |
| 8 | A flow coupling c2 < 0.004 (E324) | bound | c2 | CAMB fit not done | Bound. |
| 9 | Grain size effects: GW memory, GW dispersion, time of flight, direction-dependent G, LIGO noise (E140, E204) | yes | none | far too small: 14 to 95 orders below reach | Forced but untestable. |
| 10 | Strings, superradiance, black-hole bounce, horizon temperature (E240-E248, E380, E410) | no | | | No A/B signal. |

## What single extra assumption would give a real prediction
* **A:** declare hadrons protected, kappa < ~6e-6 (hadron coefficient |delta_had,2| < ~3e-62 eV^-2, four orders below the photon's). Then E141's test is back: A is dead if protons are >= 5-10 % at 1e19.5 eV with a photon limit improved 2-3 times. No mechanism for such protection is known; the natural size is 0.03.
* **A, other branch:** keep kappa natural. Then A predicts that protons above ~1e19 eV do not lose energy to the CMB by pions (E581 table). The check is cosmogenic neutrinos and photons from protons being absent. A proton-rich top end would reveal it (arrival from > 100 Mpc), but the measured proton fraction there is near zero.
* **B:** nothing sharp. B predicts GR's photon physics. A Lorentz-violation signal anywhere would be against B, but B has no number to offer.
