# Andreev-Hawking effect, spontaneous Floquet states & Hawking time crystals

- **Video ID:** `kpU3x-AxAks` | **Channel:** UK Quantum Fluids
- **Provider / Model:** `nvidia` / `qwen/qwen4-35b-a3b`
- **Mode:** `deep_summary`

# Technical Analysis: Andreev-Hawking Effect, Spontaneous Floquet States & Hawking Time Crystals

**Source:** UK Quantum Fluids channel, IOP Seminar Webinar [kpU3x-AxAks]

---

## 1. Core Thesis & Main Problem

The speaker presents a unified treatment of **analog gravity** in quantum fluids—specifically ultracold atomic Bose-Einstein condensates (BECs)—and connects it to **spontaneous Floquet states** and **time-crystal physics**. The central argument is that the Hawking effect is a **universal phenomenon** arising whenever a fluid transitions from subsonic to supersonic flow, not a peculiarity of gravitational systems [Andreev-Hawking effect @ 04:24].

The main problems addressed:
- **Observational inaccessibility** of real Hawking radiation from astrophysical black holes (temperatures of ~60 nK for solar-mass black holes vs. CMB at 2.7 K) [Andreev-Hawking effect @ 01:44–02:12]
- **Theoretical puzzles**: information paradox, trans-Planckian problem [Andreev-Hawking effect @ 02:12]
- **Experimental challenges**: the "thin mustache mystery" in early BEC experiments [Andreev-Hawking effect @ 10:24]
- **Open fate** of black-hole lasers and the role of competing instabilities (Cherenkov-Landau radiation) [Andreev-Hawking effect @ 14:20]

---

## 2. Step-by-Step Mechanism / Mathematical & Physical Concepts

### 2.1 Schwarzschild Metric & Hawking Radiation (Established)

- A spherical black hole is described by the **Schwarzschild metric**, with Schwarzschild radius $r_s$ marking the event horizon [Andreev-Hawking effect @ 00:54].
- Hawking (1970s) showed via **semi-classical gravity** (quantum field on a classical metric) that black holes emit radiation with a **Planck distribution** modified by a greybody factor [Andreev-Hawking effect @ 01:08].
- **Hawking temperature** scales as $T_H \propto 1/M$; for a solar-mass black hole, $T_H \approx 60$ nK [Andreev-Hawking effect @ 01:44].

### 2.2 Unruh's Analog Gravity Framework (Established)

- **Unruh (1981)**: For an ideal fluid (zero viscosity, irrotational, barotropic), linear perturbations of the velocity potential obey an equation **mathematically identical** to a massless scalar field in a curved effective Lorentzian metric [Andreev-Hawking effect @ 03:10–03:53].
- The effective metric takes the form:
$$ds^2 \propto -(c^2 - v^2)\,dt^2 - 2\,\mathbf{v}\cdot d\mathbf{x}\,dt + \mathbf{dx}\cdot d\mathbf{x}$$
where $c$ is the speed of sound and $\mathbf{v}$ the fluid velocity [Andreev-Hawking effect @ 03:53].
- The **Schwarzschild metric in Painlevé-Gullstrand coordinates** is exactly reproduced by a fluid flowing inward and becoming supersonic at the horizon [Andreev-Hawking effect @ 03:53–04:24].
- **Acoustic horizons** occur where $c = v$ [Andreev-Hawking effect @ 04:24].

### 2.3 Bogoliubov Dispersion in BECs (Established)

- In the **Bogoliubov approximation**, a homogeneous condensate has macroscopic wavefunction $\psi = \sqrt{n}\,e^{i(\mathbf{q}\cdot\mathbf{x} - \omega t)}$, where $\mathbf{q}$ sets the flow velocity [Andreev-Hawking effect @ 05:31].
- Linear perturbations obey the **Bogoliubov dispersion relation**:
$$\omega(q) = \mathbf{v}\cdot\mathbf{q} + \sqrt{c^2 q^2 + \frac{q^4}{4}}$$
with acoustic term $cq$ at low momenta and quartic corrections at high momenta, controlled by the **healing length** $\xi = \hbar/\sqrt{2mgn}$ [Andreev-Hawking effect @ 05:59].
- The **Doppler shift** $\omega \to \omega - \mathbf{v}\cdot\mathbf{q}$ arises from the condensate flow [Andreev-Hawking effect @ 05:59–06:20].
- Speed of sound: $c \propto \sqrt{n}$ [Andreev-Hawking effect @ 06:20].

