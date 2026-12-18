# Space as a Medium? Complete Two-Month Investigation, Formulations, Refutations, and Open Frontiers (`E0–E690`)

**Author:** Shivam Prajapati — Independent Researcher (BSc in Computer Science, University of Prince Edward Island, Canada)  
**AI Research Collaboration:** Iterative formulation, coding, and auditing carried out with Claude (Anthropic) and Gemini (Google) under the author's direction, review, and questioning  
**Milestone:** Complete end-to-end record through `E690` (18 December 2026)  
**Status:** Public working archive & technical report (not peer-reviewed; negative and null outcomes reported alongside surviving models)

---

## Abstract

This report documents two months of systematic theoretical and computational tests (`E0–E690`) exploring whether space acts as a physical medium whose motion, pressure, or discrete structure generates gravity, elementary particles, quantum behavior, and cosmic expansion. Beginning from an early Unified Substrate Reality Theory (`USRT v1`) audited in `E0` and `E50`, the programme replaced speculative number fits with falsifiable calculations in general relativity, horizon thermodynamics, cosmic-ray propagation, 3+1D causal-set field theory, algebraic particle physics, and quantum foundations.

Around forty specific mechanisms failed confrontation with consistency theorems or data — including simple fluid gravity, superfluid-dent gravity, cubic-lattice substrates, galaxy rotation curves from medium flow, confined-energy lepton models ("Compton wall"), knot-mass models, dynamically growing everpresent dark energy, Koide RG attractors, and UHECR total photon silence. Two micro-structural pictures survived: **Candidate A** (a spatial substrate with a rest frame) and **Candidate B** (a Lorentz-invariant causal set). Across the late stress tests (`E600–E690`), Candidate A remains unexcluded by Pierre Auger mixed-composition data and IceCube neutrino limits only at steep Lorentz-tuning costs (`~10^-23`), while Candidate B passes 3+1D GPU tests for massive scalars (`s^2 ~ m^{3.86..4.02}`), `lambda phi^3` self-interactions, 2nd-order Dirac fermions, continuum-convergent Weyl chirality (`<sigma_z> -> -0.968`, `s^2 ~ N^-0.47`), Maxwell `A^mu` propagation, local `SU(2)`+Higgs links (`3.74e-16`), curved Schwarzschild/de Sitter `m^4` stability, and covariant Sorkin–Johnston microcausality (`0.00e+00`) without a preferred frame. Three deep Standard Model and quantum-gravity inputs remain unresolved here as in physics at large: why there are three fermion generations, why Koide's $u^2 = 2$ relation holds, and what fixes `1/alpha ~ 52`, `Lambda`, and `3+1` dimensions.

---

## 1. Origin of the Project and How It Was Carried Out

### 1.1 Background and Motivation
The project began outside academia with a straightforward physical question: *if nothing in nature is truly magic, could "empty space" be an actual medium, and could gravity, mass, light, and quantum behavior be emergent effects inside it?*

Without formal graduate training in general relativity or quantum field theory, I used AI assistants (Claude and Gemini) as mathematical and programming collaborators across October–December 2026. The working loop was never "ask for a theory and accept it":
1. Formulate a physical intuition or speculative mechanism (from fluid wells and whirlpools to knots, domain walls, and philosophical analogies).
2. Translate the idea into explicit equations and runnable Python/PyTorch scripts.
3. Run controls against textbook physics and real data (Planck, DESI DR2, Pantheon+, Pierre Auger, IceCube, SPARC, PDG, MEG II, MICROSCOPE, Eot-Wash).
4. Kill ideas publicly whenever they conflicted with conservation laws, bounds, or symmetry, and keep the failed trail on record.

