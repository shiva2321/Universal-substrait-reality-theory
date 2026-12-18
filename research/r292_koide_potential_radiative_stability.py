"""
r292 / E287 -- Koide's own potential gives u^2 = 2 as an exact minimum, but the relation behind it (B = -3C, E263 D) is not radiatively stable.

Field: a Hermitian 3x3 nonet Phi (U(3) conjugation), lepton roots sqrt(m) = eigenvalues of Phi.  Quartic U(3) invariants (3x3 matrices have only four independent):
    I1 = [Phi]^4, I2 = [Phi]^2 [Phi^2], I3 = [Phi^2]^2, I4 = [Phi][Phi^3]        ([A] = trace; [Phi^4] is a combination of these, Cayley-Hamilton).
With N = [Phi^2], q = (2/3)[Phi]^2 - [Phi^2] (q = 0 is Koide's cone), the same quartic space is spanned by  N^2, N q, q^2, I4.
    V = -mu^2 N + alpha N^2 + eps N q + kappa q^2 + gamma I4.
Koide's 1990-type potential is eps = 0 = gamma (written lambda'[Phi_8 Phi_8][Phi]^2 it has this by construction).  Then q = -eps N/(2 kappa) -> 0 and Koide is exact.

Parts
  A. Algebra (sympy): V on eigenvalue space; stationarity; q*/N = -eps/(2 kappa); u^2 - 2 = 2 eps/kappa; phase is a flat direction when gamma = 0.
  B. Numerical minimisation of V over general Hermitian Phi from random starts: Q to 1e-8, phase scattered over the whole circle (flat).
  C. One-loop closure: mu dV/dmu = (1/32 pi^2) Tr[(V'')^2] on the nine real components.  Does a potential with eps = gamma = 0 stay that way?
  D. Tolerance and verdict.

Run: python3 research/r292_koide_potential_radiative_stability.py     (about 1 min)
"""
import itertools
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r292_koide_potential_radiative_stability"
R = Report(NAME)
rng = np.random.default_rng(292)
SIGMA_Q = 5.1e-6                      # E260 / E261 measured precision of Q
TOL_U2 = 6 * SIGMA_Q                  # 1 sigma in u^2 = 6(Q - 1/3)

# --------------------------------------------------------------------------------------------------------------------
R.section("A. Algebra: V on the eigenvalue space")
s0, s1, s2 = sp.symbols("s0 s1 s2", real=True)
p1 = s0 + s1 + s2
p2 = s0 ** 2 + s1 ** 2 + s2 ** 2
p3 = s0 ** 3 + s1 ** 3 + s2 ** 3
p4 = s0 ** 4 + s1 ** 4 + s2 ** 4
chk = sp.simplify(p4 - (sp.Rational(4, 3) * p1 * p3 + p2 ** 2 / 2 - p1 ** 2 * p2 + p1 ** 4 / 6))
R(f"  Cayley-Hamilton check: [Phi^4] - (4/3 I4 + I3/2 - I2 + I1/6) = {chk}  (so four quartic U(3) invariants suffice)")
N_ = p2
q_ = sp.Rational(2, 3) * p1 ** 2 - p2
I1_, I2_, I3_, I4_ = p1 ** 4, p1 ** 2 * p2, p2 ** 2, p1 * p3
sub = sp.expand(N_ ** 2 - I3_), sp.expand(N_ * q_ - (sp.Rational(2, 3) * I2_ - I3_)), sp.expand(q_ ** 2 - (sp.Rational(4, 9) * I1_ - sp.Rational(4, 3) * I2_ + I3_))
R(f"  N^2 = I3, N q = (2/3) I2 - I3, q^2 = (4/9) I1 - (4/3) I2 + I3  (residuals {sub[0]}, {sub[1]}, {sub[2]})")
R("  So  g1 I1 + g2 I2 + g3 I3 + g4 I4  has  eps = (3/2)(g2 + 3 g1)  and  kappa = (9/4) g1:   Koide's structure (eps = 0)  <=>  g2 = -3 g1  (the E263 'B = -3C').")
a_, e_, k_, mu2 = sp.symbols("alpha eps kappa mu2", real=True)
Nn, qq = sp.symbols("N q", real=True)
Vq = -mu2 * Nn + a_ * Nn ** 2 + e_ * Nn * qq + k_ * qq ** 2
dq = sp.solve(sp.diff(Vq, qq), qq)[0]
R(f"  at fixed N the minimum over q is q* = {dq}  (a minimum for kappa > 0)")
R("  q/N = (2 - u^2)/(2 + u^2) for s_k = a(1 + u cos(delta + 2 pi k/3))  =>  u^2 - 2 = -4 q/N = 2 eps/kappa (to first order)")
R(f"  1-sigma tolerance |u^2 - 2| < {TOL_U2:.2e}  =>  |eps/kappa| < {TOL_U2 / 2:.2e}   (the relation must hold to ~{-math.log2(TOL_U2 / 2):.1f} bits)")
R("  The phase: with gamma = 0, V depends on (e1, p2) only, so the whole circle delta is flat (an accidental modulus); gamma I4 ~ cos 3 delta puts the minimum at")
R("  cos 3 delta = +-1 = two equal roots (E268).  Only roots with all s_k > 0 are the physical masses: that is |delta| < 15 deg of the 60 deg fundamental domain.")

