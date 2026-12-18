<a id="e322"></a>
## E322 — The Hubble tension: the medium has no lever that closes more than a third of it, and A's flow sector pushes the wrong way (2026-12-14)

*Standalone entry; block E320–E329 / r325–r334. Thread "Test the theory on known physics puzzles". Revisits E210 (texture waves as a thermal gas), E250–E255 (B's Λ ripple) and E60 (A's flow sector).*

**Question.** The CMB and the local distance ladder disagree on H0. Does the medium (A, B, texture waves) shift the CMB-inferred H0, by how much, and in which direction?

**Method (r327).** Three levers.
- **L1, extra radiation.** The medium's texture waves can be a gas up to 0.51 of the CMB temperature (E210/E271), i.e. ΔN_eff ≤ 0.30. CAMB 2.0.5, a Planck-like Fisher matrix (TT+TE+EE to ℓ = 2500, fsky 0.57, 7 parameters), and the shift of H0 along the N_eff degeneracy when ΔN_eff is added and all other parameters are refit; with and without a DESI-like BAO prior (Ω_m = 0.2975 ± 0.0086, or h·r_d = 101.54 ± 0.73 Mpc; DESI DR2 BAO alone).
- **L2, B's Λ ripple** (constant Λ₀ plus noise, E253–E255, coupling α ≲ 0.01–0.03): a zero-mean Ornstein–Uhlenbeck share of the energy budget (rate ½ in ln V, share 2α per era) added to the background; H0 refit so θ* stays fixed. Run with the early part (z > 50) clipped to Planck's early-dark-energy limit 0.0087 and unclipped.
- **L3, A's flow sector** (Einstein-aether, E60): Friedmann's constant is G_cos = G_N/(1 + 3c₂/2) (c₁₃ = 0 from GW170817; c₂ > 0 needed for a stable scalar mode). At fixed physical densities, angular scales and z_eq, H0 scales as √G_cos, so the sign is fixed.

**Status of the tension (typed; as retrieved 2026-12-14).** CMB (SPT-3G + Planck + ACT) 67.19 ± 0.38; DESI DR2 + CMB 68.17 ± 0.28; SH0ES (JWST Cepheids) 73.49 ± 0.93; CCHP TRGB 69.8 ± 1.7; a sound-horizon-free sample averages 69.37 ± 0.34. SH0ES minus CMB = 6.3 km/s/Mpc, 6.3σ (the paper quotes 6.4σ). Sources: arXiv:2601.00650, 2506.20707, 2503.14738.

**Results (computed here).**
- **L1.** The slope is dH0/dN_eff = +7.1 km/s/Mpc per unit (CMB only; range 6.5–7.6 across noise levels and ℓ_max), +6.1 with the Ω_m prior and +5.8 with h·r_d. It agrees with the published Planck 2018 shift (N_eff = 2.92 gave H0 = 66.4 against 67.4; about +8 per unit; from memory). For the largest allowed ΔN_eff = 0.30 this gives **+2.1 (CMB only) to +1.7 km/s/Mpc (with BAO), 27–34 % of the 6.3 gap**. Closing the gap with radiation alone needs ΔN_eff = 0.9, against the measured 2.99 ± 0.17 (so 0.30 itself is 2σ above the data). The Fisher errors are optimistic (σ(N_eff) = 0.14 against Planck's 0.3), but the slope is a ratio of covariances and is stable.
- **L2.** At α = 0.01 the CMB-inferred H0 gets a zero-mean random shift, rms 1.4 km/s/Mpc with the early limit applied (2.0 without), 5–95 % [−2.3, +2.5]; none of 800 histories reaches +6.3. At α = 0.03 (already disfavoured by E253's joint test) rms 3.6, and 4.6 % of histories reach +6.3. The ripple is not a mechanism for a high H0: it scatters it up and down, and the late part is already limited by the supernova + BAO shape test (E252–E255).
- **L3.** G_cos < G_N for stable c₂ > 0, so the CMB-inferred H0 goes **down**: −0.2 km/s/Mpc at c₂ = 0.0044 (the growth bound found in E324), −0.65 at 0.013, −2.8 at 0.06 (the deuterium bound found in E323), −4.3 at E60's crude 0.093. For c₂ < 0 the scalar aether mode is unstable (c_S² < 0). B is Lorentz invariant: G_cos = G_N exactly.
- The local distance ladder does not depend on any of the medium's parameters.

**Plain English.**
- The medium is ordinary ΛCDM at the times that set the CMB's H0. Two of its three levers are small and one points the wrong way.
- The best the medium can offer is extra radiation from the texture waves, if they exist at the top of their allowed size. That would close about a third of the gap, nothing in the theory asks for it, and the data already disfavour that much radiation.
- Version B's dark-energy ripple scatters H0 up or down by about a km/s/Mpc, which is the size of the smaller discrepancies between probes, but it is not a way to get +6.
- Version A's flow sector can only lower the CMB value (so it hurts), by a small amount once the growth data are used.
- So the Hubble tension neither supports nor kills either candidate. It adds one bound on A (c₂) and one limit on how bright the texture-wave background may be.

**Status:** CMB slopes **computed here** (CAMB, Fisher, idealised noise; BAO priors typed from the DESI paper); ripple **computed here** in a toy background (θ* fixed only, no full CMB fit); aether scaling an **argument** with a CMB damping-tail caveat (the real fit bounds G_cos/G_N at the 1–2 % level; not computed).

**Files:** [`r327_hubble_tension_levers.py`](r327_hubble_tension_levers.py) (10 s with cache, ~1 min cold; needs camb), results [r327](results/r327_hubble_tension_levers.txt), figure ![E322](figures/r327_hubble_tension_levers_overview.png)