```mermaid
flowchart TD
    S["Initial Intuition: Space as a Fluid Medium (USRT v1)"] --> A["E0 & E50 Independent Audits: Separate GR Rewrite from Bad Fits"]
    A --> F["Fluid & Simple Lattice Models (E52-E60, E150, E370): Ruled Out"]
    A --> H["Horizon Thermodynamics & ADM Gravity (E59, E60, E90, E410): Exact Equivalence / Duality"]
    H --> Split{"Microstructure Split (E80-E82)"}
    Split -->|"Rest-frame grain"| CandA["Candidate A: Spatial Substrate"]
    Split -->|"Lorentz-invariant poset"| CandB["Candidate B: Causal Set"]
    CandA --> UHE["E141, E360, E581, E600, E630-E631: Auger & IceCube Tests"]
    CandB --> QFT3D["E180-E184, E610-E680: 3+1D GPU Scalar, Dirac, Weyl, EM, SU(2)+Higgs, SJ QM, Curved"]
    F --> Wall["Compton Wall & Matter Tests (E190-E295, E660, E690)"]
```

---

## 2. Gravity, Horizons, and Why Ordinary Fluids Fail (`E52–E68, E90, E150, E210–E211, E370, E410`)

### 2.1 General Relativity in "Medium Words" (`E60, E150`)
In the 3+1 Arnowitt–Deser–Misner (ADM) decomposition of General Relativity (`E60`), the spacetime line element is:
$$ds^2 = -N^2 c^2\,dt^2 + h_{ij}\,(dx^i + N^i\,dt)(dx^j + N^j\,dt).$$

Reading these geometric fields in medium language gives an **exact** dictionary for every solution of GR (`E60`):
- **Shift vector $N^i$** $\leftrightarrow$ *flow* of space (e.g., for Painlevé–Gullstrand Schwarzschild, radial inflow $v(r) = c\sqrt{r_s/r}$ with $N=1, h_{ij}=\delta_{ij}$, so outgoing light moves at $dr/dt = c - v(r)$ and freezes at $r = r_s = 2GM/c^2$).
- **Lapse $N$** $\leftrightarrow$ local *clock rate* / refractive wave speed.
- **Spatial metric $h_{ij}$** $\leftrightarrow$ strain-like *texture* carrying gravitational waves.

Because this dictionary *is* General Relativity rewritten, matching Solar System or pulsar tests is consistency, not evidence for a physical medium. The genuinely informative constraints extracted by testing medium modifications against GR (`E55, E56, E60, E150, E410`) are:
1. **Conserved fluids fail (`E55, E56`):** Within steady, barotropic, irrotational, spherical flow, an ordinary conserved fluid cannot generate both a static gravitational potential and transverse gravitational waves (`E55, E56`), and a superfluid density dip gives short-range Yukawa attraction $\propto e^{-\sqrt{2} r/\xi}/r$ (`E0`). In GR's ADM equations, $N$ and $N^i$ are **instantaneous constraint fields**, not propagating fluid modes; only the metric texture $h_{ij}$ propagates dynamically.
2. **One coupling fixed (`lambda = 1`) and flow bound (`E60, E150`):** Gravity-as-flow requires $\lambda = 1$ (gravitational waves travel at $c$), elastic space is excluded (shear modulus bounds, `E150`), and observational tests bound any extra genuinely fluid-like flow to $< 10^{-7}$ of gravity (`E60`), while A's flow-sector cosmological shift $c_2 > 0$ is bounded at $c_2 \lesssim 0.004$ from structure growth (`E324`).
3. **Cosmic stirring & rotation curves fail (`E210–E211, E370`):** Astrophysical events hold only ~12% of CMB energy and cannot generate the CMB or bulk flows (`E210`); naive medium resonance loses orbital energy (`E211`); simple medium flow rules fail galaxy rotation curves against SPARC/RAR/DF2/Bullet Cluster data (`E370`), leaving $a_0 \approx cH_0 / (2\pi) = 1.06 \times 10^{-10}\ \mathrm{m\,s^{-2}}$ an empirical input (`E400, E530`).
4. **Horizon thermodynamics & duality (`E52, E57, E59, E90, E410`):** Jacobson's Clausius relation $\delta Q = T\,dS$ fails isotropy on cubic lattices by 27% (`E52`, and crystal light speed varies 17–33% in `E0`), **passes** on Poisson or hyperuniform random substrates at `< 0.5%` directional variation once cell-geometry couplings avoid $k^4$ Rayleigh scattering (`E59`), and matches Unruh temperatures (`E90`). Fluid and gravity match strictly as a wave-sector *duality* at horizons (`E410–E412`), requiring strong coupling rather than a classical dilute fluid.

