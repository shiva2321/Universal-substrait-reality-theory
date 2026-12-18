# Space as a Physical Medium? Complete End-to-End Two-Month Investigation, Step-by-Step Formulations, Audits, Refutations, Full-Size Charts, and GPU/Astrophysical Tests (*USRT v1* through `E690`)

**Author:** Shivam Prajapati — Independent Researcher (BSc in Computer Science, University of Prince Edward Island, Canada)  
**Collaborating AI Tools:** Iterative derivation, coding, and adversarial auditing performed with Claude (Anthropic) and Gemini (Google) under the author's direction, critical scrutiny, and questioning  
**Archival PDF for Zenodo & ResearchGate:** [`WRITEUP/preprint/v3/Space_as_a_Medium_Complete_Monograph.pdf`](WRITEUP/preprint/v3/Space_as_a_Medium_Complete_Monograph.pdf) ([LaTeX source](WRITEUP/preprint/v3/Space_as_a_Medium_Complete_Monograph.tex), [upload guide](WRITEUP/preprint/v3/README_ZENODO_RESEARCHGATE.md))  
**Milestone:** Archived at `E690` (18 December 2026)  
**Status:** Complete working archive & public technical report (not peer-reviewed; every dead end and refutation documented on equal footing with surviving mechanisms)

---

## Abstract

This report documents a complete two-month independent research project (*USRT v1* through audited entries `E0–E690`) built around a three-part guiding hypothesis: **that space is a physical medium whose fluid mechanics, thermodynamics, and General Relativity describe one unified behavior; that gravity is an emergent byproduct of the medium's interactions; and that time is a relational language comparing physical change in one system against another**. As the investigation unfolded, every downstream subject — crystal elasticity, superfluid cavitation, black-hole whirlpools, galaxy rotation curves, vacuum pressure bags, topological knots, quantum nonlocality, causal sets, ultra-high-energy cosmic rays, chemistry limits, Hindu cosmological *rupak*, and octonionic algebras — grew directly out of testing what those core principles force or contradict.

Starting from an initial speculative proposal (`USRT v1`), independent audits (`E0`, `E50`, `E340`) dismantled circular constants and fitted numerology, and a five-stage simulation suite of fluid cosmology (`E45–E49`) exposed mathematical obstructions before the viable hypothesis space split at `E80` into **Candidate A** (a spatial substrate with a preferred rest frame) and **Candidate B** (a Lorentz-invariant 3+1D causal set). Across ~690 logged steps and >40 explicit refutations, conserved-fluid gravity, superfluid cavitation, undragged rivers, elastic solids, fast black-hole bounces, cosmic stirring, resonance gravity, pure-flow galaxy curves, confined-energy leptons (the Compton wall), Hopfion knots, closed electron strings, dynamical everpresent $\Lambda$, $q$-theory $P=0$ vacua, timescape void clocks, Sakharov induced couplings, Kitaev/Arnold/sound mass ladders, Koide renormalization-group attractors, and UHECR total photon silence all fail cleanly against exact algebra or empirical data.

Candidate A remains unexcluded by Pierre Auger mixed-composition data and IceCube 12.6-year neutrino bounds only by paying severe $10^{-23}\text{--}10^{-25}$ Lorentz fine-tuning costs. By contrast, our 3+1D GPU causal-set stress tests (`E610–E680`) retire major prior objections to Candidate B: massive retarded scalars obey $s^2 \propto m^{3.86\text{--}4.02}$ (retiring `E340 M2`), $\lambda\phi^3$ self-interactions grow smoothly as $t^{1.0\text{--}1.75}$ (retiring `E82`), 2nd-order Dirac fermions preserve spin ($\le 1.4\times 10^{-3}$), smoothed 3+1D Weyl chirality converges without a fifth dimension ($\langle\sigma_z\rangle \to -0.968$, $s^2 \propto N^{-0.47}$ up to $N=12{,}288$), Maxwell $A^\mu$ waves propagate, local $\mathrm{SU}(2)$+Higgs gauge invariance holds to $3.74\times 10^{-16}$, curved Schwarzschild/de Sitter backgrounds preserve $m^4$ cancellation, and covariant Sorkin–Johnston QFT delivers exact `0.00` spacelike microcausality and Bell $S = 2\sqrt{2}$ with zero preferred slicing. Open walls remain: dynamical $3+1$ dimension selection over height-2 layered posets, wide-aperture $2\times$ causal-set light bending, three Standard Model generations beyond pure octonionic `Spin(8)` triality, Koide's $u^2=2$ ratio, and the empirical values of $1/\alpha \sim 52$, $a_0$, and $\Lambda$.

---

## 1. Guiding Thesis, Human–AI Workflow, and Project Architecture

> **For Non-Specialists:** In textbook physics, "empty space" is an invisible empty stage and "time" runs on its own beside it. This project started from three connected intuitions: **(1)** space is a real physical medium where fluid mechanics, thermodynamics, and General Relativity are three views of one underlying system; **(2)** gravity is a byproduct of how that medium flows, slows clocks, strains, or balances thermodynamic entropy; and **(3)** time is a relational language and measuring concept comparing change in one physical thing against change in another. Most naive "liquid space" pictures broke against math and measurements. Instead of hiding failures, every single calculation, refutation, and full-width readable chart is recorded here end to end.

### 1.1 Author Role, Epistemology Labels, and Four-Step Adversarial Protocol
I am an independent researcher with a BSc in Computer Science from the University of Prince Edward Island (Canada), exploring foundational physics as an independent project. My role across October–December 2026 was formulating the three-part guiding thesis, inventing candidate physical analogies and objections, scrutinizing claims for circular logic or post-hoc fits, learning the necessary formalism step by step (3+1 ADM relativity, discrete exterior calculus, causal-set propagators, MIT bags, Boltzmann UHECR cascades, Clifford algebras), and directing what to test or retire next. Claude (Anthropic) and Gemini (Google) acted as mathematical and coding collaborators inside a strict four-step protocol:
1. **Pre-Register & Isolate Inputs:** Formalize equations and falsifiers in advance (`PREREG.md` in [`experiments/`](experiments/README.md)), separating derivations from hand-typed constants.
2. **Baselines & Null Controls First:** Run standard General Relativity, Standard Model kinematics, and random-triple ensembles before testing any substrate rule.
3. **Test in Standard Deviations ($\sigma$):** Benchmark against CODATA 2022, PDG 2024, Planck 2018, DESI DR2, Pantheon+, Pierre Auger, IceCube 12.6-year, SPARC/RAR, MEG II, MICROSCOPE, and Eöt-Wash data.
4. **Publish Negatives Equal to Positives:** Keep ruled-out ideas permanently on record and retract earlier claims whenever subsequent checks uncover errors.

Epistemic labels: **`[exact]`** (algebra/SymPy/60-digit `mpmath`), **`[computed]`** (reproducible repository script), **`[established]`** (published physics/measurements), **`[typed in]`** (parameters or symmetries inserted without derivation), and **`[guess]`** (untested heuristic/extrapolation).

```mermaid
flowchart TD
    S["Initial Intuition: Space as a Fluid Medium (USRT v1)"] --> A["E0 & E50 Audits: Strip Crystal, GP Cavitation & Numerology"]
    A --> St1["Stage 1–2 (E1–E44) & Fluid Stages 1–5 (E45–E49)"]
    St1 --> F["Fluid, Crystal & Flow Gravity (E52-E60, E150, E370): Ruled Out"]
    St1 --> H["ADM GR Dictionary & Random Voronoi Thermo (E59, E60, E90, E410): Exact / Viable"]
    H --> Split{"Microstructure Split (E80-E82)"}
    Split -->|"Rest-frame spatial grain"| CandA["Candidate A: Spatial Substrate"]
    Split -->|"Lorentz-invariant poset"| CandB["Candidate B: 3+1D Causal Set"]
    CandA --> UHE["E141, E360, E581, E600, E630-E631: Multi-BG UHECR & Neutrinos"]
    CandB --> QFT3D["E180-E184, E610-E680: 3+1D GPU QFT, Weyl, SU(2), Curved, SJ QM"]
    F --> Wall["Mass, Compton Wall, GW 5D & Koide (E190-E295, E660, E690)"]
```

---

## 2. Origin Era: *USRT v1*, the `E0` Audit, Systematic Rebuilds (`E1–E44`), and Fluid Stages 1–5 (`E45–E51`)

### Calculation 1: Step-by-Step Reconstruction and Refutation of *USRT v1* (`E0`, `audit/a01–a04`)
**Objective:** Test whether a 12-neighbor HCP/FCC "Planckion" lattice held liquid at $T=0$ by quantum zero-point motion can non-circularly derive $c$, isotropic light, $1/r$ gravity, and particle masses.

1. **Bare Units & Circular Speed of Light $c$:** Combining $(\hbar, c, G)$ yields Planck mass $M_0$ and spacing $a_0$:
   $$M_0 = \sqrt{\frac{\hbar c}{G}} = \sqrt{\frac{(1.05457\times 10^{-34})(2.99792\times 10^8)}{6.67430\times 10^{-11}}} = 2.17643\times 10^{-8}\,\mathrm{kg}, \qquad a_0 = \sqrt{\frac{\hbar G}{c^3}} = 1.61626\times 10^{-35}\,\mathrm{m}.$$
   From $(\hbar, G)$ alone, no velocity exists without inserting $c$. *USRT v1* set binding depth $V_0 = M_0 c^2 / 7.2$ and evaluated de Boer's parameter $\Lambda^* = \hbar / (a_0\sqrt{M_0 V_0})$. Substituting $V_0 = M_0 c^2 / \kappa_{\text{cal}}$ and $a_0 M_0 c = \hbar$ exposes an exact algebraic tautology:
   $$\Lambda^* = \frac{\hbar}{a_0 M_0 c \sqrt{1/\kappa_{\text{cal}}}} = \sqrt{\kappa_{\text{cal}}} = \sqrt{7.2} = 2.6833 \quad (\text{and }\Lambda^* > 0.3\text{ defines a zero-shear liquid with no transverse photons}).$$
