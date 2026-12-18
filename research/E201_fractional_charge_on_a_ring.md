# E201 — Quark thirds: can a medium give exact 1/3 charges? (r206)

*Date: 2026-12-14. Open gap "quark 1/3 charges" (THEORY_CURRENT.md section 8). Standalone entry.*
*Files: [`r206_fractional_charge_on_a_ring.py`](r206_fractional_charge_on_a_ring.py), [`results/r206_fractional_charge_on_a_ring.txt`](results/r206_fractional_charge_on_a_ring.txt), [`figures/r206_fractional_charge_on_a_ring_overview.png`](figures/r206_fractional_charge_on_a_ring_overview.png). Runs in about a minute.*

## Question

Why do quarks carry 1/3 and 2/3 of the electron's charge? In the medium picture of E172 the leptons come from a ring of folds. Does the same ring give exact thirds for free, without tuning?

## Known physics used (prior art)

- Su–Schrieffer (1981): a chain whose bond pattern repeats every N sites has a domain wall that carries charge 1/N. N = 2 is the polyacetylene case (±1/2); N = 3 gives 1/3.
- Goldstone–Wilczek (1981): the charge on a kink in a modulation phase is Δφ/2π.
- Thouless pump: the same fact seen as "slide the pattern by one period, one electron is carried".
- Standard-Model anomaly cancellation: if every gauge and gravitational anomaly must cancel per generation, the quark charges are fixed by the number of colours.

## What I computed

**A. Exact thirds on a lattice (computed here).** Free fermions on a ring with a bond modulation of period N. Kink = place where the modulation phase slips by 2π/N. Charge per kink near each defect, counted in a smooth window:

| N | charge per kink | 1/N | difference |
|---|---|---|---|
| 2 | 0.49943 | 0.50000 | −6×10⁻⁴ |
| 3 | 0.33287 | 0.33333 | −5×10⁻⁴ |
| 4 | 0.24969 | 0.25000 | −3×10⁻⁴ |
| 5 | 0.19975 | 0.20000 | −3×10⁻⁴ |
| 6 | 0.16646 | 0.16667 | −2×10⁻⁴ |

The kinks agree with each other to 10⁻⁶ or better. The small residual is the window and lattice leftover, not a trend. The ring total is exactly 1 by counting (L/N + 1 states below the gap), so N kinks of 1/N each add to an integer. For N = 3, the 1/3 stays within 0.2% across modulation strengths (0.5 to 2 t), kink widths (3 and 6 sites) and spacings (120 and 180 sites).

**B. What fixes the fraction (computed here).** For a free, sliding phase the charge is Δφ/2π for any slip, to about 3%, and to 0.1% at multiples of 1/6. So a ring with a free phase does **not** give thirds. Thirds appear only if the phase is pinned to three values (a Z₃ lock, a cos 3θ term in the energy). That is an extra symmetry that has to be present in the medium.

**C. Do isolated thirds confine? (partly computed.)** Z₃ sine-Gordon wall tension: numerical 2.666667, analytic (8/3)√(Kλ) = 2.666667. A single Z₃ kink in 2 or 3 space dimensions is the end of such a wall, so its energy grows with the size of the wall; three kinks (total phase 2π) can meet with no wall left over. That is the picture of quarks that only exist in sets of three. **This is a scaling argument, not a 2D simulation.**

**D. The Standard Model route (sympy, exact).** One generation, SU(N_c) × SU(2) × U(1). Solving the four anomaly conditions gives a unique hypercharge pattern; fixing the W boson's charge (u − d = 1) gives

- Q_u = (N_c + 1)/(2N_c), Q_d = (1 − N_c)/(2N_c), electron charge −1.
- N_c = 3 gives 2/3 and −1/3. The quark charge fraction is 1/N_c in general.

So "why thirds?" is the same question as "why three colours?". The medium does not have a separate thirds problem.

## Verdict (plain words)

- **Works:** a Z₃ structure in the medium gives charge-1/3 defects that are exact (topological, not a coupling ratio) and that cannot appear alone. That matches how quarks behave.
- **Agrees:** the Standard Model's own anomaly arithmetic independently gives 1/N_c, so the two routes match.
- **Not explained:** why 3. The Z₃ lock is typed in, the same kind of input as the winding 6 → three generations in E172. Nothing here predicts it.
- **Not delivered:** the strong force itself (colour SU(3)), confinement from a 3D simulation, and the proton/neutron mass.

Status label: **mechanism found, number 3 remains an input**.

## References

- Su & Schrieffer, PRL 46, 738 (1981); Goldstone & Wilczek, PRL 47, 986 (1981); Thouless (1983).
- E172 (generations from a ring of folds, winding 6 → three light states) is the place the same Z₃ would come from.