---

## 3. Mass, Particles, Strings, and the Compton Wall (`E190–E295, E420–E438, E550–E560, E660`)

### 3.1 Hadrons Work as Vacuum-Pressure Bags; Leptons Fail the Compton Wall
Trapping massless wave energy inside a region of higher vacuum energy density $B$ (`E190–E193`, cross-checked with an independent soliton solver in `E183`) minimizes $E(V) = E_{\text{wave}}(V) + B V$ to give:
$$M = E_{\text{wave}} + B V = 4 B V, \qquad m_{\text{inertial}} = m_{\text{gravitational}}.$$
- **Works for protons & neutrons (`E190, E193`):** Carries ~99.9% of everyday atomic mass and matches established QCD bag physics (`B^{1/4} \sim 145\text{--}200\text{ MeV}`). Crucially, `E192` proved the confining pressure must obey **vacuum-like $\rho + P = 0$**, not a fluid at rest (which breaks weight = inertia by $\ge 50\%$ and violates the equivalence principle by ~12 orders).
- **QCD strings (`E240–E248`):** Twisted flux tubes carry waves at $c$ to `0.2%` (`E241`) and fit real meson Regge trajectories at string tension $\sigma \approx 0.184\ \mathrm{GeV}^2$ (`E243`), whereas pure wave-only lines break into vortices at rate `0.26` (`E246`), string-theory extra dimensions/gravitons fail (`E244`), and Planck-tension cosmic strings are excluded by $6\times 10^7$ (`E247`).
- **One theorem kills five lepton models (`E271`):** Any system that gets its mass by confining energy within radius $R$ obeys $M \gtrsim \hbar c / R$. At collider electron radius bounds ($R \lesssim 10^{-19}\text{ m}$), confined energy weighs at least $2.7 \times 10^6$ times the electron mass (muon `1.3e4x`, tau `790x`). This single Compton wall (`E271`) kills pressure bags (`E191`), classical knots/Hopfions (`E220`, action $\le 7\times 10^{-7}\hbar$), closed strings (`E245`), point-defect grain clouds (`E267`, needing `10^-46` softer stiffness), and classical holes (`E430`).

### 3.2 Protected Zero Modes & Goldberger–Wise Stabilization (`E290–E295, E520, E560, E660`)
The only mechanism tested that clears the Compton wall is a **chiral zero mode trapped on a domain wall** (`E290`, Jackiw–Rebbi / Kaplan), where kinetic, spin, and wall energies cancel (`1/3 + 1/3 - 2/3 = 0`) and two separated walls give exponential overlap:
$$m \sim M_0\,e^{-M_0 d}.$$
In `E560` (random 3D $\times$ 26 layers), this simultaneously produced a light particle and right-handed weak suppression $\epsilon_R = K (m/M)^2$, though prefactor $K$ was non-universal (`~exp(2 kappa w)`), random jitter left a chiral leak floor `~0.4 jitter^2`, and scalar/fermion speeds differed (`0.33–0.69`).

