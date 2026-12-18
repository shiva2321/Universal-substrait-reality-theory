<a id="e71"></a>
## E71 — Folds, generations and charge for particles pinned between folds of the medium (2026-12-13)

*Standalone entry (new files only), to be merged into `LAB_NOTEBOOK.md` later. This entry follows E61 (r66) and E70 (r75). The numbers E70–E79 and r75–r84 are reserved for this thread.*

**Question (Shivam):** "all 3". He was choosing among the next steps offered after E70:
1. What makes the folds, and what fixes their spacing?
2. Can the electron, muon and tau be 1, 2 and 3 windings?
3. How does a pinned wave couple to light, and is its charge forced to be the same for all particles?

**Method (r76).**
1. **Folds.**
   - (a) Without topology: a φ⁴ kink–antikink pair, evolved in real time for six starting spacings.
   - (b) With topology: a sine-Gordon field that winds twice around a hidden circle of circumference l, started with its two kinks 3.1 apart and relaxed by gradient flow.
   - (c) A spin-½ wave with mass profile M cos(φ/2), which changes sign at each fold. Its lightest mass is computed as a function of l, on a Wilson lattice as in r75.
2. **Generations.** Seven one-parameter laws are fixed on m_μ/m_e and then used to predict m_τ/m_e. The comparison uses PDG 2024 masses.
3. **Charge.** The light wave's zero mode is computed along a lumpy hidden direction, with permittivity f(y) varying by a factor of 14. The charges of four pinned particles are compared. Then a small non-gauge (mass-like) term ε is switched on for the mediator.

**Results (computed here).**

*1. Folds.*

**(a) Unprotected folds annihilate.** The time to collapse grows with the starting spacing:

| starting spacing | collapse time |
|---|---|
| 4 | 2.9 |
| 6 | 8.9 |
| 8 | 24.5 |
| 10 | 67.1 |
| 12 | 182.7 |
| 14 | 496.9 |

The collapse time grows as exp(0.503 s). This is the expected t ~ e^(s/2) for an attraction ~ e^(−s).

**(b) Wound folds are protected.** With winding 2 on the circle, the spacing goes from 3.10 to 8.000, exactly half the circumference of 16. The folds repel each other and space themselves evenly. They cannot annihilate, because the winding is conserved.

**(c) The pinned mass is set by the circle's size.** The lightest mass falls as exp(−0.510 l) for M = 1 and exp(−0.970 l) for M = 2, against the expected exp(−M l/2). The electron/Planck ratio (4.19×10⁻²³) needs l ≈ 55 for M = 2. This is no longer a tuned distance: it is the hidden circle's size divided by the winding. **What remains open is what fixes the circle's size**, which is the familiar radius-stabilisation problem (Goldberger & Wise 1999 solve it with a second field).

*2. Generations.* Each law has one parameter, fixed on μ/e = 206.7683; the measured τ/e is 3477.23 ± 0.23.

| law | predicted μ/e | predicted τ/e | miss on τ |
|---|---|---|---|
| winding momentum, m ∝ n | 2 | 3 | −1.5×10⁴ σ |
| spin-½ tower, 2n − 1 | 3 | 5 | −1.5×10⁴ σ |
| power law, n^7.69 | fitted | 4677 | +5.1×10³ σ |
| geometric, e^(an) | fitted | 42 753 | +1.7×10⁵ σ |
| folds l/n apart, e^(−a/n) | fitted | 1223 | −9.6×10³ σ |
| e^(−a/n²) | fitted | 555 | −1.2×10⁴ σ |
| vortex-like, n² | 4 | 9 | −1.5×10⁴ σ |

Seven laws were tried, and every one misses by more than 10³ σ, so the look-elsewhere correction does not matter. **No single winding or excitation number gives the lepton masses.** A winding can serve as the protected *label* of a generation: it stops μ → eγ, which E70 showed is needed. Each generation's mass, though, needs its own input. In the pinned picture those inputs are exponents: m_i = M_P e^(−x_i) with x = 51.53, 46.20, 43.37 (ratios 1 : 0.897 : 0.842). The whole lepton hierarchy is therefore a 16 % spread in an exponent (the split-fermion picture of Arkani-Hamed & Schmaltz). That spread is natural, but the three values are inputs, not predictions.

