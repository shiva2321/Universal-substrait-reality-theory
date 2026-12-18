# Aydin Keser (UNSW) – Analogue stochastic gravity in strongly-interacting Bose–Einstein condensates

- **Video ID:** `ipnnef0Z1Bo` | **Channel:** New Horizons in Analogue Gravity
- **Provider / Model:** `nvidia` / `qwen/qwen4-35b-a3b`
- **Mode:** `deep_summary`

# Technical Analysis: Analogue Stochastic Gravity in Strongly-Interacting Bose–Einstein Condensates

**Speaker:** Aydin (Aidan) Keser, UNSW (formerly University of Maryland, PhD completed 2017 under Victor Galitski) [Aydin Keser @ 00:45]

---

## 1. Core Thesis & Main Problem

Keser's central claim is that one can construct a **stochastic gravity analogue** for a strongly-interacting Bose–Einstein condensate (BEC) by combining three frameworks: (i) hydrodynamic description of the superfluid, (ii) analogue gravity with an acoustic metric, and (iii) the open quantum system / Keldysh formalism to derive noise and dissipation terms. The result is a set of stochastic equations of motion for both the background fluid and the phonon excitations, analogous to the semiclassical Einstein equation with noise [Aydin Keser @ 09:04–09:34].

**Main problem addressed:** Extending the fluctuation–dissipation theorem and stochastic gravity formalism from point particles to *hydrodynamic variables* (density, velocity fields) in a superfluid, thereby deriving a "stochastic analogue gravity" framework [Aydin Keser @ 04:48].

---

## 2. Step-by-Step Mechanism / Mathematical & Physical Concepts

### 2.1 Hydrodynamic Foundation

- **Hydrodynamics** is defined as the study of many-particle systems at length scales larger than the inter-particle mean free path, so that local thermodynamic equilibrium allows writing conservation laws for density, energy, etc. [Aydin Keser @ 02:36–03:05].
- **Status: ESTABLISHED.** Standard textbook physics.

### 2.2 Analogue Gravity — Acoustic Metric

- For an **irrotational perfect fluid**, expanding the Lagrangian to first-order excitations (phonons) reveals that phonons are **null rays** in a geometry defined by the fluid's properties [Aydin Keser @ 06:07].
- The metric takes the **ADM form**, and the phonon Lagrangian becomes covariant; the equation of motion is a covariant wave equation [Aydin Keser @ 06:31].
- At the point where the local speed of sound equals the fluid velocity, a **Killing horizon** (acoustic black hole analogue) forms, which emits radiation analogous to Hawking radiation [Aydin Keser @ 06:57].
- **Status: ESTABLISHED** (Unruh 1981 and subsequent literature).

### 2.3 Semiclassical Gravity Analogy

- In real gravity, semiclassical Einstein equations read $G_{\mu\nu} = \langle \hat{T}_{\mu\nu} \rangle$, where the expectation value of the quantum stress tensor sources the classical metric [Aydin Keser @ 07:58].
- **Stochastic gravity** (Hu & collaborators) goes further: quantum fluctuations of matter fields create **noise and dissipation** on the metric, analogous to a Brownian particle in a heat bath [Aydin Keser @ 08:30].
- **Status: ESTABLISHED** as a theoretical framework (B.L. Hu et al.); the specific application to superfluids is the novel contribution here.

### 2.4 Strong-Interaction Regime & Lorentz Cutoff

- In a **strongly interacting** system, the Gross-Pitaevskii Lagrangian reduces to a perfect fluid description; the quantum pressure term becomes negligible [Aydin Keser @ 10:05].
- The stronger the interactions, the better the hydrodynamic approximation [Aydin Keser @ 10:05].
- In weakly interacting BECs, one quickly encounters **roton-like excitations** and an effective mass, breaking the phonon-only picture [Aydin Keser @ 10:38].
- In strongly interacting superfluids, the **phonon dispersion** holds up to relatively high energies where Lorentz covariance breaks down. This defines an **analogue Lorentz cutoff energy** [Aydin Keser @ 10:38].
- **Key claim:** This Lorentz cutoff energy is **much higher than the critical temperature** of the superfluid, making the framework feasible in actual superfluids [Aydin Keser @ 11:11].
- **Status: DEBATED / SPECULATIVE.** The claim that the Lorentz cutoff is well above $T_c$ is plausible for certain strongly interacting systems but is system-dependent and not universally established.

