<a id="e61"></a>
## E61 — Mass as trapped, oscillating wave energy: what traps it, whether it weighs, where light comes from, and whether masses come out discrete (2026-12-13)

*Standalone entry (the thread was asked to add new files only). It should be merged into `LAB_NOTEBOOK.md` and its index later. Script `r66`; `r64` is left free for E59, the direction thread.*

**Question (Shivam):** "masses are the trapped energy waves which oscillate and are trapped, which exerts pressure in the reality medium which generates mass and effects, behaviours, properties of the objects and things and matter; light is a byproduct of the resonance energy that produces or leaves by the oscillating energy trapped in that medium... but there is also a question: how does the energy get trapped, and based on what?"

**What is already known and not repeated here.** r38 and r40 (E46–E47) showed that lumps and rings of a *Galilean* superfluid cannot be particles: they have E < cP, negative or no rest mass, they cost 10²²–10⁶⁸ electron masses, and an empty cavity drains in about 0.84 w/c. r41 left Weyl quasi-particles as the survivor. E55–E60 showed that the substrate must be "fluid plus tensor texture", with the medium's flow and clock rate acting as constraint fields. That is GR's 3+1 form.

**Method.** Each trapping mechanism is tested in the simplest field theory that has it. Every model is textbook, and every number below is computed in `r66`.
- Topological trapping: the φ⁴ kink and the sine-Gordon kink.
- Trapping on a defect: the kink's internal "shape mode", which is a wave bound to the defect.
- Nonlinear self-trapping: the sine-Gordon breather (1D) and the φ⁴ oscillon in 3D.

Each object is pushed, dropped into a curved gravitational lapse, left to radiate, and quantised. For contrast, the same push is applied to a self-trapped lump of a Galilean medium (a bright soliton of the nonlinear Schrödinger equation). Units are c = 1, with the medium's wave gap m = 1 unless stated.

**Added mathematics.**
1. **The von Laue condition.** A bounded, stationary (or periodic) object has zero integrated stress, averaged over time: ∫T^ij d³x = 0. This follows from ∂_μT^μν = 0 by the virial identity ∂_t²∫x^i x^j T^00 = 2∫T^ij. When the condition holds, the object's 4-momentum transforms as a 4-vector, with P = γEv and inertial mass E/c². The Tolman active gravitational mass ∫(ρ + 3p) d³x then equals E/c² as well.
2. **Free radiation fails the condition.** A free pulse has ∫T^xx = E in 1D, and ∫p = E/3 in 3D. Light in a box taken without its walls would have an inertia of 2E/c² in 1D (4E/3c² in 3D: the old "4/3 problem"). The walls' tension is exactly what removes the excess.
3. **A gap condition for self-trapping.** A wave of frequency ω in a medium whose waves obey ω² = k² + m² can stay localised only if ω < m (k is then imaginary). Nonlinearity generates the harmonics nω. Any harmonic with nω > m propagates away, and this is the leak.
4. **Derrick's theorem.** In 3 or more space dimensions no static scalar lump exists, since ∫T_ii < 0 for every static configuration. Trapped objects in 3D must either oscillate (oscillons, Q-balls) or carry topology together with gauge or higher-derivative terms (Skyrmions, monopoles).
5. **Bohr–Sommerfeld for a periodic classical solution:** ∮π φ̇ = ∫₀^T dt∫dx φ̇² = 2πnħ. For the breather this gives E_n = 2M sin(nβ²/16), the tree-level Dashen–Hasslacher–Neveu (DHN) spectrum. The exact quantum result replaces β² with β²/(1 − β²/8π).

**Results (computed here, r66).**

*A — A trap is a place where pressure nets to zero.*
| object | time-averaged ∫T_xx (or ∫T_ii) | energy |
|---|---|---|
| φ⁴ kink at rest | −5.6×10⁻⁵ | 0.6666 (exact 2/3) |
| sine-Gordon breather ω = 0.3 / 0.6 / 0.9 | −2.2×10⁻³ / −9.7×10⁻⁴ / −4.9×10⁻⁵ (instantaneous swings of ±6 to +15) | 15.261 / 12.799 / 6.974 (exact 15.263 / 12.800 / 6.974) |
| wobbling φ⁴ kink, A = 0.5 | −5.2×10⁻³ (instantaneous −0.46 to +0.37) | 0.800 |
| 3D oscillon (R₀ = 2.86, core r < 10) | +0.040, i.e. 9×10⁻⁴ of its energy 45.5 | 45.5 |
| free massless pulse | ∫T_xx / E = 1.0000 | — |

