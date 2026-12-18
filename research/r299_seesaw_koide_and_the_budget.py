"""
r299 / E294 -- Does mass-by-coupling connect to the Z3 circulant / seesaw structure?  Exact seesaw vs Koide, and a budget.

E260/E265: Koide's relation is sqrt(m_k) = a(1 + u cos(delta + 2 pi k/3)) with u^2 = 2, i.e. the mass is the SQUARE of a Hermitian
Z3-circulant (a universal left-right seesaw  m = M_D M_F^-1 M_D^dagger, or a profile squared at three sites).  E265 used the
leading-order seesaw m = g^2 / M_F.  Here:

A. The exact seesaw  m = (sqrt(M_F^2 + 4 g^2) - M_F)/2  (heavy partner of common mass M_F, Hermitian circulant M_D with eigenvalues g_n).
   The correction is of relative size m/M_F, so exact Koide for the g's is not exact Koide for the light masses.  Refit the circulant
   to the measured masses for each M_F:  what u^2 and delta does the exact seesaw need, and what M_F does 'u^2 = 2 exactly at the g level' imply?
B. The Gram structure: if the L and R zero modes are mirror images and the condensate is positive, the mass matrix is A^T A, so the
   masses are the squares of the singular values of the profile matrix A (a square without a seesaw).  Checked on three sites.
C. How a random medium fares: the chance that three random family sites give a Z3 ring to the needed tolerance.
D. The budget: what each route costs (e-folds, cancellations, exact symmetries, inputs) and what it predicts.

[typed] masses (PDG 2024), sigma(m_tau) = 0.09 MeV, v = 174 GeV.  Run: python3 research/r299_seesaw_koide_and_the_budget.py  (about 10 s)
"""
import math
import os
import sys

import numpy as np
from scipy.optimize import fsolve

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r299_seesaw_koide_and_the_budget"
R = Report(NAME)
ME, MMU, MTAU = 0.51099895069, 105.6583755, 1776.93        # MeV
SIG_TAU = 0.09
SIG_MU = 2.4e-6 * 0 + 0.0000024                               # negligible (typed ~ 2.4e-6 MeV)
TH = 2 * np.pi * np.arange(3) / 3


def fit_circ(ms):
    """sqrt(m_k) = a (1 + u cos(delta + 2 pi k /3)) for masses in the order k = 0, 1, 2."""
    s = np.sqrt(ms)
    a = s.mean()
    c = s / a - 1
    ucd = 2 / 3 * np.sum(c * np.cos(TH))
    usd = -2 / 3 * np.sum(c * np.sin(TH))
    return a, math.hypot(ucd, usd), math.atan2(usd, ucd)


def light(g2, MF):
    return 2 * g2 / (np.sqrt(MF ** 2 + 4 * g2) + MF)          # = (sqrt(M_F^2 + 4 g^2) - M_F)/2 without cancellation


def exact_masses(A, u, d, MF):
    g = A * (1 + u * np.cos(d + TH))
    return light(g ** 2, MF)


ms = np.array([MTAU, MMU, ME])          # k = 0: tau, 1: mu, 2: e   (delta ~ -2/9 in this ordering; any cyclic order is equivalent)
a0, u0, d0 = fit_circ(ms)
R.section("A. The exact universal seesaw against Koide")
R(f"  measured masses give  u^2 = {u0 ** 2:.8f}  (Koide: 2; deficit {2 - u0 ** 2:.2e}),  delta = {d0:.5f} rad  (ordering tau, mu, e; -2/9 = {-2 / 9:.5f})")
# measurement error on u^2 from m_tau
du = (fit_circ(np.array([MTAU + 1e-3, MMU, ME]))[1] ** 2 - u0 ** 2) / 1e-3
R(f"  d(u^2)/d(m_tau) = {du:.3e} per MeV  ->  1 sigma (0.09 MeV) = {abs(du) * SIG_TAU:.2e} in u^2 (muon and electron errors are negligible)")
R(f"  so the data say u^2 = 2 - {2 - u0 ** 2:.1e} +- {abs(du) * SIG_TAU:.1e}: consistent with exactly 2 at {(2 - u0 ** 2) / (abs(du) * SIG_TAU):.1f} sigma")
R("")
R("  Exact seesaw  m_n = (sqrt(M_F^2 + 4 g_n^2) - M_F)/2,  g_n = A (1 + u cos(delta + 2 pi n/3)); refit (A, u, delta) to the measured masses:")
R(f"  {'M_F':>10s} {'u^2 needed':>14s} {'u^2 - 2':>12s} {'shift vs LO (u^2)':>18s} {'delta shift':>12s}")
res = []
for MF_TeV in (1, 3, 10, 17, 30, 77, 100, 300, 1000, 1e4):
    MF = MF_TeV * 1e6
    sol = fsolve(lambda x: exact_masses(x[0] * 1.0, x[1], x[2], MF) / ms - 1, [a0 * math.sqrt(MF), u0, d0], xtol=1e-13)
    res.append((MF_TeV, sol[1] ** 2, sol[2]))
    R(f"  {MF_TeV:8g} TeV {sol[1] ** 2:14.8f} {sol[1] ** 2 - 2:12.2e} {sol[1] ** 2 - u0 ** 2:18.3e} {sol[2] - d0:12.2e}")
