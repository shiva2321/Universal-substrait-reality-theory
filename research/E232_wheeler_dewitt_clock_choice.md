# E232: Wheeler–DeWitt: a universe with no time variable, and what a clock has to be (r237)

*Date: 2026-12-14. Standalone entry (not merged into `LAB_NOTEBOOK.md`). Block E230–E239 / r235–r244. Verdict for the whole thread: [E235](E235_time_verdict.md).*

**Files:**
- script: [`r237_wheeler_dewitt_clock_choice.py`](r237_wheeler_dewitt_clock_choice.py) (about 3.5 min; numpy, scipy, matplotlib)
- results: [`results/r237_wheeler_dewitt_clock_choice.txt`](results/r237_wheeler_dewitt_clock_choice.txt)
- figure: ![r237](figures/r237_wheeler_dewitt_clock_choice_overview.png)

**Question (Shivam, via the coordinator).** "Time is not absolute and necessary ... just a way to measure change for something based on something else." The theory's own skeleton (E150, E54) says the medium's flow and clock rate are *constraint* fields, which is the structure of the Wheeler–DeWitt equation, where the total Hamiltonian is a constraint and the wave function has no time in it. So: what does a gravitational (not just a lab) universe look like with no time, and what makes a variable a good clock?

Labels: **[established]** published · **[computed here]** · **[assumed]** · **[guess]**.

---

## Plain summary (for Shivam)

1. **I built the simplest closed universe that has no time in it** (size a and one matter field φ, a "mini" Wheeler–DeWitt model). Its wave function Ψ(size, φ) does not change: there is no t anywhere. Yet it contains a full history, a universe that grows, reaches a largest size, and shrinks again (picture on the left of the figure).
2. **If you ask "how big is the universe when the matter clock reads φ?", the answer is an ordinary, exactly norm-preserving quantum evolution** (probability conserved to 10⁻¹⁴), and the quantum universe follows the classical one through its turn-around. The only quantum effect is a tiny delay of the turn (exact formula, about 1/(3p²) for a universe of size parameter p).
3. **The size itself is not a good clock.** After the turn the universe passes each size twice (once growing, once shrinking). The net probability current through a given size cancels to zero (net 0.000, against a gross 50), so "the clock reads size a" has no meaning there. Time is not just any variable: it has to change monotonically.
4. **That is the precise sense in which "time is only change measured against something else":** you may pick any variable that changes monotonically as your clock (here the matter field), and the answers are consistent; you may not pick one that turns round.
5. **For our universe the correction is nothing:** with the size of the visible universe (1e60 Planck lengths) the quantum delay is about 10⁻²⁴² on the clock.

---

## 1. Model and method

**Model [established as a standard minisuperspace; computed here].** Closed (k = +1) Friedmann universe with a massless scalar field φ. Size variable α = ln a. The Hamiltonian is a constraint (the lapse is a multiplier):

C = −π_α² + π_φ² − e^{4α} = 0 (units chosen so the coefficients are 1; ħ = 1).

The classical solutions are exact: e^{2α} = p / cosh 2(φ − φ₀) with p = π_φ. The universe expands, turns at α_max = ½ ln p and recollapses. φ is monotonic throughout; α is not.

The Wheeler–DeWitt equation is (∂_α² − ∂_φ² − e^{4α}) Ψ = 0, i.e. ∂_φ² Ψ = −Θ Ψ with Θ = −∂_α² + e^{4α} ≥ 0. The positive-frequency part obeys i ∂_φ Ψ = √Θ Ψ, an ordinary unitary evolution with φ as the "time".

**Numerics [computed here].** Θ on a grid of 4001 points α ∈ [−16, 4] (spacing 0.005); full eigen-decomposition (`eigh_tridiagonal`); Gaussian packet of width 1 in α with mean momentum p, starting at α = −6; Ψ(α, φ) = Σ c_n χ_n(α) e^{−i √λ_n φ} on 401 clock values. Four sizes p = 4, 10, 25, 60.

## 2. Results [computed here]

| p | α_max (classical) | probability drift over the motion | eigen-residual | ⟨α⟩ at the turn − α_max |
|---|---|---|---|---|
| 4 | 0.69 | 2 × 10⁻¹⁵ | 3 × 10⁻¹⁶ | −0.53 |
| 10 | 1.15 | 1 × 10⁻¹⁴ | 3 × 10⁻¹⁶ | −0.53 |
| 25 | 1.61 | 6 × 10⁻¹⁵ | 3 × 10⁻¹⁶ | −0.53 |
| 60 | 2.05 | 7 × 10⁻¹⁵ | 3 × 10⁻¹⁶ | −0.53 |

