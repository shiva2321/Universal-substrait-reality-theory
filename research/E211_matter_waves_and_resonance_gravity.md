<a id="e211"></a>
# E211 — Matter bumping and resonating in the medium, resonance as gravity, and a pond that never settles (r218)

*Date: 2026-12-14. Standalone entry (new files only), follow-up to E210, not yet merged into `LAB_NOTEBOOK.md`. Thread block E210–E219 / r215–r224.*
*Files: [`r218_matter_waves_and_resonance_gravity.py`](r218_matter_waves_and_resonance_gravity.py), [results](results/r218_matter_waves_and_resonance_gravity.txt), [figure](figures/r218_matter_waves_and_resonance_gravity_overview.png). Runs in seconds (numpy, scipy, matplotlib).*

## Question (Shivam's words, shortened)

"The CMB is because of the Big Bang. But the movements and the restlessness come from what happened after: the trapped energy that created matter, and the energy that resonates and bumps and exerts force and pressure on the medium. That creates tiny waves that make matter move. When two bits of matter come close enough they start to resonate, and the gravity effects happen. When we scale this up, stars and other things affect the medium on their own scales, with lasting effects, and over the years that makes the medium restless."

Then: "It is like a body of water. With constant disturbances it never sits still, and when the disturbances stop it takes a while to become still while the energy and effects dissipate."

## The short answer, in plain words

- **The CMB part is agreed.** E210 found the same thing: the CMB is a relic of the first stirring.
- **Matter does bump the medium and make waves. The waves are real but very weak.** Orbiting and jostling matter radiates almost nothing; only mergers of compact objects matter. The waves we measure move matter by at most a few km/s in the most generous reading (and by 4×10⁻⁶ m/s at the nanohertz frequencies where they are measured).
- **Resonance can imitate gravity, but it cannot be gravity.** A classical fluid with pulsating bodies gives a 1/d² attraction when they pulse in step (the Bjerknes force). That is a real, checked result. But the sign follows the phase, the law only holds closer than a wavelength, and the pulsation must radiate. The Sun would radiate away its mass-energy in about 15 years if its own pulsations made its gravity.
- **Pressure of matter on the medium is real, and already in the theory.** It is a static effect (the clock-rate equation is sourced by ρ + 3p, E54), not a wave.
- **The pond picture is half right.** The medium does stay disturbed for a very long time, but not because of slow friction. It has almost no friction, and no shore. Waves never settle; they spread and thin out with the expansion. The record that remains is the measured background, and its size is what E210 gave.

## Results

### W. Waves made by moving matter

Gravitational waves are the medium's texture waves (E56, E60). Power from two bodies in orbit (Peters 1964): P = (32/5) G⁴ (m₁m₂)²(m₁+m₂) / (c⁵a⁵) × f(e).

| System | Power into the medium |
|---|---|
| Earth around the Sun | 196 W |
| Jupiter around the Sun | 5.3 kW |
| Hulse–Taylor binary pulsar | 7.4×10²⁴ W (matches the measured decay, E53) |
| GW150914 merger, at its peak [typed] | 3.6×10⁴⁹ W (for about a tenth of a second) |

How fast can waves move matter? Free masses in a wave of strain h change their separation by hL/2, so the relative speed cannot exceed about h c.
- **Measured** nanohertz background (rms strain 1.3×10⁻¹⁴): at most **4×10⁻⁶ m/s**.
- **Ceiling** from the most gravitational waves BBN allows (Ω_gw < 3.7×10⁻⁶): the ceiling reaches the observed 370 km/s only for waves as long as the Universe itself (f ≲ 1.3×10⁻¹⁸ Hz). There the CMB tensor limit (r < 0.036 [typed]) gives at most **2.6 km/s** [rough].