### 2.4 Hawking Effect in Supersonic/Supersonic Transition (Established)

- **Subsonic region**: two modes (right/left propagating). **Supersonic region**: below $\omega_{\max}$, four modes—two positive-norm (particles) and two negative-norm (antiparticles/holes) [Andreev-Hawking effect @ 06:20–06:49].
- The scattering structure prevents defining a **global vacuum** for in/out states → spontaneous emission of particle pairs → **Hawking effect** [Andreev-Hawking effect @ 07:14].
- **Fernando Solés** established that inside the black hole (supersonic region), there is **anomalous particle-antiparticle scattering** analogous to **Andreev reflection** in superconductors (electron ↔ hole) [Andreev-Hawking effect @ 07:41–08:06].
- This is the **Andreev-Hawking effect**: spontaneous pair emission without an incoming wave packet, understood purely from the **Bogoliubov vacuum mismatch**—no metric required [Andreev-Hawking effect @ 08:27].

### 2.5 Black Hole Laser (Established theory, experimentally unresolved)

- With **two horizons** (e.g., charged black hole analog), Hawking radiation bounces between horizons → **dynamical instability** with exponentially growing complex Bogoliubov modes [Andreev-Hawking effect @ 11:55].
- **Superluminal dispersion** (provided by the healing length in BECs) is essential for radiation to reflect off the inner horizon [Andreev-Hawking effect @ 12:18].
- The **healing length plays the role of the Planck scale** breaking Lorentz invariance [Andreev-Hawking effect @ 12:18].
- Predicted by **Jacobson** in the 1990s [Andreev-Hawking effect @ 12:18].

### 2.6 Cherenkov-Landau Radiation (Established)

- When an obstacle is placed in a supersonic flow, **Landau criterion** for superfluidity is violated → excitation of waves analogous to **Cherenkov radiation** [Andreev-Hawking effect @ 12:40–13:04].
- This radiation is emitted from the **inner horizon** (supersonic → subsonic transition) and can **stimulate** Hawking radiation, producing "Hawking claw" signatures (parallel stripes in correlations) [Andreev-Hawking effect @ 13:33–14:03].
- Cherenkov radiation **typically kills** the black hole laser effect [Andreev-Hawking effect @ 14:20].

### 2.7 Spontaneous Floquet States & Soliton Condensate State (CSS) (Established within GPE framework)

- The **fate** of a black hole laser: a universal mean-field dynamical phase diagram with **two phases** [Andreev-Hawking effect @ 15:40]:
  1. **Nonlinear ground state**: atoms accumulate, horizons evaporate → stable.
  2. **Soliton Condensate State (CSS)**: continuous emission of solitons, a periodic state.
- The CSS is a **spontaneous Floquet state**: a stationary solution of the GPE that is **time-periodic**, self-consistently generating its own periodic Hamiltonian [Andreev-Hawking effect @ 16:20–17:06].
- This is a **universal feature of flowing condensates** above a critical velocity past any obstacle—not specific to black holes [Andreev-Hawking effect @ 17:06–17:30].
- The CSS **breaks U(1) symmetry and time-translation symmetry** → behaves as a **temporal supersolid** [Andreev-Hawking effect @ 18:01].
- Connection to **continuous time crystals** formulated by **Alfred Shapere** and **Frank Wilczek** (the speaker says "Samuel Yauti and Vladimir El Tsov" — likely referring to the 2018 time crystal observations; the names as transcribed may be garbled) [Andreev-Hawking effect @ 18:01–18:26].

### 2.8 Gibbs Equation & Generalized Thermodynamics (Established framework)

- The speaker introduces a **Gross-Pitaevskii-Gibbs equation**: extends the standard GPE by adding Lagrange multipliers $\lambda_\alpha$ for **each spontaneously broken symmetry** (not just U(1)) [Andreev-Hawking effect @ 21:18–21:50].
- The **velocity of each symmetry transformation** equals its Lagrange multiplier [Andreev-Hawking effect @ 21:50].
- A **first law of thermodynamics** is derived: $dE = \sum_\alpha \lambda_\alpha \, dQ_\alpha$ (with corrections for inhomogeneous pressure) [Andreev-Hawking effect @ 22:31–23:02].
- A **Duhem relation** is also obtained [Andreev-Hawking effect @ 23:02].
- **Floquet-Goldstone modes**: spontaneous breaking of continuous symmetries in Floquet states produces zero-**quasi**-frequency (not zero-frequency) modes [Andreev-Hawking effect @ 19:10–19:36].

