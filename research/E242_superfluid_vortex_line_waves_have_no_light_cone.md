# E242 — In a Galilean (superfluid) medium the line's waves have no light cone (r247)

*Date: 2026-12-14. Thread "Test strings as waves in the medium". Standalone entry.*
*Files: [`r247_superfluid_line_kelvin_waves.py`](r247_superfluid_line_kelvin_waves.py), [`results/r247_superfluid_line_kelvin_waves.txt`](results/r247_superfluid_line_kelvin_waves.txt), [`figures/r247_superfluid_line_kelvin_waves_overview.png`](figures/r247_superfluid_line_kelvin_waves_overview.png). Cache `results/r247_superfluid_line_kelvin_waves_data.npz`.*

## Question

Same test as E241 but in the other kind of medium: a plain superfluid (Gross–Pitaevskii, no light cone built in). Does its vortex line carry waves that behave like a string's?

## Prior art

Kelvin (1880) waves on a vortex line; for a quantum vortex the long-wave frequency is ω = (κ/4π) k² [ln(1/kξ) + c₀] (Pitaevskii 1961; Fetter 1967; Svistunov, Vinen). First-order (Magnus) dynamics: a line has no inertia of its own.

## What I did

3D Gross–Pitaevskii (healing length 1, sound speed 1), single vortex line in a hard-wall box (DST) × periodic z, bent into a sinusoid and evolved by split-step (dt = 0.02, t = 60). Core centroid followed; its rotation (circular polarisation) gives ω. I also solved the exact linear (Bogoliubov–de Gennes, BdG) problem for the straight vortex as a yardstick, with Richardson extrapolation of the grid spacing.

## Result (computed)

| k | ω simulation | ω exact (BdG) | ratio |
|---|---|---|---|
| 0.393 | 0.12803 | 0.12903 | 0.992 |
| 0.589 | 0.24831 | 0.25168 | 0.987 |
| 0.785 | 0.41137 | 0.40837 | 1.007 |
| 0.982 | 0.60532 | 0.59948 | 1.010 |
| 1.178 | 0.83153 | 0.82569 | 1.007 |

Simulation and exact theory agree to about 1 % (box-size check 0.7 %). The phase speed ω/k rises from 0.33 to 0.71 with k and never reaches a plateau. Exact long-wave values: phase speed 0.0445 at k = 0.02 and falling toward zero; ω/k² = 0.475 ln(1/k) + 0.301 over k = 0.02–0.3 (theory coefficient 0.5; this fit is not a precision test, about ±0.1).

## Plain words

A vortex line in a plain superfluid does not carry a wave at the speed of light or any fixed speed. Its waves get slower and slower as they get longer (the speed goes to zero), and the line's own energy is log-divergent (E240). So a plain Galilean superfluid cannot give a Nambu–Goto string. This fits the earlier finding that a rest-frame medium has no built-in single light cone and needs its speeds tuned to get one (E80, E160, E60).

Status: **computed, checked against exact linear theory.** Qualitative facts are exact (phase speed → 0, ω ∼ k² ln(1/k)); the log coefficient is only checked to ±20 %.

## References

Thomson (Kelvin) 1880; Pitaevskii, Sov. Phys. JETP 13, 451 (1961); Fetter, Phys. Rev. 162, 143 (1967). E61, E80, E240, E241.
