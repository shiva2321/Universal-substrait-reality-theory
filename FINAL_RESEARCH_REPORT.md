# Space as a Physical Medium? Complete Two-Month Investigation, Step-by-Step Formulations, Audits, Refutations, and GPU/Astrophysical Tests (`E0–E690`)

**Author:** Shivam Prajapati — Independent Researcher (BSc in Computer Science, University of Prince Edward Island, Canada)  
**Collaborating AI Tools:** Iterative derivation, coding, and adversarial auditing performed with Claude (Anthropic) and Gemini (Google) under the author's direction, critical review, and questioning  
**Archival PDF for Zenodo & ResearchGate:** [`WRITEUP/preprint/v3/Space_as_a_Medium_Complete_Monograph.pdf`](WRITEUP/preprint/v3/Space_as_a_Medium_Complete_Monograph.pdf) ([LaTeX source](WRITEUP/preprint/v3/Space_as_a_Medium_Complete_Monograph.tex), [upload guide](WRITEUP/preprint/v3/README_ZENODO_RESEARCHGATE.md))  
**Milestone:** Archived at `E690` (18 December 2026)  
**Status:** Public working archive & complete technical report (not peer-reviewed; negative and null results documented on equal footing with surviving mechanisms)

---

## Abstract

This monograph documents a two-month independent research project (`E0–E690`) built around a central guiding hypothesis: that **space is a physical medium whose fluid mechanics, thermodynamics, and General Relativity describe one unified behavior; that gravity is a byproduct of the medium's interactions; and that time is a relational language measuring change in one physical system against another**. As the investigation unfolded, every downstream test — across horizons, particle masses, dark matter, cosmic rays, quantum nonlocality, causal sets, and division algebras — branched out from testing those core claims. Starting from an early speculative framework (`USRT v1`), independent audits (`E0`, `E50`, `E340`) stripped away fitted number coincidences and circular steps, splitting the viable conceptual landscape into two sharply defined microstructures: **Candidate A** (a spatial substrate with a preferred rest frame) and **Candidate B** (a Lorentz-invariant causal set).

Across roughly 690 logged steps and 40 ruled-out mechanisms, crystal-lattice vacua, ordinary conserved-fluid gravity, superfluid-dent gravity, flow-based galaxy rotation curves, confined-energy leptons (the "Compton wall"), dynamical everpresent $\Lambda$, Sakharov induced gauge couplings, void-wall timescape clocks, Koide renormalization-group attractors, and ultra-high-energy cosmic-ray (UHECR) total photon silence all fail when confronted with mathematics or data. Candidate A stays unexcluded by Pierre Auger mixed-composition spectra and IceCube 12.6-year neutrino bounds only by accepting $10^{-23}\text{--}10^{-25}$ Lorentz fine-tuning costs. By contrast, our 3+1D GPU causal-set simulations (`E610–E680`) resolve prior flat-space scalar objections to Candidate B: massive retarded scalars obey $s^2 \propto m^{3.86\text{--}4.02}$, $\lambda\phi^3$ self-interactions grow smoothly as $t^{1.0\text{--}1.75}$, 2nd-order Dirac fermions preserve spin ($\le 1.4\times 10^{-3}$), continuum-convergent Weyl chirality holds without a fifth dimension ($\langle\sigma_z\rangle \to -0.968$, $s^2 \propto N^{-0.47}$ up to $N=12{,}288$), Maxwell $A^\mu$ waves propagate, local $\mathrm{SU}(2)$+Higgs gauge invariance holds to $3.74\times 10^{-16}$, curved Schwarzschild and de Sitter backgrounds preserve $m^4$ cancellation, and covariant Sorkin–Johnston quantum field theory achieves exact `0.00` spacelike microcausality and Fock Bell $S = 2\sqrt{2}$ with no preferred time slicing. Five foundational boundaries remain unresolved here as in fundamental physics at large: dynamical $3+1$ dimension selection over layered posets, wide-aperture $2\times$ causal-set light bending, three Standard Model fermion generations (where pure octonionic `Spin(8)` triality fails to assign uniform $\mathrm{U}(1)_Y$), Koide's $u^2=2$ mass ratio, and the empirical values of $1/\alpha \sim 52$ and $\Lambda$.

---

## 1. Origin, Human–AI Workflow, and Early Audits (`E0–E51, E336–E341`)

> **Plain-English Summary:** Everyone learns in school that "empty space" is an invisible, silent stage where planets, light, and atoms move, and that "time" flows on its own. This project began with a connected three-part intuition: **(1)** space is a real physical medium and the equations of fluid motion, thermodynamics, and General Relativity are three views of the same thing; **(2)** gravity is a byproduct of the medium's interactions and behavior; and **(3)** time is not a separate stuff, just a human and physical language comparing the change of one thing against another. Most intuitive "liquid space" pictures broke when tested seriously, and other topics (particles, dark matter, causal sets, quantum theory, cosmic rays) came in as we chased every consequence. Instead of hiding failures, this archive keeps the full record of what failed, what equals standard GR, and how 3+1D causal sets perform under stress tests.

