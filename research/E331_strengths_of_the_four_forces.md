# E331 — Why the four forces have the strengths they have (r336)

*Date: 2026-12-14. Forces thread (E330–E339). Standalone entry; uses the grain couplings of E330.*
*Files: [`r336_strengths_of_the_forces.py`](r336_strengths_of_the_forces.py), [`results/r336_strengths_of_the_forces.txt`](results/r336_strengths_of_the_forces.txt), [`figures/r336_strengths_of_the_forces_overview.png`](figures/r336_strengths_of_the_forces_overview.png). Runs in seconds.*

## Question

Shivam's question: explain the strengths of the forces. Two protons feel the four forces with very different strengths. Which of those differences are real differences in coupling, which are something else, and what would a medium with one weak coupling at its grain explain?

## What I did

(A) Put the four strengths between two protons on one scale. (B) Two-loop QCD running with flavour thresholds from the grain down to the proton scale, to see how the proton mass, and with it gravity's strength, depends on the grain coupling, and how precisely the coupling must be right (priced in bits against a log-uniform prior 1/α_G ∈ 20…100). (C) The same grain coupling for different gauge groups. (D) Electromagnetism as the sum of two inverse couplings plus running. (E) What is left unexplained.

## Results (computed here)

**A. The four strengths between two protons (dimensionless).** strong ≈ 0.44 (α_s at 1 GeV, not reliable that low; 0.30 at 2 GeV); electromagnetic 7.3×10⁻³; weak G_F m_p² = 1.0×10⁻⁵; gravity G m_p²/ħc = 5.9×10⁻³⁹ = (m_p/M_Pl)². Two of the four are not couplings: the weak force is weak at the proton scale because the Higgs value v is 262 times the proton mass (α_W itself is 1/30, bigger than α), and gravity is weak because the proton is 10⁻¹⁹ of the Planck mass.

**B. The proton's lightness is dimensional transmutation.** A QCD-only two-loop run gives 1/α₃(M_Pl) = 53.02 for α_s(M_Z) = 0.1180 (the full SM run in E330 gives 52.90). The scale where α_s reaches 1 is 0.53 GeV, ln(M_Pl/μ₁) = 44.6, matching the one-loop estimate (2π/7)(1/α₃ − 1) = 46.7 to 2 units. With m_p ∝ μ₁ (fixed ratio assumed):

| 1/α₃ at the grain | m_p (GeV) | gravity between protons |
|---|---|---|
| 48 | 36 | 9×10⁻³⁶ |
| 52 | 1.8 | 2×10⁻³⁸ |
| **53.0** | **0.94** | **5.9×10⁻³⁹** |
| 54 | 0.49 | 1.6×10⁻³⁹ |
| 58 | 0.033 | 7×10⁻⁴² |

d ln m_p / d(1/α₃) = −0.66, so a 1 % change in 1/α₃ moves the proton mass by 1.4 and gravity's strength by 2.0. To land gravity's strength within one order of magnitude of its value the grain coupling must be right to ±3 % (51.5 … 54.8): 4.7 bits against the prior; within two orders, 3.7 bits.

**C. The same grain coupling, different groups (one loop, so the exponent is good to ±2).** With 1/α = 53 at the grain for each group: SU(3) with six flavours confines near the proton scale (0.06 GeV, one-loop; two-loop gives 0.5); a would-be SU(4) at 6×10⁵ GeV; SU(5) at 10⁹ GeV; the weak SU(2) with Standard Model matter at 2×10⁻²⁶ GeV (a length of 10¹⁰ m: never); U(1)_Y never (Landau pole at 10⁴⁰ GeV). So the *order* strong > weak > EM at low energy follows from group theory (the coefficients b = 7, 19/6 and 41/6 with opposite sign). The *choice* of SU(3) for the strong force is not derived: for each SU(N) a different grain coupling would put confinement at 0.2 GeV (SU(2) needs 25, SU(3) 52, SU(4) 78, SU(5) 105).

**D. Why electromagnetism is 1/137.** e² = g²g′²/(g² + g′²) so 1/α_em = 1/α₂ + 1/α_Y exactly at tree level. At the grain 49.2 + 55.1 = 104.2; running adds 23.7 to M_Z (128.0) and 9.1 to zero energy (137.04). So 76 % of 1/137 is already there at the grain: EM is weaker than each of its two parents by a factor of about 2 because it is their combination. "Why 1/137" becomes "why are the two parents about 1/53".

**E. Not explained.** ln(M_Pl/v) = 38.4 (the weak scale), ln(M_Pl/m_e) = 51.5, ln(1/y_e) = 12.7. If v came from a transmutation with the same grain coupling it would need b = 8.7; group-theory values b = (11N − 2n_f)/3 are spaced 2/3 apart (SU(3) with four flavours gives 8.33), so any target lies within 0.33 of one: no test is possible.

## Verdict (plain words)

- **Explained (established physics, computed here):** gravity's weakness between protons (10⁻³⁸) is not a weak gravitational coupling at the grain. It is (m_p/M_Pl)², and the proton is light because a strong coupling of about 1/53 at the grain shrinks exponentially to the QCD scale. That 38-order number costs only about 5 bits of grain coupling (±3 %).
- **Explained:** the order of the low-energy strengths (strong > weak > EM) and the size of 1/137 (about 2 × 1/53 plus running) follow from three roughly equal weak couplings at the grain and the group-theory running coefficients.
- **Not explained:** the value 1/53 itself, why SU(3) is the strong group, the weak scale v/M_Pl = 2×10⁻¹⁷, and the electron's small y_e. The Higgs and electron remain the unsolved lightness problems (E260–E275 for the electron).
- **No new prediction.** Everything here uses measured inputs.

Status label: **explained in structure, not in value**.

## References

- (from memory) Gross & Wilczek, PRL 30, 1343 (1973); Politzer, PRL 30, 1346 (1973) (asymptotic freedom); 't Hooft naturalness (1980).
- E330 (couplings at the grain); E140/E141 (grain scale of A and B); E190–E193 (nucleon mass as trapped energy, B^(1/4) ∝ Λ_QCD).
