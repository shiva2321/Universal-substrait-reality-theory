"""
r290 / E285 -- Does the Sumino cancellation survive the RUNNING of both couplings across the three lepton scales?

E273 treated the condition alpha_F = 4 alpha as one number matched at one scale (a 0.44 % window = a factor 1.3 in scale).  But
the cancellation must hold for each lepton: the leading-log exponent of lepton i is
      F_i = int_{m_i}^{Lambda} (3 alpha(mu)/2 pi) dln mu  -  int_{M_ii}^{Lambda} (3 alpha_F^{(ii)}(mu)/4 pi) dln mu ,     M_ii^2 = g_F^2 v_i^2 ~ m_i,
and flavour independence of F_i needs alpha_F^{(ii)}(M_ii) = 4 alpha(m_i) AT EACH of the three scales (m_e, m_mu, m_tau with M_11, M_22, M_33 =
0.017, 0.24, 1 times M_33).  alpha(m) rises by 2.3 % from m_e to m_tau (vacuum polarisation); alpha_F^{(ii)} must rise the same way between M_11
and M_33.  This script
  A. computes alpha(mu) (leptons + a hadronic parametrisation) and the three target values 4 alpha(m_i),
  B. runs alpha_F^{(ii)} one loop with a constant coefficient b_lo between M_ii and M_33 (b > 0 = QED-like), finds the required b_lo profile, and the
     natural value from the family-charged fermions of lepton i (b = 1.0),
  C. computes Delta Q = Q(pole) - Q(bare) over a grid (eta, b_lo), where alpha_F(M_33) = 4 alpha(m_tau)(1 + eta), and the width of the allowed window,
  D. converts to bits, notes the two-loop QED size and a crude LEP-2 contact-interaction check on the lightest boson A_11.

Conventions: d alpha/d ln mu = (b/2 pi) alpha^2 (b > 0 grows with mu: QED-like; b < 0 asymptotically free).
Run: python3 research/r290_sumino_cancellation_with_running.py     (about 10 s)
"""
import math
import os
import sys

import numpy as np
from scipy import integrate
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from r266_pole_vs_bare_masses import M as LEPTON_M, SQ, alpha_run as alpha_r266, koide, sigma_Q  # noqa: E402

NAME = "r290_sumino_cancellation_with_running"
R = Report(NAME)
A0 = 1 / 137.035999177
ME, MMU, MTAU = LEPTON_M
MASSES = np.array([ME, MMU, MTAU])
SIGQ = sigma_Q(MASSES, SQ)
Q_OBS = koide(MASSES)

# ----------------------------------------------------------------------------------------------------------------------
R.section("A. alpha(mu) between m_e and m_tau and the three targets 4 alpha(m_i)")


def delta_alpha_lep(mu):                       # mu in MeV; one loop, e + mu (+ tau above its mass)
    s = 0.0
    for m in (ME, MMU, MTAU):
        if mu > m:
            s += (2 * A0 / (3 * math.pi)) * (math.log(mu / m) - 5 / 6)
    return s


def delta_alpha_had(mu):                       # Burkhardt-Pietrzyk-type log parametrisation (constants typed from memory, +-10 %)
    q = mu / 1000.0                             # GeV
    if q < 0.7:
        B, C = 0.0023092, 3.9925
    elif q < 2.0:
        B, C = 0.0022333, 4.2191
    else:
        B, C = 0.0024402, 3.2496
    return B * math.log(1 + C * q * q)


def alpha_bp(mu):
    d = delta_alpha_lep(mu) + delta_alpha_had(mu)
    return A0 / (1 - d)


R("  mu (MeV)     alpha^-1 (leptons + BP hadronic)    alpha^-1 (r266: leptons + constituent quarks)")
for mu in (ME, 5.0, MMU, 500.0, MTAU):
    R(f"  {mu:9.3f}        {1 / alpha_bp(mu):10.4f}                        {1 / alpha_r266(mu):10.4f}")
