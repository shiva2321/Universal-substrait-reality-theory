# E244 — Does a medium string bring string theory's graviton and extra dimensions? (r249)

*Date: 2026-12-14. Thread "Test strings as waves in the medium". Standalone entry.*
*Files: [`r249_string_quantum_consistency.py`](r249_string_quantum_consistency.py), [`results/r249_string_quantum_consistency.txt`](results/r249_string_quantum_consistency.txt), [`figures/r249_string_quantum_consistency_overview.png`](figures/r249_string_quantum_consistency_overview.png)*

## Question

String theory gets a massless spin-2 particle (the graviton) from the vibrations of a closed string, and pays for it with 26 (or 10) dimensions. If the medium's string is "waves", do we get the graviton, and do we need extra dimensions?

## Prior art

Light-cone quantisation of the bosonic string (Goddard–Goldstone–Rebbi–Thorn 1973): zero-point intercept a = (D−2)/24; the level-1 state is massless only for a = 1, i.e. D = 26 (D = 10 for the superstring). Scherk–Schwarz (1974), Yoneya (1974): the closed-string massless spin-2 state is the graviton. Polchinski–Strominger (1991) effective string for non-critical D. Lüscher (1980).

## What I computed

**A. Zeta regularisation (computed).** S(ε) = Σ n e^(−εn) − 1/ε² → −1/12; at ε = 0.003 it is −0.08333330. So D−2 waves give E₀ = −π(D−2)/(24R), the Lüscher term.

**B. Table of D = 3, 4, 5, 6, 10, 26 (computed).** Only D = 26 has a = 1 and a massless level-1 state (open string 24 states, closed 576 = 24²).

**C. Our case D = 4 (computed).** Level-1 closed (1,1) states in D = 4: helicities −2, 0, 0, 2 with M²α′ = 11/3 (a = 1/12), i.e. M = 4.80 √σ. A massive state with 4 components is not an SO(3) multiplet. This is no inconsistency for a flux tube: its Lorentz symmetry is broken by the tube and realised nonlinearly (Polchinski–Strominger; the coefficient is ∝ 26 − D).

**D. What the medium tube has (from r246 and the lattice literature).** Two massless transverse waves (speed c, E241), and one massive pseudoscalar (the worldsheet axion, 1.85 √σ, Q = 0.38 ± 0.04). No massless spin-2 state on the tube. No extra dimensions needed.

## Plain words

String theory's two big prizes, the graviton and the extra dimensions, come together from the fact that a free quantum string only works in 26 (or 10) dimensions. A tube in 3+1 dimensions is a perfectly good but different object (an "effective string") that does not contain a graviton and does not need extra dimensions. So "strings = waves in a medium" does NOT bring string theory's gravity with it. In the medium picture the graviton stays the wave of the texture (E60), which is a field property, not a string state.

Status: **established physics, numbers checked.** Verdict: the stringy ingredients that need D = 26 or 10 do not transfer; the Nambu–Goto part does.

## References

Goddard, Goldstone, Rebbi, Thorn, Nucl. Phys. B56, 109 (1973); Scherk & Schwarz, Nucl. Phys. B81, 118 (1974); Polchinski & Strominger, PRL 67, 1681 (1991); arXiv:2411.03435. E60, E241, E243.
