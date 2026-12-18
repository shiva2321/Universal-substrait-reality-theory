# E650: 3+1D Weyl Causal Set & Octonionic Division-Algebra / Coupling Audit

**Script:** `E650/r655_weyl_and_octonions.py` (`E650`)  
**Outputs:** `E650/r655_output.txt`, `E650/r655_summary.json`, `E650/r655_weyl_and_octonions.png`  
**Claim level:** `REPRODUCED` (Part A: 20 GPU Poisson 3+1D causal-set seeds, `N=4096`) + `IMPLEMENTED` / exact algebraic verification (Part B).

---

## 1. Plain Summary Verdict

1. **Intrinsic 3+1D Weyl chirality on a Poisson causal set works ONLY with finite-neighborhood derivative smoothing — bare links fail and invert helicity:**
   - **Bare link 1st-order Weyl (`N_s=0`):** Fails completely (`<sigma_z> = +0.3130 +- 0.0775` — wrong helicity sign — with huge jitter `s^2 = 4.9570 +- 0.7555` and speed `0.771c`), echoing `E620`'s `delta'(s^2)` failure.
   - **2nd-order Smoothed Weyl (`i (d_t + sigma.grad) K_0`):** Without any 5th dimension, propagates a single-handed left Weyl packet cleanly with `<sigma_z> = -0.8563` (`L_p=0.55`, `s^2=0.626`, `0.891c`), improving to **`<sigma_z> = -0.9525 +- 0.0180` (`v_f/c = 0.935`)** when combined with `N_s=10` causal smearing (`s^2 = 0.937` at `N=4096`). Notice `E560`'s mirror-doubling problem (`<sigma_z> -> 0`) is suppressed to ~5–15% by causal irregularity + `K_0` smoothing, though `s^2` remains `0.6–0.9` (needs larger `N` / cleaner `K_0` gradient to match scalar `s^2 ~ 0.19`). Note that an orientation / complex structure (`i bar_sigma^mu`) is still supplied on the poset (`E520`: pure causal order is parity-symmetric).
2. **Division Algebras ($\mathbb{R}\otimes\mathbb{C}\otimes\mathbb{H}\otimes\mathbb{O}$) derive *1* chiral generation's color + charge strictly (`0.00e+00` error), NOT 3 independent generations or the values `(33, 49, 53)` without extra structure:**
   - Explicitly constructed `L_a` on $\mathbb{R}^8$ (`Cl(7)` error `0.00e+00`), complexified $\mathbb{C}\ell(6)$ (rank `64`), and Witt ladder `[(1,3), (2,6), (4,5)]` (`CAR` error `0.00e+00`, vacuum null error `5.42e-16`).
   - Its 8-dim minimal left ideal $S^u$ reproduces **`[0.0, 1/3, 1/3, 1/3, 2/3, 2/3, 2/3, 1.0]`** ($\nu, 3\times \bar d, 3\times u, e^+$) and `SU(3)` of rank `8` commuting to `0.00e+00` with `Q` **with zero free inputs** once Hurwitz's division algebras and `e7` complex splitting are chosen.
   - **Where extra postulates still enter:** Inside $\mathbb{C}\ell(6) = M_8(\mathbb{C})$, the 8 column ideals only hold 1 SM generation; obtaining 3 independent chiral generations (`Furey & Hughes 2025`, *PLB*) requires invoking a separate `Spin(8)` trio-of-trialities assignment across $\mathbb{R}\otimes\mathbb{C}\otimes\mathbb{H}\otimes\mathbb{O}$ plus Higgs breaking.
3. **Planck-scale couplings (`33.05, 49.15, 52.90`) insight:**
   - In GUT `5/3` normalization, `1/alpha_1 = 33.05` sits ~40% below `(49.15, 52.90)`. In **raw un-rescaled hypercharge $Y$**, `1/alpha_Y = (5/3) * 33.05 = 55.08`, meaning all three raw couplings at $M_P$ sit in a tight ~10% band `(55.08, 49.15, 52.90)`. Still `4.6 bits` (`E330`), not a forced derivation of `(33, 49, 53)` or `53.0`.
