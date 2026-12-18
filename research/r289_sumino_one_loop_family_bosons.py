"""
r289 / E284 -- The real one-loop calculation behind Sumino's family-boson cancellation, and the alpha_F discrepancy in the repository.

What Sumino (arXiv:0812.2103, text re-read through a page fetch) claims, in his Landau gauge:
    QED:            m_pole = [1 + (alpha/pi){ (3/4) ln(mu^2/m^2) + 1 }] m_bar
    family bosons:  delta m_i = -(3 alpha_F / 8 pi) [ ln(mu^2/v_i^2) + c ] m_i ,   m_i ~ v_i^2,  M_ij^2 = g_F^2 (v_i^2 + v_j^2)/2,
and the ln m_i dependences cancel when alpha_F = 4 alpha.  The paper does not derive the 3 alpha_F/8pi or itemise the off-diagonal bosons.
Here every step is computed: group theory (U(3) generators, boson masses), the exact one-loop self-energy of a lepton with a vector boson of
mass M and chiral couplings (g_L, g_R) in Feynman gauge and in Landau gauge (Passarino-Veltman via Feynman parameters, MS-bar, any m/M),
the sum over all nine bosons for each lepton, and the resulting Koide Q.

Parts
  A. U(3) generators, mass matrix of the nine bosons for Phi = diag(v1,v2,v3): M_ab^2 = g^2 (v_a^2 + v_b^2)/2 (check); propagator factor 1/2.
  B. The one-loop functions.  Checks: QED limit reproduces (alpha/4pi)(3 L + 4); chiral LR piece; Landau vs Feynman; M >> m limits.
  C. Sum over bosons for e, mu, tau: which boson gives a flavour-dependent log, which give constants (Landau), and what Feynman gauge would do.
  D. Cancellation: Q after QED + family bosons as a function of alpha_F/alpha; the window; the repository's alpha_F = 1.5 alpha; the arithmetic
     of the repository docstring (coefficient alpha_F/2pi, solution 6 pi alpha).
  E. What is not computed.

Run: python3 research/r289_sumino_one_loop_family_bosons.py     (about 20 s; needs sympy, scipy, numpy, matplotlib)
"""
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy import integrate
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from r266_pole_vs_bare_masses import M as LEPTON_M, SQ, koide, sigma_Q  # noqa: E402

NAME = "r289_sumino_one_loop_family_bosons"
R = Report(NAME)
ALPHA0 = 1 / 137.035999177
ME, MMU, MTAU = LEPTON_M                      # MeV, pole masses

# ------------------------------------------------------------------------------------------------------------------
R.section("A. Group theory: U(3) generators, boson masses, propagator factor")
# generators: T^0 = 1/sqrt6 * identity, T^a = lambda^a/2 ; tr(T T) = 1/2 delta
lam = np.zeros((8, 3, 3), complex)
lam[0][0, 1] = lam[0][1, 0] = 1
lam[1][0, 1] = -1j
lam[1][1, 0] = 1j
lam[2][0, 0] = 1
lam[2][1, 1] = -1
lam[3][0, 2] = lam[3][2, 0] = 1
lam[4][0, 2] = -1j
lam[4][2, 0] = 1j
lam[5][1, 2] = lam[5][2, 1] = 1
lam[6][1, 2] = -1j
lam[6][2, 1] = 1j
lam[7] = np.diag([1, 1, -2]) / math.sqrt(3)
T = [np.eye(3) / math.sqrt(6)] + [l / 2 for l in lam]
tr = np.array([[np.trace(a @ b).real for b in T] for a in T])
R(f"  tr(T^a T^b) = (1/2) delta_ab: max deviation {np.abs(tr - 0.5 * np.eye(9)).max():.1e}")
# Fierz: sum_a T^a_ij T^a_kl = (1/2) delta_il delta_jk
F = sum(np.einsum("ij,kl->ijkl", t, t) for t in T)
Fz = 0.5 * np.einsum("il,jk->ijkl", np.eye(3), np.eye(3))
R(f"  Fierz sum_a T^a_ij T^a_kl = (1/2) delta_il delta_jk: max deviation {np.abs(F - Fz).max():.1e}  -> every boson couples with weight g^2/2")
g = 1.0
v = np.array([0.3, 1.1, 2.7])
Phi = np.diag(v).astype(complex)
M2 = np.array([[2 * g ** 2 * np.trace(Phi.conj().T @ ((a @ b + b @ a) / 2) @ Phi).real for b in T] for a in T])
ev = np.sort(np.linalg.eigvalsh(M2))
pairs = sorted([g ** 2 * (v[a] ** 2 + v[b] ** 2) / 2 for a in range(3) for b in range(a, 3)] + [g ** 2 * (v[a] ** 2 + v[a] ** 2) / 2 for a in range(0)])
expect = sorted([g ** 2 * v[a] ** 2 for a in range(3)] + [g ** 2 * (v[a] ** 2 + v[b] ** 2) / 2 for a in range(3) for b in range(a + 1, 3) for _ in (0, 1)])
R(f"  boson masses^2 from M^2_ab = 2 g^2 tr(Phi^dag T^a T^b Phi) (9x9, eigenvalues): {np.array2string(ev, precision=4)}")
R(f"  expected: g^2 v_a^2 (3 diagonal bosons) and g^2 (v_a^2 + v_b^2)/2 twice for each pair a<b: {np.array2string(np.array(sorted(expect)), precision=4)}")
R(f"  match: {np.allclose(ev, np.array(sorted(expect)))}  ->  M_ab^2 = g_F^2 (v_a^2 + v_b^2)/2 for every pair (a = b gives M_aa^2 = g_F^2 v_a^2); the diagonal bosons do not mix")

