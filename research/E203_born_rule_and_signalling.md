# E203 — The full quantum side, part 1: does a non-local medium relax to the Born rule, and is "no signalling" only an equilibrium fact? (r208, r209)

*Date: 2026-12-14. Open gap "the full quantum side" (THEORY_CURRENT.md sections 1 and 8, item 5). Follows E110, which left open "a toy model of a non-local substrate relaxing to the Born rule". Standalone entry.*
*Files: [`r208_quantum_relaxation_born_rule.py`](r208_quantum_relaxation_born_rule.py) (about 30 min under load with 1 million particles; cached, `--replot`), [`r209_signalling_needs_nonequilibrium.py`](r209_signalling_needs_nonequilibrium.py) (about 9 min), results in [`results/r208_quantum_relaxation_born_rule.txt`](results/r208_quantum_relaxation_born_rule.txt) and [`results/r209_signalling_needs_nonequilibrium.txt`](results/r209_signalling_needs_nonequilibrium.txt), figures [`r208`](figures/r208_quantum_relaxation_born_rule_overview.png) and [`r209`](figures/r209_signalling_needs_nonequilibrium_overview.png). Need numpy, scipy, numba, matplotlib.*

## Question

E110 found that a medium obeying one-particle quantum mechanics is exactly a fluid (Madelung), and that for two entangled particles the guiding flow lives in configuration space and is non-local. Two questions were left:
1. If particles in such a medium start with the wrong distribution, does the Born rule (density = |ψ|²) come out on its own?
2. Quantum mechanics forbids sending signals even though the flow is non-local. What protects that?

## Prior art

This is the pilot-wave (de Broglie–Bohm) programme. Valentini and Westman (2005) showed numerically that a non-equilibrium density relaxes toward |ψ|² (coarse-grained H-function falls roughly exponentially). Valentini (1991, 2002) argued that no-signalling holds only at equilibrium. I wrote the code independently and do not claim novelty. What is new here is only that it is run in this repo's setting and checked against the medium picture.

## What I did

**r208. Relaxation (computed here).** A particle in a 2D box [0,π]², guided by v = Im(∇ψ/ψ), with wave function made of M×M modes of equal amplitude and fixed random phases. Start density = the ground state |φ₁₁|² (far from |ψ|²). One million particles for the main run, 32×32 cells, RK4 step 0.004. The coarse-grained H̄ is the relative entropy of the ensemble histogram against |ψ|² on the same cells; the sampling bias (cells−1)/2N is subtracted.

| result | number |
|---|---|
| H̄ at t = 0 (16 modes) | 0.897 |
| H̄ at t = 4π | 0.087 (falls ×10.3) |
| fit H̄ ∝ exp(−t/τ), t ≤ 2π | τ = 5.7 |
| particles lost or hitting a node | 0 of 10⁶ |
| time step: dt = 0.004 vs 0.002, 200k particles | H̄ differs by at most 6×10⁻³ (under 1 %) |
| control: start already in |ψ|² (500k) | H̄ stays at the sampling floor (0.0016 against 0.0010) |

Number of modes (300k particles each, fall of H̄ by t = 4π): 4 modes ×1.2; 9 modes ×5.2; 16 modes ×10.5; 25 modes ×115. One mode is trivial here (the start is already |ψ|²); analytically a real single eigenstate has zero velocity, so a non-equilibrium start would never move [not simulated].

**r209. Signalling (computed here).** Two particles in 1D boxes, an entangled 4×4-mode state (entanglement entropy 0.84, maximum ln 4 = 1.39). The sender does something to particle 2 only: a unitary phase kick exp(3i·g(x₂)) on the wave function. Quantum mechanics says particle 1's distribution cannot change. The receiver histograms x₁ at a time 2.5 later, with and without the kick, for the *same* initial particles. The signal is the total-variation distance between the two histograms (40 bins, 100,000 particles per ensemble). Ensembles: equilibrium (|ψ|², the control) and non-equilibrium (the product of the two marginals, no correlations). Each is evolved for a time t_pre before the kick.

| t_pre | equilibrium: H̄ | signal | non-equilibrium: H̄ | signal | signal in control scatters |
|---|---|---|---|---|---|
| 0 | 0.0014 | 0.0115 | 0.200 | 0.0752 | +20 |
| 1 | 0.0013 | 0.0188 | 0.078 | 0.0748 | +20 |
| 2 | 0.0013 | 0.0142 | 0.071 | 0.0472 | +11 |
| 4 | 0.0016 | 0.0124 | 0.037 | 0.0485 | +11 |
| 8 | 0.0013 | 0.0178 | 0.012 | 0.0233 | +3 |
| 16 | 0.0018 | 0.0126 | 0.004 | 0.0166 | +0.7 |

- **Equilibrium control: no signal.** Mean 0.0146 (sd 0.0030), close to the sampling floor for two histograms of 10⁵ points (about 0.011 for independent samples; the kicked trajectories add a little numerical error). Individual trajectories do change with the kick, but the histogram does not.
- **Non-equilibrium: a real signal, 5× the floor** at t_pre = 0 (about 20 scatters), falling as the ensemble relaxes and sitting inside the control's scatter once H̄ ≈ 0.004.
- The fall tracks H̄ (rank correlation 0.94, p = 0.005, six points) but is not proportional to it.
- **Numerical note.** With time step 0.01 the kicked trajectories carried a visible error (signal 0.027 in the equilibrium control, twice the floor). At step 0.004 the error is at the floor, and 0.002 gives the same (0.0125 against 0.0139), so r209 uses 0.004. The kicked state is truncated at 16 modes (norm 0.9995).

## Verdict (plain words)

- **A non-local medium can reach the Born rule by itself** (toy confirmed): H̄ falls by 10× in 4π for 16 modes and 115× for 25, and stays at equilibrium once there. It needs enough modes mixing; few modes relax poorly, so the Born rule is a typical state, like a thermal state, not an inevitable one.
- **"No signalling" looks like a property of that equilibrium**, not of the dynamics: with the same non-local flow, a non-equilibrium ensemble does carry a signal from the sender to the receiver, and it fades as the ensemble relaxes. Same result as Valentini's claim, reproduced here.
- **What this means for the medium picture.** A quantum substrate with a fluid limit and a non-local guiding flow is consistent with quantum mechanics only if the medium has already relaxed. Any early-universe or exotic place that was not relaxed would carry a signalling channel. That is a prediction in principle, but nobody has a way to see it yet (relic non-equilibrium would be a very small effect).
- **Cost, unchanged:** this kind of non-local flow needs an absolute "now", i.e. a preferred frame (the E80 cost). That fits candidate A and is awkward for candidate B.
- **Not done:** many-body (more than 2 particles), spin and fermion statistics, relativistic version, and a causal-set version.

Status label: **toy confirmed, one more argument that the quantum side can sit in the medium only with a preferred frame**.

## References

- Valentini, Phys. Lett. A 156, 5 (1991); Valentini & Westman, Proc. R. Soc. A 461, 253 (2005) (relaxation).
- E110 (quantum as fluid), E80 (preferred-frame cost).
