# Quantum-to-Classical Vortex Flow: Quantum Field Theory Dynamics in Rotating Curved Spacetimes

- **Video ID:** `0XUtioP6rng` | **Channel:** UK Quantum Fluids
- **Provider / Model:** `nvidia` / `qwen/qwen4-35b-a3b`
- **Mode:** `deep_summary`

# Technical Analysis: Quantum-to-Classical Vortex Flow — QFT Dynamics in Rotating Curved Spacetimes

---

## 1. Core Thesis & Main Problem

The central thesis is that **superfluid helium-4 draining vortices can serve as analog gravity simulators of rotating (Kerr-like) black hole spacetimes**, enabling laboratory study of general relativity predictions such as superradiant amplification and black hole ringdown [Quantum-to-Classical Vortex Flow @ 05:02–07:08].

The main experimental challenge is creating a **stable, irrotational, strongly circulating quantum vortex** in superfluid helium with a hollow core of near-zero density, confined within a small region, while satisfying the theoretical requirement that the velocity field be curl-free (irrotational) outside the vortex core [Quantum-to-Classical Vortex Flow @ 06:15–06:40, 08:50–09:19].

---

## 2. Step-by-Step Mechanism / Mathematical & Physical Concepts

### 2.1 Gravity Simulator Framework

| Step | Description | Status |
|------|-------------|--------|
| 1 | Take any wave equation describing fluctuations in a fluid system | **Established** |
| 2 | Rewrite it under certain assumptions as the **Klein-Gordon equation** for a massless scalar field in curved spacetime | **Established** |
| 3 | The curvature is encoded in the **acoustic metric** $g_{\mu\nu}$, which depends on the propagation speed $c$ of fluctuations and the velocity field $\mathbf{v}$ of the background medium | **Established** |

[Quantum-to-Classical Vortex Flow @ 01:52–02:24]

### 2.2 Systems Mappable to Curved Spacetime

- **Sound waves** via Navier-Stokes equations [Quantum-to-Classical Vortex Flow @ 02:24]
- **Coupled Navier-Stokes** for liquid-vapor interfaces [Quantum-to-Classical Vortex Flow @ 02:24–02:54]
- **Bose-Einstein condensates** via the Gross-Pitaevskii equation → effective Klein-Gordon equation [Quantum-to-Classical Vortex Flow @ 02:54]
- **Superfluid helium** (focus of this work) [Quantum-to-Classical Vortex Flow @ 02:54]

### 2.3 Rotating Curved Spacetime Analogy

- Rotating curved spacetimes require **2 spatial + 1 time dimensions** [Quantum-to-Classical Vortex Flow @ 05:02]
- A **draining bathtub vortex** provides the flow geometry:
  - **Radial velocity** component: if it increases the propagation speed of surface waves → creates an **effective black hole horizon** [Quantum-to-Classical Vortex Flow @ 05:56–06:15]
  - **Azimuthal velocity** component: if total velocity (radial + azimuthal) exceeds propagation speed → creates an **effective ergoregion** [Quantum-to-Classical Vortex Flow @ 06:15]

### 2.4 Key Constraint: Irrotational Flow

The mapping requires $\nabla \times \mathbf{v} = 0$ everywhere in the analogy region [Quantum-to-Classical Vortex Flow @ 06:15–06:40]. Ideally, both velocity components should scale as $1/r$. Practically, all rotational components must be confined to a **vortex core** near the drain [Quantum-to-Classical Vortex Flow @ 06:40].

### 2.5 Interface Wave Dispersion

The surface/interface waves in superfluid helium follow a dispersion relation dependent on:
- Gravitational acceleration $g$
- Surface tension $\sigma$
- Density $\rho$
- Depth of the superfluid $h$

Flow at the interface introduces a **velocity-dependent frequency shift** to these waves [Quantum-to-Classical Vortex Flow @ 15:19–15:48].

### 2.6 Minimum Propagating Frequency & Effective Potential

