<a id="e172"></a>
## E172 — Can a quantum ring of folds give three generations and their masses? (2026-12-13)

*Standalone entry; block E170–E179 / r175–r184.*

**Question.** E71 found that the generations need a protected label, and that single-number laws fail. The quantum version of that picture: with winding 6 there are 3 folds and 3 anti-folds on the hidden loop, and spin-½ waves sit on them and *tunnel* between neighbours, with a flux θ through the loop. Does that quantum ring produce exactly three light particles, and with the masses of the electron, muon and tau?

**Method (r177).**
- A Dirac operator on a lattice loop: (Dψ)ᵢ = ψᵢ₊₁ − ψᵢ + (1 − e^(−μᵢ))ψᵢ, twisted by e^(iθ). It has an exact lattice index.
- The masses are D's singular values.
- **Part A** used an even ring: μ = M cos(6πy/N), N = 300, M = 0.3, and 121 values of θ.
- **Part C** used an effective 3×3 tunnelling matrix with hoppings e^(−M gⱼ). The six gaps were made as even as possible while reproducing m_e/m_τ and m_μ/m_τ (300 random starts), and the result was checked back on the lattice.
- **Part D** counted the light states for windings 2–10.

**Results (computed here).**
- **A. An even ring gives exactly 3 light states,** 2×10⁴ times lighter than the next state. For every θ they obey an exact **sum rule: heaviest = sum of the other two**, to 1×10⁻⁸. This follows from the Z₃ symmetry: cos x − cos(x+60°) + cos(x+120°) = 0.
- **B. It fails for the leptons.**
  - The sum rule gives m_τ = m_e + m_μ = 106.17 MeV, against a measured 1776.93 ± 0.09: **−18 564σ** for any θ and any spacing.
  - Koide's Q for the ring stays between 0.343 and 0.500. The leptons have Q = 0.666664.
- **C. What it would take.** The ratios can be reproduced if the folds are *uneven*:
  - With the flux left free, the least-uneven solution sits at θ = π, next to an exact massless state. Its electron is light only through a cancellation: d ln m_e/dg reaches **44**, so it is tuned.
  - With the flux at π/2 there is no cancellation (sensitivity 0.7). The gaps must differ from even by up to **3.8 decay lengths** (rms 1.9). That is about 8 % of the spacing at the electron's overall scale.
  - Lattice check of the π/2 solution: m_μ/m_e = 291 (target 206.8) and m_τ/m_μ = 12.8 (target 16.8). These agree at the ~30 % level; the gaps were rounded to whole sites.
  - This uses 7 medium inputs (6 positions + 1 flux) to fit 2 ratios. It also needs something to hold the folds *unevenly* against their mutual repulsion (E71).
- **D. Number of light generations = winding/2,** exactly (1, 2, 3, 4, 5 for windings 2, 4, 6, 8, 10). Three generations means winding 6. The count is topologically protected, but it is chosen, not derived.

**Interpretation, in plain English.**
- **The good news.** A quantum version of the folded loop gives *exactly* three light particles when the loop has six folds. The number three is protected by topology, so it cannot drift.
- **The bad news.** If the folds are evenly spaced (which is what their mutual pushing produces), the three masses obey a rigid rule: the heaviest equals the sum of the other two. Nature has the tau at 1777 MeV, not the 106 MeV this rule demands. That is wrong by about 18 000 standard deviations, so the symmetric ring is ruled out.
- **What would fix it.** The real masses can be reproduced if the folds sit unevenly, a few "fade-lengths" off even spacing (about 8 %). But that needs 7 settings for 2 numbers, plus some reason the folds don't spread out evenly. It describes the masses; it does not predict them.

**Status:**
- Three light states from winding 6: **computed here**.
- Sum rule: **proved** (Z₃) and **computed here**.
- Symmetric ring as the origin of lepton masses: **ruled out (1.9×10⁴σ)**.
- Uneven ring: **possible, with 7 inputs**; open what pins the folds.

**References** (from memory): Jackiw & Rebbi, PRD 13, 3398 (1976); Kaplan, PLB 288, 342 (1992); Arkani-Hamed & Schmaltz, PRD 61, 033005 (2000) (split fermions); Koide, Lett. Nuovo Cim. 34, 201 (1982); Brannen (circulant form of Koide); Hosotani, PLB 126, 309 (1983) (flux on a compact direction); PDG 2024.

**Files:** [`r177_generations_from_a_ring_of_folds.py`](r177_generations_from_a_ring_of_folds.py) (about 30 s), results [r177](results/r177_generations_from_a_ring_of_folds.txt), figure ![E172](figures/r177_generations_from_a_ring_of_folds_overview.png)
