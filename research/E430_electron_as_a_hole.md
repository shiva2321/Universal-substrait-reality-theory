## E430 — The electron as a hole in the medium (2026-12-15)

*Standalone entry; block E430–E439 / r435–r444. Thread "Test the electron as a hole in the medium". Uses E191, E267, E271, E290.*

**Question.** Can a hole (a vacancy, a bubble of missing medium, a quasi-hole in a filled sea) be tiny and light at once, and so get past the confined-energy wall M c² R ≥ ~2 ħc that killed every lump-electron (E271)?

**Method (r435).** Three kinds of hole. (A) A classical hole: the critical bubble of true vacuum in a biased φ⁴ medium, solved as the O(3) bounce for bias 0.2 to 0.74 (the spinodal is near 0.77). (B) A quasi-hole in a filled band: a staggered-mass lattice Dirac chain (2000 sites), gaps 0.4 to 0.05. (C) The gap ratio the electron needs, and a BCS-type gap Δ = W e^(-1/g).

**Results (computed here).**
- **Classical holes obey the wall.** With the coupling λ taken out, E·R_rms·λ ranges from 2850 (bias 0.2) down to 12.5 (bias 0.74). With a perturbative-control coupling λ ≤ 4π, κ = E R/ħc ≥ 0.99. The electron allows κ ≤ 7.3×10⁻⁷: short by 1.4×10⁶ (E271 had 2.7×10⁶). Near the spinodal E R → 0 only because the bubble shrinks to a ripple whose action is below ħ, where a classical lump is not a valid description.
- **A quasi-hole in a filled band is a different thing, and it works.** Particle and hole have identical rest energy (0.40000, 0.20001, 0.10001, 0.05002 for gap 0.4 to 0.05) and opposite charge at every gap: the hole is the antiparticle, for free. Its wave-packet size (Compton length) is v/Δ and grows as the gap shrinks, while its internal size stays one lattice spacing. The wall limits internal size, not packet size, so it does not apply.
- **So the hole escapes the wall by the same exit as everything else: the mass is a small gap.** The electron needs Δ/W = 4.2×10⁻²³ (W = Planck mass), i.e. ln(W/Δ) = 51.53. If the gap is BCS-like, Δ = W e^(-1/g), the coupling is g = 0.01941 (muon 0.02165, tau 0.02306). g_e/α = 2.66 is within 0.27 % of 8/3, but a library of 1092 "nice" values p/q·α^a·π^b has about 2.3 hits within 1 % of a random target, and 2 for g_e. That is no evidence (P = 0.75).
- **Gain:** the hole picture gives the antiparticle, charge conjugation and (with a two-state site) Pauli exclusion without extra rules. Laughlin quasi-holes carry charge e/m, fitting quark thirds (E201) but not an integer-charge electron.

**Plain English.** A hole that is a real bubble is no better than a lump: it is a million times too big for the electron. A hole in a filled sea is a particle with no confined energy, and it can be point-like and light, but then its mass is just the size of the gap, and the gap is one more small number to explain (e^-51.5 again). Nothing new gets predicted.

**Status:** (A) and (B) **computed here**; (C) arithmetic, with a look-elsewhere count (the 1 % window and library are my choices).

**Files:** [`r435_electron_as_hole.py`](r435_electron_as_hole.py) (about 20 s), results [r435](results/r435_electron_as_hole.txt)
