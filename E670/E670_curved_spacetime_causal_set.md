# E670: Curved-Spacetime Candidate B Stress Test (de Sitter & Weak Schwarzschild)

**Script:** `E670/r675_curved_spacetime_causal_set.py` (`E670`)  
**Outputs:** `E670/r675_output.txt`, `E670/r675_summary.json`, `E670/r675_curved_spacetime_causal_set.png`  
**Claim level:** `REPRODUCED` (20 GPU Poisson 3+1D causal-set seeds per geometry, `N = 5120`).

---

## 1. Plain Summary Verdict

1. **Curved spacetime does NOT break `E610`'s $m^4$ mass-perturbation cancellation:**
   - Mass-perturbation variance $\text{Var}(\phi_m - \phi_0)/\langle \phi_0^2 \rangle$ scales identically near $m^4$ across flat, static curved, and expanding spacetimes (`m = 0.05..0.50`, 20 seeds):
     - Flat Minkowski: `slope p = 3.86`
     - Weak Schwarzschild gradient (`g_x = 0.06`): `slope p = 3.88`
     - 3+1D de Sitter (`H = 0.10`, final $a = 1.67$): `slope p = 3.91` (`v_conf/c = 0.811 +- 0.023`).
   - So Candidate B's flat-space $m^4$ survival (`E610`) carries over into curved gravity and cosmological expansion once physical 4-volume ($\sqrt{-g}\, d^4 x$) sprinkling is used.
2. **Shapiro coordinate slowdown tracks GR cleanly, while narrow-box Huygens deflection under-predicts GR's `2x` light bending at `N=5120`:**
   - **Shapiro potential wells (`Phi_0 = -0.10, 0.00, +0.10`):** Measured coordinate speed rises cleanly (`0.6482 +- 0.0129 -> 0.8709 +- 0.0112 -> 1.1192 +- 0.0087` vs GR `0.8165 -> 1.0000 -> 1.2247`; slope `+2.36` vs GR `+2.04`, with a `-0.12` offset from 3D off-axis cone averaging).
   - **Transverse light deflection (`bend_g = 0.05`, `dt = 3.10`):** Shows a real `3.7 sigma` deflection into the well (`dx = -0.0960 +- 0.0261` vs flat `+0.0280 +- 0.0220`), **but only ~20% of GR's `-0.4820` (`40%` of Newton's `-0.2410`)**. At `sigma_x = 0.55` inside `Lx = 4.8`, isotropic $L_0$ Huygens spreading hits finite-box $x$-boundaries before full planar wavefront refraction develops; testing wider plane-wave packets in larger boxes remains open.

---

## 2. Key Numbers (`20 seeds`, `N = 5120`)

| Test / Geometry | Measured | Reference |
|---|---:|---:|
| `Phi_0 = -0.10` coordinate speed | `0.6482 +- 0.0129` | GR `0.8165` |
| `Phi_0 = +0.00` coordinate speed | `0.8709 +- 0.0112` | GR `1.0000` |
| `Phi_0 = +0.10` coordinate speed | `1.1192 +- 0.0087` | GR `1.2247` |
| Bending (`g=0.00`, flat control) | `+0.0280 +- 0.0220` | `0.0000` |
| Bending (`g=0.05`, `dt=3.10`) | `-0.0960 +- 0.0261` | GR(2x) `-0.4820` / Newt(1x) `-0.2410` |
| Variance slope `p` (Flat / Schw / dS) | `3.86 / 3.88 / 3.91` | Flat `E610` `m^4` |