- For a given frequency $\omega$ and azimuthal number $m$, the dispersion relation yields two real-valued radial wave number solutions (incoming and outgoing) [Quantum-to-Classical Vortex Flow @ 20:36–20:55]
- As $\omega$ decreases, the two solutions merge and become **complex-valued** → waves become **evanescent** [Quantum-to-Classical Vortex Flow @ 20:55–21:25]
- The turning point defines the **minimum propagating frequency**, which acts as an **effective potential barrier** for waves [Quantum-to-Classical Vortex Flow @ 21:25, 27:23]

### 2.7 Velocity Reconstruction Method

1. Measure the 2D spectrum of interface waves (azimuthal number $m$ vs. frequency $\omega$) at different radii [Quantum-to-Classical Vortex Flow @ 18:26–18:58]
2. Identify the lowest excited frequencies (the "forbidden" regions with no excitations) [Quantum-to-Classical Vortex Flow @ 18:58–19:27]
3. Theoretically compute minimum propagating frequency as a function of $m$ for trial values of $v_r$ and $v_\theta$ [Quantum-to-Classical Vortex Flow @ 21:54–22:22]
4. Select the velocity pair giving the best overlap with experimental data → reconstruct $v_r(r)$ and $v_\theta(r)$ [Quantum-to-Classical Vortex Flow @ 22:22–22:53]

---

## 3. Concrete Evidence, Experiments & Examples Cited

### 3.1 Historical Proposals

| Proposal | Year | System | Status |
|----------|------|--------|--------|
| Supersonic waterfalls (Unruh) | 1981 | Fluid flow | **Established** (theoretical proposal, 40 years old) |
| Surface/gravity waves on fluid interfaces | — | Classical fluids | **Established** (propagation speed reduced by many orders of magnitude) |

[Quantum-to-Classical Vortex Flow @ 03:15–04:35]

### 3.2 Experimental Platforms for Analog Gravity

- Bose-Einstein condensates [Quantum-to-Classical Vortex Flow @ 04:35]
- Exciton-polariton systems [Quantum-to-Classical Vortex Flow @ 04:35]
- Superfluid helium-3 [Quantum-to-Classical Vortex Flow @ 04:35]
- Nonlinear optical media ("quantum fluid of light") [Quantum-to-Classical Vortex Flow @ 04:35]
- Classical water tank experiments in Nottingham (10+ years) [Quantum-to-Classical Vortex Flow @ 07:38–08:08]

### 3.3 Current Experiment: Superfluid Helium-4 Draining Vortex

**Setup:**
- Rotating propeller acting as centrifugal pump, magnetically coupled to room-temperature drive [Quantum-to-Classical Vortex Flow @ 11:32–12:03]
- Bespoke **3D-printed flow conditioner** to reduce solid-body rotation [Quantum-to-Classical Vortex Flow @ 12:03–12:29]
- Experiment enclosed in **pair of fully transparent glass dewars** for optical access [Quantum-to-Classical Vortex Flow @ 12:50–13:12]
- Draining opening at the top of the flow conditioner [Quantum-to-Classical Vortex Flow @ 12:29]

**Operating Parameters:**
- Temperature: **1.95 K** (two-fluid regime) [Quantum-to-Classical Vortex Flow @ 13:12]
- Temperature stability: fluctuations **< 1 mK** [Quantum-to-Classical Vortex Flow @ 13:12]
- Propeller speed: tunable between **0.5 and 3.5 Hz** [Quantum-to-Classical Vortex Flow @ 13:12]
- Container radius: approximately **37 mm** [Quantum-to-Classical Vortex Flow @ 28:43]

**Observed Regimes:**
- **Low propeller speed (~0.5 Hz):** Small surface dimple; vortex core filled with superfluid and individually quantized vortices → **"solid core"** regime [Quantum-to-Classical Vortex Flow @ 13:41–14:09]
- **Higher propeller speed:** Depression extends to drain → **"hollow core"** regime [Quantum-to-Classical Vortex Flow @ 14:09–14:28]

**Interface Wave Detection:**
- High-speed camera viewing superfluid interface against periodic **checkerboard pattern** from above [Quantum-to-Classical Vortex Flow @ 16:16–16:43]
- **Fourier transform profilometry** to reconstruct free interface as function of space and time [Quantum-to-Classical Vortex Flow @ 17:09–17:30]
- Wave amplitudes: **a few tens of micrometers** [Quantum-to-Classical Vortex Flow @ 17:30]

