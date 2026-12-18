# Analogue Gravity: an overview of recent experiments

- **Video ID:** `n1d0gDdbIOw` | **Channel:** ICTP-SAIFR
- **Provider / Model:** `nvidia` / `qwen/qwen4-35b-a3b`
- **Mode:** `deep_summary`

# Technical Analysis: Analogue Gravity — Overview of Recent Experiments

**Source:** ICTP-SAIFR Lecture [Analogue Gravity: an overview of recent experiments]

---

## 1. Core Thesis & Main Problem

The central thesis is that laboratory systems — specifically draining fluid vortices — can serve as **analogue gravity** platforms to mimic curved spacetime effects, including Hawking radiation, superradiance, and cosmic inflation [Analogue Gravity @ 03:02]. The fundamental problem is that processes requiring both gravity and quantum mechanics (e.g., black hole evaporation) are practically impossible to observe directly, motivating the construction of tabletop analogues [Analogue Gravity @ 01:38].

The speaker emphasizes a bidirectional logic: use gravity ideas to predict phenomena in analogue systems, and conversely use analogue systems to generate ideas for real gravity [Analogue Gravity @ 03:32].

**Named scientists mentioned:**
- **William Unruh** — proposed analogue Hawking radiation in 1981 [Analogue Gravity @ 02:05]
- **Silke Weinfurtner** — experimental group leader, >10 years of experiments [Analogue Gravity @ 00:31]
- **August Gilmunden** — PhD student, produced key figures [Analogue Gravity @ 01:10]
- **Zel'dovich** — first proposed rotational superradiance in 1971 [Analogue Gravity @ 35:14]
- **Hawking** — original black hole radiation calculation [Analogue Gravity @ 08:46]

---

## 2. Step-by-Step Mechanism / Mathematical & Physical Concepts

### 2.1 The Waterfall Analogy (Classical)
A fluid flowing over a waterfall creates a region where flow speed exceeds the speed of sound. Sound waves produced downstream are dragged back and cannot escape — this boundary is the **analogue event horizon** [Analogue Gravity @ 05:39–07:09].

**Status: Established** — the mathematical equivalence is rigorous.

### 2.2 Effective Metric for Sound Waves
Unruh showed the equation of motion for sound waves in a fluid maps exactly onto the Klein-Gordon equation for a scalar field in curved spacetime, with an **effective metric** determined by:
- **c** = speed of sound in the fluid
- **v** = fluid flow velocity [Analogue Gravity @ 07:42–08:12]

The analogue event horizon occurs where **v = c** (fluid velocity equals wave speed) [Analogue Gravity @ 08:46].

**Status: Established** — this is the foundational mathematical result of analogue gravity.

### 2.3 Analogue Hawking Temperature
The predicted Hawking-like temperature is:

$$T_H = \frac{\hbar \, \kappa}{2\pi \, k_B \, c}$$

where κ is the **effective surface gravity**, defined as the derivative of the flow velocity at the horizon location [Analogue Gravity @ 09:20].

**Status: Established** (theoretically); **Debated** (whether analogue observation constitutes real observation of Hawking radiation).

### 2.4 Surface Waves Instead of Sound Waves
The experiments use **surface waves** (gravity-capillary waves at the air-water interface) rather than bulk sound waves. Their speed is:

$$c = \sqrt{g h}$$

where g = 9.8 m/s² (≈10 m/s²) and h = fluid depth. For h = 10 cm, c ≈ 1 m/s — **two orders of magnitude slower** than sound in water (~1500 m/s) [Analogue Gravity @ 13:39].

**Status: Established** — standard shallow-water wave mechanics.

### 2.5 Vortex Flow Background
The experimental setup uses a **draining vortex** with:
- Radial velocity: $v_r \propto d/r$ (d = drain rate)
- Angular velocity: $v_\theta \propto \Gamma/r$ (Γ = circulation)

Both inversely proportional to radius r from the drain [Analogue Gravity @ 19:32–19:56].

**Status: Established** — standard potential vortex solution.

### 2.6 Analogue Horizon Condition for the Vortex
The analogue event horizon (blocking region) forms where:

$$|v_r| = c$$

i.e., the radial flow speed equals the surface wave speed [Analogue Gravity @ 20:25].

**Status: Established.**