2. **Cauchy–Born Stiffness Bug & Crystal Anisotropy:** Exact FCC central-force nearest-neighbor stiffnesses along $(\pm 1,\pm 1,0)/\sqrt{2}$ are $C_{11} = \sqrt{2}k/a_0$ and $C_{12} = C_{44} = k/(\sqrt{2}a_0)$ — half *USRT v1*'s quoted constants, doubling $\kappa_{\text{cal}}$ to $28.8$ ($\Lambda^*=5.37$). Evaluating the Zener anisotropy ratio gives:
   $$A_Z = \frac{2 C_{44}}{C_{11} - C_{12}} = \frac{2(1/\sqrt{2})}{\sqrt{2} - 1/\sqrt{2}} = 2.0 \ne 1.0,$$
   producing $33\%$ (FCC) and $17\%$ (HCP) transverse light-speed variation vs.\ $\sim 10^{-17}$ experimental bounds. Worse, the claimed $4.23\times 10^{19}\,\mathrm{GeV}$ longitudinal "gap" was merely the Brillouin zone boundary; the longitudinal sound branch is gapless ($4.29\,\mathrm{eV}$ at $500\,\mathrm{nm}$).
3. **Screened Gross–Pitaevskii Cavitation vs.\ $1/r$ Newton:** Linearizing the GP condensate $\psi = \sqrt{\rho_0 + \delta\rho}$ around a coupling source yields:
   $$\left(-\nabla^2 + \frac{2}{\xi^2}\right)\delta\rho(\mathbf{r}) = -S(\mathbf{r}) \implies \delta\rho(r) \propto -\frac{e^{-\sqrt{2}r/\xi}}{r},$$
   exponentially screened at healing length $\xi = \hbar/(\sqrt{2}m_s c_s)$ (galaxy reach requires $m_s \le 4.5\times 10^{-27}\,\mathrm{eV}$, `E3`). USRT's $1.751''$ light bending came from typing Schwarzschild's $g_{\mu\nu}$ in by hand; scalar cavitation alone yields PPN $\gamma=0$, $0.876''$, and $14.3''/\mathrm{century}$.
4. **Numerology Exclusions:** Against CODATA 2022 / PDG 2024, $m_e^{\text{v1}} = m_P \frac{\sqrt{3}}{2}\exp[-(\frac{3}{8\alpha} - \frac{\alpha}{2\pi}\sqrt{12})] = 0.510755\,\mathrm{MeV}$ misses by $42\sigma$ (with 50 of 3.2M random formulas hitting $m_e$ and 62% matching random targets); $6\pi^5 + \frac{3\pi}{2}\alpha$ misses by $5{,}523\sigma$; exact $\delta=2/9$ Koide misses $m_\mu$ by $452\sigma$; and the 5D vortex cord Bell arithmetic yielded $S=0$ (sign slip), $S=2.000$ locally, or $2\sqrt{2}$ only when copying the quantum correlation rule directly.

**Figure 1 — [`E0` Independent Audit Overview](audit/figures/fig_audit_overview.png):** Full-width 4-panel verification showing FCC/HCP transverse anisotropy ($17$–$33\%$ vs.\ $10^{-17}$), Yukawa GP cavitation vs.\ Newtonian $1/r$, electron/proton numerology hits vs.\ random draws, and CHSH Bell tests.

![E0 Audit Overview](audit/figures/fig_audit_overview.png)

---

### Calculation 2: Trapped Relativistic Energy, Gauge Light (`E4–E5, E11–E12`), Area Law (`E19`), and Voronoi Isotropy (`E59`)
**Objective:** Derive the exact conditions required for emergent Special Relativity, full GR light bending ($1.751''$), entanglement-based $G$, and isotropic horizon thermodynamics.

1. **Lorentz Contraction of Trapped Solitons (`E4, E11`):** Boosted sine-Gordon kinks satisfy:
   $$\phi(x,t) = 4\arctan\exp\!\left(\frac{\gamma(x - vt)}{\xi_0}\right), \qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}} \implies E = \gamma M_0 c^2,$$
   failing only near lattice size ($\gamma \sim a_0/\xi_0$; $6.06$ vs.\ $7.09$ at $v=0.99c$ when $3$ grains wide), while topological charge conservation restricts creation strictly to $(+,-)$ pairs above $2M_0 c^2$.
2. **Optical Condition $\varepsilon_{ij} = \mu_{ij}$ (`E5, E12`):** Rank-2 lattice gauge curls give exact two-polarization light isotropic at $1.00000000c$ (Levin–Wen/Volovik). In isotropic weak-field spacetime:
   $$ds^2 = -\left(1 + \frac{2\Phi}{c^2}\right)c^2 dt^2 + \left(1 - \frac{2\Phi}{c^2}\right)|d\mathbf{x}|^2 \implies n_{\text{eff}}(r) = \sqrt{\varepsilon\mu} \approx 1 - \frac{2\Phi}{c^2} = 1 + \frac{2GM}{c^2 r}.$$
   Matching GR's $1.751''$ deflection and $247\,\mu\mathrm{s}$ Mars radar Shapiro delay demands symmetric electric/magnetic stiffness $\varepsilon_{ij} = \mu_{ij} = \delta_{ij}(1 - 2\Phi/c^2)$ (Plebanski duality); slowing $c$ via dielectric $\varepsilon$ alone yields half the deflection ($\gamma_{\text{PPN}}=0$).
