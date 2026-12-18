# E610: Candidate B 3+1D Stress Test — Massive & Self-Interacting Retarded Propagator and Swerve

*Date: 2026-12-18 · Scripts: `r615_causal_set_3plus1d.py`, `r616_clean_variance_and_time_scaling.py` · Outputs: `r615_output.txt`, `r615_summary.json`, `r616_output.txt` · Figures: `r615_causal_set_3plus1d.png`, `r616_clean_scaling.png` · Pre-reg: `PREREG.md` · Follows E81, E82, E180, E181, E184, E340.*

## 1. Claims Tested
1. **E340 M2 (3+1D mass-scaling exponent):** E180 (`r185`) found `s^2(t) ~ 0.26 m^3 t` in **1+1D**; E340 warned that if 3+1D gives `m^2` instead of `m^3`, the electron error blows up to `~10^15` over `13.8 Gyr`.
2. **E184 #2 (Nonlinear feedback heating):** Free retarded propagation avoids E82's exponential heating, but nonlinear self-interaction (`lambda phi^3`) could re-trigger exponential blow-up.
3. **E81 / E181 P4 (Swerve in 3+1D):** Measure momentum-space drift/broadening on a 3+1D wave packet directly instead of extrapolating a 24-order-ambiguous estimate.

**Plain verdict:**
- **The `m^2` catastrophe is ruled out in 3+1D (`[computed]`, 20 seeds/setting):** For a 3D localized wave packet (`Test B`), relative error power obeys **`s^2 ~ m^{4.02}`** (`p_m = 4.016, 4.022, 4.015` for `N_s = 0, 3, 15`), and in `Test A` (`cos(mt)`) pure stochastic Poisson variance obeys **`Var_stoch ~ m^{3.94..3.97}`** (`m^4`, even steeper than 1+1D's `m^3`).
- **Smearing (`N_s > 0`) hurts massive waves instead of helping:** While `N_s = 3, 15` reduces stochastic variance (`1.15e-3 -> 5.48e-4 -> 2.32e-4` at `m = 0.10`), it introduces a **deterministic `O(s_max)` kernel-smoothing bias** (`+0.0166 -> +0.0276 -> +0.0504` in Test A; packet `s^2` rises `2.24e-4 -> 2.65e-4 -> 4.66e-4` in Test B) that acts as UV damping (`d<k^2> < 0`). Thus `N_s = 0` (plain Johnston links) has the smallest total massive-packet error.
- **No E82-style exponential heating under `lambda phi^3` self-interaction (`[computed]`, 20 seeds):** Amplitude-normalized MSE grows as a smooth power law (`t^{1.0..1.75}` for `lambda = 0.01..0.08` against exact RK45 in Test A; bounded 20-seed 3D packet scatter at `lambda = 0.08 |phi|^2 phi` in Test B).
- **Swerve:** No positive momentum-broadening diffusion was observed above the deterministic UV-damping form factor (`d<k^2>/T = -2.25e-4 m_P^3` at `m = 0.10, sig = 1.2, N_s = 0`, shrinking to `-6.57e-5` at `sig = 1.8`).

## 2. Headline Metrics (`[computed]`, RTX 3060 GPU, 20 independent Poisson sprinklings/cell)

### A. 3+1D Localized Gaussian Wave Packet (`Test B`: `T = 6.0`, `R_0 = 13.5`, `V ~ 31,470`, `sig = 1.2, k_0 = 0.8`)
| `m` | `N_s = 0` `s^2(5.5)` (95% CI) | `p_t` | `N_s = 3` `s^2(5.5)` (95% CI) | `p_t` | `N_s = 15` `s^2(5.5)` (95% CI) | `p_t` |
|---:|---:|---:|---:|---:|---:|---:|
| `0.05` | `1.395e-5` (`±3.4e-7`) | `1.45` | `1.649e-5` (`±4.7e-7`) | `1.30` | `2.901e-5` (`±6.2e-7`) | `1.60` |
| `0.10` | `2.241e-4` (`±5.6e-6`) | `1.46` | `2.653e-4` (`±7.4e-6`) | `1.31` | `4.660e-4` (`±9.8e-6`) | `1.60` |
| `0.15` | `1.143e-3` (`±2.9e-5`) | `1.46` | `1.357e-3` (`±3.8e-5`) | `1.32` | `2.376e-3` (`±4.9e-5`) | `1.61` |
| `0.20` | `3.660e-3` (`±9.6e-5`) | `1.48` | `4.366e-3` (`±1.2e-4`) | `1.33` | `7.594e-3` (`±1.5e-4`) | `1.62` |
| **Fit `p_m`** | **`4.016`** (`[4.01, 4.02, 4.05]`) | avg `1.46` | **`4.022`** (`[4.01, 4.03, 4.06]`) | avg `1.32` | **`4.015`** (`[4.01, 4.02, 4.04]`) | avg `1.61` |

- Extrapolating Test B's `m^{4.02} * t^{p_t}` fit across 60 decades in `t` to `13.8 Gyr` (`8.08e60 t_P`):
  - `N_s = 0` (`p_t = 1.46`): `s^2_e = 2.83e-2`, `s^2_nu(0.01 eV) = 3.12e-33`.
  - `N_s = 3` (`p_t = 1.32`): `s^2_e = 4.61e-11`, `s^2_nu = 4.54e-42`.
  - `N_s = 15` (`p_t = 1.61`): `s^2_e = 3.01e+7`, `s^2_nu = 3.39e-24` (driven by deterministic UV-smoothing bias).

### B. Test A (`cos(m t)`, `T = 10`, `R_0 = 12`, `V ~ 21,700`): Stochastic Variance vs Smoothing Bias (`r616`)
Separating `phi_cs - cos(mt)` into deterministic bias `b(t)` and stochastic fluctuation `fluc`:
- **`N_s = 0` (`m = 0.02..0.10`):** `p_m(Var_stoch) = 3.937` (local `3.98, 3.93, 3.84`), `p_t(Var) = 3.01–3.08`; at `m = 0.10`, `Bias^2 = 6.53e-4`, `Var_stoch = 1.15e-3`.
- **`N_s = 3`:** `p_m(Var_stoch) = 3.960`, `p_t(Var) = 3.21–3.26`; `Bias^2 = 1.38e-3`, `Var_stoch = 5.48e-4`.
- **`N_s = 15`:** `p_m(Var_stoch) = 3.966`, `p_t(Var) = 3.46–3.48`; `Bias^2 = 3.05e-3`, `Var_stoch = 2.32e-4`.
*(Note: `r615`'s raw `m = 0.15` spike `s^2 = 0.173` was a zero-crossing artifact of dividing by `cos^2(0.15 * 9.5) ~ 0.02`, resolved in `r616`.)*

### C. Nonlinear Self-Interaction (`lambda phi^3`, `m = 0.10`, 20 seeds)
- **Test A (`cos(mt) + lam phi^3` vs exact RK45, `r616`):** Amplitude-normalized `MSE(T=9.5)` at `N_s = 0`:
  - `lam = 0.00`: `1.328e-3` (`p_t = 1.38`)
  - `lam = 0.01`: `3.154e-3` (`p_t = 0.99`)
  - `lam = 0.03`: `1.172e-2` (`p_t = 1.01`)
  - `lam = 0.08`: `8.142e-2` (`p_t = 1.75`)
  Smooth power-law growth; no exponential runaway.
- **Test B (`3D packet`, `lam = 0.08 |phi|^2 phi` deviation from linear ref, `r616`):** `dev^2(5.5) = 1.908e-3 ± 2.85e-4` (`N_s=0`, `p_t=2.55`), `1.219e-3 ± 1.71e-4` (`N_s=3`), `9.73e-4 ± 1.26e-4` (`N_s=15`), tight 20-seed reproducibility.

## 3. Null Controls & Baselines (`r615` Part A, All Run Before Headline)
1. **Control 1 (`m = 0` massless exactness):** `s^2(T=10) = 0.00e+00` (max `0.00e+00`) across all 20 seeds and all `N_s in {0, 3, 15}`.
2. **Control 2 (Ensemble mean bias at `m = 0.10`, `t in [9, 10]`):** `+0.0166 ± 0.0020` (`N_s=0`), `+0.0276 ± 0.0020` (`N_s=3`), `+0.0504 ± 0.0019` (`N_s=15`)—matches the expected `O(s_max / t)` finite-density kernel deficit (`s_max = 1.66, 2.38, 3.32`).
3. **Control 3 (Density convergence `rho = 1` vs `rho = 2`, 10 seeds, `T = 8`):** `s^2` drops cleanly by factor `0.510` (`N_s=0`), `0.454` (`N_s=3`), `0.476` (`N_s=15`), consistent with `1/rho` Poisson convergence.
4. **Control 4 (RK45 continuum nonlinear energy conservation):** max relative error `1.73e-11`.

## 4. What Failed & Limitations
- **What failed:**
  1. `r615`'s initial `s^2 = err^2 / ref^2` metric in Test A spiked artificially near `cos(m t) = 0` (`m = 0.15`, `lam = 0.03`), distorting `p_m` and `p_t` until isolated in `r616`.
  2. Smearing layers (`N_s > 0`) failed to improve massive wave evolution: they introduce deterministic `O(s_max)` UV damping (`d<k_z> < 0`, `d<k^2> < 0`), masking any stochastic swerve at `T = 6.0`.
- **Limitations:**
  - Maximum propagation time `T = 6.0` (packet) and `T = 10.0` (homogeneous) in Planck units (`N ~ 21,700–31,470` points); extrapolating `p_t` by 60 decades to `13.8 Gyr` remains uncertain until tested at larger `T >> sigma` to see if `p_t` transitions to `1.0`.
  - Scalar field only (no spin-1/2 Dirac or spin-1 gauge propagator); Test B nonlinear run measured deviation from linear ref rather than a 3D nonlinear PDE grid solver.
  - Pure stochastic swerve variance `Var_seeds(<k_z>)` over longer `T` was not isolated separately from the negative UV-damping shift.

## 5. Falsifier Status
- **Free massive propagator (`m^2` vs `m^4`):** The pre-registered falsifier (`p_m <= 2.3` causing `10^15` electron blow-up) is **NOT triggered**—3+1D strictly obeys **`m^4`** (`p_m = 4.02`).
- **Interacting propagator (`E82` feedback):** The pre-registered falsifier (exponential heating runaway under `lambda phi^3`) is **NOT triggered**—growth remains power-law (`p_t ~ 1.0–1.75` in Test A) and reproducible across 20 seeds.
- **Net for Candidate B:** The 3+1D massive/interacting scalar propagator passes this stress test without `m^2` blow-up or `E82` exponential heating, though Candidate B's broader structural gaps remain open (no dynamics solving Kleitman–Rothschild, no 3+1D spin-1/2 or gauge fields, and `Lambda` remains an input).
