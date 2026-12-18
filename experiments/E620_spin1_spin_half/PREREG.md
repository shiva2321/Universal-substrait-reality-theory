# E620 Pre-Registration: Spin-1 Gauge Field (Photon) & Spin-1/2 Dirac Fermion on a 3+1D Causal Set (Candidate B)

*Date: 2026-12-18 · Block: E620–E629 / r625–r634 · Pre-registered before running simulations.*

## 1. Claims Being Tested and Headline Metrics
**Open questions (from E181, E184, E422, E490, Preprint v2 §9):**
1. **Spin-1 / Derivative coupling & gauge invariance:** Can Candidate B's 3+1D retarded propagator carry a physical Maxwell field (`A^mu`, `E`, `B`) from a conserved 4-current without breaking Lorenz gauge (`d_mu A^mu = 0`) or blowing up under derivative evaluation (`E = -nabla A^0 - d_t A`, `B = nabla x A`)?
2. **Spin-1/2 Dirac spinor & 1st-order vs 2nd-order evolution:** Can a 4-component Dirac wave packet propagate on the 3+1D causal set preserving spin/helicity, sharing one light cone with the photon, and does a **first-order** (`m^1`) Dirac propagator suffer `m^2` noise or alternating-sign `delta'(s^2)` heating?

**Headline task metrics (20 independent Poisson sprinklings per setting on CUDA GPU):**
1. **`s^2(A^mu)` & Lorenz gauge leak `L_gauge`:** Relative error power of `A_cs^mu` vs exact retarded `A_ref^mu` and transverse-vs-longitudinal power ratio `|k . A_cs(k)|^2 / (|k|^2 |A_cs(k)|^2)` across `N_s in {0, 3, 15}`.
2. **`s^2(E, B)` vs probe scale `L_probe`:** Relative error power of physical field strengths `(E_cs, B_cs)` reconstructed via local weighted regression on causal-set points at smoothing radius `L_probe in {1.0, 2.0, 3.0}` Planck lengths across `N_s in {0, 3, 15}`.
3. **`s^2(psi)`, spin/helicity drift `Delta h`, and light-cone ratio `v_f / v_gamma`:** For a 3D localized positive-helicity Dirac wave packet (`sig = 1.2, k_0 = 0.8`, `m in {0.0, 0.05, 0.10, 0.20}`) evolved with the exact 2nd-order causal-set propagator `psi = psi_0 - m^2 K_N psi`.
4. **1st-order Dirac `delta'(s^2)` dipole propagator (`S_R^{(0)}`) test:** Stability and `m`-scaling of `psi = psi_W + m S_R^{(0)} psi` for the homogeneous rest-frame spinor `exp(-i m t) u_0` (`T = 6.0`, `m in {0.05, 0.10, 0.20}`).

## 2. Falsifier
- **Causal-set EM gauge propagation fails** if `L_gauge` or `s^2(E, B)` remains `O(1)` at `L_probe = 3.0` (`N_s <= 15`) or fails to shrink as `L_probe` increases.
- **Causal-set Dirac propagation fails** if spin/helicity polarization degrades (`|Delta h| > 0.05` at `T = 5.5`), fermion packet speed deviates from the photon (`|v_f - v_gamma| > 0.05` at `m = 0`), or the 1st-order `delta'(s^2)` propagator explodes exponentially like E82.

## 3. Frozen Protocol
- **Geometry:** 3+1D causal frustum (`rho = 1`), `T = 6.0`, `R_0 = 13.5` (`V = (pi/3)(13.5^4 - 7.5^4) = 31,472` points), `20` seeds (`seed = 620000 + si`).
- **Spin-1 Conserved Current:** `P^{03} = -P^{30} = M_z(t, x) = exp(-(t-t_c)^2/(2 sig_t^2) - |x|^2/(2 sig_J^2)) * sin(omega*(t - t_c))`, giving `J^0 = -d_z M_z`, `J^3 = +d_t M_z`, `d_mu J^mu = 0` identically: (a) Planck-scale dipole (`sig_J=0.8, sig_t=0.55, om=2.0, t_c=1.6`) and (b) Mesoscopic dipole (`sig_J=1.8, sig_t=1.20, om=0.5, t_c=2.2`). Evaluated in the radiation shell `r in [2.2, 5.2]` at `t in [4.0, 5.8]`.
- **Spin-1/2 Dirac Packet:** Standard Dirac representation (`gamma^0 = diag(I_2, -I_2)`, `gamma^j = [[0, sigma_j], [-sigma_j, 0]]`), positive-energy positive-helicity spinor `u_+(k)` for each Fourier mode `k` in the `17^3` `k`-grid (`sig = 1.2, k_0 = 0.8, z_0 = -2.0`). `psi_0` solves `i gamma^mu d_mu psi_0 = 0`? Wait: for 2nd-order `psi = psi_0 - m^2 K_N psi`, `psi_0` solves `Box psi_0 = 0` with identical `(psi(0), d_t psi(0))`! For 1st-order `psi = psi_W + m S_R^{(0)} psi`, `S_R^{(0)}` is constructed using the exact continuum-mean `delta'(s^2)` causal layer difference `(n=0 minus n=1)` or local derivative of `K_N`.

## 4. Baselines and Null Controls (Run Before Headline)
1. **Continuum `d_mu J^mu = 0` & Lorenz gauge `d_mu A_ref^mu = 0`:** Verify exact 3D quadrature `A_ref^mu` satisfies `|nabla . A_ref + d_t A_ref^0| / |nabla A_ref| < 1e-2` and `E_ref, B_ref` satisfy `nabla . B_ref = 0`.
2. **`m = 0` Weyl/Dirac exactness:** Verify `s^2(psi) < 1e-12` and `Delta h = 0` at `m = 0`.
3. **Ensemble-mean unbiasedness of `A_cs^mu`:** Check `E[A_cs^mu - A_ref^mu]` against `0` across 20 seeds.
4. **Pure-dipole `delta'(s^2)` mean check:** Verify `E[S_R^{(0)}[1]] = -i gamma^0 t` on a causal set before running the 1st-order Dirac evolution.