3. **Srednicki Area Law $\to G$ (`E19`) & Voronoi Cancellation (`E59`):** Evaluating restricted correlators $X_A=\langle\phi_i\phi_j\rangle_A$, $P_A=\langle\pi_i\pi_j\rangle_A$ with $\nu_m = \mathrm{eig}\sqrt{X_A P_A}$ gives cubic scalar coefficient $\eta_a = 0.02421$ per face ($0.2952(R/a)^2$ calibration vs.\ Srednicki $0.30$). Matching Bekenstein–Hawking entropy $S=A/(4\ell_P^2)$ sets:
   $$\frac{N\eta_a}{a^2} = \frac{1}{4\ell_P^2} \implies a = 2\sqrt{N\eta_a}\,\ell_P = 0.311\sqrt{N}\,\ell_P.$$
   On random Voronoi meshes (`E59`), weighting spring couplings by face area over bond length ($k_{ij} \propto A_{ij}/\ell_{ij}$) enforces the exact geometric tensor identity:
   $$\sum_{j\in\mathcal{N}(i)} \frac{A_{ij}}{\ell_{ij}}\,\mathbf{e}_{ij}\mathbf{e}_{ij}^T = V_i\,\mathbf{I}_3,$$
   canceling Rayleigh $k^4$ scattering down to $\Gamma \propto k^{7.4}$ and passing $1.1\,\mathrm{PeV}$ Crab Nebula transparency up to $a \le 43\,\ell_P$ (withdrawing `E57`'s premature kill). Simultaneously, SymPy verified Kr\"oner's world-crystal identity (`E20`) $G_{ij} = \frac{1}{2}\epsilon_{ikl}\epsilon_{jmn}\partial_k\partial_m h_{ln}$, proving wedge disclinations lens light while remaining immobile fractons.

**Figure 2 — [`E1/E3` (`r01`): GP Density Dent Decay](research/figures/r01_dent_range_relativity_dent_vs_source.png):** Confirms zero exterior antigravity peak and source-independent exponential Yukawa slope ($-1.414$).

![E1/E3 GP Dent](research/figures/r01_dent_range_relativity_dent_vs_source.png)

**Figure 3 — [`E5` (`r02`): Elastic Anisotropy vs. Gauge-Curl Light](research/figures/r02_emergent_light_elastic_vs_gauge.png):** Shows exact $1.00000000c$ directional isotropy and longitudinal mode removal in rank-2 lattice gauge light.

![E5 Gauge Light](research/figures/r02_emergent_light_elastic_vs_gauge.png)

**Figure 4 — [`E19` (`r14`): Substrate Entanglement Entropy Area Law](research/figures/r14_entanglement_gravity_area_law.png):** Validates Srednicki $0.2952$ and measures cubic cell factor $\eta_a = 0.02421$ linking $G = 1/(4\eta)$ to $a = 0.311\sqrt{N}\ell_P$.

![E19 Area Law](research/figures/r14_entanglement_gravity_area_law.png)

**Figure 5 — [`E20` (`r15`): World-Crystal Disclination Lensing](research/figures/r15_defects_as_mass_disclination_lensing.png):** Cone-unfolding gravitational lensing geometry of $G_{ij}=\frac{1}{2}\mathrm{inc}(h)_{ij}$.

![E20 Disclination Lensing](research/figures/r15_defects_as_mass_disclination_lensing.png)

### Stage-1 Systematic Rebuild & Parallel Audit Table (`E1–E44`, `r01–r32`)

| Entry / Script | Core Question Tested | Key Equations, Measurements, & Outcome |
|---|---|---|
| `E1–E3` (`r01`) | Dent antigravity, superfluid light, range, & $D$ | Core push satisfies Newton 3rd law (no exterior peak); kpc tail needs $m_s \le 4.5\times 10^{-27}\,\mathrm{eV}$ ($10^{-55}M_P$); Gauss $1/r^{D-1}$ forces $D=3$ for stable orbits; Mars Shapiro $247\,\mu\mathrm{s}$ must be achromatic. |
| `E4–E6` (`r01–03`) | Soliton SR, Levin–Wen light, & inverse medium | Sine-Gordon kinks contract by $\gamma$; rank-2 gauge curl gives 2 isotropic modes ($1.00000000c$, spin-ice $\alpha\sim 0.08$); rank-4 elasticity fails isotropy. |
| `E7–E10` (`r04–06`) | Bulk entanglement, Lieb–Robinson $c$, USRT v2 | "Seen twice" gives $S=2.000$; $18\,\mathrm{km}$ bulk must be non-traversable (ER=EPR); Lieb–Robinson $v=2Ja/\hbar$ sets $J=6.1\times 10^{18}\,\mathrm{GeV}$ ($7\times 10^{-16}$ Bessel check) while leaving $c$ free. |
| `E11–E14` (`r07–10`) | Pair creation, Plebanski $\varepsilon=\mu$, exponential metric | Creation occurs above $2M$ in even pairs; deuteron $2.224566\,\mathrm{MeV}$ ($E=mc^2$ to $4\times 10^{-7}$); $\Lambda_{\text{QCD}}\approx 88\,\mathrm{MeV}$; optical $e^{2\Phi/c^2}$ predicts $+4.63\%$ shadow $2e=5.4366\,GM/c^2$ (pressured by LVK). |
| `E15–E18` (`r11–13`) | Lattice tensor gauge & Sakharov induced $G$ | Tensor gauge copies photon dispersion to $3.6\times 10^{-15}$; $k^4$ confines ($-0.0407$ vs.\ $-1/8\pi$); synchronous clock scalar is ghost/unstable ($\lambda\ne 1$, `E17`); Sakharov $c_g=0.72c$ leaks $O(1)$ LIV unless $\mu a < 3\times 10^{-8}$ (`E18`). |
| `E19–E22` (`r14–16`) | Entanglement $G$, Kröner crystals, & BMV QGEM | Srednicki $\eta_a=0.02421 \implies a=0.311\sqrt{N}\ell_P$; SymPy $G_{ij}=\frac{1}{2}\mathrm{inc}(h)_{ij}$ exact; Donoghue $(41/10\pi)(\ell_P/r)^2$ EFT check & $450\,\mu\mathrm{m}$ QGEM protocol. |
| `E23–E28` (`r17–20`) | Relational time, HPP arrow, first causal sets, constants | Page–Wootters $5.7\times 10^{-16}$, moving breathers $T/\gamma$, GPS $+38.44\,\mu\mathrm{s/day}$; $128^2$ HPP gas reversible; 2D causal sets recover BDJ twin paradox, de Sitter $E[B\cdot 1]=-0.999893\to -1$; 59,049 closed-form scan finds zero non-random hits. |
| `E29–E31` (`r21–22`) | Species count $\Lambda\sqrt{V} = 2\pi\kappa/(N\eta)$ | Combining `E19`+`E25` yields $A_{\text{obs}}=0.720 \implies N_{\text{needed}}=180\text{--}372$, yet tracking $\Omega_\Lambda\approx 1.96$ breaks BBN; $32^3$ Wilson fermions give $w_D=9.14$ at $r=1$ ($N_{\text{eff}}=222$). |
| `E32–E44` (`r23–31`) | Auditing parallel Gemini work | Verified $\mathrm{Lk}=\mathrm{Tw}+\mathrm{Wr}=1$, exposed circular `Tw=1-Wr` & $g=1/f$ (`f=1/2` typed in); prime knots fail 3-gen cut; KR $S_{\text{BD}}\to -0.204N^2$ (`E33`); Maxwell SVD yields $\eta_{\text{sym}}=1.030$ scalars + classical flux $\eta_{\text{cl}}=51\text{--}102$ ($N_{\text{eff}}\approx 1150$, `E39`); `5.06 GeV` Hopfion DM & memory kernel found assumed (`E41`); 27/30 scripts bit-identical. |

### Calculation 3: Five-Stage Fluid-Space Cosmology Obstructions (`E45–E49`, `r33–r55`) & Self-Audits (`E50–E51`)
**Objective:** Test explicitly whether a classical/BEC fluid universe can inflate the sky, produce particles as lumps/cavities, and match free fall.

1. **Barotropic Slow-Roll No-Go (`E47`):** For any fluid $P=P(\rho)$ with $c_s^2 = dP/d\rho$, $w=P/\rho$, and slow-roll $\varepsilon = -\dot{H}/H^2 = \frac{3}{2}(1+w)$:
   $$\frac{d\ln\varepsilon}{dN} = -3(c_s^2 - w) \quad (\text{checked to } 3\times 10^{-10}).$$
   Matching Planck $n_s - 1 = -2\varepsilon - d\ln\varepsilon/dN = -0.0351$ at $\varepsilon=0.0172$ ($w=-0.9885$) forces **$c_s^2 \approx -0.988 \pm 0.006 < 0$** — a catastrophic UV gradient instability! Adding a second miscible Bose spin-phase mixture ($g_{12}/g=0.83$, spin sound $s=0.3$, `E48`) reaches $n_s=0.9659, r=0.029$, *but* component-swap parity forbids reheating to light phonons (`E49`) and tunneling $\Omega\propto e^{-\kappa_0 d}$ conflicts with keeping $g_{12}/g\sim 0.835$.
2. **Added-Mass Buoyancy Kills Fluid Cavities (`E47, E192`):** Displacing a sphere of volume $V$ in enthalpy $(\rho+P)$ adds potential-flow inertia $\frac{1}{2}C_m (\rho+P)V v^2$ with $C_m = 0.5000$, while buoyancy reduces gravitational weight by $(\rho+P)Vg$:
   $$\frac{M_{\text{weight}}}{M_{\text{inert}}} = \frac{1-\kappa}{1+0.5\kappa} \approx \frac{1}{1+1.5\kappa} \le 0.67 \quad \left(\kappa = \frac{(\rho+P)V}{M} \ge \frac{1}{3}\right),$$
   violating MICROSCOPE ($|\eta|<10^{-15}$) by $\sim 12$ orders unless $\rho+P=0$ (false vacuum). Meanwhile, maintaining a constant-sound-speed escape river $v=\sqrt{2GM/r}$ requires a distributed fluid sink $\sigma = \frac{3}{2}\rho v/r$ draining $3.5\times 10^{90}$ Earth masses per second (`E49`).
3. **Self-Audits (`E50, E51`):** `E50` openly terminated the fluid-universe branch because free parameters outnumbered predictions. `E51` (`r56`) audited [`archive/koide_anomaly/`](archive/koide_anomaly/), exposing circular coding (`10^-16`) in Sumino shielding and showing QCD running moves quark $Q$ *away* from $2/3$.

**Figure 6 — [`E45` (`r33`): Fluid-Space Stage 1 Foundations](research/figures/r33_fluid_space_foundations_foundations.png):** Gross–Pitaevskii healing scales, Mach horizons, and acoustic condensate foundations.

![E45 Stage 1 Foundations](research/figures/r33_fluid_space_foundations_foundations.png)

**Figure 7 — [`E47` (`r42`): 3D Kibble–Zurek Quench Vortex Network](research/figures/r42_vortex_lines_3d_quench_network.png):** Divergence-free closed/wrapping vortex filaments following $\tau_Q^{-0.50\pm 0.01}$ quench scaling.

![E47 3D Quench Network](research/figures/r42_vortex_lines_3d_quench_network.png)

**Figure 8 — [`E49` (`r55`): 2D Topological Relative-Phase Kink Wall](research/figures/r55_topological_wall_kink.png):** A $2\pi$-wound kink survives transverse perturbations to $t=160$ ($7.8\times 10^{-13}$ instability) while ordinary walls break at $t=6$.

![E49 Topological Kink Wall](research/figures/r55_topological_wall_kink.png)

---

## 3. Numerology Guard (`E336`) and Referee Audit (`E340–E341`)

At [`E336`](research/THEORY_CURRENT.md), scanning $15{,}525{,}675$ closed-form expressions proved ~1,500 short formulas land within $10^{-3}$ of *any* target purely by chance ($2.3\times 10^{-4}$ for $1/\alpha$ at that scan depth). We enforced $I = -\log_2 P_{\text{chance}}$ ($>10$ bits to inspect, $>25$ bits to claim). At [`E340`](research/E340_referee_audit_of_the_whole_theory.md), an internal referee review flagged four critical (`C1–C4`) and seven major (`M1–M7`) weaknesses and re-ran 80 legacy scripts (`E341`: `46` exact, `9` MC-equivalent, `21` heavy jobs rebuilt cleanly on GPU and Boltzmann engines in `E600–E690`).

**Figure 9 — [`E336` Numerology Guard](WRITEUP/preprint/v2/figs/f7_numerology.png):** Baseline random-formula hit rate across $15.5$ million short expressions.

![E336 Numerology Guard](WRITEUP/preprint/v2/figs/f7_numerology.png)

---

## 4. Gravity, ADM Fluid Dictionary, Black Holes, Horizons, Dark Matter, and Timescape (`E52–E68, E90, E150–E151, E210–E211, E370–E412, E460–E462, E530`)

### Calculation 4: Exact ADM River Transformation, Conformal Volume Sign, & Two-Mass Obstruction (`E53–E60, E65, E150–E151`)
**Objective:** Establish the exact equivalence between General Relativity and medium flow/lapse/texture variables, and prove why ordinary fluids fail.

1. **Metric $\to$ River Coordinate Transformation:** Start from Schwarzschild ($r_s = 2GM/c^2$) and introduce free-fall raindrop clock time $T$ via $c\,dt_s = c\,dT - \frac{\sqrt{r_s/r}}{1-r_s/r}\,dr$. Expanding and canceling $(1-r_s/r)^{-1}dr^2$:
   $$ds^2 = -\left(1-\frac{r_s}{r}\right)c^2 dt_s^2 + \left(1-\frac{r_s}{r}\right)^{-1}dr^2 + r^2 d\Omega^2 = -c^2 dT^2 + \left(dr + c\sqrt{\frac{r_s}{r}}\,dT\right)^2 + r^2 d\Omega^2,$$
   matching ADM $ds^2 = -c_s^2 dt^2 + \gamma_{ij}(dx^i - v^i dt)(dx^j - v^j dt)$ with shift $v(r) = c\sqrt{r_s/r}$, lapse $c_s$, and dynamical texture $\gamma_{ij}$. Inside a star, $\nabla^2 c_s = c_s[K_{ij}K^{ij}+4\pi G(\rho+3p/c^2)/c^4]+\mathbf{v}\cdot\nabla K$ recovers Buchdahl collapse $r_s/R_\star = 8/9$ (`E54`), whereas a pure river pushes outward ($-2\times$ Newton).
2. **Exact Kinetic Identity & Relabeling $b=-a/5$ (`E65, E150`):** Isotropically averaging $\langle n_i n_j n_k n_l \rangle = \frac{1}{15}(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})$ over $S^2$ yields:
   $$K_{ij}K^{ij} - K^2 = \frac{15}{2}\langle(\mathbf{n}\cdot K\cdot\mathbf{n})^2\rangle - \frac{3}{2}K^2.$$
   Positive link sums cannot produce GR's conformal $-K^2$ term; clock-relabeling invariance (HKT) forces $\lambda=1$ and $b=-a/5$ uniquely (`E150`).
3. **Two-Mass Flat-Slice Obstruction (`E151`):** SymPy proves $\mathrm{cof}(\mathrm{Hess}\,T) = \mathrm{Hess}\,U - I\nabla^2 U$ (6 equations, 1 scalar $T$) has zero solutions for two point masses: $0.9\%/4\%/6\%$ of curvature must live in dynamical strain $h_{ij}$. Undragged rivers fail LLR ($1.37\times$), no-swirl fails GP-B ($5.2\sigma$), shear elasticity is $<10^{10}\,\mathrm{Pa}$, and Candidate A's rest-frame cosmological parameter is bounded to $c_2 \lesssim 0.004$ via $S_8$ growth (`E324`).

**Figure 10 — [Painlevé–Gullstrand River Metric (`E55, E60`)](WRITEUP/preprint/v2/figs/f1_river.png):** Inward flow $v(r)/c = \sqrt{r_s/r}$ traps outgoing light at the Schwarzschild radius.

![PG River](WRITEUP/preprint/v2/figs/f1_river.png)