# --------------------------------------------------------------------------------------------------------------------
R.section("B. Minimising V over a general Hermitian Phi from random starts (alpha = 1, kappa = 1, eps = gamma = 0)")


def herm(v):
    M = np.zeros((3, 3), complex)
    M[0, 0], M[1, 1], M[2, 2] = v[0], v[1], v[2]
    M[0, 1] = v[3] + 1j * v[4]
    M[0, 2] = v[5] + 1j * v[6]
    M[1, 2] = v[7] + 1j * v[8]
    M = M + np.triu(M, 1).conj().T
    return M


def Vnum(v, al=1.0, ka=1.0, ep=0.0, ga=0.0, mu=1.0):
    M = herm(v)
    P1 = np.trace(M).real
    P2 = np.trace(M @ M).real
    P3 = np.trace(M @ M @ M).real
    N = P2
    q = (2.0 / 3.0) * P1 ** 2 - P2
    return -mu * N + al * N ** 2 + ep * N * q + ka * q ** 2 + ga * P1 * P3


rows = []
for t in range(40):
    v0 = rng.normal(size=9)
    r = minimize(Vnum, v0, method="BFGS", options={"gtol": 1e-12, "maxiter": 2000})
    ev = np.linalg.eigvalsh(herm(r.x))
    Qs = np.sum(ev ** 2) / np.sum(ev) ** 2                      # signed relation Sum z^2 = (2/3)(Sum z)^2
    same = bool(np.all(ev > 0) or np.all(ev < 0))
    ea = np.sort(np.abs(ev))
    Qp = np.sum(ea ** 2) / np.sum(ea) ** 2
    rows.append((r.fun, Qs, Qp, same, ea / ea[-1]))
fmin = np.array([r[0] for r in rows])
Qs_ = np.array([r[1] for r in rows])
R(f"  40 starts: V_min spread {fmin.min():.8f} .. {fmin.max():.8f};  signed Q = Sum z^2/(Sum z)^2 spread {np.abs(Qs_ - 2 / 3).max():.1e} from 2/3 (max over starts)")
nsame = sum(1 for r in rows if r[3])
R(f"  {nsame} of 40 have all three eigenvalues the same sign (physical Q = 2/3); the other {40 - nsame} have one root negative (then the physical Q = Sum z^2/(Sum |z|)^2 is not 2/3)")
R("  mass ratios (rel. heaviest) of the same-sign starts: " + "; ".join(np.array2string(r[4] ** 2, precision=4) for r in rows if r[3])[:600] + "   (the starts are not uniform on the phase circle: random Hermitian eigenvalues repel)")
R("  -> unlike Sumino's 2009 quartic (E286), this potential's true minimum IS on the cone; the position along the circle is accidental (flat).")

