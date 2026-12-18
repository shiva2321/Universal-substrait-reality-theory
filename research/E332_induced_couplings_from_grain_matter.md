# E332 — Can the grain's own matter loops be the gauge couplings? (r337)

*Date: 2026-12-14. Forces thread (E330–E339). Standalone entry.*
*Files: [`r337_induced_couplings.py`](r337_induced_couplings.py), [`results/r337_induced_couplings.txt`](results/r337_induced_couplings.txt), [`figures/r337_induced_couplings_overview.png`](figures/r337_induced_couplings_overview.png). Runs in seconds.*

## Question

The project already uses induced physics for gravity and Λ (r21/r22: N_eff ≈ 160–370 species, cells 4–6 Planck lengths). If the gauge fields are not fundamental but are induced by integrating out the medium's charged fields from the grain scale Λ down (Sakharov, Zeldovich, Adler; the "compositeness condition" 1/α(Λ) = 0), then 1/α_i(μ) = (b_i^matter/2π) ln(Λ/μ): each coupling would be set by the species content and the cutoff alone, with nothing to fit. Does that work for U(1), SU(2), SU(3)?

## What I did

(A) Decomposed each measured 1/α_i(M_Z) (one loop, grain = Planck mass) into grain value + matter running + gauge self-interaction running. (B) Tested the induced hypothesis: the cutoff each group would need, the prediction at the project's cutoff Λ = M_Pl/5, and the induced weak mixing angle. (C) Induced QED alone from the charged fermions and W of the Standard Model. (D) How many species would be needed.

## Results (computed here)

**A. What each 1/α(M_Z) is made of** (GUT-normalised hypercharge):

| group | grain value | matter running | self-interaction running | total | measured |
|---|---|---|---|---|---|
| U(1)_Y | 33.3 | +25.7 | 0 | 59.0 | 59.0 |
| SU(2) weak | 49.5 | +26.2 | −46.0 | 29.6 | 29.6 |
| SU(3) strong | 52.4 | +25.1 | −69.0 | 8.5 | 8.5 |

Matter always adds about 26 to each (the Standard Model fermions fill complete SU(5) multiplets, so each group gets the same 4, plus the Higgs). Only the non-abelian self-interaction pulls the inverse coupling down: the gluons remove 69 of the strong force's 78 units; the W removes 46 of 76; hypercharge removes none. That is why the strong force is strong.

**B. Induced hypothesis (1/α(Λ) = 0, matter loops only).** The cutoff each group would need to give its measured coupling: U(1) 1.7×10⁴¹ GeV (10²² M_Pl, above the Landau pole), SU(2) 2.2×10²¹ GeV (180 M_Pl), SU(3) 5.5×10⁷ GeV. Three groups, three cutoffs spread over 33 orders of magnitude: no single grain scale works. At Λ = M_Pl/5: induced 1/α = 24.7, 25.1, 24.1 against measured 59.0, 29.6, 8.5 (ratios 0.42, 0.85, 2.84). The SU(2) agreement (15 %) is accidental. The induced weak mixing angle is b₂/(b₂ + (5/3)b₁) = 3/8 for fermions alone (0.379 with the Higgs) at every scale, since both induced couplings share one logarithm, against 0.2312 measured.

**C. Induced QED alone.** Charged fermions (leptons, quarks with light quarks at 0.3–0.45 GeV) give 1/α(0) = 75 at Λ = M_Pl, the W and charged Higgs subtract 44, total 31 (30 at M_Pl/5, 29 at M_Pl/50) against 137.0. So the Standard Model's own charged content with a Planck-scale cutoff makes electromagnetism about 4 times too strong (1/30 with the W loops, 1/75 for the fermions alone).

**D. How many species.** Scaling the charged fermions by x so that 1/α(0) = 137 needs x = 2.5 at Λ = M_Pl/5 (7.4 generations' worth of charged content, no extra W). The gravity side (r21/r22) also asks for 1.5–3 times the Standard Model's 118 degrees of freedom. Both point the same way by a factor of 2–3; I note this as a suggestion only (one sum counts all fields, the other counts charge squared; nothing here tests it).

## Verdict (plain words)

- **Ruled out:** the couplings are not induced by the medium's matter loops. No common grain scale fits the three groups; the induced weak angle is 3/8, not 0.23; non-abelian groups cannot be induced at all because their self-interaction enters with the opposite sign.
- **What is right instead:** the couplings at the grain are finite and weak (about 1/50, E330). The strengths we see are the grain value plus matter running (about +26) minus self-interaction running (0, 46, 69).
- **A weaker idea survives as a size estimate:** "electromagnetism is weak because the medium has many charged species" gives the right order (1/30 to 1/75 against 1/137), not the number.

Status label: **induced couplings ruled out; size estimate only**.

## References

- (from memory) Sakharov, Sov. Phys. Dokl. 12, 1040 (1968); Zeldovich (1967); Adler, Rev. Mod. Phys. 54, 729 (1982); Bjorken (1963) and Nambu–Jona-Lasinio-type compositeness; Bardeen–Hill–Lindner (1990) for the compositeness condition.
- r21/r22 (the project's species count for Λ); E330.
