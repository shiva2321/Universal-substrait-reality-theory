# E120 — Does space keep a memory of past disturbances? Gravitational-wave memory in the substrate picture (r125)

*Date: 2026-12-13. Agenda item Q7 (RESEARCH_AGENDA_v1.md). Standalone entry, not yet merged into `LAB_NOTEBOOK.md`.*
*Files: [`r125_memory_of_past_disturbances.py`](r125_memory_of_past_disturbances.py), [`results/r125_memory_of_past_disturbances.txt`](results/r125_memory_of_past_disturbances.txt), [`figures/r125_memory_of_past_disturbances_overview.png`](figures/r125_memory_of_past_disturbances_overview.png). The script runs in under a minute and needs numpy, scipy and matplotlib.*

## Question (Shivam's idea)

Nothing is static. Before the Sun there was a star that went supernova, and its effect on the substrate set the local space moving. The galaxy's black hole does the same. Then the Sun added its own effect.

E53 established two things about this idea:
- The *field* of a spherical explosion keeps no record of it (Birkhoff).
- A pull aimed at a source's past position is ruled out (Hulse–Taylor).

The one place where GR does keep a permanent record of a passing disturbance is the **gravitational-wave memory effect** (Zel'dovich & Polnarev 1974; Braginsky & Thorne 1987; Christodoulou 1991; Thorne 1992). In the medium dictionary of THEORY_CURRENT.md, the substrate's texture γ_ij carries gravitational waves. Memory means the texture does not return to its old state once the wave has passed.

## Results

**M1. What is left behind: positions, not motion.** Free masses on a ring were integrated through a strain burst using geodesic deviation in TT gauge, which is valid to first order in h.
- With a memory step: the final displacement is 0.14972 h₀, against the theory value Δh/2 = 0.15000 h₀.
- Without memory: the final displacement is −0.0003 h₀, i.e. nothing.
- In both cases the residual speed is about 5×10⁻⁵ h₀ (numerical).
- The particles end **at rest but displaced**. The record is a permanent change of distances, not a lasting flow or force.
- [Side note: with h ≈ 0.05 and fast oscillation, second-order kinetic terms appear. These lie outside the validity of the linear deviation equation, so a small h was used.]

**M2. A supernova at 10 kpc.** Neutrino memory uses h = (2G/c⁴R)∫L_ν α dt, with E_ν = 3×10⁴⁶ J.

| source | Δh |
|---|---|
| neutrinos, α = 10⁻³ | 1.6×10⁻²¹ |
| neutrinos, α = 10⁻² | 1.6×10⁻²⁰ |
| asymmetric ejecta (rough) | about 2×10⁻²¹ |

- The step rises over 0.3–5 s, i.e. about 0.03–0.5 Hz. That is below aLIGO's seismic wall but in the band of deci-Hz detectors such as DECIGO (about 10⁻²³).
- Not yet measured: there has been no Galactic supernova since detectors existed.

**M3. Mergers (Christodoulou memory, sourced by the radiated GW energy).** The formula is h = (4GE_rad/c⁴R)·sin²i(17+cos²i)/96 (Favata 2009, leading order, extended to the total E_rad; good to about a factor 2).

| event | Δh_mem | aLIGO-design SNR |
|---|---|---|
| GW150914 | 4.8×10⁻²³ | 0.2–0.4 |
| GW170817 (inspiral) | 9×10⁻²⁴ | 0.1 |
| GW190521 | 4.7×10⁻²³ | 0.1–0.2 |
| GW150914-like, edge-on | 2.4×10⁻²² | 1.1–2.2 |
| 10⁹+10⁹ M☉ pair at 100 Mpc | 2×10⁻¹⁴ | pulsar timing |

- A 3σ detection needs about 45 stacked GW150914-like events. Lasky et al. 2016 give 35–90, which agrees. No individual memory has been detected yet.
- Pulsar-timing memory-burst limits (NANOGrav 15-yr) are of order 10⁻¹⁴–10⁻¹³, with no event found.

**M4. Fluid analogue: Stokes drift.** Fluid particles were tracked under a passing deep-water wave packet.
- The net drift matches the second-order theory Δx = ωk e^{2kz} a₀²σ√π/c_g to 0.1–2%.
- The drift scales as amplitude², i.e. as the wave energy that passed.
- The particles end at rest (speeds of order 10⁻⁹ m/s afterwards).

This is the same pattern as nonlinear GW memory: a permanent displacement set by the energy flux, with no velocity left over. [Analogy, not identity. Stokes drift is a Lagrangian-mean fluid effect, and bounded packets carry a return flow (McIntyre 1981). GW memory is a change between equivalent vacua, a BMS supertranslation (Strominger & Zhiboedov 2016).]

**M5. The accumulated record.** Steps from independent events add as a random walk.

| source | assumptions | accumulated strain |
|---|---|---|
| Galactic supernovae | 1.6×10⁸ over 10¹⁰ yr, exponential disk | about 1.3×10⁻¹⁶ |
| black-hole mergers | 30 Gpc⁻³yr⁻¹ out to 4 Gpc, Euclidean, constant rate [rough] | about 3×10⁻¹⁶ |

- In total, the Earth–Sun distance has been shifted by **about 24 μm over cosmic history**.
- A single Galactic supernova at 10 kpc shifts it by about 1 nm.

## Interpretation

| Shivam's idea | Verdict |
|---|---|
| The substrate keeps a permanent record of past disturbances | **Yes** (established GR; the medium's texture is left changed) |
| The record is in what happened, set by energy that passed | **Yes**, second order in the wave, like Stokes drift |
| The record is a flow or force that drives motion today | **No.** Free bodies end at rest; only positions shift, by ~10⁻¹⁶ in total |
| Present-day orbits are set by past events | Only through initial conditions handed down by matter (E53 S2b), not through the field |

The memory effect is also the clearest sense in which the substrate has many physically different but energetically equal states. Its "vacuum" records history; this is the BMS / soft-graviton triangle. That could be a useful hook for the substrate's microscopic theory (open).

**Status:**
- M1, M3 formulas and M4: computed here.
- Memory itself: established theory, not yet measured.
- M5: rough estimate.
- **Observable test:** a Galactic supernova seen by a deci-Hz detector, or about 50–100 stacked LIGO events. A substrate whose texture relaxed back (viscous or plastic, unlike GR) would predict *no* memory, or a decaying one. A memory detection would therefore constrain such substrate models.

## References

- Zel'dovich & Polnarev 1974.
- Braginsky & Thorne 1987.
- Christodoulou 1991.
- Thorne 1992.
- Epstein 1978.
- Müller & Janka 1997.
- Favata, *ApJL* 696, L159 (2009).
- Lasky et al., *PRL* 117, 061102 (2016).
- Hübner et al., *PRD* 101, 023011 (2020).
- Agazie et al. (NANOGrav) 2023, memory search.
- Mukhopadhyay, Cardona & Lunardini 2021.
- Ajith, *PRD* 84, 084037 (2011), aLIGO noise fit.
- McIntyre 1981.
- Strominger & Zhiboedov 2016.
- Rozwadowska et al. 2021.
- GWTC-3 (LVK 2021).
