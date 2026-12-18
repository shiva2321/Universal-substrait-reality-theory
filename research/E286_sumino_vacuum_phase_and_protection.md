<a id="e286"></a>
## E286 — Sumino's vacuum gives the phase to 1.3 %, but only on a surface that its own potential does not select (2026-12-14)

*Standalone entry; block E280–E289 / r285–r294. Thread "Find the principle behind Koide's pattern". Extends E263 to Sumino's own scalar potential.*

**Question.** In Sumino's model the lepton mass roots are the singular values of a scalar field Φ. Does its potential choose Koide's cone, and does it give the phase δ ≈ 2/9?

**Method (r291).** Potential from arXiv:0812.2103 (page fetch of Eqs. 36–41): V = λ[tr Φ†Φ − v²]² + ε_Φ2 tr(Φ†ΦΦ†Φ) + ε_Φ3 tr(ΦΦ^TΦ*Φ†), with ε_Φ2 = 0 at zeroth order. Φ = Σ Φ^α T^α with α ∈ {0, 2, 8}. (A) reproduce the cubic from V on the surface (Φ⁰)² = (Φ²)² + (Φ⁸)²; (B) masses and phase; (C) scan V over the whole (Φ⁰, Φ², Φ⁸) sphere; (D) 40 random-start minimisations over a general complex 3×3 Φ.

**Results (computed here).**
- A. V on the surface gives x⁴/3 + x²/3 − √2x/6 + 1/24, stationary at 8x³ + 4x − √2 = 0 (the paper's cubic), x₀ = 0.299709896. The roots (0.01775, 0.23521, 0.97178) have Q = 2/3 exactly.
- B. m_e/m_τ = 3.337×10⁻⁴ (observed 2.876×10⁻⁴: +16 %), m_μ/m_τ = 0.05858 (observed 0.05946: −1.5 %). Predicted phase δ = 0.21921 rad against 0.22222: miss −1.36 %. Chance that a random phase lands this close: 1.2 % (6.4 bits). The electron is a near-zero crossing, so a 1.3 % phase miss becomes a 16 % mass miss.
- C. The surface is **not** a minimum. The global minimum of V on the sphere is 4.0×10⁻⁷ (one heavy lepton, Q ≈ 0.96); V on the surface is 9.1×10⁻⁴, with dV/dθ = −0.021 pushing off it. V can be lowered by a factor 2290.
- D. 40 of 40 random starts end at V ≈ 0 (ΦΦ^T = 0, massless leptons).
- **From the paper (page fetch):** the condition (Φ⁰)² = Φ^aΦ^a is *assumed*, "we assume that the vacuum configuration satisfies" it, and the paper says "it is unclear what mechanism protects the condition". Turning on ε_Φ2 with ε_Φ2/ε_Φ3 ≈ −6×10⁻³ improves the fit; that is one fitted parameter for roughly one quantity (m_e).

**Plain English.**
- Once Koide's relation is put in by hand, Sumino's potential does predict a bit more: the muon mass to 1.5 %, the phase to 1.3 %, the electron only to 16 %. That is a genuine by-product, worth about 6 bits.
- But the potential itself does not want Koide: its lowest state has massless or one-heavy-lepton masses. So the model does not explain why Koide holds; it explains what follows once it does.

**Status:** reproduction of the cubic and the surface scan **computed here**; potential and the "assumed, unprotected" statement **from the paper via a page fetch** (the 2018 review by the same author reaches Koide with a different, simpler potential, see E287).

**Files:** [`r291_sumino_vacuum_phase_and_protection.py`](r291_sumino_vacuum_phase_and_protection.py) (about 20 s), results [r291](results/r291_sumino_vacuum_phase_and_protection.txt), figure ![E286](figures/r291_sumino_vacuum_phase_and_protection_overview.png)
