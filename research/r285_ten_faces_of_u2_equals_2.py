"""
r285 / E280 -- Ten exact faces of Koide's u^2 = 2, and what each one would need as a PRINCIPLE.

Koide's relation (Q = 2/3) is one statement, u^2 = 2, about the vector s = (sqrt m_e, sqrt m_mu, sqrt m_tau)
written as the eigenvalues of a Z_3 circulant: s_k = a (1 + u cos(delta + 2 pi k / 3)).  Many different-looking
sentences are the SAME equation.  A principle must make one of them true for a reason; this script lists them,
PROVES each equivalence (sympy, exact), checks each against the real lepton masses, and for each says what natural
mechanism would have to enforce it.  It also checks the 'what else does the face say' content (e.g. the position-space
face fixes the profile of a three-site wave function: stay 1/2, hop 1/4 + 1/4).

Run: python3 research/r285_ten_faces_of_u2_equals_2.py    (a few seconds; needs sympy, numpy, matplotlib)
"""
import math
import os
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from r266_pole_vs_bare_masses import M as LEPTON_M, SQ, koide, sigma_Q  # noqa: E402

NAME = "r285_ten_faces_of_u2_equals_2"
R = Report(NAME)

# ---------------------------------------------------------------------------------------------------------------
R.section("0. Setup: s_k = a(1 + u cos(d + 2 pi k/3)),  k = 0,1,2")
a, u, d = sp.symbols("a u d", positive=True)
s = [a * (1 + u * sp.cos(d + 2 * sp.pi * k / 3)) for k in range(3)]
e1 = sp.simplify(sum(s))
sq = sp.simplify(sum(x ** 2 for x in s))
e2 = sp.simplify(s[0] * s[1] + s[1] * s[2] + s[2] * s[0])
e3 = sp.simplify(s[0] * s[1] * s[2])
R(f"  e1 = sum s       = {sp.simplify(e1)}")
R(f"  sum s^2          = {sp.simplify(sq)}")
R(f"  e2 = sum_i<j s s = {sp.simplify(e2)}")
R(f"  e3 = s0 s1 s2    = {sp.simplify(sp.expand_trig(e3))}")
Q = sp.simplify(sq / e1 ** 2)
R(f"  Q = sum m / (sum sqrt m)^2 = sum s^2/(sum s)^2 = {sp.simplify(Q)}   (exact: 1/3 + u^2/6)")