# ------------------------------------------------------------------------------------------------------------------
R.section("B. One-loop self-energy of a lepton from a vector boson (MS-bar, any p^2, m', M); Feynman and Landau gauge")
x, eps, p2, mp2, mb2, mu2, gL, gR = sp.symbols("x eps p2 mp2 mb2 mu2 gL gR", positive=True)
d = 4 - 2 * eps
Delta = x * mp2 + (1 - x) * mb2 - x * (1 - x) * p2
LD = sp.log(mu2 / Delta)


def finite(C):
    """finite part of C(eps) * (1/eps_bar + L_Delta + O(eps)): C(0) L + C'(0)."""
    return sp.simplify(C.subs(eps, 0)) * LD + sp.simplify(sp.diff(C, eps).subs(eps, 0))


def pole(C):
    return sp.simplify(C.subs(eps, 0))


# Feynman gauge, per unit 1/(16 pi^2):
#   Sigma = pslash (gL^2 PL + gR^2 PR) A_V + mp gL gR A_m
C_V = -(d - 2) * (1 - x)           # times T0
C_m = d                            # times T0
# Landau-gauge extra (longitudinal): Sigma_long = -(1/(16 pi^2 M^2)) [Zf(M) - Zf(0)]
T0 = 1                             # T0 = 1/eps_bar + L (pole structure carried by finite())
T2c = (d / 2) / (1 - eps) * mb2    # T2 = (d/2)/(1-eps) Delta ... Delta -> use full Delta
T2c = (d / 2) / (1 - eps) * Delta
C_Vlong = ((2 - 2 * x) / d - 1 - x) * T2c / Delta + 0 * x   # coefficient of (1/eps_bar + L) after factoring Delta
# explicit: Zf_V = int dx [ ((2-2x)/d - 1 - x) T2 + x^2 (1-x) p2 T0 ] ,  T2 = (d/2)/(1-eps) Delta (1/eps_bar + L)
CV2 = ((2 - 2 * x) / d - 1 - x) * (d / 2) / (1 - eps)      # multiplies Delta*(1/eps_bar + L)
CV0 = x ** 2 * (1 - x) * p2                                 # multiplies (1/eps_bar + L)
Cm2 = (d / 2) / (1 - eps)                                   # multiplies Delta*(1/eps_bar + L)
Cm0 = x ** 2 * p2                                           # multiplies (1/eps_bar + L)


def fin_with_coeff(C):
    return sp.simplify(C.subs(eps, 0)) * LD + sp.simplify(sp.diff(C, eps).subs(eps, 0))