### 1.1 Guiding Thesis, Author Role, and Adversarial Four-Step Workflow
I am an independent researcher with a BSc in Computer Science from the University of Prince Edward Island (Canada), not a career theoretical physicist. My role was formulating the core thesis above, originating hypotheses, challenging suspicious fits, learning the formal machinery step by step (ADM relativity, causal sets, bag models, UHECR transport, Clifford algebras), and deciding what to test or abandon next. Between October and December 2026, Claude (Anthropic) and Gemini (Google) acted as mathematical and coding collaborators under an explicit four-step loop:
1. **Formalize & Pre-Register:** Turn an idea into equations and an explicit falsifier (`PREREG.md` in `E600–E690`).
2. **Controls First:** Run textbook General Relativity, Standard Model, and null controls before any substrate model.
3. **Compare Against Real Measurements:** Check against CODATA 2022, PDG 2024, Planck 2018, DESI DR2, Pantheon+, Pierre Auger, IceCube 12.6-year, SPARC/RAR, MEG II, MICROSCOPE, and Eöt-Wash data.
4. **Report Honest Negatives:** Keep failed explorations on the record at equal prominence.

```mermaid
flowchart TD
    S["Initial Intuition: Space as a Fluid Medium (USRT v1)"] --> A["E0 & E50 Audits: Strip Bad Lattice & Mass Fits"]
    A --> F["Fluid, Crystal & Flow Gravity (E52-E60, E150, E370): Ruled Out"]
    A --> H["ADM GR & Random Horizon Thermo (E59, E60, E90, E410): Valid Dictionary / Duality"]
    H --> Split{"Microstructure Split (E80-E82)"}
    Split -->|"Rest-frame spatial grain"| CandA["Candidate A: Spatial Substrate"]
    Split -->|"Lorentz-invariant poset"| CandB["Candidate B: Causal Set"]
    CandA --> UHE["E141, E360, E581, E600, E630-E631: Multi-BG UHECR & Neutrinos"]
    CandB --> QFT3D["E180-E184, E610-E680: 3+1D GPU QFT, Weyl, SU(2), Curved, SJ QM"]
    F --> Wall["Mass, Compton Wall, GW 5D & Koide (E190-E295, E660, E690)"]
```

### 1.2 Independent Audits (`E0, E50, E336, E340`)
The early October 2026 treatise ([`RESEARCH_PREPRINT_USRT.md`](archive/usrt_legacy_docs/RESEARCH_PREPRINT_USRT.md)) claimed to derive $c$, gravity, quantum mechanics, and masses from a Planck-scale crystal lattice ("Planckions"). The [`E0`](audit/USRT_AUDIT_REPORT.md) audit invalidated all five flagship claims:
1. **Crystal anisotropy `[exact]`:** FCC/HCP solids have Zener ratio 2, giving 33% (FCC) and 17% (HCP) light-speed anisotropy vs. experimental limits near `10^-17`.
2. **Longitudinal photon mode `[exact]`:** The purported $4.23\times 10^{19}\,\mathrm{GeV}$ "gap" was the top of the dispersion zone; the longitudinal branch is gapless ($4.29\,\mathrm{eV}$ at $500\,\mathrm{nm}$).
3. **Circular speed of light `[exact]`:** No velocity emerges from $(\hbar, G)$ alone without inserting a spacing/clock ratio; the factor `7.2` (actually `28.8` after fixing a `2x` algebra error) had been fitted to match $c$.
4. **Particle-mass numerology `[computed]`:** Closed-form fits missed PDG measurements by $42\sigma$ ($m_e$), $452\sigma$ ($\delta=2/9$ Koide), and $5{,}523\sigma$ ($m_p/m_e = 6\pi^5 + \frac{3\pi}{2}\alpha$), while random targets matched similar forms $62\%$ of the time out of 3.2M formulas.
5. **Wrong gravitational range `[computed]`:** Gross–Pitaevskii cavitation gives screened Yukawa $e^{-\sqrt{2}r/\xi}/r$, not $1/r$.

![E0 Audit Overview](audit/figures/fig_audit_overview.png)

At [`E336`](research/THEORY_CURRENT.md), scanning $15.5\times 10^6$ closed-form expressions showed ~1,500 short formulas land within $10^{-3}$ of *any* target by chance. We adopted an information-theoretic numerology guard ($I = -\log_2 P_{\text{chance}}$, inspecting only $>10$ bits and claiming only $>25$ bits). At [`E340`](research/E340_referee_audit_of_the_whole_theory.md), an internal referee audit ranked weak points (`C1–C4`, `M1–M7`, `D1–D3`) and re-ran all 80 legacy scripts (`46` identical, `9` MC-equivalent, `21` long jobs deferred and later upgraded in `E600–E690`).

![E336 Numerology Guard](WRITEUP/preprint/v2/figs/f7_numerology.png)

---

## 2. Gravity, Fluid Failures, Horizons, Dark Matter, and Timescape (`E52–E68, E90, E150, E210–E211, E370–E412, E460–E462, E530`)

### 2.1 Step-by-Step ADM Dictionary and the Painlevé–Gullstrand River Model (`E60, E150`)
Starting from the Schwarzschild metric ($r_s = 2GM/c^2$) in Schwarzschild time $t_s$:
$$ds^2 = -\left(1 - \frac{r_s}{r}\right)c^2 dt_s^2 + \left(1 - \frac{r_s}{r}\right)^{-1} dr^2 + r^2 d\Omega^2.$$
Substitute Painlevé–Gullstrand raindrop clock time $c\,dT = c\,dt_s + \frac{\sqrt{r_s/r}}{1 - r_s/r}\,dr$; the singular $(1-r_s/r)^{-1}dr^2$ cancels identically to leave flat spatial slices ($h_{ij}=\delta_{ij}$), unit clock lapse ($N=1$), and inward radial river velocity $v(r) = c\sqrt{r_s/r}$:
$$ds^2 = -c^2 dT^2 + \left(dr + c\sqrt{\frac{r_s}{r}}\,dT\right)^2 + r^2 d\Omega^2 \quad \Longleftrightarrow \quad \left(\frac{dr}{dT}\right)_{\text{light}} = -v(r) \pm c.$$
This matches the exact Arnowitt–Deser–Misner (ADM) $3+1$ metric:
$$ds^2 = -N^2 c^2\,dT^2 + h_{ij}\,(dx^i + N^i\,dT)(dx^j + N^j\,dT),$$
giving a universal **dictionary**: shift $N^i \leftrightarrow$ *flow*, lapse $N \leftrightarrow$ *clock rate*, and spatial metric $h_{ij} \leftrightarrow$ *texture* carrying transverse gravitational waves (`E60`). Because this dictionary *is* GR rewritten, Solar System precession and light bending are built in — not evidence for a medium.