coef = (res[1][1] - u0 ** 2) * 3 / 1.0                   # shift ~ coef / M_F[TeV]
shift1 = (res[0][1] - u0 ** 2)
R(f"  the shift is linear in 1/M_F:  u^2(M_F) = u^2_data + {shift1:.3e} x (1 TeV / M_F)   [relative size m_tau / M_F]")
MF_exact = shift1 / (2 - u0 ** 2)
R(f"  => 'u^2 = 2 exactly at the g level' needs M_F = {MF_exact:.0f} TeV (central).  With the 1-sigma room in m_tau:")
for k in (-1, 0, 1, 2):
    deficit = (2 - u0 ** 2) + k * abs(du) * SIG_TAU
    if deficit > 0:
        R(f"     m_tau shifted by {k:+d} sigma: needs M_F = {shift1 / deficit:.0f} TeV")
    else:
        R(f"     m_tau shifted by {k:+d} sigma: u^2 data already above 2; any M_F >= 0 would need a negative shift: not reachable")
R(f"  Lower bound at the +1 sigma edge of m_tau: M_F >~ {shift1 / ((2 - u0 ** 2) + abs(du) * SIG_TAU):.0f} TeV;  the E265 range 1 to 20 TeV (y = 0.24 to 1.1) is OUT unless u^2 differs from 2 by 1e-4 to 1e-3 at the g level.")
R(f"  M_F = y^2 x 17.0 TeV  ->  y_tau = {math.sqrt(MF_exact / 17.0):.2f} for M_F = {MF_exact:.0f} TeV (a large but not absurd Yukawa).")
# predicted m_tau from exact g-level Koide (u^2 = 2) for each M_F, with m_e, m_mu as inputs
R("")
R("  Prediction of m_tau from  u = sqrt 2 (exactly, at the g level) with m_e and m_mu as inputs:")
for MF_TeV in (10, 17, 30, 77, 300, 1e4):
    MF = MF_TeV * 1e6

    def eq(x):
        A, dd = x
        m = exact_masses(A, math.sqrt(2), dd, MF)
        return [m[2] / ME - 1, m[1] / MMU - 1]

    # unknown ordering: tau is m[0]
    sol = fsolve(eq, [a0 * math.sqrt(MF), d0], xtol=1e-14)
    mt = exact_masses(sol[0], math.sqrt(2), sol[1], MF)[0]
    R(f"    M_F = {MF_TeV:8g} TeV: m_tau = {mt:.4f} MeV  ({(mt - MTAU) / SIG_TAU:+.2f} sigma from PDG {MTAU} +- {SIG_TAU})")

# ---------------------------------------------------------------------------------------------------------------------
R.section("B. The Gram structure: mirror L and R zero modes + a positive condensate = mass is a profile squared (no seesaw needed)")
rng = np.random.default_rng(300)
w = 0.8                                      # a wrapped-Gaussian width in site-spacing units (any value shows the identity)
sites = np.arange(3)
prof = lambda y0, yk: np.exp(-0.5 * ((yk - y0 + 1.5) % 3 - 1.5) ** 2 / (w ** 2))     # wrapped Gaussian on a ring of 3 site spacings
F = np.array([[prof(i, k) for i in sites] for k in sites])           # F[k, i] = profile of family i at condensate peak k
Mg = F.T @ F                                                         # mass matrix  M_ij = sum_k h_k psi_i(y_k) psi_j(y_k), h_k = 1
sv = np.linalg.svd(F, compute_uv=False)
ev = np.linalg.eigvalsh(Mg)
R(f"  profile matrix singular values {np.round(sv, 5)};  mass-matrix eigenvalues {np.round(ev, 5)}  (= squares: max |ev - sv^2| = {np.max(np.abs(np.sort(ev) - np.sort(sv) ** 2)):.1e})")
R("  So 'mass = square of a circulant eigenvalue' comes for free when (i) the right-handed zero modes mirror the left-handed ones and (ii) the condensate")
R("  that couples them is positive and sits at three symmetric points: the squares need NO heavy partner.  What it still needs is the symmetric points (Z3).")
R("  With reflection symmetry the circulant is real-symmetric: eigenvalues g_0, g_1 = g_2 (a degenerate pair).  A third distinct mass needs a")
R("  phase (flux) that breaks reflection, E172-E174 / E265: delta ~ 2/9 rad = 12.7 degrees of a 120-degree spacing, which nothing here supplies.")

