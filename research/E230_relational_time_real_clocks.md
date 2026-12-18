# E230: Relational time with real clocks: a frozen universe, a coarse clock, and what the data allow (r235)

*Date: 2026-12-14. Standalone entry (not merged into `LAB_NOTEBOOK.md`). Block E230–E239 / r235–r244. Builds on E23/r17 (Page–Wootters with an ideal clock) and asks what a non-ideal clock changes. Verdict for the whole thread: [E235](E235_time_verdict.md).*

**Files:**
- script: [`r235_relational_time_real_clocks.py`](r235_relational_time_real_clocks.py) (seconds; numpy, matplotlib)
- results: [`results/r235_relational_time_real_clocks.txt`](results/r235_relational_time_real_clocks.txt)
- figure: ![r235](figures/r235_relational_time_real_clocks_overview.png)

**Question (Shivam, via the coordinator).** "Time is not absolute and necessary since it's just a way to measure change for something based on something else in correlation." E23 already showed the ideal case (a frozen total state whose parts see Schrödinger time). Here: what happens with a *real* clock, and is the difference anywhere near measurable?

Labels: **[established]** published · **[computed here]** · **[assumed]** · **[guess]**.

---

## Plain summary (for Shivam)

1. **The frozen-universe picture works, exactly.** A clock and a three-level system in one state that satisfies "total energy = 0" (so the state never changes) still show the system evolving normally when you ask "what is the system doing when the clock reads t?". The error is 4 × 10⁻¹⁶, the computer's rounding.
2. **The direction of time is not in it.** If the clock label is run backwards the same frozen state gives a 97 % mismatch. Which way is "forward" is a convention of the clock, not a feature of the relational formalism. The arrow has to come from elsewhere (the low-entropy start, E24).
3. **A coarse clock blurs the system, by a law I checked.** If the clock can only say the time to within σ, the system's quantum coherence between two levels falls as exp(−ΔE² σ²/2ħ²). I verified this on the explicit model to 10⁻⁵ or better.
4. **So how coarse can the real clock of the universe be?** The best measured quantum coherence (strontium atoms, 429 THz, contrast lasting 3.4 s) allows an extra time noise of at most 5 × 10⁻¹⁶ s. Models of the smallest possible clock noise (Planck-scale) sit **6 to 13 orders of magnitude below** that. Only a reference clock lighter than about 10⁻²⁰ kg would be seen.
5. **Verdict for this piece:** relational time is consistent and exact, but with every measurement available it is indistinguishable from ordinary time. It is a way of describing, not a way of predicting something new.

---

## 1. Method

**A. Ideal clock [computed here; recap of E23].** Clock: 64 levels with H_C = ω₀ k (ω₀ = 0.1, k = −32…31). System: three levels with energies 0, 7ω₀, 19ω₀ (ħ = 1). Total state Ψ = Σₐ ψₐ |E_a⟩ ⊗ |k = −mₐ⟩, which satisfies (H_C + H_S) Ψ = 0. Ideal time states |tₙ⟩ = Σₖ e^{−iω₀ k tₙ}|k⟩/√64 on the 64 times tₙ = 2πn/(64 ω₀). The relative state is ψ(tₙ) = ⟨tₙ|Ψ⟩. Compare with e^{−iH_S t} ψ₀.

**B. Coarse clock [computed here].** Reading resolution σ means a Gaussian POVM over the time states. The system state seen when the clock "reads τ" is ρ(τ) = Σₙ g(tₙ − τ)|ψ(tₙ)⟩⟨ψ(tₙ)|. Theory (Milburn 1991; Gambini–Porto–Pullin 2004): ρ_ab(τ) = ψ_a ψ_b* e^{−iωₐᵦτ} exp(−ωₐᵦ² σ²/2). Checked for σ = 1, 1.5, 2, 3 and three readings each.

**C. Data bound [computed here + published inputs].** If an extra intrinsic time noise σ_t existed, a superposition of the two levels of a clock with gap ħω would dephase by exp(−ω² σ_t²/2). Input [established]: Norcia et al., Science 366, 93 (2019), ⁸⁷Sr in a tweezer array, transition at 429 THz (gap 1.78 eV), Ramsey contrast 1/e time 3.4(4) s, including all technical noise, so any intrinsic dephasing must be smaller than the total. Compare with three models of σ_t(T):
- (i) holographic / Ng–van Dam limit σ_t = t_P^(2/3) T^(1/3);
- (ii) Planck-time random walk σ_t = √(T t_P);
- (iii) Salecker–Wigner limit for a clock of mass M, σ_t² = ħT/(Mc²) [established as a limit for a quantum clock; assumed to be the only reference].