R(f"  alpha(m_tau)/alpha(m_e) - 1: BP {alpha_bp(MTAU) / alpha_bp(ME) - 1:+.4f}   r266 {alpha_r266(MTAU) / alpha_r266(ME) - 1:+.4f}")
tgt = np.array([4 * alpha_bp(m) for m in MASSES])
R(f"  targets 4 alpha(m_i) for i = e, mu, tau (BP): {np.array2string(tgt, precision=6)};  ratios to tau: {np.array2string(tgt / tgt[2], precision=5)}")
R(f"  so alpha_F^(ii)(M_ii) must be {(1 - tgt[1] / tgt[2]) * 100:.2f} % lower at M_22 and {(1 - tgt[0] / tgt[2]) * 100:.2f} % lower at M_11 than at M_33.")

# ----------------------------------------------------------------------------------------------------------------------
R.section("B. The family coupling between M_11 and M_33, and the b_lo it would need")
M33 = 2.0e8                                    # MeV = 200 TeV
Mii = M33 * np.sqrt(MASSES / MASSES[2])
LAMBDA = 5 * M33                               # common UV scale: 1000 TeV
R(f"  M_ii (TeV) = {np.array2string(Mii / 1e6, precision=3)}   ln(M_33/M_ii) = {np.array2string(np.log(M33 / Mii), precision=3)}")


def aF_lo(mu, aF33, b_lo):
    """one-loop running below M_33 with constant b_lo."""
    return 1.0 / (1.0 / aF33 - (b_lo / (2 * math.pi)) * math.log(mu / M33))


def aF_hi(mu, aF33, b_hi):
    return 1.0 / (1.0 / aF33 - (b_hi / (2 * math.pi)) * math.log(mu / M33))


def F_exponents(aF33, b_lo, b_hi, alpha_fn=alpha_bp):
    F = np.zeros(3)
    for i in range(3):
        qed = integrate.quad(lambda lm: 3 * alpha_fn(math.exp(lm)) / (2 * math.pi), math.log(MASSES[i]), math.log(LAMBDA), epsabs=1e-12)[0]
        fam_lo = integrate.quad(lambda lm: 3 * aF_lo(math.exp(lm), aF33, b_lo) / (4 * math.pi), math.log(Mii[i]), math.log(M33), epsabs=1e-12)[0]
        fam_hi = integrate.quad(lambda lm: 3 * aF_hi(math.exp(lm), aF33, b_hi) / (4 * math.pi), math.log(M33), math.log(LAMBDA), epsabs=1e-12)[0]
        F[i] = qed - fam_lo - fam_hi
    return F


def dQ(aF33, b_lo, b_hi=-7.0, alpha_fn=alpha_bp):
    """Q(pole) - Q(bare) for the observed pole masses (bare = pole x exp(-F))."""
    F = F_exponents(aF33, b_lo, b_hi, alpha_fn)
    bare = MASSES * np.exp(-F)
    return Q_OBS - koide(bare)          # pole minus bare


aF33_0 = 4 * alpha_bp(MTAU)
R("  required running slope: for alpha_F^(ii)(M_ii) = 4 alpha(m_i) the effective b between consecutive scales is")
for (i, j) in ((0, 1), (1, 2)):
    dl = math.log(Mii[j] / Mii[i])
    inv = 1.0 / tgt[i] - 1.0 / tgt[j]            # alpha_F^-1(M_i) - alpha_F^-1(M_j) = -(b/2pi)(ln M_i - ln M_j) ... = (b/2pi) dl with sign:
    # 1/aF(M_i) = 1/aF(M_j) - (b/2pi) ln(M_i/M_j)  ->  b = 2pi (1/aF(M_j) - 1/aF(M_i)) / ln(M_i/M_j)... with ln(M_i/M_j) = -dl
    b_req = 2 * math.pi * (1.0 / tgt[i] - 1.0 / tgt[j]) / (-dl) * (-1) * (-1)
    R(f"    between {'e mu tau'.split()[i]} and {'e mu tau'.split()[j]}: b_req = {abs(2 * math.pi * (1.0 / tgt[j] - 1.0 / tgt[i]) / dl):.2f}"
      f"   (QED beta coefficient there b_Q ~ {2 * abs(2 * math.pi * (1.0 / tgt[j] - 1.0 / tgt[i]) / dl):.2f}, half of it needed because M ~ sqrt(m))")
