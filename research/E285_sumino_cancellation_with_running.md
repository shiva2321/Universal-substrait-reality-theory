<a id="e285"></a>
## E285 — The cancellation survives running only if the family force runs like QED (2026-12-14)

*Standalone entry; block E280–E289 / r285–r294. Thread "Find the principle behind Koide's pattern". Follows E284.*

**Question.** The cancellation condition α_F(M_ii) = 4α(m_i) has to hold at three scales (one per lepton), and α itself rises between m_e and m_τ. How must α_F run between the boson scales for the pole Koide Q to stay within its measurement?

**Method (r290).** Running α(μ) from lepton loops plus a Burkhardt–Pietrzyk-type hadronic parametrisation (constants typed from memory, ±10 %). Boson scales M_ii ∝ √m_i (M₃₃ = 200 TeV gives M₂₂ = 48.8 TeV and M₁₁ = 3.39 TeV). Parametrise α_F(M₃₃) = 4α(m_τ)(1 + η) and a one-parameter running slope b_lo below M₃₃. Compute the pull of the resulting pole Q against the measured Q.

**Results (computed here).**
- α⁻¹ = 137.036 (m_e), 136.068 (m_μ), 134.246 (m_τ); α rises 2.1 % from m_e to m_τ. Targets 4α(m_i) = 0.029189, 0.029397, 0.029796: α_F must be 1.34 % lower at M₂₂ and 2.04 % lower at M₁₁ than at M₃₃.
- Required running slope (half the QED slope, because M ∝ √m): b = 0.57 (e–μ) and 2.03 (μ–τ). A fermion-only family sector gives about 1.0.
- Pull table: at η = 0, b = 1 the pull is +1.6; the best η for b = 1 is −0.0070 (window ±0.44 %). b = 0 → best-fit pull −0.6; b = 1.5 → +1.0; b = 3 → +2.7. Asymptotically-free-like running (b = −3 gives −4.0, b = −7 gives −8.3) is excluded.
- After tuning η on e and τ, the muon sets a window on the slope: |pull| < 1 for b ∈ [−0.30, 1.40], |pull| < 3 for [−1.0, 3.2]. Cost about 1.3 bits on top of the 2–6 bits of E273.
- Two-loop QED corrections: 1.9×10⁻⁵ in the flavour spread (window 1.3×10⁻⁴); negligible.
- Lightest boson A₁₁: M₁₁ = 3.39 TeV with coupling g_F/√2 = 0.433 gives an effective contact scale of 28 TeV, against LEP-2 electron contact limits of order 10–25 TeV (typed from memory, crude). M₃₃ below about 180 TeV would be in tension. A page fetch of arXiv:1507.04987 gives an LHC 8 TeV dielectron limit M₁₁ ≳ 1.25 TeV, but for a different mass-hierarchy convention (M₁₁/M₃₃ ~ m_e/m_τ) than the 0812.2103 model used here; not directly comparable.

**Plain English.**
- The family force has to get weaker toward low energies at about the same pace as electromagnetism does. A force that behaves like the strong force (stronger at low energy) breaks Koide at the pole by 4 to 8 sigma.
- If the family force is abelian-like, the extra tuning is small (about one bit). So the Sumino route is not killed by running, but it adds conditions: a coupling tied to 0.44 % at the heaviest boson, and QED-like running below it.
- The lightest boson (a few TeV) sits close to existing electron-contact limits, so the model is nearly testable.

**Status:** running **computed here** (hadronic constants **typed from memory**); family running slope **a parameter, not derived**; contact limits **crude and typed from memory**.

**Files:** [`r290_sumino_cancellation_with_running.py`](r290_sumino_cancellation_with_running.py) (seconds), results [r290](results/r290_sumino_cancellation_with_running.txt), figure ![E285](figures/r290_sumino_cancellation_with_running_overview.png)
