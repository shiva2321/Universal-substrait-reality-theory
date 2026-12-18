# E650 Pre-Registration — 3+1D Causal-Set Weyl Chirality & Division-Algebra / Coupling Audit

**Experiment ID:** `E650` (`r655_weyl_and_octonions.py`)  
**Target Block:** Block 2 — *"Why 3 generations, 3 quark colors, chiral (left-only) weak force, the Higgs scale, and the specific Planck-scale coupling values (1/alpha ~ 33, 49, 53)."*  
**Date:** 2026-12-18  
**Status:** Pre-registered before running simulations.

---

## 1. Two Independent Tests Pre-Registered

### Part A — Intrinsic 3+1D Weyl Spinors on Poisson Causal Sets (GPU, 20 seeds)
- **Question:** Without adding a 5th spatial dimension (Kaplan wall `E520/E560`), can a massless 2-component left-handed Weyl propagator on a 3+1D Poisson causal set propagate at $v = c$ with preserved helicity $\langle \sigma_z \rangle \to -1$ (no Nielsen–Ninomiya wrong-helicity mirror doubler) and bounded link variance $s^2 < 0.3$?
- **Setup (adapted directly from `E620` 3+1D GPU cylinder engine, `N = 4096` points, `T = 6.0`, `20 seeds`):**
  1. **Control (Lattice / Continuum Reference):** Analytical continuum Green's-function derivative on the same `z`-slab source (`-k0` carrier along `+z`, pure left-handed spinor `(0, 1)` so continuum $\langle \sigma_z \rangle = -1.000$ and $v_f / c = 1.000$).
  2. **Causal-Set Test 1 (2nd-order Weyl `i bar_sigma^mu d_mu` on smeared `K_0`):** Measure amplitude mean, signal variance $s^2$, forward velocity $v_f / c$, and **helicity purity $\langle \sigma_z \rangle$** across smearing scales `L_probe in {0.5, 1.0}` and `N_s in {0, 10}`.
  3. **Causal-Set Test 2 (Bare 1st-order link `bar_sigma^mu Delta x_mu L_0`):** Test if bare directional causal links suffer the same $O(1)$ variance blow-up as `E620`'s 1st-order Dirac `delta'(s^2)` or flip helicity (`<Sigma_z> -> 0`).
  4. **Causal-Set Test 3 (Chiral $SU(2)_L$ link phase twist):** Apply a local $U(1)_L$ / $SU(2)_L$ phase gradient purely to the left-handed Weyl propagator and check gauge-covariant phase shift & helicity retention.

### Part B — Exact Algebraic Verification of $\mathbb{C}\otimes\mathbb{O}$ / $\mathbb{C}\ell(6)\otimes\mathbb{C}\ell(4)$ & Planck Couplings
- **Question:** Does the 4-division-algebra chain ($\mathbb{R}\otimes\mathbb{C}\otimes\mathbb{H}\otimes\mathbb{O}$) genuinely **derive** `SU(3)_c x SU(2)_L x U(1)_Y`, exact chirality, **3 generations**, and `(33.05, 49.15, 52.90)` without smuggling `3` or extra postulates in?
- **Exact Checks:**
  1. Build explicit 8x8 octonion left-multiplication algebra ($L_{e_a}$), lift to $\mathbb{C}\otimes\mathbb{O} \cong \mathbb{C}\ell(6)$ (`64` complex dimensions), verify **1 generation** of `SU(3)_c x U(1)_em` charges `{0, +-1/3, +-2/3, +-1}` from Witt ladder operators ($a_j = \frac{1}{2}(-e_j + i e_{j+3})$).
  2. Test how many **linearly independent, gauge-commuting SM generations** actually fit inside $\mathbb{C}\otimes\mathbb{O}$ vs $\mathbb{C}\otimes\mathbb{H}\otimes\mathbb{O}$ (`1` vs `3` + mirror/triality overlaps).
  3. Evaluate 2-loop SM running to $M_{\text{Pl}}$ and compare `(1/alpha_1, 1/alpha_2, 1/alpha_3)` against `5/3` GUT norm vs raw `U(1)_Y` trace normalizations (`sin^2 theta_W`, `Tr(Y^2)`).

---

## 2. Falsifiers

- In Part A: If the 2nd-order Weyl propagator shows $|\langle \sigma_z \rangle + 1| < 0.05$, $v_f / c \in [0.95, 1.05]$, and $s^2 < 0.30$ across 20 seeds, then 3+1D Poisson causal sets **evade** Nielsen–Ninomiya doubling at $m = 0$ *without* a 5th dimension; if $s^2 > 0.5$ or $\langle \sigma_z \rangle$ flips/washes out ($>-0.85$), intrinsic 3+1D discrete Weyl fails without smoother regularization or 4+1D walls.
- In Part B: Report exact dimensions, ranks, and commutator errors honestly; state which parts (`SU(3)_c`, `U(1)_em` charges, `1` chiral generation) follow strictly from Hurwitz/Witt vs which parts (`3` generations via triality selection, Higgs scale, `(33, 49, 53)`) still require extra postulates.