So the waves from matter are real, and they cannot be what moves galaxies at 370 km/s. (Gravity's pull does that, E210.)

### B. Resonance as gravity

**The model.** A body whose volume pulses, V = V₀ + a cos(ωt + φ), in a fluid of density ρ. Close to it the fluid is effectively incompressible and the pressure is p = ρV̈/(4πd). A second pulsing body feels, averaged over a cycle,

  **⟨F⟩ = −ρ a₁a₂ ω² cos(φ₁ − φ₂) / (8π d²)**   (negative means toward the other body).

This was checked numerically (agreement to 6 digits at 0° and 180°, zero at 90°). Setting each volume amplitude proportional to its mass (a = κm) gives exactly Newton's law with G = ρκ²ω²/(8π). So resonance *can* mimic gravity. This is the classical Bjerknes hydrodynamic analogy of gravity, and the reason it deserved a test.

**Three costs.**

1. **The sign follows the phase.** Two oscillators with natural frequencies 1 and 3, driven at a frequency between them, move in opposite phase and **repel** (cos Δφ = −0.99). If a fraction q of matter resonates above the drive and 1−q below, the average attraction is (2q−1)² of full strength (0.25 at q = 0.25, zero at q = 0.5). Real matter resonates from 10⁻¹⁵ rad/s (galaxy orbits) to 10²¹ rad/s (nuclei). A driver in the middle makes gravity partly repulsive. Universal attraction needs the drive below all of them, which is quasi-static.
2. **Range.** The 1/d² form holds only for d ≪ λ = 2πc/ω. Gravity is tested from 5×10⁻⁵ m to planetary distances, so ω ≲ 4×10⁻⁴ rad/s at 30 AU, ≲ 6×10⁻¹² rad/s at 10 kpc (with dark matter in the fit).
3. **Radiation bill.** A pulsing body radiates P = ρa²ω⁴/(8πc_s). With the gravity condition this becomes **P = G m² ω² / c_s**, independent of ρ and κ. The fraction of rest mass radiated per second is Γ = G m ω²/c³ (taking c_s = c; a slower medium is worse). If resonance supplies only a fraction f of an object's gravity, f_max = 1/(Γ t_U).

| Object (internal frequency) | Time to radiate its rest mass if resonance made all its gravity | Largest share of its gravity resonance can supply |
|---|---|---|
| Electron (Compton frequency) | 2×10¹⁶ yr | all of it |
| Proton (Compton frequency) | 4×10⁶ yr | 3×10⁻⁴ |
| Neutron star, 2 kHz mode | 0.9 ms | 2×10⁻²¹ |
| Sun, 5-minute modes | **15 yr** | 1×10⁻⁹ |
| Earth, 54-minute mode | 6×10⁸ yr | 4×10⁻² |
| Milky Way, orbital | 8×10¹⁵ yr | all of it |

Compton-frequency pulsation survives 13.8 Gyr only for masses below (ħ²/(G c t_U))^(1/3) = **61 MeV/c²**. The electron passes, the proton and neutron fail by (938/61)³ ≈ 3500. Also the proton's Compton wavelength is 1.3×10⁻¹⁵ m, so a 1/d² force would only hold inside a femtometre.

**Verdict.** Resonance can imitate Newton's law, but only with all matter on one side of the drive frequency, with ω so low the force stays 1/d² out to where gravity is tested, and with each object radiating less than its rest mass in 13.8 Gyr. Real objects fail the last condition badly. The ω → 0 limit is a static source or sink, which is the case already tested in E55. [model estimate]

What survives of "matter pushes on the medium": **pressure gravitates** (E54: ρ + 3p/c² sources the clock rate, which sets the Buchdahl 8/9 limit). It is static.

### L. Lasting effects

- **Static dent.** The gravitational field of all matter is the medium's bent state. Its energy density is about ρ_m v² = 3.7×10⁻¹⁶ J/m³, 0.9 % of the CMB's energy and 1.5×10⁻⁶ of the matter's rest-mass energy. It is set by the matter present now (constraint fields, E54), so it does not move restlessly.
- **Waves.** Measured strain 1.3×10⁻¹⁴ and Ω_gw = 8×10⁻⁹ (E210). Accumulated memory about 10⁻¹⁶, 24 μm of Earth–Sun distance (E120).

### S. The pond: how long does the medium take to settle?

**S1. How much friction can space have?** Shear viscosity η damps gravitational waves at Γ = 16πGη/c² (Hawking 1966).

| Material | η (Pa·s) | Time to damp a gravitational wave | × age of the Universe |
|---|---|---|---|
| Water | 10⁻³ | 8×10²⁰ yr | 6×10¹⁰ |
| Honey | 10 | 8×10¹⁶ yr | 6×10⁶ |
| Pitch | 2×10⁸ | 3.7×10⁹ yr | 0.27 |

- A medium as thick as 6×10⁷ Pa·s (tar) would damp the waves in the age of the Universe.
- GW170817 crossed 40 Mpc (133 Myr) with its amplitude-derived distance matching the optical one to about 10–15 % [typed], so **η ≲ 10⁹ Pa·s**: at most tar-like, possibly zero. [estimate]
- A strongly coupled fluid with one degree of freedom per Planck volume would have η ≈ ħs/4πk_B ≈ 2×10⁶⁹ Pa·s, 10⁶⁰ times above the bound. So for its waves the texture cannot be an ordinary normal fluid. It must be frictionless (superfluid-like). [rough]
- With water's friction the medium would take 10¹¹ ages to calm. Friction is not what settles it.

**S2. If there is no friction, what calms it?** Nothing. Waves keep going and thin out. Open space has no walls, and the expansion stretches each graviton's energy by 1/(1+z). For a steady source the energy still present today is S × (effective memory time): **7.7 Gyr (0.55 × age)** for a source steady per comoving volume, **3.1 Gyr (0.22 × age)** per proper volume.

**S3. Three kinds of water, simulated** (1D wave equation, identical random kicks):

| Water | Energy at t = 2000 / 4000 / 6000 | Behaviour |
|---|---|---|
| Closed pond with friction | 563 / 700 / 573 | plateau at S/γ, calms with e-fold time 1/γ = 500 |
| Closed box, no friction | 2200 / 4416 / 7115 | grows without limit, nothing removes the energy (injected: 7245) |
| Open ocean, no friction | 515 / 760 / 625 | plateau at about S × L/c, ripples simply leave |

The Universe is the open, frictionless case, with extra thinning from the expansion.

## Interpretation: which parts of the picture survive

| Part of the picture | Verdict |
|---|---|
| CMB from the Big Bang, restlessness from afterwards | **Yes** for the CMB (E210). **Partly** for the rest: the restlessness that exists is measured and tiny |
| Matter bumps the medium and makes waves | **Yes**, but ≈ 200 W for the Earth; only mergers radiate strongly |
| Those waves make matter move | **Barely**: ≤ 4×10⁻⁶ m/s (measured band), ≤ 2.6 km/s (CMB limit), never 370 km/s |
| Matter pushes on the medium with pressure | **Yes**, as a static source of the clock rate (E54) |
| Close bodies resonate and that is gravity | **Imitates Newton in a toy fluid, fails in the real world**: sign flips, range, radiation bill (Sun: 15 yr) |
| Stars and structure leave lasting effects | **Yes**: a static dent (0.9 % of the CMB energy density) and a wave record (10⁻¹⁴ strain, 10⁻¹⁶ memory) |
| The medium stays disturbed a long time, like a pond | **Yes, but for a different reason**: no friction (η ≲ 10⁹ Pa·s) and no shore, so waves never settle, they only thin out with the expansion (memory ≈ 0.2–0.55 × age) |

## Status

| Item | Status |
|---|---|
| GW power of real systems, speed ceiling v ≲ hc | computed here (Peters), standard |
| Secondary Bjerknes force and its numerical check | derived and computed here |
| Phase-flip, range and radiation-bill costs | model estimate (c_s = c, monopole radiation, one frequency per body) |
| Viscosity bound from GW170817 | estimate; Hawking's damping rate is standard, the 10–15 % distance match is typed |
| KSS comparison | rough (one degree of freedom per Planck volume is an assumption) |
| Pond simulations | computed here, 1D toy |

**Caveats.** The resonance model treats the medium as an ordinary compressible fluid with sound speed c_s = c and incompressible near field. A different medium (or a non-monopole coupling) changes factors of order one but not the structure of the three costs. It does not prove that no resonance mechanism can work, only that the pulsation version fails by large factors for the objects we can check (Sun, neutron stars, protons).

## References

- Bjerknes 1900s (hydrodynamic analogies), Crum 1975 (secondary Bjerknes force).
- Peters 1964 (GW power of binaries).
- Hawking 1966 (viscous damping of gravitational waves); Weinberg 1972.
- Kovtun, Son & Starinets 2005 (η/s bound).
- LVK 2016 (GW150914) and 2017 (GW170817).
- BICEP/Keck + Planck 2021 (r < 0.036).
- Lee et al. 2020 (gravity at 52 μm).
- Earlier entries: E53, E54, E55, E56, E120, E210.
