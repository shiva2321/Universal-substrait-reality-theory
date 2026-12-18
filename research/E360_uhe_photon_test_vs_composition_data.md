# E360 — Candidate A's photon test against today's cosmic-ray composition data

*2026-12-15 · script `r365_uhe_photon_vs_composition.py` · results `results/r365_*.txt` · follows E140, E141 · standalone entry*

## Question (Shivam, via E354 lead 1)
E141 said A's ultra-high-energy photon test is on/off, decided by the proton fraction at 10^19.5–10^20 eV. Use the newest Auger and Telescope Array composition numbers to say whether A survives, dies, or stays open.

## Plain summary
- **Verdict: A is not killed today, and the data cannot kill it yet. Status: open, leaning "survives this test".**
- **Auger's own simulation backs this up.** In Auger's reference scenario (the one that best fits its spectrum and shower-depth data), the photon flux stays below the photon limits *even for an infinitely strong slowdown* (arXiv:2112.06773). So A's η = −0.67 cannot be excluded in that scenario. A only dies in Auger's alternative scenario, which has a sizeable proton component (31 % of the integral above 10^18.75 eV).
- **The newest composition data point toward few protons at the top.** The combined spectrum-and-composition fit gives 0.0 % protons in the highest-energy component (0.2 % in one variant) [arXiv:2211.02857]. The shower-depth data are "compatible with near-zero protons just above 10^19 eV, with at most about 10 % above 10^19.3 eV" [arXiv:2112.06773, sec. 6]. Heavier nuclei grow with energy, and the pure-proton case is ruled out. Hadronic-model systematics are large (Xmax scale ~5–10 g/cm², model-to-model disagreement), so these are model-dependent numbers.
- **What kills A is f_p × φ₁ above about 3×10⁻⁴** (E141). With f_p ≤ 10 %, that needs a pure-proton photon fraction φ₁ above 3×10⁻³, which is in the upper half of the published range (10⁻⁴ to a few %). With the fit value f_p ≈ 0.2 %, it is impossible (needs φ₁ > 0.15, above the 1.6 % photon limit).
- **Odds under my own priors (not data):** if f_p is 0.1–1 %, the chance A is excluded today is about 0.1 %. If f_p is anywhere from 0 to 10 %, it is about 25 %. If Auger's proton-rich alternative is true (10–31 %), it is about 76 %. A photon limit that improves ×3 raises these to 2 %, 58 % and 97 %; ×10 to 18 %, 85 % and 99.9 %.
- **Telescope Array does not help.** TA×4 shower depths are "consistent with protons", but statistics above 10^19 eV are limited and its hadronic model is older (QGSJetII-03). TA's spectrum differs from Auger's (8σ over full apertures, 1.8σ in the common sky band). No proton fraction is quoted.
- **Other cross-checks are weak.** IceCube's neutrino search bounds the proton fraction above 30 EeV only at ≲ 70 % (90 % CL). A source-fit study with Auger shower depths finds the proton part peaking at about 20 % near 20 EeV and negligible near 100 EeV.
- **Nothing in 2025–26 changes this.** AugerPrime's muon detector is still being built (48 of 61 positions deployed, finished end of 2025), and Phase II runs to at least 2035. I found no published photon-limit update above 10 EeV beyond 2022 (limit 1.6 %, 1.2 %, 3.2 % at >10, >20, >40 EeV).

## What I did
Re-used E141's exclusion rule (A excluded if f_GR = f_p·φ₁ exceeds T = 3×10⁻⁴, band 1.5–6×10⁻⁴), plugged in published composition numbers, scanned f_p and φ₁, and ran a Monte Carlo over stated priors (log-uniform φ₁ in 10⁻³–10⁻², f_p ranges above, factor-2 log-normal noise on T). The table and numbers are in `results/r365_uhe_photon_vs_composition.txt`.

## Honest caveats
1. **E141's toy overstates the boost.** Its flux boost B = 53 at 10 EeV is above what Auger's reference scenario allows (B_max ≲ 10–30; E141 noted this). With Auger-calibrated B_max = 10–30 the threshold is looser, 5×10⁻⁴ to 1.6×10⁻³, and A's exclusion chance with f_p ≤ 10 % drops from 25 % to about 4 % today.
2. **Priors are mine.** Only the f_p numbers and φ₁ range come from sources, and the φ₁ range (a pure-proton population) is soft. A proper test needs CRPropa/EleCa runs with the Auger composition and a lorentz-violating photon, which I did not do.
3. **Energy mismatch.** Xmax fractions above 10^19.6 eV rest on few events (the top bin median is near 10^19.7 eV; the fits there lean on the spectrum shape). Absence of protons there is a fit result, not a measured zero.
4. **One more unresolved item inherited from E141:** my transparency onset (|η| ~ 2×10⁻³) vs Auger's quoted edge (0.015). Not relevant at η = −0.67.
5. A still has its own separate problem (E160: one-loop leak 15–21 orders), so "surviving" this test does not rescue it.

## What would decide it
- AugerPrime's muon-resolved composition at >10^19.5 eV: a measured proton fraction of **≳ 5–10 %** (with a standard-size φ₁) plus the same photon limit improved ×2–3 would exclude A. A proton fraction **below ~2 %** would remove the test for A entirely (A would then pass for good here).
- Phase II exposure is only ~2× Phase I by 2035, so a ×2–3 photon-limit improvement is the realistic horizon. A ×10 improvement needs a larger array.

## Status
[firm] Auger's reference scenario does not exclude A at any η. [firm] A is excluded in Auger's proton-rich alternative. [computed] exclusion needs f_p·φ₁ ≳ 3×10⁻⁴ (E141); with f_p ≤ 10 %, φ₁ ≳ 3×10⁻³. [guess] my priors. **Result: A open, not killed; the test now waits on the proton fraction at the top, the number AugerPrime is built to measure.**

## References
- Auger Collaboration, JCAP 01 (2022) 023, arXiv:2112.06773 (LIV bounds; reference vs alternative scenario; sec. 6).
- Auger, arXiv:2209.05926 (photon limits >10, >20, >40 EeV: 1.6, 1.2, 3.2 %).
- Auger, JCAP 05 (2023) 024, arXiv:2211.02857 (combined fit, HE component H 0.0 %).
- Auger, arXiv:2501.01736 (spectrum and composition review; pure proton ruled out, Peters cycle); PoS(EPS-HEP2025)095 (DNN composition).
- Telescope Array, arXiv:2605.19553 (TA×4 Xmax, spectrum tension); Gelmini, Kalashev, Semikoz, arXiv:0706.2181.
- IceCube, arXiv:2502.01963; KM3-230213A paper arXiv:2603.13476 (proton part ~20 % near 20 EeV).
- AugerPrime status, arXiv:2508.08056.