![Painleve-Gullstrand River Model](WRITEUP/preprint/v2/figs/f1_river.png)

Testing deviations from ADM GR revealed four sharp kills:
1. **Conserved-fluid no-go (`E55, E56`):** Within steady, barotropic ($dh = dP/\rho$), irrotational ($\mathbf{v}=\nabla\phi$), spherical flow, Bernoulli $\nabla(\frac{1}{2}v^2 + h(\rho)) = 0$ and continuity $\nabla\cdot(\rho\mathbf{v})=0$ bind lapse and flow to a single function, making it algebraically impossible to get both Newton's $1/r^2$ potential and transverse gravitational waves. In ADM GR, $N$ and $N^i$ are instantaneous constraints fixed by $(h_{ij}, \dot{h}_{ij}, T_{\mu\nu})$.
2. **Elastic space & flow bounds (`E60, E150, E324`):** Linearizing around ADM forces $\lambda=1$ ($c_{\text{GW}}=c$); shear bounds rule out elastic substrates (`E150`); observational tests restrict any extra fluid-like flow to $< 10^{-7}$ (`E60`); and $S_8$ structure growth bounds Candidate A's cosmological rest-frame flow parameter to $c_2 \lesssim 0.004$ (`E324`).
3. **Black-hole bounces (`E62–E68`):** Core bounces suffer inner Cauchy-horizon mass inflation on timescale $\sim 3\times 10^{-57}\,\mathrm{s}$ ($M_\odot$).
4. **Cosmic stirring & resonance gravity (`E210, E211`):** Astrophysical events hold only ~12% of CMB energy (`E210`), and pulsating-body "resonance gravity" gets sign and range wrong while radiating away the Sun's mass in ~15 years (`E211`).

### 2.2 Horizon Thermodynamics and Fluid–Gravity Duality (`E52, E57, E59, E90, E410`)
- Under Jacobson's $\delta Q = T\,dS$ (`E52, E59, E90`), cubic lattices fail horizon area isotropy by **27%**, whereas Poisson/hyperuniform Voronoi substrates whose springs obey $k_{ij} \propto A_{ij}/d_{ij}$ and masses follow cell volume cancel $k^4$ Rayleigh scattering, achieve **`< 0.5%`** area anisotropy, recover Unruh temperatures to `0.985–0.992`, and clear Crab PeV photon dispersion limits up to $a \lesssim 43\,\ell_P$ (`E59`, withdrawing `E57`'s premature kill).
- Membrane and fluid–gravity dualities (`E410–E412`) hold exactly at horizons as wave-sector identities with KSS viscosity-to-entropy ratio $\eta/s = 1/(4\pi)$, requiring strong coupling ($\kappa T\tau/\hbar \approx 0.40$) rather than a dilute classical medium.

![Horizon Area Isotropy](WRITEUP/preprint/v2/figs/f2_isotropy.png)

### 2.3 Dark Matter, Rotation Curves, $a_0$, and Timescape Tests (`E370, E390–E400, E460–E462, E530`)
1. **Medium flow & SPARC (`E370`):** Simple medium flows miss SPARC's Radial Acceleration Relation (RAR), DF2, and Bullet Cluster lensing offsets.
2. **Superfluid DM (`E390–E392`) & $a_0$ (`E400, E530`):** Superfluid phonons fit 2,696 SPARC RAR points at `0.133 dex` scatter (matching MOND `0.133 dex`), **but** require an extra hidden sector ($m = 2.1\text{--}7.5\,\mathrm{eV}$, cold coherent `< 33 m/s`, self-interaction $0.3\text{--}3\,\mathrm{cm^2/g}$ in tension with clusters) rather than emerging from Candidate A or B. Horizon rules (`E400, E530`) give $cH_0$, $2\pi cH_0$, or $cH_0/6$ — never $a_0 = cH_0/(2\pi)$ without typing in a free factor — and CMB baryon-only peak-3/peak-2 ratio sits at `0.51` vs. observed `0.98` (CAMB).
3. **Timescape void clocks & drifting constants (`E460–E462`):** Published Smale–Wiltshire timescape (`fv0=0.67`) worsens Pantheon+ by $\Delta\chi^2 = +6.4$ relative to $\Lambda$CDM (`1209.7`), needs a 25% wall-void clock gap vs. real $\sim 6\times 10^{-5}$ potentials, and requires a $100\,\mathrm{Mpc}/h$ void $\delta = -0.54$ ($8\sigma$ in CAMB). Entropy-coupled grain growth fails Pantheon++DESI ($\Delta\chi^2 = +54$ to $+940$), and equivalence-principle tests bound $|\kappa_\alpha| < 2.7\times 10^{-12}$ (MICROSCOPE).

