<a id="e210"></a>
# E210 — Can the whole history of cosmic events keep the medium restless, and explain the CMB, motions and redshift? (r215, r216, r217)

*Date: 2026-12-14. Standalone entry (new files only), not yet merged into `LAB_NOTEBOOK.md`. Thread block E210–E219 / r215–r224. The project folder is not a git repo, so nothing was committed.*
*Files:*
- *[`r215_stirring_budgets.py`](r215_stirring_budgets.py), [results](results/r215_stirring_budgets.txt), [figure](figures/r215_stirring_budgets_overview.png): energy, momentum and wave budgets (runs in seconds).*
- *[`r216_redshift_from_the_medium.py`](r216_redshift_from_the_medium.py), [results](results/r216_redshift_from_the_medium.txt), [figure](figures/r216_redshift_from_the_medium_overview.png): four ways a medium can shift light, against data. Needs the Pantheon+ table, which is saved in [`data/`](data/Pantheon+SH0ES.dat) (the script re-downloads it from GitHub if missing).*
- *[`r217_cmb_acoustics_and_flows.py`](r217_cmb_acoustics_and_flows.py), [results](results/r217_cmb_acoustics_and_flows.txt), [figure](figures/r217_cmb_acoustics_and_flows_overview.png): CMB sound waves and bulk motion (needs `pip install camb`).*

## Question (Shivam's words)

"Since the birth of the universe there have been many events and things that happened in the universe, and their effects on the medium do disturb it and make it move, and exert effects on things in the medium. That could explain the restlessness of the medium and the CMB and the movement of things. That could also be related to the redshifts of light because of the medium and its movements."

## The short answer, in plain words

**The idea is half right, and the right half is interesting.**

| Part of the idea | Verdict | Main number |
|---|---|---|
| The medium really is restless | **Yes.** It is measured. | Gravitational waves from all past events: strain about 1×10⁻¹⁴ (pulsar timing, 3–4σ), 8×10⁻⁹ of the critical density. Tiny. |
| Past events leave a record in it | **Yes** (E120). | Permanent shifts, but only ~10⁻¹⁶ in total. |
| The CMB is made by that restlessness | **No.** | Everything events ever produced holds 12 % of the CMB's energy. A 2.7 K bath also fails T(z) by 124σ. |
| The CMB *patterns* are the early medium's restlessness | **Yes, but from the very beginning, not from later events.** | Sound waves in the early fluid: peaks at ℓ = 220, 536, 813, and a temperature–polarisation signal beyond the horizon. |
| Events move galaxies and gas | **No.** | All supernovae pushing the same way (impossible) give 45 km/s. We see 370–390 km/s. |
| Gravity moves them, driven by the same early stirring | **Yes.** | The early ripples alone give 500 km/s at 5 Mpc/h and 169 km/s at 150 Mpc/h. |
| Redshift is the medium moving | **Yes, if the motion is a coherent stretching. That is exactly cosmic expansion.** | The Doppler shifts of the medium's own flow v = H r add up to 1+z to 10⁻⁶. |
| Redshift is the medium's random restlessness | **No.** | Zero mean, half of all sources would be blue-shifted, scatter ~10⁻³. |
| Redshift is light getting tired in the medium ("tired light") | **No.** | Images would be blurred beyond recognition; no time dilation (excluded at 10.6σ); CMB temperature flat (excluded at 124σ); Hubble diagram off by Δχ² = 1620. |

## What "the medium moves" can mean in our dictionary

The medium in this project has three parts (THEORY_CURRENT section 2): a **flow** (the shift vector), a **clock rate**, and a **texture** (strain). "The medium is stirred" can then mean three different things, and only one is a free choice of the substrate:

1. **Texture waves** (gravitational waves, early sound waves). Real, measured, and bounded.
2. **Flow and clock rate.** These are fixed instant by instant by the texture and the matter (E54, E55). They cannot remember a past stirring. In a medium with no rest frame (candidate B) the flow is not even physical, only differences of it are.
3. **Matter's motion.** The place where history is stored (E53 S2b).

