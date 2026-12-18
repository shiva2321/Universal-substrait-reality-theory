# E334 — Where could a gauge group come from in a medium? Parton counts of the local degrees of freedom (r339)

*Date: 2026-12-14. Forces thread (E330–E339). Standalone entry.*
*Files: [`r339_gauge_groups_from_parton_counts.py`](r339_gauge_groups_from_parton_counts.py), [`results/r339_gauge_groups_from_parton_counts.txt`](results/r339_gauge_groups_from_parton_counts.txt), [`figures/r339_gauge_groups_from_parton_counts_overview.png`](figures/r339_gauge_groups_from_parton_counts_overview.png). Runs in about 30 seconds.*

## Question

Shivam's overnight question: where could U(1), SU(2) and SU(3) come from in the medium? The quantum-bit medium of E170 already makes fermions (Jordan–Wigner) and the flux channel of E202 makes a U(1) Coulomb law. Can the same kind of medium also give the non-abelian groups, and what does it have to be told?

## What I did

The parton (slave-particle) construction is how known quantum media get emergent gauge fields (Affleck–Marston; Wen's string-net and spin liquids). A site holds n_f local states (2 for a qubit, 3 for a qutrit). Write them with n_c copies of fermions f_{aα}; the physical symmetry acts on the flavour index a, and the construction has a redundancy (the gauge algebra) acting on whatever the flavour symmetry leaves alone. I computed the gauge algebra as the centraliser of su(n_f) inside so(2n_f n_c), i.e. among all fermion bilinears including pairing terms, for n_f = 2, 3, 4 and n_c = 1…4. A Fock-space check counts the gauge-singlet states. Then I enumerated the Standard Model's multiplets to test the hypercharge rule of the Z₆ quotient.

## Results (computed here)

**A. The type of group is fixed by the local states, the rank by an integer.**

| n_f | n_c = 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 2 (qubit) | sp(2) = su(2), dim 3 | sp(4), 10 | sp(6), 21 | sp(8), 36 |
| 3 (qutrit) | u(1), dim 1 | u(2), 4 | u(3), 9 | u(4), 16 |
| 4 | u(1) | u(2) | u(3) | – |

(dim, centre, derived part and rank were all computed; each entry matches the stated algebra.) For n_f = 2 a pairing singlet ε_{ab} f_{aα} f_{bβ} exists, which gives the symplectic group: one parton copy on a qubit site gives SU(2) gauge redundancy exactly. For n_f ≥ 3 no pairing singlet exists and the group is U(n_c) = SU(n_c) × U(1). So SU(3) colour appears as a gauge group only if each site carries three identical parton copies (n_c = 3), and then comes with a U(1).

**B. Fock-space check.** Qubit (n_f = 2, n_c = 1): the gauge-invariant states are the 2 half-filled ones, a spin-½ doublet. n_f = 3, n_c = 3, three particles (84 states): SU(3) colour singlets number 10, the flavour decuplet. One particle: 0 singlets. n_f = 2, n_c = 3, three particles (20 states): 4 singlets, spin 3/2. So the colour-singlet rule forces three-fermion states into a definite flavour pattern, as hadrons show.

**C. The Z₆ rule of Standard Model matter (enumerated, exact).** For every left-handed multiplet, with colour triality t, SU(2) duality d and hypercharge Y: 6Y ≡ 4t + 3d (mod 6). That includes the Higgs. So the faithful gauge group is (SU(3) × SU(2) × U(1))/Z₆, and every field has electric charge Q ≡ 2t/3 (mod 1): the one-thirds *are* the colour triality (0 exceptions in the 5 matter multiplets and their members). A Z₃ lock on the medium (E201) that is the colour triality would therefore give fractional charge and colour confinement together. The count Z₆ = Z₃ × Z₂ also matches the 6 folds of E172; with such small integers that is a one- or two-bit coincidence.

## Verdict (plain words)

- **Works:** a medium of local quantum states can carry gauge groups with no extra ingredient (qubit → SU(2); three-state sites with three copies → SU(3) × U(1)), which fits the quantum-bit medium of E170 and the Z₃ lock of E201.
- **The same integer again:** the rank is the number of parton copies. "3" is typed in here too, as in E172 (winding 6), E201 (Z₃ lock), and the three colours. Nothing in this computation connects them. If they are one number the medium has a single input "3"; that is untested.
- **Not delivered:** (i) in 3+1 dimensions a gauge group from this construction is a redundancy; whether it is a dynamical force depends on the medium's phase. U(1) can deconfine (E202, E335), SU(2) and SU(3) at weak coupling confine at their own scale (E331 C) unless a condensate breaks them (the weak group is that case). Not simulated here. (ii) Chirality: the weak force acts only on left-handed fermions. Nothing here produces it, and lattice media double their fermions (Nielsen–Ninomiya); the known routes need extra structure (domain walls in a fifth dimension as in the hyperdimensional medium of E36, or Fermi points as in ³He-A). (iii) The Higgs sector and the weak scale.

Status label: **group type derivable from the medium's local states; the integer 3, chirality and the dynamics are open**.

## References

- (from memory) Affleck & Marston, PRB 37, 3774 (1988); Wen, *Quantum Field Theory of Many-Body Systems* (2004) (projective symmetry group, invariant gauge group); Howe duality (Howe 1989); Nielsen & Ninomiya (1981); Kaplan (1992) domain-wall fermions; Volovik, *The Universe in a Helium Droplet* (2003).
- E170 (quantum-bit medium), E172, E201 (Z₃ lock, anomaly route), E202, E331 C.
