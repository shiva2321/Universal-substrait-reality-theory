# E630 Pre-Registration — Candidate A Mixed-Composition UHECR + Cosmogenic Neutrino Test

**Experiment ID:** `E630` (`r635_mixed_auger_test.py`)  
**Date:** 2026-12-18  
**Status:** Pre-registered before running simulations (`GEMINI.md §4.1`).

---

## 1. One-Sentence Claim & Question

Does adding realistic mixed nuclear composition (`^1H, ^4He, ^14N, ^28Si, ^56Fe`, anchored to Pierre Auger Observatory combined-fit and $X_{\max}$ proton-fraction models) plus coupled cosmogenic neutrino and photon propagation either **rule out** or **tighten** Candidate A (`eta_gamma = -0.67`, hadronic LIV share `kappa in [0, 0.3]`) against published Auger spectrum/photon/composition bounds and IceCube's 12.6-year cosmogenic neutrino upper limit?

---

## 2. Headline Metrics (Fixed Before Running)

All quantities evaluated at $z = 0$ on the `E_GRID` (`84` log-energy bins, `10^14` to `10^21 eV`):

1. **High-Energy Spectral Suppression Ratio ($S_{60}$, $E_{1/2}$):**
   - $E_{1/2}$: energy above $10^{19}\text{ eV}$ where $E^3 J_{\text{tot}}(E)$ falls to $0.5 \times \text{its } 10^{19}\text{ eV}$ value (Auger observed: $\sim 2.2\text{--}3.5 \times 10^{19}\text{ eV}$; sharp cutoff $\gamma \approx 5.1$ above $50\text{ EeV}$).
   - $S_{\text{spec}}(60\text{ EeV}) = \frac{E^3 J_{\text{tot}}(60\text{ EeV})}{E^3 J_{\text{tot}}(10\text{ EeV})}$, compared directly against Auger `arXiv:2008.06488` / `2008.06486` (`S_spec(60 EeV) ~ 0.13–0.22`). An un-suppressed spectrum with $S_{\text{spec}}(60\text{ EeV}) > 0.45$ contradicts the observed Auger suppression.
2. **Mean Logarithmic Mass ($\langle \ln A \rangle(E)$):**
   - $\langle \ln A \rangle$ at $10^{18.5}, 10^{19.0}, 10^{19.5}\text{ eV}$, testing whether Candidate A preserves Auger's observed light-to-heavy increase ($\Delta \langle \ln A \rangle > 0$ from $10^{18.5}$ to $10^{19.5}\text{ eV}$).
3. **Integrated UHE Photon Fractions ($\phi_A(>E_{\text{th}})$):**
   - $\phi_A(>10, >20, >40\text{ EeV}) = I_\gamma(>E_{\text{th}}) / I_{\text{CR}}(>E_{\text{th}})$, compared directly against Auger `arXiv:2209.05926` 95% CL upper limits (`1.6%`, `1.2%`, `3.2%`).
4. **All-Flavor Cosmogenic Neutrino Flux ($E^2 \Phi_\nu$ at $10^{18}\text{ eV}$):**
   - Normalized linearly so total surviving CR flux at $E_{\text{ref}} = 10^{19}\text{ eV}$ matches Auger `Phys. Rev. D 102, 062005` (`J_0 = 1.315e-18 km^-2 sr^-1 yr^-1 eV^-1` at `10^{18.5} eV`, giving `E^3 J(10 EeV) ~ 1.73e20 eV^2 cm^-2 s^-1 sr^-1`), compared against IceCube 12.6-year all-flavor upper limit (`arXiv:2502.01963`, `E^2 Phi_nu(10^18 eV) < 1.0e-8 GeV cm^-2 s^-1 sr^-1`).

---

## 3. Falsifiers

- **For Candidate A (`kappa in [0.03, 0.3]`) in the high-rigidity proton branch (`f_p >= 10%`, `arXiv:2112.06773` alternative):** If surviving un-suppressed protons yield $S_{\text{spec}}(60\text{ EeV}) > 0.45$, OR $\phi_A$ exceeds Auger photon limits, OR $E^2 \Phi_\nu(1\text{ EeV}) > 10^{-8}\text{ GeV cm}^{-2}\text{ s}^{-1}\text{ sr}^{-1}$, that high-rigidity proton branch is **excluded** under Candidate A.
- **For Candidate A in the rigidity-limited mixed-composition branch (`R_cut ~ 10^{18.2} V`):** If **even the rigidity-limited mixed model** violates Auger spectrum suppression, $\langle \ln A \rangle$ trend, photon limits, or IceCube neutrino bounds at `kappa in [0.03, 0.3]`, then Candidate A's natural hadronic branch is **ruled out globally**; conversely, if it passes all four observables while `kappa = 0` or `f_p > 0` models are constrained, we record the exact allowed `(kappa, f_p, R_cut, m)` island.

---

## 4. Frozen Protocol (No Post-Hoc Tuning)

