# E183 — Mass as trapped energy held in by the medium's pressure: an independent soliton check of E190–E193

*2026-12-14 · script `r188_mass_from_trapped_energy_and_medium_pressure.py` · results `results/r188_mass_from_trapped_energy_and_medium_pressure.txt` · figure `figures/r188_mass_from_trapped_energy_and_medium_pressure_overview.png` (about 1 min on one core) · block E180–E189 · cross-check of E190–E193, which a parallel thread wrote at the same time · standalone entry*

## Question (Shivam, via the coordinator)
"The masses could come from the trapped energy and its pressure applied from the medium on them. This could be one more exploration and experiments that could answer."

## What happened to this question
The thread that owns E190–E199 studied the same idea at the same time (rigid and dynamic bag, protons, leptons, which medium can push, fall and boost: E190–E193, r195–r198). I found it only after running my own version. So this entry is **not the first look; it is a cross-check in a different model with a different solver**, and its job is to say whether the E190–E193 conclusions survive. They do. Read E191 for the real-particle checks; read E192 for why the pressure must be vacuum-like.

## Plain summary
- **Yes: the idea works as an exact statement about a trapped wave.** In a field model where the medium has a higher-energy state (energy density B) and a wave is light inside it and heavy outside, the lowest-energy lump is a trapped wave inside a bubble of the high state. Its mass is the trapped wave energy plus the medium's own energy. For many quanta, 3/4 of the mass is wave and 1/4 is medium, and the mass grows like (number of quanta)^(3/4).
- **The pressure balance holds exactly, and gravity sees the right mass.** The trapped wave pushes outward (total +E_wave), the medium pulls inward (total −E_wave), and the two cancel to 10⁻⁹ of the energy. Because the push and pull cancel, the quantity that gravity responds to, ∫(ρ + 3p), equals the mass to 5 digits: the lump gravitates like dust.
- **It does not fix the electron.** A bag of one light fermion whose mass is the electron's would be about a picometre across, 10⁶ to 10¹⁰ times larger than scattering allows (same as E191). And it moves the hierarchy: the medium's pressure scale B would be 9×10⁻⁹³ of the Planck pressure for the electron (2×10⁻⁸⁰ for the QCD bag, 1.2×10⁻¹²³ for the dark-energy scale), so "why is B so small" replaces "why is m so small".

## Method (r188)
- **Model.** A complex field χ (matter) and a real field σ (the medium), L = |∂χ|² − g²σ²|χ|² + ½(∂σ)² − U(σ), U = (λ/4)(σ² − v²)², with λ = 0.5, g² = 9, v = 1 (Friedberg–Lee–Sirlin type; Lee and Pang 1992 review). Outside, σ = v and χ is heavy (mass g v = 3); inside, σ ≈ 0 and χ is light, so the quanta sit in a bubble of the false state with bag constant B = U(0) = λv⁴/4 = 0.125.
- **Solver.** Static, spherical solutions of the field equations with the frequency ω fixed (`scipy.solve_bvp`, four boundary conditions), continued from ω = 1 down to 0.047 in steps of ×0.88, which gives charges Q from 89 to 1.1×10⁷ quanta.
- **Readout.** Mass M, trapped energy ωQ, medium energy, the integrals of the stress ∫T_ii (von Laue 1911: a stable body has zero), the part of it from χ ("push") and from σ ("pull"), the Tolman mass ∫(ρ + 3p) (the mass gravity sees), and dM/dQ against ω.

## Results