In **`E660`**, testing dynamical stabilization of the hidden thickness $d$ (`E295` open lead) showed:
- Pure 5D 1-loop Casimir balancing bulk tension $\Lambda_5 d$ still needs $\Lambda_5 / M_P^5 = 5.51 \times 10^{-10}$ (radion $m_{\text{rad}} = 4.60 \times 10^{15}\text{ GeV} \gg 4\text{ meV}$, clearing `E293`).
- **Goldberger–Wise warped 5D (`AdS_5`)** with purely $O(1)$ inputs — brane ratio $v_0/v_1 = 3.0$ and bulk scalar mass $m_\Phi / k = 0.338$ ($\epsilon = 0.0286$) — dynamically fixes $kd = 38.44$, generating the weak scale $v_{\text{EW}}/M_P = 2\times 10^{-17}$ ($m_{\text{rad}} \approx 46.0\text{ GeV}$, clearing `E293` and `E560` tau-leak bounds `2.1e-3 < 0.17`). On that exact same warped wall, a bulk fermion parameter $c_L = 0.831$ gives $y_e = 2.94\times 10^{-6}$, hence **$m_e = 10^{-23} M_P$ solely from order-1 bulk parameters (`0.34, 0.83, 3.0`)**.

### 3.3 Why Koide ($u^2 = 2$) Remains Unsolved (`E260–E266, E280–E288, E660`)
Writing charged-lepton square-root masses as $\sqrt{m_k} = a(1 + u\cos(\delta + 2\pi k/3))$, Koide's $Q = \frac{1}{3} + \frac{u^2}{6} = \frac{2}{3}$ holds to $1.5\times 10^{-5}$ ($u^2 = 2$) at pole masses (`E260, E261`). Our searches established:
- Even fold rings fail charged leptons (`E173`, though an open neutrino ring survives at $\sum m_\nu \ge 0.077\text{ eV}$, disfavored by DESI DR2 + CMB $\Lambda$CDM limit `< 0.064 eV`, `E272, E473`).
- Ten algebraic faces of $u^2 = 2$ are one identity (`E280`); ensemble pictures hit `u^2=2` often as averages but at `2.3e-6` per sample (`E281–E283`).
- Recomputing Sumino's 1-loop family-boson cancellation (`E284`) fixed a bug in an older repo script (`1.5 alpha` $\to$ `4 alpha` with window `+-0.44%`), requiring QED-like running (`E285`) and an unexplained protected vacuum surface (`E286–E287`).
- **`E660` Refutation:** Across 400 random hierarchical UV starts (`M_Pl -> M_Z`), RG running does **not** shrink $Q$'s spread (`0.1921 -> 0.1921` SM, `-> 0.1920` high-$y_\tau$) and shifts exact UV Koide off `2/3` (`0.666664 -> 0.641981`). Cubic $Z_3$-circulant Yukawa flows run to `Q = 0.34..0.40` (degenerate) or `1.0` (single heavy), never attracting to `2/3`.

---

## 4. Candidate A Under Real Cosmic-Ray & Neutrino Data (`E140–E141, E360, E581, E600, E630–E631`)

Candidate A models space as a spatial grain with scale $a \approx 3.15\,\ell_P$, yielding subluminal quartic photon dispersion $E_\gamma^2 = p^2 + (\eta_\gamma / E_P^2) p^4$ with $\eta_\gamma = -0.67$ (`E141`). Initially (`E141, E360`), turning off $\gamma\gamma \to e^+e^-$ pair production predicted excess UHE photons above Auger limits if protons were abundant.

`E581` discovered that if hadrons inherit share $\kappa \in [0.03, 0.3]$ of the photon's grain term ($\delta_p = \kappa \delta_\gamma$), CMB photo-pion thresholds jump above $10^{20}\text{ eV}$, collapsing `E581`'s CMB-only photon brightness $B$ to `~1e-10`. However, our full multi-background checks reversed and sharpened this completely:
1. **`E600` (Pure protons, `CMB + Dominguez/FRV EBL + Protheroe–Biermann URB + Bethe–Heitler + 168x168 coupled EM cascade`, $z=2\to 0$):**
   - **Refutes `E581`'s photon silence:** EBL photo-pion keeps photon brightness `B_full(>10 EeV) = 13.0–20.1` (`m=0`) and `73.7–107` (`m=3` SFR), never `< 1.0`.
   - Even so, integrated pure-proton photon fractions stay below Auger's `1.6%` (`>10 EeV`) bound today (`phi_A = 6.4e-4..7.1e-4` for `m=0`, `2.9e-3..3.5e-3` for `m=3`), while the proton GZK cutoff disappears (`S_GZK(60 EeV) = 3.0–7.4`).
