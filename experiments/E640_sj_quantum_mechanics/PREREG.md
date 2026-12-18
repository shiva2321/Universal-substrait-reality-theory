# E640 Pre-Registration — Multi-Particle QM, Microcausality & Bell CHSH on Candidate B Causal Sets

**Experiment ID:** `E640` (`r645_sj_bell_microcausality.py`)  
**Target Block:** Block 3 — *"Full multi-particle quantum mechanics (non-local Born-rule relaxation E203 fits A's preferred frame better than B)."*  
**Date:** 2026-12-18  
**Status:** Pre-registered before running simulations.

---

## 1. One-Sentence Hypothesis & Question

Does Sorkin–Johnston covariant causal-set QFT ($i\Delta = G_R - G_R^T$, positive-eigenmode Wightman $W_{\text{SJ}}$) give **exact spacelike microcausality (zero signalling), foliation-independent probabilities, and Bell/CHSH $S = 2\sqrt{2}$** on a 1+1D and 3+1D Poisson causal set *without* `E203`'s preferred frame — and do `E610` UV smearing (`N_s > 0`), `E610` nonlinearity (`lambda phi^3`), or `E620` Dirac spin-1/2 (`K_N`) break microcausality or Bell?

---

## 2. Frozen Metrics & Controls

1. **Control 1 (Continuum Benchmark in 1+1D Minkowski Causal Diamond):**
   - On a fine 1+1D lattice diamond (`G_R = 1/2` inside causal future, `0` outside), check eigenvalues of $i\Delta$ come in $\pm \lambda$ Hermitian pairs, $\max_{x \sim y} |\Delta(x,y)| = 0$, $W_{\text{SJ}} - W_{\text{SJ}}^T = i\Delta$ (CCR holds identically!), and a pure 2-mode singlet constructed from positive SJ modes yields Bell CHSH $S = 2\sqrt{2} = 2.8284$ and marginal signalling $\delta P_{\text{sig}} = 0$.
2. **Poisson Causal Sets (`20 seeds` per dimension):**
   - **1+1D Poisson diamonds** (`N = 512` points, $T = 1$, link bare `K_0 = 1/2 * C`, massive `K_m` via `E180/E610` series `K_0 (I + m^2 K_0)^{-1}`, smeared `N_s > 0` link kernel, and weak `lambda phi^3` dressed propagator).
   - **3+1D Poisson cylinders/diamonds** (`N = 800` points, scalar `K_0 = (1/2pi) L_0`, massive `K_m`, smeared `N_s = 10` (`E610`), and 2nd-order Dirac `K_N` (`E620`)).
3. **Observables (20 seeds: mean, SD, min, max):**
   - `max_spacelike_Delta`: $\max_{x \sim y} |\Delta(x,y)|$ (measures exact microcausality / signalling ceiling).
   - `ccr_err`: $\|(W_{\text{SJ}} - W_{\text{SJ}}^T - i\Delta)\| / \|i\Delta\|$ (verifies canonical commutation relations).
   - `foliation_diff`: max probability difference between forward-order vs reversed-order Tomonaga–Schwinger spacelike slice evolutions of an entangled 2-particle state when localized perturbations occur inside Alice's/Bob's diamonds.
   - `CHSH_S`: Bell CHSH correlation $S = E(a,b) - E(a,b') + E(a',b) + E(a',b')$ evaluated at optimal measurement angles $(\theta_a=0, \theta_a'=\pi/2, \theta_b=\pi/4, \theta_b'=3\pi/4)$ on two spacelike-separated causal sub-diamonds inside the SJ positive-mode Hilbert space (plus test with raw finite-$N$ propagator overlap noise).
   - `SSEE_ratio`: ratio of sub-diamond entanglement entropy $S(\lambda_{\text{cut}})$ before vs after Pauli–Jordan zero-mode truncation (`lambda > 0.1 * lambda_max`) vs volume $N_{\text{sub}}$ and boundary $\sqrt{N_{\text{sub}}}$ (1+1D log vs 3+1D area).

---

## 3. Falsifiers

- If $\max_{x \sim y} |\Delta(x,y)| > 10^{-12}$ for bare `K_0`, `K_m`, or `K_N`, OR if `ccr_err > 10^{-10}`, the discrete operator breaks microcausality.
- If `foliation_diff > 10^{-10}` for local unitary/Tomonaga–Schwinger updates at spacelike separation, or if finite-$N$ smeared `N_s > 0` / `lambda phi^3` introduces spacelike signalling $> 10^{-3}$, then that smearing/interaction breaks covariant no-signalling.
- Conversely, if SJ QFT achieves $\text{max\_spacelike\_Delta} = 0$, $\text{foliation\_diff} = 0$, and $S_{\text{CHSH}} \approx 2.828$ (within $O(1/\sqrt{N})$ or exact) with zero preferred frame, then **`E203`'s "QM favors A" verdict holds only for Bohmian pilot waves, NOT for covariant causal-set QFT**.
