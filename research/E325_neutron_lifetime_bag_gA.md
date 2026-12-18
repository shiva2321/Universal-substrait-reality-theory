<a id="e325"></a>
## E325 — The neutron lifetime: the measured g_A prefers the bottle, and the bag nucleon is 22× too imprecise to say anything (2026-12-14)

*Standalone entry; block E320–E329 / r325–r334. Thread "Test the theory on known physics puzzles". Revisits E190–E191 (the pressure-bag nucleon).*

**Question.** Neutron lifetime measured by counting protons in a beam is about 888 s; storage ("bottle") experiments give about 879 s. Does the medium's nucleon say anything, and can the medium supply a hidden decay channel?

**Method (r330).** Type the data and the Standard-Model relation τ_n(1 + 3g_A²) = 5172.0(1.1) s (Czarnecki, Marciano & Sirlin, arXiv:1802.01804) and test the lifetimes against the measured g_A = 1.2755(11) and V_ud. Compute g_A for the bag nucleon of E191 (three massless quarks in 1s½, MIT boundary condition, x = 2.0428): g_A = (5/3)∫(j₀² − j₁²/3)r²dr / ∫(j₀² + j₁²)r²dr. Ask how accurate a nucleon model must be, and what a gravity-strength channel would give.

**Status of the puzzle (typed; as retrieved 2026-12-14).** Beam (proton counting) 888.0 ± 2.0 s; bottle average 878.4 ± 0.5 s; gap 9.6 s = 4.7σ (arXiv:2412.19519). J-PARC, a beam that detects the electron instead of the proton: 877.2 ± 1.7 (stat) +4.0 −3.6 (sys) s, 2.6σ below the proton-counting beam and 0.3σ from the bottle. No newer lifetime result was found in this search.

**Results (computed here).**
- **The Standard Model picks the bottle.** τ_n = 5172.0/(1 + 3g_A²) = 879.5 ± 1.3 s from the measured g_A, 0.8σ from the bottle and 3.6σ from the proton-counting beam; the beam lifetime would need g_A = 1.2681, 6.7σ below the measurement. V_ud from the neutron with g_A and the bottle lifetime is 0.9748 ± 0.0008 (0.8σ from the superallowed 0.97420 ± 0.00021), with the beam lifetime 0.9695 ± 0.0013 (3.5σ).
- **Bag nucleon:** the quark axial charge is 0.6530 and g_A = (5/3)·0.6530 = **1.088** (textbook MIT value 1.09; the code reproduces it). That is 14.7 % below the measured 1.2755 and implies τ_n = 1136 s, 29 % off.
- **Accuracy needed:** the beam–bottle gap is 1.1 % of τ_n, so g_A must be known to 0.66 %. The bag is 22 times too imprecise (the standard remedies, pion cloud and centre-of-mass projection, are model dependent). Lattice QCD (1–2 %) is not there either.
- **A hidden decay channel:** the beam would count fewer protons if 1.1 % of neutrons vanished without one. The medium's only coupling that every neutron has for sure is the texture, α_G = G m_n²/ħc = 5.9×10⁻³⁹, so a texture channel is ~10³⁶ short of the 1 % needed. The current theory has no hidden sector (the earlier second-sector scripts belong to the retired USRT picture). A dark decay n → χ + γ would also need to pass the ⁹Be and neutron-star limits, which is particle-physics content the medium lacks.

**Plain English.**
- The weak-decay formula, with g_A measured separately, agrees with the bottle lifetime, not with the proton-counting beam. J-PARC's beam, which counts electrons instead of protons, agrees with the bottle too. So the most likely reading is an unrecognised error in the proton-counting beam, not a missing particle.
- The medium's nucleon (the pressure bag) gets g_A 15 % too low, which would give a lifetime 29 % too long. The puzzle is a 1 % effect, so the bag cannot decide anything.
- The medium has no hidden channel, since gravity-strength couplings are 10³⁶ too weak.
- Neutral verdict: no shift predicted, no help, no harm.

**Status:** the SM relation and data **typed from sources**; the bag g_A **computed here** (analytic bag, no corrections); the gravity-channel estimate **order of magnitude**.

**Sources (as retrieved 2026-12-14):** [J-PARC, arXiv:2412.19519](https://arxiv.org/pdf/2412.19519); [Czarnecki, Marciano, Sirlin, arXiv:1802.01804](https://arxiv.org/pdf/1802.01804); [Dubbers & Märkisch, arXiv:2106.02345](https://arxiv.org/pdf/2106.02345).

**Files:** [`r330_neutron_lifetime_bag_gA.py`](r330_neutron_lifetime_bag_gA.py) (instant), results [r330](results/r330_neutron_lifetime_bag_gA.txt), figure ![E325](figures/r330_neutron_lifetime_bag_gA_overview.png)