**Figure 11 — [`E151` (`r156`): Two-Mass Flat-Slice Obstruction](research/figures/r156_two_mass_flow_overview.png):** Curvature residual scaling $(m_2/m_1)^{0.96}$ showing irreducible $0.9\text{--}6\%$ tensor strain and exact moving-mass momentum closure ($4\times 10^{-16}$).

![Two Mass Flow](research/figures/r156_two_mass_flow_overview.png)

### Calculation 5: Black-Hole Bounces, Evaporation, and Inner-Horizon Mass Inflation (`E62–E68`)
**Objective:** Test bounded-density black-hole bounce models against observations and Cauchy-horizon stability.
1. **Bounded Compression Collapse (`E64`):** $H^2 = \frac{8\pi G}{3}\rho(1-\rho/\rho_c)$ solves analytically to $\rho(\tau) = \rho_c/(1+6\pi G\rho_c\tau^2)$. Matching regular exterior $f(r)$ sees outer and inner horizons merge strictly at **$M_{\min} = 0.83\,M_P$** (`exact`).
2. **Bounce Delay vs.\ Evaporation (`E66–E67`):** Immediate flow reversal bounces $10\,M_\odot$ holes in $131\,\mu\mathrm{s}$ (excluded by $19$ orders); semi-classical evaporation takes $3\times 10^{11}\,\mathrm{yr}$ CMB cooling plus $2\times 10^{67}\,\mathrm{yr}$ ending at a cold $0.83\,M_P$ remnant.
3. **Cauchy Instability (`E68`):** Inner-horizon surface gravity $\kappa_- \approx 1.9\times 10^{13}\,t_P^{-1}$ blueshifts infalling modes exponentially ($m\propto e^{\kappa_- v}$) across $115\text{--}243$ e-folds in $\tau_{\text{infl}} \sim 3\times 10^{-57}\,\mathrm{s}$ ($1\,M_\odot$), rearranging the bounce core immediately.

Horizon thermodynamics (`E52, E59, E90, E410`) further confirmed $27\%$ cubic anisotropy vs.\ $<0.5\%$ Voronoi isotropy ($a \le 43\,\ell_P$ Crab safe, `E59`), isotropic Unruh heat ($p=0.37$), and KSS membrane viscosity $\eta/s = 1/(4\pi)$ (`E410`). Cosmic stirring (`E210` $12\%$ CMB, $124\sigma$ tired-light kill), Bjerknes resonance (`E211` $15\,\mathrm{yr}$ Sun burn), SPARC flow curves (`E370` `137/153` failures, $7.8\times$ low-$g$), superfluid DM extra sector (`E390` `0.133 dex` only with ad-hoc $2.1\text{--}7.5\,\mathrm{eV}$ particles; no $a_0=cH_0/(2\pi)$ horizon rule `E530`), and Smale–Wiltshire timescape (`E460` $\Delta\chi^2=+6.4$, $25\%$ clock gap, $8\sigma$ void) all failed cleanly.

**Figure 12 — [`E62` (`r67`): Black-Hole Whirlpool Frame Dragging & White Holes](research/figures/r67_black_hole_whirlpool_and_white_holes_whirlpool.png):** Finite horizon twist ($0.053\,\text{turn}$ at $a=0.9$) and white-hole timing constraints.

![BH Whirlpool](research/figures/r67_black_hole_whirlpool_and_white_holes_whirlpool.png)

**Figure 13 — [Horizon Area Isotropy (`E52, E59`)](WRITEUP/preprint/v2/figs/f2_isotropy.png):** Compares $27\%$ cubic anisotropy against $<0.5\%$ Voronoi entropy isotropy.

![Horizon Isotropy](WRITEUP/preprint/v2/figs/f2_isotropy.png)

**Figure 14 — [`E210` (`r215`): Cosmic Stirring Budgets](research/figures/r215_stirring_budgets_overview.png):** Shows all stars, SNe, BHs, and GWs hold only $12\%$ of CMB energy.

![Cosmic Budgets](research/figures/r215_stirring_budgets_overview.png)

**Figure 15 — [`E370` (`r375`): Medium Flow vs. 2,696 SPARC RAR Data Points](research/figures/r375_rotation_curves.png):** Proves $7.8\times$ low-acceleration deficit and shows pull tracks acceleration ($0.142\,\mathrm{dex}$), not distance.

![SPARC Flow](research/figures/r375_rotation_curves.png)

**Figure 16 — [Dark-Sector & Flow Parameter Bounds](WRITEUP/preprint/v2/figs/f5_exclusion.png):** Combined exclusion windows across superfluid DM, rest-frame flows, and cosmic rays.

![Exclusions](WRITEUP/preprint/v2/figs/f5_exclusion.png)

---

## 5. Microstructure Split, Time, Vacuum $P=-\rho$, Dark Energy $\Lambda$, and 4D Selection

At `E80`, **Candidate A** (rest-frame spatial grain) suffered 1-loop radiative leaks $\delta c/c \ge g^2/(24\pi^2)$ ($10^{-4}\text{--}10^{-2}$, `E160`) vs.\ $10^{-20}\text{--}10^{-23}$ cosmic-ray bounds and $<2.4\times 10^{-25}$ Heckel spin limits (`E316`), whereas **Candidate B** (Poisson causal set) stayed frame-free ($p=0.61$) and stabilized Johnston retarded propagators (`E180–E181`). Directly testing **Thesis Part 3** (`E230–E235`), DE421 orbital shape recovery (`2.3e-9`), Page–Wootters (`4e-16`), Tolman thermal time ($N^{-1.000}, \beta=0.016\pm 0.012$), 4D causal clock noise ($N^{-0.27}$), and FPUT chaos ($\tau \propto \epsilon^{-1.3}$, `E471`) all confirmed relational time matches standard physics indistinguishably, while counting rules trade $G$ for spacing $a=0.6\text{--}6\,\ell_P$ (`E450`) and GW memory reaches $6\times 10^{-28}\,\mathrm{eV}$ (`E204`).

### Calculation 6: Grain-Creation $P=-\rho$, Species Count $\Lambda\sqrt{V}$, and Scale-Free Dark Energy No-Go (`E29, E252, E300–E302, E500`)
**Objective:** Derive the $w=-1$ creation identity and prove why dynamical causal-set dark energy fails cosmological data.

1. **Creation Pressure Identity (`E500`):** If space creates grains of fixed energy $\epsilon$ and volume $\ell$ ($E=\epsilon N, V=\ell N$):
   $$P = -\frac{dE}{dV} = -\frac{\epsilon\,dN}{\ell\,dN} = -\frac{\epsilon}{\ell} = -\rho \implies w = -1 \quad (\text{exact, vs.\ fixed-}N\text{ stretched Morse }-0.007\rho).$$
2. **Coincidence Restatement (`E300`):** With real $\Lambda$CDM $V_{\text{past}} = 6.4\times 10^{242}\,\ell_P^4$, $1/\sqrt{V} = 3.95\times 10^{-122}$ gives $\Lambda_{\text{obs}}\sqrt{V} = 0.720$. Since $\Lambda\sqrt{V(t)} = 3\Omega_\Lambda(t)[H(t)^2\sqrt{V(t)}]$ with bracket $0.12\text{--}0.35$, $\Lambda\sqrt{V}\sim 1$ is mathematically identical to $\Omega_\Lambda(t_0)\sim 1$ today (cosmic age squared).
3. **Scale-Free Fixed-Share Proof (`E302`):** Without an external scale, both $\rho_c \propto t^{-2}$ and $1/\sqrt{V(t)} \propto t^{-2}$ scale identically across power-law eras, fixing constant fractions $\Omega_\Lambda^{\text{rad}} = 2.725 A$ and $\Omega_\Lambda^{\text{mat}} = 1.81 A$. Fitting today ($\Omega_\Lambda \approx 0.69$) forces $0.93\text{--}0.99$ early share (violating BBN/CMB), and $6\times 10^7$ ZAS Model 2 / Das histories fail SN+DESI DR2 by $\Delta\chi^2 \sim 800\text{--}1000$ (`E252`); $q$-theory leaves dust $q=+0.501$ (`E200`). Only $\Lambda_0$ ($\pm \lesssim 1\%$ noise) passes. Parallel tempering of Benincasa–Dowker $S_4 + \mu N_0$ (`E475`, $N=256$) froze into height-2 layered posets ($E/N=14.1$ vs.\ $30.4$), leaving $3+1$D an input.

**Figure 17 — [`E160` (`r167`): Candidate A Loop-Induced Speed Leaks](research/figures/r167_quantum_leak_and_bounds_overview.png):** Compares $10^{-4}\text{--}10^{-2}$ 1-loop leaks across 4 regulators against $10^{-20}\text{--}10^{-23}$ bounds.

![Quantum Leak](research/figures/r167_quantum_leak_and_bounds_overview.png)

**Figure 18 — [`E181` (`r186`): 3+1D Sourced Johnston Propagator](research/figures/r186_layered_propagator_3plus1_overview.png):** Shows exact mean and $1/\sqrt{N_{\text{eff}}}$ variance inside collider-safe smearing windows.

![3+1D Propagator](research/figures/r186_layered_propagator_3plus1_overview.png)

**Figure 19 — [`E230–E235` (`r235`): Relational Clocks Precision Ledger](research/figures/r235_relational_time_real_clocks_overview.png):** Compares Page–Wootters, DE421 shape time, Wheeler–DeWitt, Tolman thermal scaling, and causal counting.

![Relational Clocks](research/figures/r235_relational_time_real_clocks_overview.png)

**Figure 20 — [`E204` (`r210`): Gravitational-Wave Memory Test Reach](research/figures/r210_gw_memory_as_a_test_overview.png):** Step-memory propagation vs.\ graviton mass decay across LIGO, ET, LISA, and PTA bands.

![GW Memory](research/figures/r210_gw_memory_as_a_test_overview.png)

**Figure 21 — [`E255` (`r262`): Everpresent-$\Lambda$ Variant Scoreboard](research/figures/r262_dark_energy_scoreboard_overview.png):** Early BBN/CMB vs.\ late SN+DESI survival across 7 everpresent-$\Lambda$ variants.

![E255 DE Variants](research/figures/r262_dark_energy_scoreboard_overview.png)

**Figure 22 — [`E306` (`r312`): Ten Dark-Energy Proposals Scoreboard](research/figures/r312_size_and_timing_scoreboard_overview.png):** Size vs.\ SN+DESI+Planck timing proving only $\Lambda_0$ ($\pm 1\%$ ripple) survives.

![E306 DE Scoreboard](research/figures/r312_size_and_timing_scoreboard_overview.png)

