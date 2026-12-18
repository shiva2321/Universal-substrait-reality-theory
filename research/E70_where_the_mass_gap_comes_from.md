<a id="e70"></a>
## E70 — Where the medium's mass gap comes from, and what that means for real particles (2026-12-13)

*Standalone entry (new files only), to be merged into `LAB_NOTEBOOK.md` later. This entry follows E61/r66.*

**Question (Shivam):** "so let's research, brainstorm and explore more and test and evaluate and experiment more until we land on the specifics and solutions and reliable results." E61 left one open problem at the centre of the trapped-wave picture: the trapped energy behaves as mass only if the medium's waves have a gap (a lowest frequency). This entry asks what sets that gap, and whether the particles it produces look like ours.

**Method.** All calculations are in `r75`.
- **(A)** Waves confined across a hidden thickness d of the medium. A scalar field is confined between hard walls; a spin-½ (2-component Weyl/Dirac) field is confined by mass walls. The transverse spectra are found numerically, and the dispersion along the medium is checked.
- **(B)** Could the muon and the tau be overtones of the electron's trapped wave? The electromagnetic decay rate of such an excited state is compared with the measured μ → eγ limit.
- **(C)** Spin-½ modes bound to a pair of domain walls, with the mass M changing sign at each wall (Jackiw–Rebbi). The lightest mass and the next level are computed as a function of the wall separation L. The lattice uses a Wilson term to remove fermion doublers.
- **(D)** The spin carried by a trapped wave: a scalar wave on a ring with winding l is compared with a spinor wave.

**Added mathematics.**
1. Along the medium, H = σ_x k_x + K, where K = σ_y(−i∂_y) + σ_z M(y) is the transverse operator. Since σ_x anticommutes with K, E² = k_x² + λ_n² exactly for every eigenvalue λ_n of K. **A gap made by confinement is automatically a relativistic mass with the same c as light.** This is the Kaluza–Klein / waveguide mechanism.
2. Two walls at separation L each carry one zero mode (Jackiw–Rebbi). These modes have opposite chirality, and their overlap gives a Dirac mass of order M e^(−ML). The next states start at about M.
3. A single-valued scalar wave with winding l has J = lE/ω, i.e. spin lħ per quantum. A spinor picks up a factor −1 under a 2π rotation, so its j = l ± ½.

**Results (computed here, r75).**
- **(A) Scalar wave.** Gaps m_n d = 3.1338, 6.2675, 9.4011, … The continuum values are nπ; the 0.25 % shortfall is the grid. The tower ratios are 1.000 : 2.000 : 3.000 : 4.000 : 5.000.
- **(A) Spin-½ wave** (M_out d = 200). Gaps m_n d = 1.5621, 4.6862, 7.8101, 10.934; the bag limit is (n + ½)π. The tower ratios are 1 : 3.000 : 5.000 : 6.999. The dispersion along the medium matches √(k² + m²) to 3.5×10⁻⁷ at k d = 0, 0.5, 1, 3 and 10: **exactly relativistic, one light cone kept.**
- **(A) Applied to the electron.** If the electron's mass were this gap, the layer would be d = 6.1×10⁻¹³ m (spin-½) or 1.2×10⁻¹² m (scalar). Its first partner would then sit at 3.00 mₑ = 1.53 MeV. No such charged state exists: LEP pair production excludes excited electrons below 103 GeV (PDG; the number is from memory). **The electron cannot be the lowest mode of a trap the size of its own Compton length. A geometric gap must be at least about 100 GeV.**
- **(B) Generations as overtones: ruled out.** An excited trapped state whose dipole is about one muon Compton length (1.9×10⁻¹⁵ m) would radiate at 1.5×10²¹ s⁻¹, a lifetime of 6.5×10⁻²² s. The measured muon lifetime is 2.197×10⁻⁶ s, and BR(μ → eγ) < 3.1×10⁻¹³ (MEG II 2023; from memory) bounds that rate below 1.4×10⁻⁷ s⁻¹. **The overtone picture misses by 10²⁸.** Shrinking the dipole by a factor of 1000 still leaves 10²². The three generations need a conserved label that forbids the decay: a winding or topological number, or separate fields.
- **(C) Domain-wall pair.** The lightest mass is m/M = 1.4×10⁻¹, 1.8×10⁻², 2.3×10⁻³, 3.1×10⁻⁴, …, 3.0×10⁻¹¹ for ML = 2, 4, …, 24. The fit is m = 1.00 M exp(−1.010 ML); the 1 % excess in the slope is the lattice spacing. The next level stays at 1.001 M for every separation. **The electron/Planck ratio, 4.2×10⁻²³, needs ML = 51.** A hierarchy of 10²² comes from an O(50) geometric number, with no fine tuning, and the heavy partners sit at the wall scale M, out of reach. The light mode is a spinor and its dispersion is exactly relativistic (point 1 above).
- **(D) Spin.** Scalar ring modes give spin per quantum of 0.000, 1.001, 2.003 and 3.004 for l = 0 to 3 (grid error 0.1 %). **Spin ½ cannot come from a trapped scalar wave.** It is native to spinor waves, such as the Weyl modes of r41.