**Key Quantitative Results:**
- Radial velocity at interface: **≈ 0** (no significant draining at surface) [Quantum-to-Classical Vortex Flow @ 22:53–23:12]
- Azimuthal velocity fit: $v_\theta(r) = C/r + \omega r$ (circulating + solid-body rotation) [Quantum-to-Classical Vortex Flow @ 23:38–24:07]
- Circulation quanta confined in vortex core: **up to 34,000** [Quantum-to-Classical Vortex Flow @ 24:33]
- Solid-body rotation component: maxes at **~2.3% of drive frequency** [Quantum-to-Classical Vortex Flow @ 24:47–25:16]
- Standing wave patterns observed between effective potential barrier and container wall [Quantum-to-Classical Vortex Flow @ 28:18–28:43]

### 3.4 Stabilization Ingredients (from Literature)

1. **Reduced density in vortex core** helps stabilize [Quantum-to-Classical Vortex Flow @ 09:19–09:48]
2. **Draining velocity component** helps [Quantum-to-Classical Vortex Flow @ 09:48]
3. **Finite temperature** (two-fluid regime) — back-action of normal component stabilizes coherent large vortex clusters [Quantum-to-Classical Vortex Flow @ 09:48–10:17]

---

## 4. Key Takeaways

1. **Superfluid helium-4 at finite temperature can sustain a giant multiply-quantized vortex** with ~34,000 circulation quanta confined in a tiny core, with the irrotational $1/r$ component dominating over solid-body rotation (which is <2.3% of drive frequency) [Quantum-to-Classical Vortex Flow @ 24:33–25:16].

2. **The hollow-core regime** drives the superfluid density in the vortex core to effectively zero, which is a key requirement for the analog gravity mapping [Quantum-to-Classical Vortex Flow @ 25:44–26:14].

3. **The minimum propagating frequency** of interface waves serves as an experimentally measurable **effective potential**, enabling reconstruction of the velocity field and confirmation of the curved-spacetime analogy [Quantum-to-Classical Vortex Flow @ 27:23–28:18].

4. **Standing wave bound states** are observed between the effective potential barrier and the container wall, analogous to quasinormal modes of black holes [Quantum-to-Classical Vortex Flow @ 28:18–29:08].

5. The **normal fluid component** at finite temperature is believed to be the stabilizing agent for the vortex configuration [Quantum-to-Classical Vortex Flow @ 25:44–26:14].

---

## 5. Open Questions, Caveats & Unresolved Limitations

| Open Question / Caveat | Status | Reference |
|------------------------|--------|-----------|
| Detailed structure of the vortex core | **Open** | [Quantum-to-Classical Vortex Flow @ 14:28] |
| Arrangement of quantized vortices near the depression | **Open** | [Quantum-to-Classical Vortex Flow @ 14:28] |
| Whether the flow is truly irrotational outside the vortex core (key requirement for analog gravity) | **Open** | [Quantum-to-Classical Vortex Flow @ 14:28–14:55] |
| Radial velocity at interface is ≈ 0 — no surface draining observed (draining occurs in the bulb, not at the surface) | **Caveat** | [Quantum-to-Classical Vortex Flow @ 22:53–23:12, 26:14] |
| Ekman layers not observed in this experiment (unlike classical bathtub vortex studies) | **Caveat** | [Quantum-to-Classical Vortex Flow @ 23:12–23:38] |
| Multiply quantized / giant vortices are "famously unstable" and break into individual quantized vortices | **Established challenge** | [Quantum-to-Classical Vortex Flow @ 08:50] |
| Clusters of singly-quantized vortices tend to fly apart | **Established challenge** | [Quantum-to-Classical Vortex Flow @ 09:19] |
| Superradiant amplification and ringdown signatures not yet demonstrated in this quantum system | **Open** | [Quantum-to-Classical Vortex Flow @ 07:08] |
| Spatial resolution needed to probe vortex angle as function of radius | **Open** | [Quantum-to-Classical Vortex Flow @ 14:55] |
| Whether the effective potential extrapolation (assuming purely circulating flow) holds beyond the field of view | **Caveat** | [Quantum-to-Classical Vortex Flow @ 27:52–28:18] |

---

