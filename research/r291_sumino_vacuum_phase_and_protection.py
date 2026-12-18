"""
r291 / E286 -- Sumino's vacuum: it derives the phase (to ~1 %) but only on a surface that the potential does not select.

Sumino's simple model (arXiv:0812.2103, Eqs. 36-41, read via a page fetch): V = lambda [tr Phi^dag Phi - v^2]^2 + eps tr(Phi Phi^T Phi^* Phi^dag),
lepton mass matrix ~ Phi Phi^T, so the sqrt-masses are the (Takagi) singular values of Phi.  Phi = sum_alpha Phi^alpha T^alpha with
alpha in {0 (singlet), 2, 8} real.  The paper IMPOSES the 'protection' (Phi^0)^2 = (Phi^2)^2 + (Phi^8)^2 by hand (this is exactly Koide's
Q = 2/3: singlet = octet) and then finds x_0 = Phi^8/v_0 from 8 x^3 + 4 x - sqrt2 = 0.

Parts
  A. Reproduce the cubic from V restricted to the protection surface (sympy).
  B. The lepton masses and the Brannen phase it implies; chance that a random phase lands this close.
  C. Is the protection surface selected by V?  Scan V on the whole (Phi^0, Phi^2, Phi^8) sphere; radial force at the Koide circle.
  D. Random-start minimisation of V over a general complex 3x3 Phi: which masses do the true minima have?
  E. Verdict.

Run: python3 research/r291_sumino_vacuum_phase_and_protection.py     (about 20 s)
"""
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r291_sumino_vacuum_phase_and_protection"
R = Report(NAME)
rng = np.random.default_rng(291)
OBS = np.array([0.51099895 / 1776.93, 105.6583755 / 1776.93, 1.0])     # m_e/m_tau, m_mu/m_tau, 1

R.section("A. The cubic from the quartic invariant on the protection surface")
x = sp.symbols("x", real=True)
I = sp.I
l2 = sp.Matrix([[0, -I, 0], [I, 0, 0], [0, 0, 0]])
l8 = sp.diag(1, 1, -2) / sp.sqrt(3)
T0 = sp.eye(3) / sp.sqrt(6)
Ph = T0 + sp.sqrt(1 - x ** 2) * l2 / 2 + x * l8 / 2          # Phi^0 = 1, Phi^2 = sqrt(1-x^2), Phi^8 = x  (protection holds identically)
S = Ph * Ph.T
f = sp.simplify(sp.trace(S * S.H))
df = sp.factor(sp.simplify(sp.diff(f, x)))
R(f"  tr(Phi Phi^T Phi^* Phi^dag) on the surface = {f};   d/dx = {df}")
R("  -> stationary at 8 x^3 + 4 x - sqrt2 = 0, exactly the paper's cubic (Eq. 40).")
x0 = float([r for r in sp.Poly(8 * x ** 3 + 4 * x - sp.sqrt(2), x).nroots() if abs(sp.im(r)) < 1e-12][0])
R(f"  real root x_0 = {x0:.9f}")

R.section("B. Masses and phase it implies")
y = math.sqrt(1 - x0 ** 2)
e = np.array([1 / math.sqrt(6) + x0 / (2 * math.sqrt(3)) + y / 2, 1 / math.sqrt(6) + x0 / (2 * math.sqrt(3)) - y / 2, 1 / math.sqrt(6) - x0 / math.sqrt(3)])
s = np.sort(np.abs(e))
m = s ** 2 / s[2] ** 2
Qv = (m * s[2] ** 2).sum() / (s.sum()) ** 2
R(f"  eigenvalues of Phi (sqrt-mass roots) = {np.array2string(s, precision=6)};  Q = {Qv:.10f}  (exact 2/3 by the protection)")
R(f"  m_e/m_tau = {m[0]:.4e} (observed {OBS[0]:.4e}, {100 * (m[0] / OBS[0] - 1):+.1f} %),  m_mu/m_tau = {m[1]:.5f} (observed {OBS[1]:.5f}, {100 * (m[1] / OBS[1] - 1):+.1f} %)")
# Brannen phase: cos(theta_3) = -x  (the tau-like slot), delta = 120 deg - arccos(-x)
delta_pred = 2 * math.pi / 3 - math.acos(-x0)
delta_obs = 0.222222047
R(f"  Brannen/Lode phase: predicted delta = {delta_pred:.5f} rad ({math.degrees(delta_pred):.3f} deg), observed {delta_obs:.5f} rad: miss {100 * (delta_pred / delta_obs - 1):+.2f} %")
span = math.pi / 6                                      # the Lode angle ranges over 0..30 deg
p_rand = 2 * abs(delta_pred - delta_obs) / span
R(f"  chance a phase drawn uniformly on 0..30 deg lands this close: {p_rand * 100:.1f} % = {-math.log2(p_rand):.1f} bits (a genuine second quantity, IF the cubic and surface were forced)")
R("  The electron is a near-zero crossing, so a 1.3 % phase miss becomes a 16 % mass miss: the muon (not amplified) is off by 1.5 %.")
R("  Corrections of about 1 % are what O(alpha_F/4pi ~ 2e-3 x logs) effects could supply, so this is an order-of-magnitude, not 1e-5, prediction.")

