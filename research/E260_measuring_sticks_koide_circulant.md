<a id="e260"></a>
## E260 — Measuring sticks for any lepton-mass mechanism: Koide is one ratio, and what it is worth (2026-12-14)

*Standalone entry; block E260–E269 / r265–r274. Thread "Find a route to lepton masses". Continues E173, E175.*

**Question (Shivam, via the coordinator).** Before testing new mechanisms for the electron, muon and tau masses, fix what a "hit" is and how much a hit is worth, with the look-elsewhere effect counted.

**Method (r265).**
- **A.** Write the root of each mass as √m_k = a(1 + u cos(δ + 2πk/3)). Then Q = Σm/(Σ√m)² = 1/3 + u²/6 exactly, so Koide's Q = 2/3 is the single statement u² = 2.
- **B.** Does "mass = the square of such an amplitude" make the electron's lightness natural? 2 million values of δ.
- **C.** Look-elsewhere census: 5 exponents p (R_p = Σm^p/(Σm^(p/2))², p = 1 is Koide) × every simple rational in (1/3, 1) with denominator ≤ 9 = 90 relations. 3 million random mass triples with the lepton spread (ln m_τ/m_e = 8.15).
- **D.** Predictions of the relation. **E.** The second coincidence, Brannen's phase δ = 2/9 rad, given Koide.

**Results (computed here).**
- **A.** Q = 0.6666645 ± 5.1×10⁻⁶ (−0.43σ). The data give u = 1.4142089 against √2 = 1.4142136: **u² = 1.99999 to 1.5×10⁻⁵**. So Koide says one dimensionless O(1) number (doublet to singlet amplitude) equals √2 to 7.6×10⁻⁶. The amplitudes (e : μ : τ) are 0.0170 : 0.2438 : 1, and |δ| = 0.222225. The electron would be massless at |δ| = π/12 = 0.2618; the data sit 0.0396 rad away (1.9 % of the period 2π/3), and there √m_e ≈ a·|δ − π/12| (slope exactly 1 for u = √2): 2.77×10⁻⁴ against the measured m_e/m_τ = 2.876×10⁻⁴.
- **B.** With u = √2 imposed and δ anywhere, the chance that the lightest mass is as small as the electron's is **7.6 %** (1 in 13), and 3.6 % (1 in 28) if the muon must also be within 20 %. For a circulant with a hop-to-site ratio u ≤ 1 (the fold ring, any flux) and the same squared masses it is 0.4 %, and the E173 test (m_τ²/Σm² ≥ 0.9965) is never passed. So "mass = square of a circulant that can change sign" turns a 3×10⁻⁴ hierarchy into a few-percent coincidence in one angle.
- **C.** For Koide's 2/3 alone, P = 1.1×10⁻⁵ at the measured precision (1 in 90 000). For *any* of the 90 relations to match as well: **1.25×10⁻³** (1 in 800), a trials factor of 113. At the observed miss (3.3×10⁻⁶): 5.6×10⁻⁴. The real leptons satisfy no other relation of the family better than 5×10⁻³ (p = 2 gives 0.8936 against 8/9, a miss of 0.5 %).
- **D.** m_τ from (m_e, m_μ) with Q = 2/3: **1776.969 MeV**, measured 1776.93 ± 0.09, pull +0.43σ, relative 2.2×10⁻⁵. If m_e were exactly zero the relation would give m_μ/m_τ = (2 − √3)² = 0.0718, 17 % above the measured 0.0595.
- **E.** With Q = 2/3 imposed, (m_e, m_μ) alone give δ = 0.222222047, against 2/9 = 0.222222222 (relative miss 7.9×10⁻⁷). Chance that δ lands this close to any of 23 "simple" phases (p/q rad with q ≤ 12 and π/q up to π/12) given Koide: 4.7×10⁻⁵. Joint with C: about **6×10⁻⁸**.

**Plain English.**
- **Koide is not a vague pattern, it is one number.** The ratio between how much of the three mass roots is "all equal" and how much is "different from each other" is √2 to a few parts in a million. Any theory of the lepton masses must either produce that √2 or accept it as an input.
- **The electron's tiny mass is the easy part, in this picture.** If the mass is the *square* of something that can cross zero, the electron's small mass is a near-miss of a zero in one angle (a 2 % window), not a 3 in 10 000 accident.
- **Worth.** A derivation of u² = 2 would be worth about 16 bits (1 in 10⁵), 24 bits with the phase, and about 10 bits after look-elsewhere for the first alone. Merely assuming it is worth nothing.
- **Honest caveats.** The families of relations are my choice and people tried more. δ = 2/9 is not exact: used together with Q = 2/3 exactly it gets the muon wrong by 1×10⁻⁵ (E51, K7). So the pair is a strong, approximate coincidence (1e-7 to 1e-8 with these families, still below 10⁻⁶ with a family ten times larger), not a law.

**Status:** circulant form and numbers **proved + computed here**; look-elsewhere values **computed here (families chosen by me)**; no mechanism.

**References:** Koide, Lett. Nuovo Cim. 34, 201 (1982); Foot, hep-ph/9402242 (the 45° cone); Brannen (2006); E173, E175; PDG 2024.

**Files:** [`r265_measuring_sticks_koide_circulant.py`](r265_measuring_sticks_koide_circulant.py) (about 15 s), results [r265](results/r265_measuring_sticks_koide_circulant.txt), figure ![E260](figures/r265_measuring_sticks_koide_circulant_overview.png)