**M1. Exact solitons [computed].**
- ∫T_ii vanishes to 2×10⁻¹⁰ to 10⁻⁸ of the energy scale for all 25 solutions (von Laue).
- E_trapped = ωQ exactly [proved] and dM/dQ = ω [proved for a stationary point of energy at fixed Q]: numerically (dM/dQ)/ω − 1 stays between −6×10⁻⁴ and +2×10⁻⁵ over the whole range (a derivative of ln M against ln Q; a first version that differenced M against Q on the log-spaced grid showed a 2 % bias that was the grid, not the physics).
- Push and pull: ∫T_ii(χ)/E_trapped rises from +0.77 (Q = 89) to +0.989 (Q = 1.1×10⁷), and ∫T_ii(σ)/E_trapped is minus the same. The trapped quanta behave like radiation in the integral (∫T_ii → +E_trapped) and the medium pays for it.
- Tolman mass / M = 1.00000 for every Q.
- Large-Q law: M ∝ Q^0.742 (fit over Q > 10⁴), against 3/4 for the thin-wall bag. The ratio numerics/bag falls from 1.211 (Q = 89) to 1.013 (Q = 1.1×10⁷); E_trapped/M rises from 0.721 to 0.7467 (bag: 0.75). The slow approach is the wall's surface energy, which grows like Q^(1/2). At Q = 1.1×10⁷: E_trapped = 5.014×10⁵, E_medium = 1.701×10⁵ (bag volume term and wall).

**M3. What each particle would need [bag formulas exact in the thin-wall limit; the particle mapping is a guess].**

| particle | B^(1/4) | bag radius R (one fermion quantum) | size limit | R / limit | B / B_Planck |
|---|---|---|---|---|---|
| electron | 0.119 MeV | 1.05×10⁻¹² m | 10⁻¹⁸ to 10⁻²² m | 10⁶ to 10¹⁰ | 9×10⁻⁹³ |
| muon | 24.7 MeV | 5.1×10⁻¹⁵ m | 10⁻¹⁸ m | 5×10³ | 1.7×10⁻⁸³ |
| up quark | 0.51 MeV | 2.4×10⁻¹³ m | 10⁻¹⁸ m | 2×10⁵ | 3×10⁻⁹⁰ |
| top quark | 40 GeV | 3.1×10⁻¹⁸ m | 10⁻¹⁹ m | 31 | 1.2×10⁻⁷⁰ |

(E191 quotes the electron radius as 7.7×10⁻¹³ m: that is the rms radius, 0.729 R, same number.) The proton with three quarks and B^(1/4) = 145 MeV gives 1416 MeV against 938 (the original bag fits add a zero-point term; E191 does this properly: size to 4 %).

**M4. The hierarchy restated in pressure [computed from the formulas].** Planck pressure c⁷/(ħG²) = 4.6×10¹¹³ Pa. The electron needs B = 4×10²¹ Pa, the QCD bag 9×10³³ Pa, the dark-energy scale 5×10⁻¹⁰ Pa. A medium whose own cohesion pressure is Planckian gives Planck-mass bags; light particles need B 88 (electron) or 120 (dark energy) orders below it.

**The dark-energy coincidence [guess, numerology].** With B = ρ_Λ = (2.25 meV)⁴ a single fermion bag weighs 9.7 meV and is 54 µm across. Solar splitting √Δm² = 8.7 meV. E191 gets 9.6 meV and 56 µm and gives the probability for a random scale to land this close as 6 %. Not evidence. I also tried N quanta (N = 9 gives 50.4 meV against 50), which is a second look at the same data with the integer picked afterwards: ignore it.

## What this does NOT show
- It is a radial (1D) solver, not the 3D self-consistent solution of E190. It gives no new physics beyond E190–E193; it removes the worry that those results were an artefact of one model or one solver.
- Wave and medium are scalars. A fermion (spin-½) bag needs a Dirac field; E191 uses the MIT-bag boundary condition for that.
- The pressure is not uniform inside the bag for a single standing-wave mode. An early diagnostic that assumed p_in = B point by point was wrong (it gave 7–11 B); I dropped it. Only the integrals (push, pull, Tolman mass) are claimed.
- The size and Planck-pressure rows are guess-level: they assume the real particle is one bag with one B.

## Status of claims
[proved] E_trapped = ωQ and dM/dQ = ω; bag formulas in the thin-wall limit. [computed] everything in M1, M3, M4. [established] Chodos–Jaffe–Johnson–Thorn–Weisskopf 1974 (MIT bag); Friedberg–Lee 1977; Lee–Pang 1992; Poincaré 1906 stresses; von Laue 1911. [guess] the numerology.

## Next
Nothing new from this model. The open items for the idea are E190–E193's: a 3+1 D moving bag, a spinor bag, what sets B (E171), and the effect of version B's discreteness noise on a bag. The last one is addressed (in a first-order, 3+1 D estimate) in E181.