R.section("C. Does V select the protection surface?  V on the (Phi^0, Phi^2, Phi^8) sphere (|Phi| fixed)")
L2 = np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]])
L8 = np.diag([1, 1, -2]) / math.sqrt(3)
T0n = np.eye(3) / math.sqrt(6)


def Phi_of(p0, p2, p8):
    return p0 * T0n + p2 * L2 / 2 + p8 * L8 / 2


def Vq(P):
    Sx = P @ P.T
    return float(np.trace(Sx @ Sx.conj().T).real)


grid = []
for th in np.linspace(0, math.pi, 181):
    for ph in np.linspace(0, 2 * math.pi, 361):
        p = (math.cos(th), math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph))
        grid.append((Vq(Phi_of(*p)), th, ph))
grid.sort()
vmin, thmin, phmin = grid[0]
R(f"  global minimum of V on that sphere: V = {vmin:.2e} at theta = {thmin:.3f} (protection surface is theta = pi/4 = {math.pi / 4:.3f})")
ev = np.linalg.eigvalsh(Phi_of(math.cos(thmin), math.sin(thmin) * math.cos(phmin), math.sin(thmin) * math.sin(phmin)))
R(f"  eigenvalues there: {np.array2string(ev, precision=5)} -> sqrt-mass roots {np.array2string(np.abs(ev) / np.abs(ev).max(), precision=4)}  (one heavy lepton: Q = {(ev ** 2).sum() / np.abs(ev).sum() ** 2:.3f})")
# value and radial derivative at the constrained minimum
xs = x0
phi_c = math.atan2(xs, y)       # angle between Phi^2 and Phi^8
Vc = Vq(Phi_of(1 / math.sqrt(2), math.sin(math.pi / 4) * math.cos(phi_c), math.sin(math.pi / 4) * math.sin(phi_c)))
def vth(th):
    return Vq(Phi_of(math.cos(th), math.sin(th) * math.cos(phi_c), math.sin(th) * math.sin(phi_c)))
h = 1e-5
force = (vth(math.pi / 4 + h) - vth(math.pi / 4 - h)) / (2 * h)
R(f"  V on the protection surface at x_0: {Vc:.3e};  dV/dtheta there = {force:+.3e} (should be 0 if the surface were stationary);  V_min above is {vmin:.1e}")
R(f"  so the potential pushes theta away from pi/4 (toward larger |Phi^0| share) and V can be lowered by a factor {Vc / max(vmin, 1e-30):.0f}:  the protection is NOT a minimum.")

R.section("D. Random-start minimisation of V over a general complex 3x3 Phi with tr Phi^dag Phi = 1")
def unpack(z):
    A = (z[:9] + 1j * z[9:]).reshape(3, 3)
    return A / math.sqrt(np.trace(A.conj().T @ A).real)


res_list = []
for k in range(40):
    z0 = rng.standard_normal(18)
    r = minimize(lambda z: Vq(unpack(z)), z0, method="BFGS", options={"gtol": 1e-10, "maxiter": 400})
    P = unpack(r.x)
    sig = np.linalg.svd(P @ P.T, compute_uv=False)
    rt = np.sqrt(np.sort(sig))
    Qm = sig.sum() / rt.sum() ** 2
    res_list.append((r.fun, Qm, np.sort(sig)[::-1] / sig.max()))
res_list.sort(key=lambda t: t[0])
R("  40 random starts; sorted by V: V, Koide Q of the lepton roots sqrt(sigma_i) (sigma = singular values of Phi Phi^T), mass ratios")
for fv, Qm, sg in res_list[:8]:
    R(f"      V = {fv:.2e}   Q = {Qm:.3f}   masses (rel. heaviest) {np.array2string(sg, precision=4)}")
nz = sum(1 for t in res_list if t[0] < 1e-8)
R(f"  {nz} of 40 starts end at V ~ 0 (Phi Phi^T = 0 up to rounding: massless leptons); {40-nz} end at a nonzero local minimum" + ("" if nz < 40 else " (none)") + ".")

R.section("E. Verdict")
R("  1. Sumino's cubic IS reproduced, and it gives a phase to 1.3 % (6-7 bits of 'second quantity') plus mu to 1.5 % and e to 16 %: a real, approximate")
R("     by-product, but only on the protection surface (Phi^0)^2 = (Phi^a)^2, which is Koide's u^2 = 2 itself, imposed by hand (the paper says so).")
R("  2. The potential does not select that surface: the minimum of V has Phi Phi^T -> 0 (massless leptons) or a one-heavy-lepton vacuum (Q ~ 0.96), and the")
R("     protection surface sits at V ~ 1e-3 with a nonzero radial force.  So the model does not derive u^2 = 2 and its phase result is conditional on it.")
R("  3. This agrees with E263 (no symmetric potential puts the roots on the cone) and extends it to Sumino's own potential.")
R.save()

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, ax = plt.subplots(figsize=(6.6, 4.4))
ths = np.linspace(0.05, 1.5, 150)
ax.plot(ths, [vth(t) for t in ths], color=S1)
ax.axvline(math.pi / 4, color=S2, ls="--", label="protection surface (Koide)")
ax.set_yscale("log")
ax.set_xlabel("theta (singlet share cos theta)")
ax.set_ylabel("V = tr(Phi Phi^T Phi^* Phi^dag)")
ax.set_title("Sumino's quartic does not single out the Koide circle")
ax.legend(fontsize=8)
save_fig(fig, NAME, "overview")