- **Photon Backgrounds:** Reuse `E600/r605_uhecr_transport.py` `total_bg(eps, z, ebl_scale=1.0, urb_mode="standard", use_cmb=True)` (`CMB + Dominguez/FRV EBL + Protheroe-Biermann URB`), integrated from `z_max = 2.0 -> 0.0` in `n_z = 200` redshift steps.
- **Nuclear Mass Chain (8 mass groups for smooth stepping, injected only on Auger 5 species):**
  - Tracked groups `(A, Z)`: `(56, 26), (42, 20), (28, 14), (20, 10), (14, 7), (9, 4), (4, 2), (1, 1)`.
  - Photodisintegration cross section: Giant Dipole Resonance (PSB 1976 / Stecker–Salamon 1999: $\sigma_{0,A} = 1.45 A\text{ mb}$, $\epsilon_{0,A} = 42.65 A^{-0.21}\text{ MeV}$, $\Delta = 3.5\text{ MeV}$ for $A > 4$; $\sigma_0 = 3.2\text{ mb}$, $\epsilon_0 = 26.5\text{ MeV}$, $\Delta = 4.5\text{ MeV}$, $\epsilon_{\text{th}} = 19.81\text{ MeV}$ for $^4\text{He}$) + Quasi-Deuteron plateau ($0.125 A\text{ mb}$ from $30$ to $140\text{ MeV}$).
  - Nuclear dispersion parameter: $\delta_A = \delta_N / A^2$ (additive nucleons), tested explicitly in 60-digit `mpmath` in Control 1.
  - Nuclear Bethe–Heitler: $b_{\text{BH},A}(E_A) = (Z^2 / A)\, b_{\text{BH},p}(E_A / A)$, injecting $e^+e^-$ at $2 (m_e/m_p) (E_A / A)$.
  - Nuclear Photo-Pion: $R_{\pi,A}(E_A) = A^{0.85} R_{\pi,p}(E_A / A)$ using `E600` exact 60-digit LIV threshold table `Ds_pi` (`pi_liv=True`), stepping nucleus down one group and injecting pion $\gamma, e^\pm, \nu$ at $K_\pi (E_A / A)$ while conserving energy and nucleon count $A$.
  - EM Cascade & Neutrinos: Identical `build_em_matrix` and `N_nu` tracking as `E600`.
- **Frozen Scenarios:**
  - **S1 (Auger Combined-Fit Mixed Reference):** HE rigidity-limited (`gamma = 1.0`, `log10(R_cut/V) = 18.2`, species shares at fixed $E$ before cutoff: `H: 0.05, He: 0.35, N: 0.45, Si: 0.12, Fe: 0.03`) + LE sub-ankle component (`gamma_LE = 3.2`, `log10(R_cut,LE/V) = 18.5`, `70% H + 30% He`, normalized so LE and HE match differential flux at `3.16e18 eV`). Source evolution `m in {0.0, 3.0}`.
  - **S2 (Auger High-Rigidity Proton Alternative, `arXiv:2112.06773`):** Same S1 mixed core + high-rigidity proton population (`gamma_p = 2.2`, `R_cut,p = 10^{20.5}\text{ V}`) with source energy-flux shares above $10^{18}\text{ eV}$ of `f_p_HE in {0.05, 0.10, 0.20, 0.31}`.
  - **LIV Parameter Grid:** `kappa in {0.0, 1e-4, 0.01, 0.03, 0.1, 0.3}` at `eta_gamma = -0.67`, `r_e = 1.0` (`B_nG = 0.0` baseline + `0.1 nG` IGMF sensitivity check).

---

## 5. Controls & Baselines (Run First)

1. **Control 1 (60-digit `mpmath` Photodisintegration Cancellation):** Verify fractional LIV threshold shift for $^4\text{He}, ^{14}\text{N}, ^{56}\text{Fe}$ at $E = 10^{20}, 10^{21}\text{ eV}$ with $\kappa = 0.3$ is zero under $\delta_A = \delta_N / A^2$ (ignoring sub-percent nuclear binding mass defect).
2. **Control 2 (Zero-Redshift Photodisintegration Loss Lengths):** Print $L_{\text{dis}}(E) = 1/R_{\text{eff}}(A, E)$ on `CMB + EBL` at $z = 0$ for `He, N, Si, Fe` from $10^{18.5}$ to $10^{20.5}\text{ eV}$ and verify PSB/Hooper–Sarkar–Taylor scales (`< 100 Mpc` above GDR CMB threshold).
3. **Control 3 (`E600` Pure-Proton Recovery):** Run `f_H = 1.0`, $\alpha = 2.2$, $E_{\max} = 10^{20.5}\text{ eV}$, $m = 0$ for $\kappa = 0$ and $\kappa = 0.1$, verifying exact match with `E600` (`phi_10`, `J_p_60`).
4. **Control 4 (GR `kappa = 0` S1 Baseline vs Published Auger & IceCube Bounds):** Verify GR S1 reproduces Auger spectral suppression ($E_{1/2}$), rising $\langle \ln A \rangle$, photon limits, and IceCube limit before evaluating Candidate A.
