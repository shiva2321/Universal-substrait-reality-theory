# E81: Does a substrate of points random in spacetime survive the swerve limit? (r86)

*Date: 2026-12-13. Standalone entry, not merged into `LAB_NOTEBOOK.md`. Numbering block E80–E89 / r85–r94. It follows [E80](E80_one_light_cone.md).*

*Files: [`r86_swerve_bound_spacetime_substrate.py`](r86_swerve_bound_spacetime_substrate.py), [`results/r86_swerve_bound_spacetime_substrate.txt`](results/r86_swerve_bound_spacetime_substrate.txt), [`figures/r86_swerve_bound_spacetime_substrate_overview.png`](figures/r86_swerve_bound_spacetime_substrate_overview.png). The script runs in about 1 s.*

## Question

E80 found that a substrate with a rest frame needs species speeds tuned to 1 part in 10²³, while points scattered at random in spacetime (a causal set) pick out no frame. Its known cost is "swerves": a particle hopping along the set gets random kicks that add up to a Lorentz-invariant diffusion in momentum (Dowker, Henson & Sorkin 2004; Philpott, Dowker & Sorkin 2009). Does the spacetime picture pass the observed limit on that diffusion?

## What I could and could not read

- **Read:** the abstract of Kaloper & Mattingly (2006). It gives the limit on the diffusion constant, **k ≲ 10⁻⁶¹ GeV³** (from relic neutrinos with m_ν > 0.01 eV, about 17 orders of magnitude stronger than earlier bounds). The paper writes k as a coefficient times a combination of scales, and k has mass dimension 3.
- **Not read:** the derivation. The fetched page stops before it. I also could not read the part of Philpott et al. (2009) that gives the diffusion constant itself.
- **So only the limit is quoted.** Everything else below is my own dimensional estimate, labelled as such.

## Results

**P1. A naive estimate overshoots the limit by about 118 orders of magnitude** *[guess: k = c·E_d³ is a dimensional estimate, not the papers' derivation]*.

- With an order-one coefficient c = 1, the limit allows only a discreteness energy up to 4.6×10⁻²¹ GeV, which is a length longer than 43 km.
- At the Planck scale, the coefficient would have to be below 5.5×10⁻¹¹⁹. At the spacings found earlier (Jacobson 3.2 ℓ_P, bounce 2.27 ℓ_P) it would have to be about 10⁻¹¹⁷ to 10⁻¹¹⁸.
- At 1 TeV it would have to be below 10⁻⁷⁰.

The escape routes are:
- a hugely suppressed coefficient;
- a non-local wave operator that does not swerve;
- fields that do not move as point particles hopping on the set.

None has been derived here. The non-locality route is discussed in the causal-set literature and I did not re-derive it.

**P2. The two surviving pictures, side by side.**

| | Picture A: spatial substrate with a rest frame | Picture B: points random in spacetime |
|---|---|---|
| For | isotropy and photon scattering pass with cell-geometry couplings (E59) | one light cone by symmetry, frame-free statistics (E80); dark energy of the right order without tuning (E140) |
| Against | species speeds must be tuned to 10⁻²³ (E80); ultra-high-energy photons rule it out if a proton component exists above 10¹⁹ eV, open otherwise (E140) | swerves: naive Planck-scale coefficient overshoots the relic-neutrino limit by about 118 orders (this entry, estimate); dark energy wanders, disfavoured at 1.5–2σ by DESI DR2 (E140) |

Neither is established. Each has an unresolved cost: A has its tuning or its photons, B has its swerves.

## Verdict

- The spacetime-random picture is **under real pressure** from swerves. In its naive form it is excluded by a very large margin, so any viable version needs a non-swerving mechanism or a heavily suppressed coefficient. That is a known tension in causal-set phenomenology, and my numbers agree with it in order of magnitude.
- This does **not** revive the rest-frame picture. A has its own two costs. The honest summary is that neither substrate yet passes every test.
- Calling B "the most probable substrate" in E80 was too strong. It is better stated as: B solves the one-light-cone problem by symmetry and pays for it with swerves.

## What would settle it

- A derivation of the swerve coefficient for fields (waves) rather than point particles on a causal set.
- The ultra-high-energy photon test (AugerPrime, GRAND) for picture A.
- Dark-energy steadiness (DESI and later) for picture B.

## References

- Kaloper & Mattingly, "Low energy bounds on Poincaré violation in causal set theory", PRD 74, 106001 (2006), [astro-ph/0607485](https://arxiv.org/abs/astro-ph/0607485). Only the abstract's limit was used.
- Dowker, Henson & Sorkin, Mod. Phys. Lett. A 19, 1829 (2004), [gr-qc/0311055](https://arxiv.org/abs/gr-qc/0311055). Cited from memory.
- Philpott, Dowker & Sorkin, "Energy-momentum diffusion from spacetime discreteness", PRD 79, 124047 (2009), [arXiv:0810.5591](https://arxiv.org/abs/0810.5591). Abstract read only.
- Repo: E57, E59, E65, E80 (r85), E140.
