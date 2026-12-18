# E335 — How strong can a lattice electromagnetism be? The critical coupling of compact U(1) (r340)

*Date: 2026-12-14. Forces thread (E330–E339). Standalone entry.*
*Files: [`r340_compact_u1_critical_coupling.py`](r340_compact_u1_critical_coupling.py), [`results/r340_compact_u1_critical_coupling.txt`](results/r340_compact_u1_critical_coupling.txt), [`figures/r340_compact_u1_critical_coupling_overview.png`](figures/r340_compact_u1_critical_coupling_overview.png). About 10 minutes on 4 cores; `--replot` rebuilds from the cache.*

## Question

If the medium's electromagnetism is a compact U(1) gauge field on a space-plus-time cell complex, it has a deconfined Coulomb phase (a photon and a 1/r force) only below a critical coupling. Above it the medium confines charge. That is the one place where the medium's own consistency puts a number on α. (1) Where is the transition, re-measured here? (2) How much does the critical α depend on which lattice action one picks? If a choice that does not matter in the continuum changes it by tens of percent, "the medium picks its own α" cannot be a derivation.

## What I did

Metropolis simulation of 4D periodic compact U(1), L = 6 and 8, hot (random) and cold (ordered) starts, 6,000–10,000 sweeps per chain (56 chains), average plaquette ⟨cos θ_p⟩ against β = 1/e². Two standard actions with the same continuum limit: Wilson, S = −β Σ cos θ_p, and Villain, exp(−S) = Π_p Σ_n exp(−(β/2)(θ_p − 2πn)²). Coupling convention α = e²/4π = 1/(4πβ).

## Results (computed here)

| action | transition seen between | β_c | e²_c | α_c = 1/(4πβ_c) | 1/α_c | literature |
|---|---|---|---|---|---|---|
| Wilson | 1.005 and 1.015 (plaquette jumps 0.60 → 0.65) | 1.01 ± 0.01 | 0.99 | 0.079 | 12.7 | 1.0111(1) (Arnold et al. 2003) |
| Villain | 0.62 and 0.66 (0.55 → 0.65) | 0.64 ± 0.02 | 1.56 | 0.124 | 8.0 | about 0.64 (Jersák et al. 1985) |

Both match the literature; the L = 8 chains show hot–cold disagreement at the transition (first order, weak). The two actions describe the same continuum theory, yet the critical coupling differs by a factor of 1.58 (range 1.5–1.65 with the β resolution).

In numbers for this project: the critical 1/α is 8–13, which is 11–17 times smaller than the measured 137 and 4–7 times smaller than the grain value 1/55 found in E330. The fine-structure constant sits far inside the Coulomb phase, where the lattice has no say in selecting it.

## Verdict (plain words)

- **Works:** a lattice U(1) medium has a deconfined photon phase for α below about 0.08–0.12, and the real α (1/137, or 1/55 at the grain) is far below that. A medium whose electromagnetism is a Coulomb phase is consistent with the measured strength with room to spare (a factor of 4–17 in α).
- **Does not give a value:** the critical coupling changes by 58 % between two textbook actions. It is an upper bound on α at the grain, not a derivation of it. A medium that sat exactly at its own transition (a critical medium, E170) would have α_grain = 1/8 to 1/13, and running down through the Standard Model's charged content would add only about 31 to 1/α (E332 C), giving 1/α(0) of about 44 against 137; the real grain value is 1/55 for the hypercharge and weak parents (E330).
- **Not tested:** the same question for SU(2) and SU(3) (they confine at every coupling in 4D without a condensate, E331 C), the Higgs phase, and a random (non-cubic) cell complex.

Status label: **upper bound only; action-dependent**.

## References

- (from memory) Wilson, PRD 10, 2445 (1974); Guth, PRD 21, 2291 (1980); Lang, Rebbi & Virasoro, PLB 104, 294 (1981); Jersák, Lang & Neuhaus, PRL 55, 1292 (1985); Arnold, Lippert, Neuhaus & Schilling, Nucl. Phys. B (Proc. Suppl.) 119, 864 (2003). The literature values quoted in the table are from memory; the measured values above are computed here.
- E202 (flux channel), E330, E331 C, E332 C.