---

## 6. Matter, Hadrons, Knots, Strings, the Compton Wall, Domain Walls, Warped 5D, and Koide

### Calculation 7: MIT Vacuum Bags ($M=4BV$), Tolman Weight, & the Compton Wall (`E190–E271`)
1. **Bag Minimization (`E190`):** Confining wave energy $E(R) = N x \hbar c / R + \frac{4\pi}{3}B R^3$:
   $$\frac{dE}{dR} = -\frac{Nx\hbar c}{R_{\text{eq}}^2} + 4\pi B R_{\text{eq}}^2 = 0 \implies E_{\text{wave}} = 3BV_{\text{eq}} \implies M c^2 = E_{\text{wave}} + B V_{\text{eq}} = 4BV_{\text{eq}},$$
   matching Tolman active weight $M_{\text{grav}}c^2 = \int(\rho+3P)\,dV = 2E_{\text{wave}} - 2BV = 4BV$ identically (`0.9999` free fall, proton $0.88\,\mathrm{fm}$), while Abelian-Higgs flux tubes match QCD meson Regge slope $\sigma=0.184\,\mathrm{GeV}^2$ (`E243`).
2. **Compton Wall Theorem (`E271`):** For confined spin-$\frac{1}{2}$ ($x=2.043$), $M R_{\text{rms}} \ge 1.99\,\hbar/c$:
   $$R_{\text{rms}}^{\text{bag}}(e^-) \ge \frac{1.99\,\hbar c}{m_e c^2} = 7.7\times 10^{-13}\,\mathrm{m} \quad \text{vs.\ LEP } R_e < 2.8\times 10^{-19}\,\mathrm{m} \;\; (\mathbf{2.7\times 10^6\times \text{ overshoot!}}).$$
   The same localization bound $\kappa = M c^2 R / \hbar c \gtrsim 2$ kills Hopfion knots ($E\propto Q^{0.81}$, action $\le 7\times 10^{-7}\hbar$, `E220`), closed strings (`8.7e6x`, `E245`), grain clouds (`10^23 m_e`, `E267`), and holes (`E430`). Spin-$\frac{1}{2}$ $\mathrm{SO}(3)$ $4\pi$ loops (`300/300`) and Delaunay $e\times m$ braids (`2000/2000`, `E427`) recover spin statistics cleanly, while fold rings (`-18564\sigma`), Arnold/Mathieu tongues, and Kitaev `17:9` (`3.5 sigma`, quarks $P=0.39$) all fail.

**Figure 23 — [`E190` (`r195`): Self-Consistent 3D Vacuum Bag Solution](research/figures/r195_bag_pressure_balance_overview.png):** Profiles, $\int T^{ii}=0$ ($6\times 10^{-5}$), and $M\propto N^{3/4}$ scaling.

![Vacuum Bag](research/figures/r195_bag_pressure_balance_overview.png)

**Figure 24 — [`E220` (`r225`): Faddeev–Skyrme Hopfion Energy Scaling](research/figures/r225_hopfion_energy_vs_charge_overview.png):** $E \propto Q^{0.81}$ vs.\ point-like electron $MR/\hbar c \le 7\times 10^{-7}$ exclusion.

![Hopfion Scaling](research/figures/r225_hopfion_energy_vs_charge_overview.png)

**Figure 25 — [`E243` (`r248`): Vortex Flux Tubes vs. QCD Meson Regge Trajectory](research/figures/r248_regge_slope_and_flux_tube_scales_overview.png):** Fits hadrons at $\sigma=0.184\,\mathrm{GeV}^2$ while failing lepton scales and differing from $B$ by $42\times$.

![Regge Tubes](research/figures/r248_regge_slope_and_flux_tube_scales_overview.png)

### Calculation 8: Jackiw–Rebbi Chiral Zero Modes, Goldberger–Wise 5D Hierarchy, and Koide RG Refutation (`E290, E660`)
1. **Chiral Index Cancellation & Overlap Mass (`E290`):** Factoring $H = \begin{pmatrix}0 & \partial_y+W \\ -\partial_y+W & 0\end{pmatrix}$ yields exact zero mode $\psi_L \propto \exp(-\int^y W(s)\,ds)$ ($1/3+1/3-2/3=0$). Two walls at spacing $d$ give **$m \approx M_0 e^{-M_0 d}$** (`51.53` $e$-folds at $M_P$) plus right-handed leak $\epsilon_R = K(m/M)^2$ (`E560`), constrained by $\beta = d\ln d/d\phi < 4\times 10^{-12}$ (`E293`).
2. **Goldberger–Wise Warped 5D Hierarchy (`E660`):** With $O(1)$ brane VEVs $v_0/v_1 = 3.0$, bulk mass $\epsilon = 0.0286$ ($m_\Phi/k=0.338$), and fermion localization $c_L = 0.831$:
   $$kd = \frac{\ln(v_0/v_1)}{\epsilon} = 38.44 \implies \frac{v_{\text{EW}}}{M_P} = e^{-kd} = 2\times 10^{-17}, \qquad y_e = e^{-(c_L-0.5)kd} = 2.94\times 10^{-6} \implies m_e = 10^{-23}\,M_P,$$
   with radion $m_{\text{rad}} = 46.0\,\mathrm{GeV}$ (clearing MICROSCOPE and tau Michel bounds cleanly), whereas pure 1-loop Casimir requires $\Lambda_5/M_P^5 = 5.51\times 10^{-10}$.
3. **Koide $Q = \frac{1}{3} + \frac{u^2}{6}$ (`E260–E288, E660`):** Expanding $\sqrt{m_k} = a[1+u\cos(\delta+2\pi k/3)]$ makes $Q=2/3$ equivalent to $u^2=2$ (`1.5e-5` at pole masses). QED running shifts $Q$ by $+226\sigma$ (`E261`), Sumino protection requires $\alpha_F=4\alpha$ (`E284`) on an un-derived vacuum (`E286`), and evolving 400 random hierarchical UV starts (`E660`) proved **$Q=2/3$ is NOT an RG attractor** ($\mathrm{std}(Q): 0.1921 \to 0.1920$). Neutrino even rings (`E473`) stay open only in Normal Ordering ($\sum m_\nu = 0.0772\,\mathrm{eV}$), while neutrino Koide $Q=2/3$ is impossible ($Q \le 0.585$, `E590`).

**Figure 26 — [`E660` (`r665`): Koide RG Non-Attraction & Goldberger–Wise 5D Stabilization](experiments/E660_koide_rg_casimir_wall/r665_koide_and_casimir_wall.png):** Left: 400 hierarchical UV starts show zero RG convergence to $Q=2/3$. Right: GW 5D stabilization locks $kd=38.44$, $v_{\text{EW}}=2\times 10^{-17}M_P$, and $m_e=10^{-23}M_P$.

![E660 Results](experiments/E660_koide_rg_casimir_wall/r665_koide_and_casimir_wall.png)

**Figure 27 — [Koide $Q=2/3$ Comparison (`E260, E283`)](WRITEUP/preprint/v2/figs/f3_koide.png):** Compares charged leptons ($0.6666645$) against random log-uniform triples, quarks, and neutrinos.

![Koide Comparison](WRITEUP/preprint/v2/figs/f3_koide.png)

**Figure 28 — [Neutrino Even Fold Ring (`E473`)](WRITEUP/preprint/v2/figs/f6_neutrinos.png):** Predicted mass sum ($\sum m_\nu \ge 0.0772\,\mathrm{eV}$) vs.\ JUNO, KATRIN, and DESI DR2 + CMB bounds.

![Neutrinos](WRITEUP/preprint/v2/figs/f6_neutrinos.png)

---

## 7. Chemistry (`E310–E319`), Six Puzzles (`E320–E326`), Video/Vedic Audits (`E350–E590`), and Master Synthesis Tables

- **Chemistry & Clocks (`E310–E319`):** Hartree–LDA shells confirm $g=2$ algebraic Pauli exclusion (VIP-2 `<4.2e-29`); `m_e` cannot follow dynamical $\Lambda$ (`|1+w|<8.5e-7`); Yb$^+$ clocks bound speed mismatch `<3.7e-14`; Heckel bounds force Candidate A spin coupling `<2.4e-25`; chemistry permits a factor-44 $m_e$ window; and 9 chemical analogies fail scale ratios by $10^2\text{--}10^{30}$.
- **Six Puzzles (`E320–E326`):** Silent on $r_p$ ($1.8\sigma$), $(g-2)_\mu$ ($0.6\sigma$ WP25), $^7\mathrm{Li}$ ($+4\sigma$), $S_8$, and $\tau_n$ (`1.088` bag $g_A$ too crude); at most $+1.7\text{--}2.1\,\mathrm{km/s/Mpc}$ on $H_0$ at $2\sigma$ $\Delta N_{\text{eff}}=0.30$ while Candidate A hurts both $H_0$ and $S_8$ ($c_2 \lesssim 0.004$).
- **625-Video Pass (`E350–E354`) & Hindu *Rupak* (`E540, E570`):** Filtered pop-science artifacts while keeping IXPE, UHECR, BEC superradiance, and RAR leads; recognized philosophical metaphors across 86 Hindu passages while refuting literal physics numbers by $4\text{--}83$ orders. `E550` killed `51.5 vs 53` (`32%` chance); `E590` refuted grow-relax 4D collapse, Maxwell $z=6$, $a_0(z)\propto H(z)$, and $85\,\mu\mathrm{m}$ fifth forces.

**Figure 29 — [`E326` (`r331`): Six-Anomaly Scoreboard](research/figures/r331_puzzle_scoreboard_overview.png):** Summarizes $r_p, (g-2)_\mu, H_0, ^7\mathrm{Li}, S_8, \tau_n$ shortfalls and Candidate A's $c_2 \lesssim 0.004$ bound.

![Six-Puzzle Scoreboard](research/figures/r331_puzzle_scoreboard_overview.png)

**Figure 30 — [`E550` (`r559`): $e$-Fold & Scale Comparison Charts](experiments/E550_synthesis_board/board_fig2.png):** Visualizes lepton $e$-folds (`51.5 vs 53.0`, $32\%$ random coincidence), $a_0=cH_0/(2\pi)$ ratios, and right-handed weak leak limits.

![Scale Budgets E550](experiments/E550_synthesis_board/board_fig2.png)

### Master Synthesis I: All Six Physical Pillars Across `E0–E690`

