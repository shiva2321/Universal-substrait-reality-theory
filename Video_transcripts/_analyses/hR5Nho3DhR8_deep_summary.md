# M. Jacquet Quantum vacuum excitation of quasi-normal mode in  analog model of black hole spacetime

- **Video ID:** `hR5Nho3DhR8` | **Channel:** QSimFP
- **Provider / Model:** `nvidia` / `qwen/qwen4-35b-a3b`
- **Mode:** `deep_summary`

# Technical Analysis: Quantum Vacuum Excitation of Quasi-Normal Modes in an Analog Model of Black Hole Spacetime

**Speaker:** M. Jacquet, Laboratoire Kastler-Brossel
**Collaborators:** Jacopo Carusotto, Luca Giacomelli, Malou Joly, Quentin Valnet

---

## 1. Core Thesis & Main Problem

The central thesis is that **Hawking radiation** — the thermal emission from black holes arising from vacuum fluctuation excitation at the horizon — can be simulated in a laboratory setting using **polaritons** (hybrid photon-exciton quasi-particles in a semiconductor microcavity) as a quantum fluid of light [M. Jacquet @ 01:29]. The specific novel result is the observation of **quasi-normal mode (QNM) excitation** from the quantum vacuum, enabled by the system being **out of thermal equilibrium** [M. Jacquet @ 01:29].

The main problem addressed: real black holes produce Hawking radiation with an outflux so small it cannot be observed directly, and the extreme blueshift of in-modes (e^50 in Planck-scale frequencies) raises trans-Planckian issues [M. Jacquet @ 03:10–03:59]. Analog gravity circumvents these problems by engineering effective curved spacetimes in laboratory systems.

---

## 2. Step-by-Step Mechanism / Mathematical & Physical Concepts

### 2.1 Hawking Effect in Black Hole Spacetime
- In a spacetime diagram of a collapsing star, **in-modes** (from past null infinity) and **out-modes** (to future null infinity) are not the same basis because curvature changes through time [M. Jacquet @ 02:19].
- In-modes blueshift, out-modes redshift through the collapsing shell [M. Jacquet @ 02:19].
- The redshift largely exceeds the blueshift, causing **mixing of positive and negative frequency modes** (or equivalently, creation and annihilation operators) when the Bogoliubov β-coefficient is non-trivial [M. Jacquet @ 02:47].
- Consequently, the **in-vacuum ≠ out-vacuum**, yielding thermal emission [M. Jacquet @ 03:10].

### 2.2 Trans-Planckian Problem
- The surface gravity of a black hole gives frequencies of order **e^50** (dimensionless, in Planck units) for the in-modes [M. Jacquet @ 03:30].
- This is a **trans-Planckian problem** — potentially requiring microphysics near the horizon [M. Jacquet @ 03:30].
- **Status: Established** (well-known theoretical issue).

### 2.3 Analog Gravity Framework
- The idea: treat the curvature of spacetime as an **effective geometry** for waves propagating on a medium [M. Jacquet @ 04:29].
- **Unruh's proposal (1981):** Showed that the wave equation for sound in a superfluid can be cast into the exact same form as the wave equation for a massless scalar field on the Schwarzschild spacetime [M. Jacquet @ 05:36–06:09].
- Generalized to other spacetimes by **Matt Visser** [M. Jacquet @ 06:09].
- **Status: Established** (published, widely accepted theoretical framework).

### 2.4 The Waterfall Analogy (Unruh)
- A fish swimming upstream in a river encounters a point where the flow velocity exceeds the fish's maximum speed — this is the **acoustic event horizon** [M. Jacquet @ 05:09].
- Sound waves emitted by the fish beyond this point are infinitely redshifted and cannot escape [M. Jacquet @ 05:09].
- **Status: Established** (pedagogical analogy, physically sound).

### 2.5 Polariton Quantum Fluid Platform
- **Photons in vacuum** are massless and non-interacting [M. Jacquet @ 08:14].
- To create a quantum fluid of light, one must engineer:
  - An **effective mass** for photons (from cavity confinement) [M. Jacquet @ 10:32].
  - **Interactions** between photons (via coupling to semiconductor excitons) [M. Jacquet @ 09:12].
- Two implementations at LKB:
  1. **Hot rubidium vapor cell** (Kerr medium, conservative dynamics) [M. Jacquet @ 08:44].
  2. **Semiconductor microcavity** (cavity polaritons, dissipative dynamics) — the focus of this talk [M. Jacquet @ 09:12].