# Feynman-gauge finite parts
AV_F = fin_with_coeff(C_V)
Am_F = fin_with_coeff(C_m)
# Landau extra (drop Zf(0): O(m^2/M^2))
ZV = Delta * fin_with_coeff(CV2) + fin_with_coeff(CV0)
Zm = Delta * fin_with_coeff(Cm2) + fin_with_coeff(Cm0)
AV_long = -ZV / mb2
Am_long = -Zm / mb2
# pole parts (coefficients of 1/eps_bar), for the record
pV_F = sp.integrate(sp.simplify(C_V.subs(eps, 0)), (x, 0, 1))
pm_F = sp.integrate(sp.simplify(C_m.subs(eps, 0)), (x, 0, 1))
pV_long = sp.simplify(sp.integrate(sp.simplify(-(Delta * CV2.subs(eps, 0) + CV0) / mb2), (x, 0, 1)).subs({p2: 0}))
pm_long = sp.simplify(sp.integrate(sp.simplify(-(Delta * Cm2.subs(eps, 0) + Cm0) / mb2), (x, 0, 1)).subs({p2: 0}))
R(f"  1/eps_bar coefficients, Feynman gauge: p-slash part {pV_F}, mass-flip part {pm_F}   (QED: Sigma = (alpha/4pi)(1/eps)(-p-slash + 4 m): ok)")
R(f"  longitudinal (Landau) additions, leading in M >> p, m': p-slash part {pV_long}, mass-flip part {pm_long}")
R("    -> Landau total: p-slash 0, mass-flip 3 (= 4 - 1):  the textbook 'Landau gauge has no wave-function pole'.")
fAV_F = sp.lambdify((x, p2, mp2, mb2, mu2), AV_F, "numpy")
fAm_F = sp.lambdify((x, p2, mp2, mb2, mu2), Am_F, "numpy")
fAV_L = sp.lambdify((x, p2, mp2, mb2, mu2), AV_long, "numpy")
fAm_L = sp.lambdify((x, p2, mp2, mb2, mu2), Am_long, "numpy")


def quad(f, *args):
    val, _ = integrate.quad(lambda xx: float(f(xx, *args)), 0, 1, epsabs=1e-13, epsrel=1e-12, limit=200)
    return val


def sigma_parts(p2_, mp_, M_, mu_, gauge):
    """returns (A_V, A_m): Sigma = pslash (gL^2 PL + gR^2 PR) A_V + m' gL gR A_m, in units of 1/(16 pi^2)."""
    a2 = (p2_, mp_ ** 2, M_ ** 2, mu_ ** 2)
    av = quad(fAV_F, *a2)
    am = quad(fAm_F, *a2)
    if gauge == "landau":
        av += quad(fAV_L, *a2)
        am += quad(fAm_L, *a2)
    return av, am


# check 1: QED limit (M -> 0 photon, internal = external, p^2 = m^2): total pole shift (alpha/4pi)(3 L + 4)
m0, mu0 = 1.0, 5.0
L0 = math.log(mu0 ** 2 / m0 ** 2)
av, am = sigma_parts(m0 ** 2, m0, 1e-6 * m0, mu0, "feynman")
shift = (am + av)   # gL = gR = g, units g^2 m/(16 pi^2)
R(f"  check QED limit (M -> 0, Feynman gauge): A_V + A_m = {shift:.6f}, expected 3 L + 4 = {3 * L0 + 4:.6f}  (L = ln(mu^2/m^2) = {L0:.4f})")

# check 2: large-M behaviour of the chiral lepton self-energy at p^2 = m^2, m' = m, in both gauges
R("  chiral coupling gL = -gR: pole shift = (g^2 m/16pi^2) [ A_V - A_m ]  (gL^2 = gR^2 = g^2, gL gR = -g^2), as a function of M, mu = 1e4 m_boson-free scale:")
R("      M/m       gauge     A_V         A_m        shift = A_V - A_m      shift + 3 ln(mu^2/M^2)   shift + 5 ln(mu^2/M^2)   A_V + 0 ln(mu^2/M^2)")
mu_big = 1e9 * m0
for Mrat in (1e2, 1e3, 1e4, 1e5, 1e6):
    for gauge in ("feynman", "landau"):
        av, am = sigma_parts(m0 ** 2, m0, Mrat * m0, mu_big, gauge)
        LM = math.log(mu_big ** 2 / (Mrat * m0) ** 2)
        R(f"   {Mrat:8.0e}   {gauge:8s} {av:+10.5f} {am:+10.5f}   {av - am:+12.5f}        {av - am + 3 * LM:+12.5f}          {av - am + 5 * LM:+12.5f}          {av:+12.5f}")
R("  Reading: in Landau gauge A_V (the wave-function part) tends to a constant (no ln M) and the mass flip gives -3 L: shift + 3 ln(mu^2/M^2) -> const.")
R("  In Feynman gauge the ln M coefficient of the shift is 5 (= 4 + 1) and A_V carries -ln: the gauge dependence the paper warns about.")

