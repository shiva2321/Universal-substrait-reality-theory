<a id="e222"></a>
## E222 — Can a knot's own action set the exponent of a tiny mass? Integers reach a few percent only at knot numbers of 30 to 300 (2026-12-14)

*Standalone entry; block E220–E229 / r225–r234. Follows E221 and E171. Script `r227`. Part of the thread "Test lepton families as medium knots".*

**Question (Shivam, via the coordinator).** If the three leptons are one thing tied in three different knots, the one number that could be natural is the knot's own **action**: a tiny mass as e^(−action), as the proton's mass comes from a running coupling (E171) and an instanton gives e^(−S). With the knot a soliton of Hopf number Q, the action is its energy, S ∝ Q^p. Here 3/4 ≤ p ≤ 1: p = 3/4 for the Faddeev–Skyrme model (the lower bound E ≥ c·Q^(3/4), c = (3/16)^(3/8) in Sutcliffe's units, was proved by Vakulenko & Kapitanskii, and the power 3/4 is optimal, Lin & Yang 2004; Battye & Sutcliffe 1998 and Sutcliffe 2007 give the numbers) and p → 1 for massive or BPS-like variants. Then x_i = ln(M_P/m_i) = κ·Q_i^p, **one constant κ** for all three leptons. Do three integers Q_i reproduce 51.53 : 46.20 : 43.37?

**Method (r227).**
- The exponents x_e > x_μ > x_τ fall with mass, so the electron has the *largest* knot number. κ is fixed by the electron; the two ratios (Q_μ/Q_e)^p = x_μ/x_e = 0.8965 and (Q_τ/Q_e)^p = x_τ/x_e = 0.8418 are the two tests.
- Search all integer triples Q_e > Q_μ > Q_τ ≥ 1 up to Q_max = 30, 100 and 300 (4 060; 161 700; 4 455 100 triples) with a nearest-neighbour tree. Record the best relative miss in the two ratios and the resulting mass error (the ratios are multiplied by x_e ≈ 51.5 when turned into ln m).
- Null: 2 000 random mass triples with the lepton spread (electron fixed, the others log-uniform up to the tau), the same search for each.
- Inputs: M_P (scale), κ (one constant). Output: two ratios. Free integers: three.

**Results (computed here).**

| p | Q_max | best (Q_e, Q_μ, Q_τ) | mass error of that choice | random triples that do as well |
|---|---|---|---|---|
| 3/4 | 30 | (29, 25, 23) | 11.4 % | 0.13 |
| 3/4 | 100 | (44, 38, 35) | 3.8 % | 0.55 |
| 3/4 | 300 | (273, 236, 217) | 0.4 % | 0.27 |
| 1 | 30 | (19, 17, 16) | 10.9 % | 0.05 |
| 1 | 100 | (88, 79, 74) | 7.1 % | 0.69 |
| 1 | 300 | (164, 147, 138) | 1.8 % | 0.88 |

- Needed ratios: Q_μ/Q_e = 0.8645 and Q_τ/Q_e = 0.7948 (p = 3/4), or 0.8965 and 0.8418 (p = 1). The real masses are known to 2×10⁻⁸ (e, μ) and 5×10⁻⁵ (τ). **No integer triple up to 300 matches them.** To get one within the measurement precision the knot numbers must be in the thousands, with no reason to pick them.
- The leptons are never better matched than a typical random triple, except one cell of six (p = 1, Q ≤ 30, where 5 % of random triples do as well). Six cells were tried, so one such cell appears by chance about 26 % of the time.
- A structural problem on top: the heavier leptons would have the *smaller* action, so smaller knot number. The lightest knot would have the largest Q, which is the opposite of "a bigger knot weighs more". The e^(−action) picture needs the heavy lepton to be the simple knot.

**Interpretation, in plain English.**
- **One constant is not enough to rescue the idea.** With only the shape of the knot's action as the guide, we still need three whole numbers, and the real leptons are matched no better than made-up ones.
- **It cannot be read as "mass is the knot's energy".** That is E220 (the knot's energy grows as Q^(3/4), giving ratios of 1.6 and 2.2 for Q = 2, 3 and needing Q ~ 1 200 and 50 000 for the muon and tau). Here the knot only sets how small the mass is. Both versions fail for different reasons.

**Status:** computed here. Knot action as the exponent: **no prediction, leptons typical**. Natural small knot numbers: **ruled out** (no triple up to 300 reaches the measured precision).

**References** (from memory): Faddeev & Niemi, Nature 387, 58 (1997); Battye & Sutcliffe, PRL 81, 4798 (1998); Lin & Yang, Commun. Math. Phys. 249, 273 (2004) (optimality of the power 3/4); Sutcliffe, Proc. R. Soc. A 463, 3001 (2007); Vakulenko & Kapitanskii (1979).

**Files:** [`r227_knot_action_as_exponent.py`](r227_knot_action_as_exponent.py) (about 6 s), results [r227](results/r227_knot_action_as_exponent.txt), figure ![E222](figures/r227_knot_action_as_exponent_overview.png)