2. **`E630–E631` (8-group mixed nuclear chain `Fe -> Ca -> Si -> Ne -> N -> Be -> He -> p` + IceCube 12.6-yr neutrinos):**
   - Exact 60-digit `mpmath` calculation (`Control 1`) proved additive nucleons ($\delta_A = \delta_N / A^2$) cancel the quartic LIV term in Giant Dipole Resonance photodisintegration (`rel_shift <= +4.2e-17` at $10^{21}\text{ eV}$ for `^4He`, `+2.2e-19` for `^56Fe`).
   - *(Transparency note: `E630` initially failed GR Control 4 because `gamma_HE = +1.0` gave `S(60)=0.038`; `E631` pre-registered `gamma_HE = -1.0` to match Auger `PRD 102, 062005`.)*
   - Under Auger's rigidity-limited mixed composition (`S1`, $R_{\text{cut}} = 10^{18.2}\text{ V}$), Candidate A (`kappa = 0..0.3`) matches GR (`S(60) = 0.881 -> 0.885` for `m=3` vs Auger `0.611`), `<ln A>` rises normally (`1.27 -> 2.82 -> 3.32`), `phi(>10 EeV) ~ 4e-14..2.5e-13` (far below `1.6%`), and `1 EeV` all-flavor neutrinos sit at `3.1e-14..1.0e-13 GeV cm^-2 s^-1 sr^-1` (far below IceCube's `1.0e-8` 90% CL).
   - High-rigidity proton mixes (`S2`, `>= 20% H` to `10^20.5 eV`) break against Auger's top-end cutoff (`S(100 EeV) = 0.70–1.17` vs Auger `0.209`) and `Xmax` (`f_p(>40 EeV) = 21.3%–47.8%`), while `kappa >= 0.03` actually *suppresses* `1 EeV` neutrinos `17–55x` below GR (`6.94e-9 -> 1.27e-10..4.15e-10` in pure-proton SFR).

**Verdict on Candidate A:** Unexcluded by current UHECR and neutrino data on heavy-mixed composition, at the cost of `10^-23` Lorentz speed tuning (`E80`), `10^-16..10^-22` one-loop radiative fine-tuning (`E160`), `< 2.4e-25` spin-frame coupling (`E316`), and `c_2 <~ 0.004` (`E324`).

---

## 5. Candidate B on 3+1D Causal Sets (`E81–E82, E180–E184, E250–E306, E470–E476, E610–E680`)

Candidate B models spacetime as a random Poisson causal set at Planck density, eliminating rest-frame Lorentz tunings by symmetry (`E80`). Before `E610`, it was severely limited to 1+1D toys, a massless sourced 3+1D scalar (`E181`), and a worried conjecture (`E340 M2`) that massive fields might scale as `m^2` instead of `m^4`.

### 5.1 What Passed Across 3+1D GPU Causal-Set Tests (`E610, E620, E640, E650, E670, E680`)
Using retarded Green propagators ($K_0 \propto \sqrt{\rho} L_0$, massive $K_m = K_0(I + m^2 K_0)^{-1}$) on CUDA (RTX 3060, 8–20 Poisson seeds per setting):