# --------------------------------------------------------------------------------------------------------------------
R.section("C. One-loop closure: does eps = gamma = 0 survive?  mu dV/dmu = (1/32 pi^2) Tr[(V'')^2]")
phi = sp.symbols("phi0:9", real=True)
Ms = sp.zeros(3, 3)
Ms[0, 0], Ms[1, 1], Ms[2, 2] = phi[0], phi[1], phi[2]
Ms[0, 1] = phi[3] + sp.I * phi[4]
Ms[0, 2] = phi[5] + sp.I * phi[6]
Ms[1, 2] = phi[7] + sp.I * phi[8]
Ms = Ms + sp.Matrix(3, 3, lambda i, j: sp.conjugate(Ms[j, i]) if i > j else 0)
Ms2 = (Ms * Ms).applyfunc(sp.expand)
Ms3 = (Ms2 * Ms).applyfunc(sp.expand)
P1s = sp.expand(Ms.trace())
P2s = sp.expand(Ms2.trace())
P3s = sp.expand(Ms3.trace())
# the components are NOT orthonormal: [Phi^2] = sum_i phi_ii^2 + 2 sum_{i<j}(re^2 + im^2); use orthonormal coordinates x with phi_offdiag = x/sqrt2
Isym = [P1s ** 4, P1s ** 2 * P2s, P2s ** 2, P1s * P3s]
off = {phi[k]: sp.Symbol(f"x{k}", real=True) / sp.sqrt(2) for k in range(3, 9)}
xs = [phi[0], phi[1], phi[2]] + [sp.Symbol(f"x{k}", real=True) for k in range(3, 9)]
Isym_o = [sp.expand(I.subs(off, simultaneous=True)) for I in Isym]
Hs = [sp.hessian(I, xs) for I in Isym_o]
Hf = [sp.lambdify(xs, H, "numpy") for H in Hs]
If = [sp.lambdify(xs, I, "numpy") for I in Isym_o]
npts = 40
X = rng.normal(size=(npts, 9))
Hn = [[np.array(Hf[k](*x), float) for x in X] for k in range(4)]
Iv = np.array([[If[k](*x) for k in range(4)] for x in X])                      # npts x 4
T = np.zeros((4, 4, 4))                                                       # Tr[H_k H_l] = sum_m T[k,l,m] I_m
maxres = 0.0
for k, l in itertools.product(range(4), repeat=2):
    y = np.array([np.trace(Hn[k][i] @ Hn[l][i]) for i in range(npts)])
    c, *_ = np.linalg.lstsq(Iv, y, rcond=None)
    maxres = max(maxres, np.max(np.abs(Iv @ c - y)) / np.max(np.abs(y)))
    T[k, l] = c
R(f"  Tr[H_k H_l] fitted to the four quartic invariants; max relative residual {maxres:.1e} (closure of the invariant space)")


def beta(g):
    """one-loop d g_m / d ln mu  in units of 1/(32 pi^2):  sum_kl g_k g_l T[k,l,m]"""
    return np.einsum("k,l,klm->m", g, g, T)


def to_basis(g):
    """(g1..g4) -> (alpha, eps, kappa, gamma)"""
    g1, g2, g3, g4 = g
    kap = 9.0 / 4.0 * g1
    eps = 1.5 * (g2 + 3 * g1)
    alp = g3 - 9.0 / 4.0 * g1 + 1.5 * (g2 + 3 * g1)
    return np.array([alp, eps, kap, g4])


def from_basis(alp, eps, kap, gam):
    g1 = 4.0 / 9.0 * kap
    g2 = eps / 1.5 - 3 * g1
    g3 = alp + 9.0 / 4.0 * g1 - eps
    return np.array([g1, g2, g3, gam])