# ---------------------------------------------------------------------------------------------------------------
R.section("1. The ten faces: each is written as an expression that vanishes iff u^2 = 2; sympy checks the factor")
faces = {}
# F1 Koide
faces["F1  Koide: 3 sum s^2 - 2 (sum s)^2 = 0"] = 3 * sq - 2 * e1 ** 2
# F2 amplitude ratio
faces["F2  circulant amplitude: u^2 - 2 = 0 (times 3a^2/2)"] = (3 * a ** 2 / 2) * (u ** 2 - 2)
# F3 equal power singlet vs doublet (orthonormal DFT components)
c0 = e1 / sp.sqrt(3)
faces["F3  equal Fourier power: c0^2 - (sum s^2 - c0^2) = 0 (singlet = doublet)"] = c0 ** 2 - (sq - c0 ** 2)
# F4 45 degrees to (1,1,1): cos^2 = (sum s)^2 / (3 sum s^2) = 1/2
faces["F4  45 deg to (1,1,1): (sum s)^2 - (3/2) sum s^2 = 0"] = e1 ** 2 - sp.Rational(3, 2) * sq
# F5 null vector of 2+1 Minkowski metric diag(-1,+1,+1) with singlet as time
faces["F5  null in R^{1,2}: -c0^2 + c1^2 + c2^2 = 0"] = -(c0 ** 2) + (sq - c0 ** 2)
# F6 symmetric functions
faces["F6a e2 = e1^2/6  : e1^2 - 6 e2 = 0"] = e1 ** 2 - 6 * e2
faces["F6b sum s^2 = 4 sum_{i<j} s_i s_j"] = sq - 4 * e2
gaps = (s[0] - s[1]) ** 2 + (s[1] - s[2]) ** 2 + (s[2] - s[0]) ** 2
faces["F6c sum of squared gaps = (sum s)^2"] = gaps - e1 ** 2
# F7 coefficient of variation = 1: population variance = mean^2
var = sq / 3 - (e1 / 3) ** 2
faces["F7  CV = 1: var(s) - mean(s)^2 = 0 (exponential-distribution ratio)"] = var - (e1 / 3) ** 2
# F8 position space: circulant S = a(1 + eps(e^{i d}P + h.c.)), u = 2 eps; on-site^2 = sum hop^2: a^2 - 2 (eps a)^2 = 0
eps = u / 2
faces["F8  position space: on-site^2 - (hop_L^2 + hop_R^2) = a^2 - 2 (u a/2)^2 = 0"] = a ** 2 - 2 * (eps * a) ** 2
# F9 mass-matrix (m = S^2): the masses themselves: sum m = 4 sum_{i<j} sqrt(m_i m_j) identical to F6b
faces["F9  in masses: sum m - 4 sum sqrt(m_i m_j) = 0"] = sq - 4 * e2
# F10 isotropic elastic medium: strain eigenvalues s, W = (lam/2) T^2 + mu |S|^2, volume energy = shape energy at lam=0 (nu=0)
lam, mu = sp.symbols("lam mu", real=True)
T = e1
dev2 = sq - T ** 2 / 3
Wvol = (lam + 2 * mu / 3) / 2 * T ** 2
Wshape = mu * dev2
faces["F10 elastic: W_vol - W_shape with lam=0, i.e. nu=0"] = (Wvol - Wshape).subs(lam, 0)
for name, expr in faces.items():
    ex = sp.simplify(sp.expand(expr))
    # factor out the u-dependence: it must be proportional to (u^2 - 2)
    ratio = sp.simplify(ex / (u ** 2 - 2)) if ex != 0 else 0
    free_d = ratio.has(d) if ratio != 0 else False
    R(f"  {name:75s}  -> {sp.factor(ex)}   [prop. to (u^2-2), d-independent: {not free_d}]")
R("  All ten vanish exactly at u^2 = 2 for EVERY phase d (they carry no phase information): the phase is a separate input.")

# DeWitt-type face: kinetic quadratic form |dev K|^2 - (lam_K - 1/3) K^2 with lam_K = 2/3: null cone.
lamK = sp.Rational(2, 3)
dewitt = sq - lamK * e1 ** 2
R(f"  F11 (bonus) K_ij K^ij - (2/3) K^2 (a Horava/DeWitt kinetic form with lambda_K = 2/3): {sp.factor(sp.simplify(dewitt))}"
  "  -> vanishes at u^2 = 2 as well")
R("      GR has lambda_K = 1 (its null cone passes through the axis direction, Q = 1), the conformal point is lambda_K = 1/3 (u = 0).")

# ---------------------------------------------------------------------------------------------------------------
R.section("2. Position-space face (F8): what it says about the three-site wave function")
R("  The first row of the circulant S is (a, eps a e^{+i d}, eps a e^{-i d}) with eps = u/2.  F8 says |on-site|^2 = |hop_L|^2 + |hop_R|^2.")
R("  Normalised: |amplitude|^2 = (1/2, 1/4, 1/4): stay with weight 1/2, move left 1/4, move right 1/4.")
R("  Equivalently the row is (|0> + (|1>+|2>)/sqrt2)/sqrt2: an equal-weight (50:50) superposition of 'here' and 'not here'.")
R("  Eigenvalues of S (the sqrt-masses) are the Fourier transform of this row; F3 is the same equation on the other side of the transform.")

