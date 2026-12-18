# E680 Pre-Registration — High-N Continuum Scaling (Weyl & Spin-1 EM) + Higgs/SU(2) Causal Links

**Experiment ID:** `E680` (`r685_highN_and_higgs_su2.py`)  
**Questions:**
1. As 3+1D Poisson causal-set density increases (`N = 2048 -> 4096 -> 8192 -> 12288` on RTX 3060 GPU), does `E650`'s smoothed Weyl jitter `s^2` and `E620`'s Spin-1 `(E,B)` jitter converge toward zero (`s^2 ~ N^{-gamma}`) while `<sigma_z> -> -1.000`, or hit a nonzero floor?
2. Does coupling a **Higgs doublet condensate `v`** + **`SU(2)` unitary parallel-transport link phases** directly onto a 3+1D Poisson causal set generate covariant mass (`m = y v`) and gauge-invariant holonomy without breaking `v = c` or `m^4` cancellation?

**Date:** 2026-12-18  
**Status:** Pre-registered before running simulations.

---

## 1. Frozen Protocol

### Part A — Continuum Density Scaling (`N in {2048, 4096, 8192, 12288}`, 12 seeds/point on GPU)
- **Weyl left-handed smoothed (`L_p = 0.65 * (4096/N)^{1/4}`, `N_s = 0` and fixed `L_p = 0.65`):** Measure `<sigma_z>`, `s^2`, `v_f/c` vs `N`, fitting power-law $s^2 \propto N^{-\gamma}$.
- **Spin-1 EM (`A^mu` potential & `(E, B)` curl derivative):** Measure `s^2` and `v_f/c` across `N = 2048..12288` on `L_probe = 0.70` and scaling $L_p \propto N^{-1/4}$.

### Part B — Higgs Condensate `v` + `SU(2)_L` Parallel Transport on 3+1D Causal Sets (20 seeds, `N = 4096`)
- Assign each node $i$ an $SU(2)$ gauge orientation $g_i \in SU(2)$ (pure gauge control: $U_{ij} = g_i g_j^\dagger$; plus curved field-strength $F_{\mu\nu} \ne 0$: $U_{ij} = \exp(i B_0 \frac{x_i y_j - y_i x_j}{2} \tau_3)$ Aharonov–Bohm/magnetic flux along $z$).
- Propagate 2-component Weyl/Dirac doublet through $U_{ij}$-dressed `K_0` and Higgs mass $m_H = y v$ via $(I + (y v)^2 K_{\text{op}}(U))^{-1} K_{\text{op}}(U)$:
  1. **Gauge invariance control (`U = g_i g_j^\dagger`):** Verify $|\psi_g(x)|^2$ matches zero-field $|\psi_0(x)|^2$ to `< 1e-12` (exact local `SU(2)` covariance on discrete causal links!).
  2. **Higgs mass generation & variance:** Verify `Var(phi_{yv} - phi_0) ~ (yv)^{4.0}` cleanly in `SU(2)`-gauged causal background and check Lorentz/helicity retention.
  3. **Magnetic flux deflection / holonomy:** Verify $F_{\mu\nu} \ne 0$ shifts doublet spin/isospin components coherently (`tau_3 = +1` vs `-1` opposite phase).
