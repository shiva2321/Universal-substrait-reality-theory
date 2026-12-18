"""
r287 / E282 -- The Koide profile as the bound state of a point defect on the three-fold ring: V = -t, how exact, and what
happens once the phase delta is switched on.

E265 found that a ring Green function with mu^2 = 1 + sqrt2 gives u = sqrt2 and called it 'not special'.  Here the same number
is read as a PHYSICAL statement: the ground state of  H = -t (e^{i phi} P + h.c.) + V |0><0|  on three sites.  The mass operator
is the convolution with the ground-state profile psi (S = sum_n psi_n P^n), whose eigenvalues s_k are the sqrt-masses.

Parts
  A. Real hopping (phi = 0): profile (1, x, x), exact solution x(V/t), u^2 = 4 x^2.  Where u^2 = 2, and how exact V/t must be.
  B. Link to E265 (Green function G(0,0) = 1 at mu^2 = 1+sqrt2) and to the equal-springs tetrahedron of E281 (the elementwise root of
     the static response of four equal springs has the same 1 : 1/sqrt2 : 1/sqrt2 profile).
  C. Flux phi on the ring: the profile's phase delta = arg psi_1 and magnitude x both change; the curve V/t*(phi) on which u^2 = 2;
     what V/t the real leptons' delta = 2/9 asks for.
  D. Verdict.

Run: python3 research/r287_defect_ring_profile.py      (a few seconds)
"""
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r287_defect_ring_profile"
R = Report(NAME)

R.section("A. Real hopping: ground state of H = -t (P + P^T) + V |0><0|  on three sites")
rho, x = sp.symbols("rho x", real=True)       # rho = V/t
# ansatz psi = (1, x, x): E = V - 2 t x ; E x = -t (1 + x)  =>  2 x^2 - (rho + 1) x - 1 = 0
sol = sp.solve(sp.Eq(2 * x ** 2 - (rho + 1) * x - 1, 0), x)
xg = [s_ for s_ in sol if sp.simplify(s_.subs(rho, -1)) > 0][0]
R(f"  profile (1, x, x) with x(rho) = {sp.simplify(xg)},  u = 2x,  u^2 = 4 x^2")
u2 = sp.simplify(4 * xg ** 2)
rho_star = sp.solve(sp.Eq(u2, 2), rho)
R(f"  u^2 = 2  at  V/t = {rho_star}   (x = 1/sqrt2, E/t = -(1+sqrt2) = {float(-(1 + math.sqrt(2))):.6f})")
du = float(sp.diff(u2, rho).subs(rho, -1))
R(f"  du^2/d(V/t) at V/t = -1: {du:.5f}  ->  the measured u^2 = 1.999987 +- 1.5e-5 requires |V/t + 1| < {1.5e-5 / du:.1e} (about 1e-5)")
R("  table  V/t : u^2 : Q")
for r_ in (0.0, -0.5, -1.0, -1.5, -2.0, -3.0, -5.0):
    xv = float(xg.subs(rho, r_))
    R(f"      {r_:5.1f} : {4 * xv ** 2:7.4f} : {1 / 3 + 4 * xv ** 2 / 6:.5f}")
R("  V = 0 gives the uniform profile (1,1,1): S = J, eigenvalues (3,0,0) -> one heavy lepton (Q = 1).  A deep defect -> S ~ identity (Q = 1/3).")
R("  The defect depth must equal the hopping amplitude, to 1e-5, for Koide: an equality of two couplings, 'equal' in the sense of ONE unit.")

