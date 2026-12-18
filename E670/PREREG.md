# E670 Pre-Registration — Curved-Spacetime Candidate B Stress Test (de Sitter & Weak Schwarzschild)

**Experiment ID:** `E670` (`r675_curved_spacetime_causal_set.py`)  
**Question:** Do Candidate B's 3+1D retarded propagators (`K_m`, Dirac `K_N`, and `A^mu`/scalar null rays) obey **General Relativity kinematics** — Shapiro coordinate slowdown, gravitational redshift, cosmological wavelength stretching $a(\eta)$, and massive equivalence-principle variance scaling $s^2 \sim m^4$ — on a **curved 3+1D Poisson causal set**?  
**Date:** 2026-12-18  
**Status:** Pre-registered before running simulations.

---

## 1. Frozen Geometries & Controls (20 Poisson seeds per geometry, `N = 5120`, GPU `float64`/`complex128`)

1. **Control (Flat Minkowski Cylinder `H=0, Phi=0`):**
   - `T = 5.0`, transverse `[0, 3.2)^2`, `z in [0, 6.0]`, verify `v_coord / c = 1.00 +- 0.02`, frequency shift `0.00`, and `s^2 ~ m^{4.0}` (`E610/E620` baseline).
2. **Geometry 1 (3+1D Flat-Sliced de Sitter Expansion, conformal factor $a(\eta) = 1 / (1 - H_{\text{conf}} \eta)$ with $a(\eta_{\text{det}}) / a(\eta_{\text{src}}) = 1.50$):**
   - Sprinkle points uniformly in physical 4-volume $\sqrt{-g} d^4 x = a(\eta)^4 d\eta\, d^3x$ (so local density $\rho_{\text{phys}} = N / V_{\text{phys}}$ is constant, and coordinate causal matrix $C$ uses exact null cone $\Delta\eta > |\Delta\vec{x}|$).
   - **Check 1 (Null ray & Wavelength redshift):** Propagate carrier $e^{i k_0 (z - \eta)}$ through conformal scalar `K_0^{\text{conf}} = (\sqrt{\rho_{\text{phys}}}/2\pi) L_0 / (\rho_{\text{phys}} a_x a_y)$ vs un-weighted `L_0`: measure coordinate speed $d z / d \eta$ (`= 1.000` in conformal time) and physical frequency redshift ($\omega_{\text{phys}} \propto 1/a \implies k_{\text{coord}}$ conserved!).
   - **Check 2 (Massive `K_m` on expanding causal set):** Solve $(I + m^2 K_{\text{op}}) \phi = K_{\text{op}} J$ with physical 4-volume $1/\rho_{\text{phys}}$ and measure `s^2` across `m in {0.0, 0.25, 0.50, 1.0}` — does expansion break `E610`'s $m^4$ cancellation or preserve it?
3. **Geometry 2 (Weak Static Gravitational Field / Isotropic Schwarzschild Metric in vertical `z` gradient $\Phi(z) = \Phi_0 + g_N (z - z_0)$):**
   - Exact static weak-field metric: $ds^2 = -(1 + 2\Phi(z)) dt^2 + (1 - 2\Phi(z)) (dx^2 + dy^2 + dz^2)$, with constant weak gradient $g_N = +0.06$ (`Phi` spans `[-0.12, +0.12]`, `|2 Phi| <= 0.24 < 1` kept causal everywhere via exact conformal/optical path-integrated null condition: coordinate speed $c_{\text{coord}}(z) = \sqrt{(1+2\Phi)/(1-2\Phi)} \approx 1 + 2\Phi(z)$, exact local light-cone integration!).
   - Sprinkle points uniformly in physical 4-volume $\sqrt{-g} \approx (1 - 2\Phi(z))$ (`dt dx dy dz`).
   - **Measure 4 GR observables directly from causal-set propagation (20 seeds):**
     1. **Shapiro delay / Coordinate speed $v_{\text{coord}}$:** Compare null pulse centroid at $\Phi = -0.10$ (`g_N` uphill vs downhill or $\Phi_0 = -0.08$ vs $\Phi_0 = +0.08$ wells!) against exact GR $c_{\text{coord}} = \sqrt{(1+2\Phi)/(1-2\Phi)}$.
     2. **Gravitational redshift $\Delta \omega / \omega_0$:** Launch carrier at $\Phi_{\text{src}} = -0.08$ into $\Phi_{\text{det}} = +0.08$ (`Delta Phi = +0.16`): exact GR shifts local physical frequency $\omega_{\text{phys}} \propto (1 + \Phi)^{-1} \implies \Delta\omega_{\text{phys}}/\omega_0 = -\Delta\Phi$ (while coordinate frequency $\omega_{\text{coord}}$ is conserved, physical local proper-time wavevector $k_z^{\text{phys}} = k_z / (1-\Phi)$ shifts by $+2\Delta\Phi$? Let's track coordinate phase `exp(-i w_0 t)` directly and check proper-time projection $(1 + \Phi) \partial_t$ -> $\omega_{\text{phys}}(z) = \omega_0 / \sqrt{1+2\Phi(z)}$!).
     3. **Equivalence-principle free fall ($a_{\text{fall}}$) of massive scalar `K_m` & 2nd-order Dirac `K_N`:** Launch massive packet ($v_0 \approx 0$, or forward beam deflected across $\nabla\Phi$ in $x$-direction!) in transverse gravitational potential $\Phi(x) = g_\perp x$ ($g_\perp = 0.05$) and measure centroid deflection $\Delta x$ vs GR geodesic prediction $\Delta x_{\text{GR}} = -\frac{1}{2} g_\perp T^2$ (for `m=0` light bending $\Delta x_{\text{light}} = -g_\perp T^2$ — **factor of 2 GR light-bending test!!** Wait: exact weak-field GR gives $\ddot{x} = -\nabla\Phi$ for non-relativistic massive particles and $\ddot{x} = -2\nabla\Phi$ (twice Newton!) for relativistic photons!).
     4. **Curved-space variance law (`s^2` vs `m`):** Verify whether `s^2` under $\Phi(x) = g_\perp x$ stays bounded and follows $m^4$ (`E610`), or blows up into `m^2`!

---

## 2. Falsifiers

- **Shapiro / Geodesic Light Bending:** If a massless scalar/Dirac causal-set beam in $\Phi(x) = g_\perp x$ follows Newtonian factor `1x` instead of GR **`2x` light deflection**, OR shows zero deflection (`< 3 sigma` from 0), curved causal-set propagation fails GR's spatial metric test.
- **Mass Variance Law:** If switching on spacetime curvature ($\Phi \ne 0$ or $H > 0$) degrades `s^2 ~ m^4` into `m^2` (`p < 2.8`), then `E610`'s flat-space cancellation breaks in curved gravity.
