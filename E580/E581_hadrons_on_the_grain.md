# E581: If protons sit on the same grain as light, the "photons 50x brighter" test switches off (2026-12-16)

Script: r585_hadron_sector_photopion.py, output r585_output.txt. Follows E141, E360.

## Question
E141 put only the photon (and optionally the electron) on the grain. Candidate A says all matter is made of substrate waves.
So protons should also have a dispersion term delta p^4, delta = kappa * eta / E_P^2, eta = -0.67 (photon value), kappa = fraction inherited by hadrons.
What does that do to photo-pion production, which makes the UHE photons the test looks for?

## Method
Exact head-on kinematics (60-digit arithmetic) for p + gamma -> p + pi0 with the modified dispersion, minimum over momentum sharing.
Threshold shift used as an additive shift in s (Galaverni-Sigl style) in the CMB photo-pion rate, with a crude Delta(1232) + plateau cross section, inelasticity 0.2, CMB only.
Photon brightness factor B(E) = (A flux)/(GR flux) uses E141's definition and attenuation lengths.

## Results [computed, toy cross section]
* Benchmark kappa = 0: proton loss length 204 / 45 / 29 Mpc at 1e20 / 2e20 / 5e20 eV (E141 typed 130 / 45 / 23), threshold 6.8e-3 eV at 1e19 eV as expected. B(10 EeV) = 66 (E141 53).
* The head-on threshold photon energy rises as kappa |eta| E^3 / E_P^2. Photo-pion production is gone (loss length longer than the horizon) when the shift exceeds a few times 1e-3 eV:
  at 1e20 eV already for kappa|eta| ~ 1e-6.
* B(E_gamma = 10 EeV): 64 (kappa 1e-7), 46 (1e-6), **0.33 (1e-5)**, 1e-10 (1e-4). B = 1 near kappa = 6e-6.
  At 20 EeV: 10, 2, 4e-6; at 50 EeV: 3.7, 1.8, 1e-4.
* So E141's boost needs kappa < ~6e-6, i.e. |delta_had,2| < ~3e-62 eV^-2, four orders below the photon's 4.5e-57.
* Natural size of kappa for a composite proton: if the grain acts on each parton's momentum, the LIV energy is a sum of x_i^3 terms.
  A valence-only estimate (u_v ~ x^-0.5 (1-x)^3) gives kappa ~ 0.035; sea and gluons add. So kappa ~ 0.03-0.3, 3-4 orders above the limit.
* Nuclei are different: for additive nucleons the photodisintegration threshold shift cancels (the same nucleons just move between fragments), so heavy nuclei lose energy as in GR. Only particle-creating thresholds (photo-pion) move.
* Pair production (Bethe-Heitler) is shifted little, since the proton keeps almost all the momentum (shift ~ 3 m_e/m_p times the pion case).

## Meaning
* With a consistent grain, A does not predict "more UHE photons". It predicts **no photo-pion photons or neutrinos from protons above ~1e19 eV**. The two effects (transparent photons, no photon production) cancel: B(10 EeV) ~ 1e-10 at natural kappa.
* The Auger photon-limit test then cannot exclude A through protons. E141's "on/off by proton fraction" is only true if hadrons are protected (kappa < 6e-6), which needs a mechanism not in the theory.
* Existing data cannot exclude A's new branch: Auger's hadron bounds (2112.06773) are upper bounds on positive (superluminal) delta_had; negative values are unconstrained, and the observed flux suppression can come from the sources and nuclei.
* New check in principle: protons above ~1e19.5 eV would arrive from beyond 100 Mpc (no GZK horizon). With the measured proton fraction near zero (E360), nothing to see now. Cosmogenic neutrinos: GRAND200k could reach a proton fraction of 5-10 % (arXiv:1809.04866).

## Caveats (honest)
1. Toy cross section, CMB only, no radio or infrared background, no cascades, no source evolution, no Monte Carlo transport (not CRPropa).
2. kappa from additive parton picture is a model; quark and gluon coefficients could differ from the photon's. That is one more free number.
3. The photon coefficient eta = -0.67 itself still rests on E59/E141 (Jacobson spacing, N_s = 100, scalar beta times 0.8).
4. Pion treated with the same delta as the proton. Rerun with zero for the pion (r586_pion_without_LIV.txt): thresholds identical to 3 digits (the pion carries little momentum at threshold), so this choice does not matter.

## Verdict
The only forced, near-testable prediction of A is not clean once the hadron sector is included. Status: **conditional, not a prediction**. E141's and E360's statement "A is decided by AugerPrime's proton fraction" should be read as "only if hadrons are protected from the grain".