R.section("B. Same number in two other costumes")
# Green function
A = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float)
mu2 = 1 + math.sqrt(2)
G = np.linalg.inv(mu2 * np.eye(3) - A)
R(f"  ring Green function G = (mu^2 - A)^-1 at mu^2 = 1+sqrt2:  G(0,0) = {G[0, 0]:.10f}, G(1,0)/G(0,0) = {G[1, 0] / G[0, 0]:.10f} (1/sqrt2 = {1 / math.sqrt(2):.10f})")
R("  The bound-state condition (V/t) G(0,0) = -1 therefore gives V/t = -1 exactly at E265's mu^2 = 1+sqrt2.  So E265's 'ring Green mu^2 = 1+sqrt2' is the")
R("  statement 'defect depth = hopping'.  It is one natural-looking ratio, but nothing in E265's list of profiles (Gaussian, von Mises) is more or less special.")
Kc = 4 * np.eye(3) - np.ones((3, 3))          # three folds + vacuum, all springs equal (E281)
Gst = np.linalg.inv(Kc)
R(f"  static response of the equal-spring tetrahedron (vacuum node fixed): G = (4I - J)^-1 = (I + J)/4: row {np.array2string(Gst[0], precision=4)}")
S_root = np.sqrt(Gst)
R(f"  its ELEMENTWISE square root has row {np.array2string(S_root[0] / S_root[0, 0], precision=5)}  = (1, 1/sqrt2, 1/sqrt2): u^2 = {4 * (S_root[0, 1] / S_root[0, 0]) ** 2:.6f}")
R("  i.e. 'mass-matrix amplitude = square root of the response probability' (a Born-type step) on equal springs also gives u^2 = 2.  The")
R("  ratio self : cross response = 2 : 1 holds for every complete graph K_{n+1} with equal springs (G = (I+J)/(n+1)), so this is a")
R("  generic property of equal couplings, not a numerical accident.  The Born-type elementwise root has no derivation here.")

R.section("C. Flux: with a hopping phase the Koide point moves away from V = -t")
def ground_state(rho_, phi):
    t = 1.0
    P = np.roll(np.eye(3), 1, axis=0)        # P e_j = e_{j+1}
    H = -t * (np.exp(1j * phi) * P + np.exp(-1j * phi) * P.T) + rho_ * t * np.diag([1.0, 0, 0])
    w, v = np.linalg.eigh(H)
    psi = v[:, 0]
    psi = psi / psi[0] * abs(psi[0])         # make psi_0 real positive
    psi = psi / abs(psi[0])
    return w[0], psi


def u_delta(rho_, phi):
    E, psi = ground_state(rho_, phi)
    # hermitian circulant S_{ij} = psi_{(j-i)}: need psi_{-n} = psi_n^*  (S hermitian) -> define from psi_1 and conj
    p0 = psi[0].real
    p1 = psi[1]
    p2 = psi[2]
    # the eigenstate is symmetric under reflection + conjugation only up to gauge; use the gauge-invariant data
    return abs(p1), abs(p2), np.angle(p1), np.angle(p2)


R("  ground-state magnitudes |psi_1|, |psi_2| and phases (psi_0 real = 1) for V/t = -1:")
for phi in (0.0, 0.05, 0.2, 2 * math.pi / 9 / 3, 0.5, math.pi / 3):
    a1, a2, th1, th2 = u_delta(-1.0, phi)
    R(f"      phi = {phi:.4f} (loop flux 3 phi = {3 * phi:.4f}):  |psi_1| = {a1:.5f}  |psi_2| = {a2:.5f}  arg psi_1 = {th1:+.4f}  arg psi_2 = {th2:+.4f}")
R("  Because the ring has a loop flux 3 phi, the magnitudes |psi_1| and |psi_2| are no longer equal once phi != 0 unless the gauge is fixed; the")
R("  physical S must be a Hermitian circulant (psi_{-n} = psi_n^*).  We therefore build S from the symmetric part: x_eff = (|psi_1| + |psi_2|)/2 and a")
R("  phase delta from the mean of arg psi_1 and -arg psi_2, and ask where u^2 = 4 x_eff^2 = 2.")

def xeff_delta(rho_, phi):
    a1, a2, th1, th2 = u_delta(rho_, phi)
    return 0.5 * (a1 + a2), 0.5 * (th1 - th2)