So "restlessness" can live in (1) and (3), not in a separate, free-standing flow. This explains the results below.

## Results

### Part 1 — Budgets (r215): conservation laws alone

**B1. Energy.** The CMB carries 4.17×10⁻¹⁴ J/m³, i.e. 1.04 MeV per baryon (1.64×10⁹ photons per baryon). Against that, today's equivalent energy of:

| Source | Fraction of CMB |
|---|---|
| Starlight + dust (measured EBL: 24 ± 4 + 26 ± 5 nW m⁻² sr⁻¹, Driver+ 2016) | 5.0 % |
| All supernova neutrinos (stars formed: 8.1×10⁸ M☉/Mpc³; 6×10⁶ SNe/Mpc³; 3×10⁴⁶ J each; redshifted) | 6.9 % |
| Kinetic energy of all supernova ejecta | 0.05 % |
| All black-hole growth (AGN; already partly in the EBL) | 0.34 % |
| All gravitational waves, PTA band | 0.015 % |
| Extra helium made by stars (upper bound, ΔY = 0.025 ± 0.008) | 16 % |
| **Generous total** | **12 %** |

- The CMB holds **8.3×** more energy than everything cosmic events have put out. Tripling the EBL (some direct measurements are higher, disputed) gives 22 %, still 4.5× short.
- Per baryon: 1.04 MeV against 0.12 MeV. To make the CMB with fusion you would need a helium fraction of 0.40, against 0.27.
- Even with enough energy, a blackbody this clean (|μ| < 9×10⁻⁵, rms deviation < 50 ppm; FIRAS, Fixsen+ 1996) can only be made when photon numbers can still change, at z ≳ 10⁶ (Sunyaev & Zeldovich 1970; Hu & Silk 1993). *Literature, not recomputed.*

**B2. Momentum.** Sphere of radius 100 Mpc, 3.3×10⁴⁷ kg of matter, 2.5×10¹³ supernovae in all history, 3×10⁵ M☉ km/s each (Kim & Ostriker 2015).
- All supernovae pushing the same way (impossible, a spherical explosion gives no net push): **45 km/s**.
- Random directions: **9×10⁻⁶ km/s**.
- Black-hole winds, all one way, with a generous 20× momentum boost: **7 km/s**.
- Observed: CMB dipole 3.3621 mK means the Sun moves at 369.8 km/s relative to the CMB. The Cosmicflows-4 bulk flow is 387 ± 28 km/s at 150 Mpc/h (Watkins+ 2023).

**B3. Waves.**
- Measured restlessness: NANOGrav 15-yr h_c(1/yr) = 2.4×10⁻¹⁵ gives Ω_gw = 8.0×10⁻⁹ and an rms strain of 1.3×10⁻¹⁴ over 2–100 nHz. A wave of strain h shifts light by about h. To shift light by 0.5 you would need 4×10¹³ times more.
- The largest background allowed by BBN and the CMB (Ω_gw h² < 5.6×10⁻⁶ ΔN_eff, ΔN_eff < 0.3) is Ω_gw < 3.7×10⁻⁶. Even that gives strain ≤ 5×10⁻³ at the Hubble frequency.
- **A medium whose two texture polarisations are a thermal gas at 2.7 K** adds ΔN_eff = 4.40, against the measured 2.99 ± 0.17: **excluded at 26σ**. The medium's waves can be at most 0.51 of the CMB temperature.

### Part 2 — Redshift (r216): four ways a medium can shift light

**R1. Coherent stretching = expansion.** In "river" form the flat expanding universe is ds² = −c²dt² + (dr − Hr dt)² + r²dΩ². The medium flows outward at v = H r. Chaining the Doppler shifts between neighbouring cells reproduces a_emit/a_obs to 10⁻⁶ at z = 0.1–5 (6×10⁻⁵ at z = 1089). [identity] Two pulses sent 1 Myr apart arrive exactly 1.5000, 2.0000 and 3.0000 times as far apart for z = 0.5, 1, 2: the stretching makes the second pulse's path longer. So **time dilation, redshift and T(z) all come from one motion of the medium**. [computed]

