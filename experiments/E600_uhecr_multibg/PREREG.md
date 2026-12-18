# E600 Pre-Registration: Multi-Background UHECR & EM-Cascade Transport with Hadronic LIV (`kappa`)

*Date: 2026-12-18 · Block: E600–E609 / r605–r614 · Pre-registered before running simulations.*

## 1. Claim Being Tested and Headline Metrics
**Target claim (from E581 / Preprint v2 §6.1):** If Candidate A's hadrons inherit a natural fraction `kappa in [0.03, 0.3]` of the photon's subluminal dispersion (`eta_gamma = -0.67` at `a = 3.15 l_P`), photo-pion production shuts off above `~10^19 eV` and Candidate A predicts *no* cosmogenic UHE photons above `10 EeV` (`B(10 EeV) << 1`), making it observationally degenerate with "no UHE protons" rather than excluded by Auger photon limits.

**Why E581 might fail:** E581 (`r585`) used a **CMB-only** toy rate (`kT = 2.35e-4 eV`), ignored the **Extragalactic Background Light (EBL, `10^-3..10 eV`)**—where the shifted thresholds (`0.08–0.25 eV` at `kappa = 0.01–0.1`) actually sit—ignored **Bethe–Heitler (`p + gamma -> p + e+e-`)**, ignored the **Universal Radio Background (URB)**, and ignored **coupled electromagnetic cascades (`gamma <-> e+e-`)** and cosmological evolution.

**Headline task metrics (frozen before runs):**
1. **`B_full(10 EeV)`**: ratio of integral photon flux `Phi_gamma(>10 EeV)` in Candidate A to GR for a pure-proton source population (`z in [0, 2]`).
2. **`phi_A(>10 EeV)`**: pure-proton UHE photon fraction `Phi_gamma(>10 EeV) / Phi_p(>10 EeV)` in Candidate A across `kappa in {0, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 0.03, 0.1, 0.3}`, compared against Pierre Auger's 95% CL upper limits (`1.6%` > 10 EeV, `1.2%` > 20 EeV, `3.2%` > 40 EeV).
3. **`kappa_crit`**: critical hadronic share where `B_full(10 EeV)` crosses `1.0`, and where `f_p * phi_A(>10 EeV)` drops below `1.6%` (evaluated for `f_p = 0.10` and `0.31`).
4. **`S_GZK(60 EeV)`**: proton survival ratio `J_A(60 EeV) / J_GR(60 EeV)` (quantifies the "absent GZK cutoff" signature on the proton spectrum).