![Medium & Dark Matter Exclusions](WRITEUP/preprint/v2/figs/f5_exclusion.png)

---

## 3. Microstructure Split, Newton's $G$, Time, Vacuum EOS, and 4D Selection (`E80–E82, E160–E184, E230–E255, E300–E306, E450–E500`)

- **Candidate A (Spatial grain substrate with rest frame):** Scale $a \sim 3\,\ell_P$; matching $E = mc^2$ across fields costs $10^{-23}$ speed tuning (`E80`), $10^{-16}\text{--}10^{-22}$ radiative fine-tuning (`E160`), and spin-frame coupling $\epsilon < 2.4\times 10^{-25}$ (`E316`).
- **Candidate B (Spacetime Poisson causal set):** Statistical Lorentz invariance eliminates any preferred frame ($p = 0.61$, `E80`). Early local smeared operators (`E82`) caused exponential wave heating; switching to Johnston's retarded Green propagators (`E180–E184`) cured flat 1+1D ($s^2/t \approx 0.26\,m^3$) and 3+1D massless scalars, motivating Section 7.
- **Newton's $G$ from grain counting (`E450–E453`):** All counting rules simply trade $G$ for grain spacing $a = 0.6\text{--}6\,\ell_P$; 2-loop QCD weakness ($1/\alpha_G = 53.02 \pm 1.1$) shows only chance-level numerical fits ($17\pi = 53.4$).
- **Relational time (`E230–E235`), FPUT arrow (`E471`), & BH Page curve (`E472, E476`):** Relational clocks match ephemerides (`2–8e-9`), Wheeler–DeWitt (`4e-16`), and Tolman thermal time ($\beta=0.016\pm 0.012$). An ordered one-mode FPUT start ($10^{-18}$ of max entropy) yields frictionless chaos relaxation $\tau \propto \epsilon^{-1.3}$ (`E471`). GW memory falls $10^{75}\times$ short of $S_{\text{BH}}$ (`E472`), while 1 of 5 causal horizon boundary-link metrics reaches $\alpha = 0.57$ in 4D (`E476`).
- **Vacuum EOS $P=-\rho$ & everpresent $\Lambda$ failure (`E200, E250–E306, E500`):** Under grain creation ($E=\epsilon N, V=\ell N$), $P = -dE/dV = -\rho$ identically (`E500`), whereas fixed-$N$ Morse stretching gives $-0.007\rho$. However, Candidate B's dynamic everpresent $\Lambda \sim 1/\sqrt{V}$ (`E300`: $1/\sqrt{V}=3.95\times 10^{-122}$ on the real past light cone) keeps fixed era fractions (`0.93–0.99`, `E302`) and fails Pantheon+ + DESI DR2 by $\Delta\chi^2 \approx 800\text{--}1000$ across $6\times 10^7$ histories (`E252`).
- **4D dimensional selection no-go (`E470, E475, E491`):** Percolation and local causal growth collapse to chains or layers, and parallel-tempering Benincasa–Dowker action $S_4 + \mu N_0$ up to $N=256$ favors height-2 layered posets ($E/N = 14.1$ vs. 4D Minkowski $30.4$, `E475`), leaving $3+1$ dimensions a typed-in input.

---

## 4. Mass, Spin-1/2 Defects, the Compton Wall, Domain Walls, Koide, and Neutrinos (`E190–E295, E420–E438, E510–E520, E560, E660`)

### 4.1 Hadrons Fit Vacuum Bags; Leptons Hit the Compton Wall (`E190–E271`)
Minimizing relativistic confined wave energy $E(V) = C_{\text{wave}}V^{-1/3} + B V$ under vacuum tension ($\rho+P=0$) yields $M c^2 = E_{\text{wave}} + BV = 4BV$ with exact gravitational-to-inertial mass equality in Tolman's $\int(\rho+3P)\,dV$ (`E190–E193`), matching the 1974 MIT bag model for hadrons ($B^{1/4} \sim 125\text{--}145\,\mathrm{MeV}$) while twisted flux tubes match QCD meson Regge trajectories ($\sigma \approx 0.184\,\mathrm{GeV}^2$, `E243`).

For elementary leptons, Heisenberg uncertainty $p \gtrsim \kappa\hbar/R$ enforces the **Compton Wall Theorem (`E271`)**:
$$M c^2 \ge \frac{\kappa \hbar c}{R} \quad (\kappa \sim 0.5\text{--}4).$$
Collider size limits $R_e \lesssim 10^{-19}\,\mathrm{m}$ force any localized energy mass above $2.7\times 10^6\,m_e$, ruling out pressure bags (`E191`), classical knots/Hopfions (`E220`), closed string loops (`E245`), grain clouds (`E267`), and classical holes (`E430`).