### 2.5 Background Field Formalism & Loop Expansion

- Phonons are integrated out in a background field formalism to obtain quantum corrections up to one loop [Aydin Keser @ 11:11].
- Higher-loop contributions are argued to be smaller, analogous to QED where higher loops are suppressed by powers of the fine structure constant $\alpha$ [Aydin Keser @ 11:46].
- **Status: ESTABLISHED** as a methodological analogy; the actual convergence in this strongly-coupled system is **SPECULATIVE** (unlike QED, the expansion parameter is not clearly small).

### 2.6 Equations of Motion — Semiclassical Level

- The **superfluid** obeys mass conservation and the Bernoulli equation (momentum conservation) [Aydin Keser @ 12:21].
- **Phonons** act as sources: their stress-energy tensor couples to the background fluid, creating a **back-reaction** effect [Aydin Keser @ 12:21–12:50].
- Covariant conservation of the total (background + phonon) stress tensor holds due to energy-momentum conservation [Aydin Keser @ 13:25–15:50].
- The phonons are treated as a **massless scalar field** with a standard stress tensor [Aydin Keser @ 13:25].
- **Status: ESTABLISHED** within the model.

### 2.7 Quantum Stress Tensor & Renormalization

- The quantum stress operator is **divergent** due to zero-point fluctuations; renormalization techniques (Birell & Davies prescription) are employed [Aydin Keser @ 13:50–14:16].
- In a flat (stationary fluid) case, the renormalized stress tensor average reduces to the phonon stress tensor [Aydin Keser @ 14:45].
- A cited paper shows that renormalization of zero-point energy **stabilizes liquid droplets** (quantum droplets) [Aydin Keser @ 14:16–14:45].
- **Status: ESTABLISHED** for the renormalization technique; the connection to droplet stabilization is **DEBATED** (Keser himself expresses uncertainty about whether the full interacting pressure can be captured by stress tensor renormalization alone [Aydin Keser @ 26:25]).

### 2.8 Recovery of Landau–Khalatnikov Two-Fluid Theory

- By recasting the Bernoulli equation and mass conservation, Keser **rediscovers** the Landau–Khalatnikov two-fluid theory for superfluids [Aydin Keser @ 16:12–16:38].
- **Status: ESTABLISHED** — this serves as a consistency check of the formalism.

### 2.9 Keldysh Formalism & Stochastic Equations

- The **Keldysh (closed time-path) formalism** is used, distinguishing:
  - **Virtual deformations** (quantum part, analogous to d'Alembert's virtual displacements in classical mechanics) [Aydin Keser @ 18:24].
  - **Real deformations** (classical part, associated with friction and dissipation) [Aydin Keser @ 18:50].
- This provides a **mathematical justification for noise and dissipation** in a dynamical quantum system [Aydin Keser @ 19:23].
- The effective action for phonons coupled to metric deformations yields kernels; time-reversal properties determine which tensors cause dissipation [Aydin Keser @ 19:23–19:58].
- Equations of motion are written with **noise terms** on the right-hand side, related to stress-tensor correlators [Aydin Keser @ 19:58–20:26].
- A **fluctuation–dissipation theorem** is proven, relating noise and dissipation tensors [Aydin Keser @ 20:26].
- **Status: ESTABLISHED** as a formal derivation within the model.

### 2.10 Navier–Stokes Equations & Viscosity

- The formalism yields **Navier–Stokes-type equations** with a viscosity term [Aydin Keser @ 20:56].
- This viscosity is **not** from a classical fluid but from **internal friction due to phonons and rotons** when the superfluid is accelerated (e.g., through a Laval nozzle or a 90° bend) [Aydin Keser @ 22:59–24:18].
- In a non-accelerating superfluid, this effective viscosity is **zero**, consistent with the premise of the Landau two-fluid model [Aydin Keser @ 23:31–23:54].
- **Status: ESTABLISHED** as a derived result; the effective description of eliminating phonons to get a viscous single-fluid description is **DEBATED** in the sense that it is an approximation whose validity depends on the regime.

