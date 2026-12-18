# E243 — Does a medium tube match real strings in nature? The hadron Regge slope (r248)

*Date: 2026-12-14. Thread "Test strings as waves in the medium". Standalone entry.*
*Files: [`r248_regge_slope_and_flux_tube_scales.py`](r248_regge_slope_and_flux_tube_scales.py), [`results/r248_regge_slope_and_flux_tube_scales.txt`](results/r248_regge_slope_and_flux_tube_scales.txt), [`figures/r248_regge_slope_and_flux_tube_scales_overview.png`](figures/r248_regge_slope_and_flux_tube_scales_overview.png)*

## Question

String theory began as a theory of hadrons. Do real particles show the spectrum a tube of medium would give, and can the proton's bag (E190–E193) and a string be the same object?

## Prior art

Nambu (1970), Goto (1971); Regge trajectories of mesons (Chew–Frautschi 1961); Lüscher term (1980) and Arvis (1983) for a quantum string between two sources; lattice flux-tube spectra (Lüscher–Weisz 2002; Athenodorou–Teper; arXiv:2411.03435 for the worldsheet axion). MIT bag model (Chodos et al. 1974) for the proton.

## What I computed

**A. Rotating Nambu–Goto string (computed).** Open string with massless ends: J/E² = 0.159155 = 1/(2πσ) for every rotation speed. J = α′M², α′ = 1/(2πσ).

**B. Real ρ–a₂–ρ₃–a₄–ρ₅–a₆ trajectory (PDG masses, typed from arXiv:1807.11003 Table I).** Fit with PDG errors: α′ = 0.8809 ± 0.0011 GeV⁻², χ² = 12.6 / 4. With a 30 MeV error floor for resonance widths: α′ = 0.864 ± 0.022 GeV⁻², intercept 0.49, χ² = 2.8 / 4. So σ = 0.184 ± 0.005 GeV², √σ = 0.429 GeV, about 0.93 GeV/fm. Lattice pure-gauge √σ from the Sommer scale (r₀ = 0.46 / 0.50 / 0.52 fm, typed in) is 0.505 / 0.465 / 0.447 GeV, so data / lattice = 0.85 / 0.92 / 0.96: agreement within 5–16 % (this depends on the r₀ chosen; not computed here).

**C. Quantum correction (computed formula).** Arvis E₀ = σR√(1 − π(D−2)/(12σR²)), Lüscher term −π(D−2)/(24R). For D = 4 it breaks down below R_c = 0.33 fm. The lattice also finds a massive pseudoscalar "worldsheet axion" at 1.85 √σ = 0.79 GeV (arXiv:2411.03435, from the abstract).

**D. Is the tube a thin version of the proton bag? (computed from a simple model.)** Tube of radius ρ with flux Φ inside vacuum energy density B: σ = Φ√(2B). The measured σ needs Φ ≈ 6.2 for B^(1/4) = 145 MeV (flux quantum 2π = 6.28, so the flux fits) but then the tube would be about 1.6 fm wide; lattice QCD sees about 0.35 fm (typed in, from memory). The energy density needed inside a 0.35 fm tube is (370 MeV)⁴, 42 times the proton bag's B. The BPS tube of E240 is also about 2 fm wide. The tension and the bag constant are not one number.

## Plain words

- Real mesons do lie on the straight line a tube of tension σ gives, with σ close (5–16 %) to what lattice QCD finds. This is the one place where "particles are vibrating/rotating strings" is directly true in nature. It is established physics, and it is a tube of GLUON field, not the gravity-and-space medium.
- The proton bag and the string tube are two different energy scales. The medium cannot use one parameter for both.

Status: **established physics reproduced; the one new statement (bag and tube are not one number) is a back-of-envelope model with lattice radius from memory.**

## References

PDG meson masses via arXiv:1807.11003; Lüscher & Weisz, JHEP 0207:049 (2002); Arvis, Phys. Lett. B127, 106 (1983); arXiv:2411.03435. E190–E193, E240.
