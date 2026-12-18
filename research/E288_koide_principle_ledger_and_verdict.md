<a id="e288"></a>
## E288 — No principle for Koide's u² = 2 found; every route moves the tuning, none removes it (2026-12-14)

*Standalone entry; block E280–E289 / r285–r294. Thread "Find the principle behind Koide's pattern". Verdict and ledger for E280–E287.*

**Question.** Is there any principle in the medium picture (or in the literature routes tested here) that makes the mass roots satisfy u² = 2, and what does each route cost?

**Method (r293).** Put every route on one scale: bits = −log₂(chance). Inputs are the results of r285–r292 and E260's look-elsewhere numbers: u² = 2 to the measured precision is 1.1×10⁻⁵ (16.5 bits); with a nice phase 6×10⁻⁸ (24 bits), so the phase alone is about 7.5 bits.

**Results (computed here; arithmetic on earlier results).**

| Route | What it gives | Tuning left | Second prediction |
|---|---|---|---|
| E280 ten faces | one equation ten ways | — | none |
| E281 equal springs | u² = 2 on average | 18.7 bits per sample | none |
| E282 defect on a 3-ring | u² = 2 at V = −t | 16 bits (V/t to 1.1×10⁻⁵) | none |
| E283 census | 8 of 10 families hit 2 | evidence 0.5 bit | none |
| E284–E285 Sumino bosons | protects Koide from QED if α_F = 4α | tree-level input + 2–6 bits + 1.3 bits | heavy bosons 3–200 TeV |
| E286 Sumino vacuum | δ to 1.3 %, m_μ 1.5 %, m_e 16 % | surface assumed, not selected | δ (conditional, 6.4 bits) |
| E287 Koide's potential | exact minimum on the cone | ε/κ < 1.5×10⁻⁵, loops break it | none (phase flat) |

- A principle of the E283 type would cost 6.6–8.2 bits and so remove 8–10 bits, if its family were real; the chance of finding such a family by luck is 73 % (E283).
- Sumino's route needs u² = 2 at tree level; Koide's potential needs a coupling relation that loops do not keep. Natural routes (equal springs, depth = hopping) give 2 only as a mean or at a chosen coupling.
- **Literature check (page fetches, not full reads):** Sumino's 2018 review favours the family-gauge-boson route, notes the pole-mass Q deviates by 0.19 % at μ = m_Z, calls this "a serious theoretical problem", and says the seesaw-like origin of the mass matrix is not derived; Rivero's 2026 preprint (arXiv:2606.10060) gives a Koide-type rule for down-type quarks and states there is "no obvious clue of the mechanism"; a 2026 preprint on a "theoretical interpretation" (abstract only) compares the pattern to colour charge without a stated derivation. None of these fixes u² = 2.

**Ranked next steps.**
1. A precise m_τ: the u² = 2 prediction is 1776.969 MeV (PDG 1776.93 ± 0.09). Reaching ± 0.01 would test exactness to 6×10⁻⁶ and would kill every exact route at once if it deviates.
2. A protected (e.g. supersymmetric) family sector, the only way found to keep a potential relation under loops; untested here.
3. A derivation of "defect depth = hopping" or equal springs from the grain rules with the phase from a flux: the only natural-looking route that could also give δ.
4. Do not spend more time on new "faces" (E280), ensemble arguments (E281) or scalar-only potentials (E263, E287).

**Plain English.**
- I looked hard for one principle that makes Koide's pattern follow from the medium. I did not find one.
- Several simple pictures give the magic number 2 at a natural setting (equal springs, a defect as deep as the hop, a potential that is a product of "common" and "different" parts). But random formulas do that about once in eight tries, and each picture either needs a coupling tuned to one part in 100 000 or only works on average.
- The most developed model (heavy family bosons) protects Koide from electromagnetism if its coupling is tied to 0.44 %, and can then add a rough prediction for the phase. It does not explain why Koide holds in the first place.
- Open for good: why u² = 2 (and the phase 2/9). It stays an input of about 16.5 bits plus 7.5 bits.

**Status:** accounting **computed here**; every individual claim is graded in its own entry (E280–E287); literature statements **from page-fetch summaries**, not verified against the full papers.

**Files:** [`r293_koide_principle_ledger.py`](r293_koide_principle_ledger.py) (instant), results [r293](results/r293_koide_principle_ledger.txt), figure ![E288](figures/r293_koide_principle_ledger_overview.png)