---

## 3. Concrete Evidence, Experiments & Examples Cited

| Experiment | Year | Key Result | Status |
|---|---|---|---|
| **Jeff Steinhauer (Technion)** — first BEC black hole | 2010 | Created analog black hole using step potential ("waterfall") | Established [Andreev-Hawking effect @ 09:10] |
| **Steinhauer** — first claimed Hawking observation | 2016 | Observed "Hawking mustache" (particle-antiparticle correlations) | Established qualitatively; quantitative mismatch [Andreev-Hawking effect @ 09:10–09:59] |
| **Steinhauer** — black hole laser claim | 2014 | Later re-explained as Cherenkov-Landau radiation | Re-interpreted [Andreev-Hawking effect @ 12:40, 14:03] |
| **Speaker's improved experiment** (postdoc with Steinhauer) | ~2021 | 97,000 repetitions over 124 days; measured Hawking temperature; good agreement with truncated Wigner Monte Carlo simulations | Established [Andreev-Hawking effect @ 10:24–11:19] |
| **2021 experiment** — inner horizon observation | 2021 | Observed white hole (inner horizon), Cherenkov-Landau stimulated Hawking radiation, "Hawking claw" signatures | Established [Andreev-Hawking effect @ 13:33–14:03] |
| **Steinhauer 2022** — reconfirmation | 2022 | Used speaker's computer code to confirm 2014 experiment was Cherenkov-Landau radiation | Established [Andreev-Hawking effect @ 14:03–14:20] |

