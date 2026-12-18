# E660: Koide $u^2=2$ RG Attractor Test & Dynamical Stabilization of the $10^{-23} M_P$ Wall

**Script:** `E660/r665_koide_and_casimir_wall.py` (`E660`)  
**Outputs:** `E660/r665_output.txt`, `E660/r665_koide_and_casimir_wall.png`  
**Claim level:** `CONTROLLED` (400-start RG sweep + exact analytical/numerical modulus stabilization).

---

## 1. Plain Summary Verdict

1. **Koide's $u^2 = 2$ (`Q = 2/3`) is NOT a renormalization-group attractor (REFUTED):**
   - Across 400 random hierarchical UV Yukawa starts evolved from $M_{\text{Pl}}$ to $M_Z$: spread $\text{std}(Q)$ does NOT shrink (`0.1921 -> 0.1921` in SM; `0.1921 -> 0.1920` at large $y_\tau \sim 0.8$), and an exact UV Koide state drifts downward (`Q = 0.666664 -> 0.641981` at large $y_\tau$).
   - Across all sign choices of a general cubic $Z_3$-circulant Yukawa flow $dY/dt = Y(c_1 Y^2 + c_2 \text{Tr}(Y^2) - 0.3)$, trajectories flow to **three equal masses (`Q -> 0.34..0.40`)** or **one heavy mass (`Q -> 1`)**, with only `0–2%` passing near `2/3` transiently. So RG dynamics cannot produce $u^2 = 2$.
2. **Dynamical stabilization of the $10^{-23} M_P$ domain-wall hierarchy (`E290` / `E560`) DOES work via Goldberger–Wise + bulk fermion localization (with $O(1)$ inputs instead of `10^-23`), while pure Casimir still needs a `10^-10` tension:**
   - **Pure 5D Casimir (`B1`):** Requires $\Lambda_5 / M_P^5 = 5.51 \times 10^{-10}$ (moves a milder tuning into bulk vacuum energy), giving $m_{\text{rad}} = 4.60 \times 10^{15}\text{ GeV}$ (easily clearing `E293`'s $4\text{ meV}$ bound).
   - **Goldberger–Wise Warped 5D (`B2`):** With purely $O(1)$ parameters — brane scalar ratio $v_0/v_1 = 3.0$ and bulk scalar mass $m_\Phi / k = 0.338$ ($\epsilon = 0.0286$) — the warp factor dynamically locks $k d = 38.44$, producing the weak scale $v_{\text{EW}}/M_P = 2 \times 10^{-17}$ ($m_{\text{rad}} \approx 46.0\text{ GeV}$, range $4.3 \times 10^{-18}\text{ m}$, zero macroscopic MICROSCOPE shift, and `E560` $\tau$ right-handed weak leak $\epsilon_R = 2.1 \times 10^{-3}$ at $250\text{ GeV}$ or $3.3 \times 10^{-5}$ at $2\text{ TeV}$, well below PDG `0.17`).
   - On that exact same `kd = 38.44` warped interval, a bulk fermion zero-mode parameter $c_L = 0.831$ (with right-handed Higgs overlap, or $c_L = c_R = 0.666$) yields $y_e = 2.94 \times 10^{-6}$, hence **$m_e = 10^{-23} M_P$ from $O(1)$ bulk parameters** ($0.34, 0.83, 3.0$). What remains an input is the *value* $c_L = 0.831$ (and why there are 3 generations with $c_1, c_2, c_3$).
