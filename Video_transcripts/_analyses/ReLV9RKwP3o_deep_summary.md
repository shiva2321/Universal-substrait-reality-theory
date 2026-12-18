# Maxime Jacquet (Université Paris Sorbonne) – Polariton hydrodynamics for analogue gravity

- **Video ID:** `ReLV9RKwP3o` | **Channel:** New Horizons in Analogue Gravity
- **Provider / Model:** `nvidia` / `qwen/qwen4-35b-a3b`
- **Mode:** `deep_summary`

# Technical Analysis: Polariton Hydrodynamics for Analogue Gravity

**Speaker:** Maxime Jacquet (Université Paris Sorbonne)
**Collaborators:** Alberto Amo, Quentin Glorieux, Elisabeth Giacobino (Paris); Carlo Ciuti / Jacopo Carusotto (collaboration); Yuhao Liu (master's student, simulations)

---

## 1. Core Thesis & Main Problem

The central thesis is that **polaritons in semiconductor microcavities** constitute a viable platform for analogue gravity experiments—specifically, the observation of Hawking-like emission at sonic horizons—but that a critical experimental challenge remains: the predicted correlation signal is extremely weak (~10⁻⁵ amplitude), and distinguishing genuine quantum spontaneous emission from thermal/incoherent background noise is unresolved [ReLV9RKwP3o @ 22:07–22:29].

The main problem decomposes into:
- Can horizons be engineered in polariton systems? → **Yes** (demonstrated 2015) [ReLV9RKwP3o @ 01:28]
- Can Hawking-like scattering be observed at those horizons? → **Not yet demonstrated**; the 2015 experiment was never followed up with scattering observations [ReLV9RKwP3o @ 01:45]
- Can one distinguish quantum spontaneous emission from thermal noise? → **Open problem** [ReLV9RKwP3o @ 25:47]

---

## 2. Step-by-Step Mechanism / Physical Concepts

### 2.1 Polariton Formation

| Step | Description | Status |
|------|-------------|--------|
| 1 | A semiconductor quantum well (e.g., GaAs — "helium-ganium arsenide" as transcribed) is placed between two distributed Bragg mirrors forming a microcavity | Established |
| 2 | A coherent laser beam (continuous wave) pumps the quantum well | Established |
| 3 | Photons couple to electron-hole pairs (excitons) in the strong coupling regime | Established |
| 4 | Mixed exciton-photon quasiparticles called **polaritons** form, splitting into upper and lower polariton branches as a function of detuning | Established |
| 5 | The lower polariton branch is used in these experiments | Established |

[ReLV9RKwP3o @ 02:40–05:05]

### 2.2 Governing Equation

The polariton wave function obeys a **Gross-Pitaevskii equation** with two additional terms accounting for the driven-dissipative nature of the system (pumping and leakage):

- Standard GP terms: kinetic energy, potential, nonlinear interaction (χ⁽³⁾ nonlinearity)
- Additional terms: pump (source) and decay (drain)

[ReLV9RKwP3o @ 05:21–05:44]

### 2.3 Bogoliubov Excitations & Dispersion

Linearizing the GP equation around the polariton fluid yields **Bogoliubov excitations** obeying a wave equation with a specific dispersion relation dependent on the flow speed:

- **Subsonic flow** (v < c_s): positive and negative frequency branches exist (stable)
- **Supersonic flow** (v > c_s): Doppler effect pulls one branch to positive frequencies → analogue of horizon formation

[ReLV9RKwP3o @ 06:15–07:07]

**Named reference:** Jacopo's review in Modern Physics (Carusotto & Ciuti) [ReLV9RKwP3o @ 07:07]

### 2.4 Superfluidity

- Polariton density (|ψ|²) has a **bistable** relation to pump intensity
- In the upper branch of bistability, the system exhibits superfluidity: demonstrated by absence of partial reflection (undulations/fringes disappear) when a defect is encountered at sufficient power
- Experiments from 2012 (Amo group) confirmed this

[ReLV9RKwP3o @ 07:39–09:03]

### 2.5 Horizon Formation

**Mechanism:** A Gaussian pump creates a density profile where:
- Speed of sound c_s ∝ √(density) → decreases away from pump center
- Flow velocity v ∝ gradient of phase → increases as density decreases
- At the crossing point v = c_s, a sonic horizon forms naturally

[ReLV9RKwP3o @ 09:28–10:49]

**Named reference:** Solnyshkov & Malpuech, 2011 (Clermont-Ferrand group) — first realization that polaritons naturally exhibit event horizons for sound waves [ReLV9RKwP3o @ 09:28]

### 2.6 Sharp Horizon via Etched Defect

**Problem:** Natural density decrease gives a shallow gradient at the horizon → low Hawking temperature (rate of change of flow velocity at horizon determines temperature/intensity) [ReLV9RKwP3o @ 12:22]

**Solution (proposed by Jacopo Carusotto & Dario Gerace, 2012):** Etch a small defect perpendicular to the polariton wire to sharply modulate the density, creating a steep velocity gradient at the horizon [ReLV9RKwP3o @ 12:52–13:56]

**Experimental realization:** Bloch & Amo group demonstrated subsonic/supersonic flow and confirmed horizon existence [ReLV9RKwP3o @ 13:56–14:28]

### 2.7 Scattering & Correlations at the Horizon

The relevant scattering channel is **u_out → d_out**:
- u_out: positive-norm mode propagating upstream (against flow)
- d_out: negative-norm mode propagating downstream (with flow)
- Both propagate away from the horizon, carrying energy as correlated phonon pairs

[ReLV9RKwP3o @ 15:29–16:17]

**Key finding:** A dispersionless model fails to predict the correlation features; dispersion must be included for agreement with simulations [ReLV9RKwP3o @ 16:42]

### 2.8 Entanglement via Logarithmic Negativity

- Logarithmic negativity is proposed as a measure of entanglement content in the correlations
- **Critical result:** The relationship between entanglement (logarithmic negativity) and correlation coefficient is **not linear** — for low correlation coefficients, entanglement varies over ~2 orders of magnitude
- **Implication:** Measuring correlations alone does not reliably indicate entanglement; both must be measured independently

[ReLV9RKwP3o @ 19:22–21:38]

---

## 3. Concrete Evidence, Experiments & Examples Cited

| Experiment/Result | Year | Group | Status |
|---|---|---|---|
| Superfluidity in polaritons (absence of reflection at defect) | 2012 | Amo group | Established |
| Horizon creation in polariton system | 2015 | Amo, Bloch (Nguyen, lead) | Established |
| Hawking scattering observation at horizon | — | — | **Not achieved** |
| Theoretical prediction of Hawking temperature from natural gradient | 2012 | Carusotto, Gerace | Established (theory) |
| Correlation measurements in atomic BEC (analogue) | — | Mathieu (Blanqued?) | Established |
| Stimulated emission measurement | 2016 | German's group | Established |
| Numerical simulations of spontaneous emission | Recent | Yuhao Liu (Jacquet/Carusotto) | Established (simulation) |

[ReLV9RKwP3o @ 01:28, 09:03, 12:52, 14:28, 17:09, 22:29]

---

## 4. Key Numbers & Quantities

| Quantity | Value | Context | Status |
|---|---|---|---|
| Correlation amplitude | ~10⁻⁵ | Predicted Hawking signal strength in polaritons | Established (simulation) |
| Comparison to BEC experiments | ~2 orders of magnitude worse | Polaritons vs. atomic BEC signal | Established (estimate) |
| Entanglement variation at low correlations | ~2 orders of magnitude | Logarithmic negativity vs. correlation coefficient | Established (simulation) |

[ReLV9RKwP3o @ 20:37–21:09, 22:07]

---

## 5. Named Scientists & Contributions

| Scientist | Contribution | Reference Point |
|---|---|---|
| Alberto Amo | Group leader (Paris), horizon experiments | [00:03, 01:28] |
| Quentin Glorieux | Group member | [00:03] |
| Elisabeth Giacobino | Group member, polariton talks | [00:03, 22:58] |
| Jacqueline Bloch | Group leader, horizon experiment | [01:28, 13:56] |
| Nguyen | Lead of 2015 horizon experiment | [01:28] |
| Jacopo Carusotto | Collaboration, theory (review in Modern Physics) | [00:03, 07:07, 12:52] |
| Dario Gerace | Main author of 2012 defect proposal | [12:52] |
| Solnyshkov & Malpuech | 2011 paper on natural horizons | [09:28] |
| Yuhao Liu | Master's student, ran simulations | [00:35, 14:58] |
| Mathieu (Blanqued?) | Correlation calculations for BEC | [15:29, 17:09] |
| Nicolas Pavlov / Nicolas (Sangiol?) | Airy pattern interpretation; recent paper on temperature ambiguity | [17:42, 18:41] |
| Renault | Showed incoherent bath of phonons in driven-dissipative systems | [18:10] |
| Jeff | Mentioned polaritons; analogue gravity experiments | [00:44, 22:07] |
| Silke | Vortex flow experiments | [10:49, 23:24] |
| Ted | Earlier talk at workshop | [06:01] |
| David | Earlier talk at workshop | [06:01] |

---

## 6. Open Questions, Caveats & Unresolved Limitations

### 6.1 Why Was Hawking Scattering Not Observed in 2015?
Jacquet explicitly states he does not have a definitive answer but offers a "hint" — likely the extremely weak signal (10⁻⁵) combined with incoherent background noise. [ReLV9RKwP3o @ 14:28–14:31]

### 6.2 Thermal vs. Quantum Noise
- In driven-dissipative systems, there will **always** be an incoherent bath of quasi-thermal phonons in the input state (shown by Renault et al.)
- These scatter at the horizon and create noise not accounted for in simulations
- Jacquet states: "we cannot really know" how to distinguish quantum from thermal fluctuations [ReLV9RKwP3o @ 25:47–26:20]
- **Status: Open problem**

### 6.3 Temperature Ambiguity in Correlation Plots
- From Mathieu & Nicolas' recent paper: even a tiny increase in BEC temperature makes it difficult to distinguish zero-temperature (quantum) from finite-temperature curves
- Cannot reliably infer spontaneous emission from correlation plots alone [ReLV9RKwP3o @ 18:41–19:08]
- **Status: Established limitation**

### 6.4 Back-Reaction Effects
- Whether waves carrying mass flux could accumulate and produce back-reaction effects in the polariton system is unresolved
- In 1D: unknown; in 2D: actively being investigated [ReLV9RKwP3o @ 26:50–27:04]
- **Status: Open problem**

### 6.5 Undulations in Correlation Traces
- Undulations visible in correlation plots; Pavlov suggests they resemble **Airy patterns** rather than being directly related to dispersion
- Jacquet: "I don't really understand them very well" [ReLV9RKwP3o @ 17:42–18:10]
- **Status: Unresolved interpretation**

### 6.6 Entanglement Measurement Requirement
- Correlations ≠ entanglement (nonlinear relationship)
- Both must be measured independently in any future experiment [ReLV9RKwP3o @ 21:09–21:38]
- **Status: Established conclusion from simulations**

### 6.7 Comparison to BEC Experiments (Back-Reaction / Drain)
- Polaritons escape the cavity at all points (no central drain like atomic BEC)
- Constant seeding with new polaritons from the pump
- How this compares to BEC setups for back-reaction is unclear [ReLV9RKwP3o @ 27:33–28:00]
- **Status: Open problem**

---

## 7. Flagged Topics (Per Instructions)

| Topic | Present in Transcript? | Notes |
|---|---|---|
| Space as fluid/medium | **Yes** — analogue gravity framework treats polariton fluid as analogue for quantum fields in curved spacetime | Established methodology |
| Emergent/discrete spacetime | No | — |
| Origin of mass | No | — |
| Lepton generations | No | — |
| Force strengths | No | — |
| Dark energy | No | — |
| Black hole interiors | No (only horizons) | — |
| Pilot waves | No | — |
| Lorentz violation | No | — |
| Physics anomalies | No | — |

---

## 8. Analogies Used

1. **Polaritons ↔ Atomic BECs:** Explicitly drawn throughout; "very easily compared" but with limits (red question mark). Key differences: driven-dissipative vs. closed, no central drain, constant seeding. [ReLV9RKwP3o @ 01:45–02:10, 27:33]

2. **Sonic horizon ↔ Gravitational event horizon:** The crossing point where flow velocity equals sound speed is the analogue of a black hole event horizon for the Bogoliubov phonons. [ReLV9RKwP3o @ 09:28–10:49]

3. **Hawking radiation ↔ Stimulated/seeded emission:** Proposal to stimulate the analogue Hawking emission with a probe beam rather than relying on vacuum fluctuations. [ReLV9RKwP3o @ 22:29–22:58]

---

## 9. Future Directions Mentioned

1. **Measure correlations in k-space** (as proposed in Nicolas' paper) [ReLV9RKwP3o @ 22:29]
2. **Stimulate the emission** with a probe beam [ReLV9RKwP3o @ 22:58]
3. **Extend to 2D geometries** using rectangular cavities with orbital angular momentum pump to create vortex flows [ReLV9RKwP3o @ 23:24]
4. **Theme issue on analogue gravity** in Philosophical Transactions of the Royal Society A (expected publication within ~1 month of talk) [ReLV9RKwP3o @ 23:53]

---

## 10. Summary Assessment

This is a **rigorous experimental-theoretical proposal** with strong foundational work (horizon creation demonstrated, superfluidity confirmed) but a critical gap: the predicted Hawking signal is ~10⁻⁵ in amplitude, roughly two orders of magnitude below what has been achieved in atomic BEC analogue experiments, and the driven-dissipative nature of polariton systems introduces an irreducible incoherent phonon background that may mask quantum spontaneous emission. The logarithmic negativity analysis provides a genuinely novel diagnostic tool but reveals that correlations alone are insufficient to confirm entanglement. The work is honest about its limitations and represents an active, ongoing research program rather than a completed result.
