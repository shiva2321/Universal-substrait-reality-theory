---
name: Reality_theory folder contents
description: What the uploaded USRT material is and its gaps; read before analysing it
---
- Upload lives at /mnt/project-files/Reality_theory/ (first seen 2026-12-13; audit/ and research/ dirs referenced by README were NOT yet uploaded then, archive only partial).
- It is "USRT" (Unified Substrate Reality Theory): space as a Planck-scale superfluid/medium. Original treatise + preprint (Oct 2026, written with Gemini/Antigravity) carry an independent-audit errata banner: mass formulas are numerology, lattice is anisotropic, density-dip gravity is screened.
- Later work (README research log r01–r55, LAB_NOTEBOOK E-entries) pivoted to causal sets, emergent gauge fields, entanglement-area-law G, flow (river) gravity.
- Repo CLAUDE.md has strict rules: σ vs measurement, no tuning, cite prior art, append-only lab notebook, scripts research/rNN_topic.py.
- Gap vs the person's goal (fluids+thermo = GR+QM): thermodynamics barely covered; no fluid/gravity duality (Minwalla), Verlinde, Padmanabhan, membrane paradigm, KSS η/s.
- (2026-12-13) audit/ and research/ are now present (r01–r56). Comparison note written: Reality_theory/COMPARISON_USRT_VS_FLUID_GRAVITY_AND_THERMODYNAMIC_GRAVITY.md. Key claim: the "missing field equation for the flow" (r53) is GR's Hamiltonian constraint (1/r²)(r v²)' = 8πGρ, so USRT's two gravity open problems (flow driver, 1/r² range) both need a Gauss-law constraint. 3 suggested rNN follow-ups are listed there (not done).
- (2026-12-13) Reproducibility check done: audit + all research scripts re-run and match committed results (report: /mnt/project-files/verification/research_log_check.md). Only small README wording/rounding slips; r54 at 512³ and r50 at 512² not re-run (need GPU). Running notes: deps need scipy, numba, torch (CPU torch from PyPI works; download.pytorch.org is blocked); r46 512³ takes ~38 min on the 4-core container.