### 2.6 Microcavity System Details
- **Cavity structure:** Two distributed Bragg reflectors (DBRs), very high reflectivity [M. Jacquet @ 09:40].
- **Quality factor (finesse):** Order of **10,000** [M. Jacquet @ 09:59].
- **Temperature:** Cryogenic, approximately **12 K and below** [M. Jacquet @ 11:46].
- **Quantum well:** Semiconductor layer inside cavity; photon separates electron from exciton; photon gets "dressed" by exciton [M. Jacquet @ 10:56].
- **Strong coupling condition:** Rabi splitting must exceed the lifetime of both excitons and photons [M. Jacquet @ 11:27].
- **Eigenstates:** Upper polariton branch (high frequency) and lower polariton branch (low frequency) [M. Jacquet @ 12:11].
- All dynamics of interest occur on the **lower polariton branch** [M. Jacquet @ 12:11].

### 2.7 Governing Equation: Driven-Dissipative Gross-Pitaevskii Equation
- Polariton dynamics governed by the **Gross-Pitaevskii equation** (non-linear Schrödinger equation) [M. Jacquet @ 12:54]:
  - Kinetic energy term
  - Density-dependent interaction term: **g·n** (g = polariton-polariton interaction constant, n = density)
  - Loss term: **γ** (radiative losses from photon leakage)
  - Pump term: F (injected photons)
- The equation is **modified to driven-dissipative** form [M. Jacquet @ 13:19].
- **Key point:** Even if the pump exactly compensates losses, the system is **out of thermal equilibrium** — photons constantly leak out [M. Jacquet @ 13:45].
- **Status: Established** (standard theoretical framework for polariton condensates).

### 2.8 Optical Control and Detection
- **Input:** Laser intensity → polariton density; laser phase → fluid velocity [M. Jacquet @ 14:15].
- **Detection:** Polariton density → output intensity; fluid velocity → output phase [M. Jacquet @ 14:43].
- Beam shaping via **spatial light modulator** (SLM) [M. Jacquet @ 16:12].
- Laguerre-Gaussian modes (orbital angular momentum) produce circular rings; interference with reference beam gives phase map [M. Jacquet @ 15:13–15:43].
- **Speed of excitations** ∝ √(density); **fluid velocity** ∝ ∇(phase) [M. Jacquet @ 16:12].

### 2.9 Detuning and Bistability
- The **equation of state** depends critically on the **detuning** between polariton frequency and pump frequency [M. Jacquet @ 16:44].
- For certain intensity ranges, the equation of state has **two solutions** → **hysteresis cycle** (bistability) [M. Jacquet @ 17:15–17:45].
- Width of hysteresis depends on wave number [M. Jacquet @ 17:45].
- At the **upper turning point** of bistability, with detuning matching g·n, the system behaves like a **superfluid** with phonon-like excitations [M. Jacquet @ 18:11].
- Away from this point, a **gap opens** between dispersion branches — this is **out-of-equilibrium physics** [M. Jacquet @ 19:11–19:39].
- At low density on the lower branch, branches meet; plateaus appear [M. Jacquet @ 19:39].
- **Status: Established** (experimentally observed, recently obtained data from the group) [M. Jacquet @ 20:06].

### 2.10 Creating an Acoustic Horizon
- **Proposal by Dmitry Solnyshkov and collaborators** [M. Jacquet @ 22:00]:
  - Pump microcavity with a **Gaussian beam** → density decreases with x [M. Jacquet @ 22:00].
  - Speed of sound = √(density) → decreases with x [M. Jacquet @ 22:00].
  - Phase of fluid increases with x → fluid velocity increases [M. Jacquet @ 22:00].
  - Where flow velocity exceeds speed of sound → **acoustic horizon** [M. Jacquet @ 21:01].
- Subsonic region = "outside"; supersonic region = "inside" [M. Jacquet @ 21:01].
- **Status: Proposed and experimentally implemented** [M. Jacquet @ 22:00].

### 2.11 Mode Mixing and Hawking Radiation Prediction
- In the fluid frame, positive frequencies carry positive-norm modes; negative frequencies carry negative-norm modes [M. Jacquet @ 22:54].
- Doppler shift from fluid frame to lab frame modifies dispersion, especially in supersonic region [M. Jacquet @ 23:26].
- Negative-norm branch is **pulled up to positive frequencies** in the supersonic region [M. Jacquet @ 23:26].
- This enables **coupling of positive and negative norm modes across the horizon** [M. Jacquet @ 23:26].
- Outside (subsonic): 1 mode left + 1 mode right [M. Jacquet @ 23:50].
- Inside (supersonic): 2 modes left + 2 modes right [M. Jacquet @ 23:50].
- Mixing of creation/annihilation operators at the interface → **Hawking radiation** [M. Jacquet @ 24:12].

