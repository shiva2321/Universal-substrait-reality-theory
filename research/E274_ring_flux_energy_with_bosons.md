<a id="e274"></a>
## E274 — The ring's flux energy with bosons done honestly: same shape, 73 times the weight (2026-12-14)

*Standalone entry; block E270–E279 / r275–r284. Thread "Revisit ruled-out ideas for new insights". Revisits E174 (vacuum-chosen ring) with E200 (self-tuning vacuum) in mind.*

**Question.** E174 found that one fermion species puts the ring's flux at the value with no light state (masses 1, 1, 2). Its script assumed bosons give the same flux energy with the opposite sign. If that were exact, a medium with balanced content, or a self-tuning vacuum that screens every energy term (E200), would leave the flux flat, a free modulus. Is the boson side really equal and opposite?

**Method (r278).** Use the exact periodic sine-Gordon kink lattice (Jacobi elliptic functions: φ = π + 2 am(x/k), fermion mass μ = −sn, boson potential 2sn² − 1, a Lamé operator), 6 kinks, spacing 10/M. Check r179's product-of-kinks profile against it. Compute the flux energy of one Dirac fermion (minus the sum of its 3 light singular values) and one complex boson (sum of its 6 translation-band frequencies) as a function of flux, and find where the minimum of N_F V_F + N_B V_B sits as the species ratio changes.

**Results (computed here).**
- **The earlier fermion numbers hold.** Light fermion masses from the exact lattice agree with r179's to 3 digits (e.g. 1.5701×10⁻⁴ against 1.5704×10⁻⁴ at flux 0).
- **The boson is not the fermion's partner.** Its translation band is ω_j² = W sin²((2πj + θ)/12), W = 7.25×10⁻⁴ (checked to 6×10⁻⁷), so ω ~ e^(−g/2) = 0.0135 against the fermion's s ~ e^(−g) = 1.6×10⁻⁴. The boson operator is a Lamé operator, not D†D: the fermion mass changes sign at every kink, the boson's potential does not. A supersymmetric cancellation does not occur on this ring.
- **Shape: yes. Weight: no.** The two flux curves are exact mirror images (correlation −1.0000). Peak-to-peak: fermion 4.86×10⁻⁵ M, complex boson 3.55×10⁻³ M, a ratio of **73**.
- **Where the flux sits.** Fermion-dominated (N_F > 73 N_B): flux π, masses (1, 1, 2), no light state. Boson-dominated: flux 0, masses (0, 1, 1), an exactly massless state and a degenerate pair. Interior minima exist only in a window 0.1 % wide around N_F = 73 N_B, at flux 3.19–3.27 (next to π, not generic). At exact balance the residual is 0.43 % of one boson's amplitude, so a flat modulus needs a count ratio of 73 to 0.1 %, neither natural nor supersymmetric.
- **If the flux were free anyway:** near Koide's phase δ = 2/9, d ln m_e/dδ = −51, so m_e/m_τ moves by 51 dδ. With m_p/m_e constant to about 10⁻⁷ over 7 Gyr [typed], the flux cannot have moved more than 2×10⁻⁹ rad since z ~ 1.

**Plain English.**
- E174's verdict survives: the vacuum puts the flux at 0 or π, never at a generic value. What changes is the reason. Bosons weigh 73 times more than fermions in this energy, so the winner depends on the species count, not on bosons "just cancelling" fermions.
- The flux 0 case gives the pattern (0, 1, 1). That is the pattern of the inverted neutrino ordering (E272). A boson-dominated vacuum would select it. That link is a coincidence of pattern, not a derivation.
- The idea "self-tuning vacuum makes the flux a free modulus" is not supported here: nothing in this ring makes the cancellation automatic, and only a count ratio of 73 would do it by hand. E200's screening is a general property assumed there, not tested on this ring.

**Status:** exact-lattice spectra and flux energies **computed here**; the species ratio at which the minimum switches **computed**; the claim about the screening of the sum under E200 **not tested**; neutrino link **[guess]**.

**Files:** [`r278_flux_as_modulus.py`](r278_flux_as_modulus.py) (7 s; imports r179), results [r278](results/r278_flux_as_modulus.txt), figure ![E274](figures/r278_flux_as_modulus_overview.png)
