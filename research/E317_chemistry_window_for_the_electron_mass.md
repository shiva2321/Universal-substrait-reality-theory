<a id="e317"></a>
## E317 — How much room does chemistry leave for the electron's mass? (2026-12-14)

*Standalone entry; block E310–E319 / r315–r324. Thread "Mine chemistry for clues about electrons". Touches E70/E71 and E175.*

**Question.** E71 writes the electron mass as m = M e^(−x) with x ≈ 51. If chemistry only worked for a razor-thin range of m_e, x would be tuned to that range. How wide is the chemistry window, and does it help explain why x ≈ 51 or why there are three lepton generations?

**Method (r322).** Take the hard and soft conditions for ordinary chemistry as functions of m_e alone (everything else fixed): hydrogen stable only if m_e < m_n − m_p (otherwise p + e → n + ν); bonds (Rydberg × m/m_e) at least 30 kT at 300 K; molecular order requires the nuclear zero-point ratio (m_e/m_p)^(1/4) below the Lindemann limit 0.1–0.2. Convert to the exponent x = ln(M_P/m_e).

**Results.**
- **Window: 0.057 × m_e,real < m_e < 2.53 × m_e,real**, a factor of **44** (3.8 e-folds, 1.65 decades). Upper limit hard (m_n − m_p = 1.293 MeV), lower limit soft (30 kT). In the exponent: x_now = 51.53 and chemistry allows 50.60 ≤ x ≤ 54.39, i.e. x to ±4% of itself. The BO ratio is 0.153 today, 0.193 at the upper limit and 0.306 for a 16× electron (melting).
- **Not razor-thin.** E71's finding stands: M·l needs no fine tuning. A broad prior on x (0–100) puts about 4% of its weight in the window.
- **What chemistry does not do.** It does not explain why x ≈ 51 rather than 5 or 500: x = 40 gives a 10⁵× heavier electron (no hydrogen), x = 60 a 2×10⁻⁴× lighter one (bonds 5000× too weak). A flat prior in m_e over 22 decades is meaningless.
- **Generations.** If the lightest charged lepton were the muon (207 m_e) or the tau (3477 m_e), it would exceed the hydrogen-stability limit by factors 82 and 1374: no atoms as we know them. So the lightest charged lepton must be below 1.3 MeV, and the gaps 207 and 3477 play no role in chemistry. **Chemistry sees only the lightest state and says nothing about why there are three.**

**Plain English.**
- If the electron were about 2.5 times heavier, hydrogen would not exist; if it were about 17 times lighter, bonds would be too weak. That window is a factor of ~44, about 4 e-folds out of 51. So the electron's lightness is not a razor-edge accident, but chemistry does not explain it either.
- The muon and tau do not matter for chemistry. Their pattern (1 : 207 : 3477) must come from somewhere else.

**Status:** inequalities **computed here** from CODATA/PDG constants; the 30 kT and Lindemann thresholds are **assumptions** (soft); the m_n − m_p criterion ignores nuclear-binding refinements (it is the free-neutron condition).

**Files:** [`r322_chemistry_window_for_the_electron_mass.py`](r322_chemistry_window_for_the_electron_mass.py) (instant), results [r322](results/r322_chemistry_window_for_the_electron_mass.txt), figure ![E317](figures/r322_chemistry_window_for_the_electron_mass_overview.png)
