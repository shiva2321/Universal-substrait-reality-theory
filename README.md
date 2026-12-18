# Space as a Medium? A Two-Month Independent Research Log (`E0–E690`)

**Author:** Shivam Prajapati — Independent Researcher (BSc in Computer Science, University of Prince Edward Island, Canada)  
**Repository:** `space-as-a-medium-research` *(originally hosted as `Universal-substrait-reality-theory`)*  
**Status:** Archived at milestone `E690` (December 2026). Active development is paused cleanly at the current boundaries of the model; open for reading, verification, critique, and Pull Requests.

---

## Why I Built This (And the Main Idea That Guided Everything)

I am not a professional theoretical physicist — my background is a CS degree from UPEI and a habit of poking at foundational physics questions on the side. About two months ago, the whole project started from a single three-part intuition:

1. **Space is a physical medium — and fluid mechanics, thermodynamics, and General Relativity are describing the same thing in one.**
2. **Gravity is not an extra independent pull, but a byproduct of that medium's interactions and behavior.**
3. **Time is not its own separate river or substance — it is simply a language and measuring concept tracking the change of something compared against something else.**

Everything else in this repository — particle masses, Koide ratios, dark matter, quantum nonlocality, 3+1D causal sets, cosmic-ray constraints, chirality, division algebras, and philosophical checks — branched out from pushing, testing, and stress-testing those guiding ideas step by step.

Instead of stopping at analogies, I teamed up with Claude and Gemini AI agents as computational and math assistants. My role was driving the core ideas, questioning the outputs, learning the underlying physics step by step, spotting mistakes when something sounded too convenient, and steering what to test next. Whenever an idea sounded exciting — like fitting the electron mass or claiming dark energy fell out of grain counting — we wrote scripts to attack it against real astrophysics and particle-physics data.

Roughly 690 logged steps (`E0–E690`) and about 40 refuted ideas later, I am pausing here. Further progress runs straight into the hardest unsolved problems in fundamental physics, well past what my formal background covers. Rather than let two months of scripts, dead ends, and real surprises sit on a hard drive, I put everything here openly so anyone — whether a curious student or a working physicist — can trace what held up, what broke, and why.

> [!NOTE]
> **How AI was used here:** Every calculation, simulation, and draft document was built interactively with Claude (Anthropic) and Gemini (Google) under my direction, review, and course corrections. All errors, open caveats, and failed runs are left visible alongside the code that produced them. *(Older pre-audit October drafts like [`RESEARCH_PREPRINT_USRT.md`](archive/usrt_legacy_docs/RESEARCH_PREPRINT_USRT.md) and [`UNIFIED_SUBSTRATE_REALITY_THEORY_TREATISE.md`](archive/usrt_legacy_docs/UNIFIED_SUBSTRATE_REALITY_THEORY_TREATISE.md) are kept on record in [`archive/`](archive/README.md) with errata pointing to [`audit/USRT_AUDIT_REPORT.md`](audit/USRT_AUDIT_REPORT.md).)*

---

## Where to Start Reading

| If you want... | Open this file |
|---|---|
| **The publication-ready 24-page monograph PDF (Zenodo / ResearchGate)** | [WRITEUP/preprint/v3/Space_as_a_Medium_Complete_Monograph.pdf](WRITEUP/preprint/v3/Space_as_a_Medium_Complete_Monograph.pdf) |
| **The complete end-to-end technical paper (`E0–E690`)** | [FINAL_RESEARCH_REPORT.md](FINAL_RESEARCH_REPORT.md) |
| **Every experiment listed with links & verdicts** | [EXPERIMENT_INDEX.md](EXPERIMENT_INDEX.md) |
| **The big picture in easy English** | [WRITEUP/Medium_Theory_Honest_Writeup.md](WRITEUP/Medium_Theory_Honest_Writeup.md) |
| **Zenodo & ResearchGate upload guide & copy-paste metadata** | [WRITEUP/preprint/v3/README_ZENODO_RESEARCHGATE.md](WRITEUP/preprint/v3/README_ZENODO_RESEARCHGATE.md) |
| **The running consolidation & daily log (`E52–E690`)** | [research/THEORY_CURRENT.md](research/THEORY_CURRENT.md) |
| **How to check numbers, run code, or open a PR** | [CONTRIBUTING.md](CONTRIBUTING.md) |

---