**R2. Random restlessness.** A photon crossing N cells with random velocities (370 km/s in 3D): the mean shift is zero within the error, the rms is 3×10⁻³ (N = 10), 3×10⁻² (10³), 0.31 (10⁵), and **50 % of photons are blue-shifted** at every N. To reach an rms of 0.1 you need 9848 independent cells, and still the mean is zero. All distant sources are red-shifted. Observed scatter is ~10⁻³. [computed]

**R3. Tired light by scattering.** A photon that loses a fraction d of its energy to a target of mass M turns by θ² = 2d·Mc²/E. Summing to 1+z gives **θ_total² = 2 (Mc²/E) ln(1+z)**, however many scatterings it takes. [derived here] To keep images as sharp as we see them, M c² must be below:
- **1.5×10⁻¹⁴ eV** (HST/JWST, 0.03″, z = 1, 1 eV light);
- **1.0×10⁻²³ eV** (EHT VLBI of 3C 279, 20 µas, 230 GHz, z = 0.536).

The lightest neutrino is above 0.05 eV; an electron is 5×10⁵ eV; a Planck-mass cell would scramble the picture by 10¹⁴ rad. The only energy loss without blur is a uniform change of the medium in time, which is R1. (Not covered: a hypothetical massless collinear sink; in a Lorentz-invariant setting it cannot take energy without splitting the photon spectrum.)

**R4. Data.**

| Test | Expansion (R1) | Tired light / static | Measured | Result |
|---|---|---|---|---|
| Time dilation exponent b (width ∝ (1+z)^b) | 1 | 0 | SN Ia spectra 0.97 ± 0.10 (Blondin+ 2008, 13 SNe); quasars 1.28 ± 0.29 (Lewis & Brewer 2023, 190 quasars); weighted mean 1.00 ± 0.09 | b = 0 excluded at **10.6σ** |
| Pantheon+ light-curve shapes (computed here) | stretch 0.97–1.00 at all z | at z > 0.4 the fit would need stretch < 0.64, outside the SALT2 range 0.75–1.26 | slope d⟨ln stretch⟩/d ln(1+z) = +0.064 ± 0.014 (b = 1.064 ± 0.014 if SNe do not evolve; known evolution is the same size) | indirect; read as \|b − 1\| ≲ 0.1–0.2 |
| CMB temperature T(z) = T₀(1+z)^(1−β) | β = 0 | β = 1 | all data 0.0076 ± 0.0080; direct data (clusters to z ≈ 1, absorbers to z = 3.0) 0.005 ± 0.022 (Avgoustidis+ 2016) | β = 1 excluded at **124σ** (45σ direct only) |
| Hubble diagram (Pantheon+, 1371 SNe, diagonal errors only) | flat ΛCDM Ωm = 0.34: χ² = 602 | flux ∝ (1+z)⁻¹: Δχ² = **+1620**; Milne (empty): +85; static with free flux exponent k: best k = 2.29, Δχ² = +5.8 | | tired light fails; one free exponent can mimic ΛCDM's shape, so the Hubble diagram alone is not the decisive test |
| Distance duality D_L = (1+z)² D_A | exact | (1+z)^−1.5 = 0.35 at z = 1 | no violation with BAO + SNe (arXiv:2507.13811; one SN-brightness prior gives a 2σ deviation) | passes (literature, not redone) |
| Tolman surface brightness (1+z)^−n | n = 4 | n = 1 | Lerner+ 2014: constant with z, called consistent with a static universe | **contested**: galaxy evolution confuses it. This is the one test that decides nothing either way. |

All Pantheon+ numbers are consistency checks: SALT2 standardisation and bias corrections assume standard (1+z) time dilation and ΛCDM-like simulations. The catalogue errors are generous (χ²/dof = 0.44), so the Δχ² are if anything too small.