| Experiment | Regime & Fields Tested | Measured Outcome |
|---|---|---|
| [`E610`](E610/E610_causal_set_3plus1d.md) | 3+1D Massive scalar + $\lambda\phi^3$ + swerve | **Resolves `E340 M2`:** `s^2 ~ m^{4.02}` (no `m^2` blow-up); `lambda phi^3` grows smoothly as `t^{1.0..1.75}` (no `E82` exponential heating); `N_s > 0` adds `O(s_max)` UV-damping lag; no positive swerve at `T=6`. |
| [`E620`](E620/E620_spin1_spin_half.md) | 3+1D Spin-1/2 Dirac & Spin-1 EM | **2nd-order Dirac `K_N` passes** (`m=0` `1.82e-14`, `<Sigma_z>` preserved to `<=1.4e-3`, `v_f=v_ref`, `m^{4.02}`); **1st-order `delta'(s^2)` fails** (`s^2=1.26` at `m=0.10`, `m^{2.01}`). Spin-1 `A^mu` works (`s^2=0.236, v=0.973c`), while `(E,B)` amplifies jitter (`s^2=0.54`). |
| [`E640`](E640/E640_sj_quantum_mechanics.md) | Sorkin–Johnston covariant multi-particle QM (1+1D & 3+1D) | **Overturns `E203` frame objection for QFT:** exact `max|Delta_sp|=0.00e+00` microcausality (vs `5.00e-02` acausal control), exact CCR (`ccr_err ~ 3e-15`), `[qA,qB]=0.00e+00` Tomonaga–Schwinger foliation independence, Fock Bell `2.828427` with no preferred frame. *(Caveat: single-mode vac `E_N=0`, `N=1000` 3+1D SSEE stays volume-like `alpha=1.02`.)* |
| [`E650`](E650/E650_weyl_and_octonions.md) & [`E680`](E680/E680_highN_and_higgs_su2.md) | 3+1D Weyl chirality, `N=2048..12288` scaling, Higgs & `SU(2)` | Bare 1st-order Weyl fails (`<sigma_z>=+0.313, s^2=4.96`), while 2nd-order smoothed Weyl converges cleanly (`<sigma_z>=-0.833 -> -0.957` at shrinking `L_p`, `-0.968` fixed; `s^2 ~ N^-0.47`). `EM_A` (`N^-0.24`) and `EM_EB` (`N^-0.27`) drop monotonically. Pure `SU(2)` gauge invariance holds to `3.74e-16` with Higgs `m=y v` preserving `m^{3.93}`. |
| [`E670`](E670/E670_curved_spacetime_causal_set.md) | Curved Schwarzschild & de Sitter (`N=5120`) | **Curvature keeps `m^4` intact (`p = 3.86` Flat / `3.88` Schw / `3.91` dS)**; Shapiro coordinate speed scales (`0.648 -> 0.871 -> 1.119`); **partial negative:** narrow-box (`Lx=4.8`) bending hits `3.7 sigma` (`-0.096+-0.026`), only ~20% of GR's `2x` (`-0.482`) due to spherical $L_0$ diffraction. |

### 5.2 What Failed or Remains Open for Candidate B
1. **Everpresent $\Lambda$ fails early + late cosmology (`E182, E250–E255, E300–E306`):** With real $\Lambda$CDM history ($V = 6.4\times 10^{242}\,\ell_P^4$), $1/\sqrt{V} = 3.95\times 10^{-122}$ ($\Lambda_{\text{obs}}\sqrt{V} = 0.72$, `E300`), which reflects the cosmic-age coincidence ($\sim H_0^2$) shared by any horizon formula. Any scale-free volume rule gives constant era fractions (`0.93–0.99` early universe, `E302`), and `6e7` histories miss SN + DESI DR2 by $\Delta\chi^2 \sim 800\text{--}1000$ (`E252`). Only constant $\Lambda_0$ plus small noise ($\alpha \lesssim 0.01$) passes (`E253`).
2. **4D selection & Kleitman–Rothschild (`E470–E476`):** Random posets overwhelmingly form 3-layer Kleitman–Rothschild sets; Benincasa–Dowker parallel tempering up to `N=256` favored two-layer states over 4D Minkowski sprinklings (`E475`), leaving `3+1` dimensions an input.
3. **Orientation (`E520`) & Single-Outcome Collapse (`E640`):** Causal order is parity-symmetric (`i bar_sigma^mu` orientation is supplied), and Sorkin–Johnston QFT provides covariant measures rather than single-outcome trajectory collapse.

---

## 6. Symmetry, Forces, and Division-Algebra Tests (`E201–E202, E330–E337, E650, E690`)

