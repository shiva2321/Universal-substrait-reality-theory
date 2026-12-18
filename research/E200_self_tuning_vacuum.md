# E200 — Can the medium cancel the 10^122 dark-energy problem on its own? A self-tuning vacuum (r205)

*Date: 2026-12-14. Open gap "cosmological constant / dark energy" (THEORY_CURRENT.md section 8). Standalone entry, not merged into `LAB_NOTEBOOK.md`.*
*Files: [`r205_self_tuning_vacuum.py`](r205_self_tuning_vacuum.py), [`results/r205_self_tuning_vacuum.txt`](results/r205_self_tuning_vacuum.txt), [`figures/r205_self_tuning_vacuum_overview.png`](figures/r205_self_tuning_vacuum_overview.png). Runs in about a minute. Needs numpy, scipy, sympy, matplotlib.*

## Question (in Shivam's words)

"Explore all the missing and still lacking points." The cosmological constant is the biggest one: the vacuum energy that a Planck-cell medium would naturally have is about 10^123 times what we see.

## The idea tested (prior art, not new)

Klinkhamer and Volovik, "Self-tuning vacuum variable and cosmological constant", arXiv:0806.2805, and later papers. The idea is the same as for any liquid or solid. A real medium in equilibrium with nothing pushing on it has zero pressure, so the big energy of its constituents is cancelled by its own internal pressure. Only a small leftover is gravitating. In their model:
- the vacuum has a conserved quantity (a four-form field strength F, i.e. "how much medium there is"),
- the vacuum energy is ρ_V = ε(F) − μF, with μ a chemical-potential-like number,
- if μ is chosen so that the medium holds itself together at P = 0, the gravitating vacuum energy is exactly 0 in equilibrium, whatever the huge bare numbers inside ε are,
- after any disturbance the vacuum energy relaxes back toward 0 as the universe expands, and the gravitational coupling G varies a little in the process.

This fits the project well: the medium picture already says "the substrate is a self-sustained fluid", and E192 asked which medium can push.

## What I did

I took the paper's equations, checked them, put them into dimensionless form and integrated them with matter present. I did not tune anything. The initial disturbance y0 is the only free number, and I scanned it.

## Results

**A. Size of the problem (computed here).**
- Planck energy density over the observed dark-energy density: 10^122.9 (observed 5.245×10⁻¹⁰ J/m³, Planck 2018 values).
- A cutoff at one cell size (3.15 ℓP, from the Jacobson fit in E57) gives 10^121 for one field and 10^123 for 100 fields.
- The "age estimate" ρ_P (t_P/t)² = 7.1×10⁻⁹ J/m³ is 13.5 times the observed density. It is just the critical density up to a factor of order one, so it explains nothing by itself.

**B. The paper's three equations are consistent (sympy).** The time derivative of the Friedmann equation equals H times the acceleration-equation residual, exactly. So the system is well defined and can be integrated.

**C. Relaxation after a disturbance (computed here).** Dimensionless units, τ = 1 is about one Planck time. Initial data have ẏ = 0, so y0 is the only disturbance.

| matter | what the vacuum does | what the universe does |
|---|---|---|
| dust, y0 = 0.3 | vacuum energy falls as 1/τ², about 3% of critical, steady | a ∝ τ^0.666, deceleration q = +0.501 |
| radiation, y0 = 0.3 | vacuum share rises 0.24 → 0.30 | radiation share falls as τ^−0.49 and keeps falling |

- On average the leftover vacuum energy behaves like **dust**, not like a constant. Its density falls as 1/t² (the same scaling as the critical density), so it never takes over.
- Disturbance size: small-y0 scaling is R = ρ_V/ρ_M = 0.664 y0² τ^½ (checked down to y0 = 0.001). To have matter–radiation equality at the right time, y0 must be about 10⁻¹⁴, i.e. 5×10⁻²⁹ of the Planck energy. [Extrapolated 28 orders in a_eq/a_Planck, so treat this as an estimate.]
- A Planck-size disturbance (y0 ~ 1) would swamp the radiation era. Extrapolating the exponent, radiation would be ≤ 2×10⁻²¹ of critical at BBN: no standard BBN. [Extrapolation.]

**D. Does a big bare constant matter?** I added a bare constant Δ to ε(F), from 0 to 1000 (in units of the potential depth), with a self-sustained μ each time.

| Δ | late vacuum fraction |
|---|---|
| 0 | 0.0013 |
| 10 | 0.0044 |
| 100 | 0.0048 |
| 1000 | 0.0048 |

A large bare constant is absorbed by μ and by where the vacuum sits, and the late fraction settles. This is the one genuinely good result: the 10^122 mismatch is not a problem inside this model.

**E. Against measurement.** Measured deceleration for flat ΛCDM (DESI DR2 + CMB, Ωm = 0.3027 ± 0.0036, arXiv:2503.14738) is q0 = −0.546 (accelerating). The model gives q = +0.50 on average. That is about 10σ off even with a generous ±0.1 error.

## Verdict (plain words)

- **Removed:** the 10^122 mismatch, *if* the medium sits at zero pressure by itself.
- **Not removed:** the observed acceleration. The leftover vacuum energy is dust-like, so the model predicts no dark energy at all. The actual value (about 0.7 of critical density today) is still an input.
- **New cost:** the starting disturbance has to be tiny (about 10⁻¹⁴, extrapolated), or the radiation era breaks.
- **Not derived:** that the medium's pressure is zero by itself (P = 0 is assumed, as in the paper). A medium that can push (E192) may or may not satisfy it. If it does not, the vacuum energy is not zero and we are back at the problem.

Status label: **ruled out as an explanation of dark energy** (dust-like, q = +0.5 vs −0.55); **useful** as an answer to "why isn't the vacuum energy 10^122 bigger".

## Where this leaves dark energy

What is left in the repo, honestly: the everpresent-Λ causal-set picture (E140/r146) gives a Λ of the right size by construction but is only 6–9% as steady as DESI DR2 (~1.5–2σ tension). That remains version B's own dark-energy story. The species-count near-miss (r21) is numerology. Nothing here replaces them.

## References

- Klinkhamer & Volovik, arXiv:0806.2805 (the model).
- Volovik, "The Universe in a Helium Droplet" (vacuum as a self-sustained liquid; Gibbs–Duhem).
- DESI DR2 BAO, arXiv:2503.14738 (the measured numbers used).
- Sorkin's everpresent Λ (E140 builds on it).