# ---------------------------------------------------------------------------------------------------------------
R.section("3. What the real leptons say for every face (each is the same number to the same precision)")
Mx = LEPTON_M
sv = np.sqrt(Mx)
Q0 = koide(Mx)
sQ = sigma_Q(Mx, SQ)
R(f"  Q = {Q0:.7f} +- {sQ:.1e};  u^2 = 6(Q - 1/3) = {6 * (Q0 - 1 / 3):.6f} (target 2; miss {abs(6 * (Q0 - 1 / 3) - 2):.1e} = {abs(6 * (Q0 - 1 / 3) - 2) / (6 * sQ):.2f} sigma)")
c0n = sv.sum() / math.sqrt(3)
R(f"  F3  singlet power / doublet power = {c0n ** 2 / (sv @ sv - c0n ** 2):.7f}")
R(f"  F4  angle to (1,1,1) = {math.degrees(math.acos(sv.sum() / (math.sqrt(3) * math.sqrt(sv @ sv)))):.5f} deg  (45 deg)")
R(f"  F6a e2 / e1^2 = {(sv[0] * sv[1] + sv[1] * sv[2] + sv[2] * sv[0]) / sv.sum() ** 2:.7f}  (1/6 = {1 / 6:.7f})")
gap2 = sum((sv[i] - sv[j]) ** 2 for i in range(3) for j in range(i + 1, 3))
R(f"  F6c sum of squared gaps / (sum s)^2 = {gap2 / sv.sum() ** 2:.7f}  (1)")
R(f"  F7  population std / mean of sqrt(m) = {sv.std() / sv.mean():.7f}  (1)")
R(f"  F8  on-site^2 / (hop^2 + hop^2) = 1/(u^2/2) = {1 / ((6 * (Q0 - 1 / 3)) / 2):.7f}  (1)")
R(f"  F9  sum m / (4 sum sqrt(m_i m_j)) = {Mx.sum() / (4 * (sv[0] * sv[1] + sv[1] * sv[2] + sv[2] * sv[0])):.7f}  (1)")
R("  All the same equation, so they all hold to the same 1.5e-5 in u^2: there is no independent evidence in having ten faces.")

# ---------------------------------------------------------------------------------------------------------------
R.section("4. The phase: what the faces do and do not say about delta")
delta = None
# solve delta for Q=2/3 exactly from (m_e, m_mu): s_e/s_mu ratio
me, mmu, mtau = Mx
def rooted(dd, uu=math.sqrt(2)):
    return np.array([1 + uu * math.cos(dd + 2 * math.pi * k / 3) for k in range(3)])
from scipy.optimize import brentq
def f(dd):
    r = rooted(dd)
    return (abs(r[0]) / abs(r[1])) - math.sqrt(me / mmu)
# the electron index: smallest |s|; try scanning
best = None
for dd in np.linspace(0.05, 0.6, 2000):
    pass
# direct parametrisation: assign k so that tau is k=0, mu k=1... use the known |delta| = 0.2222 sign convention
def order_ratio(dd):
    r = np.sort(np.abs(rooted(dd)))
    return r[0] / r[1] - math.sqrt(me / mmu)
delta = brentq(order_ratio, 0.18, 0.26)
R(f"  with u^2 = 2 exactly, (m_e, m_mu) give |delta| = {delta:.9f}  vs 2/9 = {2 / 9:.9f}  (relative miss {abs(delta - 2 / 9) / (2 / 9):.1e})")
R(f"  loop phase of the three-site ring, 3 delta = {3 * delta:.7f} rad  vs  Q = 2/3 = {2 / 3:.7f}: a rational-number coincidence")
R("  (2/9 = (2/3)/3 is just 'Q/3'; no mechanism ties a flux in radians to a mass ratio; E263: 2/9 is not a rational multiple of pi.)")
R(f"  Lode angle of the strain triple = delta = {math.degrees(delta):.3f} deg of the 0-60 deg sector (E268).  None of the ten faces fixes it.")