*3. Charge.*
- **Gauge wave.** In a lumpy medium (f from 0.15 to 2.10), the light wave's lowest mode has μ² = 7×10⁻¹⁴ (zero), and its profile is flat to 1×10⁻¹². Four particles pinned at different places and with different widths have equal charge to 9×10⁻¹³ (machine precision). This is a theorem: gauge invariance makes the zero mode constant whatever the medium's lumpiness.
- **Non-gauge mediator.** With a small mass-like term ε, the charge difference between two pinned particles is 4.0 ε (from ε = 10⁻⁶ to 10⁻²; it scales as ε^1.00). Matter is measured to be neutral to |q_e + q_p| < 10⁻²¹ e (Bressi et al. 2011; from memory). That requires ε < 2×10⁻²². **Light must be an exact gauge wave of the medium; any non-gauge part is excluded at that level.**
- **Charge quantisation.** A compact gauge direction quantises charge in integer units (a single-valued phase). The quarks' thirds need extra structure, which is open.

**The ledger, continued**
| Idea | Verdict | Why |
|---|---|---|
| The folds hold themselves apart | **ruled out without topology** | a pair collapses in time ~ e^(s/2) |
| Folds protected by a winding on a hidden circle | **supported** | spacing = l/2 exactly; cannot annihilate |
| Fold spacing (hence the electron mass) is fixed | **moved, not solved** | the spacing is set by the circle's size; what fixes the size is open |
| Generations = 1, 2, 3 windings (one-number laws) | **ruled out** | 7 laws, each > 10³ σ off on m_τ |
| Generations carry a protected winding label | **consistent** | needed to block μ → eγ (E70); masses then need 3 inputs (a 16 % spread in an exponent) |
| All pinned particles get exactly equal charge | **proved, if light is a gauge wave** | zero mode flat to 10⁻¹²; non-gauge part < 2×10⁻²² by neutrality of matter |

**Interpretation, in plain English.**
- **Folds.** A fold and an anti-fold that face each other pull together and wipe each other out, faster the closer they are. They survive only if the medium is wound around a hidden loop, like a ribbon given two full twists before its ends are glued: the twists cannot be undone, they push each other apart, and they end up evenly spaced. The particle's mass is then set by the size of that hidden loop. That is real progress, because the "51" of E70 is now a size rather than an accident. Why the loop has that size is the next open question, and it is the same one Kaluza–Klein theories have.
- **Generations.** Counting windings (1, 2, 3) does not give the electron, muon and tau masses: every simple counting rule misses the tau by thousands of standard deviations. Windings can still tell the three apart and stop the heavier ones from flashing down to the electron, but their masses need three separate settings. In this picture the settings are mild: a 16 % difference in how deep each one sits.
- **Charge and light.** If light is a "gauge" wave of the medium (one with the symmetry of electromagnetism), its basic mode is perfectly even along the hidden direction, however lumpy the medium is there. Every pinned particle then feels it equally and gets exactly the same charge. If light were any other kind of wave, particles in different places would get slightly different charges, and ordinary matter would not be neutral. It is neutral to 1 part in 10²¹, so light has to be a gauge wave.
- **The picture so far (E61, E70, E71).** Matter is spin-½ waves of the medium, pinned between protected folds of a hidden wound direction. Its mass is E/c² of the trapped wave, it is exponentially small, and it is set by the size of the hidden loop. Its charge is universal because light is the medium's gauge wave. Generations are protected labels, and their masses are inputs. Open: what fixes the loop size, the three mass inputs, quark thirds, and whether the substrate actually has a wound hidden direction.

**Status:** fold annihilation **computed here**. Winding protection and spacing **computed here**. Mass versus circle size **computed here**. One-number generation laws **ruled out**. Charge universality **proved for gauge waves** and **computed here**, with the bound on non-gauge parts **from data**. Circle-size stabilisation, generation masses and fractional charge **open**.

**References** (from memory): **Jackiw & Rebbi**, PRD 13, 3398 (1976); **Kaplan**, PLB 288, 342 (1992); **Arkani-Hamed & Schmaltz**, PRD 61, 033005 (2000); **Goldberger & Wise**, PRL 83, 4922 (1999); **Rubakov**, Phys. Usp. 44, 871 (2001) (charge universality on branes); **Dvali & Shifman**, PLB 396, 64 (1997) (localising gauge fields); **Manton & Sutcliffe**, *Topological Solitons* (2004) (kink–antikink, sine-Gordon); **Bressi et al.**, PRA 83, 052101 (2011) (neutrality of matter); **PDG 2024** (lepton masses).

**Files:** [`r76_folds_generations_charge.py`](r76_folds_generations_charge.py) (runs in about 25 s), results [r76](results/r76_folds_generations_charge.txt), figure ![E71](figures/r76_folds_generations_charge_overview.png)
