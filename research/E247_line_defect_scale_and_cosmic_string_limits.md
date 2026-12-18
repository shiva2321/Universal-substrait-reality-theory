# E247 — If the medium has strings left over, how heavy may they be? (r252)

*Date: 2026-12-14. Thread "Test strings as waves in the medium". Standalone entry.*
*Files: [`r252_line_defect_scale_and_cosmic_string_limits.py`](r252_line_defect_scale_and_cosmic_string_limits.py), [`results/r252_line_defect_scale_and_cosmic_string_limits.txt`](results/r252_line_defect_scale_and_cosmic_string_limits.txt), [`figures/r252_line_defect_scale_and_cosmic_string_limits_overview.png`](figures/r252_line_defect_scale_and_cosmic_string_limits_overview.png)*

## Question

If the medium's strings are real lines in space, an early stirring (E210) could have left a network of them. What tension is allowed, and could they be the "strings of string theory" at Planck scale?

## Prior art and typed-in limits

Kibble (1976) mechanism; Vilenkin (1981), deficit angle 8πGμ. Typed in, not recomputed: CMB (Planck) Gμ < about 1e-7 (from memory); pulsar timing (NANOGrav 15-yr, arXiv:2404.02705): a Nambu–Goto network that explains the signal has log₁₀Gμ in [−11.99, −9.90] (68 %), this is a fit to the signal, not a detection, and black-hole binaries also explain the signal. Jackson–Jones–Polchinski (2005) reconnection probabilities (from memory).

## What I computed (conversions only, no network simulation)

BPS string μ = 2πη² (E240). Gμ = 2π(η/M_P)², M_P = 1.2209e19 GeV.

| scale | η [GeV] | Gμ | note |
|---|---|---|---|
| hadronic tube | 0.17 | 1.2e-39 | not BPS; μ = 0.184 GeV² |
| electroweak | 174 | 1.3e-33 | |
| 1e12 GeV | 1e12 | 4.2e-14 | |
| 1e15 GeV | 1e15 | 4.2e-8 | just under CMB |
| GUT 2e16 | 2e16 | 1.7e-5 | excluded |
| Planck | 1.2e19 | 6.3 | deficit angle 158 rad |

CMB limit gives η ≲ 1.5e15 GeV. The pulsar-timing range gives η from 4.9e12 to 5.5e13 GeV. A Planck-tension string is excluded by 6e7 in Gμ (8e3 in η), and its deficit angle (25 turns) shows it cannot be an ordinary gravitating defect.

## Plain words

- If the medium's elementary line had a Planck-scale tension (as in string theory) it could not be spread through space today. A lighter line (4 to 5.5 orders below Planck) is allowed.
- Lines like our own hadronic tubes carry about 30 orders less gravity than the allowed ceiling; they are never visible in gravity.
- If a network exists, its type can be told apart: field-theory (medium vortex) strings reconnect with probability near 1; string-theory strings with 1e-3 to 1. This only matters if a network is found. No evidence for one is claimed.

Status: **computed (unit conversions) with literature limits typed in.** Open: simulate a network, which is a large job.

## References

Kibble, J. Phys. A9, 1387 (1976); arXiv:2404.02705; Jackson, Jones, Polchinski, JHEP 0510:013 (2005). E210, E240, E245.
