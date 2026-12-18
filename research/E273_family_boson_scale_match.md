<a id="e273"></a>
## E273 — The Sumino cancellation is cheaper than E261 said: a 0.44 % coupling window is a factor-1.3 window in scale (2026-12-14)

*Standalone entry; block E270–E279 / r275–r284. Thread "Revisit ruled-out ideas for new insights". Revisits E261 ("QED dressing of Koide").*

**Question.** E261 killed a grain-scale Koide pattern dressed by QED (shift +1.15×10⁻³, 226σ) and said a cancelling family-gauge sector would need its coupling tied to α to 0.44 %, "only an exact group-theory ratio could do that". Is that the real cost?

**Method (r277).** Take Sumino's published condition (arXiv:0812.2103; only part of the paper was readable through the page fetch: the condition, the unification remark and the QED shift, not the family-boson mass formulas): the family-gauge correction has the QED form with opposite sign, so they cancel when **α(m_τ) ≈ ¼ α_F(g_F v₃)**, with α_F = g_F²/4π taken at the family-boson scale. Both couplings run, and a coupling that runs only logarithmically turns a 0.44 % window in α_F into a window in scale. Compute α(m_τ), the target α_F, where the SM SU(2) coupling alone reaches it (the paper unifies U(3) with SU(2)_L at 10²–10³ TeV), the window width and its cost in bits. Check the repository's own script against the published condition. Not done: the real one-loop family-boson self-energy (flavour-off-diagonal loops).

**Results (computed here).**
- α(m_τ) = 1/133.93, so the target is α_F = 4α(m_τ) = 0.02987 = 1/33.48 (g_F = 0.61).
- The SM SU(2) coupling reaches that value at **210 TeV** (one loop, b₂ = −19/6, α₂⁻¹(M_Z) = 29.58). That is inside the paper's 10²–10³ TeV range.
- A 0.44 % window in α_F is ±0.29 in ln μ, i.e. a factor 1.34 either side (157–282 TeV). The probability of landing in it for a log-uniform scale: 25 % (range 10²–10³ TeV, 2.0 bits), 6 % (1–10⁴ TeV, 4.0 bits), 1.6 % (1 TeV to Planck, 6.0 bits). A bare coupling tuned to 0.44 % on a flat prior would cost about 6.8 bits. So the cost is one scale matched to ±34 %, not an exact group-theory ratio.
- **A residual the paper quotes** [typed from the fetched text]: the higher-dimension operator that gives the lepton masses shifts m_τ by about 5×10⁻⁵ (relative), which moves Koide's Q by about 3×10⁻⁶, below the measurement precision of 5.1×10⁻⁶.
- **The main cost remains.** The tree-level relation (u² = 2, 16 bits, E266) is still an input. The family sector only protects it from the electromagnetic cloud.
- **A flag.** The repository's script (`koide_anomaly/rg_flow/sumino_mechanism.py`) uses g_F² = 6πα, i.e. α_F = 1.5α = 0.0112. The published condition gives α_F = 4α = 0.0299, 2.7 times larger. This may be a generator-normalisation convention, but it is unresolved, and the script's cancellation is an identity by construction (E261). Crude tree-level flavour limits (μ → 3e, no mixing, formula from that script): the family bosons must be above about 55 TeV (repo coupling) or 90 TeV (published coupling) now, and above 550 or 900 TeV if Mu3e reaches 10⁻¹⁶. The scale that the coupling match asks for (210 TeV) is inside that window, so the idea would be tested by Mu3e. [crude, unverified]

**Plain English.**
- The earlier verdict was too harsh. A coupling tied to 0.44 % sounds like an exact coincidence, but because couplings change slowly with energy it is only a ±34 % match of the energy scale where the family force meets the weak force. That costs two to six bits, not an impossible coincidence.
- So the "QED dressing kills Koide" result is not a dead end: a plain grain-scale pattern still fails, but a pattern protected by a family-boson sector survives, at the price of new heavy particles (hundreds of TeV) that Mu3e could reach.
- It does not explain Koide. It moves "Koide holds at the pole" into "the family coupling is matched to a factor 1.3" plus the same tree-level relation.
- The decisive step is still a real one-loop family-boson calculation. This entry did not do it, and the repository's coupling does not match the paper's.

**Status:** arithmetic **computed here**; the cancellation condition **taken from the paper, not re-derived**; running of α_F uses the SM SU(2) coefficient as a stand-in (**[guess]**); FCNC scales **crude**.

**Files:** [`r277_family_boson_scale_match.py`](r277_family_boson_scale_match.py) (instant), results [r277](results/r277_family_boson_scale_match.txt), figure ![E273](figures/r277_family_boson_scale_match_overview.png)