## 2. Falsifier
- **E581 is refuted** (the E141 UHE-photon exclusion remains alive even with hadrons on the grain) if including EBL photo-pion, Bethe–Heitler pairs, URB, and EM cascades gives `B_full(10 EeV) >= 1` or `phi_A(>10 EeV) >= 0.05` (so `f_p = 0.31` still violates Auger's `1.6%` bound) at natural `kappa in [0.03, 0.3]`.
- **E581 is confirmed** (under full multi-background + cascade transport) if `B_full(10 EeV) << 1` and `phi_A(>10 EeV) << 0.016` across all EBL/URB/cascade brackets for `kappa in [0.03, 0.3]`.

## 3. Frozen Protocol
- **Constants & Cosmology:** `E_P = 1.22089e28 eV`, `m_p = 938.272e6 eV`, `m_pi = 134.977e6 eV`, `m_e = 0.510999e6 eV`; flat LCDM `H_0 = 67.4 km/s/Mpc`, `Omega_m = 0.315`, `Omega_L = 0.685`, `z in [0, 2]`.
- **LIV parameterization:** `E^2 = m^2 + p^2 + eta_i p^4 / E_P^2` with `eta_gamma = -0.67`, `eta_e = r * eta_gamma` (baseline `r = 1.0`, bracket `r in {0.0, 1.0, 2.0}`), `eta_p = kappa * eta_gamma`, `eta_pi = eta_p` (also check `eta_pi = 0`).
- **Photon backgrounds:**
  - CMB: exact blackbody `T(z) = 2.7255 (1+z) K`.
  - EBL (`10^-3 .. 13.6 eV`): smooth two-peak (COB ~1.4 um, CIB ~140 um) parametric SED anchored to Franceschini et al. (2008) / Domínguez et al. (2011) (`~20-30 nW m^-2 sr^-1` at peaks), bracketed by `1x` (baseline) and `2x` (high EBL), evolving as `(1+z)^3 * min(1+z, 2)^1.2` (physical density).
  - URB (`10^-9 .. 10^-4 eV`): Protheroe–Biermann (1996)-scale extragalactic radio background (`Standard`, matching `l_gamma,GR ~ 2-10 Mpc` at `10-100 EeV`) and `Minimal` (`0.1x` / Clark-like lower bracket).
- **Physical processes:**
  1. Photo-pion (`p + gamma -> p/n + pi`): multi-resonance (`Delta(1232)`, `N(1520)`, `N(1680)`) + high-energy plateau (`~120 ub`), exact 60-digit LIV threshold shift `Delta_s(E_p, kappa)`.
  2. Bethe–Heitler (`p + gamma -> p + e+e-`): Chodorowski–Zdziarski–Sikora (1992) reaction rate & energy-loss rate, exact LIV threshold shift `Delta eps_th,BH(E_p, kappa, r)`, injecting secondary `e+e-` pairs at `E_e ~ (m_e/m_p) E_p` into the EM cascade.
  3. Breit–Wheeler (`gamma + gamma -> e+e-`): full cross section with Galaverni–Sigl LIV `s_eff = s - Delta_BW` and differential pair spectrum.
  4. Inverse Compton (`e + gamma -> e + gamma`) & Synchrotron (`B_IGMF in {0, 0.1 nG, 1 nG}`): Klein–Nishina cross section + subluminal LIV kinematic cutoff for electrons when `|eta_e| E_e^3 / E_P^2` exceeds available target photon energy.
- **Transport:** Coupled 1D cosmological kinetic equations on log-energy grid `10^14 .. 10^21 eV` (`84` bins, `12` bins/decade), integrated in redshift `z = 2 -> 0`. Source spectrum: `Q_p(E) ~ E^-alpha exp(-E/E_max)` with baseline `alpha = 2.2, E_max = 10^20.5 eV`, uniform (`m=0`) and SFR (`(1+z)^3`) evolution; also test `alpha = 2.5, E_max = 10^20.0 eV`.
- **Tuning budget:** Zero parameter tuning to match Auger limits; only pre-specified physical model brackets (`EBL`, `URB`, `r`, `B_IGMF`, `alpha`, evolution) are scanned.

## 4. Baselines and Null Controls (Run Before Headline)
1. **Zero-background control:** Turn off CMB/EBL/URB (`n = 0`); verify proton energy shifts strictly as `E(0) = E(z)/(1+z)` and comoving number is conserved to `< 1%`.
2. **GR baseline (`eta_gamma = eta_e = kappa = 0`):** Verify:
   - Photon attenuation length `lambda_gamma(2.2 PeV)` on CMB ~ `8–10 kpc` (Gould–Schreder).
   - Proton Bethe–Heitler loss length `L_BH(10 EeV)` ~ `~1 Gpc` and GZK drop `L_pi(100 EeV) ~ 130–200 Mpc`.
   - GR pure-proton cosmogenic photon fraction `phi_1(>10 EeV)` lies in Gelmini et al. (`arXiv:0706.2181`) range `~1e-4` to `~1e-2`.
3. **`r585` (`E581`) reproduction check:** In CMB-only, no-BH, no-cascade mode, verify `kappa_crit ~ 6e-6` and `B(10 EeV) ~ 50–70` at `kappa = 0`.
4. **Photon-only LIV (`kappa = 0, eta_gamma = -0.67`):** Verify E141's transparent-universe boost and check how URB + EM cascades alter `B(10 EeV)` relative to E141's `53`.