The trapped oscillation does push on its surroundings, with large swings each cycle. In every trapped object, though, the push averages to zero against the trap's tension. Free waves have pressure equal to their energy and fly apart.

*B — Inertia: the trapped wobble's energy is the extra mass, to 1 %.* A φ⁴ kink is pushed with a uniform force F = 2ε (ε = 5×10⁻⁴), and its fitted relativistic trajectory gives its inertial mass:
| wobble amplitude | fitted inertial mass | trapped rest energy √(E² − P²) | ratio |
|---|---|---|---|
| 0 | 0.6667 | 0.6666 | 1.0001 |
| 0.20 | 0.6878 | 0.6877 | 1.0002 |
| 0.35 | 0.7321 | 0.7316 | 1.0008 |
| 0.50 | 0.7977 | 0.7961 ± 0.015 (the wobble leaks during the push) | 1.0021 |

Extra inertia divided by extra trapped energy = **1.011** (E = mc² predicts 1; the residual is the leak during the 160-time-unit push).

**Galilean contrast.** Self-trapped NLS lumps with the same particle number (2.0000) and binding energies of −0.083, −0.333, −1.333 and −3.000 all have inertial mass 2.00000. The slope d(inertia)/d(trapped energy) is −1.5×10⁻⁸: **in a Galilean medium a lump's inertia is the number of medium particles it carries, and its trapped (binding) energy has no inertia.** Against experiment, Rainville et al. (Nature 2005) measured the mass defect of neutron capture in ²⁸Si and ³²S against the emitted gamma-ray energy and found 1 − Δmc²/E = (−1.4 ± 4.4)×10⁻⁷. The published figure is from memory; MIT's release confirms agreement "better than one part in a million". A Galilean medium predicts 1 − Δmc²/E = 1, which is **ruled out by about 2×10⁶ σ**.

*C — Weight: everything trapped falls the same.* Each object is released at rest in a curved static lapse N = √(1 + 2gx) (g = 0.0015, so the curvature N''/N ≠ 0) and its fall is compared with a point-particle geodesic, which reaches X(150) = −16.592:
| object | fall / geodesic | X(150) |
|---|---|---|
| φ⁴ kink | 0.9999 | −16.591 |
| φ⁴ kink + trapped wobble | 0.9998 | −16.589 |
| sine-Gordon kink | 0.9999 | −16.590 |
| breather ω = 0.8 | 1.0000 | −16.602 |
| breather ω = 0.4 | 0.9998 | −16.599 |

Topological, defect-bound and self-trapped energy all fall like a point mass, to 2×10⁻⁴. That accuracy is the resolution of the centroid tracking. Together with A, the active mass ∫(ρ + p) equals E as well. So in a relativistic sector, trapped energy is inertial mass and gravitating mass with one and the same value.

*D — Leakage, or "light from the resonance."*
- **Wobbling kink.** The trapped frequency is 0.8587; the linear shape mode is √3/2 = 0.8660, and the 1 % shift is nonlinear. Both sit below the gap at 1. The radiation measured far away peaks at **1.7174, exactly twice the trapped frequency**, which is above the gap. The amplitude follows 1/A² = 1/A₀² + k t with R² = 1.0000 and k = 0.0097, which is the Manton–Merabet law (A ∝ t^−1/2 at late times; the local slope at t > 1000 is −0.42 and still approaching −1/2). The amplitude falls from 0.62 to 0.21 over t = 2000.
- **3D oscillon.** The core oscillates at **1.329, below the gap √2 = 1.414**. It radiates at **2.652 = 2.00 × the core frequency**. Only a window of starting sizes self-traps, holding most of its energy for hundreds to thousands of periods:

| starting radius R₀ | core holds (energy > 15) until |
|---|---|
| 1.5 | 15 |
| 2.0 | 38 |
| 2.4 | 2500 |
| 2.86 | > 6000 |
| 3.5 | 2889 |
| 4.5 | 319 |
| 5.5 | 195 |