### Part 3 — The CMB and the motion of matter (r217, CAMB, Planck 2018 base parameters)

**C1. The CMB is sound waves in a fluid.** At z* = 1089.9 the photon-baryon fluid has baryon loading R = 0.62 and sound speed c_s = 0.453 c. The sound horizon is r_s = 144.4 Mpc, and its angle is 100θ* = 1.0412 (Planck measured 1.04109 ± 0.00031). This uses Planck's own fitted densities, so it is a consistency check, not a prediction. The same ruler (r_drag = 147.1 Mpc) shows up in the clustering of galaxies at z = 0.1–2.3 (BAO), and the baryon density from the peaks agrees with that from primordial deuterium to ~3 % (Cooke+ 2018). *Not redone.*

**C2. Peaks need a common start.** Computed TT peaks at ℓ = 220, 536, 813, 1126, 1421, 1726 (measured, approximate: 220, 537, 811). First peak / first trough = 3.3. A smooth curve with 15 free numbers misses by χ²/dof = 10; it takes about 23 numbers (a polynomial that itself oscillates 7 times) to follow the peaks, against 6 for ΛCDM. This is a parameter-count argument only; the physical point is that independent random events have no reason to give an oscillation with these ratios. The ΛCDM spectrum stands in for Planck's data (the Planck archive is not reachable from this container).

**C3. Beyond the horizon.** The computed temperature–polarisation correlation is negative for ℓ = 53–211 and deepest at ℓ = 152 (1.18°), where the horizon at z* subtends 1.16° (ℓ ≈ 155). WMAP and Planck measure this anticorrelation. Fluctuations that were already there before the sound waves could start (superhorizon, adiabatic) are the standard explanation (Spergel & Zaldarriaga 1997); later local events cannot make it.

**C4. Motion of matter from the same early stirring.** σ₈ = 0.811 comes out of the CMB-fixed amplitude (measured 0.76–0.83 depending on survey). Growth rate f = 0.528. The rms bulk speed of a sphere of radius R (3D, linear theory):

| R (Mpc/h) | 5 | 10 | 20 | 50 | 100 | 150 | 200 | 300 |
|---|---|---|---|---|---|---|---|---|
| rms speed (km/s) | 500 | 466 | 411 | 308 | 219 | 169 | 137 | 99 |

- Observed: Local Group about 620 km/s; Sun 369.8 km/s; Cosmicflows-4 bulk flow 387 ± 28 (150 Mpc/h) and 419 ± 36 (200 Mpc/h), against expectations of 139 and 120 km/s quoted by Watkins+ 2023, who find less than 0.03 % and 0.003 % chance. A plain Maxwell tail with our rms gives 1.3×10⁻³ and 2.5×10⁻⁵, the same order.
- That is a real tension if the data hold, and other groups disagree on selection and distance errors. **If it is confirmed, it points to more large-scale power in the early stirring, not to later events**: explosions cannot add more than 45 km/s even in the impossible best case. [guess]
- A medium flow cannot fill the gap either. A uniform flow has no local effect (equivalence principle, E53); only its gradient (a tide) acts, and that is already gravity.

## Interpretation

