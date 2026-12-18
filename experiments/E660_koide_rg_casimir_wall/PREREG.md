# E660 Pre-Registration — Koide RG Attractor Test & Casimir / Goldberger–Wise Domain-Wall Hierarchy

**Experiment ID:** `E660` (`r665_koide_and_casimir_wall.py`)  
**Target Block:** Block 1 — *"Why the electron is $10^{-23}$ Planck masses (and why Koide's $u^2 = 2$ holds for charged leptons)."*  
**Date:** 2026-12-18  
**Status:** Pre-registered before running simulations.

---

## 1. Two Untested Dynamical Hypotheses Pre-Registered

### Part A — Is Koide $u^2 = 2$ an RG Dynamical Attractor (or Unstable Repeller/Flow)?
Prior entries (`E260–E269`, `E280–E288`) ruled out ensemble averages, naive 3-site rings (`V = -t`), and scalar Koide potentials without SUSY, leaving open whether **renormalization-group (RG) flow** can drive arbitrary UV Yukawa eigenvalues toward $Q = 2/3$ ($u^2 = 2$) at $M_Z$:
- **Test 1 (Exact SM 1-loop/2-loop Lepton Yukawa RGEs from $M_{\text{Pl}}$ to $M_Z$):**
  Start 500 random hierarchical 3-eigenvalue UV Yukawa tuples $(y_1, y_2, y_3)$ covering $Q_{\text{UV}} \in [0.40, 0.95]$ AND exact $Q_{\text{UV}} = 2/3$, evolve down to $M_Z$ under SM gauge + top/Higgs Yukawa running, and measure:
  - Distribution shift $Q_{\text{IR}} - Q_{\text{UV}}$ and whether $\sigma(Q)$ **shrinks** (attractor) or **widens/drifts** (non-attractor).
- **Test 2 ($Z_3$-Circulant Scalar / Yukawa Attractor Toy Model):**
  Couple a 3-generation Yukawa matrix $Y = a I + b e^{i\delta} S + b e^{-i\delta} S^\dagger$ (with $u = 2b/a$) to a self-interacting Yukawa sector $\beta_Y = c_1 Y^3 - c_2 \text{Tr}(Y^\dagger Y) Y - c_g Y$ (general Pendleton–Ross / fixed-point flow structure) and measure exact fixed points of $u(t)$: does ANY physically unitary/renormalizable sign choice of $(c_1, c_2)$ have $u^2 = 2$ as a stable IR fixed point (vs $u \to 0$ universal or $u \to 4$ degenerate single-heavy)?

### Part B — Dynamical Casimir + Goldberger–Wise Stabilization of Domain-Wall Thickness ($m_e \sim 10^{-23} M_{\text{Pl}}$)
Prior entries (`E290–E295`, `E560`) established that a Kaplan/Jackiw–Rebbi chiral domain wall beats the Compton wall (`E271`), giving $v/M_{\text{Pl}} \sim e^{-38.4}$ and $m_e/M_{\text{Pl}} \sim e^{-51.5}$, leaving the wall thickness $M_0 d \approx 51.5$ as an input (`E295`: "a medium law for the hidden size").
- **Test 1 (Pure 1-loop Casimir + Bulk $\Lambda_5$ Stabilization on $S^1/\mathbb{Z}_2$):**
  Minimize $V_{\text{eff}}(d) = \Lambda_5 d + \sigma_{\text{brane}} - \frac{c_{\text{Cas}} \hbar c}{d^4}$ for natural $O(1)$ parameters, compute equilibrium $M_0 d_{\text{eq}}$, radion mass $m_{\text{rad}}$, and MICROSCOPE free-fall $\beta = d \ln d / d \phi$ against `E293`'s limit ($\beta < 3 \times 10^{-11}$, $m_{\text{rad}} \ge 4\text{ meV}$).
- **Test 2 (Goldberger–Wise Scalar Stabilization for $k d \approx 38.4$ Weak Scale + Bulk Fermion Localization for $y_e = 2 \times 10^{-6}$):**
  Minimize exact GW bulk-scalar potential on a warped 5D interval (`AdS_5` curvature $k \sim M_5$, bulk scalar mass $m_\Phi^2 / k^2 \equiv 4 \epsilon$), check what $O(1)$ ratio $\epsilon$ yields $k d = 38.4$ (and $m_e/M_P = 10^{-23}$ via bulk fermion profile $c_L, c_R \in [-0.6, 0.6]$), and compute $m_{\text{rad}}$ and $\beta$ vs `E293` & LHC radion bounds!

---

## 2. Falsifiers

- In Part A: If $\text{std}(Q_{\text{IR}}) \ge \text{std}(Q_{\text{UV}})$ or $Q = 2/3$ is NOT an attracting fixed point of any renormalizable cubic Yukawa flow ($u \to 0$ or $u \to 2$ only, never $\sqrt{2}$), then **RG fixed points cannot explain Koide $u^2 = 2$**.
- In Part B: Report honestly whether pure Casimir fails `m_rad` or needs tuning, while Goldberger–Wise + bulk fermion localization solves $e^{-38.4}$ and $e^{-51.5}$ with $O(10)$ bulk parameters (or moves a smaller tuning into $\epsilon$ and $c_f$) and passes `E293`.