## 6. Flagged Topics (Per Instructions)

### Space as a Fluid or Medium
- **Not claimed.** The talk uses the language of "gravity simulators" where fluctuations in a fluid *mimic* fields in curved spacetime. The acoustic metric is an *effective* description, not a claim that space itself is a fluid. The mapping is mathematical: wave equations in fluids can be rewritten in the form of the Klein-Gordon equation in curved spacetime [Quantum-to-Classical Vortex Flow @ 01:34–02:24]. **Status: Established methodology in analog gravity.**

### Emergent or Discrete Spacetime
- **Not discussed.** No claims about the fundamental nature of spacetime are made. The curved spacetime is an effective, emergent description *within the fluid*, not a claim about actual spacetime.

### Origin of Mass
- **Not discussed.** The Klein-Gordon equation is used for a *massless* scalar field [Quantum-to-Classical Vortex Flow @ 01:52].

### Lepton Generations
- **Not discussed.**

### Force Strengths
- **Not discussed.**

### Dark Energy
- **Not discussed.**

### Black Hole Interiors
- **Not discussed.** The analogy concerns horizons and ergoregions, not interiors.

### Pilot Waves
- **Not discussed.** No mention of de Broglie-Bohm or pilot-wave interpretations.

### Lorentz Violation
- **Not discussed.** The effective Lorentz invariance in the fluid is emergent at the level of the wave equation; no claims about fundamental Lorentz violation are made.

### Physics Anomalies
- **Not discussed.**

---

## 7. Named Scientists & Institutions

| Name | Affiliation | Contribution | Status |
|------|-------------|--------------|--------|
| Patrick Schwanchara (Schwarzschild?) | University of Nottingham | Speaker, postdoc | — |
| Unruh (W.G. Unruh) | — | Proposed supersonic waterfall analog gravity (1981) | **Established** |
| Osaka group | Osaka University | Suction vortex experiments, draining vortex in He-II | **Established** |
| Pietro, Leonardo, Oster James | University of Nottingham | Students, collaborators | — |
| Silke | University of Nottingham | PI | — |
| St. Patrick, Rose Gregory | King's College London | Collaborators | — |
| Carlo Berenghi | Newcastle University | Collaborator | — |
| Dima | — | Webinar host | — |

[Quantum-to-Classical Vortex Flow @ 00:00–00:45, 03:15–03:33, 11:32]

---

## 8. Equations & Formal Structures Referenced

| Equation/Concept | Context | Status |
|------------------|---------|--------|
| Klein-Gordon equation in curved spacetime | Target form for wave equation mapping | **Established** |
| Acoustic metric $g_{\mu\nu}$ | Encodes effective curvature; depends on $c$ and $\mathbf{v}$ | **Established** |
| Navier-Stokes equations | Starting point for sound wave mapping | **Established** |
| Gross-Pitaevskii equation | Starting point for BEC mapping | **Established** |
| Interface wave dispersion relation $\omega(k_r, k_\theta, g, \sigma, \rho, h)$ | Determines wave properties in superfluid | **Established** |
| Velocity fit: $v_\theta(r) = C/r + \omega r$ | Decomposition into irrotational + solid-body rotation | **Established** (empirical fit) |
| Minimum propagating frequency condition: $\partial \omega / \partial k_r = 0$ | Defines effective potential barrier | **Established** (derived from dispersion relation) |

[Quantum-to-Classical Vortex Flow @ 01:52–02:24, 15:19–15:48, 20:10–21:54, 23:38–24:07]

---

## Summary Assessment

This is an **experimental progress report** on a new platform for analog gravity. The theoretical framework (Unruh's 1981 proposal, acoustic metric mapping) is well-established. The novel contributions are: (1) the transition from classical water to quantum superfluid helium-4, (2) the 3D-printed flow conditioner enabling stable giant vortex formation, (3) the interface-wave-based velocity reconstruction method, and (4) the quantitative demonstration of ~34,000 confined circulation quanta with dominant irrotational flow. No speculative claims about fundamental physics (emergent spacetime, Lorentz violation, dark energy, etc.) are made. The work remains at the stage of demonstrating the platform's viability; the search for actual analog gravity signatures (superradiance, ringdown) is forthcoming.