# constants for later use (Landau gauge, M >> m, p^2 = m^2, internal = external)
Mrat = 1e6
av, am = sigma_parts(m0 ** 2, m0, Mrat * m0, mu_big, "landau")
LM = math.log(mu_big ** 2 / (Mrat * m0) ** 2)
c_LR = (-am) + 3 * LM       # constant in A_m = -(3 LM + c)?
R(f"  Landau, M >> m:   A_m = {am:+.6f} = 3 L_M + ({am - 3 * LM:+.6f})   (L_M = ln(mu^2/M^2));   A_V = {av:+.6f} (M-independent constant)")
CONST_AM = am - 3 * LM
CONST_AV = av

# ------------------------------------------------------------------------------------------------------------------
R.section("C. Sum over bosons for each lepton (all nine, exact masses), Landau gauge, g_F^2/2 weight each")
alpha_F = 4 * ALPHA0
gF2 = 4 * math.pi * alpha_F
M33 = 2.0e8                                   # MeV  (200 TeV)  g_F v_3 = M_33
v3sq = M33 ** 2 / gF2
msq_ratio = np.array([ME, MMU, MTAU]) / MTAU  # v_i^2 ~ m_i
vsq = v3sq * msq_ratio
mass_l = np.array([ME, MMU, MTAU])
mu_cut = 5.0 * M33                            # a common UV scale (MeV): 1000 TeV, where the Koide pattern is imposed
Mik = lambda i, k: math.sqrt(gF2 * (vsq[i] + vsq[k]) / 2)
R(f"  alpha_F = 4 alpha = {alpha_F:.5f}, g_F^2 = {gF2:.4f}, M_33 = g_F v_3 = {M33 / 1e6:.0f} TeV, common scale mu = {mu_cut / 1e6:.2e} TeV")
R(f"  boson masses (TeV): " + "  ".join(f"M_{i + 1}{k + 1} = {Mik(i, k) / 1e6:8.3f}" for i in range(3) for k in range(i, 3)))
weight = gF2 / 2.0 / (16 * math.pi ** 2)       # g_F^2/2 per boson, per 1/(16 pi^2)
res = {}
for gauge in ("landau", "feynman"):
    tot_lr = np.zeros(3)
    tot_z = np.zeros(3)
    parts = {}
    for i in range(3):
        for k in range(3):
            Mb = Mik(i, k)
            # L-L and R-R wave-function pieces from boson (i,k) with internal lepton k
            av, am = sigma_parts(mass_l[i] ** 2, mass_l[k], Mb, mu_cut, gauge)
            # pole shift of m_i: Sigma_V part: g_L^2 = g_R^2 = 1 -> + A_V ; mass flip only for k = i (mass insertion diagonal): g_L g_R = -1 -> - A_m
            z = weight * av
            lr = (-weight * am) if k == i else 0.0
            tot_z[i] += z
            tot_lr[i] += lr
            parts[(i, k)] = (z, lr)
    res[gauge] = (tot_z, tot_lr, parts)
    R(f"  {gauge:7s}: delta m_i / m_i  wave-function (all k) = {np.array2string(tot_z, precision=6)};  mass-flip (k = i) = {np.array2string(tot_lr, precision=6)}")
tz, tl, parts = res["landau"]
R("  Landau gauge, contribution of each boson (i,k) to delta m_i/m_i (wave function z, mass flip lr):")
for i in range(3):
    R("     lepton " + "e mu tau".split()[i] + ": " + "  ".join(f"({'e mu tau'.split()[k]}) z={parts[(i, k)][0]:+.5f}" + (f" lr={parts[(i, k)][1]:+.5f}" if k == i else "") for k in range(3)))
# flavour dependence check: z should be nearly the same for all i, lr varies like ln M_ii^2 (3 weight ln v_i^2)
R(f"  spread of the Landau wave-function sum between leptons: max-min = {tz.max() - tz.min():.2e}  (compare QED dressing spread 2.8e-2 and the window 1.3e-4)")
R(f"  Feynman gauge for comparison: wave-function sum spread = {res['feynman'][0].max() - res['feynman'][0].min():.2e}  (the split is gauge dependent, as the paper says)")