## The Short Answer After 690 Steps

1. **Space as an ordinary fluid does not work.** Simple fluid equations fail Newton's law and gravitational waves (`E55–E56`), and simple medium flow rules miss galaxy rotation curves (`E370`). What *does* hold is an exact mathematical translation: General Relativity in ADM (3+1) form can always be read as a **flow**, a **clock rate**, and a **strain-like texture** (`E60`). That restatement matches all data because it *is* GR — not new physics.
2. **Horizon thermodynamics holds on random substrates, not crystals.** A cubic-lattice vacuum breaks light-speed isotropy by 17–33% and fails horizon entropy by 27% (`E0, E52`). A random or hyperuniform substrate whose couplings follow each cell's geometry passes both isotropy and crab-nebula photon bounds (`E57, E59, E90`).
3. **Hadron mass vs. electron mass behave completely differently.** Confined wave energy balanced by vacuum pressure ($\rho + P = 0$, $M = 4BV$) works for protons and neutrons — matching the MIT bag model (`E190–E193`) — and twisted flux lines reproduce meson Regge slopes (`E243`). The same "trapped kinetic energy" picture fails catastrophically for electrons, muons, and taus (`E191, E220, E245, E271`: confined energy at the electron's size limit weighs millions of times too much). Only protected chiral zero modes escape that Compton wall (`E290, E560`), and a warped 5D Goldberger–Wise wall derives both $v/M_P = 2 \times 10^{-17}$ and $m_e = 10^{-23} M_P$ from order-1 bulk parameters (`E660`), without explaining Koide's ratio ($u^2 = 2$).
4. **Two candidate micro-pictures survive — and Candidate B pulled far ahead in `E600–E690`:**

| Question | Candidate A (Spatial Substrate with Rest Frame) | Candidate B (Random Spacetime Events / Causal Set) |
|---|---|---|
| **Single light cone** | Expensive: species speeds must be tuned to `10^-23` (`E80, E160`) and spin-frame coupling `< 2.4e-25` (`E316`) | Built in by statistical Lorentz symmetry (`p = 0.61`, `E80`) |
| **3+1D wave & matter tests** | Classical substrate flow tightly bounded (`c_2 < 0.004`, `E324`) | **Passes 3+1D GPU tests (`E610, E620, E650, E680`):** massive scalars follow `m^4`, `lambda phi^3` stays stable, 2nd-order Dirac holds spin, smoothed Weyl converges to `-0.968` (`s^2 ~ N^-0.47`), and `SU(2)` + Higgs links work to `3.74e-16` |
| **Curved gravity (`E670`)** | Matches GR background by construction | `m^4` suppression holds in Schwarzschild & de Sitter (`3.88 / 3.91`), Shapiro delay scales cleanly, though narrow-box bending hit only `~20%` of GR `2x` due to diffraction |
| **Multi-particle QM** | Bohmian guiding flow relaxes to Born rule (`E203`) | **Covariant Sorkin–Johnston QFT (`E640`)** gives exact `0.00` spacelike microcausality and Bell `2.828` with **no preferred frame** (single-outcome collapse stays open) |
| **Cosmic-ray & neutrino bounds (`E600–E631`)** | **Still alive** on Auger mixed nuclei (`S1`, zero photodisintegration shift), while `>=20% H` proton mixes fail Auger's `60–100 EeV` cutoff | No Lorentz violation predicted |
| **Biggest unresolved gap** | Heavy fine-tuning + one-loop radiative leaks | Why 4D emerges instead of 2–3 layer posets (`E475`), parity orientation (`E520`), and dynamical dark energy (`E250–E306`) |

---

## Visual Highlights From the Latest Runs (`E631–E680`)

<p align="center">
  <img src="experiments/E631_auger_matched_neutrinos/r636_auger_matched_neutrinos.png" width="95%" alt="E631 Mixed-Composition UHECR and Cosmogenic Neutrinos vs Auger and IceCube">
  <br>
  <sub><b>E631:</b> Mixed-composition UHECR spectrum, mass composition &lt;ln A&gt;, and cosmogenic neutrinos vs Pierre Auger and IceCube 12.6-year bounds. Candidate A stays virtually indistinguishable from GR on rigidity-limited nuclei, while high-rigidity proton mixes overshoot the 60–100 EeV tail.</sub>
</p>

<p align="center">
  <img src="experiments/E640_sj_quantum_mechanics/r645_sj_bell_microcausality.png" width="95%" alt="E640 Sorkin-Johnston Causal-Set Microcausality, Bell CHSH, and Entanglement Entropy">
  <br>
  <sub><b>E640:</b> Covariant Sorkin–Johnston causal-set QFT across 20 1+1D and 20 3+1D Poisson realizations: exact zero spacelike commutator (vs acausal Gaussian leak), Bell CHSH 2*sqrt(2) with no preferred frame, and finite-N SSEE scaling.</sub>
</p>

<p align="center">
  <img src="experiments/E670_curved_spacetime_causal_set/r675_curved_spacetime_causal_set.png" width="95%" alt="E670 Curved-Spacetime Candidate B Stress Test">
  <br>
  <sub><b>E670:</b> 3+1D causal-set propagators in curved weak-field Schwarzschild and de Sitter spacetime (20 seeds, N=5120): Shapiro coordinate speed scales with potential, narrow-box beam shows partial deflection, and curved m^4 mass cancellation stays intact.</sub>
</p>

<p align="center">
  <img src="experiments/E680_highN_and_higgs_su2/r685_highN_and_higgs_su2.png" width="95%" alt="E680 High-N Weyl/EM Continuum Scaling and SU(2)+Higgs Causal Links">
  <br>
  <sub><b>E680:</b> Density scaling up to N=12,288 on GPU shows 3+1D Weyl helicity approaching -1 and jitter falling as N^-0.47, alongside exact SU(2) gauge covariance and m^4 Higgs Yukawa behavior.</sub>
</p>

---

## Quick Start (Reproducing Scripts)

```bash
git clone https://github.com/shiva2321/Universal-substrait-reality-theory.git
cd Universal-substrait-reality-theory
pip install numpy scipy sympy mpmath matplotlib torch
```

Examples you can run immediately:

```bash
# 1. Re-run the early E0 numerical audit
python audit/run_all.py

# 2. Mixed-composition UHECR & IceCube neutrino check (E631, ~65s CPU)
python experiments/E631_auger_matched_neutrinos/r636_auger_matched_test.py

# 3. Covariant Sorkin-Johnston microcausality & Bell test (E640, ~75s CPU)
python experiments/E640_sj_quantum_mechanics/r645_sj_bell_microcausality.py

# 4. 3+1D Weyl + Octonion Cl(6) audit (E650, ~90s GPU / slower CPU)
python experiments/E650_weyl_and_octonions/r655_weyl_and_octonions.py

# 5. Koide RG attractor & Goldberger-Wise wall check (E660, ~5s CPU)
python experiments/E660_koide_rg_casimir_wall/r665_koide_and_casimir_wall.py

# 6. Octonionic Spin(8) triality 3-generation algebra audit (E690, <1s CPU)
python experiments/E690_triality_3gen_audit/r695_triality_3gen_audit.py
```

---

## Repository Structure

```text
.
├── README.md                     # Start here (this overview)
├── FINAL_RESEARCH_REPORT.md      # Full end-to-end article & formulations (E0–E690)
├── EXPERIMENT_INDEX.md           # Every block E0–E690 with file paths and verdicts
├── CONTRIBUTING.md               # How to audit, reproduce, or pick up open problems
├── CITATION.cff & LICENSE        # MIT license + citation metadata
├── audit/                        # Original E0 October audit against data
├── research/                     # Stage 1-2 (E1–E380): scripts, results, figures, LAB_NOTEBOOK, THEORY_CURRENT
├── experiments/                  # Stage 3-4 (E390–E690): 28 standalone experiment folders (PREREG.md in E600+)
├── WRITEUP/                      # Accessible write-up + preprints (v1, v2, and final v3 Zenodo PDF monograph)
├── docs/                         # Consolidated background foundations, verification checks, and notes
├── archive/                      # Pre-audit USRT v1 scripts/docs and audited koide_anomaly package
├── memory/                       # Concise topic ledgers & status snapshots
└── Video_transcripts/            # 625 analyzed physics transcripts supporting E350–E354
```

---

## Open Invitations

If you see an error, a tighter calculation, or want to resolve one of the remaining open threads (wider-box GR light bending in `E700`, 4D causal-set selection past Kleitman–Rothschild, or `C x H` 3-generation embeddings), issues and Pull Requests are very welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for details.