- The −0.53 is the same for every p: it is the effect of the packet's width (a packet of width 1 is partly still in the free region when its centre reaches the wall), not a property of the clock.
- **Clock = φ works through the turn.** The packet's mean ⟨α⟩ follows the classical curve to the turn and back; the lines for p = 4, 25 and 60 lie on top of each other and the classical curve (figure, middle).
- **Quantum time delay of the turn.** The exact reflection phase of K_{ip/2} (Liouville wall) gives a delay on the clock of Re ψ(ip/2) − ln(p/2) = 0.0214 (p = 4), 0.0033 (p = 10), 0.00053 (p = 25), 0.00009 (p = 60), which goes as 1/(3p²) for large p [derived here from the Gamma-function phase; not found in a source]. On the grid, the measured delay is +0.0148 (p = 4; grid error 0.0004) and +0.0046 − 0.0028 = 0.0018 (p = 10), the same order as the exact values (0.0214 and 0.0033); at p = 25 and 60 the grid's own error (second-order differences slow fast waves) is larger than the effect, so those two do not test it. The factor 0.7 to 0.5 between measured and exact at p = 4 and 10 is not resolved (a packet with a spread of momenta averages the delay; I did not separate that from the grid error).
- **Clock = size fails after the turn.** At p = 25 the probability current through a slice α = const, integrated over φ: net +0.040 (α = −4), 0.000 (α = −1), −0.000 (α = 0.5), −0.000 (α = 1.2); gross (the absolute value) 48.8, 49.8, 42.9, 26.6. The slice is crossed upward and downward with equal weight; the mean momentum along α is +24.93 at the start, +0.27 at the turn and −24.93 at the end.

## 3. Interpretation

- **No time in the fundamental equation is not a problem for a history to exist.** The frozen Ψ(α, φ) contains the whole expanding-and-recollapsing history. This is the Wheeler–DeWitt "problem of time" (Kuchař; Isham) resolved in the one case where a good clock exists.
- **A clock must be monotonic.** Size is fine on the way up and useless at the turn. The matter field is monotonic along every classical solution of this model, so it is a global clock. A universe with no monotonic variable (a closed universe with a bounce in every variable) would have no single clock. That is a statement about *which* change can serve as time, and it is what Shivam's relational statement implies.
- **Which clock you choose can change the quantum answers.** Here φ and the size agree before the turn and disagree after it; in less simple models different clocks give different quantum predictions (the clock ambiguity of Kuchař and Isham, Hájíček). The computed delay is the size of the quantum effect in the one model where I could solve it exactly.
- **For the medium.** The theory's skeleton already says that the flow and the clock rate are constraint fields (E150 P1, P2). In the Hamiltonian form of GR the lapse is a free multiplier, which is exactly the "no preferred now" property that gave λ = 1 and gravitational waves at c in E150. Seen this way, Shivam's relational view of time is the *same statement* as the symmetry that made the medium reproduce GR. That is a reading of existing results, not a new calculation.

## 4. Honest limits

- **Toy.** One degree of freedom for the geometry, one for matter, a massless scalar, k = +1. Not a quantum-gravity result about the real universe.
- **The ħ = 1 units are not Planck units** (I assumed a ≈ 10⁶⁰ Planck lengths gives p ≈ 10¹²⁰ to quote 10⁻²⁴²; that mapping is a guess).
- **Factor ordering** (Laplace–Beltrami in the flat 2D minisuperspace) is assumed.
- **Positive-frequency only.** The packet is a positive-frequency state; the negative-frequency branch and the full Klein–Gordon inner product are not treated.
- **The delay comparison on the grid is weak** (the grid error dominates for p ≥ 25), as stated above.

## References

- **DeWitt**, Phys. Rev. 160, 1113 (1967); **Wheeler** (1968) [established].
- **Kuchař**, "Time and interpretations of quantum gravity" (1992); **Isham**, "Canonical quantum gravity and the problem of time" (1993) [established].
- **Rovelli**, *Quantum Gravity* (2004), ch. on evolution without time; **Ashtekar, Pawlowski & Singh**, Phys. Rev. D 73, 124038 (2006) (the same model with a massless scalar as a clock, in loop quantum cosmology) [established].
- **Hojman, Kuchař & Teitelboim** (1976); repo E150 (no preferred "now" ⇒ λ = 1), E54, E23/r17.
