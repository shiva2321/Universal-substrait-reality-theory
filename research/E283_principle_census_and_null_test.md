<a id="e283"></a>
## E283 — Eight of ten "principles" hit u² = 2, but that is what chance does too (2026-12-14)

*Standalone entry; block E280–E289 / r285–r294. Thread "Find the principle behind Koide's pattern". Look-elsewhere check for E280–E282.*

**Question.** Several different pictures gave u² = 2 at a natural parameter value. Is that evidence for a principle, or is it easy to get?

**Method (r288).** (1) A census of ten families: zero-point, thermal and chiral cluster oscillators (E281), the defect ring (E282), elastic equal energy (K/μ = 2/3), elastic thermal 6-dof, DeWitt λ_K = 2/3, Gamma-shape κ = 1, a U(3) quartic with B/C = −3 (E263), and the n-site tetrahedron at n = 3. (2) A null: 9720 random small algebraic families (same flavour of formula), asking how often some natural parameter ρ ∈ {1/3, 1/2, 1, 2, 3} lands the target.

**Results (computed here).**
- 8 of the 10 hit u² = 2 at a natural value. The list was written after the target was known, so this is biased upward.
- Null: a random family hits the target 2 at some natural ρ with probability 12.2 % (targets 1, 3, 4, 6: 8–14 %; any integer: 43 %). Finding at least one hit among k families: 48 % (k = 5), 73 % (10), 93 % (20), 98 % (30).
- Likelihood ratio 1.37 = 0.5 bit. A hit is a suggestion, not evidence.
- Bit accounting: bare u² = 2 costs about 16.5 bits. A principle costing the family choice (3.3–4.9 bits) + the natural value (2.3 bits) + about 1 unproved step would cost 6.6–8.2 bits, a gain of 8–10 bits only if the family is real.
- No second prediction anywhere: δ no; the τ mass is the same 1776.969 MeV; neutrinos and quarks need other ratios.

**Plain English.**
- Many different pictures give "2" for some simple coupling ratio. That is not surprising: random formulas do it about one time in eight, and with ten tries you expect at least seven hits.
- So none of them is yet a reason to believe Koide has that cause. A real principle has to predict something else too.

**Status:** census **computed here** (family list is biased); null **computed here** (9720 families); accounting is **a model**.

**Files:** [`r288_principle_census_and_null.py`](r288_principle_census_and_null.py) (about 30 s), results [r288](results/r288_principle_census_and_null.txt), figure ![E283](figures/r288_principle_census_and_null_overview.png)
