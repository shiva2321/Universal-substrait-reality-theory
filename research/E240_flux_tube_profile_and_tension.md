# E240 — A string as a flux tube in the medium: what it is and what it costs (r245)

*Date: 2026-12-14. Thread "Test strings as waves in the medium". Standalone entry (not merged into LAB_NOTEBOOK.md).*
*Files: [`r245_flux_tube_profile_and_tension.py`](r245_flux_tube_profile_and_tension.py), [`results/r245_flux_tube_profile_and_tension.txt`](results/r245_flux_tube_profile_and_tension.txt), [`figures/r245_flux_tube_profile_and_tension_overview.png`](figures/r245_flux_tube_profile_and_tension_overview.png)*

## Question

Shivam: "the strings are just a type of waves in a way". If the medium has a string, what is it made of, and what does it cost in energy? Is the cost finite?

## Prior art

Nielsen–Olesen (1973) vortex of the Abelian-Higgs model; Bogomolny (1976) and Jacobs–Rebbi (1979): at the critical coupling the tension is exactly 2πη² per unit of flux and parallel strings feel no force; Abrikosov (1957) type I / type II. For a plain superfluid (no gauge field) the vortex line energy is log-divergent (Onsager/Feynman).

## What I computed

Radial vortex of the Abelian-Higgs medium, L = |Dφ|² − ¼F² − (λ/4)(|φ|² − η²)², solved as a boundary-value problem. Units e = η = 1, β = λ/2e².

**A. Exact check (computed).** At β = 1 the tension is 2πη²n: n = 1 gives 0.999998657, n = 2 gives 1.999999453, n = 3 gives 2.999999453 (units 2πη²). Error 1e-6.

**B. Tension against coupling (computed).** ε₁(β) in units 2πη²: 0.05 → 0.566, 0.25 → 0.757, 0.5 → 0.868, 1 → 1.000, 2 → 1.157, 4 → 1.341, 10 → 1.627, 20 → 1.875. The sign of ε₂ − 2ε₁ changes at β_c = 0.99998 (attract below 1, repel above). A gas of separate strings needs β ≥ 1.

**C. Width (computed).** Flux is exactly 2π/e. rms flux radius 1.995 / 1.732 / 1.564 per (eη) for β = 0.25 / 1 / 4.

**D. Take the gauge field away (computed).** A line in a plain Goldstone/superfluid medium: E/L = 2πη² ln(R/ξ), slope 1.00000 against ln R. With R = Hubble radius and ξ = Planck length, ln = 141.5, so the line costs 141 times the gauge string and the cost grows without bound with the size of the region.

## Plain words

- A "string" in the medium is a thin tube of twisted medium (a vortex), not a free wave. Its tension is 2πη² at the balance point, a finite number.
- That finite number exists only if the medium has a gauge field (light). Without it the cost grows with the size of the universe. This ties back to E71: light must be a gauge wave.
- Whether lines attract or repel is set by one coupling; the balance point β = 1 is exact.

Status: **computed (known result reproduced to 1e-6)**. Nothing new in the physics; this is the base the later entries stand on.

## References

Nielsen & Olesen, Nucl. Phys. B61, 45 (1973); Bogomolny, Sov. J. Nucl. Phys. 24, 449 (1976); Jacobs & Rebbi, PRB 19, 4486 (1979). E71, E241.
