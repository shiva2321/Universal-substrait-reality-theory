<a id="e320"></a>
## E320 — The proton-radius puzzle: mostly closed, and the medium predicts equal radii (2026-12-14)

*Standalone entry; block E320–E329 / r325–r334. Thread "Test the theory on known physics puzzles". Revisits E191 (the pressure-bag proton) and E262 (species-dependent couplings).*

**Question.** In 2010 muonic hydrogen gave a proton charge radius 4 % smaller than electron measurements. Does the medium say anything about it, does it help or hurt, and what is the status now (December 2026)?

**Method (r325).** Type in the measured radii (sources below), compute the tensions, turn radius differences into energy in muonic hydrogen with the textbook finite-size formula ΔE(nS) = (2/3)(Zα)⁴(m_r c²)³⟨r²⟩/(n³(ħc)²), then compare with what the medium can supply: gravity-strength (texture) exchange, a grain correction, a smearing length (E82's toy), and the bag proton's own accuracy (E191).

**Status of the puzzle (typed; Miller, arXiv:2604.15546 v2 as retrieved; CODATA 2022).**
- Muonic hydrogen 0.84087 ± 0.00039 fm (Antognini 2013); CODATA 2022 with muonic data 0.84075 ± 0.00064 fm, without it 0.8529 ± 0.0043 fm (2.8σ apart; CODATA still says the puzzle "is not yet solved").
- Electronic hydrogen: the old average was 0.8758 ± 0.0077 fm (4.5σ above muonic). New 2026 measurements, Maisenbacher 0.8406 ± 0.0015 and Bullis 0.8433 ± 0.0031, give an average 0.8433 ± 0.0013 fm (1.8σ above muonic; the fit has χ²/dof ≈ 2.5, so the error is probably underestimated).
- Electron scattering: PRad 0.831 ± 0.014 fm (0.7σ below muonic); Mainz ISR 0.810 ± 0.074. The older large-radius scattering results (Mainz 2010) are 3σ from PRad and depend on the fit method.
- **Not done yet:** MUSE (muon–proton scattering) finished data-taking in December 2025 and has no result; PRad-II ran in 2026 and is not analysed.

**Results (computed here).**
- **Size in energy.** The finite-size shift of the muonic 2S level is 3.675 meV (textbook 3.7). The old gap (0.8758 against 0.84087) was 0.31 meV. The remaining difference today (0.8433 against 0.84087) is 0.021 ± 0.012 meV, 15 times smaller.
- **Texture (gravity-strength) exchange between muon and proton at 1 fm:** 1.3×10⁻²⁸ meV. Short of 0.31 meV by 2.4×10²⁷.
- **Version A's grain at 3.15 ℓ_P:** relative correction (ℓ_P/a_μ)² = 3×10⁻⁴⁵ at the muonic Bohr radius (285 fm).
- **A smearing length of 4 fm (E82's local-operator toy):** adds 3ℓ² = 48 fm² to ⟨r²⟩ = 0.71 fm², 68 times the whole proton. It is degenerate with the proton's own size inside one atom, so atoms alone cannot bound it, but the collider limit (≤ 2×10⁻¹⁹ m) already does (E82, E181). E181's retarded-propagator window cannot be seen here.
- **The bag proton (E191)** has rms 0.88 fm (Z₀ = 1.84; +5 % from 0.84087) or 1.25 fm (Z₀ = 0; +49 %). The old puzzle was 4.2 %, the same size as the bag's own best error, and the bag's rms is the quark distribution, not the charge.
- **Species coupling (E262):** the electron's coupling to the texture differs from a nucleon's by < 2×10⁻¹⁰. A muon-only coupling is not bounded by that and not suggested by anything in the theory (the muon's loop-level coupling was not computed).

**Plain English.**
- The puzzle has mostly closed on its own: the newest hydrogen measurements and the electron-scattering experiment PRad now sit close to the muonic value. What is left is under 2σ, with MUSE and PRad-II still to come.
- The medium predicts that electron and muon see the same proton (they feel the same universal medium). So today's data are what it expects, and the old gap was something it could not have explained: gravity-strength exchange is 10²⁷ too weak and the grain is 10⁻⁴⁵.
- The pressure-bag proton is not accurate enough to say which radius is right (its own error is as big as the old gap). It neither helps nor hurts.
- If MUSE or PRad-II reopen the gap, the medium has no mechanism for it. Something lepton-specific would have to be added, and nothing in the theory asks for it.

**Status:** tensions and energy arithmetic **computed here** from typed values; the bag comparison **from E191**; medium couplings **order-of-magnitude**; MUSE and PRad-II outcomes **unknown**.

**Sources (as retrieved 2026-12-14):** [The Proton Radius Puzzle, arXiv:2604.15546](https://arxiv.org/pdf/2604.15546); CODATA 2022 numbers as quoted there.

**Files:** [`r325_proton_radius_puzzle.py`](r325_proton_radius_puzzle.py) (instant), results [r325](results/r325_proton_radius_puzzle.txt), figure ![E320](figures/r325_proton_radius_puzzle_overview.png)
