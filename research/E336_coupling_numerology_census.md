# E336 — Look-elsewhere census for "derived" coupling constants (r341)

*Date: 2026-12-14. Forces thread (E330–E339). Standalone entry; the guard this thread applies to every coupling claim.*
*Files: [`r341_coupling_numerology_census.py`](r341_coupling_numerology_census.py), [`results/r341_coupling_numerology_census.txt`](results/r341_coupling_numerology_census.txt), [`figures/r341_coupling_numerology_census_overview.png`](figures/r341_coupling_numerology_census_overview.png). Runs in about 3 seconds.*

## Question

Anyone can write a formula from small integers and powers of π that matches a measured coupling to 10⁻³ or 10⁻⁴; the audit (a02) showed this for the electron mass. How often does that happen by chance, and what would a real derivation of 1/α, sin²θ_W or m_p/m_e have to match? This gives a price list so claims can be priced in bits before they are believed.

## What I did

Family F of 15.5 million closed forms: x = π^(a/4) e^(b/2) 2^(c₂/4) 3^(c₃/4) 5^(c₅/4) 7^(c₇/4), with a ∈ −16…16, b ∈ {−2, 0, 2}, c₂ ∈ −20…20, c₃ ∈ −12…12, c₅ ∈ −8…8, c₇ ∈ −4…4 (23.9 bits). It contains every rational p/q with prime factors 2, 3, 5, 7 and Wyler's 1969 formula for α. For five targets I counted the family members within the measurement error and within wider windows, and compared with 4,000 random targets of the same size (log-uniform within a factor 3).

## Results (computed here)

| target | value | relative error | members within 10⁻³ | within 10⁻⁵ | random target: 10⁻³, 10⁻⁵, 10⁻⁷ | chance hits at the error level |
|---|---|---|---|---|---|---|
| 1/α | 137.035999 | 1.5×10⁻¹⁰ | 1576 | 18 | 1564, 15.6, 0.16 | 2.3×10⁻⁴ |
| m_p/m_e | 1836.15267 | 1.7×10⁻¹¹ | 789 | 9 | 792, 8.0, 0.08 | 1.3×10⁻⁵ |
| sin²θ_W (M_Z) | 0.23122 | 1.7×10⁻⁴ | 2443 | 22 | 2438, 24.4, 0.24 | 415 |
| α_s(M_Z) | 0.1180 | 7.6×10⁻³ | 2338 | 22 | 2325, 23.1, 0.24 | 1.7×10⁴ |
| 1/α at the grain (E330) | 52.9 | 1.9×10⁻² | 1861 | 17 | 1859, 18.6, 0.19 | 3.4×10⁴ |

- A 10⁻³ match is routine (1,500 family members for 1/α, the same as for a random number). A 10⁻⁵ match is also routine (18 against 15.6 expected).
- **Nothing in the family reaches the measurement error of 1/α** (1.5×10⁻¹⁰). The closest members: 137.036082 (Wyler: pi^2.75 2^4.75 3^-1.75 5^0.25, miss 6.1×10⁻⁷ = 3965σ), 137.036085 (4089σ), 137.035907 (−4368σ). Wyler looked like a hit within the 1969 error of about 10⁻⁶ and was removed by later measurements: that is the look-elsewhere story in one line.
- **Price list.** Expected chance hits λ = (family members per unit ln x near the target) × 2 × (relative error). A hit at the error level would be worth −log₂ λ bits: 12.1 for 1/α, 16.2 for m_p/m_e, and negative for sin²θ_W, α_s and the grain coupling (they are known to 0.02–2 %, so any p/q fits).

**Rule this project uses from now on:** evidence (bits) = −log₂ λ, where λ counts the whole family one could have tried, including every choice made after seeing the number. Worth a look above about 10 bits, claimed above about 25. Only 1/α and m_p/m_e are measured precisely enough to carry evidence at all, and even a perfect hit in a 15-million-member family would be only 12–16 bits.

**Applied to this thread:** (i) "g² ≈ 1/4 at the grain" and the grain value 1/53: known to 2–4 %, so no evidence (E330 F). (ii) "One coupling at the grain with the standard hypercharge normalisation fits α_em and α_s to 1 %": 4.6 bits of surprise for one parameter before counting the normalisation and scale choices (E330 H); a note, not a claim. (iii) 3/8 for sin²θ_W is group theory (exact where the couplings are equal in GUT normalisation), but running it down gives 0.20 (grain) or 0.38 (induced), not 0.231 (E330 E2, E332 B).

## Verdict (plain words)

- **Established:** a closed form that matches a coupling to 4–5 digits is what chance produces; it carries no evidence. Only a match at the full measurement precision of 1/α (10 digits) or m_p/m_e (11 digits) could, and no formula in a 15.5-million family reaches it.
- **Consequence for the project:** no coupling value in E330–E335 is claimed as derived. Anything proposed later is priced with this rule first.

Status label: **guard; no derivation survives**.

## References

- audit/a02_numerology.py (the same method for the electron mass); Wyler, C. R. Acad. Sci. Paris A 269, 743 (1969) (from memory); CODATA 2022 and PDG 2024 values as in audit/common.py and E330.
