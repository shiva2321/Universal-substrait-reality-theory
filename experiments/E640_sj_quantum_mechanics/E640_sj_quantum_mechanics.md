# E640: Covariant Multi-Particle QM, Microcausality & Bell CHSH on Causal Sets

**Script:** `E640/r645_sj_bell_microcausality.py` (`E640`)  
**Outputs:** `E640/r645_output.txt`, `E640/r645_summary.json`, `E640/r645_sj_bell_microcausality.png`  
**Claim level:** `REPRODUCED` (20 independent Poisson causal-set seeds per dimension, exact linear algebra).

---

## 1. Plain Summary Verdict

1. **`E203`'s objection ("multi-particle QM requires A's preferred frame") applies ONLY to Bohmian pilot waves — NOT to covariant Sorkin–Johnston (SJ) causal-set QFT:**
   - Across 20 1+1D (`N=512`) and 20 3+1D (`N=800`) Poisson causal sets — for bare (`m=0`), massive (`m=2.0`), causally smeared (`N_s=10`), and 2nd-order Dirac envelope (`K_N`) propagators — the Pauli–Jordan commutator $\Delta = G_R - G_R^T$ vanishes **identically (`0.00e+00`) at all spacelike pairs**, and the SJ vacuum $W_{\text{SJ}}$ satisfies exact canonical commutation relations (`ccr_err = (2.08..5.17)e-15`).
   - Canonical conjugate mode pairs `(qA, pA)` and `(qB, pB)` localized in spacelike sub-diamonds commute identically (`[qA, qB] = 0.00e+00`), guaranteeing exact Tomonaga–Schwinger foliation independence, zero spacelike signalling, and exact Fock-algebra Tsirelson Bell violation ($S_{\text{Bell}} = 2\sqrt{2} = 2.828427$) **with zero preferred time frame**.
   - By contrast, the positive control with a small spacelike Gaussian leak (`sp_Delta = 5.00e-02`) immediately produces spacelike signalling (`[qA, qB] = 1.08e-05`).
2. **Honest Limits & Open Conceptual Gaps:**
   - Single-mode vacuum logarithmic negativity between the separated sub-diamonds is `E_N = 0.000` (a Bell pair must be prepared as a 2-particle excited state, not drawn from a single coarse diamond mode).
   - 3+1D Spacetime Entanglement Entropy (`SSEE`, `N=1000`, 10 seeds) still scales as volume rather than area at this finite size (`raw alpha = 1.28`, `5%` truncation `alpha = 1.02` vs `0.50` area target).
   - SJ QFT gives covariant multi-particle amplitudes / quantum measures, not single-outcome trajectory collapse.

---

## 2. Key Numbers

| Case (`20 seeds`) | `max |Delta_sp|` | `ccr_err` | `[qA, qB]` | `S_Bell` | `SSEE(raw/tr)` |
|---|---:|---:|---:|---:|---:|
| Control: 1+1D Lattice (`N=484`) | `0.00e+00` | `4.30e-15` | `0.00e+00` | `2.828427` | — |
| 1+1D Bare `m=0` | `0.00e+00` | `5.17e-15` | `0.00e+00` | `2.828427` | `15.07 / 5.34` |
| 1+1D Massive `m=2.0` | `0.00e+00` | `2.08e-15` | `0.00e+00` | `2.828427` | `15.06 / 5.33` |
| 1+1D Smeared `N_s=10` (causal) | `0.00e+00` | `2.15e-15` | `0.00e+00` | `2.828427` | `17.83 / 6.76` |
| 1+1D Acausal Control | `5.00e-02` | `5.40e-15` | `1.08e-05` | `2.828427` | `20.61 / 5.36` |
| 3+1D Bare `m=0` | `0.00e+00` | `3.14e-15` | `0.00e+00` | `2.828427` | `9.69 / 9.26` |
| 3+1D Massive `m=2.0` | `0.00e+00` | `3.13e-15` | `0.00e+00` | `2.828427` | `9.69 / 9.26` |
| 3+1D Smeared `N_s=10` | `0.00e+00` | `2.91e-15` | `0.00e+00` | `2.828427` | `9.35 / 8.93` |
| 3+1D Dirac `K_N` envelope | `0.00e+00` | `3.17e-15` | `0.00e+00` | `2.828427` | `9.69 / 9.26` |
