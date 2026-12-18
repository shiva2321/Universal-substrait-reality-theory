"""
r295 / E290 -- Mass by coupling, not by trapping: a chiral zero mode beats the Compton wall, and its mass is an overlap.

E271 showed that a point-like electron cannot get its mass from energy it confines (M c^2 R >= ~2 hbar c; the electron
is short by 2.7e6).  The exit named there was a protected zero mode whose mass is a small symmetry-breaking number.
This script builds that exit explicitly in one hidden direction y and puts numbers on it.

Model (hidden direction y, visible momentum k):  H = sigma_x k + K,  K = sigma_y p_y + sigma_z W(y),  E^2 = k^2 + lam^2,
lam = an eigenvalue of K.  With c = a + b, e = a - b the operator K is block off-diagonal, [[0, A],[A^T, 0]] with
A = d/dy + W(y), so lam = the singular values of A.  A zero mode of A is exp(-int W): exact, no tuning.
W(y) = the medium's 'Higgs-like condensate' (a scalar field that flips sign at a wall); its value is the wall scale M0.

A. One wall:  scalar field in the same condensate (confined energy) against the chiral zero mode.
B. Protection:  a zero mode survives any smooth wiggle of W(y) (lam_min falls exponentially with the box, no floor);
   no sign change in W -> no zero mode.
C. Two walls (kink + antikink = the L and R chiralities): the mass is the overlap; exact for square walls (mpmath),
   cross-checked for smooth (tanh) walls by singular values of the discretised A computed without cancellation.
D. Condensate sensitivity: d ln m / d M_between = -d   (the exponent).
E. How many e-folds the three leptons need for a wall scale M0 from 0.1 TeV to the Planck mass, and the hidden length.

[typed] = numbers from memory: LEP/LHC limits on heavy partners, the point-size limit 2.8e-19 m (as in E191).
Run: python3 research/r295_zero_mode_beats_the_wall.py   (about 20 s)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

import mpmath as mp  # noqa: E402

NAME = "r295_zero_mode_beats_the_wall"
R = Report(NAME)
HBARC_MEV_FM = 197.3269804
MASS = {"electron": 0.51099895, "muon": 105.6583755, "tau": 1776.93}     # MeV
MPL_MEV = 1.220890e22                                                    # Planck mass in MeV


def logsumexp(a):
    m = np.max(a)
    return m + np.log(np.sum(np.exp(a - m)))


def lam_min_bidiagonal(W_mid, h):
    """Smallest singular value of A = d/dy + W (discretised, Dirichlet psi_{N+1}=0).

    Row j:  (psi_{j+1} - psi_j)/h + W_j (psi_j + psi_{j+1})/2 = d_j psi_j + u_j psi_{j+1}.
    A is upper bidiagonal.  A^{-1}_{ij} = (-1)^{j-i} prod_{k=i}^{j-1} u_k / prod_{k=i}^{j} d_k  has no cancellation,
    and ||A^{-1}||_F = 1/lam_min up to (lam_min/lam_next)^2, so lam_min = 1/||A^{-1}||_F, good to any exponent.
    """
    d = -1.0 / h + 0.5 * W_mid
    u = 1.0 / h + 0.5 * W_mid
    N = len(d)
    ld, lu = np.log(np.abs(d)), np.log(np.abs(u))
    # S_ij = sum_{k=i}^{j-1} lu_k - sum_{k=i}^{j} ld_k   (j >= i)
    CU = np.concatenate([[0.0], np.cumsum(lu)])          # CU[j] = sum_{k<j} lu_k
    CD = np.concatenate([[0.0], np.cumsum(ld)])          # CD[j] = sum_{k<j} ld_k
    # entry (i,j): (CU[j]-CU[i]) - (CD[j+1]-CD[i])
    acc = -np.inf
    parts = []
    for i in range(N):
        j = np.arange(i, N)
        S = (CU[j] - CU[i]) - (CD[j + 1] - CD[i])
        parts.append(logsumexp(2 * S))
    acc = logsumexp(np.array(parts))
    return math.exp(-0.5 * acc)


def two_wall_lambda_exact(Mi, Mo, d, dps=120):
    """Exact lowest |lam| for piecewise-constant W = -Mo outside, +Mi inside (width d): transfer matrices."""
    mp.mp.dps = dps
    Mi, Mo, d = mp.mpf(Mi), mp.mpf(Mo), mp.mpf(d)

    def F(lam):
        ki = mp.sqrt(Mi ** 2 - lam ** 2)
        ko = mp.sqrt(Mo ** 2 - lam ** 2)
        a0, b0 = lam - Mo, ko                              # left decaying eigenvector
        C, Sh = mp.cosh(ki * d), mp.sinh(ki * d) / ki
        aR = C * a0 + Sh * (lam + Mi) * b0
        bR = C * b0 + Sh * (Mi - lam) * a0
        wa, wb = Mo - lam, ko
        return aR * wb - bR * wa

    # leading approximation lam ~ Mo * exp(-Mi d) * (Mi/Mo ...); solve in log-lambda by secant from there
    guess = Mo * mp.e ** (-Mi * d)
    root = mp.findroot(lambda x: F(x), (guess * mp.mpf("0.5"), guess * mp.mpf("2")), solver="secant", tol=mp.mpf(10) ** (-dps + 20), maxsteps=200)
    return root


# ---------------------------------------------------------------------------------------------------------------------
R.section("A. One wall: confined energy of a scalar against the chiral zero mode (same condensate W = M0 tanh(M0 y))")
y = np.linspace(-20, 20, 40001)
dy = y[1] - y[0]
M0 = 1.0
W = M0 * np.tanh(M0 * y)
# scalar in the same condensate: -psi'' + W^2 psi = w^2 psi  (no spin term)
diag = 2 / dy ** 2 + W ** 2
off = -np.ones(len(y) - 1) / dy ** 2
from scipy.linalg import eigh_tridiagonal  # noqa: E402

ev = eigh_tridiagonal(diag, off, select="i", select_range=(0, 1))[0]
R(f"  scalar field in the same wall: lowest w^2 = {ev[0]:.6f} M0^2  -> w = {math.sqrt(ev[0]):.4f} M0   (Poschl-Teller l(l+1)=1: "
  f"{math.sqrt(1 - ((-1 + math.sqrt(5)) / 2) ** 2):.4f})")
# Dirac / SUSY: H_- = -d^2 + W^2 - W' has an exact zero mode exp(-int W) = sech(M0 y)
psi = 1 / np.cosh(M0 * y)
psi /= math.sqrt(np.trapezoid(psi ** 2, y))
dpsi = np.gradient(psi, dy)
kin = np.trapezoid(dpsi ** 2, y)
pot = np.trapezoid(W ** 2 * psi ** 2, y)
spin = np.trapezoid(M0 * (1 / np.cosh(M0 * y)) ** 2 * M0 * psi ** 2, y)
R(f"  chiral zero mode psi = sech(M0 y):  <p^2> = {kin:.4f}, <W^2> = {pot:.4f}, <-W'> (spin term) = {-spin:.4f}  (units M0^2)")
R(f"  sum = {kin + pot - spin:+.2e}: the confinement energy is cancelled exactly by the spin-1/2 term; lam = 0.")
R(f"  rms width of the mode = {math.sqrt(np.trapezoid(y ** 2 * psi ** 2, y)):.3f} / M0;  E_confinement alone would be ~ M0 sqrt(<p^2>+<W^2>) = {math.sqrt(kin + pot):.3f} M0")
R("  The next (continuum) states start at M0, so the heavy partners sit at the wall scale.  The scalar has no such protection.")
R("  => the Compton wall M c^2 R >= ~2 hbar c is for energy that is confined; a chiral zero mode has none to pay (E = 0 exactly).")

# ---------------------------------------------------------------------------------------------------------------------
R.section("B. Protection: smooth wiggles of the condensate do not lift the zero modes; no sign change means no zero modes")
# Ring of length Lr (periodic, so no boundary artefacts).  W = two walls plus random smooth periodic wiggles; the
# lightest mode is exp(-int |W|) over the short arc between the walls.  Control: wiggles on a W that never changes sign.
rng = np.random.default_rng(1)
h = 0.025
Lr = 36.0
yb = np.arange(-Lr / 2, Lr / 2, h) + h / 2
Nn = len(yb)
def ring_lambda(Wm):
    A = np.zeros((Nn, Nn))
    idx = np.arange(Nn)
    A[idx, idx] = -1.0 / h + 0.5 * Wm
    A[idx, (idx + 1) % Nn] = 1.0 / h + 0.5 * Wm
    return np.linalg.svd(A, compute_uv=False)[-1]
def wiggle(amp):
    return sum(rng.normal() * amp * np.sin(2 * np.pi * k * yb / Lr + rng.uniform(0, 6.3)) for k in range(1, 6))
pred, got = [], []
for trial in range(24):
    dd = rng.uniform(8, 14)
    Wk = np.tanh(yb + dd / 2) - np.tanh(yb - dd / 2) - 1.0 + wiggle(0.06)
    # zero crossings and the integral of |W| between them
    sgn = np.sign(Wk)
    cross = np.where(np.diff(sgn) != 0)[0]
    if len(cross) != 2:
        continue
    seg = slice(cross[0], cross[1] + 1)
    pred.append(-np.sum(np.abs(Wk[seg])) * h)
    got.append(math.log(ring_lambda(Wk)))
pred, got = np.array(pred), np.array(got)
fitB = np.polyfit(pred, got, 1)
R(f"  ring of length {Lr:.0f}/M0, two walls + random smooth wiggles ({len(pred)} samples with exactly two sign changes):")
R(f"    ln lam_min against -int|W| over the short arc: slope {fitB[0]:.3f}, offset {fitB[1]:+.3f}, rms residual {np.std(got - np.polyval(fitB, pred)):.3f}")
R(f"    ln lam_min ranged {got.min():.1f} .. {got.max():.1f} (the wiggles move the exponent by up to {pred.max() - pred.min():.1f} e-folds; the zero modes stay)")
ctrl = []
for trial in range(24):
    Wk = 1.0 + wiggle(0.06)
    if Wk.min() <= 0.3:
        continue
    ctrl.append(ring_lambda(Wk))
R(f"  control, W never changes sign (W = 1 + wiggles, min W > 0.3): lam_min = {min(ctrl):.3f} .. {max(ctrl):.3f} M0  (no light mode: gap of order M0)")
R("  So the light fermion needs a sign change of the condensate, and not a particular profile: any wiggle on top leaves it, only its overlap exponent moves.")

# ---------------------------------------------------------------------------------------------------------------------
R.section("C. Two walls (L at the kink, R at the antikink): the mass is the overlap, exact for square walls")
ds_exact = [1, 2, 4, 8, 12, 16, 24, 32, 40, 51.5, 60]
vals = []
for dd in ds_exact:
    lam = two_wall_lambda_exact(1, 1, dd)
    vals.append(float(mp.log(lam)))
    R(f"  square walls, Mi=Mo=M0, d = {dd:5.1f}/M0:  m/M0 = {mp.nstr(lam, 6):>14s}   ln(m/M0) = {vals[-1]:9.3f}   "
      f"minus M0 d = {-dd:9.3f}   (difference {vals[-1] + dd:+.4f})")
fit = np.polyfit(ds_exact, vals, 1)
R(f"  fit over d = 1..60:  ln(m/M0) = {fit[0]:.4f} M0 d + {fit[1]:+.4f}   ->  m = {math.exp(fit[1]):.3f} M0 exp({-fit[0]:.4f} M0 d)  (exponent 1: m = M0 e^-M0 d)")
# smooth (tanh) walls, discretised
h = 0.01
Wt = lambda yy, dd: np.tanh(yy + dd / 2) - np.tanh(yy - dd / 2) - 1.0
tvals = []
for dd in (2, 4, 8, 12, 16, 24, 32):
    yb = np.arange(-dd / 2 - 14, dd / 2 + 14, h) + h / 2
    lam = lam_min_bidiagonal(Wt(yb, dd), h)
    tvals.append((dd, math.log(lam)))
    R(f"  tanh walls (width 1/M0), d = {dd:4.0f}/M0:  m/M0 = {lam:.4e}   ln = {math.log(lam):8.3f}")
tf = np.polyfit([t[0] for t in tvals], [t[1] for t in tvals], 1)
asym = [math.exp(t[1] + t[0]) for t in tvals[-3:]]
R(f"  asymptotically m e^(M0 d) / M0 = {asym[0]:.4f}, {asym[1]:.4f}, {asym[2]:.4f} for d = 16, 24, 32 (smooth tanh walls: m = 2 M0 e^-M0 d; square walls: m = M0 e^-M0 d)")

# ---------------------------------------------------------------------------------------------------------------------
R.section("D. The exponent is set by the condensate between the walls: d ln m / d M_between = -d")
for dd in (14.4, 30.0, 51.5):
    base = two_wall_lambda_exact(1.0, 1.0, dd)
    eps = mp.mpf("1e-6")
    up = two_wall_lambda_exact(1.0 + eps, 1.0, dd)
    dn = two_wall_lambda_exact(1.0 - eps, 1.0, dd)
    s_in = float((mp.log(up) - mp.log(dn)) / (2 * eps))
    upo = two_wall_lambda_exact(1.0, 1.0 + eps, dd)
    dno = two_wall_lambda_exact(1.0, 1.0 - eps, dd)
    s_out = float((mp.log(upo) - mp.log(dno)) / (2 * eps))
    R(f"  M0 d = {dd:5.1f}:  d ln m / d M_inside = {s_in:8.3f} (expect -(d - 1/2) = {-(dd-0.5):.1f});  d ln m / d M_outside = {s_out:7.3f}")
R("  So d ln m / d M_inside = -(M0 d - 1/2) and d ln m / d M_outside = +1/2 (the prefactor sqrt(Mi Mo)).")
R("  A 1 % shift of the condensate between the walls moves the mass by about (M0 d) %: 14 % to 51 % for the three cases above.")
R("  (This is the amplification used in E293: any environment that shifts the condensate shifts ln m by M0 d times as much.)")

# ---------------------------------------------------------------------------------------------------------------------
R.section("E. How many e-folds M0 d = ln(M0/m) each lepton needs, for a wall scale from 0.1 TeV to the Planck mass")
walls = [("0.1 TeV (LEP excited-lepton limit, typed)", 1.0e5), ("0.7 TeV (point-size limit 2.8e-19 m: hbar c / R)", 0.7e6),
         ("1 TeV (LHC vector-like leptons ~1 TeV, typed)", 1.0e6), ("10 TeV", 1.0e7), ("100 TeV", 1.0e8),
         ("1e16 GeV (GUT)", 1.0e22), ("Planck mass (E70/E71)", MPL_MEV)]
R(f"  {'wall scale M0':50s} {'e':>7s} {'mu':>7s} {'tau':>7s}   spread e-tau   hidden length d_e")
tab = []
for name, M in walls:
    xs = [math.log(M / MASS[n]) for n in ("electron", "muon", "tau")]
    d_m = xs[0] * HBARC_MEV_FM * 1e-15 / M
    tab.append((name, M, xs, d_m))
    R(f"  {name:50s} {xs[0]:7.2f} {xs[1]:7.2f} {xs[2]:7.2f}   {xs[0] - xs[2]:6.2f}       {d_m:.2e} m")
R("")
R("  The lepton ratios do not depend on M0: x_mu - x_e = -ln(206.768) = -5.332, x_tau - x_mu = -ln(16.817) = -2.822 (E269).")
R("  Only the overall number of e-folds does: 51.5 at the Planck mass, 14.4 at 1 TeV.  The wall scale M0 must itself be explained.")
R("  Heavy partners sit at M0 (the first continuum state, section A): M0 < ~0.1 to 1 TeV is excluded [typed], so e^-14 is the least.")
R.save()

# ---------------------------------------------------------------------------------------------------------------------
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
ax = axs[0]
ax.plot(ds_exact, vals, "o-", color=S1, label="square walls (exact)")
ax.plot([t[0] for t in tvals], [t[1] for t in tvals], "s--", color=S2, label="tanh walls (lattice)")
xs = np.linspace(0, 60, 50)
ax.plot(xs, -xs, color=INK_2, lw=1, label="ln m/M0 = -M0 d")
ax.set_xlabel("wall separation  M0 d")
ax.set_ylabel("ln (m / M0)")
ax.set_title("Mass of the pinned fermion = overlap, e^-M0 d")
ax.legend()
ax = axs[1]
names = [t[0].split(" (")[0] for t in tab]
xx = np.arange(len(tab))
for k, (n, c) in enumerate(zip(("electron", "muon", "tau"), (S1, S2, S3))):
    ax.bar(xx + (k - 1) * 0.27, [t[2][k] for t in tab], 0.27, color=c, label=n)
ax.set_xticks(xx)
ax.set_xticklabels(names, rotation=30, ha="right", fontsize=8)
ax.set_ylabel("e-folds M0 d = ln(M0 / m)")
ax.set_title("E-folds needed for each wall scale")
ax.legend()
save_fig(fig, NAME, "overview")