### 2.7 Shallow-Water Requirement & Dispersion
For the analogy to the Klein-Gordon equation to hold, the system must be in the **shallow-water regime**: wavelengths ≫ fluid depth. Otherwise, dispersive effects enter via the full dispersion relation:

$$\omega^2 = (gk + \sigma k^3/\rho)\tanh(kh)$$

In the shallow limit (neglecting surface tension), this reduces to the linear dispersion:

$$\omega = \sqrt{gh}\, k$$

giving non-dispersive wave propagation [Analogue Gravity @ 21:32–22:50].

**Status: Established.**

### 2.8 Superradiance (Rotational)
Superradiance is scattering in which the reflected wave is **amplified** by the scatterer. Zel'dovich's 1971 proposal: electromagnetic waves scattering off a rotating conducting cylinder are amplified when:

$$\omega < m\,\Omega$$

where ω is wave frequency, m is azimuthal number, Ω is angular velocity of the cylinder. The wave must be **co-rotating** (ω and m same sign); counter-propagating modes are not amplified [Analogue Gravity @ 34:53–36:12].

**Status: Established** (theoretical prediction); the analogue experimental demonstration is the subject of the 2016 experiment.

### 2.9 Trans-Planckian Problem
Tracing Hawking radiation modes backward leads to frequencies above the Planck energy — the **trans-Planckian problem** [Analogue Gravity @ 10:56]. Analogue systems with dispersive modifications at short wavelengths (analogous to how condensed matter regularizes fluids at small scales) offer a potential resolution pathway [Analogue Gravity @ 09:55–10:24].

**Status: Debated** — whether analogue systems can genuinely resolve the trans-Planckian problem remains an open question.

---

## 3. Concrete Evidence, Experiments & Examples Cited

### Experiment 1: Rotational Superradiance (2016)
- **Goal:** Extract rotational energy from a draining vortex via superradiant scattering of surface waves [Analogue Gravity @ 11:30].
- **Setup:** Circular tank, 1.5 m × 3 m, closed circuit with pump. Water enters via inlet, circulates around a central drain hole (adjustable radius, ~4 cm), exits through a "beach" wave-killer [Analogue Gravity @ 15:14–16:17].
- **Wave generation:** Adjustable wave generator with controllable frequency and amplitude [Analogue Gravity @ 16:51].
- **Flow requirements:** Irrotational, inviscid, axisymmetric, constant density (∇·**v** = 0), governed by Euler's equation [Analogue Gravity @ 17:59–18:26].

### Experiment 2: Vortex Oscillation Modes (2018)
- **Goal:** Identify characteristic oscillations of the vortex to probe the fluid flow profile itself [Analogue Gravity @ 12:03].

### Ongoing: Hawking Radiation Search
- **Goal:** Detect Hawking-like thermal radiation from the analogue event horizon in the draining vortex [Analogue Gravity @ 12:35].

### Measurement Techniques:
1. **Particle Image Velocimetry (PIV):** Small fluorescent particles seeded in the flow; high-speed imaging; cross-correlation of image blocks at decreasing scales to extract velocity field. Angular velocity confirmed to follow 1/r profile [Analogue Gravity @ 23:49–27:36].

2. **Fluorescent Surface Sensor ("black box"):** Commercial system (German, in collaboration with University of Nottingham). Projector flickers green light onto surface; two filtered cameras capture only surface fluorescence; correlations reconstruct surface topography in meters. Limitation: no internal control [Analogue Gravity @ 28:11–30:53].

3. **Fast Checkerboard Demodulation (FCD):** Orthogonal sinusoidal pattern projected on tank bottom; surface waves distort the pattern; high-speed camera (40–200+ fps, recording 10–30 s); Fourier analysis reconstructs surface height h(r, θ, t) at ~1600 spatial points. This is the primary method currently used [Analogue Gravity @ 31:28–34:24].

---

## 4. Key Takeaways

1. **The analogy is mathematically precise** in the shallow-water, irrotational, inviscid limit: surface waves on a draining vortex obey the same equation as a scalar field in curved 2D spacetime [Analogue Gravity @ 22:50–23:17].

2. **Surface waves are experimentally advantageous** over sound waves because their speed (~1 m/s) is two orders of magnitude lower, making analogue horizons achievable at laboratory flow rates [Analogue Gravity @ 13:39].

