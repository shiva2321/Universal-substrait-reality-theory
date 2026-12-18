# E80: Why does everything share one speed of light? (r85, agenda Q8)

*Date: 2026-12-13. This is a standalone entry and has not been merged into `LAB_NOTEBOOK.md`. This thread's numbering block is E80–E89 / r85–r94.*

*Files: [`r85_one_light_cone.py`](r85_one_light_cone.py), [`results/r85_one_light_cone.txt`](results/r85_one_light_cone.txt), [`figures/r85_one_light_cone_overview.png`](figures/r85_one_light_cone_overview.png). The script runs in about 8 s and imports r52.*

## Question

THEORY_CURRENT's first open problem is why everything travels at the same speed of light. Three results depend on it:
- gravitational waves (E60) must travel at light's speed;
- E = mc² for trapped-wave matter (E61) needs the same speed;
- every particle species must share one light cone.

The measured limits on speed differences are:
- 10⁻¹⁵ for gravitational waves against light (GW170817);
- 6×10⁻²² from atomic spectroscopy;
- 10⁻²³ for protons against light, from vacuum Cherenkov radiation of 10²⁰ eV cosmic rays (Coleman & Glashow 1999).

Which kind of substrate delivers this?

## Results

**P1. A substrate with a rest frame and no symmetry needs tuning to about 1 part in 10²³ (computed here, using r52's exact one-loop flow).**
- With a QED-size coupling, 75 % of any small speed mismatch between a fermion and a gauge field survives 65 e-folds of running. For a factor-2 mismatch, 81 % survives.
- A strong coupling does not help for long, because the coupling itself flows to small values.
- So the substrate would have to start with species speeds equal to 1.3×10⁻²³.

**P2. Rescue by separating scales works only if matter is not made of the substrate (published formula; the numbers are computed here).** Suppose only gravity feels the substrate (Pospelov & Shang 2010). The speed difference that leaks into matter is then Δc ≈ Λ²/(π²M_Pl²).
- The proton bound requires Λ < 1.2×10⁸ GeV, a graininess length above 1.6×10⁻²⁴ m.
- That is consistent with the gravitational-wave and LHAASO dispersion limits.
- It needs matter that is Lorentz-invariant on its own. But E61 and E70 build matter from trapped substrate waves, which see the substrate directly. **Scale separation and "matter = substrate waves" are incompatible.**

**P3. A substrate without a rest frame: random points scattered in spacetime, not in space (computed here, in 1+1 D).**
- Count pairs of points at fixed proper time (1–1.25). The count per base point is 13.94 against the exact Lorentz-invariant value 14.06.
- Their rapidity histogram is flat: χ² = 21.6 for 24 degrees of freedom, p = 0.61. A boost only shifts it, so no frame can be singled out.
- A lattice in space and time at the same density gives spikes (χ² = 6×10⁵), so its rest frame is visible.
- In such a "causal set", the light cone *is* the causal order that every field uses. One light cone for all species then holds by construction, with no tuning.
- Costs known from the literature, not computed here:
  - waves need non-locality over a scale ℓ_k ≫ ℓ_P (Sorkin 2007);
  - particles "swerve", a Lorentz-invariant momentum diffusion (Dowker, Henson & Sorkin 2004).
- E57's Crab-photon scattering kill was for a *spatial* random substrate. The spacetime version has not been tested.

## Verdict

| Option | Verdict |
|---|---|
| Rest-frame substrate, no symmetry | Needs tuning to 10⁻²³. **Disfavoured** (unnatural, not excluded). |
| Rest-frame substrate plus scale separation (Λ ≲ 10⁸ GeV) | **Viable only if matter is not substrate waves.** That contradicts E61 and E70. |
| Substrate with no rest frame (random in spacetime) | **One light cone by symmetry.** It is the most probable option. Its open costs are non-locality and swerves. |

**What this changes in the medium picture.**
- E55 P2 said that a medium whose flow tilts light cones must have a rest frame.
- E60 showed that the flow is GR's shift, a description of the geometry, not a physical stream.
- So the substrate does not need a rest frame, and having one is costly.
- The most probable consistent version is a substrate with no rest frame. The "flow" and "clock rate" are then the medium's exact description of its geometry.
- *[guess]* This favours the causal-set substrate the repo already found promising (E25, E27) over a spatial fluid.

## Next

1. Test the spacetime random substrate against the photon-scattering and swerve bounds. This is the analogue of E57 for a causal set.
2. Check whether trapped-wave matter (E61) can live on it, with kinks on a causal set.

## References

- Coleman & Glashow, PRD 59, 116008 (1999), [hep-ph/9812418](https://arxiv.org/abs/hep-ph/9812418).
- Pospelov & Shang, PRD 85, 105001 (2012), [arXiv:1010.5249](https://arxiv.org/abs/1010.5249).
- Bombelli, Henson & Sorkin, Mod. Phys. Lett. A 24, 2579 (2009) (cited from memory).
- Dowker, Henson & Sorkin, Mod. Phys. Lett. A 19, 1829 (2004) (cited from memory).
- Sorkin, "Does locality fail at intermediate length scales?" (2007) (cited from memory).
- Collins, Perez, Sudarsky, Urrutia & Vucetich, PRL 93, 191301 (2004).
- Repo: E25 (r19), E49 (r52), E57, E60, E61, E70.

---
*Note added 2026-12-13, after E59:* E59 withdrew E57's Poisson scattering kill. With couplings set by the cell geometry, scattering goes as k^7.4 and an evenly spread spatial substrate passes the Crab bound. So photon scattering no longer separates spatial from spacetime substrates. The case for a frame-free (spacetime) substrate in this entry rests on P1–P3, which are unaffected.

---
*Note added 2026-12-13, after E81:* "the most probable option" above is too strong. E81 found that a naive causal set overshoots the swerve limit by about 118 orders of magnitude (a dimensional estimate), so the spacetime-random picture solves the one-light-cone problem by symmetry but has its own unresolved cost.