### 2.12 Second-Order Correlation Function Measurement
- Measure **g^(2)(x, x')** as a function of space using two scanning detectors [M. Jacquet @ 24:12].
- Horizon located at approximately **12.5–13 μm** [M. Jacquet @ 24:40].
- Correlation map shows:
  - Bottom-left corner: outside-horizon correlations [M. Jacquet @ 24:40].
  - Top-right corner: inside-horizon correlations [M. Jacquet @ 24:40].
  - Top-left and bottom-right: **cross-correlations** between inside and outside [M. Jacquet @ 24:40].
- Solnyshkov et al. predicted the "white shape" of correlations from Hawking radiation and its partner mode [M. Jacquet @ 25:10].
- **Status: Established** (prediction confirmed by calculation and experiment).

### 2.13 Horizon Steepness Problem and Defect Solution
- Without a defect, at correlation level **10⁻⁵**, Hawking correlations are essentially invisible [M. Jacquet @ 25:34].
- **Jacopo Carusotto's interpretation:** The horizon is not steep enough for strong emission [M. Jacquet @ 26:03].
- **Solution:** Insert a **defect** (e.g., a wire) in the cavity to modify the polariton potential near the horizon, making it **much steeper** [M. Jacquet @ 26:03–26:32].
- With the steep horizon: at **10⁻⁵** correlation level, traces appear leaving the horizon at **~90°**, extending for **~25 μm** [M. Jacquet @ 27:04].
- Additional traces identified as **Hawking radiation** and the **quasi-normal mode** (inside) and the **partner mode** (inside) [M. Jacquet @ 27:04].
- **Status: Established** (theoretical prediction + experimental confirmation).

### 2.14 Experimental Implementation by Bloch Group (C2N, Paris)
- Jacqueline Bloch's group at C2N implemented a transonic configuration in polariton flow [M. Jacquet @ 27:36].
- Gaussian-shaped beam; polariton fluid propagates **ballistically** across the defect [M. Jacquet @ 27:36–28:09].
- Real 1D propagation observed [M. Jacquet @ 28:09].
- **Status: Established** (experimental data shown).

---

## 3. Concrete Evidence, Experiments, and Examples Cited

| Experiment/System | Description | Reference |
|---|---|---|
| Surface waves in water (flume) | Waterfall configuration with increasing flow speed | [M. Jacquet @ 06:53] |
| Non-linear optics | Analog horizon experiments | [M. Jacquet @ 06:53] |
| Atomic BEC (Rb, Li) | Quantum fluid analog | [M. Jacquet @ 07:21] |
| Liquid helium | Superfluid analog | [M. Jacquet @ 08:14] |
| Hot rubidium cell (Kerr medium) | Conservative polariton dynamics at LKB | [M. Jacquet @ 08:44] |
| Semiconductor microcavity polaritons | Main platform — dissipative quantum fluid of light | [M. Jacquet @ 09:12] |
| Laguerre-Gaussian beam experiment | Vortex/circulation in polariton fluid; density and phase maps | [M. Jacquet @ 15:13] |
| Dispersion relation measurements | Three regimes: turning point, gapped, low-density | [M. Jacquet @ 20:06] |
| g^(2) correlation measurement | Horizon at ~13 μm; correlation map | [M. Jacquet @ 24:12] |
| Defect-enhanced horizon (C2N/Bloch group) | Steep horizon, QNM traces at 10⁻⁵ | [M. Jacquet @ 27:36] |

---

## 4. Key Takeaways

1. **Analog gravity is experimentally viable:** Polariton microcavities provide a controllable, fully optical platform for simulating quantum field theory in curved spacetime [M. Jacquet @ 07:46].

2. **Out-of-equilibrium physics is essential:** The driven-dissipative nature of the polariton system — far from thermal equilibrium — is what enables the observation of QNM excitation [M. Jacquet @ 01:29, 13:45].

3. **Horizon steepness matters critically:** A smooth Gaussian density profile produces too weak a signal; a defect is needed to steepen the horizon sufficiently for observable correlations [M. Jacquet @ 26:03].

4. **Full optical control:** Density, phase, velocity, and beam shape can all be controlled optically via SLM and laser parameters [M. Jacquet @ 14:15–16:12].

5. **QNM signatures observed:** With the defect, correlation traces at ~90° extending ~25 μm are consistent with Hawking radiation and quasi-normal mode excitation [M. Jacquet @ 27:04].

---

## 5. Open Questions, Caveats, and Unresolved Limitations

### Flagged Topics

| Flag Category | Content | Status |
|---|---|---|
| **Space as fluid/medium** | The entire analog gravity framework treats spacetime curvature as an effective geometry for waves on a medium (polariton fluid). The "flow" of the polariton fluid creates an effective metric analogous to curved spacetime. | **Established** as a theoretical framework; the analogy is mathematically exact for the wave equation but does not imply spacetime *is* a fluid. |
| **Origin of mass** | Photons acquire an **effective mass** from cavity confinement (parabolic dispersion) and from exciton dressing. This is explicitly an *effective* mass, not a statement about the Higgs mechanism or fundamental mass generation. | **Established** (effective mass in condensed matter); no claim about fundamental mass origin. |
| **Black hole interiors** | The "inside" of the acoustic horizon is discussed: modes inside are supersonic, with 2 left-moving and 2 right-moving modes. The partner mode falls inside. No claim about actual black hole interior physics. | **Established** within the analog model. |
| **Trans-Planckian problem** | Explicitly mentioned as an open issue: e^50 frequencies for in-modes, possibly requiring microphysics near the horizon. | **Open problem** [M. Jacquet @ 03:30]. |
| **Dark energy** | Not mentioned. | — |
| **Lepton generations** | Not mentioned. | — |
| **Force strengths** | Not mentioned. | — |
| **Pilot waves** | Not mentioned. | — |
| **Lorentz violation** | Not mentioned. The analog system breaks Lorentz invariance for the polariton dispersion, but this is a feature of the medium, not a claim about fundamental Lorentz violation. | — |
| **Emergent/discrete spacetime** | Not discussed. | — |
| **Physics anomalies** | The out-of-equilibrium gap opening in the dispersion relation is noted as "out of equilibrium physics" with no equilibrium analogue. | **Established** (experimental observation). |

### Unresolved Limitations

1. **Signal strength:** Even with the defect, correlations are only visible at the **10⁻⁵** level — extremely weak [M. Jacquet @ 25:34, 27:04].
2. **1D limitation:** The experiments are essentially one-dimensional; extension to higher dimensions remains challenging [M. Jacquet @ 06:53].
3. **Speed of sound assumed constant:** The analysis takes the speed of sound as constant while varying flow velocity [M. Jacquet @ 21:01] — this is an approximation.
4. **Thermal equilibrium:** The system is fundamentally out of equilibrium, which means thermodynamic quantities (temperature, chemical potential) require careful definition [M. Jacquet @ 13:45].
5. **Trans-Planckian issue in analogs:** Whether the analog system fully resolves the trans-Planckian problem of real black holes is not addressed [M. Jacquet @ 03:30].

---

## Named Scientists Referenced

| Scientist | Contribution | Status |
|---|---|---|
| **Stephen Hawking** | Hawking radiation / thermal emission from black holes | Established |
| **William Unruh** | Analog gravity proposal (1981 PRL); waterfall analogy; sound in superfluid ↔ massless scalar field on Schwarzschild | Established |
| **Matt Visser** | Generalization of analog gravity to other spacetimes | Established |
| **Dmitry Solnyshkov** | Proposal for acoustic horizon in polariton flow | Established (proposed, implemented) |
| **Jacopo Carusotto** | Interpretation of weak signal; defect proposal for steepening horizon; first correlation calculation | Established |
| **Jacqueline Bloch** | Experimental implementation of transonic polariton configuration at C2N, Paris | Established |
| **Luca Giacomelli** | Collaborator (PhD with Jacopo, now in Paris) | — |
| **Malou Joly, Quentin Valnet** | Students in quantum optics group at LKB | — |

---

## Key Numbers with Units

| Quantity | Value | Context |
|---|---|---|
| Cavity finesse | ~10,000 | Microcavity quality factor [M. Jacquet @ 09:59] |
| Operating temperature | ~12 K and below | Cryogenic requirement for strong coupling [M. Jacquet @ 11:46] |
| Horizon position | ~12.5–13 μm | Location in correlation measurement [M. Jacquet @ 24:40] |
| Correlation visibility threshold | 10⁻⁵ | Level at which Hawking/QNM traces appear [M. Jacquet @ 25:34, 27:04] |
| QNM trace extent | ~25 μm | Spatial extent of correlation traces [M. Jacquet @ 27:04] |
| Trans-Planckian frequency | e^50 (Planck units) | In-mode frequency at black hole horizon [M. Jacquet @ 03:30] |

---

## Equations Referenced

1. **Gross-Pitaevskii equation** (non-linear Schrödinger): kinetic term + g·n (interaction) + γ (loss) + F (pump) [M. Jacquet @ 12:54–13:19]
2. **Driven-dissipative Gross-Pitaevskii equation**: modified GP with explicit pump and loss terms [M. Jacquet @ 13:19]
3. **Equation of state**: n(F) with bistability/hysteresis; depends on detuning δ [M. Jacquet @ 16:44–17:45]
4. **Bogoliubov transformation**: mixing of in/out modes via β-coefficient [M. Jacquet @ 02:47]
5. **Sound speed relation**: c_s ∝ √n (proportional to square root of density) [M. Jacquet @ 16:12]
6. **Fluid velocity**: v ∝ ∇φ (gradient of phase) [M. Jacquet @ 16:12]
7. **Doppler shift** from fluid frame to lab frame modifying dispersion [M. Jacquet @ 22:54]