# ---------------------------------------------------------------------------------------------------------------
R.section("5. What each face would need as a principle (the cost ledger starts here)")
rows = [
    ("F1/F2/F4  (Koide, ratio, 45 deg)", "restatement", "none: this is the number itself"),
    ("F3/F5  equal singlet and doublet power / null cone in R^{1,2}", "an 'equipartition' between the zero mode and the other two",
     "a dynamics that shares weight 1:1 between ONE mode and TWO modes (per-mode equipartition gives 1:2, i.e. u^2 = 4, Q = 1)"),
    ("F6  e2 = e1^2/6, squared gaps = squared sum", "a polynomial relation among the three roots",
     "a Cayley-Hamilton type constraint on the mass matrix: coefficient of s^1 fixed by that of s^2; no known symmetry"),
    ("F7  CV(sqrt m) = 1", "exponential / maximum-entropy shape", "the three roots must be like draws from a single exponential law; for three numbers this is a moment condition, not a symmetry"),
    ("F8  stay 1/2 : hop 1/4 + 1/4", "a ring wave function with a 50:50 here/not-here split",
     "a defect whose depth equals the hopping (V = -t on a 3-ring, E282), or equal springs (E281): one coupling ratio equal to 1"),
    ("F9  sum m = 4 sum sqrt(m_i m_j)", "restatement of F6b in masses", "same as F6"),
    ("F10 volume energy = shape energy at Poisson ratio 0", "an isotropic medium with Lame lambda = 0 and strain energy shared equally",
     "lambda = 0 is a special medium (ruled out as default by E54/E268: plane-stress nu fits -0.33..+0.20, nothing selects 0)"),
    ("F11 DeWitt-type kinetic form with lambda_K = 2/3", "a kinetic term of the texture null on this cone", "GR's own value is 1; 2/3 is not a standard point of any gravity theory"),
]
for name, what, need in rows:
    R(f"  {name}")
    R(f"       reads as: {what}")
    R(f"       needs   : {need}")

R.section("6. Plain reading")
R("  1. Koide's relation has at least ten exact faces; they are one equation and carry no extra evidence between them.")
R("  2. Every face is a 'two quantities weigh the same' statement (singlet = doublet, on-site = hops, volume = shape, mean = spread).")
R("     Per-mode equipartition would give weight 1 : 2 (u^2 = 4, Q = 1, one heavy lepton); Koide asks for 1 : 1, i.e. the doublet counts HALF per mode.")
R("  3. None of the faces says anything about the phase delta (2/9 rad), which stays a separate input of about 8 bits (E260).")
R.save()

# ---------------------------------------------------------------------------------------------------------------
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
ax = axs[0]
uu = np.linspace(0, 2, 200)
ax.plot(uu ** 2, 1 / 3 + uu ** 2 / 6, color=S1, label="Q = 1/3 + u^2/6")
ax.axvline(2, color=S2, ls="--")
ax.axhline(2 / 3, color=S2, ls="--")
ax.scatter([6 * (Q0 - 1 / 3)], [Q0], color=S3, zorder=5, label="real leptons")
ax.set_xlabel("u^2 (doublet : singlet amplitude)")
ax.set_ylabel("Q")
ax.set_title("One equation: Q = 2/3  <=>  u^2 = 2")
ax.legend(fontsize=8)
ax = axs[1]
ang = np.linspace(0, 2 * np.pi, 400)
# the Fourier plane: (c1, c2) with c0 fixed: the Koide circle radius = c0
ax.plot(np.cos(ang), np.sin(ang), color=S1)
ax.plot(0.75 * np.cos(ang), 0.75 * np.sin(ang), color=MUTED, ls=":")
ax.plot(1.2 * np.cos(ang), 1.2 * np.sin(ang), color=MUTED, ls=":")
# real leptons point
c1 = (sv @ np.array([math.sqrt(2 / 3) * math.cos(2 * math.pi * k / 3) for k in range(3)]))
c2 = (sv @ np.array([math.sqrt(2 / 3) * math.sin(2 * math.pi * k / 3) for k in range(3)]))
ax.scatter([c1 / c0n], [c2 / c0n], color=S3, zorder=5)
ax.set_aspect("equal")
ax.set_title("Doublet plane at c0 = 1: Koide is the unit circle")
ax.set_xlabel("c1 / c0")
ax.set_ylabel("c2 / c0")
ax.text(0.02, 1.04, "u^2 < 2", fontsize=8, color=INK_2)
ax.text(0.02, -1.35, "u^2 > 2", fontsize=8, color=INK_2)
save_fig(fig, NAME, "overview")