---

## 3. Concrete Evidence, Experiments, or Examples Cited

| Item | Detail | Status |
|------|--------|--------|
| **Protani (Florent Michel et al.) paper** on Hawking radiation in BECs | First paper that motivated Keser's work; described as "very well written" | Reference [Aydin Keser @ 01:36–02:20] |
| **Hydrodynamics in graphene & ultra-pure heterostructures** | Cited as recent applications of hydrodynamic description to electron systems | Established [Aydin Keser @ 03:05] |
| **Quantum droplet stabilization paper** (Schomas, Lorian Schomas et al.) | Shows zero-point energy renormalization stabilizes droplets | Debated connection [Aydin Keser @ 14:16, 24:56] |
| **Birell & Davies, *Quantum Fields in Curved Space*** | Standard reference for renormalization of stress tensor | Established [Aydin Keser @ 14:16] |
| **Bilbino, Fagnotti, Fabri, Procopio** proposals | Birell-Davies renormalization in conformally flat cases | Reference [Aydin Keser @ 15:19] |
| **Ian Spielman** experimental collaboration | Experimental side of stochastic effects in BECs/superfluids with Galitski's group | Reference [Aydin Keser @ 03:55] |

**No direct experimental data or numerical simulations are presented in this talk.** The work is entirely theoretical.

---

## 4. Key Takeaways

1. **Unified framework:** Keser constructs a Venn-diagram-style synthesis of condensation physics, analogue gravity, stochastic gravity, and open quantum systems into a single "stochastic analogue gravity" formalism [Aydin Keser @ 09:04–09:34].

2. **Strong interactions are essential:** The hydrodynamic/perfect-fluid approximation and the phonon-only description require strongly interacting systems; weakly interacting BECs introduce rotons and effective masses that complicate the picture [Aydin Keser @ 10:05–10:38].

3. **Consistency checks pass:** The formalism recovers (a) the Landau–Khalatnikov two-fluid theory and (b) a fluctuation–dissipation theorem, providing internal consistency [Aydin Keser @ 16:12, 20:26].

4. **Analogue Lorentz violation:** The phonon dispersion relation breaks Lorentz covariance at a cutoff energy, which is claimed to be above $T_c$ [Aydin Keser @ 10:38–11:11].

5. **Effective viscosity from phonons:** Eliminating phonon degrees of freedom yields a Navier–Stokes-like equation with internal friction, vanishing in the non-accelerating limit [Aydin Keser @ 22:59–24:18].

6. **Aberration of sound waves** due to background metric fluctuations is suggested as a physical implication but is not developed [Aydin Keser @ 20:56].

---

## 5. Open Questions, Caveats, & Unresolved Limitations

### Explicitly Acknowledged by Keser

| Question | Quote / Reference |
|----------|-------------------|
| Can the formalism describe **quantum droplets** and supersolids where quantum fluctuations stabilize complex many-body states? | "I don't know whether in an actual system you can get the full details of the interacting part, the pressure part, simply by renormalizing the stress tensor. I don't know the answer to that question." [Aydin Keser @ 26:14–26:25] |
| **Aberration of sound waves** from metric fluctuations — physical implication not understood | "I didn't have time to really understand this so far." [Aydin Keser @ 20:56] |
| **Extension to other dimensions or setups** | "I will be interested to see how we can apply this to various systems in different dimensions or setups." [Aydin Keser @ 21:23] |

### Flagged Items Per Instructions

| Flag Category | Finding |
|---------------|---------|
| **Space as fluid/medium** | The acoustic metric is emergent from a fluid; phonons propagate as if in curved spacetime. This is the standard analogue gravity paradigm — **not** a claim that real spacetime is a fluid. [Aydin Keser @ 05:43–06:07] |
| **Emergent/discrete spacetime** | The analogue spacetime is **emergent** from the condensate but is treated as continuous. No discreteness is discussed. |
| **Origin of mass** | Not addressed. |
| **Lepton generations** | Not addressed. |
| **Force strengths** | Not addressed. |
| **Dark energy** | Not addressed. |
| **Black hole interiors** | Not addressed. Only the horizon and Hawking-like radiation are mentioned. |
| **Pilot waves** | Not addressed. |
| **Lorentz violation** | **FLAGGED.** An analogue Lorentz cutoff is introduced where phonon dispersion breaks covariance [Aydin Keser @ 10:38]. This is an *analogue* of Lorentz violation in the emergent metric, not fundamental Lorentz violation in real spacetime. |
| **Physics anomalies** | The recovery of Landau–Khalatnikov theory from the stochastic gravity framework is noted as "very surprising" [Aydin Keser @ 17:09], but this is a consistency result, not an anomaly. |