1. **The medium is restless, and we can now say by how much.** The cumulative effect of cosmic events on the texture is measured: strain 10⁻¹⁴ to 10⁻¹⁵ and Ω_gw ≈ 10⁻⁸. That is the number any "stirred medium" has to match. It is far too small to be the CMB (≥ 6000× in energy) or to redshift light (10¹³× short), and explosions cannot move matter either (B2).
2. **The CMB and the large motions are both records of the first stirring**, not of later events. The early medium (a photon-baryon fluid) was restless with sound waves of relative size 10⁻⁵. They are the CMB patterns, and gravity grew them into today's motions. This is the part of Shivam's picture that survives, and it matches the project's own theme: the early universe really is a fluid with sound waves.
3. **Redshift is the medium's motion, as long as the motion is coherent.** Cosmic expansion is the medium's own flow v = H r. The one mechanism that shifts frequency without blurring or random shifts is a uniform stretching, and the same stretching gives time dilation (1+z), T(z) = T₀(1+z) and distance duality with no extra parameter. Random restlessness gives scatter, never a systematic shift. Tired light gives blur.
4. **This does not separate candidate A from candidate B** (rest-frame substrate versus spacetime-random). All results here are GR-level cosmology. In A, a random medium "wind" relative to the lab would also show up as light-speed anisotropy of order (v/c)² (1.5×10⁻⁶ at 370 km/s) against tests at the 10⁻¹⁷ level (Eisele+ 2009; Herrmann+ 2009), which adds to the tuning cost of E80 and E160. This is a one-line reasoning, not a new computation.

## Status

| Item | Status |
|---|---|
| Energy, momentum and wave budgets (B1–B3) | computed here; inputs typed and marked |
| Doppler-chain and time-dilation numerics (R1) | identity / standard result, computed |
| Random-motion Monte Carlo (R2) | computed |
| Tired-light blur formula and mass limits (R3) | derived and computed here |
| Time dilation, T(z), duality (R4) | literature; Pantheon+ shapes and Hubble diagram computed here (indirect) |
| CMB peaks, TE sign, bulk-flow table (C1–C4) | computed with CAMB; Planck data not re-fitted |
| Bulk-flow tension | open, one analysis |

**Caveats.** Typed inputs: star formation history (Madau & Dickinson 2014), SN energies and momenta, black-hole mass density, EBL, helium abundances, NANOGrav amplitude, T(z) and time-dilation fits, bulk-flow values. The Planck TT data and the FIRAS spectrum were not re-fitted. The Tolman test is unsettled. The tired-light blur limit assumes scattering off targets with recoil (it covers every mechanism with localised scatterers).

## Next steps

1. Redo the Pantheon+ Hubble fit with the full covariance matrix, and a model where time dilation is a free parameter in the light-curve fit itself (that needs the light curves, not just the table).
2. Test the "texture keeps the record" idea directly with the PTA spectrum: how much of Ω_gw ≈ 8×10⁻⁹ do supermassive binaries explain, and what is left over.
3. If the bulk-flow excess survives, check what primordial power on 300–1000 Mpc scales it needs and what the CMB dipole–quadrupole alignment says about it.

## References

- Driver+ 2016, *ApJ* 827, 108 (EBL).
- Madau & Dickinson 2014, *ARA&A* 52, 415.
- Kim & Ostriker 2015, *ApJ* 802, 99 (supernova momentum).
- Fixsen+ 1996, *ApJ* 473, 576 (FIRAS).
- Sunyaev & Zeldovich 1970; Hu & Silk 1993 (thermalisation).
- Agazie+ (NANOGrav) 2023, *ApJL* 951, L8.
- Maggiore 2000 (Ω_gw h² bound from N_eff).
- Blondin+ 2008, *ApJ* 682, 724.
- Lewis & Brewer 2023, *Nature Astronomy* (quasar time dilation).
- Avgoustidis+ 2016, arXiv:1511.04335.
- Scolnic+ 2022 and Brout+ 2022 (Pantheon+).
- Guy+ 2007 (SALT stretch).
- Nicolas+ 2021 (stretch evolution).
- Lerner, Scarpa & Falomo 2014, arXiv:1405.0275.
- arXiv:2507.13811 (distance duality).
- Lewis, Challinor & Lasenby 2000 (CAMB).
- Planck 2018 VI (Aghanim+ 2020).
- Cooke+ 2018 (deuterium).
- Spergel & Zaldarriaga 1997; Peiris+ 2003.
- Watkins+ 2023, arXiv:2302.02028.
- Eisele+ 2009; Herrmann+ 2009 (light-speed isotropy).
- Zwicky 1929 (tired light).
- Earlier entries: E53, E120, E80, E140, E160.
