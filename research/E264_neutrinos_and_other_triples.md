<a id="e264"></a>
## E264 — Koide is a charged-lepton fact: neutrinos cannot reach it, quarks miss it (2026-12-14)

*Standalone entry; block E260–E269 / r265–r274. Thread "Find a route to lepton masses". Answers the coordinator's neutrino-oscillation question.*

**Question.** If the medium's mechanism produced Koide's relation for "three generations", it should hold, or fail with a reason, for neutrinos and quarks. What do oscillation data and quark masses say, and what do oscillations imply for a flavour label?

**Method (r269, inputs typed from memory: NuFIT 6.0, Xing–Zhang–Zhou 2012, CLFV limits).**
- Neutrinos: Δm²₂₁ = 7.49×10⁻⁵ eV², Δm²₃₁ = 2.513×10⁻³ (normal), Δm²₃₂ = −2.484×10⁻³ (inverted); scan the lightest mass from 0 to 1 eV and compute Q.
- Quarks: MS-bar masses at M_Z with 1σ errors, 200 000 draws.

**Results (computed here).**
- **Neutrinos.** Q runs from 1/3 (large lightest mass) to a maximum of **0.585 (normal) or 0.500 (inverted)**, reached for a massless lightest neutrino. **Q = 2/3 cannot be reached.** Koide would need Δm²₂₁/Δm²₃₁ = (2 − √3)⁴ = 0.00515; the measured ratio is 0.0298, 5.8 times larger. For a sum of masses of 0.06 eV (normal) Q = 0.49.
- **Quarks.** Up (u, c, t): Q = 0.887 ± 0.003 (66σ above 2/3); down (d, s, b): Q = 0.743 ± 0.009 (8σ). The gap is 0.07 to 0.22, far larger than any scheme dependence.
- **Count.** Of four fermion triples one (charged leptons) is on 2/3; choosing it after the fact costs a factor of about 4 on the 10⁻⁵ chance.
- **Labels.** Neutrino flavour changes with O(1) probability, while charged-lepton flavour violation is below about 10⁻¹³ (MEG II, SINDRUM, SINDRUM II, typed from memory); as a scaling estimate that is a mixing amplitude below about 10⁻⁶ for a TeV-scale tree-level exchange. The one place where a Z₃ shared with the charged-lepton circulant would show in the mixing is the second column of the PMNS matrix, |U_e2|² = 1/3 for trimaximal mixing; the data give 0.300, 2.5σ below. Not excluded, not supported.

**Plain English.**
- **Koide is not a law of "three generations".** The three neutrinos cannot obey it at all, with the measured splittings, and neither can the quarks. It is a property of the three charged leptons, which are the only triple with electric charge and no colour.
- **A mechanism must therefore be specific to charged leptons.** In the Standard Model they have both chiralities while neutrinos have none on the right; in the ring picture (E71) a Dirac mass pairs a left mode at a wall with a right mode at an anti-wall.
- **Labels.** A topological flavour label (E71, E221) must be exact for the charged leptons and broken at O(1) in the neutrino mass sector. That is the same situation as in the Standard Model, where neutrino masses break lepton flavour number, but it means the label is a property of the charged Dirac zero modes, not of the medium as a whole.

**Status:** neutrino and quark numbers **computed here (typed inputs)**; label constraints **typed limits, scaling estimate**; mechanism-level consequence **interpretation**.

**References:** NuFIT 6.0; PDG 2024; Xing, Zhang & Zhou, PRD 86, 013013 (2012); MEG II (2025); Bellgardt et al. (SINDRUM, 1988); Bertl et al. (SINDRUM II, 2006).

**Files:** [`r269_neutrinos_and_other_triples.py`](r269_neutrinos_and_other_triples.py) (instant), results [r269](results/r269_neutrinos_and_other_triples.txt), figure ![E264](figures/r269_neutrinos_and_other_triples_overview.png)