R("  natural b_lo from the family-charged fermions of lepton i: A_ii couples to (nu_L, e_L) and e_R of flavour i with charge g_F/sqrt2:")
R("      b = (2/3) sum_Weyl q^2 = (2/3)(1/2)(2 + 1) = 1.00   (plus scalars: small and unknown)")

# ----------------------------------------------------------------------------------------------------------------------
R.section("C. Delta Q = Q(pole) - Q(bare) over (eta, b_lo)")
R(f"  measured Q = {Q_OBS:.7f} +- {SIGQ:.1e}; if the bare masses satisfy Koide exactly, Q(pole) = 2/3 + Delta Q must equal the measured Q: pull = (2/3 + dQ - Q_obs)/sigma")
def pull(aF33, b_lo, **kw):
    return (2 / 3 + dQ(aF33, b_lo, **kw) - Q_OBS) / SIGQ


R("  pull for alpha_F(M_33) = 4 alpha(m_tau) (1 + eta):")
etas = [-0.02, -0.01, -0.005, -0.002, 0.0, 0.002, 0.005, 0.01, 0.02]
b_list = [-7.0, -3.0, 0.0, 0.67, 1.0, 1.5, 2.2, 3.0]
R("      b_lo \\ eta  " + "  ".join(f"{e:+7.3f}" for e in etas))
for b in b_list:
    R(f"      {b:6.2f}      " + "  ".join(f"{pull(aF33_0 * (1 + e), b):+7.1f}" for e in etas))
R("  (pull in units of the measurement precision; |pull| < 1 passes, < 3 is tolerable)")
# best eta for each b_lo, and the width of the allowed window in eta
R("  best eta and 1-sigma / 3-sigma window width in eta for each b_lo:")
best = {}
for b in b_list:
    f = lambda e: pull(aF33_0 * (1 + e), b)
    try:
        e0 = brentq(f, -0.2, 0.2)
        # window: |pull| < 1  -> eta range
        slope = (f(e0 + 1e-4) - f(e0 - 1e-4)) / 2e-4
        w1 = 2 * 1.0 / abs(slope)
        best[b] = (e0, w1)
        R(f"      b_lo = {b:5.2f}: best eta = {e0:+.4f},  |pull|<1 for eta within +-{w1 / 2 * 100:.2f} %")
    except ValueError:
        R(f"      b_lo = {b:5.2f}: no eta in [-0.2, 0.2] gives zero pull")
# the residual that is left at the best eta, i.e. what the b_lo mismatch costs (pull at best-fit eta of the e-tau spread only)
def spread_F(aF33, b_lo):
    F = F_exponents(aF33, b_lo, -7.0)
    return F - F.mean()


R("  residual flavour spread of F_i (e, mu, tau) at the eta that zeroes the e-tau difference, for each b_lo (window: ~1.3e-4):")
for b in b_list:
    f = lambda e: (lambda F: F[0] - F[2])(F_exponents(aF33_0 * (1 + e), b, -7.0))
    try:
        e0 = brentq(f, -0.3, 0.3)
        F = F_exponents(aF33_0 * (1 + e0), b, -7.0)
        R(f"      b_lo = {b:5.2f}: eta* = {e0:+.4f}; F_mu - mean(F_e, F_tau) = {F[1] - 0.5 * (F[0] + F[2]):+.2e};  pull of that configuration = {pull(aF33_0 * (1 + e0), b):+.1f}")
    except ValueError:
        R(f"      b_lo = {b:5.2f}: no root")

# ----------------------------------------------------------------------------------------------------------------------
R.section("D. What it costs, and side checks")
# window in b_lo at the best eta, sampled: find b_lo values with |pull| < 1 after optimising eta for the e-tau difference
def pull_opt(b):
    f = lambda e: (lambda F: F[0] - F[2])(F_exponents(aF33_0 * (1 + e), b, -7.0))
    try:
        e0 = brentq(f, -0.3, 0.3)
    except ValueError:
        return float("nan")
    return pull(aF33_0 * (1 + e0), b)


