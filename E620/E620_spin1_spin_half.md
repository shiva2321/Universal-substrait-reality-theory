# E620: Spin-1 Gauge Field (Photon) & Spin-1/2 Dirac Fermion on a 3+1D Causal Set (Candidate B)

*Date: 2026-12-18 · Script: `r625_spin1_and_spin_half_3plus1d.py` · Output: `r625_output.txt` · Figure: `r625_spin1_spin_half.png` · Pre-reg: `PREREG.md` · Follows E181, E422, E490, E610.*

## 1. Claims Tested
1. **Spin-1 EM gauge field:** Can Candidate B's 3+1D retarded propagator carry a Maxwell 4-potential `A^mu` and derivative-coupled physical fields `(E, B)` from a conserved 4-current (`d_mu J^mu = 0`) at speed `c = 1`?
2. **Spin-1/2 Dirac fermion:** Can a 4-component Dirac wave packet propagate on a 3+1D causal set preserving spin polarization and sharing one light cone with light—and how does a **1st-order `delta'(s^2)`** causal-set Dirac propagator compare with the **2nd-order `K_N`** propagator?

**Plain verdict (`[computed]`, 20 independent Poisson sprinklings/setting, `N ~ 31,470`, RTX 3060 GPU):**
- **Spin-1/2 Dirac works cleanly in 2nd-order form, fails in 1st-order `delta'(s^2)` form:**
  - **2nd-order (`psi = psi_0 - m^2 K_N psi`):** `m = 0` is exact (`s^2 = 1.82e-14`), spin polarization `<Sigma_z>` holds to `6.3e-5 .. 1.4e-3`, group velocity matches continuum to `<0.3%` (`0.6368 / 0.6368` at `m=0.05`, `0.6333 / 0.6336` at `m=0.10`), and error obeys **`s^2 ~ m^{4.02}`** (`N_s=0` best).
  - **1st-order `delta'(s^2)` causal-set dipole (`psi = psi_W - i m S_R[psi]`):** Suffers **`m^{2.01}`** error scaling (`s^2 = 0.313` at `m=0.05`, `1.263` at `m=0.10` for bare `n <= 1` links). Smearing (`eps = 0.25, 0.10`) cuts the error by `18–62x` (`m^{2.13..2.58}`), but stays far worse than the 2nd-order `m^4` propagator.
- **Spin-1 EM fields expose the derivative + finite-size cost:**
  - For a Planck-scale conserved dipole (`sig = 0.8, om = 2.0`), `N_eff < 1`, so `s^2(A^mu) = 4.10` (`N_s=0`) and `s^2(E, B) = 0.91–1.00`, confirming E181's sub-femtometre noise wall applies to EM currents.
  - For a mesoscopic dipole (`sig = 1.8, om = 0.5`), `s^2(A^mu) = 0.236` (`N_s=0`) with photon arrival speed `v_photon / c = 0.973 ± 0.004` (`0.998 ± 0.011` on Planck pulse), while derivative-coupled `(E, B)` at `L_probe = 1.0 l_P` has `s^2(E, B) = 0.536` (`2.3x` higher variance than `A^mu`). Increasing `N_s = 15` degrades both (`s^2(A^mu) = 0.521`, `v_photon = 0.895 c`, `s^2(E, B) = 1.02`) due to `O(s_max)` kernel lag.

## 2. Headline Metrics (20 seeds, `T = 6.0`, `R_0 = 13.5`)

### Part B: Spin-1 EM Gauge Field
| Source | `N_s` | `s^2(A^mu)` (95% CI) | `v_photon / c` | `s^2(E, B)` at `L_probe = 1.0 / 1.5 / 2.5 / 3.5` |
|---|---:|---:|---:|---:|
| Planck (`sig=0.8`) | `0` | `4.10 ± 0.80` | `0.998 ± 0.011` | `0.910 / 0.973 / 0.999 / 0.999` |
| Planck (`sig=0.8`) | `15` | `1.63 ± 0.25` | `0.967 ± 0.024` | `1.079 / 1.026 / 1.002 / 1.000` |
| Mesoscopic (`sig=1.8`) | `0` | `0.236 ± 0.012` | `0.973 ± 0.004` | `0.536 / 0.668 / 0.788 / 0.886` |
| Mesoscopic (`sig=1.8`) | `3` | `0.237 ± 0.011` | `0.942 ± 0.004` | `0.809 / 0.796 / 0.822 / 0.904` |
| Mesoscopic (`sig=1.8`) | `15` | `0.521 ± 0.022` | `0.895 ± 0.003` | `1.018 / 0.881 / 0.884 / 0.941` |