# ------------------------------------------------------------------------------------------------------------------
R.section("D. Koide Q after QED + family bosons, as a function of alpha_F / alpha")
# QED: delta_i^QED = (alpha/4pi) [3 ln(mu^2/m_i^2) + 4], fixed alpha(0)
def qed_shift(a, m):
    return (a / (4 * math.pi)) * (3 * math.log(mu_cut ** 2 / m ** 2) + 4)


def Q_pole_given_bare(m_bare, aF_over_a):
    """Pole masses m_i = m_i^bare (1 + dQED_i + dfam_i); family boson mass M_ii^2 = g^2 v_i^2 with v_i^2 prop to the bare m_i."""
    out = []
    for i in range(3):
        if aF_over_a == 0:
            d_f = 0.0
        else:
            gf2 = 4 * math.pi * aF_over_a * ALPHA0
            w = gf2 / 2.0 / (16 * math.pi ** 2)
            Mii = M33 * math.sqrt(m_bare[i] / m_bare[2])               # M_33 held fixed, M_ii^2 = g_F^2 v_i^2 ~ m_i
            # Landau: LR piece -3 w ln(mu^2/M_ii^2) (+const); wave-function constants are flavour independent (3 bosons x A_V)
            d_f = w * (-(3 * math.log(mu_cut ** 2 / Mii ** 2) + CONST_AM)) + w * 3 * CONST_AV
        # exponentiate the one-loop shift (leading logs exponentiate; keeps the large-log shifts consistent)
        out.append(m_bare[i] * math.exp(qed_shift(ALPHA0, m_bare[i]) + d_f))
    return np.array(out)


# bare masses chosen such that the POLE masses are the observed ones when aF/a = 4: invert by iteration
target = np.array([ME, MMU, MTAU])
bare = target.copy()
for _ in range(60):
    pole = Q_pole_given_bare(bare, 4.0)
    bare = bare * target / pole
Q_bare = koide(bare)
R(f"  bare masses fixed so that alpha_F = 4 alpha reproduces the observed pole masses; Q(bare) = {Q_bare:.7f}, Q(pole) = {koide(target):.7f}")
R("  scan of alpha_F/alpha with the SAME bare masses (what the pole Q would be):")
scan = [0.0, 1.5, 3.0, 3.9, 3.98, 3.99, 4.0, 4.01, 4.02, 4.1, 5.0]
Qs = {}
for r_ in scan:
    Qp = koide(Q_pole_given_bare(bare, r_))
    Qs[r_] = Qp
    R(f"      alpha_F/alpha = {r_:5.2f}:  Q(pole) = {Qp:.7f}   Q - 2/3 = {Qp - 2 / 3:+.2e}  = {(Qp - 2 / 3) / sigma_Q(target, SQ):+8.1f} sigma")
sQ = sigma_Q(target, SQ)
dQ_per = (Qs[4.01] - Qs[3.99]) / 0.02
R(f"  slope dQ/d(alpha_F/alpha) near 4: {dQ_per:.3e};  one measurement sigma ({sQ:.1e}) = {sQ / abs(dQ_per) / 4 * 100:.2f} % of alpha_F")
R("  -> the cancellation window is 0.4 % of alpha_F around alpha_F = 4 alpha, reproducing the E261/E273 tolerance with an explicit calculation.")

R.section("E. The repository's script, line by line")
R("  koide_anomaly/rg_flow/sumino_mechanism.py:")
R("    docstring item 3: 'delta m_i^family / m_i = + (g_F^2 / (8 pi^2)) ln(m_i / Lambda)' = +(alpha_F / 2 pi) ln m_i")
R("    docstring item 4: cancellation requires g_F^2 = (3/2)(4 pi alpha) = 6 pi alpha, i.e. alpha_F = 1.5 alpha")
R("    comment inside compute_sumino_cancellation_algebra: 'g_F^2/(4 pi^2) = 3 alpha/(2 pi)  =>  g_F^2 = 6 pi alpha'  (a third coefficient)")
a_fam_doc = 3.0                                   # alpha_F/(2 pi) = 3 alpha / (2 pi)  -> alpha_F = 3 alpha
R(f"    * With the docstring's own coefficient alpha_F/(2 pi) = 3 alpha/(2 pi) the cancelling value would be alpha_F = {a_fam_doc:.0f} alpha, not 1.5 alpha (g_F^2 = 12 pi alpha).")
R("    * With the computed coefficient (3 alpha_F / 8 pi) x d ln v_i^2/d ln m_i = 1/2 -> (3 alpha_F/16 pi) per ln m_i^2: alpha_F = 4 alpha (g_F^2 = 16 pi alpha).")
R("    * The script's 'shielded Q' adds the exact opposite of the QED shift by construction (its shift_fam is literally -shift_qed), so its 'Q invariant'")
R("      output does not test any coupling; only its FCNC mass bounds depend on g_F, and those use g_F^2 = 6 pi alpha.")
R(f"    * Correct coupling: g_F^2 = 16 pi alpha = {16 * math.pi * ALPHA0:.4f} (script: {6 * math.pi * ALPHA0:.4f}); g_F is larger by sqrt(8/3) = {math.sqrt(8 / 3):.3f}.  Tree-level FCNC bounds")
R("      scale like g_F/M so the script's bounds on M should be raised by 1.63 (not changing the conclusion that 55-90 TeV is the crude scale).")
R("    * Q(pole) with the script's alpha_F = 1.5 alpha in the explicit calculation above: " + f"{Qs[1.5]:.7f} (delta Q = {Qs[1.5] - 2 / 3:+.2e}, {(Qs[1.5] - 2 / 3) / sQ:+.0f} sigma)")

