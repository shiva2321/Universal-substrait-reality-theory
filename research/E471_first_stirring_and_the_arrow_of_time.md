<a id="e471"></a>
## E471 — Does the medium's first stirring give a low-entropy start and an arrow of time? (2026-12-15)

*Script [r477](r477_first_stir_low_entropy.py), results `results/r477_first_stir_low_entropy.txt`. Builds on E210 (first stirring) and r18 (reversible lattice gas). Toy test in a frictionless, exactly reversible nonlinear medium (Fermi–Pasta–Ulam chain, N = 32).*

### Short answer (plain words)
**Yes in the weak sense, and it costs one input.** A single coherent push (all energy in one long mode) is a start with almost no entropy, and the medium's own nonlinearity then raises the entropy with no friction. The arrow comes from that start, not from the law. It does not explain *why* there was a push.

- **Rise from a one-mode start** [computed]: spectral entropy goes from 0 to 0.87–0.89 of its maximum. Time to reach 0.8 of the maximum: 950 (energy per particle ε = 0.3), 3,000 (0.1), 19,500 (0.03), and **not reached in 5×10⁶ time units at ε = 0.01** (entropy 0.21). Fit τ ∝ ε^−1.3 from three points. So the weaker the medium's nonlinearity, the longer the stir stays ordered; a very weakly nonlinear medium keeps its first stir for a very long time (relevant to a universe still ordered 13.8 Gyr later; the actual coupling of the real medium is not known here).
- **Reversal** [computed]: reversing all velocities returns the chain to its one-mode start (entropy 0.000) if done at time 100 or 300, partly at 1,000 (0.70), and **not at all** at 3,000 or 10,000 (0.91, 0.86). Rounding error alone (1e−16) is enough, because the dynamics is chaotic. So the law is reversible but the arrow is practically one-way: this is the standard picture and it is shown here, not new.
- **Bit counting** [typed orders of magnitude, argument]: one coherent mode holds a few bits against about 10¹⁸³ modes at the grain scale. The observed ratio today (3×10¹⁰⁴ against 2.6×10¹²², Egan and Lineweaver) is 10⁻¹⁸, so the start only needs entropy ≤ 10⁻¹⁸ of the maximum, not zero. A first stirring that is *one coherent long-wave push* meets that with room to spare; the medium's relaxed state being flat means "smooth start" is natural there (Penrose's 1/10^(10^123) becomes "one push happened").

### What this does and does not say
- It does **not** show that gravity-like clumping is the arrow; the toy has no gravity. The step from "coherent first stir" to "smooth texture + matter that clumps later" is argued, not simulated.
- It does not decide A versus B (same status as E230–E235: a start condition, not a law).
- A fair reading: the medium theory trades Penrose's tuned start for a **physical event with a name** (the first stirring), which E210 already needs to explain the CMB peaks. That is a real gain in economy, not a derivation.

### Status
entropy rise, τ(ε) and reversal **computed here** (one chain size, one nonlinearity β = 1); bit counts **typed/argued**; no gravity, no expansion, no quantum **in the toy**.