### 4.2 Spin-1/2 Defects, Kitaev Chains, Domain Walls, & Goldberger–Wise Hierarchy (`E420–E438, E510–E520, E560, E660`)
- **Defects & quasi-holes:** `SO(3)` $4\pi$ loops (`300/300`), hedgehogs ($J=L+\tau/2$), and 2D $\mathbb{Z}_2$ Delaunay toric-code braids ($e \times m$ in `2000/2000`, `E427`) recover spin-1/2 statistics, and a shared 3D Delaunay mesh equates photon/fermion light cones (`0.983` at $N=1000$, `E422, E490`). Yet Kitaev/Mathieu/cubic-sound fits (`E431–E438, E510`) fail to predict lepton mass ratios (`17:9` misses by $3.5\sigma$, quarks fail $P=0.39$).
- **Protected domain walls (`E290, E520, E560`) & Warped 5D Stabilization (`E660`):** Jackiw–Rebbi domain-wall zero modes bypass `E271` ($m = M_0 e^{-M_0 d}$), giving right-handed weak suppression $\epsilon_R = K(m/M)^2$ on random 3D $\times$ 26 layers ($M > 30\,\mathrm{GeV}\text{--}3\,\mathrm{TeV}$, though $K$ is non-universal and speed mismatches `0.33–0.69`, `E560`). In **`E660`**, **Goldberger–Wise warped 5D stabilization** with purely order-1 inputs — $v_0/v_1 = 3.0$, $m_\Phi/k = 0.338$ ($\epsilon=0.0286$) — fixes $kd = \epsilon^{-1}\ln(v_0/v_1) = 38.44$, deriving $v_{\text{EW}}/M_P = 2\times 10^{-17}$ ($m_{\text{rad}} = 46.0\,\mathrm{GeV}$, tau leak $2.1\times 10^{-3} \ll 0.17$), and bulk localization $c_L = 0.831$ gives **$y_e = 2.94\times 10^{-6} \implies m_e = 10^{-23} M_P$**.

![E660 Koide & Goldberger-Wise Results](experiments/E660_koide_rg_casimir_wall/r665_koide_and_casimir_wall.png)

### 4.3 Koide ($u^2 = 2$) & the Neutrino Fold Ring (`E260–E288, E473, E660`)
Charged-lepton Koide ratio $Q = \frac{1}{3} + \frac{u^2}{6} = \frac{2}{3}$ holds to $1.5\times 10^{-5}$ at pole masses (`E260`), ten algebraic faces reduce to one (`E280`), Sumino's 1-loop family-boson cancellation requires $\alpha_F = 4\alpha$ (fixing $1.5\alpha$ in a legacy script, `E284`) plus an unexplained protected vacuum surface (`E286–E287`), and **`E660`** proved across 400 random hierarchical UV starts that **$Q = 2/3$ is NOT an RG attractor** ($\mathrm{std}(Q): 0.1921 \to 0.1920$; UV $Q=0.666664 \to 0.641981$; cubic $\mathbb{Z}_3$ flows go to `0.34–0.40` or `1.0`). An even neutrino fold ring (`E173, E272, E473`) survives only in Normal Ordering $p=2$ ($\sum m_\nu = 0.0772\,\mathrm{eV}$, $m_\beta = 14.4\,\mathrm{meV}$), in mild tension with DESI DR2 + CMB $<0.052\text{--}0.092\,\mathrm{eV}$; neutrino Koide $Q=2/3$ is impossible (`E590`).

| Koide Distribution vs. Quarks & Random Triples (`E260, E283`) | Neutrino Even Fold-Ring Prediction vs. JUNO/DESI/KATRIN (`E473`) |
|---|---|
| ![Koide Comparison](WRITEUP/preprint/v2/figs/f3_koide.png) | ![Neutrino Fold Ring](WRITEUP/preprint/v2/figs/f6_neutrinos.png) |

---

## 5. Chemistry, Six Anomalies, Video & Vedic Audits, and the Summary Board (`E310–E326, E350–E354, E540–E590`)

- **Chemistry & atomic bounds (`E310–E319`):** Noble-gas cliffs (`Z=2,10,18,36,54`) require exact `g=2` exclusion (VIP-2 `< 4e-29`); `m_e` cannot track dynamical dark energy (`|1+w| < 8.5e-7`, `E314`); Heckel spin-frame torsion limits impose $\epsilon < 2.4\times 10^{-25}$ on Candidate A (`E316`).
- **Six famous puzzles (`E320–E326`):** The medium is silent on proton radius (`1.8 sigma`), muon $g-2$ (`0.6 sigma` WP25), primordial $^7\mathrm{Li}$ (`+4 sigma`), $S_8$ (`-2.9%` lensing), and neutron lifetime (`879.5 s`), can raise $H_0$ by at most `+1.7..2.1 km/s/Mpc` (`27–34%` of gap at `2 sigma` $\Delta N_{\text{eff}}=0.30$), and Candidate A's flow parameter ($c_2 \lesssim 0.004$) actually worsens both $H_0$ and $S_8$ (`E324`).
- **625-video pass (`E350–E354`) & Hindu texts as *rupak* (`E540, E570`):** Filtered out pop-science claims while saving IXPE magnetar, BEC superradiance, and optical-clock test leads. Auditing 86 Hindu philosophical passages found poetic analogies for non-spatial substrates and relational time, while refuting literal numbers (*kalpa* $4.4\sigma$, cosmic quarters $9\sigma$, *Bhagavata* $39$ orders off Planck, atom-universe $3\times 10^{83}$ over holographic limits).
- **`E550` Board, `E580` Predictions, & `E590` Brainstorm:** Killed the `ln(M_Pl/m_e)=51.5` vs `1/alpha_G=53.0` near-miss (`32%` chance); found zero un-tuned forced predictions (`E580`); and refuted Vedic grow-relax 4D growth, Maxwell $z=6$ collapse, $a_0(z) = cH(z)/(2\pi)$ against high-$z$ BTFR, and an $85\,\mu\mathrm{m}$ fifth force (already ruled out by Eöt-Wash `< 38.6 um`, `E590`).

![E550 Synthesis Board](experiments/E550_synthesis_board/board_fig1.png)

---

## 6. Candidate A Under Multi-Background UHECR & IceCube Data (`E581, E600, E630–E631`)

