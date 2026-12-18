# Contributing & Picking Up Open Threads

Thanks for looking at this repository. I am pausing active development here for now because pushing past the remaining walls requires formal depth in quantum gravity, lattice/causal-set gauge theory, and mathematical physics beyond what I have. Everything is left open, documented, and runnable so anyone—physicists, mathematicians, or programmers—can critique what I got wrong, verify a calculation, or pick up an open thread.

---

## Ground Rules That Kept This Project Honest

If you open an issue or submit a Pull Request, please stick to the same rules used across `E50–E690`:

1. **Separate inputs from outputs.** If a number is typed in or fitted, label it as an input, never a prediction.
2. **Keep failures visible.** A clean disproof (`REFUTED` or `null`) is just as valuable as a working model. Never hide a failed check or widen tolerances just to turn a script green.
3. **Log outputs alongside code.** Every new experiment should keep its pre-registration (`PREREG.md`), runnable script, saved text output (`*_output.txt`), and chart in its own numbered block folder (`E700/r705`, continuing from `E690`).
4. **Be careful with closed-form "coincidences".** Follow the [E336 numerology guard](research/E336_coupling_numerology_census.md): price how easily chance hits a formula (`-log2(p)`); treat anything below 25 bits as a hint, not a derivation.

---

## Environment Setup

Most scripts use standard scientific Python (`Python 3.10–3.12`):

```bash
pip install numpy scipy sympy mpmath matplotlib torch
```

- **Windows Note (`OMP_NUM_THREADS=1`):** On Windows with newer NumPy/OpenBLAS builds, dense linear algebra (`np.linalg.solve`, `inv`) can hang unless `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, and `MKL_NUM_THREADS=1` are set before importing `numpy`. All `E600–E690` scripts set these at the top of the file.
- **GPU Runs (`E610, E620, E650, E670, E680`):** Written in PyTorch (`torch.cuda`) and tested on an RTX 3060 (12 GB VRAM). They automatically fall back to CPU if CUDA is unavailable (CPU will simply take longer at `N >= 4096`).

---

## Highest-Value Open Threads for PRs or Critique

1. **Wider-box GR `2x` light deflection on 3+1D causal sets (`E700` follow-up to `E670`):**
   - In `E670`, weak-field light bending gave a `3.7 sigma` deflection (`-0.096 +- 0.026`), only ~20% of GR's `-0.482` inside a narrow `Lx = 4.8` box due to spherical diffraction of `L_0`. Test whether a wide collimated plane-wave aperture in a larger box recovers the exact `2x` Einstein factor.
2. **Dynamical 4D manifold selection on causal sets (`E470–E476`):**
   - Random posets are dominated by Kleitman–Rothschild 3-layer orders, and Benincasa–Dowker actions in `E475` collapsed to 2 layers up to `N = 256`. Does a modified discrete action, order restriction, or sequential-growth rule select a stable 3+1D Lorentzian phase?
3. **Full curved-spacetime Sorkin–Johnston & 3+1D SSEE area law (`E640` / `E476`):**
   - At `N = 1000`, 3+1D Spacetime Entanglement Entropy still scaled with volume (`alpha = 1.02` after truncation). Larger-`N` sparse/GPU SJ diagonalizations could settle whether 3+1D truncated SSEE reaches an area law (`alpha ~ 0.5`).
4. **3-generation selection outside `so(8)` (`E690` / `E650`):**
   - `E690` showed pure `Spin(8)` octonion triality gives `(+-1/2, +-1/6)` on two copies and `(0, +-1/3)` on the third. Formalize or refute whether `C x H` Cartan factorization (`Furey & Hughes 2025`) avoids mirror fermions without ad-hoc projections.
5. **Independent review of `E600–E631` UHECR LIV transport:**
   - Cross-check our 1D multi-background transport + 8-group nuclear photodisintegration chain against full 3D Monte Carlo `CRPropa` with Lorentz invariance violation enabled.
6. **Single-outcome quantum collapse / measurement on causal sets (`E640` vs `E203`):**
   - `E640` showed covariant microcausality and Bell Fock algebra without a preferred frame, leaving single-outcome measurement dynamics open.

---

## Folder Map for Contributors

- `E0–E51`: [research/LAB_NOTEBOOK.md](research/LAB_NOTEBOOK.md)
- `audit/`: Independent audit (`E0` / Oct 2026) checking early USRT claims
- `research/`: Consolidated theory doc (`THEORY_CURRENT.md`) and Stage 1–2 (`E52–E380`)
- [`experiments/`](experiments/README.md): Self-contained Stage 3–4 experiment folders (`E390–E690`, with `PREREG.md` in `E600+`, scripts, outputs, charts, verdict `.md`)
- `WRITEUP/`: Human-readable summaries (`Medium_Theory_Honest_Writeup.md`), archived drafts (`preprint/v1`, `preprint/v2`), and the complete archival PDF monograph (`preprint/v3/Space_as_a_Medium_Complete_Monograph.pdf`)
- `docs/`: Background physics foundations (`foundations/`), independent script re-runs (`verification/`), and handoff notes (`notes/`)
- `archive/`: Legacy USRT v1 scripts/treatises and the audited `koide_anomaly/` package
- `memory/`: Quick topic status notes and project index (`MEMORY.md`, `theory-status.md`)