**Named scientists mentioned:**
- **Stephen Hawking** — Hawking radiation [Established]
- **William Unruh** — analog gravity / sonic black holes (1980s) [Established]
- **Fernando Solés** — Andreev-Hawking connection [Established]
- **Jeff Steinhauer** (Technion, Haifa) — experimental BEC black holes [Established]
- **Jacobson** — black hole laser prediction (1990s), "thin mustache mystery" [Established]
- **Garay** — 2000 proposal for BEC analog gravity (speaker's professor at Complutense) [Established]
- **Cirac, Anglin, Soler** — co-authors of the 2000 Garay et al. proposal [Established]
- **"Samuel Yauti and Vladimir El Tsov"** — likely garbled transcription of time crystal pioneers (possibly Shapere & Wilczek, or others) [Debated — names uncertain from transcript]

---

## 4. Key Takeaways

1. **Hawking radiation is universal**: It arises from any subsonic-to-supersonic transition in any fluid, not just gravitational systems. The essential mechanism is Bogoliubov vacuum mismatch [Andreev-Hawking effect @ 04:24].

2. **Andreev-Hawking duality**: The Hawking effect in BECs has a dual description as spontaneous Andreev reflection—particle-antiparticle pair creation at sonic horizons mirrors electron-hole conversion at superconductor interfaces [Andreev-Hawking effect @ 07:41–08:27].

3. **Experimental milestone**: After decades of theoretical prediction, the Hawking effect has been observed in BEC analogs with quantitative agreement with theory (temperature measurement, correlation functions) [Andreev-Hawking effect @ 10:24–11:19].

4. **Black hole laser remains unobserved**: Cherenkov-Landau radiation from the inner horizon competes with and typically suppresses the black hole laser instability [Andreev-Hawking effect @ 14:20].

5. **Spontaneous Floquet states are universal**: Any superfluid flowing above a critical velocity past an obstacle undergoes a phase transition to a soliton-emitting periodic state (CSS), which is a spontaneous Floquet state breaking time-translation symmetry [Andreev-Hawking effect @ 17:06–17:39].

6. **Gravity as a lens for superfluid physics**: The black hole laser instability provides a deep conceptual framework for understanding nonlinear superfluid dynamics [Andreev-Hawking effect @ 15:13].

---

## 5. Open Questions, Caveats & Unresolved Limitations

### Flagged Topics

| Flagged Topic | Status | Details |
|---|---|---|
| **Space as a fluid/medium** | ⚠️ **Analogy only** | The speaker is explicit that the fluid system provides an *effective* metric for perturbations, not that space itself is a fluid. The analogy is mathematical, not ontological [Andreev-Hawking effect @ 03:10–03:53]. |
| **Emergent/discrete spacetime** | ⚠️ **Emergent effective metric** | The effective Lorentzian metric emerges from the hydrodynamic equations. This is an *analogue* gravity framework, not a claim about fundamental spacetime discreteness [Andreev-Hawking effect @ 03:26–03:53]. |
| **Origin of mass** | Not discussed | No claims about the origin of mass. |
| **Lepton generations** | Not discussed | No claims about particle physics generations. |
| **Force strengths** | Not discussed | No claims about fundamental force strengths. |
| **Dark energy** | Not discussed | No claims about dark energy. |
| **Black hole interiors** | ⚠️ **Analog only** | The "interior" of the sonic black hole is the supersonic region. No claims about real black hole interiors [Andreev-Hawking effect @ 06:49]. |
| **Pilot waves** | Not discussed | No claims about de Broglie-Bohm pilot waves. |
| **Lorentz violation** | ⚠️ **Analogue Lorentz violation** | The healing length breaks Lorentz invariance in the effective field theory, playing the role of the Planck scale. This is an analogue, not fundamental Lorentz violation [Andreev-Hawking effect @ 12:18]. |
| **Physics anomalies** | ⚠️ **Trans-Planckian problem** | Mentioned as a theoretical problem with real black holes; in analogs, the healing length provides a natural UV cutoff [Andreev-Hawking effect @ 02:12, 12:18]. |

### Unresolved Problems

1. **Black hole laser has never been observed**: Cherenkov-Landau radiation kills it. Finding experimental conditions to suppress Cherenkov radiation while enabling the laser instability is an open challenge [Andreev-Hawking effect @ 14:20].

2. **Spontaneous Hawking effect not yet realized**: The speaker states that to his knowledge, no experiment has observed the *spontaneous* Hawking effect (as opposed to the stimulated/seeded version) [Andreev-Hawking effect @ 11:19–11:37].

3. **Fate of the black hole laser / CSS**: While the numerical phase diagram (ground state vs. CSS) is established within the GPE, the full quantum fate and stability remain open [Andreev-Hawking effect @ 15:40–16:06].

4. **Temporal Goldstone modes**: The description of the "temporal Lambu-Golston mode" (Floquet-Goldstone mode associated with time-translation symmetry breaking) is presented as something "very strange" that needs further understanding [Andreev-Hawking effect @ 19:36].

5. **Information paradox & trans-Planckian problem**: Mentioned but not resolved; analog systems may provide insight but do not settle these questions for real black holes [Andreev-Hawking effect @ 02:12].

6. **Quantitative agreement history**: The early 2016 experiment had qualitative agreement but quantitative mismatch ("thin mustache mystery" per Jacobson). The improved experiment resolved this, but the full theoretical understanding of finite-temperature, finite-size effects in these systems remains challenging [Andreev-Hawking effect @ 09:59–10:40].

---

## Summary of Claim Classifications

| Claim | Classification |
|---|---|
| Hawking radiation from black holes (semi-classical) | **Established** (theoretical) |
| Unruh's sonic black hole analogy | **Established** |
| Bogoliubov dispersion in BECs | **Established** |
| Hawking effect observed in BEC analog (2016, 2021) | **Established** (experimental) |
| Andreev-Hawking duality | **Established** (theoretical, Solés) |
| Black hole laser prediction | **Established** (theoretical, Jacobson) |
| Black hole laser observation | **Not observed** — open problem |
| 2014 Steinhauer experiment = Cherenkov-Landau radiation | **Established** (re-interpreted, confirmed 2022) |
| Spontaneous Floquet states / CSS universality | **Established** (within GPE framework) |
| CSS as temporal supersolid | **Established** (theoretical) |
| Connection to time crystals | **Established** (conceptual link) |
| Healing length as Planck-scale analogue | **Established** (within analogue gravity) |
| Spontaneous Hawking effect (unseeded) | **Not yet observed** |
| Names "Samuel Yauti and Vladimir El Tsov" for time crystals | **Debated** — likely transcription error |