**The ledger, continued**
| Idea | Verdict | Why |
|---|---|---|
| The gap comes from confinement across a hidden thickness | **works, and keeps one light cone** | E² = k² + m² to 3.5×10⁻⁷ with light's c |
| …with the electron as the lowest mode | **ruled out** | partner at 3 mₑ = 1.5 MeV; excited electrons are excluded below about 100 GeV |
| Muon and tau as overtones of the electron's trapped wave | **ruled out** | radiative decay too fast by 10²⁸ (μ → eγ) |
| Light particles from waves bound to a pair of defects (domain walls) | **supported** | m = M e^(−1.01 ML); electron/Planck at ML ≈ 51; tower stays at M |
| Spin ½ from trapped waves | **only for spinor waves** | scalar ring modes give integer spin only (measured 0, 1, 2, 3) |

**Interpretation, in plain English.**
- **Where the "lowest note" comes from.** If the medium is a thin layer, or has a hidden direction, waves squeezed across it can no longer travel below a certain frequency. That frequency acts as a mass, and the squeezing keeps exactly the same speed limit as light. This is the trapped-wave picture with its trap identified.
- **But the electron can't simply be the lowest note of such a trap.** Every trap also plays higher notes: 3×, 5×, … the lowest for a spin-½ wave. Those copies would show up as heavier electrons at 1.5 MeV, and none exist up to about 100 GeV. For the same reason, the muon and tau can't be the electron's higher notes: an excited note would drop back to the electron and flash out light in about 10⁻²¹ s, while the muon lives about a million times a million times longer and has never been seen doing that.
- **What does work: a wave caught between two "folds" of the medium.** Where the medium's properties flip sign, a spin-½ wave is pinned to the fold with exactly zero mass. With two folds facing each other, the pinned waves touch only through their tails, so the particle gets a mass that falls off exponentially with the distance between the folds. A distance of about 51 natural units makes the electron 10²² times lighter than the Planck mass, while all the heavy copies stay at the fold scale, far out of reach. This gives the right kind of particle: spin ½, E = mc², one light cone, light, with no heavy partners nearby.
- **What this points to next.** (1) The three generations need a protected label, such as how many times something winds or which pair of folds a wave sits between, not overtones. (2) What makes the folds in the substrate, and what fixes their distance? (3) Charge: how the pinned wave couples to light.

**Status:** confinement gap is relativistic: **proved and computed here**. Electron as the lowest trap mode: **ruled out**. Generations as overtones: **ruled out**. Domain-wall hierarchy: **computed here** (prior art: Jackiw & Rebbi 1976; Rubakov & Shaposhnikov 1983; Kaplan 1992; Arkani-Hamed & Schmaltz 2000, split fermions). What forms the folds and fixes their separation, generations, charge: **open**.

**References** (from memory): **Jackiw & Rebbi**, PRD 13, 3398 (1976); **Rubakov & Shaposhnikov**, PLB 125, 136 (1983); **Kaplan**, PLB 288, 342 (1992); **Arkani-Hamed & Schmaltz**, PRD 61, 033005 (2000); **Berry & Mondragon**, Proc. R. Soc. A 412, 53 (1987) (neutrino billiards, mass-wall confinement); **Chodos et al.**, PRD 9, 3471 (1974) (MIT bag); **MEG II**, Eur. Phys. J. C 84, 216 (2024) (μ → eγ); **PDG** "Searches for excited leptons"; **Volovik**, *The Universe in a Helium Droplet* (2003).

**Files:** [`r75_where_the_mass_gap_comes_from.py`](r75_where_the_mass_gap_comes_from.py) (runs in about 10 s), results [r75](results/r75_where_the_mass_gap_comes_from.txt), figure ![E70](figures/r75_where_the_mass_gap_comes_from_overview.png)