| Pillar | Works / Established (`E0–E690`) | Walls / Refuted Ideas | Key Numbers & Open Inputs (`E700+`) |
|---|---|---|---|
| **1. Electron Mass & 3 Families** | Jackiw–Rebbi zero mode ($m=M_0 e^{-M_0 d}$, `E290`); Goldberger–Wise 5D locks $v/M_P=2\times 10^{-17}$ & $m_e=10^{-23}M_P$ from $(0.338, 0.831, 3.0)$ (`E660`); 1-gen $\mathbb{C}\otimes\mathbb{O}$ charges $[0,1/3,2/3,1]$ (`E650`). | Compton wall kills bags (`E191`), knots (`E220`), loops (`E245`), clouds (`E267`), holes (`E430`); even ring misses $\tau$ $-18564\sigma$ (`E173`); Kitaev `17:9` $3.5\sigma$ off (`E510`); Koide RG attractor refuted (`E660`); pure $\mathfrak{so}(8)$ fails 3-gen $U(1)_Y$ (`E690`). | $e$-folds `51.53, 46.20, 43.37`; $Q=0.6666645$, $u^2=2$ to $1.5\times 10^{-5}$. **Open:** origin of $u^2=2$, $c_L=0.831$, 3 families in $\mathbb{C}\otimes\mathbb{H}\otimes\mathbb{O}$. |
| **2. Vacuum EOS ($P=-\rho$) & $\Lambda$** | Grain creation ($E=\epsilon N, V=\ell N \implies P=-dE/dV=-\rho$, `E500`); Lorentz boost gives $w=-1$ in B; MIT bags carry $99.9\%$ atomic mass ($M=4BV$, `E190`). | Stretched Morse crystal $P=-0.007\rho$ (`E500`); zero-point $w=+1.5$; $q$-theory leaves dust $q=+0.50$ (`E200`); all 7 dynamical everpresent-$\Lambda$ & holographic variants fail SN+DESI by $\Delta\chi^2 \sim 800\text{--}1000$ (`E250–E306`). | $\Lambda_{\text{obs}}\sqrt{V} = 0.72$ (cosmic age$^2$); B ripple $\alpha \lesssim 0.01\text{--}0.03$. **Open:** grain creation rule, $\Lambda \approx 2.85\times 10^{-122}$, why small $\Lambda_0 > 0$. |
| **3. Gravity, Horizons, DM, & $a_0$** | ADM flow+lapse+texture reproduces GR (`E60`); random Voronoi passes isotropy `<0.5%` & Crab $a\le 43\,\ell_P$ (`E59`); KSS $\eta/s=1/(4\pi)$ (`E410`); curved Schw/dS $m^4$ causal sets pass (`E670`). | Conserved fluid (`E55`), pure $(\rho,\mathbf{v})$ GWs (`E56`), fast BH bounce (`E66`, `E68`), resonance/stirring (`E210–E211`), SPARC flow (`E370`), timescape (`E460`), & horizon $1/(2\pi)$ for $a_0$ (`E530`) all fail. | RAR `0.133 dex` vs.\ $a_0=cH_0/(2\pi)$; $c_2 < 0.004$ (`E324`). **Open:** wide-box $2\times$ GR bending (`E670`); DM without ad-hoc `2–7 eV` sector (`E390`). |
| **4. 3+1D, Chirality, & Gauge Strengths** | $\mathrm{SO}(3)$ $4\pi$ (`300/300`) & $e\times m$ braids (`2000/2000`, `E427`); smoothed 3+1D Weyl $\langle\sigma_z\rangle \to -0.968$ & $\mathrm{SU}(2)$ $3.7\times 10^{-16}$ (`E680`); $\mathrm{U}(n_c)$ & $Z_6$ (`E334`); flux $K\langle n^2\rangle=0.667$ (`E333`). | Grow-relax & Maxwell $z=6$ stay 4D (`E590`); BD tempering freezes into height-2 layers ($14.1$ vs.\ $30.4$, `E475`); Sakharov induced couplings fail (`E332`); bare 1st-order causal Weyl flips sign (`E650`). | 2-loop Planck $1/\alpha_{1,2,3} = 33.1, 49.2, 52.9$ ($55.1$ raw $Y$); $1/\alpha_G=53$. **Open:** dynamical 4D selection, parity origin, why $1/\alpha\sim 52$ & $N_c=3$. |
| **5. Quantum Foundations & Time** | Page–Wootters $4\times 10^{-16}$, DE421 $2.3\times 10^{-9}$, Tolman $N^{-1.000}$ (`E230–E235`); FPUT $\tau \propto \epsilon^{-1.3}$ (`E471`); covariant SJ QFT `0.00` microcausality & Bell $2.828427$ (`E640`). | Classical 3D Madelung fails Wallstrom, $4\pi$ ($9.1\sigma$), Bell ($22.6\sigma$, `E110`); pilot-wave flow needed preferred frame (`E203`, superseded by `E640` for covariant QFT). | Clock bounds $10^{6}\text{--}10^{13}\times$ sharper than causal $N^{-0.27}$; 3+1D SSEE $\alpha=1.02$ at $N=1000$ (`E640`). **Open:** covariant collapse; high-$N$ SSEE $\alpha\to 0.50$. |
| **6. Cosmic Rays & Reach** | `E600` + `E630–E631` full CMB+EBL+URB+nuclear cascades show GDR cancels LIV ($\le 4\times 10^{-17}$); Cand.\ A tracks GR on Auger mixed `S1`. | Early `E141` $50\times$ proton boost (needs $\kappa < 6\times 10^{-6}$); `E581` $10^{-10}$ total photon silence (`E600`); $\ge 20\%\,\mathrm{H}$ mixes (`S2`) violate Auger $S(60\text{--}100)$ & $X_{\max}$ (`E631`). | Other grain probes sit $14\text{--}95$ orders below reach (`E140, E204`). **Open:** AugerPrime & GRAND200k top-end proton fraction. |

### Master Synthesis II: Candidate A vs. Candidate B at `E690`

| Criterion | Candidate A (Rest-Frame Spatial Substrate) | Candidate B (3+1D Lorentz-Invariant Causal Set) |
|---|---|---|
| **Micro-ontology** | Discrete Voronoi / spatial cells with preferred rest slicing | Locally finite Poisson-sprinkled spacetime poset ($p=0.61$ frame-free, `E80`) |
| **Lorentz cost** | Severe: 1-loop leaks ($\ge 10^{-4}\text{--}10^{-2}$, `E160`) force $\le 10^{-23}$ speed & $<2.4\times 10^{-25}$ spin tuning | Preserved statistically by Poisson symmetry; no preferred time label |
| **Scalar & $\lambda\phi^3$** | Lattice Maxwell $c=1.000$; subluminal $\eta_\gamma=-0.67$ at $3.15\,\ell_P$ (`E141`) | Johnston $K_m$: exact $m=0$, $s^2 \propto m^{3.86\text{--}4.02}$ (`E610`), smooth $\lambda\phi^3$ ($t^{1.0\text{--}1.75}$) |
| **Dirac, Weyl, & EM** | Natural lattice gauge modes, subject to fermion doubling | 2nd Dirac ($\le 1.4\times 10^{-3}$ spin, `E620`), Weyl $\langle\sigma_z\rangle \to -0.968$ (`E680`), $\mathrm{SU}(2)$+Higgs $3.7\times 10^{-16}$ |
| **Curved gravity** | ADM matches GR ($\lambda=1, c_2\le 0.004$); Voronoi area law passes (`E59`) | Curved Schw/dS $m^4$ ($3.88/3.91$) & Shapiro pass (`E670`); narrow-box bending at $20\%$ GR ($3.7\sigma$) |
| **Quantum & Bell** | Supports Madelung/pilot-wave relaxation via preferred frame (`E203`) | Covariant SJ QFT (`E640`): `0.00` microcausality, `[qA,qB]=0`, Bell `2.828427` with zero frame |
| **Dark energy $\Lambda$** | Constant $\Lambda_0$ input ($\rho+P=0$ vacuum state) | $1/\sqrt{V}$ matches age$^2$ (`0.72`), dynamics killed ($\Delta\chi^2\sim 10^3$); constant $\Lambda_0 \pm 1\%$ ripple |
| **Standing at `E690`** | Unexcluded on Auger `S1` only at $10^{-23}\text{--}10^{-25}$ tuning | **Leading candidate**, clearing flat/curved QFT, $\mathrm{SU}(2)$, Weyl, & covariant Bell tests |

### Master Synthesis III: Audited Cross-Links A–E (`E550–E690`)

| Link | Connects | Formula, Mechanism, & Caveat | Status |
|---|---|---|---|
| **A** | Electron lightness + Weak chirality | One Jackiw–Rebbi wall suppresses $m_e \propto e^{-0.8D}$ and leaks $\epsilon_R = K(m/M)^2$, predicting $\epsilon_\tau:\epsilon_\mu:\epsilon_e = 1.2\times 10^7:4.3\times 10^4:1$ ($M > 0.1\text{--}2.5\,\mathrm{TeV}$); $K$ non-universal (`E560`). | Consistent toy bound (`E660` gives `2.1e-3`) |
| **B** | Layered 5th dim in `E290, E520, E650` | `E650/E680` proved 3+1D causal sets generate $\langle\sigma_z\rangle \to -0.968$ without Kaplan's 4th spatial axis; `E475` layers are time-like. | Bypassed for chirality; open for hierarchy |
| **C** | Dark energy $\Lambda$ & Galactic $a_0$ | $a_0 = cH_0/(2\pi)$ vs. $cH_\Lambda/(2\pi)$ (`1.21x` vs `1.13x` spread); $\rho(a_0)/\rho_\Lambda = 1/(12\pi^2\Omega_\Lambda) = 1.2\%$ restates the same input. | Lowers input count; derives neither |
| **D** | $\ln(M_P/m_e)=51.5$ vs. $1/\alpha_G=53.0$ | Random log-uniform draws of 4 logs land within $4\%$ in $32\%$ of trials (`1.6` bits vs. `E336` 10/25-bit rule). | **Killed as a clue** (`r555`) |
| **E** | Creation $P=-\rho$ vs. Parity input | Creation yields $w=-1$ (`E500`), whereas symmetric causal sets are mirror-blind (`E520`); A has orientation but pays $P=0$. | Trade-off; no free winner |

---

## 8. Candidate A Under Multi-Background UHECR & IceCube Data (`E581, E600, E630–E631`)