R("  ")
R("  curve V/t*(phi) on which u^2 = 2, and the phase delta there:")
curve = []
def vstar(phi):
    f = lambda r_: 4 * xeff_delta(r_, phi)[0] ** 2 - 2
    return brentq(f, -1.6, 0.4)

for phi in np.linspace(0.0, 1.0, 11):
    try:
        r_star = vstar(phi)
        dl = xeff_delta(r_star, phi)[1]
        curve.append((phi, r_star, dl))
        R(f"      phi = {phi:.3f}:  V/t* = {r_star:+.5f}   delta = {dl:+.5f}")
    except ValueError:
        R(f"      phi = {phi:.3f}:  no root in [-1.6, 0.4]")
# phi that gives the lepton phase delta = 2/9
g = lambda phi: xeff_delta(vstar(phi), phi)[1] - 2 / 9
try:
    phi_l = brentq(g, 0.3, 1.0)
    R(f"  for the real leptons' delta = 2/9 = {2 / 9:.5f}: hopping phase phi = {phi_l:.4f} per link (loop flux {3 * phi_l:.4f} rad), V/t* = {vstar(phi_l):+.5f}")
    R(f"  -> the Koide point sits at V = {vstar(phi_l):.3f} t, not at the 'unit' -t.  (delta here is generated by the flux; if delta has another origin this is moot.)")
except ValueError:
    R("  no flux in [0.3, 1.0] gives delta = 2/9 on the Koide curve")

R.section("D. Verdict")
R("  1. The Koide profile is EXACTLY the ground state of a unit-strength point defect on a three-site ring (V = -t): an equality of two couplings")
R("     to 1e-5.  That is a modest-looking ratio, but nothing in the medium, as it stands, makes a defect depth equal a hopping amplitude, so it is a")
R("     tuned coupling relation (about 17 bits if it is only 'near 1') unless a symmetry or sum rule makes it exact.")
R("  2. The same profile is the elementwise root of the response of four equal springs.  Equal couplings give the 2 : 1 self : cross ratio for any")
R("     number of sites, but only three sites make 'on-site = sum of hops' (n - 1 = 2); this is the n = 3 match of E281 again.")
R("  3. With a hopping phase the Koide point leaves V = -t (part C).  For the real leptons' delta = 2/9 the ring needs a hopping phase of")
R("     about 1.000 rad per link (loop flux 3.00 rad) and V/t = -0.126 -- not the 'unit' ratio -1.  The 1.000 is a near-coincidence")
R("     (4e-4 away; about 6e-3 once ~10 'nice' phase values are allowed), with no reason for a flux of one radian (E263: topological fluxes are")
R("     rational multiples of pi).  So (u, delta) map one to one onto (V/t, flux): two inputs for two numbers, no extra prediction.")
R("  4. No second prediction: neither neutrino nor quark triples follow without new free ratios.")
R.save()

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
ax = axs[0]
rr = np.linspace(-4, 1, 300)
ax.plot(rr, [4 * float(xg.subs(rho, r_)) ** 2 for r_ in rr], color=S1)
ax.axhline(2, color=S2, ls="--", label="Koide u^2 = 2")
ax.axvline(-1, color=S2, ls=":")
ax.set_xlabel("V / t   (defect depth over hopping)")
ax.set_ylabel("u^2")
ax.set_title("Ring with a point defect: u^2 = 2 at V = -t")
ax.legend(fontsize=8)
ax = axs[1]
if curve:
    ax.plot([c[0] for c in curve], [c[1] for c in curve], color=S1, marker="o")
ax.axhline(-1, color=MUTED, ls="--")
ax.set_xlabel("hopping phase phi per link")
ax.set_ylabel("V/t needed for u^2 = 2")
ax.set_title("With flux the Koide point leaves V = -t")
save_fig(fig, NAME, "overview")