# ---------------------------------------------------------------------------------------------------------------------
R.section("C. What a random medium does to a Z3 ring")
tol = 1.1e-5            # E265: Z3 breaking inside the circulant that keeps dQ < 5.1e-6
R(f"  E265: Z3 symmetry must hold to {tol:.1e}.  Three family sites at random places on a ring: two independent spacings must each be 120 degrees to {tol:.1e}")
R(f"  of the circumference: probability ~ (2 x {tol:.1e})^2 = {(2 * tol) ** 2:.1e} per medium.  A random medium (E291) cannot supply the ring;")
R("  an exactly symmetric compact hidden direction (an orbifold or a regular lattice in the hidden direction) can, by construction.  Then the ring is a")
R("  property of the hidden space, and the Z3 symmetry has to be an exact discrete symmetry of the whole medium (it is also the label, E71 / E221).")

# ---------------------------------------------------------------------------------------------------------------------
R.section("D. The budget: three routes to the lepton masses, what each costs and what each predicts")
xe = math.log(1e6 / ME)
R("  Route 1  overlap of walls (E290-E293): m_i = c M0 exp(-x_i).")
R(f"     e-folds x_e = {xe:.1f} (M0 = 1 TeV) .. 51.5 (Planck); three exponents = scale + 2 ratios = 3 INPUTS (E269: no pattern); no exponential-free explanation of ratios.")
R("     extra costs: hidden size rigid to 3e-12 (E293); chirally protected layers 40-150 grains (E292); pockets rarer than 1e-23 (E292).")
R("     predicts: heavy partners at M0 >= ~1 TeV; nothing numerical.")
R("  Route 2  Z3 circulant seesaw (E260, E265, this entry): m = g^2/M_F (exact: sqrt-form).")
R(f"     no exponentials: lightness of the electron is a {math.sqrt(ME / MTAU) * 100:.1f} % cancellation inside the circulant (sqrt(m_e/m_tau) = {math.sqrt(ME / MTAU):.4f}) and v^2/M_F.")
R("     costs: u^2 = 2 (~16 bits), delta ~ 2/9 (~8 bits), Z3 exact to 1e-5, mirror L/R to 3e-5, common M_F to 4e-5 (E265).")
R(f"     predicts: partners with one common mass M_F >~ 24 TeV (central {MF_exact:.0f} TeV, y = {math.sqrt(MF_exact / 17):.1f}) IF the g-level circulant is exactly Koide; with M_F = 10 / 17 / 30 TeV the same assumption puts m_tau 2.9 / 1.5 / 0.7 sigma low.")
R("  Route 3  plain Yukawas: m_i = y_i v.  y_e = 2.9e-6, y_mu = 6.1e-4, y_tau = 1.0e-2: three inputs, no cost, no prediction, technically natural (chiral symmetry).")
R("  Common to all: the three masses are not predicted; Koide's u^2 = 2 is reachable only in Route 2 and only as an input.  Route 1's special feature is that it")
R("  is the only one that explains why a mass can be 1e-23 of the wall scale without a small coupling (a geometric number M0 d), but it costs the most rigidity.")
R.save()

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, ax = plt.subplots(figsize=(7.5, 4.2))
xs = np.array([r[0] for r in res])
ax.plot(xs, [r[1] - 2 for r in res], "o-", color=S1, label="u^2 - 2 needed by the exact seesaw")
ax.axhline(u0 ** 2 - 2, color=INK_2, lw=1, ls="--")
ax.text(1.2, u0 ** 2 - 2 + 3e-5, "data (LO seesaw): -1.3e-5", fontsize=8, color=INK_2)
ax.fill_between([0.8, 2e4], u0 ** 2 - 2 - abs(du) * SIG_TAU, u0 ** 2 - 2 + abs(du) * SIG_TAU, color=MUTED, alpha=0.3, label="1 sigma (m_tau)")
ax.axhline(0, color=S2, lw=1)
ax.set_xscale("log")
ax.set_yscale("symlog", linthresh=1e-5)
ax.set_xlabel("heavy partner mass M_F (TeV)")
ax.set_ylabel("u^2 - 2")
ax.set_title("Exact seesaw: u^2 = 2 at the g level needs M_F >~ 24 TeV")
ax.legend(fontsize=8)
save_fig(fig, NAME, "overview")