### Calculation 9: Head-On Photo-Pion Threshold Shift vs. Nuclear GDR Cancellation
Under $E_i(p) = \sqrt{m_i^2 + p^2 + (\kappa_i \eta_\gamma / E_P^2) p^4}$ ($\eta_\gamma = -0.67$, $\kappa_\gamma = 1$, $\kappa_p = \kappa_\pi = \kappa \in [0, 0.3]$, additive nucleons $\delta_A = \delta_N/A^2$):
1. **EBL Restores Pure-Proton Photons ([`E600`](experiments/E600_uhecr_multibg/E600_uhecr_multibg_cascade.md)):** In photo-pion $p+\gamma_{\text{bg}}\to p'+\pi^0$, $\omega_{\text{th}}$ shifts up by $\frac{\kappa|\eta_\gamma|E_p^3}{4E_P^2}[1-(1-y)^3-y^3]$, suppressing CMB GZK losses above $10^{19}\,\mathrm{eV}$. However, high-energy optical/IR EBL photons overcome the barrier in 84-bin ($10^{14}\text{--}10^{21}\,\mathrm{eV}, z=2\to 0$) Boltzmann transport, sustaining $B_{\text{full}}(>10\,\mathrm{EeV}) = 13.0\text{--}20.1$ (`m=0`) and `73.7–107` (`m=3`) — refuting `E581`'s `1e-10` silence — while pure-proton GZK disappears (`S_GZK(60)=3.0–7.4`).
2. **Exact GDR Cancellation in Nuclei ([`E630`](experiments/E630_mixed_auger/E630_mixed_auger_neutrinos.md)–[`E631`](experiments/E631_auger_matched_neutrinos/PREREG.md)):** During additive nuclear fragmentation $A+\gamma\to (A-1)+N$ ($p_{A-1}=\frac{A-1}{A}p_A, p_N=\frac{1}{A}p_A$, $\delta_A = \delta_N/A^2$):
   $$\Delta_{\text{LIV}} = \frac{\delta_N p_A^3}{2}\left[\frac{1}{A^2} - \frac{(A-1)^3}{(A-1)^2 A^3} - \frac{1}{A^3}\right] \equiv 0 \quad (\le 4.2\times 10^{-17}\text{ in 60-digit \texttt{mpmath}!}).$$
   *(Transparency note: `E630` initially failed GR Control 4 with `gamma_HE=+1.0`; `E631` pre-registered Auger's combined-fit slope `gamma_HE=-1.0`.)* On Auger rigidity-limited mixed `S1`, Candidate A tracks GR (`S(60)=0.881..0.885` vs Auger `0.611`), staying **unexcluded** at $10^{-23}\text{--}10^{-25}$ tuning, whereas `>= 20% H` mixes (`S2`) violate Auger `S(100)=0.70–1.17` vs `0.209` and `Xmax` while suppressing `1 EeV` neutrinos `17–55x` below GR.

**Figure 31 — [Early `E141` Pure-Proton UHE Photon Threshold](WRITEUP/preprint/v2/figs/f4_uhe.png):** Idealized CMB-only threshold shift when hadrons carry zero LIV.

![f4](WRITEUP/preprint/v2/figs/f4_uhe.png)

**Figure 32 — [`E600` (`r605`): Full Multi-Background UHECR Transport](experiments/E600_uhecr_multibg/r605_uhecr_transport.png):** Proves EBL sustains $B_{\text{full}} = 13\text{--}107$, refuting `E581`'s $10^{-10}$ total silence.

![E600](experiments/E600_uhecr_multibg/r605_uhecr_transport.png)

**Figure 33 — [`E631` (`r636`): Auger Mixed-Composition & IceCube 12.6-Year Neutrinos](experiments/E631_auger_matched_neutrinos/r636_auger_matched_neutrinos.png):** Confirms GDR cancellation leaves Candidate A tracking GR on `S1` while ruling out `>= 20% H` mixes (`S2`).

![E631](experiments/E631_auger_matched_neutrinos/r636_auger_matched_neutrinos.png)

---

## 9. Candidate B in 3+1D: GPU QFT, Weyl Chirality, Curved Gravity, and Covariant QM (`E610–E680`)

### Calculation 10: Johnston Resolvent $K_m$, $m^4$ Scaling, 2nd-Order Dirac/Weyl, & $\mathrm{SU}(2)$ Links (`E610–E680`)
1. **Massive Resolvent & `m^4` Cancellation ([`E610`](experiments/E610_causal_set_3plus1d/E610_causal_set_3plus1d.md)):** Using strict link matrix $L_0$ and $K_0 = G_0/\rho = \frac{1}{2\pi\sqrt{\rho}} L_0$, solving $\phi = \phi_0 - m^2 K_m\phi_0$ where $K_m = K_0(I + m^2 K_0)^{-1}$ on 20 CUDA seeds ($N\approx 21{,}700\text{--}31{,}470$) proves localized variance obeys **$s^2 \propto m^{4.016\text{--}4.022}$** (retiring `E340 M2`'s $m^2$ blow-up), $\lambda\phi^3$ grows smoothly as $t^{0.99\text{--}1.75}$ (retiring `E82`), and swerve shows zero positive broadening above $O(s_{\max})$ UV damping.
2. **Spin-1 EM, 2nd-Order Dirac, Intrinsic 3+1D Weyl, & $\mathrm{SU}(2)$+Higgs ([`E620`](experiments/E620_spin1_spin_half/E620_spin1_spin_half.md), [`E650`](experiments/E650_weyl_and_octonions/E650_weyl_and_octonions.md), [`E680`](experiments/E680_highN_and_higgs_su2/E680_highN_and_higgs_su2.md)):** 2nd-order Dirac $\psi = \psi_0 - m^2 K_N\psi$ holds spin ($\le 1.4\times 10^{-3}$) and $m^{4.022}$ while 1st-order $\delta'(s^2)$ links fail ($m^{2.01}$). Intrinsic left-handed Weyl $i(\partial_t + \boldsymbol{\sigma}\cdot\nabla)K_0$ converges cleanly across $N=2048\to 12{,}288$ ($\langle\sigma_z\rangle: -0.8325 \to -0.9569$ shrinking / $-0.9676$ fixed; $s^2 \propto N^{-0.47}$) without a 5th dimension; `EM_A` ($N^{-0.24}$) & `EM_EB` ($N^{-0.27}$) decay monotonically; and local $\mathrm{SU}(2)$ parallel links $U_{xy}$ hold pure-gauge invariance ($3.74\times 10^{-16}$) and Higgs `m=yv` $m^{3.93}$ cancellation.
3. **Curved Schwarzschild & de Sitter (`E670`):** $\sqrt{-g}$ sprinklings ($N=5120$) preserve curved $m^4$ (`3.86/3.88/3.91`) and Shapiro coordinate speed (`0.648 -> 0.871 -> 1.119`), with narrow-box deflection at $3.7\sigma$ (`20%` of wide GR due to $L_0$ diffraction).

### Calculation 11: Covariant Sorkin–Johnston QFT (`E640`) Overturning `E203`
Forming Pauli–Jordan $\Delta = G_R - G_R^T$ and projecting onto positive eigenvalues of $i\Delta = \sum_k \lambda_k v_k v_k^\dagger$ yields Wightman matrix $W_{\text{SJ}} = \sum_{\lambda_k > 0} \lambda_k v_k v_k^\dagger$. Across 20 seeds in 1+1D ($N=512$) and 3+1D ($N=800$) for bare, massive ($m=2.0$), smeared ($N_s=10$), and Dirac $K_N$ propagators, `max|Delta_sp| = 0.00e+00`, CCR error is `~3e-15`, `[qA,qB] = 0.00e+00`, and Fock Bell reaches **$S = 2\sqrt{2} = 2.828427$** with **zero preferred slicing** (retiring `E203` for covariant QFT, while collapse and large-$N$ SSEE stay open).

**Figure 34 — [`E610` (`r616`): 3+1D Massive Scalar & $\lambda\phi^3$ Scaling](experiments/E610_causal_set_3plus1d/r616_clean_scaling.png):** Clean separation of deterministic bias vs.\ stochastic $m^{3.94\text{--}4.02}$ scaling and power-law $\lambda\phi^3$.

![E610](experiments/E610_causal_set_3plus1d/r616_clean_scaling.png)

**Figure 35 — [`E620` (`r625`): 3+1D Spin-1 EM & Spin-1/2 Dirac](experiments/E620_spin1_spin_half/r625_spin1_spin_half.png):** 2nd-order Dirac (`m^{4.02}`) vs.\ noisy 1st-order $\delta'(s^2)$ (`m^{2.01}`) and EM probe averaging.

![E620](experiments/E620_spin1_spin_half/r625_spin1_spin_half.png)

**Figure 36 — [`E203` (`r208`): Pilot-Wave Born Relaxation](research/figures/r208_quantum_relaxation_born_rule_overview.png):** Bohmian $H$-relaxation ($10\text{--}115\times$) requiring a preferred slicing.

![E203](research/figures/r208_quantum_relaxation_born_rule_overview.png)

**Figure 37 — [`E640` (`r645`): Covariant Sorkin–Johnston Causal-Set QFT](experiments/E640_sj_quantum_mechanics/r645_sj_bell_microcausality.png):** Exact `0.00` microcausality, foliation independence, and Bell `2.828427` with zero preferred slicing.

![E640](experiments/E640_sj_quantum_mechanics/r645_sj_bell_microcausality.png)

**Figure 38 — [`E650` (`r655`): Intrinsic 3+1D Weyl Chirality & Octonion Charges](experiments/E650_weyl_and_octonions/r655_weyl_and_octonions.png):** Weyl helicity on $N=4096$ causal sets alongside exact $\mathbb{C}\otimes\mathbb{O}$ `Cl(6)` electric charges.

![E650](experiments/E650_weyl_and_octonions/r655_weyl_and_octonions.png)

**Figure 39 — [`E680` (`r685`): Continuum Scaling ($N=2048\to 12{,}288$) & `SU(2)`+Higgs](experiments/E680_highN_and_higgs_su2/r685_highN_and_higgs_su2.png):** Weyl $\langle\sigma_z\rangle \to -0.968$ ($N^{-0.47}$), EM variance decay, and `3.74e-16` local `SU(2)` covariance.

![E680](experiments/E680_highN_and_higgs_su2/r685_highN_and_higgs_su2.png)

**Figure 40 — [`E670` (`r675`): Curved Schwarzschild & de Sitter Causal Sets](experiments/E670_curved_spacetime_causal_set/r675_curved_spacetime_causal_set.png):** Curved $m^4$, Shapiro slowdown, and narrow-box gravitational light deflection ($3.7\sigma$).

![E670](experiments/E670_curved_spacetime_causal_set/r675_curved_spacetime_causal_set.png)

---

## 10. Forces, Division Algebras ($\mathbb{C}\otimes\mathbb{O}$), and `Spin(8)` Triality (`E330–E337, E650, E690`)

### Calculation 12: Gauge Running, Witt Ideals in $\mathbb{C}\otimes\mathbb{O}$, and `Spin(8)` Triality Obstruction
1. **2-Loop SM Running & Flux Channels (`E330–E337, E650`):** Two-loop running to $M_P$ gives $(33.05, 49.15, 52.90)$ in GUT $5/3$ normalization, or $(55.08, 49.15, 52.90)$ in raw $Y$ (`E650`), while Sakharov induced couplings fail (`E332`) and integer-flux graphs obey $K\langle n^2\rangle = 0.667$ (`E333`).
2. **One Generation from $\mathbb{C}\otimes\mathbb{O}$ `Cl(6)` (`E650 Part B`):** Real $8\times 8$ octonion left-multiplication operators $L_a$ satisfy `Cl(7)` (`0.00e+00`) and generate rank-64 $\mathbb{C}\ell(6)$. Defining isotropic Witt ladders $\alpha_j = \frac{1}{2}(-e_j + i e_{j+3})$ yields rank-8 `SU(3)_c` and number operator $Q = \frac{1}{3}\sum_{j=1}^3 \alpha_j^\dagger \alpha_j$ with **exact spectrum `[0, 1/3, 1/3, 1/3, 2/3, 2/3, 2/3, 1]`** (`0.00e+00`).
3. **Three-Generation `Spin(8)` Triality Obstruction ([`E690`](experiments/E690_triality_3gen_audit/E690_triality_3gen_audit.md)):** Solving $C(uv) = A(u)v + uB(v)$ across $\mathfrak{so}(8)^3$ yields `dim 28`, $\mathfrak{g}_2$ (`14`), and `SU(3)_c` (`8`, `2.27e-16`) acting identically on $(\Psi_+, \Psi_-, V)$, **but the 2D centralizer of `SU(3)_c` inside $\mathfrak{so}(8)$ assigns `(+-1/2, +-1/6)` to $(\Psi_+, \Psi_-)$ vs `(0, +-1/3)` to $V$**. Pure $\mathfrak{so}(8)$ triality cannot yield three identical chiral SM generations without external $\mathbb{C}\otimes\mathbb{H}$ electroweak embedding.

**Figure 41 — [`E331` (`r336`): Proton-Scale Force Strengths & 2-Loop Planck Running](research/figures/r336_strengths_of_the_forces_overview.png):** Explains gravity's $(m_p/M_P)^2 = 6\times 10^{-39}$ hierarchy from $1/\alpha_3(M_P)=53.02$ via QCD dimensional transmutation.

![E331 Force Strengths](research/figures/r336_strengths_of_the_forces_overview.png)

---

## 11. Formal Theorems (`1–10m`) & Exhaustive Master Ledger (*USRT v1* to `E690`)

- **Core Proved / Computed Theorems (`research/THEORY_CURRENT.md` §5):** **1–4:** No steady conserved barotropic fluid or $(\rho,\mathbf{v})$ medium carries gravity + transverse $+/\times$ GWs (`E55–56`). **5–6a:** Flow & lapse eliminate 4 texture modes; synchronous clocks create ghosts (`E60`); flat-slice river gravity holds iff $\lambda=1$ (`E150`). **7–8:** Trapped relativistic waves satisfy $E=mc^2$ (`E61`); volume cap bounces collapse at $\rho_c$ (`E64`). **9–10a:** Rest frames cost $10^{-23}$ tuning (`E80`); Voronoi finite-volume isotropy rescues Jacobson (`E59`); two masses require $0.9\text{--}6\%$ tensor strain (`E151`). **10b–10d:** Vacuum bags obey $M=4BV$ & weight=inertia only if $\rho+P=0$ (`E190–193`). **10e–10f:** Anomaly thirds tie to $N_c=3$ & $Z_3$ locks (`E201`). **10g–10h:** $q$-theory averages to dust ($q=+0.50$, `E200`); Klein–Gordon turns GW memory into $J_0 \to e^{-\mu r}$ (`E204`). **10i–10m:** Compton Wall $Mc^2 R \ge \kappa\hbar c$ kills 5 lepton models (`E271`); Fourier $u \le 1$ characterizes even $Z_3$ rings (`E173, E272`); Jackiw–Rebbi gives $m=M_0 e^{-M_0 d}$ (`E290`); seesaw shifts Koide (`E294`); ten $u^2=2$ geometric faces collapse to one identity (`E280–287`).

| Mechanism / Block | Final Verdict | Quantitative Reason Kept or Refuted |
|---|---|---|
| *USRT v1* HCP crystal, cavitation & fits | **Refuted (`E0`)** | 17–33% anisotropy, gapless $4.29\,\mathrm{eV}$ longitudinal mode, `7.2/28.8` circular $c$, $42\text{--}5523\sigma$ mass fits, $S=0$ Bell slip. |
| Fluid Stages 1–5 (`E45–E49`), conserved fluid, & $(\rho,\mathbf{v})$ | **Refuted (`E50–56`)** | Star push $-2\times$; $c_s^2=-0.988$ slow-roll instability; $E<cP$ solitons; river sink burns $3.5\times 10^{90}\,M_\oplus/\mathrm{s}$; zero $+/\times$ GWs. |
| Undragged rivers, no-swirl, global clocks, elastic space | **Refuted (`E58, E60, E150`)** | $1.37\times$ lunar anomaly; GP-B $5.2\sigma$; synchronous ghost scalar; shear modulus $<10^{10}\,\mathrm{Pa}$. |
| BH hidden white holes, fast bounce, crystal link cap | **Refuted (`E62, E65–68`)** | Dark shadows; reversal off $19$ orders; inner Cauchy mass inflation $\sim 3\times 10^{-57}\,\mathrm{s}$; crystal cap varies $4\times$. |
| Cosmic stirring, Bjerknes resonance, SPARC flow, $a_0$ horizon, timescape | **Refuted (`E210–11, E370, E460, E530`)** | Events $12\%$ CMB; tired light $124\sigma$; Sun loses mass in $15\,\mathrm{yr}$; misses `137/153` SPARC galaxies; timescape $+6.4\,\chi^2$; no $1/(2\pi)$ horizon rule. |
| Confined leptons (bags, knots, strings, grain clouds, holes) | **Refuted (`E271`)** | Compton wall ($MR \ge \kappa\hbar c$) misses $R_e$ by $2.7\times 10^6\times$; Hopfion action $\le 7\times 10^{-7}\hbar$; neutrino bag $10^{13}\times$. |
| Fold rings, Ising $E_8$, Casimir loop, Arnold/Kitaev `17:9` | **Refuted (`E170–174, E431–510`)** | Tau $-18564\sigma$; $10^{40}$ fields; cubic sound `19.5` bits; Kitaev `17:9` $3.5\sigma$ off; quarks $P=0.39$. |
| Dynamical everpresent $\Lambda$, $q$-theory, Sakharov couplings, Koide RG | **Refuted (`E200, E252, E332, E660`)** | Fixed era fraction `0.93–0.99`; SN+DESI $\Delta\chi^2 \sim 800\text{--}1000$; $q=+0.50$; unmatched cutoffs; 400 UV starts std $0.1920$. |
| Chemical analogies, Vedic numbers, `51.5 vs 53`, $85\,\mu\mathrm{m}$, grow-relax | **Refuted (`E318, E540–590`)** | Dispersion $10^{27}\times$; Vedic off $4\text{--}83$ orders; `51.5 vs 53` $32\%$; Eöt-Wash `<38.6 um`; PCA `[3.9,3.9,3.8,3.7]` flat in 4D. |
| `E581` UHE total photon silence & $\mathfrak{so}(8)$-only 3-gen `U(1)_Y` | **Refuted (`E600, E690`)** | EBL restores $B_{\text{full}}=13\text{--}107$; $\Psi_{+,-}$ vs $V$ centralizer charges mismatch (`+-1/2,+-1/6` vs `0,+-1/3`). |
| ADM GR dictionary, FPUT arrow, Voronoi Jacobson, KSS | **Exact / Computed (`E59, E60, E410`)** | $\lambda=1$ identity; FPUT $\tau\propto\epsilon^{-1.3}$; `<0.5%` Voronoi isotropy ($a\le 43\,\ell_P$); KSS $\eta/s=1/(4\pi)$. |
| Relational time & grain-creation $P=-\rho$ | **Exact (`E230–235, E500`)** | DE421 $2.3\times 10^{-9}$; WdW $4\times 10^{-16}$; Tolman $N^{-1.000}$; $E=\epsilon N, V=\ell N \implies P=-\rho$. |
| MIT bag hadrons, QCD Regge tubes, Spin-1/2 braids, GW 5D, $\mathbb{C}\otimes\mathbb{O}$ | **Computed / Exact (`E190, E243, E420, E650, E660`)** | $M=4BV$, $\sigma=0.184\,\mathrm{GeV}^2$, $4\pi$ `300/300`, $e\times m$ `2000/2000`, GW $(0.338, 0.831, 3.0) \to 10^{-23}M_P$, `Cl(6)` `[0,1/3x3,2/3x3,1]`. |
| Candidate A vs. Auger mixed `S1` & Candidate B 3+1D GPU + SJ QFT | **Alive / Leading (`E610–E680`)** | `S1` matches GR ($10^{-23}$ tuning cost); B clears flat/curved $m^4$, $\lambda\phi^3$, Dirac, Weyl ($-0.968$), `SU(2)`, SJ Bell ($2.828427$). |
| Wide-aperture $2\times$ GR bending, 4D BD emergence, SSEE, collapse, 3 gens, $u^2=2$, $1/\alpha$, $\Lambda$ | **Open (`E700+`)** | Narrow-box 20% deflection; BD height-2 freezing; $\alpha_{\text{SSEE}}=1.02$; $\mathbb{C}\otimes\mathbb{H}\otimes\mathbb{O}$ & bedrock SM/$\Lambda$ values. |

---

## 12. References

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
19. M. A. Levin, X.-G. Wen, Phys. Rev. B **71**, 045110 (2005); Rev. Mod. Phys. **77**, 871 (2005).
20. D. N. Page, W. K. Wootters, Phys. Rev. D **27**, 2885 (1983); J. Barbour, *The End of Time* (1999).
21. E. Kröner (1980); H. Kleinert, Ann. Phys. (Leipzig) **44**, 117 (1987); R. Jackiw, C. Rebbi, Phys. Rev. D **13**, 3398 (1976); D. B. Kaplan, Phys. Lett. B **288**, 342 (1992).