R("  Koide-type potential V = alpha N^2 + kappa q^2 (eps = gamma = 0):  beta in the basis (alpha, eps, kappa, gamma), units of kappa^2/(32 pi^2)")
tab = []
for ratio in (0.0, 0.5, 1.0, 2.0, 5.0):
    g = from_basis(ratio, 0.0, 1.0, 0.0)
    b = to_basis(beta(g))
    tab.append((ratio, b))
    R(f"      alpha/kappa = {ratio:3.1f}:  beta_alpha = {b[0]:9.3f}  beta_eps = {b[1]:9.3f}  beta_kappa = {b[2]:9.3f}  beta_gamma = {b[3]:9.3f}")
# also: is the flat direction lifted?  and does a purely N^2 theory (kappa = 0) stay U(9)-symmetric?
g = from_basis(1.0, 0.0, 0.0, 0.0)
bN = to_basis(beta(g))
R(f"  sanity: kappa = 0 (pure N^2, O(9)-symmetric): beta = ({bN[0]:.3f}, {bN[1]:.3f}, {bN[2]:.3f}, {bN[3]:.3f}) -> only alpha runs, as it must")
eps_per_ln = np.array([abs(b[1]) for _, b in tab])
R("")
R("  Generated eps/kappa per unit ln(mu), as a multiple of kappa/(32 pi^2):  " + ", ".join(f"{b[1]:+.2f}" for _, b in tab) + "  (for alpha/kappa = 0, 0.5, 1, 2, 5)")
R("  Required: |eps/kappa| < %.1e  (1 sigma).  Over L = ln(M_Pl/TeV) = 37 e-folds the generated value is  kappa * L * c/(32 pi^2) = kappa * c * %.2e" % (TOL_U2 / 2, 37.0 / (32 * math.pi ** 2)))
for ratio, b in tab:
    c = abs(b[1])
    if c < 1e-6:
        R(f"      alpha/kappa = {ratio:3.1f}:  no eps generated (but V = -mu^2 N + kappa q^2 alone is unbounded below along the cone, so alpha > 0 is required)")
        continue
    kmax = (TOL_U2 / 2) * 32 * math.pi ** 2 / (c * 37.0)
    R(f"      alpha/kappa = {ratio:3.1f}:  kappa must be below {kmax:.1e} (quartic coupling at the 1e-6 level) for eps/kappa to stay inside the window (no log: {kmax * 37:.1e})")
R("  (scalar loops only; the generated eps/kappa is proportional to kappa itself, so a tiny quartic coupling would protect the relation)")

R.section("C2. If Phi carries the family gauge coupling (as in Sumino's model): gauge loops generate eps proportional to g^4, not to kappa")
zz = sp.symbols("z0 z1 z2", real=True)
Gs = sum((zz[i] - zz[j]) ** 4 for i, j in ((0, 1), (0, 2), (1, 2)))
bb = (sum(z ** 2 for z in zz) - sum(zz) ** 2 / 3)
R(f"  identity for three numbers: sum_(i<j) (z_i - z_j)^4 - (9/2) b^2 = {sp.simplify(sp.expand(Gs - sp.Rational(9, 2) * bb ** 2))}   (b = |traceless part|^2 = (N - q)/2)")
R("  adjoint Phi, L = (1/2) Tr (D Phi)^2: off-diagonal gauge boson pair (i,j) has M^2 = (g^2/2)(z_i - z_j)^2, two real vectors per pair, so Tr M_V^4 = (9 g^4/4) b^2 = (9 g^4/16)(N - q)^2")
R("  Landau-gauge one-loop: mu dV/dmu contains (3/32 pi^2) Tr M_V^4  ->  coefficient of N q:  -(27/8) g^4/(32 pi^2) per e-fold,  coefficient of q^2: +(27/16) g^4/(32 pi^2)")
g2F = 16 * math.pi * (1 / 133.93)                     # E284: alpha_F = 4 alpha(m_tau)
epsg = -27.0 / 8.0 * g2F ** 2 / (32 * math.pi ** 2)
R(f"  with g^2 = 16 pi alpha(m_tau) = {g2F:.3f} (E284 used 0.367 at alpha(0)): eps generated per e-fold = {epsg:.2e};  required |eps/kappa| < {TOL_U2/2:.1e}  =>  kappa > {abs(epsg) / (TOL_U2 / 2):.1e} per e-fold of running")
R("  A quartic coupling above ~60 is non-perturbative, so with a gauged nonet the relation eps = 0 cannot be kept by smallness of kappa; it would have to be re-tuned by hand (or cancelled by a")
R("  supersymmetric spectrum, which is the route Sumino's review points to).  Caveat: the bifundamental Phi of the 2009 model has a different gauge structure; the order of magnitude")
R("  (g^4/(16 pi^2) ~ 1e-3 against a 1e-5 window) does not depend on the normalisation.")

