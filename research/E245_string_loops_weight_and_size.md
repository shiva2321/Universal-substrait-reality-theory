# E245 — Can a closed string loop be a particle? Weight, inertia and size (r250)

*Date: 2026-12-14. Thread "Test strings as waves in the medium". Standalone entry.*
*Files: [`r250_string_loops_weight_and_size.py`](r250_string_loops_weight_and_size.py), [`results/r250_string_loops_weight_and_size.txt`](results/r250_string_loops_weight_and_size.txt), [`figures/r250_string_loops_weight_and_size_overview.png`](figures/r250_string_loops_weight_and_size_overview.png)*

## Question

If particles are loops of string (waves on a line), does such a loop weigh what it should (weight = inertia, E190–E193) and is it small enough to be an electron, muon or tau?

## Prior art

Von Laue / virial theorem for bound systems (⟨∫Tⁱʲ⟩ = PⁱPʲ/E); cosmic-string gravity (Vilenkin 1981: a straight string has no Newtonian pull, only a deficit angle 8πGμ; Hindmarsh–Kibble 1995). Lattice glueball masses (about 1.7 GeV for the lightest in pure SU(3), typed from memory). E190–E193 for the bag, E191 for the lepton size limit.

## What I computed

**A. Straight string from the field profiles of E240 (computed).** E_mag = E_pot to 1e-6 for β = 0.25, 1, 4, so the transverse pressure integrates to zero. With T_zz = −T₀₀, ρ + Σp = 0: no Newtonian pull. For a hadronic μ = 0.184 GeV², Gμ = 1.2e-39, deficit angle 3e-38 rad.

**B. Loops (computed).** Random closed Nambu–Goto loops at rest and moving (closure asserted): ⟨∫Tⁱʲ⟩ = PⁱPʲ/E to 1e-7 to 1e-17 (moving |P|/E = 0.33: 0.107722 against 0.107722). Circular loop at rest: average pressure −2e-16. A loop weighs E/c² on average, like a bag; the instantaneous pressure swings during the cycle.

**C. Size against mass (computed).** Hadronic μ and tube width 0.35 fm (typed in): a thin loop needs M ≥ 2πμw = 2.05 GeV, about the size of a glueball. R₀/w for the hadronic tension: e 0.0002, μ 0.05, τ 0.87, p 0.46. For a lepton the loop must be at least as wide as its tube, giving size ≥ 2πħ/(Mc): electron 2.4e-12 m, muon 1.2e-14 m, tau 7.0e-16 m, against the 2.8e-19 m limit used in E191: too big by 8.7e6, 4.2e4, 2.5e3.

## Plain words

- A string loop weighs what it should on average (weight = inertia), and a straight string pulls nothing. No problem there.
- A loop made only of the particle's own mass-energy has to be at least a Compton wavelength around. That is 1e3 to 1e7 times too big for the electron, muon and tau. It is the same failure as the trapped-wave bag in E191, 3.2 times worse.
- Hadron-sized loops (glueballs) are fine: a flux loop of hadronic tension is about 2 GeV.

Status: **computed; verdict: strings as lepton particles ruled out by size, same as E191.** (The lepton limit relies on E191's 2.8e-19 m.)

## References

Vilenkin, Phys. Rev. D23, 852 (1981); von Laue (1911). E190–E193, E240.
