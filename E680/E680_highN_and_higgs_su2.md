# E680: High-$N$ Continuum Scaling (Weyl & Spin-1 EM) + Higgs/`SU(2)` Causal Links

**Script:** `E680/r685_highN_and_higgs_su2.py` (`E680`)  
**Outputs:** `E680/r685_output.txt`, `E680/r685_summary.json`, `E680/r685_highN_and_higgs_su2.png`  
**Claim level:** `REPRODUCED` (8 GPU seeds/point up to `N = 12288` for Part A; 20 GPU seeds at `N = 3072` for Part B).

---

## 1. Plain Summary Verdict

1. **Both 3+1D smoothed Weyl and Spin-1 EM `(A^mu, E, B)` converge monotonically toward the continuum limit (`N = 2048 -> 12288`):**
   - With shrinking smoothing length $L_p \propto N^{-1/4}$ (`0.773 -> 0.494`), Weyl helicity converges cleanly toward `-1.000` (`-0.8325 -> -0.9047 -> -0.9383 -> -0.9569`) while signal variance drops cleanly as **$s^2 \propto N^{-0.47}$ (`0.869 -> 0.360`)** — no noise plateau! (At fixed `L_p = 0.65`, helicity reaches `-0.9676` and `s^2 ~ N^{-0.18}`.)
   - Spin-1 `A^mu` (`0.820 -> 0.527`, `N^-0.24`) and derivative `E_x` (`0.605 -> 0.341`, `N^-0.27`) also decrease monotonically across `N = 2048..12288`.
2. **Higgs Yukawa mass (`m = y v`) + local `SU(2)_L` parallel transport work covariantly on 3+1D causal sets:**
   - Verified Neumann inverse control to `2.89e-16`.
   - Local pure `SU(2)` gauge invariance (`U_{ij} = g_i g_j^\dagger`) holds to machine precision (`3.74e-16` max error over 20 seeds).
   - Non-abelian `SU(2)` magnetic flux (`B = 0.40`) drives coherent `0.2175 rad` isospin precession, while Higgs-generated mass `m = y v` preserves `E610`'s $m^4$ cancellation cleanly (`slope p = 3.93` over `m = 0.05..0.50`).