*(Note on `L_gauge` in `r625_output.txt`: the printed `|k_z A_3|^2 / (|k|^2 |A_3|^2) ~ 0.33` reflects the `z`-aligned dipole radiation geometry `A = (A^0, 0, 0, A^3)` rather than a Lorenz-gauge check `d_mu A^mu = 0`; not claimed as gauge breaking.)*

### Part C1: Spin-1/2 Dirac Packet (2nd-order `K_N`)
| `m` | `N_s = 0` `s^2(psi)` | `d<Sigma_z>` | `v_f` (cs / ref) | `N_s = 15` `s^2(psi)` | `d<Sigma_z>` |
|---:|---:|---:|---:|---:|---:|
| `0.00` | `1.82e-14` | `+5.96e-9` | `0.6385 / 0.6385` | `1.82e-14` | `+5.96e-9` |
| `0.05` | `1.38e-5` | `-6.34e-5` | `0.6368 / 0.6368` | `2.80e-5` | `-1.95e-4` |
| `0.10` | `2.21e-4` | `-2.72e-4` | `0.6333 / 0.6336` | `4.50e-4` | `-7.98e-4` |
| `0.20` | `3.63e-3` | `-1.40e-3` | `0.6206 / 0.6227` | `7.38e-3` | `-3.50e-3` |
| **Fit `p_m`** | **`4.022`** | — | — | **`4.021`** | — |

### Part C2: 1st-Order `delta'(s^2)` Dirac Dipole Propagator
- `bare (n <= 1)`: `s^2(0.05) = 0.313` (max `0.337`), `s^2(0.10) = 1.263` (max `1.36`), **`p_m = 2.01`**.
- `smeared eps = 0.25`: `s^2(0.05) = 1.65e-2`, `s^2(0.10) = 7.20e-2`, **`p_m = 2.13`**.
- `smeared eps = 0.10`: `s^2(0.05) = 5.08e-3`, `s^2(0.10) = 3.04e-2`, **`p_m = 2.58`**.

## 3. Controls & Baselines (All Run Before Headline)
1. **Control 1 (Continuum Lorenz gauge):** `|d_mu A_ref^mu| / |F_ref| = 5.61e-3`.
2. **Control 2 (`m = 0` Dirac exactness):** `s^2 = 1.82e-14` (`max 1.99e-14`) across all 20 seeds.
3. **Control 3 (`A^3` ensemble bias):** Planck `N_s=0` `-0.013 ± 0.114`; Mesoscopic `O(s_max)` bias `-0.060` (`N_s=0`), `-0.204` (`N_s=3`), `-0.504` (`N_s=15`).
4. **Control 4 (`S_0[1]` dipole mean at `t ~ 5.5`):** `5.15 ± 0.10` (`bare`), `4.99 ± 0.03` (`eps=0.25`) vs expected `5.50` (`O(s_max / t)` finite-size deficit).

## 4. Limitations & Falsifier Status
- **Limitations:** Free Maxwell potential in Lorenz gauge (`Box A^mu = -J^mu`) and free Dirac spinors (no interacting QED `D_mu = d_mu + i e A_mu` link gauge coupling, no chiral anomaly/fermion doubling check, box size `T = 6.0` restricted `L_probe` smoothing to `<= 3.5 l_P` where `L_probe > 1.5` already smoothed the `sig=1.8` source).
- **Falsifier status:**
  - **2nd-order Dirac passes cleanly:** light-cone exact at `m=0`, helicity preserved to `<1.4e-3`, `m^{4.02}` scaling.
  - **1st-order `delta'(s^2)` Dirac fails (`m^2`, `s^2 > 1` at `m=0.10`):** rules out bare 1st-order link-dipole evolution without smearing or squaring to `K_N`.
  - **Spin-1 `(E, B)` derivative coupling fails at `L_probe <= 3.5 l_P` (`s^2(E, B) >= 0.54`):** confirms that macroscopic EM probes (`L_probe >> lambda_source >> l_P`) are required to average out `A^mu` Poisson jitter, and `N_s > 0` smearing degrades `O(s_max)` pulse speed (`0.895 c` at `N_s=15`).
