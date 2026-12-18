<a id="e473"></a>
## E473 — The even ring for neutrino masses against the 2026 data (2026-12-15)

*Script [r479](r479_even_ring_neutrinos_2026_data.py) (E272's r276 with updated inputs), results `results/r479_even_ring_neutrinos_2026_data.txt`, figure `figures/r479_even_ring_neutrinos_2026_data_overview.png`. Revisits E272.*

### Short answer (plain words)
**The ring is alive but pinned to one corner: normal ordering, the squared-mass-free version (p = 2), lightest neutrino about 11.5 meV, sum 0.077 eV.** It survives the hierarchy-informed cosmology limit and fails the plain one. The 2026 inputs made it more specific, not dead.

New inputs (looked up 2026-12-15):
- **JUNO 2026** (arXiv 2609.37895): Δm²₂₁ = 7.388±0.078 ×10⁻⁵ eV², sin²θ₁₂ = 0.3036±0.0064; with NuFit long-baseline data it **favours normal ordering over inverted at 2.1–2.3σ, Bayes factor 10.2**. I used its splittings.
- **Cosmology** (arXiv 2606.17994, CMB-SPA + DESI DR2 BAO + DES5 SNe, 95 %): Σmν < **0.052** eV in ΛCDM and < 0.111 in w₀wₐ with a zero-mass prior; **0.092** and 0.142 if the prior starts at the normal-ordering minimum 0.0588 eV. (Earlier E272 used 0.064 and 0.16.)
- **KATRIN:** best limit I could confirm is m_β < 0.45 eV (259 days, Science 2025); the 1000-day result I could not find. It is far above anything here.

Result [computed]:

| ring case | lightest | sum Σmν | vs 0.052 | vs 0.092 (NH prior) | vs 0.111 (w₀wₐ) |
|---|---|---|---|---|---|
| **NO, p = 2, even ring** | 11.5 meV | **0.0772 eV** | ×1.48 too big | **fits** | fits |
| NO, p = 1 | 28.1 meV | 0.1148 | ×2.2 | too big | ×1.03 (edge) |
| IO, p = 2 | 2.8 µeV | 0.0989 | ×1.9 | too big | fits |
| IO, p = 1 | 0.75 meV | 0.0997 | ×1.9 | too big | fits |

- **Predictions of the surviving case (NO, p = 2, u = 1):** masses (11.45, 14.32, 51.38) meV, m_β = 14.4 meV, m_ββ = 2.4–13 meV, Σ = 0.0772±0.0004 eV (Monte Carlo over splitting errors). A cosmology survey with σ(Σ) ≈ 0.02 eV tells 0.077 from the hierarchical minimum 0.059 at about 1σ, so **not yet decisive**; the sharp test is a sum measured above 0.07 eV together with normal ordering confirmed.
- **What kills it:** a ΛCDM-type sum below about 0.07 eV (the plain 0.052 limit is already 1.5 times too small for it; it survives only if the prior is allowed to start at the oscillation minimum), or inverted ordering with a sum below 0.09 eV (the IO versions are then dead too, but JUNO already leans against IO).
- **Unchanged limits:** a Z₃ circulant cannot give the mixing; only the u = 1 case predicts anything; charged leptons still fail (u = 1.83 to 1.99).

### Status
splittings **typed from JUNO's abstract** (not refit); cosmology limits **looked up**, two prior conventions shown; the neutrino ring as a separate ring **[guess]**; mixing **not delivered**.
