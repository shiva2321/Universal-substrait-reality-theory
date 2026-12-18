## E435 — A protected zero mode as the hierarchy, and an integer ladder for the three leptons (2026-12-15)

*Standalone entry; r439. Idea: a Majorana/Kitaev-type end mode has an energy e^(−L/ξ) with no tuning. Do the three lepton masses sit on integer rungs of such a ladder?*

**Results (computed here).**
- **Kitaev chain.** End-mode energy for L = 10, 15, 20, 25 is 1.8×10⁻⁶, 1.7×10⁻⁹, 1.7×10⁻¹², 1.6×10⁻¹⁵: exactly exponential, ξ = 0.72 sites (numerical floor at 10⁻¹⁶). Random disorder in the chemical potential of ±0.2 and ±0.4 leaves the median at 10⁻¹² to 10⁻¹⁴. So an exponentially small gap needs no tuning and no symmetry fine-tuning: L/ξ = 51.5 gives the electron (L ≈ 37 sites).
- **The leptons' exponents.** ln(m_μ/m_e) = 5.3316, ln(m_τ/m_μ) = 2.8224, ratio 1.8890. 17/9 = 1.8889. With integer lengths n = (0, 17, 26) and a = 0.3136 the masses come out 206.72 and 16.819 (observed 206.77 and 16.817).
- **Not significant.** The ratio is 8.5×10⁻⁵ from 17/9, which is 3.5 σ with the tau-mass error, so the data disfavour exactly 17/9. A random ratio in [1, 4] lies this close to some p/q with q ≤ 9, ≤ 12, ≤ 20 about 1.0 %, 1.7 %, 4.7 % of the time. The overall offset is N = 164.3, not an integer, so only differences are fixed.
- **No rule gives the three lengths.** The leptons need L/ξ = 51.5, 46.2, 43.4: three different lengths, no principle for them (this is E269's exponent list in new words).

**Plain English.** A protected zero mode is the one natural way found so far to get e⁻⁵¹ from a small length (37 sites) instead of a tiny number put in by hand. That is a real gain: the hierarchy becomes a length. It does not say which three lengths. A neat 17:9 pattern turned up, but it is 3.5σ off and has a 1 to 5 % chance of appearing by accident, so I count it as a curiosity. It is cheap to check later: it predicts nothing new for other particles unless a quark ladder shares the same a.

**Status:** Kitaev chain **computed here** (numerical floor ~10⁻¹⁶); 17/9 look-elsewhere **computed here**, PDG tau mass error typed (0.12 MeV).

**Files:** [`r439_zero_mode_integer_ladder.py`](r439_zero_mode_integer_ladder.py) (about 20 s), results [r439](results/r439_zero_mode_integer_ladder.txt)
