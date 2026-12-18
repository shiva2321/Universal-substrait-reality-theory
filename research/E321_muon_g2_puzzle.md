<a id="e321"></a>
## E321 — Muon g-2: the gap is now a dispute among hadronic inputs, and the medium cannot touch it (2026-12-14)

*Standalone entry; block E320–E329 / r325–r334. Thread "Test the theory on known physics puzzles". Revisits E273 (family bosons), E262, E181/E82 (B's smearing window).*

**Question.** After Fermilab's final result and the 2025 theory White Paper (WP25), is there still a muon g-2 anomaly, and does the medium shift a_μ by an amount that matters?

**Method (r326).** Type the numbers (units of 10⁻¹¹), compute the gap under each hadronic input, then estimate the shift from the medium's candidate sources: a generic dipole C(m_μ/Λ)² at A's grain and B's smearing window, texture exchange, the lepton thread's family bosons with the one-loop neutral-vector formula (code checked against the textbook diagonal limit, ratio 1.0000), and the accuracy a hadron model would need.

**Status of the puzzle (typed; as retrieved 2026-12-14).**
- Experiment (Fermilab final report, arXiv:2606.17323): a_μ = 116 592 0705(148)×10⁻¹² alone (127 ppb); combined world average 116 592 071.5(14.5)×10⁻¹¹ (124 ppb).
- Standard Model, WP25 (arXiv:2512.16980): 116 592 033(62)×10⁻¹¹ with lattice HVP 7132(61). **Difference 38 ± 64 (0.6σ).** WP25 leaves e⁺e⁻ data out of its leading-order HVP because CMD-3 disagrees with KLOE above 5σ, a tension that "cannot be taken into account anymore by a meaningful inflation of uncertainties."
- For comparison, the 2020–21 data-driven puzzle was 251 ± 59 (4.2σ) [numbers from memory].
- The 95 % room for new physics today (lattice HVP) is −86 to +163 (units of 10⁻¹¹).

**Results (computed here).**
- **Generic dipole, δa = C(m_μ/Λ)².** Version A's grain (3.15 ℓ_P, Λ = 3.9×10¹⁸ GeV): 7×10⁻²⁹ in units of 10⁻¹¹ (C = 1), invisible by 10³⁰. B's window floor 10⁻²⁸ m: 3×10⁻¹⁶. B's collider-edge length 2×10⁻¹⁹ m (Λ ≈ 1 TeV): 1150 (C = 1), 2.7 (C = α/π), 7 (C = 1/16π²). So g-2 would cut the top of B's smearing window only if the smearing reaches the muon dipole at order one; a 2σ shift of today's theory error needs Λ = 3.0, 0.14 or 0.24 TeV for those three C. How the smearing enters the dipole (C) is **not computed**.
- **Texture exchange** (graviton): G m_μ²/ħc = 7.5×10⁻⁴¹ in absolute terms (the theory error is 6×10⁻¹⁰). Unobservable.
- **Family bosons from E273** (coupling α_F = 0.02987, so g_F² = 0.375; masses ≥ 55 TeV now, 550–900 TeV for Mu3e): with a τ in the loop (chirality enhanced) the shift is 0.057 at 55 TeV, 0.004 at 210 TeV, 2×10⁻⁴ at 900 TeV (units of 10⁻¹¹), against a theory error of 63. They would matter only below 1.7 TeV, where μ → eγ and μ → 3e limits already exclude them. Estimate; signs and flavour structure of Sumino's sector are not computed.
- **The hadronic input.** The leading HVP is 7132 ± 61; a 0.9 % change moves the comparison by one sigma. The bag proton (E191) gets the proton radius to 5–49 % and the Regge tube gets meson masses to 5–16 %. A model good to 1 % over a dozen resonances is needed. No contribution.

**Plain English.**
- The experimental number is settled. The theory number is settled only if the lattice-QCD value of the hadron contribution is right; if so, the gap is 0.6σ and there is nothing to explain. The old 4σ puzzle was never in the experiment; it moved into disagreements among the e⁺e⁻ data.
- The medium predicts that the muon is like the electron except for mass, so it has no special extra term. The things it does have are 10³⁰ to 10⁴⁰ below what could be seen (the grain, the texture) or 10⁴ below the theory error (the family bosons).
- One honest hook: if B's smearing length were near its collider upper edge and entered the muon's magnetic moment at order one, g-2 would already cut it. That needs a real calculation of how a smeared interaction produces a dipole. Nothing here claims it.

**Status:** numbers **typed**; sizes **computed here** with stated assumptions (C unknown, family-boson flavour structure not computed); the old data-driven numbers **from memory**.

**Sources (as retrieved 2026-12-14):** [Final report, Fermilab, arXiv:2606.17323](https://arxiv.org/pdf/2606.17323); [WP25, arXiv:2512.16980](https://arxiv.org/html/2512.16980v2).

**Files:** [`r326_muon_g2_medium_scales.py`](r326_muon_g2_medium_scales.py) (seconds), results [r326](results/r326_muon_g2_medium_scales.txt), figure ![E321](figures/r326_muon_g2_medium_scales_overview.png)