Under subluminal quartic dispersion $E_i(p) = \sqrt{m_i^2 + p^2 + (\kappa_i \eta_\gamma / E_P^2) p^4}$ ($\eta_\gamma = -0.67$, $\kappa_\gamma = 1$, $\kappa_p = \kappa_\pi = \kappa \in [0, 0.3]$, additive nucleons $\delta_A = \delta_N/A^2$):
- **`E600` (Pure protons, `CMB + Dominguez/FRV EBL + Protheroe–Biermann URB + Bethe–Heitler + 168x168 cascade`, $z=2\to 0$):** Refutes `E581`'s `1e-10` photon silence — EBL photo-pion preserves photon brightness `B_full(>10 EeV) = 13.0–20.1` (`m=0`) and `73.7–107` (`m=3`), while integrated pure-proton photon fractions stay below Auger's `1.6%` bound (`6.4e-4..3.5e-3`) and erase the GZK cutoff (`S_GZK(60)=3.0–7.4`).
- **`E630–E631` (8-group nuclear disintegration chain + IceCube 12.6-yr neutrinos):** Exact 60-digit `mpmath` checks (`Control 1`) proved additive nucleons cancel the LIV term in Giant Dipole Resonance photodisintegration (`rel_shift <= 4.2e-17`). *(Transparency note: `E630` initially failed GR Control 4 with `gamma_HE=+1.0`; `E631` pre-registered Auger's hard combined-fit slope `gamma_HE=-1.0`.)* On Auger rigidity-limited mixed composition (`S1`), Candidate A tracks GR (`S(60)=0.881..0.885` vs Auger `0.611`), staying **unexcluded** at heavy Lorentz fine-tuning (`10^-23..10^-25`). High-rigidity proton mixes (`S2`, `>= 20% H`) overshoot Auger `S(100) = 0.70–1.17` vs `0.209` while suppressing `1 EeV` neutrinos `17–55x` below GR (`E631/r636_output.txt`).

| E600 Pure-Proton Multi-Background Transport | E631 Auger Mixed-Composition & IceCube Neutrinos |
|---|---|
| ![E600 UHECR Transport](experiments/E600_uhecr_multibg/r605_uhecr_transport.png) | ![E631 Auger & Neutrinos](experiments/E631_auger_matched_neutrinos/r636_auger_matched_neutrinos.png) |

---

## 7. Candidate B on 3+1D Causal Sets: GPU QFT, Chirality, Gravity, and Covariant QM (`E610–E680`)

Using Johnston's retarded Green propagator $K_0 = \frac{1}{\rho} G_0 = \frac{1}{2\pi\sqrt{\rho}} L_0$ and massive inverse $K_m = K_0(I + m^2 K_0)^{-1}$ on PyTorch CUDA (RTX 3060, 8–20 Poisson seeds per configuration):

| Experiment | Regime & Fields Tested | Measured Outcome |
|---|---|---|
| [`E610`](experiments/E610_causal_set_3plus1d/E610_causal_set_3plus1d.md) | 3+1D Massive scalar + $\lambda\phi^3$ + swerve | **Resolves `E340 M2`:** `s^2 ~ m^{4.02}` (no `m^2` blow-up); `lambda phi^3` grows smoothly as `t^{0.99..1.75}` (no `E82` exponential heating); `N_s > 0` adds `O(s_max)` UV lag; no positive swerve at `T=6`. |
| [`E620`](experiments/E620_spin1_spin_half/E620_spin1_spin_half.md) | 3+1D Spin-1/2 Dirac & Spin-1 EM | **2nd-order Dirac `K_N` passes** (`m=0` `1.82e-14`, `<Sigma_z>` preserved to `<=1.4e-3`, `v_f=v_ref`, `m^{4.02}`); **1st-order `delta'(s^2)` fails** (`s^2=1.26` at `m=0.10`, `m^{2.01}`). Spin-1 `A^mu` works (`s^2=0.236, v=0.973c`), while `(E,B)` amplifies jitter (`s^2=0.54`). |
| [`E640`](experiments/E640_sj_quantum_mechanics/E640_sj_quantum_mechanics.md) | Sorkin–Johnston covariant QFT (1+1D & 3+1D) | **Overturns `E203` frame objection:** `max|Delta_sp|=0.00e+00` microcausality (vs `5.00e-02` acausal control), exact CCR (`ccr_err ~ 3e-15`), `[qA,qB]=0.00e+00` foliation independence, Fock Bell `2.828427` with zero preferred frame. *(Caveat: single-mode vac `E_N=0`, `N=1000` 3+1D SSEE volume-like `alpha=1.02`.)* |
| [`E650`](experiments/E650_weyl_and_octonions/E650_weyl_and_octonions.md) & [`E680`](experiments/E680_highN_and_higgs_su2/E680_highN_and_higgs_su2.md) | 3+1D Weyl chirality, `N=2048..12288` scaling, Higgs & `SU(2)` | Bare 1st-order Weyl fails (`<sigma_z>=+0.313, s^2=4.96`), while smoothed 2nd-order Weyl converges cleanly (`<sigma_z>=-0.833 -> -0.957` at shrinking `L_p`, `-0.968` fixed; `s^2 ~ N^-0.47`). `EM_A` (`N^-0.24`) and `EM_EB` (`N^-0.27`) drop monotonically. `SU(2)` invariance holds to `3.74e-16` with Higgs `m=yv` preserving `m^{3.93}`. |
| [`E670`](experiments/E670_curved_spacetime_causal_set/E670_curved_spacetime_causal_set.md) | Curved Schwarzschild & de Sitter (`N=5120`) | **Curvature keeps `m^4` (`p = 3.86` Flat / `3.88` Schw / `3.91` dS)**; Shapiro coordinate speed scales (`0.648 -> 0.871 -> 1.119`); **partial negative:** narrow-box (`Lx=4.8`) bending hits `3.7 sigma` (`-0.096+-0.026`), ~20% of GR's `2x` (`-0.482`) due to spherical $L_0$ diffraction. |

| `E610` 3+1D Massive Scalar & `lambda phi^3` | `E620` 3+1D Spin-1 EM & Spin-1/2 Dirac |
|---|---|
| ![E610 Massive Scalar](experiments/E610_causal_set_3plus1d/r616_clean_scaling.png) | ![E620 Spin-1 & Dirac](experiments/E620_spin1_spin_half/r625_spin1_spin_half.png) |

| `E640` Covariant Sorkin–Johnston QFT & Bell | `E680` Continuum Weyl/EM Scaling & `SU(2)`+Higgs |
|---|---|
| ![E640 Sorkin-Johnston QFT](experiments/E640_sj_quantum_mechanics/r645_sj_bell_microcausality.png) | ![E680 High-N & Higgs SU(2)](experiments/E680_highN_and_higgs_su2/r685_highN_and_higgs_su2.png) |

![E670 Curved Spacetime Causal Sets](experiments/E670_curved_spacetime_causal_set/r675_curved_spacetime_causal_set.png)

---

## 8. Forces, Division Algebras ($\mathbb{C}\otimes\mathbb{O}$), and `Spin(8)` Triality (`E330–E337, E650, E690`)

- **Gauge couplings & flux channels (`E330–E337, E650`):** Two-loop SM running to $M_P$ gives `(33.05, 49.15, 52.90)` in GUT $5/3$ normalization, or `(55.08, 49.15, 52.90)` in raw hypercharge $Y$ (`E650`, within ~10% of `52`), while Sakharov induced couplings fail (`E332`). Integer-flux Monte Carlo gives Coulomb attraction and like-charge repulsion (`K * <n^2> = 0.667`, `E333`), leaving $\alpha$ fixed by two constants.
- **One generation from $\mathbb{C}\otimes\mathbb{O}$ (`E650 Part B`):** Explicit $8\times 8$ octonion left-multiplication matrices satisfy `Cl(7)` to `0.00e+00`, span rank-64 $\mathbb{C}\ell(6)$, and produce a Witt ladder whose 8-dimensional minimal left ideal reproduces **exact electric charges `[0, 1/3, 1/3, 1/3, 2/3, 2/3, 2/3, 1]`** and rank-8 `SU(3)_c` (`0.00e+00` error).
- **Three-generation `Spin(8)` triality obstruction (`E690`):** Solving $C(uv) = A(u)v + uB(v)$ across $\mathfrak{so}(8)^3$ yields `dim 28`, $\mathfrak{g}_2$ (`dim 14`), and `SU(3)_c` (`dim 8`, `2.27e-16` accuracy) acting identically on $(\Psi_+, \Psi_-, V)$, **but the 2D centralizer of `SU(3)_c` inside $\mathfrak{so}(8)$ assigns `(+-1/2, +-1/6)` to $(\Psi_+, \Psi_-)$ vs `(0, +-1/3)` to $V$**. Pure octonionic $\mathfrak{so}(8)$ triality cannot give three identical SM generations without external $\mathbb{C}\otimes\mathbb{H}$ electroweak embedding.

![E650 Weyl & Octonion Charges](experiments/E650_weyl_and_octonions/r655_weyl_and_octonions.png)

---

## 9. Plain-English Questions & Honest Answers

1. **Is space literally a fluid like water or a superfluid?** No. Ordinary fluid equations break both Newton's $1/r^2$ force law and gravitational waves (`E55, E56`), and medium flow rules miss galaxy rotation curves (`E370`). Translating GR into medium words ("flow + clock + texture") works only because that *is* the ADM coordinate split (`E60`).
2. **If we put the medium idea aside, what actually describes reality according to physics today?** Two distinct theories describe everything measured so far: **General Relativity** (4D curved spacetime geometry $g_{\mu\nu}$) for gravity and cosmos, and **Quantum Field Theory / the Standard Model** ($\mathrm{SU}(3)_c \times \mathrm{SU}(2)_L \times \mathrm{U}(1)_Y$) for particles and forces, patched with empirical dark matter and $\Lambda$. Physics does not yet have a confirmed theory unifying the two; active candidates include causal set theory, loop quantum gravity, string theory, and asymptotic safety.
3. **Between Candidate A and Candidate B, which looks stronger?** **Candidate B (3+1D causal sets)** pulled far ahead in `E600–E680`: it avoids $10^{-23}\text{--}10^{-25}$ Lorentz fine-tuning and passes 3+1D GPU tests across scalars, Dirac, Weyl, EM, `SU(2)`+Higgs, curved $m^4$, and covariant Bell tests.
4. **Did we solve Koide ($u^2=2$) or electron mass ($10^{-23} M_P$)?** Warped 5D Goldberger–Wise stabilization derives $v/M_P = 2\times 10^{-17}$ and $m_e = 10^{-23} M_P$ from order-1 bulk inputs (`E660`), whereas Koide $u^2=2$ stays unexplained and is **not** an RG attractor.
5. **Do Hindu philosophical texts or YouTube science videos give new testable medium predictions?** No numerical ones (`E350–E354, E540, E570`). Metaphors align philosophically with unity and relational time, while literal number matches fail by $4\text{--}83$ orders of magnitude.
6. **Why stop at `E690`?** Everything testable with my background and workstation has been checked cleanly. Moving into non-perturbative 4D causal-set phase transitions (`E475`), covariant single-outcome quantum collapse, or 3-generation $\mathbb{C}\otimes\mathbb{H}\otimes\mathbb{O}$ physics is a natural handoff point (`E700+`) for specialists or future contributors.

---

## 10. Summary Ledger & Open Frontiers (`E700+`)

```mermaid
flowchart LR
    K["Ruled Out (~40 Mechanisms)"] --> K1["Crystal & Undragged Substrates (E0, E52, E58)"]
    K --> K2["Conserved Fluid / Dent Gravity / SPARC Flow (E0, E55-E56, E370)"]
    K --> K3["Bags, Knots, String Loops, Holes as Leptons (E191, E220, E245, E271, E430)"]
    K --> K4["Dynamic Everpresent Lambda & Void Timescape (E250-E306, E460)"]
    K --> K5["Koide RG Attractor & Sakharov Couplings (E332, E660)"]
    K --> K6["E581 Photon Silence & Spin(8)-only 3-Gen U(1)_Y (E600, E690)"]
```

- **Remaining Open Frontiers (`E700+`):** (1) Wide-aperture GR `2x` light bending on 3+1D causal sets (`E670`); (2) Dynamical 4D selection over Kleitman–Rothschild / 2-layer posets (`E475`); (3) Larger-$N$ 3+1D SSEE area law (`E640`) and covariant measurement collapse; (4) External $\mathbb{C}\otimes\mathbb{H}$ 3-generation embedding without mirrors (`E690`); (5) Origin of Koide $u^2=2$, raw $1/\alpha \sim 52$, $\Lambda$, and dark matter.

---

## 11. References

1. T. Jacobson, *Thermodynamics of spacetime: the Einstein equation of state*, Phys. Rev. Lett. **75**, 1260 (1995), `arXiv:gr-qc/9504004`.
2. C. Barceló, S. Liberati, M. Visser, *Analogue gravity*, Living Rev. Relativ. **14**, 3 (2011), `arXiv:gr-qc/0505065`.
3. G. E. Volovik, *The Universe in a Helium Droplet*, Oxford Univ. Press (2003).
4. R. Arnowitt, S. Deser, C. W. Misner, *The dynamics of general relativity*, Gen. Relativ. Gravit. **40**, 1997 (2008), `arXiv:gr-qc/0405109`.
5. A. J. S. Hamilton, J. P. Lisle, *The river model of black holes*, Am. J. Phys. **76**, 519 (2008), `arXiv:gr-qc/0411060`.
6. L. Bombelli, J. Lee, D. Meyer, R. D. Sorkin, *Space-time as a causal set*, Phys. Rev. Lett. **59**, 521 (1987); D. Kleitman, B. Rothschild, Trans. Am. Math. Soc. **205**, 205 (1975).
7. S. Johnston, *Feynman propagator for a free scalar field on a causal set*, Phys. Rev. Lett. **103**, 180401 (2009), `arXiv:0909.0944`.
8. R. D. Sorkin, *Expressing entropy globally in terms of (4D) field-correlations*, J. Phys. Conf. Ser. **484**, 012004 (2014), `arXiv:1205.2953`.
9. D. Benincasa, F. Dowker, *The scalar curvature of a causal set*, Phys. Rev. Lett. **104**, 181301 (2010), `arXiv:1001.2725`.
10. M. Ahmed, S. Dodelson, P. B. Greene, R. Sorkin, *Everpresent Lambda*, Phys. Rev. D **69**, 103523 (2004), `arXiv:astro-ph/0209274`.
11. P. R. Smale, D. L. Wiltshire, *Supernova tests of the timescape cosmology*, MNRAS **413**, 367 (2011), `arXiv:1009.5855`.
12. Pierre Auger Collaboration, Phys. Rev. D **102**, 062005 (2020), `arXiv:2008.06486`; PRL **125**, 121106 (2020), `arXiv:2008.06488`; JCAP **01**, 023 (2022), `arXiv:2112.06773`; `arXiv:2209.05926`; JCAP **05**, 024 (2023), `arXiv:2211.02857`.
13. IceCube Collaboration, *A search for extremely-high-energy neutrinos and first constraints on the UHECR proton fraction*, `arXiv:2502.01963` (2025).
14. DESI Collaboration, *DESI DR2 results II: BAO & cosmological constraints*, `arXiv:2503.14738` (2025); JUNO Collaboration, `arXiv:2609.37895` (2026); MEG II Collaboration, `arXiv:2504.15711` (2025).
15. L. Randall, R. Sundrum, Phys. Rev. Lett. **83**, 3370 (1999); W. D. Goldberger, M. B. Wise, Phys. Rev. Lett. **83**, 4922 (1999).
16. Y. Koide, Phys. Rev. D **28**, 252 (1983); Y. Sumino, Phys. Lett. B **671**, 477 (2009), `arXiv:0812.2103`.
17. C. Furey, JHEP **10**, 046 (2014), `arXiv:1405.4601`; N. Furey, M. J. Hughes, Phys. Lett. B (2025).
18. A. Chodos et al., Phys. Rev. D **9**, 3471 (1974); J. L. Puget, F. W. Stecker, J. H. Bredekamp, ApJ **205**, 638 (1976); F. W. Stecker, M. H. Salamon, ApJ **512**, 521 (1999).
