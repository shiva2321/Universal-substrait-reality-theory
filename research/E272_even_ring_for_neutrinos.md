<a id="e272"></a>
## E272 — The even ring that failed for charged leptons fits neutrinos, and asks for a heavy-ish neutrino sum (2026-12-14)

*Standalone entry; block E270–E279 / r275–r284. Thread "Revisit ruled-out ideas for new insights". Revisits E172, E173 and E264.*

**Question.** E173 proved that an evenly spaced ring of folds, with any hopping and any flux, cannot give the charged leptons: its masses are m_k = s_k^p with s_k² = A(1 + u cos(φ + 2πk/3)) and u = 2 t_a t_b/(t_a² + t_b²) ≤ 1, a bound on how hierarchical a ring spectrum can be. The charged leptons need u = 1.83 to 1.99. Neutrinos are far less hierarchical. Does the ring fit them?

**Method (r276).** For any mass triple the Fourier test gives (A, u, φ) uniquely, so "ring-allowed" means u ≤ 1. Scan the lightest neutrino mass for normal (NO) and inverted (IO) ordering with the measured splittings (NuFIT 6.0 values, typed from memory, ±2 %), for p = 2 (mass = s²) and p = 1 (mass = s). Find where u ≤ 1, where u = 1 exactly (a truly even ring: t_a = t_b, two parameters), and what that predicts. Monte Carlo over the splitting errors.

**Results (computed here).**
- **Control.** Charged leptons: u = 1.83 (p = 2), 1.99 (p = 1). Not ring-allowed, as in E173. The Koide form (roots) has u = 1.41421 = √2.
- **Inverted ordering is ring-allowed almost automatically.** Its pattern is one light state and two nearly equal heavy ones, which is the ring's (0, 1, 1) shape. With the lightest mass at zero, u = √(1 + 3d²) = 1.00009 (d = 0.0077 is the relative splitting of the pair). So the ring needs only a lightest mass above 2.9 µeV (p = 2) or 0.76 meV (p = 1). The even ring (u = 1) sits exactly at that edge: lightest 2.9×10⁻⁶ eV (p = 2) or 7.6×10⁻⁴ eV (p = 1), sum 0.099 eV, m_β = 0.049 eV, m_ββ = 0.018–0.048 eV. The Monte Carlo over the splitting errors gives 2.9 ± 0.15 µeV.
- **Normal ordering is allowed only if the spectrum is partly degenerate.** u ≤ 1 needs a lightest mass of at least 0.0114 eV (p = 2, sum ≥ 0.077 eV) or 0.0281 eV (p = 1, sum ≥ 0.115 eV). The oscillation minimum for NO is 0.059 eV, so the ring removes the hierarchical corner of normal ordering.
- **The cosmology test.** Every ring-allowed case has a sum of masses of 0.077 eV or more. DESI DR2 BAO with the CMB gives Σm < 0.064 eV in ΛCDM and < 0.16 eV when dark energy is allowed to evolve (w₀wₐ), both at 95 % (looked up 2026-12-14). So the ring for neutrinos is disfavoured by the ΛCDM bound (by a factor 1.2 to 1.8) and allowed in the evolving-dark-energy case. KATRIN (m_β < 0.45 eV) says nothing yet.
- **A real limit of the test.** A Z₃ circulant has fixed eigenvectors (the Fourier modes), so it cannot make the PMNS mixing; aligned with the charged leptons it gives none, misaligned it gives all entries 1/√3 (the measured |U_e3|² = 0.022 is not 1/3). The ring fixes eigenvalues only. Mixing is a separate input. And only the even-ring case (u = 1, two parameters) predicts anything (the lightest mass); the general ring has three parameters for three masses.

**Plain English.**
- E173's wall is a wall about hierarchy. The charged leptons are hugely hierarchical; neutrinos are not. So the dead ring idea is not wrong everywhere.
- It does not predict much. For inverted ordering it only asks that the lightest neutrino is not exactly zero. For normal ordering it asks for neutrinos heavier than cosmology currently likes.
- That makes it testable in a useful way: if JUNO finds normal ordering and cosmology keeps a sum near 0.06, the ring-for-neutrinos is dead; if the sum comes out above 0.08, or dark energy is confirmed to evolve and the bound relaxes to 0.16, it stays alive. It is tied, loosely, to version B (evolving dark energy).
- It is a narrow revival of a dead idea, not a mechanism: the ring would need a separate ring for neutrinos, and the mixing is not explained.

**Status:** ring-allowed windows and the u = 1 points **computed here**; oscillation inputs **typed** (NuFIT 6.0, 2024); cosmology limits **looked up**; mixing **not delivered**; the idea that neutrinos live on a ring of their own is **[guess]**.

**Files:** [`r276_even_ring_for_neutrinos.py`](r276_even_ring_for_neutrinos.py) (7 s), results [r276](results/r276_even_ring_for_neutrinos.txt), figure ![E272](figures/r276_even_ring_for_neutrinos_overview.png)