Every survivor settles to about the same core energy (45–50 in these units), whatever energy it started with (57 to 131). The trap selects its own energy, and the excess is radiated away.

*E — Discreteness.* Quantising the breather's action as 2πnħ (Bohr–Sommerfeld, computed numerically from the exact breather) reproduces 2M sin(nβ²/16) to 1.3×10⁻⁴ for β² = 1 (24 levels; DHN gives n < 8π/β² = 25.1) and to 1.2×10⁻⁴ for β² = 4 (6 levels: 0.990, 1.918, 2.727, 3.366, 3.796, 3.990 in units of m). Classically the breathers form a continuous family. **Discrete masses appear only when ħ quantises the trapped oscillation.** The one classical exception is the topological object: the kink's mass, 8m/β² for sine-Gordon and 2√2m³/(3λ) for φ⁴, is fixed by the medium and cannot vary continuously.

**The ledger, continued**
| Idea | Verdict | Why |
|---|---|---|
| Mass is trapped oscillating wave energy | **supported, on one condition** | inertial mass = trapped energy (slope 1.011; ratio 1.000–1.002) and the object falls on the geodesic (2×10⁻⁴), *if* the trapped waves obey a relativistic wave equation |
| …in a Galilean medium (the superfluid of r38/r40) | **ruled out** | inertia = particle count, binding energy weightless; E = mc² is tested to 4.4×10⁻⁷ (≈ 2×10⁶ σ) |
| The trapped waves' pressure generates the mass | **half right** | trapped waves push hard (swings of ±6 to +15 per cycle), and pressure does count toward inertia and weight (Tolman ρ + 3p). But a stable trap needs zero *net* pressure (von Laue), so the mass ends up exactly E/c². Pressure is what the trap must cancel, not an extra source of mass |
| Light is leakage from the trapped resonance | **supported (classical)** | radiation at 2ω, above the gap, from a trapped ω below it (1D and 3D); slow, power-law (1D) or long-lived (3D) leak. Real atoms emit at *differences* of levels, which this classical picture cannot give; that needs ħ (open) |
| What traps the energy | **answered, three ways** | (i) a gap in the medium's waves, with nonlinearity pulling the frequency below it (self-trapping; leaks via harmonics); (ii) topology (a winding that cannot unwind; absolutely stable); (iii) a defect that binds a mode at a frequency set by its shape (the kink's shape mode) |
| What sets the masses | **partly** | the gap m and the coupling set the scale (M ~ m/β², m³/λ); the oscillon selects its own energy; discrete values need ħ. Nothing here gives the electron mass (open) |
| Static trapped lumps in 3D | **ruled out** (Derrick) | they must oscillate, carry topology plus extra terms, or be bound to a defect |

**Interpretation, in plain English.**
- **Shivam's picture works, with one non-negotiable condition.** Energy trapped as an oscillation, kept in place by a trap, behaves exactly like mass: it resists being pushed by exactly E/c², and it falls exactly like a point mass. The condition is that the waves doing the trapping must obey the same relativity as light, with a single speed limit. In a plain Galilean fluid (the superfluid of r38/r40), a trapped lump's inertia counts the fluid particles inside it, and its trapped energy weighs nothing. The 2005 neutron-capture measurement rules that out by millions of standard deviations. So "matter = trapped waves" and "one light cone for every sector" (the open problem from r41/E47, and the reason E60 needs ξ = 1) are the same requirement.
- **Pressure.** The trapped wave does push on the medium, strongly and every cycle. But a trap is precisely a place where that push is balanced by tension (von Laue). Pressure counts toward mass, and the balance is what makes the total come out at E/c². A box of light without its walls would weigh twice its energy in 1D (4/3 of it in 3D); the walls' tension takes that back.
- **How energy gets trapped, and what decides it.** The medium's waves must have a lowest frequency (a "gap": below it, waves cannot travel). A strong enough oscillation shifts its own frequency below that gap through nonlinearity and cannot escape. That is self-trapping, and it also explains why the trap needs a minimum size and strength (the oscillon window R₀ ≈ 2.4–3.5). Alternatively, the medium has a twist that cannot be undone (topology), or a defect that holds a wave the way a guitar body holds a note (a bound mode). Each trapped oscillation leaks only through overtones that land above the gap. That leak is a classical version of "light as the byproduct".
- **Discreteness.** Classical trapping gives a continuous range of masses, apart from the topological ones. Only quantising the trapped oscillation's action in units of ħ (Bohr–Sommerfeld, i.e. de Broglie standing waves) gives a ladder of masses, here 2M sin(nβ²/16). So "why particles have particular masses" is not answered by trapping alone: it needs quantum mechanics (agenda Q5) and a reason for the gap and coupling values.
- **What this does not do.** It does not derive the gap m, the coupling, or the electron mass. It does not make spin-½ (which needs topology plus fermion structure, as in Skyrmions or the Weyl nodes of r41). It does not show which object in a real substrate the electron would be. The 1D results are models, and only the oscillon is 3D.
- **Mild open hints (guesses, marked).** The oscillon picking its own energy is a classical "preferred mass", but a slowly drifting one, not a quantum number. A geon (light trapped by its own gravity; Wheeler 1955) is the purely gravitational version of the same idea; it is known to be unstable and was not simulated here.

