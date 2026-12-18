<a id="e170"></a>
## E170 — A quantum medium made of bits: fermions, one light cone, and fixed mass ratios (2026-12-13)

*Standalone entry (new files only), to be merged into `LAB_NOTEBOOK.md` later. Thread block E170–E179 / r175–r184 ("make the medium quantum and get masses", step 4 of the coordinator's list).*

**Question (Shivam, via the coordinator):** "Make the medium quantum, and get particle masses from it." Be concrete and thorough. E110 showed that a *classical* fluid cannot be the origin of quantum behaviour, so the medium itself must be quantum. What does the simplest quantum medium actually give?

**Method (r175).** The simplest quantum medium is a ring of L quantum bits (spin-½ sites) with H = −J Σ ZᵢZᵢ₊₁ − h Σ Xᵢ − g Σ Zᵢ. Exact diagonalisation was done in momentum sectors (own numba code, up to L = 24, i.e. about 700 000 states per sector).
- **A.** At g = 0, all 2¹⁰ levels were compared with the free-fermion (Jordan–Wigner) formula.
- **B.** The particle mass was measured against h.
- **C.** At h = J and g ≠ 0 (Zamolodchikov's E8 point), the three lowest masses were found for g = 0.15–0.4 at L = 22 and 24, then extrapolated to the continuum (m₁ → 0).
- **D.** The dispersion E(k) of particles 1 and 2 was measured at k = 1–4 × 2π/22.

**Results (computed here).**

| Test | Result | Reference value |
|---|---|---|
| A. All 1024 levels of the 10-bit ring vs free fermions | max difference 5.9×10⁻¹⁴ (h/J = 1.3), 3.4×10⁻¹⁴ (0.7) | exact identity (Jordan–Wigner) |
| B. Particle mass | 2\|h − J\| (ED at L = 16: 0.6038 vs 0.6000 at h = 1.3) | — |
| C. m₂/m₁, continuum | **1.6188 ± 0.0009** | golden ratio 1.6180 (+0.8σ) |
| C. m₃/m₁, continuum | **1.978 ± 0.010** | 2cos(π/30) = 1.9890 (−1.1σ) |
| C. m₁ vs g | slope 0.530 at g = 0.15–0.25 | 8/15 = 0.533 |
| D. Speed of particle 2 / particle 1 | 1 − 0.019 (m₁ = 1.96); 1 − 0.069 (m₁ = 2.83) | 1 |

- In C, L = 22 and L = 24 agree to 2×10⁻⁴ for m₂/m₁. The error bar is the spread between a linear and a quadratic extrapolation.
- *Measured in a real material* [established]: Coldea et al. (Science 327, 177, 2010) saw the two lowest masses of the quantum Ising magnet CoNb₂O₆ approach the golden ratio near the critical field.
- In D, the mismatch scales like m₁^3.6 between the two points. That is two points only, so it is a trend, not a fit.

**Interpretation, in plain English.**
- **Bits make fermions.** A medium of simple on/off quantum bits produces particles that obey Pauli exclusion (fermions). Every one of the 1024 energy levels is exactly a set of fermions, each in a different state. This answers part of E110's open question: you do not need to put spin-½ in by hand, because a quantum medium can make it. In 1D this is the Jordan–Wigner identity. In 3D, string-net models (Levin & Wen 2003) do the same, and they also give a gauge light wave, which E71 requires.
- **One light cone can emerge.** The medium's different particles move with the same top speed, and the mismatch shrinks fast as the masses become small compared with the lattice scale. Particles that are all ripples of *one* critical medium automatically share one light cone. This is the mechanism E80 was looking for (Q8).
- **Mass ratios can be fixed with no tuning at all.** With the medium at its critical point and a small push g, the mass ratios come out as pure numbers: 1.618 and 1.989. Nothing was fitted, and the same ratio has been measured in a real magnet. So "masses from the medium with zero free parameters" is possible in principle.
- **The limit.** These ratios are of order 1. The leptons need 206.8 and 3477, and no critical-point spectrum produces gaps that large. The overall mass is also small only if the medium sits very close to its critical point (|h − J| ~ 10⁻²³ for the electron). That is the hierarchy problem, seen directly in a medium.

**Status:**
- Fermions from bits: **established, confirmed here**.
- E8 ratios: **computed here**, agreeing with established theory and with experiment.
- One shared speed: **computed here** (trend).
- Large mass hierarchies from a critical medium: **ruled out** (ratios are O(1)).

**References** (from memory unless marked): Jordan & Wigner, Z. Phys. 47, 631 (1928); Pfeuty, Ann. Phys. 57, 79 (1970); Zamolodchikov, Adv. Stud. Pure Math. 19, 641 (1989); Fonseca & Zamolodchikov, hep-th/0208016 (checked: m₁ = 4.40490858 h^(8/15)); Coldea et al., Science 327, 177 (2010) (checked via Physics Today); Levin & Wen, PRB 67, 245316 (2003); Volovik, *The Universe in a Helium Droplet* (2003).

**Files:** [`r175_quantum_bit_medium.py`](r175_quantum_bit_medium.py) (about 7 min; `--replot` uses the cache [`results/r175_quantum_bit_medium_data.npz`](results/r175_quantum_bit_medium_data.npz)), results [r175](results/r175_quantum_bit_medium.txt), figure ![E170](figures/r175_quantum_bit_medium_overview.png)