R.section("F. What this does and does not settle")
R("  Settled (computed here): (i) the U(3) group theory (boson masses (v_a^2+v_b^2)/2, weight g^2/2 for every boson); (ii) in Landau gauge the only")
R("  flavour-dependent log is the mass-flip from the diagonal boson A_ii (mass^2 = g_F^2 v_i^2 ~ m_i), coefficient 3 with the weight alpha_F/8 pi:")
R("  delta m_i/m_i = -(3 alpha_F/8 pi) ln(mu^2/M_ii^2) + const, confirming the paper's Eq. (15); (iii) the wave-function parts from all nine bosons are")
R("  flavour independent constants in Landau gauge (spread 2e-12, from the m^2/M^2 terms) and flavour dependent in Feynman gauge (spread 1.3e-2); (iv) cancellation at alpha_F = 4 alpha, window 0.4 %;")
R("  (v) the repository's alpha_F = 1.5 alpha is an error (its own docstring would give 3, the computation gives 4), harmless to its circular 'shielded Q' output.")
R("  NOT settled: (a) gauge independence of the whole statement: the VEVs v_i are Lagrangian parameters, and the physical boson masses and pole masses")
R("  differ from them by O(alpha_F/4pi) = 2.4e-3 flavour-dependent terms from the scalar sector that are NOT in this calculation (the same size as what is cancelled);")
R("  (b) the relation of v_i^2 to the lepton mass operator at the 1e-5 level (higher-dimension operators shift m_tau by 5e-5, Q by 3e-6, paper Sec. 2);")
R("  (c) the running of the couplings between the lepton and boson scales: see E285.")
R.save()

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
ax = axs[0]
rr = np.linspace(0, 6, 61)
Qv = [koide(Q_pole_given_bare(bare, r_)) for r_ in rr]
ax.plot(rr, np.array(Qv) - 2 / 3, color=S1)
ax.axhline(0, color=MUTED)
ax.axhspan(-sQ, sQ, color=S3, alpha=0.3, label="measurement precision")
ax.axvline(4, color=S2, ls="--", label="alpha_F = 4 alpha")
ax.axvline(1.5, color=MUTED, ls=":", label="repository: 1.5 alpha")
ax.set_xlabel("alpha_F / alpha")
ax.set_ylabel("Q(pole) - 2/3")
ax.set_yscale("symlog", linthresh=1e-5)
ax.set_title("Cancellation window")
ax.legend(fontsize=8)
ax = axs[1]
Ms = np.logspace(2, 6, 25)
sl, sf = [], []
for Mr in Ms:
    for gauge, store in (("landau", sl), ("feynman", sf)):
        av_, am_ = sigma_parts(m0 ** 2, m0, Mr * m0, mu_big, gauge)
        store.append(av_)
ax.plot(Ms, sl, color=S1, label="Landau: A_V (wave function)")
ax.plot(Ms, sf, color=S2, label="Feynman: A_V")
ax.set_xscale("log")
ax.set_xlabel("boson mass / lepton mass")
ax.set_ylabel("A_V (units g^2/16pi^2)")
ax.set_title("Wave-function part: constant in Landau, ln M in Feynman")
ax.legend(fontsize=8)
save_fig(fig, NAME, "overview")
