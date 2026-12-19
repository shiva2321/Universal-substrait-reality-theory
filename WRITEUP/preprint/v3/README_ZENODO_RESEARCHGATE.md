# Zenodo & ResearchGate Upload Guide (`E0–E690`)

This folder holds the archival PDF monograph and LaTeX source for the complete two-month investigation (`E0–E690`):

- **Primary Upload File (PDF):** [`Space_as_a_Medium_Complete_Monograph.pdf`](Space_as_a_Medium_Complete_Monograph.pdf) (44 pages, compiled cleanly from [`Space_as_a_Medium_Complete_Monograph.tex`](Space_as_a_Medium_Complete_Monograph.tex))
- **Full Companion Markdown Version:** [`../../../FINAL_RESEARCH_REPORT.md`](../../../FINAL_RESEARCH_REPORT.md)
- **Full Experiment Index (`E0–E690`):** [`../../../EXPERIMENT_INDEX.md`](../../../EXPERIMENT_INDEX.md)

---

## Copy-Paste Metadata for Zenodo / ResearchGate

- **Title:**  
  `Space as a Physical Medium? Complete End-to-End Investigation, Step-by-Step Formulations, Audits, Refutations, and GPU/Astrophysical Tests Across Emergent Gravity, Causal Sets, Cosmic Rays, and Particle Physics (E0–E690)`
- **Author:**  
  `Shivam Prajapati` (Independent Researcher; BSc in Computer Science, University of Prince Edward Island, Canada)
- **Resource Type:**  
  - Zenodo: `Publication -> Working paper` (or `Preprint`)  
  - ResearchGate: `Preprint` / `Technical Report`
- **License:** `MIT` (see [`../../../LICENSE`](../../../LICENSE))
- **Keywords / Tags:**  
  `emergent gravity, causal set theory, Sorkin-Johnston QFT, ultra-high-energy cosmic rays, Pierre Auger, IceCube, Koide relation, domain wall fermions, Goldberger-Wise hierarchy, division algebras, Spin(8) triality, ADM decomposition, Painleve-Gullstrand, horizon thermodynamics, negative results`

### Copy-Paste Description / Abstract

> This monograph documents a two-month independent computational and mathematical physics project (`E0–E690`) built around a central guiding thesis: that **space is a physical medium whose fluid mechanics, thermodynamics, and General Relativity describe one unified behavior; that gravity is a byproduct of the medium's interactions; and that time is a relational concept comparing change in one system against another**. All subsequent tests across particle masses, dark matter, quantum theory, cosmic rays, and division algebras branched out from testing those core intuitions. Starting from an early speculative framework (`USRT v1`), independent numerical audits (`E0, E50, E340`) removed fitted formulas and circular steps, splitting the surviving possibilities into **Candidate A** (a spatial grain substrate with a preferred rest frame) and **Candidate B** (a Lorentz-invariant causal set).
>
> Across ~690 logged steps and ~40 refuted ideas, ordinary fluid gravity, crystal substrates, galaxy rotation curves from flow, confined-energy leptons ("the Compton wall"), dynamical everpresent Lambda, void timescape clocks, Koide RG attractors, and UHECR total photon silence fail against mathematics or data. Candidate A survives mixed-composition Pierre Auger and IceCube 12.6-year data only at heavy Lorentz fine-tuning costs (`10^-23` to `10^-25`). Candidate B clears 3+1D GPU stress tests across massive scalars (`m^{3.86..4.02}`), `lambda phi^3`, 2nd-order Dirac fermions, continuum-convergent Weyl chirality (`-0.968`), Maxwell `A^mu` waves, local `SU(2)`+Higgs links (`3.74e-16`), curved Schwarzschild/de Sitter stability, and covariant Sorkin–Johnston microcausality (`0.00`) and Bell CHSH `2 sqrt(2)` with zero preferred frame. Open boundaries for future contributors (`E700+`) include wide-aperture light bending on causal sets, dynamical 4D selection, single-outcome quantum collapse, and `C x H` 3-generation embedding beyond pure octonionic `Spin(8)` triality.
>
> **Transparency Note:** Formulations, derivations, Python/PyTorch GPU simulations, and adversarial literature audits were developed collaboratively with Claude (Anthropic) and Gemini (Google) under the author's direction, critical review, and verification. Full code, pre-registrations, and raw logs are preserved in the GitHub repository (`space-as-a-medium-research`).

---

## Step-by-Step Publishing Workflow

1. **Zenodo (Get a Permanent DOI First):**
   - Connect your GitHub account on [zenodo.org](https://zenodo.org) if you also want a full code-snapshot DOI per GitHub release tag (e.g. `v1.0-E690`), **or** create a new upload directly and attach `Space_as_a_Medium_Complete_Monograph.pdf`.
   - Set license to `MIT`, publication type `Preprint` or `Working paper`, and publish to mint your DOI.
   - Update [`../../../CITATION.cff`](../../../CITATION.cff) and [`../../../README.md`](../../../README.md) with the minted Zenodo DOI once assigned.
2. **ResearchGate:**
   - Upload `Space_as_a_Medium_Complete_Monograph.pdf` as a `Preprint` or `Technical Report`.
   - Paste the minted Zenodo DOI and GitHub URL into the DOI / supplementary link fields so readers can jump straight to reproducible Python/GPU scripts (`experiments/E600_...` through `experiments/E690_...`).
