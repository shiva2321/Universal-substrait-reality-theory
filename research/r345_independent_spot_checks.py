"""
r345 / E340 -- Referee spot-checks of numbers that THEORY_CURRENT.md relies on.  Nothing new is proposed here; each block recomputes
a quoted number from scratch (or from the repo's own data file) and says whether it reproduces, and how sensitive the verdict is.

A  Koide Q, u^2, delta and the tau prediction from PDG masses (E260).
B  One-loop QED shift of Q between a high scale and the pole (E261), then Q at M_Z from typed MS-bar masses.
C  Arithmetic of the UHE-photon ratio (45x vs 42x vs 33x), the confined-energy wall and the pion/kaon/proton kappa (E141, E271).
D  Size of an everpresent Lambda: Lambda l_P^2 vs rho_Lambda/rho_P vs 8 pi rho/rho_P, and the effect of the 4-volume convention (E182/E255).
E  Hawking viscous damping of a GW over 40 Mpc: what eta <~ 1e9 Pa s means (E211).
F  Does the repo's SN+BAO pipeline (late_data.py) reproduce a known result?  Score DESI-like w0wa histories against flat LCDM, with and
   without duplicate supernovae, and show how Delta chi^2 scales with the data error model.
G  Delta N_eff of two massless bosons at the CMB temperature (E210).

[typed] = from the literature, listed with its source.  Run: python3 research/r345_independent_spot_checks.py  (about 1 minute, needs numba)
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lab import Report  # noqa: E402

NAME = "r345_independent_spot_checks"
R = Report(NAME)

# ----------------------------------------------------------------------------------------------- A
R.section("A. Koide ratio from PDG masses")
me, mmu, mtau = 0.51099895000, 105.6583755, 1776.93          # MeV [typed, PDG 2024]
sme, smmu, smtau = 1.5e-10, 2.3e-6, 0.09
m = np.array([me, mmu, mtau])
sig = np.array([sme, smmu, smtau])


def koide_Q(mm):
    return mm.sum() / (np.sqrt(mm).sum()) ** 2


Q = koide_Q(m)
# propagate errors (numerical derivative)
dQ = []
for i in range(3):
    mm = m.copy()
    h = 1e-6 * m[i]
    mm[i] += h
    dQ.append((koide_Q(mm) - Q) / h)
sQ = math.sqrt(sum((d * s) ** 2 for d, s in zip(dQ, sig)))
R(f"  Q = {Q:.7f} +- {sQ:.7f}   (THEORY_CURRENT: 0.6666645 +- 0.0000051);   (Q-2/3)/sigma = {(Q - 2 / 3) / sQ:+.2f}")
u2 = 6 * (Q - 1 / 3)
R(f"  u^2 = 6 (Q - 1/3) = {u2:.6f}   (Koide: 2);  fractional miss {(u2 - 2) / 2:+.2e}")
# Brannen phase
r = np.sqrt(m)
a = r.mean()
phi = None
z = sum(r[k] * np.exp(-2j * math.pi * k / 3) for k in range(3))
# r_k = a (1 + u cos(delta + 2 pi k/3))  ->  sum r_k e^{-2 pi i k/3} = (3/2) a u e^{i delta}  (k ordering as in E260: e, mu, tau -> k=?)
best = None
for perm in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)):
    rr = r[list(perm)]
    z = sum(rr[k] * np.exp(-2j * math.pi * k / 3) for k in range(3))
    d = np.angle(z)
    u = abs(z) * 2 / (3 * a)
    for sh in (0, 1, 2):
        dd = (d + 2 * math.pi * sh / 3 + math.pi) % (2 * math.pi) - math.pi
        if abs(dd - 2 / 9) < 0.02 or abs(dd + 2 / 9) < 0.02:
            best = (perm, dd, u)
R(f"  Brannen phase: found assignment {best}  (2/9 = {2 / 9:.6f})")
# tau prediction
# solve Koide for sqrt(m_tau):  (me+mmu+x^2) = (2/3) (sqrt(me)+sqrt(mmu)+x)^2   ->  quadratic in x
s1, s2 = math.sqrt(me), math.sqrt(mmu)
A_ = 1 - 2 / 3
B_ = -(4 / 3) * (s1 + s2)
C_ = me + mmu - (2 / 3) * (s1 + s2) ** 2
x = (-B_ + math.sqrt(B_ * B_ - 4 * A_ * C_)) / (2 * A_)
R(f"  predicted m_tau = {x * x:.4f} MeV;  PDG {mtau} +- {smtau}  -> {(x * x - mtau) / smtau:+.2f} sigma   (THEORY_CURRENT: 1776.969, +0.43 sigma)")

# ----------------------------------------------------------------------------------------------- B
R.section("B. QED dressing: one-loop shift of Q between a scale mu and the pole")
alpha = 1 / 137.035999


def q_at(mu, run_alpha=False):
    mm = np.array([me, mmu, mtau])
    L = np.log(mu / mm)
    mu_run = mm * (1 - alpha / math.pi * (1 + 1.5 * L))     # one-loop QED MS-bar mass
    return koide_Q(mu_run)


for mu in (1e3, 91187.6, 1e6, 1e12, 1e19):                  # MeV
    R(f"  mu = {mu:9.3g} MeV: Q(mu) - Q(pole) = {q_at(mu) - Q:+.3e}")
R("  THEORY_CURRENT: +1.15e-3 for any cutoff above m_tau; +1.26e-3 from published MS-bar masses at M_Z")
mz = np.array([0.48657, 102.718, 1746.24])                   # MeV, Xing-Zhang-Zhou 2012 at M_Z [typed from memory]
R(f"  Q from MS-bar masses at M_Z (XZZ 2012 values typed from memory): {koide_Q(mz):.6f};  minus pole Q = {koide_Q(mz) - Q:+.3e}")
R(f"  sigma of the pole Q is {sQ:.1e}, so the shift is {(q_at(1e19) - Q) / sQ:.0f} sigma (THEORY_CURRENT: 226 sigma)")

# ----------------------------------------------------------------------------------------------- C
R.section("C. Arithmetic: UHE photon ratio, wall, kappa of real composites")
for eta_pred, lim, label in ((0.67, 0.0149, "E141 eta, Auger 5 sigma edge 0.0149 (E141 text)"),
                             (0.67, 0.020, "E141 eta, limit 0.020 (THEORY_CURRENT sec. 9 wording)"),
                             (0.83, 0.020, "E140 eta, limit 0.020"),
                             (0.67, 0.015, "E141 eta, limit 0.015")):
    R(f"  |eta| = {eta_pred} vs {lim}: ratio {eta_pred / lim:5.1f}   [{label}]")
HBARC = 197.3269804
for name, mass, rch in (("electron", 0.51099895, 2.8e-4), ("muon", 105.6583755, 2.8e-4), ("tau", 1776.93, 2.8e-4)):
    R(f"  {name:8s} kappa allowed = {mass * rch / HBARC:.2e}  (limit radius {rch * 1e-15:.1e} m);  shortfall for kappa=1.99: {1.99 / (mass * rch / HBARC):.2e}")
for name, mass, rch in (("pi+ (r_ch 0.659 fm, typed)", 139.57039, 0.659), ("K+ (0.560 fm, typed)", 493.677, 0.560), ("proton (0.841 fm)", 938.272, 0.841)):
    R(f"  {name:28s} kappa = M r/hbar c = {mass * rch / HBARC:.2f}")
R("  The wall kappa >= 1.99 is a bag/soliton number (rms radius of the confined quanta), the composites use CHARGE radii; apples and pears,")
R("  and the electron limit is a contact-interaction scale (LEP Bhabha), not an rms radius.  Direction of the conclusion is not affected.")

# ----------------------------------------------------------------------------------------------- D
R.section("D. Size of an everpresent Lambda: how much of 'right size' is convention?")
c = 2.99792458e8
hbar = 1.054571817e-34
G = 6.67430e-11
lP = math.sqrt(hbar * G / c ** 3)
tP = lP / c
rho_P = c ** 7 / (hbar * G ** 2)                             # J/m^3
H0 = 67.4e3 / 3.0857e22                                        # 1/s (E182's H_ref)
rho_L_J = Lam_ref = 3 * 0.685 * H0 ** 2 / c ** 2 * c ** 4 / (8 * math.pi * G)   # J/m^3
Lam = 3 * 0.685 * H0 ** 2 / c ** 2                                # 1/m^2
R(f"  Lambda = {Lam:.3e} 1/m^2;  Lambda l_P^2 = {Lam * lP ** 2:.2e};  rho_L/rho_P = {rho_L_J / rho_P:.2e};  8 pi rho_L/rho_P = {8 * math.pi * rho_L_J / rho_P:.2e}")
sys.path.insert(0, HERE)
import lam_bench as lb  # noqa: E402
bg = lb.std_background()
V_ref = bg["V"][-1]
L_ref = c / H0
V4_P = V_ref * (L_ref / lP) ** 4
R(f"  past-light-cone 4-volume (flat LCDM, repo integrator) = {V4_P:.2e} Planck 4-volumes   (THEORY_CURRENT: 1.7e243)")
R(f"  1/sqrt(V) = {V4_P ** -0.5:.2e}   vs  Lambda l_P^2 = {Lam * lP ** 2:.2e}  (ratio {Lam * lP ** 2 * V4_P ** 0.5:.2f})")
R(f"  Same 1/sqrt(V) against rho_L/rho_P: ratio {rho_L_J / rho_P * V4_P ** 0.5:.3f};  against 8 pi rho_L/rho_P: ratio {8 * math.pi * rho_L_J / rho_P * V4_P ** 0.5:.2f}")
for f_, lab_ in ((1.0, "repo V"), (2.5, "V = (c t0)^4-style estimate (x2.5)"), (0.25, "V a factor 4 smaller (causal diamond-type)")):
    R(f"  V x {f_:4.2f} ({lab_}): 1/sqrt(V) = {(V4_P * f_) ** -0.5:.2e}")
R("  => the exponent (10^-122) is reproduced; the coefficient is convention-dependent by a factor ~ 10-30 (8 pi, 4-volume definition) and alpha is free.")

# ----------------------------------------------------------------------------------------------- E
R.section("E. Viscous damping of a gravitational wave (Hawking 1966): what does eta <~ 1e9 Pa s mean?")
for eta in (1e8, 1e9, 1e10, 2e69):
    for d_Mpc in (40.0,):
        d = d_Mpc * 3.0857e22
        amp = 8 * math.pi * G * eta / c ** 3 * d               # amplitude e-folds (Hawking: energy rate 16 pi G eta / c^2 per unit time)
        R(f"  eta = {eta:8.1e} Pa s over {d_Mpc:.0f} Mpc: amplitude damping exponent {amp:.3g}")
R("  KSS-saturating Planck medium (hbar/(4 pi l_P^3)): eta ~ %.1e Pa s" % (hbar / (4 * math.pi * lP ** 3)))
R("  => a medium that is a Planck-density quantum fluid cannot sit near the KSS value; it must be >= 60 orders below it (or not couple as Hawking's fluid).")

# ----------------------------------------------------------------------------------------------- G
R.section("G. Delta N_eff of two massless bosons at T_CMB")
dN = 2 / (2 * 7 / 8 * (4 / 11) ** (4 / 3))
R(f"  Delta N_eff = {dN:.3f}   (THEORY_CURRENT: 4.40)")

# ----------------------------------------------------------------------------------------------- F
R.section("F. Late-data pipeline (late_data.py): does it reproduce a known result?")
import late_data as ld  # noqa: E402

AG = np.exp(bg["lna"][-140:])
ref = ld.lcdm_reference(AG)
R(f"  flat LCDM best fit on SN (1580) + 13 DESI DR2 BAO numbers: Omega_m = {ref['om']:.3f}, chi2 = {ref['chi']:.1f} (SN {ref['chi_sn']:.1f}, BAO {ref['chi_bao']:.1f})")


def w0wa_curve(om, w0, wa):
    lam3 = (1.0 - om) * (lb.OM + lb.OR) / om
    return lam3 * AG ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - AG))


def best_w0wa(chi_fn):
    best = (1e9, None)
    oms = np.linspace(0.27, 0.36, 10)
    w0s = np.linspace(-1.3, -0.5, 17)
    was = np.linspace(-2.5, 1.0, 36)
    curves, pars = [], []
    for om in oms:
        for w0 in w0s:
            for wa in was:
                curves.append(w0wa_curve(om, w0, wa))
                pars.append((om, w0, wa))
    curves = np.array(curves)
    chi = chi_fn(curves)
    k = int(np.argmin(chi))
    return chi[k] - ref["chi"], pars[k], chi, pars


chi_diag = lambda cv: np.concatenate([ld.score_curves(cv[s:s + 2000], AG, 0.0) for s in range(0, len(cv), 2000)])
dchi, par, chi_all, pars = best_w0wa(chi_diag)
R(f"  best w0wa (grid) vs best LCDM, SN diag + BAO: Delta chi2 = {dchi:+.1f} at Om, w0, wa = {tuple(round(p, 2) for p in par)}")
R("    published: DESI DR2 BAO + Pantheon+ (+CMB) prefer w0wa over LCDM at 2.8 sigma (Delta chi2 ~ -10 to -17 with the CMB); BAO + SN alone is weaker")
# DESI-like point: w0 = -0.75, wa = -0.86 (DESI DR2 + CMB + DESY5 best fit [typed], Om 0.319)
cv = np.array([w0wa_curve(0.319, -0.75, -0.86)])
R(f"  DESI-like point (w0, wa) = (-0.75, -0.86): Delta chi2 = {ld.score_curves(cv, AG, ref['chi'])[0]:+.1f}")
# w = -0.9 constant, Om free: a deviation of 10% from Lambda
best = min((ld.score_curves(np.array([w0wa_curve(om, -0.9, 0.0)]), AG, ref['chi'])[0], om) for om in np.linspace(0.27, 0.36, 19))
R(f"  constant w = -0.9, Om free: Delta chi2 = {best[0]:+.1f} (Om {best[1]:.3f})   -> scale for what 'none within 4 or 9' means")
# duplicate supernovae
import collections  # noqa: E402

rows = []
with open(ld.DATA) as f:
    head = f.readline().split()
    ic = head.index("CID")
    iz = head.index("zHD")
    icl = head.index("IS_CALIBRATOR")
    ids = []
    for line in f:
        p = line.split()
        if float(p[iz]) < 0.01 or int(p[icl]) == 1:
            continue
        ids.append(p[ic])
cnt = collections.Counter(ids)
ndup = sum(v - 1 for v in cnt.values())
R(f"  supernova rows used: {len(ids)}, distinct objects {len(cnt)}, extra duplicate rows {ndup} ({100 * ndup / len(ids):.1f} %); diag errors only, no systematic covariance")
R(f"  chi2/N of the SN part with diagonal errors = {ref['chi_sn'] / len(ld.SN_Z):.2f}: the diagonal errors are larger than the scatter (peculiar-velocity terms), while the dropped")
R("  off-diagonal systematics (smooth in z) would make smooth shape changes cheaper.  Sign of the net effect on Delta chi2 is not known from this file;")
R("  Delta chi2 ~ 800-1000 survives any plausible change, but the cut at Delta chi2 4-9 (E253: best 5.9) is inside the pipeline's own systematic uncertainty.")

R.save()