**Status:** von Laue condition and inertia = trapped energy **computed here** (models; theorem established). Galilean trapping **ruled out** against experiment. Equal fall **computed here**. Leakage at 2ω **computed here** (agrees with Manton–Merabet). Oscillon window **computed here** (agrees qualitatively with Copeland et al.). Discreteness from ħ **computed here** (reproduces DHN). Origin of the gap and of particle masses **open**. Spin and the single light cone **open** (E47 Q8).

**Catches during the work:** (i) the first 3D stress trace used T_ij = ∂_iφ∂_jφ − δ_ij L, the wrong sign for the mostly-plus metric. It gave a spurious 41 % violation and was corrected to + δ_ij L, which gives 9×10⁻⁴. (ii) The first Bohr–Sommerfeld root search missed the n = 1 level because the breather grid stopped at ω = 0.995. The grid was moved closer to ω = 1, with the box scaled to the breather's width.

**References** (from memory unless linked):
- **M. von Laue**, Ann. Phys. 35, 524 (1911) (stress theorem); **Tolman**, *Relativity, Thermodynamics and Cosmology* (1934) (active mass ρ + 3p); the "4/3 problem": **Rohrlich**, Am. J. Phys. 38, 1310 (1970)
- **Derrick**, J. Math. Phys. 5, 1252 (1964); **Manton & Merabet**, Nonlinearity 10, 3 (1997) (φ⁴ wobbling-kink decay); **Manton & Sutcliffe**, *Topological Solitons* (2004)
- **Dashen, Hasslacher & Neveu**, PRD 11, 3424 (1975) (breather quantisation); **Coleman**, PRD 11, 2088 (1975); **Rajaraman**, *Solitons and Instantons* (1982)
- **Bogolyubsky & Makhankov**, JETP Lett. 24, 12 (1976); **Gleiser**, PRD 49, 2978 (1994); **Copeland, Gleiser & Müller**, PRD 52, 1920 (1995) (oscillons)
- **Skyrme**, Proc. R. Soc. A 260, 127 (1961); **Faddeev & Niemi**, Nature 387, 58 (1997) (knots); **Wheeler**, Phys. Rev. 97, 511 (1955) (geons); **Chodos et al.**, PRD 9, 3471 (1974) (MIT bag: confined quanta with bag pressure, where E = 4BV is von Laue)
- **Rainville et al.**, Nature 438, 1096 (2005), "A direct test of E = mc²" ([MIT news](https://news.mit.edu/2005/emc2))
- **Zakharov & Shabat**, JETP 34, 62 (1972) (bright NLS soliton)

**Files:** [`r66_mass_as_trapped_waves.py`](r66_mass_as_trapped_waves.py), results [r66](results/r66_mass_as_trapped_waves.txt) (cache `results/r66_mass_as_trapped_waves_data.npz`; `--replot` rebuilds the figure in seconds; full run about 2.5 min), figure ![E61](figures/r66_mass_as_trapped_waves_overview.png)
