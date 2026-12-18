# E337 — Verdict on the strengths of the forces in the medium (forces thread, E330–E336)

*Date: 2026-12-14. Summary entry of the forces thread. No new computation; it collects E330–E336 and says what the medium must contain, what is explained, what is an input, and what comes next.*
*Entries: [E330](E330_couplings_at_the_grain.md), [E331](E331_strengths_of_the_four_forces.md), [E332](E332_induced_couplings_from_grain_matter.md), [E333](E333_flux_channel_followup.md), [E334](E334_gauge_groups_from_parton_counts.md), [E335](E335_compact_u1_critical_coupling.md), [E336](E336_coupling_numerology_census.md). Scripts r335–r341.*

## Question

Shivam's question: explain the strengths of the forces. In the medium picture, where do electromagnetism (α ≈ 1/137), the weak force and the strong force come from, which of their strengths can be derived rather than fitted, and what do they require of the medium?

## What the medium must contain (summary)

| Force | What the medium needs | Status |
|---|---|---|
| Gravity | flow + clock rate + texture (exact GR in medium words) | firm (E52–E62) |
| Electromagnetism | a second, flux-type channel with a Gauss law (integer flux per link) | form shown: 1/r force, like repel, unlike attract, on a lattice and on a random graph (E202, E333); strength not derived |
| Strong force | local states that carry three colours: a parton structure with n_c = 3 and a Z₃ lock for charge thirds | group type follows from the local states, the integer 3 is typed in (E201, E334) |
| Weak force | an SU(2) from a two-state (qubit) local structure plus a Higgs-like condensate that breaks it | group type follows (E334), the condensate and the weak scale are not derived; chirality not produced |

## Results that carry the verdict

1. **The strengths we see are not the grain's strengths (E330, E331).** All three gauge couplings are weak at the grain (1/α = 33, 49, 53 at the Planck mass, 2-loop) and roughly equal. Everything we see is built by running: ordering strong > weak > EM follows from the group-theory coefficients, and 1/137 is about 2 × (1/53) plus 31 of running (76 % is already there at the grain). Gravity's 10⁻³⁸ between protons is (m_p/M_Pl)², and the proton is light because a coupling of about 1/53 at the grain shrinks to the QCD scale; the 38 orders cost about 5 bits (±3 %) of the grain coupling.
2. **No unification inside the Standard Model, and no derived coupling (E330).** The three do not meet; 3/8 at the grain gives sin²θ_W = 0.20 (not 0.231); one common 1/α_G = 52.8 reproduces α_em and α_s to 1 % in the standard hypercharge convention, a 1-in-25 coincidence (4.6 bits) that depends on that convention.
3. **Induced couplings are ruled out (E332).** The medium's own matter loops give no common cutoff (the three need 10⁴¹, 10²¹ and 10⁸ GeV), the wrong weak angle (3/8), and cannot give non-abelian groups. Only "many charged species make electromagnetism weak" survives, as a size estimate (1/30 to 1/75).
4. **The flux channel works as a force (E333).** Like charges repel, unlike attract, with one coupling K ≈ 1.1 on the cubic lattice, and about 1.0 to 1.1 on a random graph. K ≈ 0.667/⟨n²⟩ (alphabet) and the force is proportional to the medium's temperature, so α is set by two free numbers (flux alphabet and T a/ħc). The medium gives the form of Coulomb's law, not its strength.
5. **Gauge groups from local states (E334).** Two states per site give SU(2) (as Sp(2)); three copies of a three-state site give U(3), i.e. SU(3) × U(1). Z₆ charge bookkeeping reproduces the Standard Model's hypercharge-colour link with no exception. The rank is the number of copies, so the integer 3 is again an input.
6. **A lattice U(1) can be a photon phase with room to spare (E335).** Critical α is about 0.08 (Wilson) to 0.12 (Villain), 4 to 17 times the real value. It is an action-dependent upper bound, not a value.
7. **Numerology guard (E336).** In a family of 15.5 million closed forms nothing reaches the precision of 1/α; chance hits at 4–5 digits are routine (any 1/α within 10⁻³ has about 1500 candidates). Rule adopted: evidence = −log₂(chance), worth a look above 10 bits, claimable above 25.

## Verdict (plain words)

- **Explained (computed or established):** why gravity is so weak between protons (it is the proton's lightness, not a weak gravitational coupling); the order of the low-energy strengths (strong > weak > EM); why electromagnetism is weaker than its two parents (it is their combination); that a flux channel with a Gauss law gives a Coulomb force between charges on a lattice or a random graph; that gauge groups can come from the local states of the medium.
- **Not explained, still inputs:** the size of the grain coupling (1/53) and of α (two free numbers); why the strong group is SU(3); the integer 3 (colours, winding 6 of E172, Z₃ lock: one input or three, untested); the weak scale (v/M_Pl = 2×10⁻¹⁷); the electron's tiny Yukawa; parity violation of the weak force.
- **No coupling value is derived anywhere in this thread.** The only near-hit (α_em and α_s from a single 1/α_G) is a 4.6-bit hint tied to a convention.
- **Does not separate A from B.** Both can carry the flux channel; A's temperature would naturally be a rest-frame quantity, B's would have to be defined without one (not checked).

Status label: **structure explained, values not**.

## Ranked next steps

1. **Chirality on the medium.** Why only left-handed fermions feel the weak force, with lattice doubling (Nielsen–Ninomiya) in the way. Candidates: domain walls (E36), Fermi points of the medium itself. Not started; the biggest missing piece.
2. **Is the integer 3 one input or three?** Colours, winding 6 and the Z₃ lock. A medium whose single structure forces all of them would cut the number of inputs; needs a model, not a count.
3. **A 3+1 D phase simulation** of a Higgsed / confining non-abelian medium on a random complex, to see when SU(2) and SU(3) are dynamical forces and where the weak scale could come from.
4. **The photon as a wave, and magnetism,** in the flux medium (currently only the entropic force is shown).
5. **What sets T a/ħc** for the flux channel: whether the temperature the force needs is tied to the grain's other scales.

## References

- E201, E202, E170, E172, E36; E260–E275 (electron); E330–E336 (this thread).
- (from memory) Machacek and Vaughn (1983–85) two-loop gauge running; Gross–Wilczek, Politzer (1973); Nielsen and Ninomiya (1981); Sakharov (1967) and Adler (1982) induced gravity and couplings.
