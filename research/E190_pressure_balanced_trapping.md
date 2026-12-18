<a id="e190"></a>
## E190 — Mass as trapped wave energy held by the medium's pressure: the bag in a medium gives mass, inertia and weight exactly (2026-12-14)

*Standalone entry; block E190–E199 / r195–r204. Script `r195`. Follow-ups: E191 (real particles), E192 (which medium can push), E193 (time-dependent test).*

**Question (Shivam).** "The masses could come from the trapped energy and its pressure applied from the medium on them." A wave is trapped in a cavity of the medium. The wave pushes outward on the cavity wall and the medium pushes inward. The cavity settles where they balance. Does that give mass, inertia and weight, and what sets the mass? E61 said that a trapped wave needs zero *net* pressure (von Laue). This entry asks where that balancing pressure comes from, and tests it in a model where the medium is a real field.

**Method (r195).**
- **A. Rigid bag** (the textbook MIT bag). N quanta of a massless wave in a sphere of radius R, plus the medium's energy B per volume: E(R) = N x/R + (4π/3) B R³. The numbers x are the eigenvalues of the wave in the sphere, computed here from the boundary conditions.
- **B. Dynamic medium** (Friedberg–Lee type). The medium is a scalar field σ with a false vacuum: σ = 0 has energy density B above the true vacuum σ = v. The trapped wave φ has mass g·σ, so it is light inside the bubble and heavy outside. For N quanta in the lowest mode, the energy is E[σ] = ∫(σ′²/2 + U(σ)) d³x + N·ω₀[σ], where ω₀ is the lowest wave frequency in the bubble. It is minimised over the radial profile σ(r) (800 nodes; λ = 2, g = 3, B = 0.05, v = 1) with the exact gradient (Hellmann–Feynman). The wave profile, the full stress tensor and the Tolman mass are then computed from the result.
- **C. Generic parameters.** 120 random "natural" parameter sets (λ 0.3–10, g 0.5–5, B/(λv⁴/12) = 0.03–0.9, all log-uniform), each solved for N = 1, 3, 10, 30 and 60 quanta. A bag counts as *bound* if a false-vacuum bubble survives and its energy is below that of N free quanta (N·g·v). How few quanta make a bag, and is mass × size ever small?

**Added mathematics.**
1. Rigid bag: dE/dR = 0 gives R⁴ = N x/(4πB) and E = 4BV. The wave carries 3/4 of E, and its outward pressure E_wave/(3V) equals B. So M = (4/3)(N x)^(3/4)(4πB)^(1/4), which grows only as B^(1/4), and M·R = (4/3) N x.
2. The stress trace for a static solution is T^ii = −½σ′² − 3U − f′² + 3ω²f² − 3g²σ²f² (f is the wave profile). By the Derrick scaling argument, ∫T^ii = −dE/d ln R, with R the overall size at fixed N. So the net pressure is minus the slope of the energy against volume, and it vanishes at the minimum.
3. E = ωQ-type relation: dE/dN = ω.

**Results (computed here, r195).**

*A. Rigid bag.* Spin-½ eigenvalues x (MIT boundary condition): 1s½ 2.0428, 1p3/2 3.2039, 1p½ 3.8115, 1d5/2 4.3273, 1d3/2 5.1231, 2s½ 5.3960 (textbook 2.0428, 3.2043, 3.8120, 4.3249, …). At the same B the excited modes weigh (x/x₁)^(3/4) = 1.40, 1.60, 1.76, 1.99 and 2.07 times the ground state, never more than about twice. A scalar wave has x = π, 4.493, 5.763, 6.283. Minimising E(R) numerically gives R and E equal to the closed form to 4×10⁻⁵ and E/(BV) = 4.0000, E_wave/(BV) = 3.0000.

*B. Dynamic medium.* With the medium as a real field, the bag is a bubble of false vacuum with the wave inside, and a wall of thickness about 1/m_σ.
| quantity | result |
|---|---|
| one or two quanta | no bubble: the wave is too heavy outside to be trapped, and the medium collapses to the true vacuum |
| N = 8 to 1024 | a bubble exists; M = 20.6 (N = 8), 93.2 (64), 399 (512), 650 (1024) |
| von Laue integral ∫T^ii / E | 1.2×10⁻³, 3.0×10⁻⁴, 6.5×10⁻⁵ at h = 0.1, 0.05, 0.025 (falls as h²) |
| Tolman mass ∫(T⁰⁰ + T^ii) / E | 1.0003 (N = 64, h = 0.05) |
| dM/dN against ω | 1.00003 (N = 8, 64, 512) |
| local slope d ln M/d ln N | 1.00, 0.96, 0.82, 0.75, 0.72, 0.71, 0.70, 0.70, 0.70, 0.70 (N = 1 … 1024) |
| thin-wall formula (finite well, wall tension) | M within 10 %, 8 %, 6 % at N = 64, 256, 1024; its own slope 0.71–0.72 |

