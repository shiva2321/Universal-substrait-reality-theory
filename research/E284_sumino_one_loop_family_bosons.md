<a id="e284"></a>
## E284 — The one-loop family-boson calculation works, with a coupling 2.7 times the repository's (2026-12-14)

*Standalone entry; block E280–E289 / r285–r294. Thread "Find the principle behind Koide's pattern". Does the calculation E273 flagged as open, and settles the coupling discrepancy in `koide_anomaly/rg_flow/sumino_mechanism.py`.*

**Question.** Sumino's idea: family gauge bosons whose masses follow the lepton masses add a mass correction that cancels the QED log that would otherwise spoil Koide at the pole. Does an explicit one-loop calculation give this, and at what coupling?

**Method (r289).** U(3) family gauge theory as in arXiv:0812.2103 (ψ_L in (3,+1), e_R in (3̄,−1); boson masses M_ab² = g_F²(v_a² + v_b²)/2, lepton mass ∝ v²). I did the self-energy of a lepton with a chiral vector coupling in MS-bar for all nine bosons, in Landau and Feynman gauge. Checks: group theory (tr TT = ½δ, Fierz identity, the 9×9 boson mass matrix); the QED limit (A_V + A_m = 13.656634 against the textbook 3L + 4 = 13.656627).

**Results (computed here).**
- In Landau gauge the wave-function part is a constant of 0.005226 for every lepton (spread 2×10⁻¹²); only the diagonal boson A_ii gives a flavour-dependent log, δm_i/m_i = −(3α_F/8π) ln(μ²/M_ii²) + const. This confirms the paper's Eq. (15). In Feynman gauge the split is gauge dependent (wave-function spread 1.3×10⁻²).
- Sum over nine bosons for α_F = 4α, M₃₃ = 200 TeV, μ = 1000 TeV: mass flips −0.0408, −0.0222, −0.0124 for e, μ, τ. Their spread (0.028) cancels the QED spread.
- Koide Q scan: α_F/α = 0 gives Q − 2/3 = −1.15×10⁻³ (−227σ, matching E261); 1.5 → −7.2×10⁻⁴ (−142σ); 3 → −2.9×10⁻⁴; **4.00 → −2.2×10⁻⁶ (−0.4σ)**. Window ±0.44 % of α_F (slope 2.874×10⁻⁴ per unit of α_F/α).
- **Repository script.** Its docstring coefficient α_F/(2π) would imply α_F = 3α, its code uses g_F² = 6πα (α_F = 1.5α), and the computed value is **α_F = 4α (g_F² = 16πα = 0.367)**, a factor √(8/3) = 1.63 larger in g_F. Its "shielded Q" adds exactly −(QED shift) by construction, so that output tests no coupling; only its flavour bounds depend on g_F (raise the bounds on M by 1.63).

**Not settled (said plainly).**
- Gauge independence of the whole statement: the VEVs v_i are Lagrangian parameters; scalar-sector and VEV corrections of order α_F/4π ≈ 2.4×10⁻³, flavour dependent, are not in this calculation, and they are as large as the effect being cancelled.
- The link between v² and the lepton mass operator at 1×10⁻⁵ (the paper's higher-dimension operator shifts m_τ by 5×10⁻⁵, Q by 3×10⁻⁶).
- Running between the lepton and boson scales (E285).

**Plain English.**
- The idea works at one loop: with the family force at four times the electromagnetic strength, the heavy-boson corrections cancel the light-lepton electromagnetic spread to better than the measurement. At the wrong strength the cancellation fails by hundreds of sigma, so this is a sharp tie, not a loose one.
- The repository's code used the wrong strength (and its check is circular). That does not change the earlier conclusions; it does mean its collider limits were too weak by a factor of 1.6.
- It protects an assumed Koide pattern; it does not produce it.

**Status:** one-loop self-energies **computed here (QED limit reproduced)**; the Sumino model and its field content **taken from the paper (read via a page fetch, last ~20 k characters unread)**; scalar-sector corrections **not computed**.

**Files:** [`r289_sumino_one_loop_family_bosons.py`](r289_sumino_one_loop_family_bosons.py) (about 1 min), results [r289](results/r289_sumino_one_loop_family_bosons.txt), figure ![E284](figures/r289_sumino_one_loop_family_bosons_overview.png)