3. **The draining vortex provides a 2D analogue geometry** with both radial and angular structure, enabling superradiance (rotational energy extraction) beyond the simpler 1D waterfall picture [Analogue Gravity @ 15:14].

4. **Analogue gravity cannot replace real gravity observations** — there may always be fundamental differences in the gravitational system not captured by the analogue [Analogue Gravity @ 04:30–05:03].

5. **The trans-Planckian problem** motivates studying dispersive corrections in analogue systems, drawing on condensed matter regularization of continuum descriptions [Analogue Gravity @ 09:55–10:56].

---

## 5. Open Questions, Caveats & Unresolved Limitations

| Issue | Status | Reference |
|-------|--------|-----------|
| Can analogue observation be said to constitute observation of Hawking radiation? | **Debated** | [Analogue Gravity @ 04:02–04:30] |
| Does the trans-Planckian problem have a genuine resolution via dispersive analogue systems? | **Debated** | [Analogue Gravity @ 09:55–10:56] |
| Are there fundamental differences between the fluid system and real gravity that invalidate the analogy? | **Open** | [Analogue Gravity @ 04:30–05:03] |
| Has Hawking radiation been detected in the analogue system? | **Ongoing / Unresolved** | [Analogue Gravity @ 12:35] |
| Dispersive effects when wavelengths approach fluid depth | **Known limitation** | [Analogue Gravity @ 21:32] |
| Unknown fluid depth h as boundary condition complicates the problem vs. sound-wave analogues | **Technical challenge** | [Analogue Gravity @ 18:58] |

---

## Flagged Topics (Per Instructions)

| Topic | Present? | Notes |
|-------|----------|-------|
| **Space as fluid/medium** | ⚠️ YES | The effective metric emerges from fluid flow; spacetime geometry is *analogue* to fluid dynamics. The speaker does not claim space *is* a fluid, but the mathematical structure is identical. [Analogue Gravity @ 07:42–08:12] |
| **Emergent/discrete spacetime** | ⚠️ YES (indirect) | The trans-Planckian discussion invokes condensed-matter regularization at short wavelengths as a model for what might happen above the Planck scale — implying spacetime may have a discrete or modified structure at that level. [Analogue Gravity @ 09:55–10:56] |
| **Origin of mass** | No | Not discussed. |
| **Lepton generations** | No | Not discussed. |
| **Force strengths** | No | Not discussed. |
| **Dark energy** | No | Not discussed. |
| **Black hole interiors** | No | Not discussed. |
| **Pilot waves** | No | Not discussed. |
| **Lorentz violation** | ⚠️ IMPLICIT | The analogue system has a preferred frame (the fluid rest frame); Lorentz invariance is explicitly broken in the analogue but this is presented as a feature of the model, not a claim about real Lorentz violation. [Analogue Gravity @ 21:55] |
| **Physics anomalies** | No | Not discussed. |

---

## Summary of All Numbers with Units

| Quantity | Value | Context |
|----------|-------|---------|
| Tank dimensions | 1.5 m × 3 m | Experimental apparatus [Analogue Gravity @ 16:17] |
| Drain hole radius | ~4 cm (adjustable) | Vortex formation [Analogue Gravity @ 15:51] |
| Gravitational acceleration g | ~10 m/s² | Surface wave speed [Analogue Gravity @ 13:39] |
| Fluid depth example | 10 cm | Yields c ≈ 1 m/s [Analogue Gravity @ 13:39] |
| Surface wave speed | ~1 m/s | Two orders of magnitude below sound in water [Analogue Gravity @ 13:39] |
| Camera frame rate | 40–200+ fps | FCD measurement [Analogue Gravity @ 32:00] |
| Recording duration | 10–30 s | FCD measurement [Analogue Gravity @ 32:00] |
| Spatial resolution | ~1600 points | Surface reconstruction [Analogue Gravity @ 32:35] |
| Unruh proposal date | 1981 | Foundational paper [Analogue Gravity @ 02:05] |
| Zel'dovich proposal date | 1971 | Rotational superradiance [Analogue Gravity @ 35:14] |
| Experiments discussed | 2016, 2018 | Superradiance and vortex oscillations [Analogue Gravity @ 00:31] |