- **Pressure = slope of the energy.** Stretch the medium's profile by a factor s (wave re-solved) and compute the net pressure ∫T^ii directly. It equals −s·dE/ds (= −dE/d ln R) to 5×10⁻⁴ over s = 0.75–1.35 (correlation 1.00000), and it vanishes at s = 1, the energy minimum. For s = 0.8 the net pressure is +27.1 (the wave pushes out), for s = 1.2 it is −33.2 (the medium pulls in). A static bag out of balance has a Tolman mass different from E: 1.28 E at s = 0.8 and 0.65 E at s = 1.2. Weight and inertia agree at the balance, and for a bag that breathes, on time average (E193).
- **The slope below 3/4.** The wall tension term ∝ R² ∝ N^(1/2) keeps the local slope at 0.70–0.72 up to N = 1000, and the thin-wall formula has the same slope. It tends to 3/4 only for much larger N.

*C. Random natural parameters (120 sets).* Number of sets, of 120, in which a bound bag forms:
| N quanta | 1 | 3 | 10 | 30 | 60 |
|---|---|---|---|---|---|
| bound bags | **0** | 14 | 45 | 72 | 82 |

- **A single quantum never forms a bag** (0 of 120). The wall's surface tension costs more than one quantum can pay. About three quanta are the minimum: the smallest N that binds is 3 in 14 sets, 10 in 31, 30 in 27 and 60 in 10, and 38 sets never bind up to N = 60. (A "baryon-like" minimum of 3 quanta, but with scalar waves.)
- For the bound bags, M·R_rms/N lies between 3.0 and 4.8 (median 3.5), comparable to the rigid scalar-wave bag (4/3)π = 4.2 per quantum. The smallest M·R_rms of any bound bag is 10.4 (at N = 3). **Mass times size is never small.**

**Interpretation, in plain English.**
- **Shivam's picture works as a model, and it settles the pressure question.** A wave trapped in a bubble of the medium's higher-energy state pushes outward. The state's energy density B pushes back. The bubble settles where the two cancel. At that point three things are exact: the mass is the trapped energy plus the bubble's own energy (4BV), the object weighs what it resists (Tolman mass = E), and the net pressure is minus the slope of the energy against size. The wave alone carries three quarters of the mass, and the medium's share is one quarter.
- **The pressure is not an extra source of mass.** It is what a stable object must cancel. In E61's words, pressure is what the trap must balance. Here we can see where it comes from: it is the energy cost of the higher state of the medium.
- **What fixes the mass.** One number, B (the medium's energy density difference), sets the scale: M ∝ B^(1/4). The number of trapped quanta and the mode set a factor (N x)^(3/4), which is of order one to a few thousand. Nothing in the mechanism sets B.
- **The limits are built in.** A bag cannot be much lighter than its own inverse size (M·R ≥ 2.7 for one spin-½ quantum). Excited states of the same bag sit within a factor of two of the ground state. A single quantum never forms a bag with natural parameters (0 of 120 sets), because the wall costs more than the quantum can pay; about three quanta are needed in 12 % of the sets, ten in 38 %. E191 puts these limits against real particles.

**Status:** rigid bag **proved (textbook, checked)**; dynamic bag **computed here (3D radial, one parameter set and a 120-set scan)**; net pressure = −dE/d ln R **computed here (5×10⁻⁴)**; Tolman mass = E at the balance **computed here (3×10⁻⁴)**. Spinor (Dirac) trapped wave in a dynamic medium **not done** (the scalar wave stands in; the rigid spin-½ values are analytic). Moving 3D bags **not done** (E193 does 1+1 D).

**References** (from memory unless linked): Chodos, Jaffe, Johnson, Thorn & Weisskopf, PRD 9, 3471 (1974) (MIT bag, E = 4BV); Friedberg & Lee, PRD 15, 1694 (1977), PRD 16, 1096 (1977) (non-topological solitons); Lee & Pang, Phys. Rep. 221, 251 (1992); Derrick, J. Math. Phys. 5, 1252 (1964); von Laue, Ann. Phys. 35, 524 (1911); Tolman (1934). See also E61.

**Files:** [`r195_bag_pressure_balance.py`](r195_bag_pressure_balance.py) (about 2.5 min with the scan cached; the scan itself takes about 4 min on 4 cores with single-thread workers, `--rescan` to redo it), results [r195](results/r195_bag_pressure_balance.txt), figure ![E190](figures/r195_bag_pressure_balance_overview.png)
