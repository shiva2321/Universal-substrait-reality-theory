## E438 — Do the quarks sit on the lepton ladder? And a topological slab gap (2026-12-15)

*Standalone entry; r441. Out-of-sample test of E435's pattern (lepton rung a = 0.3136) and a cheap stand-in for the Weyl slab.*

**Results (computed here; quark masses typed from memory, PDG 2024 rounded).**
- **Quark ladder: no signal.** Of 15 quark pairs only 9 are precise enough (sigma < a/4: c, b, t pairs and the d and s pairs against them). Three of the nine fall within 1 sigma of an integer multiple of a; random values of a give 2.1 on average (P(≥3) = 0.39). The tightest pairs are not on rungs: c/b = 3.80 rungs, c/t = 15.47, b/t = 11.67 (errors 0.05 to 0.07 rung). MSbar vs pole ambiguity alone moves a mass ratio by 0.2 to 1 rung, so even a hit would be weak. The lepton 17:9 pattern is therefore a curiosity, not a law across sectors.
- **Topological slab gap.** A two-band TI chain with open ends (M = 1, B = 1) has lowest |E| = 1.4×10⁻¹, 1.8×10⁻², 4.5×10⁻³, 9.5×10⁻⁵, 2.2×10⁻⁶ for N = 4, 6, 10, 16, 24 layers: exponential, ξ ≈ 1.9 layers, with oscillations (the decay has a complex wave-number). e^(−51.5) needs about 97 layers, the muon 87, the tau 81. It is the same protection as the Kitaev chain in E435 and the same open question: nothing picks three thicknesses.

**Plain English.** The quark masses do not follow the leptons' rung spacing, so the 17:9 coincidence stays a coincidence. A thin slab of topological material has an exponentially small gap with no tuning, the same story as the Kitaev chain: a real mechanism for a small number, with no rule for which three sizes.

**Files:** [`r441_quark_ladder_and_slab.py`](r441_quark_ladder_and_slab.py) (about 10 s), results [r441](results/r441_quark_ladder_and_slab.txt)