R.section("D. Tolerance and verdict")
R("  1. Koide's potential (eps = gamma = 0, i.e. g2 = -3 g1: the singlet and octet quartic self-couplings equal, equivalently V built from N and q^2) has Koide's cone as its exact")
R("     minimum for any alpha, kappa > 0; 40 of 40 random starts end on the cone (signed eigenvalues, B; only the all-same-sign arc is a physical mass triple).  This is the one potential")
R("     route that really gives u^2 = 2 as a minimum (E263 D, now with a minimiser).")
R("  2. The phase is NOT fixed: V depends only on (e1, p2), so the circle delta is a flat modulus.  Adding the only other quartic (gamma I4 ~ cos 3 delta) gives two equal masses.")
R("  3. The condition eps = 0 is not a U(3) symmetry statement: the scalar loop generates eps ~ kappa^2 (table in C), so it survives only if kappa is tiny (<~1e-6 over 37 e-folds);")
R("     and with the family gauge coupling the gauge loop generates eps ~ g^4 ~ 1e-3 per e-fold against a 1.5e-5 window (C2): the relation would have to be re-tuned at every scale.")
R("  4. Net: Koide in the potential = ONE relation among quartic couplings holding to ~1e-5 (about 16 bits, the same as the bare u^2 = 2) unless a symmetry forces it;")
R("     the candidate symmetry (exchange of singlet-norm and octet-norm, q -> -q) is not a linear symmetry (1-dim against 8-dim, or 1 against 2 in the eigenvalue plane) and is broken by one loop.")
R.save()

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.2))
f = np.linspace(0, 1, 201)
for epv, col in ((0.0, S1), (0.05, S2), (-0.05, S3)):
    # V(f) at fixed N=1, alpha=1, kappa=1; q = (2/3)(3 f) ... use f = singlet share of N: [Phi]^2/3 = f N, q = (2f - ... ) -> q = 2 f N - ... computed directly
    qv = (2.0 / 3.0) * 3 * f - 1.0                      # q/N = (2/3)[Phi]^2/N - 1, [Phi]^2 = 3 f N
    Vv = 1.0 + epv * qv + 1.0 * qv ** 2
    ax[0].plot(f, Vv - Vv.min(), color=col, label=f"eps/kappa = {epv:+.2f}")
ax[0].axvline(0.5, color=MUTED, ls=":")
ax[0].set_xlabel("singlet share f of [Phi^2]  (Koide: f = 1/2)")
ax[0].set_ylabel("V - V_min  (N fixed)")
ax[0].set_title("minimum sits at f = 1/2 only for eps = 0")
ax[0].legend(fontsize=8)
ax[1].bar(range(len(tab)), [b[1] for _, b in tab], color=S1)
ax[1].set_xticks(range(len(tab)))
ax[1].set_xticklabels([f"{r:g}" for r, _ in tab])
ax[1].set_xlabel("alpha/kappa")
ax[1].set_ylabel("beta_eps / kappa^2  (units 1/32 pi^2)")
ax[1].set_title("one loop generates the forbidden coupling eps")
save_fig(fig, NAME, "overview")