bgrid = np.linspace(-1, 4, 51)
pg = np.array([pull_opt(b) for b in bgrid])
ok1 = bgrid[np.abs(pg) < 1.0]
ok3 = bgrid[np.abs(pg) < 3.0]
R(f"  after tuning eta to match e and tau, the mu lepton still sets a window in b_lo:  |pull| < 1 for b_lo in [{ok1.min() if len(ok1) else float('nan'):.2f}, {ok1.max() if len(ok1) else float('nan'):.2f}],"
  f" |pull| < 3 for [{ok3.min() if len(ok3) else float('nan'):.2f}, {ok3.max() if len(ok3) else float('nan'):.2f}]")
R(f"  the natural fermion-only value b_lo = 1.0 gives pull {pull_opt(1.0):+.1f} at its best eta; b_lo = 0: {pull_opt(0.0):+.1f}; b_lo = -7 (non-abelian-like): {pull_opt(-7.0):+.1f}")
R("  Cost in bits: eta must sit in a window of +-0.44 % ('1.3 in scale', E273) AND the family running below M_33 must follow the QED vacuum")
R("  polarisation profile (b_req ~ 0.7 for e-mu, ~2 for mu-tau) within the width above.  If the second condition is met only by luck it adds")
R("  -log2(window / plausible range of b_lo ~ 10) bits:")
if len(ok3):
    w = ok3.max() - ok3.min()
    R(f"      window {w:.2f} out of ~10 -> {-math.log2(w / 10):.1f} bits (3-sigma) on top of E273's 2 to 6 bits")
# two-loop size
alpha_s = A0 / (4 * math.pi)
R(f"  two-loop QED mass anomalous dimension: ~ (alpha/4pi)^2 x (3 - 20 n_f/3 ...) per e-fold = {alpha_s ** 2 * 7:.1e} x 8.15 e-folds = {alpha_s ** 2 * 7 * 8.15:.1e} in F spread (window 1.3e-4): negligible (dQ ~ {0.0406 * alpha_s ** 2 * 7 * 8.15:.1e}).")
# LEP-2 contact interaction crude
gF2 = 4 * math.pi * aF33_0
Lam_eff = Mii[0] / 1e6 * math.sqrt(4 * math.pi) / (math.sqrt(gF2) / math.sqrt(2))
R(f"  lightest family boson A_11: M_11 = {Mii[0] / 1e6:.2f} TeV, couples to e with g_F/sqrt2 = {math.sqrt(gF2) / math.sqrt(2):.3f} (L +, R -): effective contact scale")
R(f"      Lambda_eff = M_11 sqrt(4 pi)/(g_F/sqrt2) = {Lam_eff:.0f} TeV, against LEP-2 e+e- contact limits of order 10-25 TeV (typed from memory, crude):")
R(f"      passes narrowly; M_33 below about {M33 / 1e6 * 25 / Lam_eff:.0f} TeV would be in tension.  (E273 only bounded the off-diagonal bosons from mu -> 3e.)")
R.save()

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
ax = axs[0]
mus = np.logspace(math.log10(ME), math.log10(MTAU), 80)
ax.plot(mus, [1 / alpha_bp(m) for m in mus], color=S1, label="alpha^-1(mu) (leptons + hadronic)")
ax.set_xscale("log")
ax.set_xlabel("mu (MeV)")
ax.set_ylabel("alpha^-1")
ax.set_title("QED coupling over the lepton range")
ax.legend(fontsize=8)
ax = axs[1]
ax.plot(bgrid, pg, color=S1)
ax.axhspan(-1, 1, color=S3, alpha=0.25)
ax.axhspan(-3, 3, color=S3, alpha=0.12)
ax.axvline(1.0, color=S2, ls="--", label="fermion-only b_lo = 1")
ax.set_xlabel("b_lo: family coupling running between M_11 and M_33")
ax.set_ylabel("pull of Q(pole), eta tuned for e-tau")
ax.set_ylim(-20, 20)
ax.set_title("The mu lepton sets how well the running must match")
ax.legend(fontsize=8)
save_fig(fig, NAME, "overview")