### Additional Limitations Not Explicitly Stated

- **No experimental verification** is presented; the entire work is theoretical.
- The **loop expansion convergence** in a strongly-coupled system is assumed by analogy to QED but is not proven; the expansion parameter in a strongly interacting superfluid is not the fine structure constant.
- The treatment assumes **irrotational flow** (perfect fluid), which limits applicability to systems with vortices.
- The **renormalization of the stress tensor** and its absorption into the pressure term is a key technical step whose physical validity for real systems remains open [Aydin Keser @ 25:43–26:25].

---

## Named Scientists Mentioned

| Scientist | Context | Reference |
|-----------|---------|-----------|
| **Victor Galitski** (Galitsky) | Keser's PhD advisor, University of Maryland | [Aydin Keser @ 00:45] |
| **Florent Michel** (Protani paper first author) | Wrote the Hawking radiation in BECs paper that inspired Keser | [Aydin Keser @ 01:52] |
| **B.L. Hu** (Baylock Hu) | Led the stochastic gravity program at University of Maryland | [Aydin Keser @ 05:13, 07:27] |
| **Justin (Hurst?)** | Research group member | [Aydin Keser @ 03:55] |
| **Hilary Hurst** | Research group member | [Aydin Keser @ 03:55] |
| **Dimitri Efimkin** | Research group member | [Aydin Keser @ 03:55] |
| **Ian Spielman** | Experimental collaborator | [Aydin Keser @ 03:55] |
| **Protani** (late) | Condolences expressed; likely "Protasov" or similar | [Aydin Keser @ 01:02] |
| **Birell & Davies** | Authors of *Quantum Fields in Curved Space* | [Aydin Keser @ 14:16] |
| **Bilbino, Fagnotti, Fabri, Procopio** | Proposed stress tensor calculations in conformally flat cases | [Aydin Keser @ 15:19] |
| **Schomas / Lorian Schomas** | Quantum droplets / supersolids paper | [Aydin Keser @ 24:56] |
| **Landau & Khalatnikov** | Two-fluid theory of superfluids | [Aydin Keser @ 16:12] |
| **Unruh** (implied) | Originator of analogue gravity concept | [Aydin Keser @ 05:43 context] |
| **Ehrenfest** | Ehrenfest theorem cited | [Aydin Keser @ 04:23] |
| **d'Alembert** | Virtual displacements in 18th-century classical mechanics | [Aydin Keser @ 18:24] |

---

## Equations & Formal Structures Referenced (Not Explicitly Written)

1. **ADM metric** for the acoustic geometry [Aydin Keser @ 06:31]
2. **Covariant wave equation** for phonons in the acoustic metric [Aydin Keser @ 06:31]
3. **Semiclassical Einstein equation:** $G_{\mu\nu} = \langle \hat{T}_{\mu\nu} \rangle$ [Aydin Keser @ 07:58]
4. **Gross-Pitaevskii Lagrangian** reduced to perfect fluid Lagrangian [Aydin Keser @ 10:05]
5. **Bernoulli equation + mass conservation** ↔ Landau–Khalatnikov two-fluid equations [Aydin Keser @ 16:12–16:38]
6. **Keldysh effective action** for phonons coupled to metric deformations [Aydin Keser @ 19:23]
7. **Fluctuation–dissipation theorem** relating noise and dissipation kernels [Aydin Keser @ 20:26]
8. **Navier–Stokes equations** with phonon-induced viscosity [Aydin Keser @ 20:56]
9. **Stress-energy tensor** of massless scalar field (phonons) [Aydin Keser @ 13:25]

No explicit numerical values, coupling constants, or dimensionless parameters are provided in the talk.
