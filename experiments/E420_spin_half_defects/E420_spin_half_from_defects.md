# E420: Can defects of the medium be spin-1/2 fermions?  (2026-12-15, scripts r425-r427)

**Plain answer.** Yes, several ways. Spin-1/2 and the minus sign on exchange are cheap: a medium built only from bosonic parts can have them. What none of the ways gives is a light electron (the E271 size wall stays). Best candidate: a fermion as the *charge of a string-net* (Levin-Wen / Wen). It needs no fermion input, works on a random graph (checked in 2D), and is the same structure as the flux channel the medium already needs for forces.

## What was tested (all numbers from the scripts; literature facts typed from memory, not re-checked)

| Route | Result here | Fermion input needed? | Light electron? |
|---|---|---|---|
| **A. Finkelstein-Rubinstein 4pi sign** (r425) | Rotating a defect whose orientation matters gives loops in SO(3). Lift to SU(2): 2pi loop sign -1, 4pi +1 (exact to 1e-15). 300 random closed loops: class = parity of winding, 300/300, so the sign cannot be deformed away. Belt trick: the 4pi loop contracts smoothly (7 steps, all closed). This settles the "4pi assumed" caveat of E32. | No, but the sign is a **choice** of quantisation sector (Z2), not forced. In the Skyrme model the choice is made by the Wess-Zumino-Witten term: sign = (-1)^(Nc B), so the integer 3 (colours) is a typed-in input. | No (E267: frame-field defect is a line; hedgehog energy floor 3.5 m_P at gravity's stiffness) |
| **B. Hedgehog + bosonic doublet = spin from isospin** (r426) | In a hedgehog background J = L + tau/2 commutes with n.tau (1e-12) while L alone does not (6.9). Diagonalising L^2 + g n.tau, every bound state has half-integer J (0.5, 1.5, 2.5 for g = 0.5, 2, 5), degeneracy 2J+1. Hasenfratz-'t Hooft / Jackiw-Rebbi: these composites are also fermions. | No (two bosonic fields) | No. Needs a gauged SU(2) and a monopole: mass scale ~ M_W/alpha_W ~ 2-4 TeV (scaling estimate). A global hedgehog costs energy linear in size (E267). |
| **C. Jackiw-Rebbi zero modes** (E290) | Fermion *wave* on a wall: exact zero mode, charge 1/2. | **Yes**: the wave is already a spinor field. It does not make fermions out of bosons. | Gives the protected small mass (overlap M0 e^(-M0 d)), the only route past the wall. |
| **D. He-3A Weyl fermions (Volovik)** (r426, r41) | Node Berry flux +1.000 and -1.000 at kz = +-pi/2, total chirality 0. Reproduces r41. | **Yes**: the atoms are fermions. Pauli statistics is inherited, not derived. Gives emergent Lorentz cone and chirality, not spin-statistics. | Mass from a small gap; no lepton pattern. |
| **E. Levin-Wen string-net / toric code** (r427) | Z2 toric code on a **random Delaunay graph** (400 points, 1181 edges, 782 faces, mean degree 5.9) and a square lattice: e-around-m braid sign = (-1)^(m inside loop) in 2000/2000 trials each; e-e and m-m braids +1 exactly. Hence theta_psi = 0 + 0 + pi: the bound state of e and m is a **fermion**, from qubits only. Needs only a planar cell structure, no regularity. | **No.** | Point-like gauge charge, no soliton-size wall. Mass is a hopping parameter: still an input (then E290). |

## Honest limits
- r427 is 2D, and the braid test is nearly an identity of the stabilizer algebra (it checks the construction, not a new theorem). In 3+1 D the e-m braid does not exist (point and loop); a fermion needs the Levin-Wen 3D model or bosonization with a spin structure (Chen-Kapustin 2018, from memory). Not built here.
- Statistics vs spin: the 4pi sign (route A) permits spin-1/2 but the exchange sign is a separate Z2; linking them (Sorkin 1988 for solitons, Hasenfratz-'t Hooft for B) is quoted, not re-derived. Route E gives statistics but its spin comes from the dispersion/lattice and is not shown.
- Chirality: lattice routes (A-medium, E) face doublers (Nielsen-Ninomiya assumes translation invariance; random graphs are not covered by that proof, status unknown here).
- Nothing here predicts a mass or a coupling.

## Verdict
Spin-1/2 and Fermi statistics are **not a wall** for the medium. Ranking by cost: E (string-net charge; no fermion input; links to the flux channel E202/E330s) > C (needs fermion field in, but gives the only light mass) > B (heavy TeV objects) > A (a sign you choose, Nc typed in) > D (fermions in, not out).