- **Gauge couplings & flux channel (`E330–E337`):** Two-loop SM running gives Planck-scale couplings `(1/alpha_1, 1/alpha_2, 1/alpha_3) = (33.05, 49.15, 52.90)` in GUT `5/3` normalization, or `(55.08, 49.15, 52.90)` in raw hypercharge $Y$ (`E650` — all three within ~10% of `~52`, though `4.6 bits` is not a derivation). Sakharov induced couplings fail (`E332`). Integer-flux Monte Carlo gives Coulomb attraction and like-charge repulsion (`K * <n^2> = 0.667`, `E333`), leaving $\alpha$ set by two free constants.
- **Octonions $\mathbb{C}\otimes\mathbb{O}$ & `Spin(8)` Triality (`E650, E690`):** Explicit 8x8 octonion matrices satisfy `Cl(7)` to `0.00e+00`, and the Witt ladder in rank-64 $\mathbb{C}\ell(6)$ produces one generation's exact charge spectrum **`[0, 1/3, 1/3, 1/3, 2/3, 2/3, 2/3, 1]`** and rank-8 `SU(3)_c` (`0.00e+00` error, `E650`). Testing 3-generation `Spin(8)` triality (`E690`) proved `triality=28, g_2=14, SU(3)_c=8` acts identically on `(Psi_+, Psi_-, V)`, **but the 2-dim centralizer of `SU(3)_c` inside $\mathfrak{so}(8)$ assigns `(+-1/2, +-1/6)` to `Psi_{+,-}` versus `(0, +-1/3)` to `V`** — proving 3 identical Standard Model generations cannot share `U(1)_Y` inside $\mathfrak{so}(8)$ alone.

---

## 7. Complete Ledger of Ruled-Out Models & Verified Survivals

```mermaid
flowchart LR
    K["Ruled Out (~40 Mechanisms)"] --> K1["Crystal & Undragged Substrates (E0, E52, E58)"]
    K --> K2["Conserved Fluid / Dent Gravity / SPARC Flow (E0, E55-E56, E370)"]
    K --> K3["Bags, Knots, String Loops, Holes as Leptons (E191, E220, E245, E271, E430)"]
    K --> K4["Dynamic Everpresent Lambda & ZAS Model 2 (E250-E255, E302-E306)"]
    K --> K5["Koide RG Attractor & Sakharov Induced Couplings (E332, E660)"]
    K --> K6["E581 Total Photon Silence & Naive Mass Fits (E0, E600)"]
```

- **Kept / Reconciled:** ADM medium dictionary (= GR, `E60`); random/hyperuniform Jacobson isotropy (`E59, E90`); MIT bag mass for hadrons (`E190–E193`) & QCD meson flux tubes (`E243`); Goldberger–Wise warped `O(1)` wall for $v/M_P$ & $m_e/M_P$ (`E660`); octonion `Cl(6)` for 1-gen `SU(3)` & charges (`E650`); Candidate A survival under mixed UHECR (`E631`); Candidate B's 3+1D covariant scalar/Dirac/Weyl/EM/`SU(2)`+Higgs/curved `m^4`/SJ QFT framework (`E610–E680`).
- **Remaining Open Frontier (`E700+`):** (1) Wide-box GR `2x` light bending on 3+1D causal sets; (2) dynamical 4D selection over Kleitman–Rothschild orders; (3) `C x H` external embedding of 3 generations without mirrors (`E690`); (4) origin of Koide $u^2=2$, raw `1/alpha ~ 52`, $\Lambda$, and single-outcome collapse.

---

## 8. References

