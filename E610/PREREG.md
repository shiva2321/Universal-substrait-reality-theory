# E610 Pre-Registration: 3+1D Massive & Self-Interacting Retarded Propagator and Swerve on a Causal Set (Candidate B Stress Test)

*Date: 2026-12-18 · Block: E610–E619 / r615–r624 · Pre-registered before running simulations.*

## 1. Claim Being Tested and Headline Metrics
**Target claims (from E180, E181, E184, E340 M2):**
1. **Mass-scaling exponent (E340 M2):** E180 (`r185`) found in **1+1D** that Johnston's retarded propagator gives an error power `s^2(t) = <|phi_cs - phi_ref|^2> / <|phi_ref|^2> ~ 0.26 m^3 t`, which gives `s^2(13.8 Gyr) ~ 1.6e-7` for the electron. E340 M2 warned that extrapolating this to **3+1D** is unverified: if the 3+1D scaling is `m^2` instead of `m^3`, the electron error blows up to `~10^15`.
2. **Feedback under interactions (E184 #2):** Free retarded propagation avoids E82's exponential heating, but E180/E181 warned that nonlinear self-interaction (`lambda phi^3`) feeds the noisy field back into the source and could re-trigger E82's instability.
3. **Swerve diffusion (E81, E181 P4):** E81 estimated causal-set swerve `k` dimensionally (`+118` orders above Kaloper–Mattingly `k < 1e-61 GeV^3`), and E181 P4 had a 24-order ambiguity (`m` vs `hbar/s_perp`).

**Headline task metrics (frozen before runs):**
1. **`p_m`, `p_t`, `p_Ns`:** Power-law exponents in `s^2(t) = C * m^(p_m) * t^(p_t)` (and suppression with smearing layers `N_s in {0, 3, 15}`) for a **3+1D** massive Klein–Gordon wave on `N = 20` independent Poisson sprinklings per setting.
2. **`p_int` / stability under `lambda phi^3`:** Growth behavior (linear vs exponential vs blow-up) and ratio `s^2(lambda > 0) / s^2(lambda = 0)` compared against exact continuum nonlinear evolution.
3. **Momentum diffusion / swerve `k_eff`:** Transverse and longitudinal momentum-space spread `Delta <k^2>(t)` of a 3+1D massive packet in the retarded propagator, mapped to physical `k` units (`GeV^3`) with explicit uncertainty bounds.

## 2. Falsifier
- **Candidate B's free massive propagator rescue is refuted** in 3+1D if `p_m <= 2.3` (so `s^2` scales as `m^2`, yielding `s^2(13.8 Gyr) >> 1` for the electron at `N_s = 0`) AND `N_s` smearing within the collider window (`l_k <= 2e-19 m`) cannot suppress it below `O(1)`.
- **Candidate B's interacting propagator rescue is refuted** if weak self-interaction (`lambda phi^2 ~ m^2`) triggers exponential heating (`s^2 ~ exp(gamma t)`) or systematic secular divergence from the continuum solution.

## 3. Frozen Protocol
- **Geometry:** 3+1D Minkowski causal frustum (`rho = 1` Planck units): `t in [0, T]`, `|x| <= R_0 - t`, so every point `(t, x)` in the frustum has its **entire `[0, t]` past light cone strictly inside the sprinkled volume** (zero missing boundary ancestors).
  - *Test A frustum:* `T = 10.0`, `R_0 = 12.0` (`V = (pi/3)(12^4 - 2^4) = 21,698` points at `rho = 1`), evaluated on core `|x| <= 1.8` or full frustum.
  - *Test B (packet + swerve) frustum:* `T = 6.0`, `R_0 = 13.5` (`V = (pi/3)(13.5^4 - 7.5^4) = 31,472` points at `rho = 1`), packet centered at `z_0 = -2.0` (`sigma = 1.2`, `k_0 = 0.8`) so its `2.5 sigma` core remains strictly inside `|x| <= R_0 - t` through `t = 6.0`.
  - *Density-doubling convergence check:* `T = 8.0`, `R_0 = 10.0` (`V = 10,363` at `rho = 1`, `~20,726` at `rho = 2`).
  Computed on CUDA GPU via `torch.matmul` in `float32` chunks for bit-exact interval counts `I = C @ C`.
- **Propagator:** 3+1D layered retarded propagator `K_N = A_N * (C & (I <= N_s))` with exact derived normalization `A_N = 1 / [2 pi sqrt(24 rho / pi) * Gamma(N_s + 3/2) / Gamma(N_s + 1)]` (`N_s = 0` is Johnston's link propagator `a_0 = 0.06497`).
- **Initial-value test waveforms:**
  - *Test A (Exact analytic homogeneous mode):* `phi_ref(t, x) = cos(m t)` inside causal core (`phi_0(t, x) = 1`), where `phi(t, x) = 1 - m^2 int_0^t (t - t') phi(t') dt'` holds **exactly** for all `t` without Fourier truncation.
  - *Test B (Localized 3D wave packet):* Smooth compact/Gaussian wave packet `(Box + m^2) phi = 0` with `phi_0` solving `Box phi_0 = 0` with identical Cauchy data `(phi(0), d_t phi(0))` (evaluated via exact spherical/3D Fourier modes on the GPU), tracking spatial error power `s^2(t)` and momentum-space `<k^2>` drift/broadening.
- **Parameter grid (`20` independent seeded Poisson sprinklings per cell):**
  - Masses: `m in {0.0, 0.04, 0.07, 0.10, 0.15, 0.22}` (`m = 0` is the exact null control).
  - Layer smearings: `N_s in {0, 3, 15}`.
  - Self-interaction strengths (`lambda phi^3` around `phi ~ 1`): `lambda in {0.0, 0.01, 0.03, 0.08}` compared against exact continuum ODE/PDE reference solved via RK45.
- **Statistics:** Report mean, SD, 95% CI, min, max across all `20` seeds (`seed = 610000 + ...`); no seed selection.

## 4. Baselines and Null Controls (Run Before Headline)
1. **`m = 0` exact control:** Verify `s^2(t) < 1e-12` (zero by construction).
2. **Ensemble-mean unbiasedness check:** Verify `|E[phi_cs] - phi_ref|` averages to zero within `2–3` standard errors (Campbell/Palm theorem check; confirms `A_N` normalization and absence of missing boundary ancestors in the frustum).
3. **Continuum convergence check:** At `m = 0.10`, compare density `rho = 1` vs `rho = 2` (equivalently scaling `m` and `T` at matched dimensionless `m T`) to verify finite-density bias shrinks and distinguish `m^2` vs `m^3` vs `m^4` scaling cleanly.
4. **Continuum nonlinear baseline:** Verify RK45 reference for `d_t^2 phi + m^2 phi + lambda phi^3 = 0` reproduces exact energy conservation `0.5 (d_t phi)^2 + 0.5 m^2 phi^2 + 0.25 lambda phi^4 = const` to `< 1e-8`.