## 2. Results [computed here]

**A.** |(H_C + H_S)Ψ| = 0 exactly. Maximum infidelity over the 64 readings: 4.4 × 10⁻¹⁶ (clock running forward) and 0.97 (clock running backward).

**B.** Dephasing of the coherence between levels 0 and 2 (gap 1.9):

| σ | Numerical | exp(−ω²σ²/2) | Largest element error |
|---|---|---|---|
| 1.0 | 0.1645 | 0.1645 | 1.3 × 10⁻⁵ (the reading grid has spacing 0.98) |
| 1.5 | 0.01723 | 0.01723 | 4 × 10⁻¹¹ |
| 2.0 | 7.318 × 10⁻⁴ | 7.318 × 10⁻⁴ | 10⁻¹⁵ |
| 3.0 | 8.81 × 10⁻⁸ | 8.81 × 10⁻⁸ | 10⁻¹⁵ |

**C.** (Sr, T = 3.4 s, ω = 2.70 × 10¹⁵ rad/s)

| Quantity | Value | Against the bound |
|---|---|---|
| Bound on extra intrinsic time noise at T = 3.4 s | σ_t < 5.2 × 10⁻¹⁶ s (1.5 × 10⁻¹⁶ of T) | — |
| (i) holographic limit | 2.1 × 10⁻²⁹ s | 2.4 × 10¹³ below |
| (ii) Planck-time random walk | 4.3 × 10⁻²² s | 1.2 × 10⁶ below |
| (iii) one Sr atom as the *only* reference clock (Salecker–Wigner) | 1.7 × 10⁻¹³ s | 317 times above |

Reference-clock mass needed so that the extra dephasing is small (σ_t² = ħT/Mc²):

| Extra contrast loss allowed | Mass needed |
|---|---|
| 50 % | 2.1 × 10⁻²⁰ kg (1.3 × 10⁷ atomic mass units) |
| 1 % | 1.4 × 10⁻¹⁸ kg (8.7 × 10⁸ u) |
| 10⁻⁶ | 1.5 × 10⁻¹⁴ kg (8.7 × 10¹² u) |

## 3. Interpretation

- **The idea "time is only a correlation" is exactly realisable** in quantum theory: a frozen total state, a clock inside it, and the usual dynamics for everything else. It is established physics (Page & Wootters 1983) and is not in conflict with any data.
- **What changes with a real clock** is a blurring of the system's coherence, with a known law. For any clock the universe has (macroscopic, or made of many atoms) it is far below detection. The Planck-scale versions are 10⁶ to 10¹³ times below the best bound; the one case that exceeds it (a lone atom as the only clock in the universe) is not a realistic reference, which is just the point: relational time needs a reference clock that is *big*, and the lab's reference is the rest of the world.
- **No arrow.** The formalism is symmetric under running the clock backwards; irreversibility comes from the initial state, as in E24.
- **What this does not show.** Page–Wootters has known conceptual problems (the conditioning works for an ideal clock, whose Hamiltonian must be unbounded; different clocks can disagree about the quantum state when they are not ideal; two clocks give two descriptions related by a frame change). I did not resolve them here; E232 tests the closest gravity analogue.

## 4. Honest limits

- **The bound is an upper limit on any extra dephasing**, not a measurement of intrinsic time noise. The 3.4 s coherence is limited by known technical noise, which I did not subtract.
- **The noise models (i) to (iii) are published scalings, not derived here.** Their use as σ_t(T) for atomic coherence is an assumption.
- **Coherence time and clock stability are different things.** I used only the coherence time (Norcia et al.).
- The explicit model has one commensurate system (energies multiples of ω₀) so that the constraint holds exactly; generic energies need a clock with a finer spectrum.

## References

- **Page & Wootters**, Phys. Rev. D 27, 2885 (1983); **Wootters**, Int. J. Theor. Phys. 23, 701 (1984) [established].
- **Milburn**, Phys. Rev. A 44, 5401 (1991); **Gambini, Porto & Pullin**, Phys. Rev. Lett. 93, 240401 (2004) [established].
- **Salecker & Wigner**, Phys. Rev. 109, 571 (1958); **Ng & van Dam**, Ann. N.Y. Acad. Sci. 755, 579 (1995) [established].
- **Norcia, Young, Eckner, Oelker, Ye & Kaufman**, Science 366, 93 (2019): coherence time 3.4(4) s, instability 4.7 × 10⁻¹⁶ (τ/s)^(−1/2) (read from the arXiv version, 1904.10934).
- Repo: E23/r17, E24, E232 (Wheeler–DeWitt), E235 (verdict).