1. T. Jacobson, *Thermodynamics of spacetime: the Einstein equation of state*, Phys. Rev. Lett. **75**, 1260 (1995), `arXiv:gr-qc/9504004`.
2. C. Barceló, S. Liberati, M. Visser, *Analogue gravity*, Living Rev. Relativ. **14**, 3 (2011), `arXiv:gr-qc/0505065`.
3. G. E. Volovik, *The Universe in a Helium Droplet*, Oxford Univ. Press (2003).
4. R. Arnowitt, S. Deser, C. W. Misner, *The dynamics of general relativity*, Gen. Relativ. Gravit. **40**, 1997 (2008), `arXiv:gr-qc/0405109`.
5. A. J. S. Hamilton, J. P. Lisle, *The river model of black holes*, Am. J. Phys. **76**, 519 (2008), `arXiv:gr-qc/0411060`.
6. L. Bombelli, J. Lee, D. Meyer, R. D. Sorkin, *Space-time as a causal set*, Phys. Rev. Lett. **59**, 521 (1987).
7. S. Johnston, *Feynman propagator for a free scalar field on a causal set*, Phys. Rev. Lett. **103**, 180401 (2009), `arXiv:0909.0944`.
8. R. D. Sorkin, *Expressing entropy globally in terms of (4D) field-correlations*, J. Phys. Conf. Ser. **484**, 012004 (2014), `arXiv:1205.2953`.
9. D. Benincasa, F. Dowker, *The scalar curvature of a causal set*, Phys. Rev. Lett. **104**, 181301 (2010), `arXiv:1001.2725`.
10. M. Ahmed, S. Dodelson, P. B. Greene, R. Sorkin, *Everpresent Lambda*, Phys. Rev. D **69**, 103523 (2004), `arXiv:astro-ph/0209274`.
11. D. Kleitman, B. Rothschild, *Asymptotic enumeration of partial orders on a finite set*, Trans. Am. Math. Soc. **205**, 205 (1975).
12. J. L. Puget, F. W. Stecker, J. H. Bredekamp, *Photonuclear interactions of ultrahigh energy cosmic rays and their astrophysical consequences*, Astrophys. J. **205**, 638 (1976).
13. F. W. Stecker, M. H. Salamon, *Photodisintegration of ultrahigh energy cosmic rays: a new determination*, Astrophys. J. **512**, 521 (1999), `arXiv:astro-ph/9808110`.
14. Pierre Auger Collaboration, *Measurement of the cosmic-ray energy spectrum above 2.5e18 eV*, Phys. Rev. D **102**, 062005 (2020), `arXiv:2008.06486`; PRL **125**, 121106 (2020), `arXiv:2008.06488`.
15. Pierre Auger Collaboration, *Testing effects of Lorentz invariance violation in the propagation of astroparticles*, JCAP **01**, 023 (2022), `arXiv:2112.06773`.
16. Pierre Auger Collaboration, *Search for photons above $10^{19}$ eV*, `arXiv:2209.05926`; *Combined fit*, JCAP **05**, 024 (2023), `arXiv:2211.02857`.
17. IceCube Collaboration, *A search for extremely-high-energy neutrinos and first constraints on the UHECR proton fraction*, `arXiv:2502.01963` (2025).
18. DESI Collaboration, *DESI DR2 results II: BAO & cosmological constraints*, `arXiv:2503.14738` (2025).
19. MEG II Collaboration, *New limit on $\mu^+ \to e^+ \gamma$*, `arXiv:2504.15711` (2025).
20. L. Randall, R. Sundrum, *A large mass hierarchy from a small extra dimension*, Phys. Rev. Lett. **83**, 3370 (1999); W. D. Goldberger, M. B. Wise, Phys. Rev. Lett. **83**, 4922 (1999).
21. Y. Koide, Phys. Rev. D **28**, 252 (1983); Y. Sumino, Phys. Lett. B **671**, 477 (2009), `arXiv:0812.2103`.
22. C. Furey, *Generations: three prints, in colour*, JHEP **10**, 046 (2014), `arXiv:1405.4601`; N. Furey, M. J. Hughes, *Three generations and a trio of trialities*, Phys. Lett. B (2025).
23. A. H. Chamseddine, A. Connes, *The spectral action principle*, Commun. Math. Phys. **186**, 731 (1997), `arXiv:hep-th/9606001`.
24. A. Chodos et al., *New extended model of hadrons*, Phys. Rev. D **9**, 3471 (1974).
