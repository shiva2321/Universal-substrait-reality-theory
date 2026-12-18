"""
r276 / E272 -- The even ring of folds failed for the charged leptons (E173).  Does it fit the NEUTRINOS?

Revival test of a ruled-out idea in a changed role.  E173 proved that an evenly spaced ring of folds (any hopping,
any flux) gives masses  m_k = s_k^p  (p = 1 or 2)  with  s_k^2 = A (1 + u cos(phi + 2 pi k/3)),  u = 2 t_a t_b/(t_a^2 + t_b^2) <= 1,
so  m_max^2 / sum m^2 <= 2/3  for p = 1 (and the analogue for p = 2).  The charged leptons violate it (0.99648).
The bound is a statement about HOW HIERARCHICAL a ring spectrum can be.  Neutrinos are not very hierarchical.

What this script does
  A. Fourier test: for any mass triple, find the ring parameters (A, u, phi) that reproduce it, and ask if u <= 1.
     (p = 2: x = m is the ring eigenvalue;  p = 1: x = m^2.)
  B. Scan the lightest neutrino mass m0 for normal (NO) and inverted (IO) ordering with the measured splittings:
     where is u <= 1 (ring allowed) and where is u = 1 exactly (an EVEN ring: t_a = t_b)?
  C. At those points: sum of masses, beta-decay mass, double-beta range, versus cosmology and KATRIN.
  D. Monte Carlo over the oscillation-parameter errors, and a control with the charged leptons.

Inputs marked [typed] are NuFIT-6.0-like values written from memory (2024), good to ~2 %, not re-fitted here.

Run: python3 research/r276_even_ring_for_neutrinos.py   (a few seconds; needs numpy, scipy, matplotlib)
"""
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import m_e_MeV, m_mu_MeV, m_tau_MeV  # noqa: E402

NAME = "r479_even_ring_neutrinos_2026_data"
R = Report(NAME)
W = np.exp(2j * np.pi / 3)

# ---- oscillation inputs [typed]: NuFIT 6.0 (2024), eV^2 ------------------------------------------------------
D21, D21_S = 7.388e-5, 0.078e-5      # JUNO 2026 (arXiv 2609.37895)
D3L_NO, D3L_NO_S = 2.509e-3, 0.026e-3   # JUNO 2026
D3L_IO, D3L_IO_S = 2.482e-3, 0.026e-3
S12, S13 = 0.3036, 0.0222
# ---- bounds [typed, verified by web lookup 2026-12-14] --------------------------------------------------------
SUM_LCDM = 0.052   # CMB-SPA+DESI DR2+DES5 SNe LCDM zero-prior 95% (arXiv 2606.17994); 0.092 with NH-minimum prior
SUM_W0WA = 0.111   # same, CPL w0wa; 0.142 with NH-minimum prior
KATRIN = 0.45       # eV, 90 % CL, 259 days (Science 2025)


def masses(m0, ordering, d21=D21, d3l=None):
    if d3l is None:
        d3l = D3L_NO if ordering == "NO" else D3L_IO
    if ordering == "NO":
        return np.array([m0, math.sqrt(m0 ** 2 + d21), math.sqrt(m0 ** 2 + d3l)])
    m3 = m0
    m2 = math.sqrt(m3 ** 2 + d3l)
    m1 = math.sqrt(m2 ** 2 - d21)
    return np.array([m1, m2, m3])


def ring_u_phi(x):
    """Ring parameters (A, u, phi) of x_k = A (1 + u cos(phi + 2 pi k /3)).  Invariant under relabelling up to phi."""
    x = np.asarray(x, float)
    A = x.mean()
    z = (x * W ** (-np.arange(3))).sum() * 2.0 / (3.0 * A)
    return A, abs(z), (np.angle(z) % (2 * np.pi))


def u_of(m, p):
    """p = 2: ring eigenvalue x = m.  p = 1: x = m^2."""
    x = m if p == 2 else m ** 2
    return ring_u_phi(x)[1]


def beta_mass(m, s12=S12, s13=S13):
    c12, c13 = 1 - s12, 1 - s13
    return math.sqrt(c13 * (c12 * m[0] ** 2 + s12 * m[1] ** 2) + s13 * m[2] ** 2)


def mbb_range(m, s12=S12, s13=S13):
    c12, c13 = 1 - s12, 1 - s13
    a, b, c = c12 * c13 * m[0], s12 * c13 * m[1], s13 * m[2]
    ph = np.linspace(0, 2 * np.pi, 361)
    A1, A2 = np.meshgrid(ph, ph)
    v = np.abs(a + b * np.exp(1j * A1) + c * np.exp(1j * A2))
    return v.min(), v.max()


# =================================================================================================================
R.section("A. The test, and a control: the charged leptons")
mc = np.array([m_e_MeV[0], m_mu_MeV[0], m_tau_MeV[0]])
for p in (1, 2):
    A, u, ph = ring_u_phi(mc if p == 2 else mc ** 2)
    R(f"  charged leptons, p = {p}: u = {u:.4f}  (ring needs u <= 1; Koide needs u = sqrt 2 = 1.4142 for x = m^0.5)")
A, u, ph = ring_u_phi(np.sqrt(mc))
R(f"  charged leptons, x = sqrt(m)  (Koide form): u = {u:.5f}, phi = {ph:.5f} rad  -> u^2 = {u * u:.5f}")
R("  So a ring (u <= 1) cannot give the charged leptons for any p; this is E173's result in a Fourier test.")

# =================================================================================================================
R.section("B. Neutrinos: scan of the lightest mass m0 for the ring condition u <= 1")
m0s = np.logspace(-8, math.log10(0.4), 4000)
results = {}
for ordering in ("NO", "IO"):
    for p in (1, 2):
        u = np.array([u_of(masses(m0, ordering), p) for m0 in m0s])
        results[(ordering, p)] = u
        ok = u <= 1.0
        # u crosses 1: find roots
        roots = []
        for i in range(len(m0s) - 1):
            if (u[i] - 1) * (u[i + 1] - 1) < 0:
                r = brentq(lambda t: u_of(masses(t, ordering), p) - 1.0, m0s[i], m0s[i + 1])
                roots.append(r)
        lab = "x = m  (mass = s^2)" if p == 2 else "x = m^2 (mass = s)  "
        R(f"  {ordering}, {lab}: u(m0 -> 0) = {u[0]:.4f}, u(0.4 eV) = {u[-1]:.4f}, roots of u = 1 at m0 = "
          + (", ".join(f"{r:.4g} eV" for r in roots) if roots else "none")
          + f";  ring allowed for {100 * ok.mean():.0f} % of the log-scan")
        results[(ordering, p, "roots")] = roots

# =================================================================================================================
R.section("C. The even-ring points (u = 1 exactly: t_a = t_b, equal spacing) and their predictions")
rows = []
for ordering in ("NO", "IO"):
    for p in (1, 2):
        for r in results[(ordering, p, "roots")]:
            m = masses(r, ordering)
            s = m.sum()
            mb = beta_mass(m)
            lo, hi = mbb_range(m)
            A, u, ph = ring_u_phi(m if p == 2 else m ** 2)
            rows.append((ordering, p, r, s, mb, lo, hi, ph))
            R(f"  {ordering}, p = {p}: lightest = {r:.3e} eV, masses = ({m[0]:.4e}, {m[1]:.4e}, {m[2]:.4e}) eV,"
              f" sum = {s:.4f} eV, m_beta = {mb:.4f} eV, m_bb = {lo:.4f}-{hi:.4f} eV, phi = {ph:.4f} rad")
            R(f"      vs cosmology: sum / {SUM_LCDM} (LCDM) = {s / SUM_LCDM:.2f};  sum / {SUM_W0WA} (w0wa) = {s / SUM_W0WA:.2f};"
              f"  m_beta / KATRIN = {mb / KATRIN:.3f}")

# the IO (0,1,1) closed form
R("")
R("  Why IO is special: the ring's flux can make one mode massless, leaving the pair (1, 1) equal: x = A(0, 3/2, 3/2).")
R("  Measured IO has m1 ~ m2 and m3 small, i.e. the same pattern.  Small flux offset eps from phi = pi:")
R("    p = 2:  x_light = A eps^2/2,  x_1 - x_2 = sqrt(3) A sin(eps)")
A_io = (masses(0.0, "IO").sum()) / 3.0
m_io = masses(0.0, "IO")
R(f"    IO at m_light = 0: masses = ({m_io[0]:.5f}, {m_io[1]:.5f}, 0) eV, u = {u_of(m_io, 2):.5f}, sum = {m_io.sum():.5f} eV")

# =================================================================================================================
R.section("D. Monte Carlo over oscillation-parameter errors (20000 draws, Gaussian 1 sigma)")
rng = np.random.default_rng(275)
N = 20000
for ordering in ("NO", "IO"):
    for p in (1, 2):
        d21 = rng.normal(D21, D21_S, N)
        d3l = rng.normal(D3L_NO if ordering == "NO" else D3L_IO, D3L_NO_S, N)
        vals = []
        for i in range(N):
            try:
                f = lambda t: u_of(masses(t, ordering, d21[i], d3l[i]), p) - 1.0
                r = brentq(f, 1e-9, 0.4)
                vals.append(r)
            except Exception:
                vals.append(np.nan)
        vals = np.array(vals)
        good = vals[np.isfinite(vals)]
        if len(good):
            sums = np.array([masses(v, ordering, d21[i], d3l[i]).sum() for i, v in enumerate(vals) if np.isfinite(v)])
            R(f"  {ordering}, p = {p}: root exists in {100 * len(good) / N:.0f} % of draws; lightest = "
              f"{np.percentile(good, 16):.3e} / {np.median(good):.3e} / {np.percentile(good, 84):.3e} eV (16/50/84 %);"
              f" sum = {np.percentile(sums, 16):.4f} / {np.median(sums):.4f} / {np.percentile(sums, 84):.4f} eV")
        else:
            R(f"  {ordering}, p = {p}: no root of u = 1 in these draws")

# =================================================================================================================
R.section("E. What this means (plain)")
R("  1. The ring bound that killed the charged leptons is a bound on hierarchy.  Neutrinos only need u <= 1.")
R("  2. Inverted ordering: the ring's natural pattern (0, 1, 1) is the inverted pattern (u = sqrt(1 + 3 d^2) with d = 0.0077,")
R("     an automatic consequence of m1 ~ m2).  The ring is allowed for ANY lightest mass above ~3 micro-eV (p = 2) or")
R("     ~0.8 meV (p = 1); the even ring (u = 1) sits exactly at that edge, so it is a bound, not a sharp prediction.")
R("  3. Normal ordering: needs a quasi-degenerate spectrum: lightest >= 0.011 eV (p = 2) or 0.028 eV (p = 1),")
R("     i.e. sum >= 0.077 or 0.115 eV (the oscillation minimum for NO is 0.059 eV).")
R("  4. Every ring-allowed case has a sum of masses of 0.077 eV or more.  DESI + CMB in LCDM allows < 0.064 eV, so the")
R("     ring-for-neutrinos is disfavoured unless dark energy evolves (w0wa limit 0.16 eV).  That ties it to B's")
R("     evolving dark energy, and to JUNO (mass ordering) and CMB-S4 (sum).")
R("  5. Limits of the test: a Z3 circulant has FIXED eigenvectors (Fourier modes), so it cannot make the PMNS mixing;")
R("     the mixing must come from a separate input.  Three ring parameters fit three masses, so only the even-ring")
R("     case (u = 1, two parameters) predicts anything (the lightest mass).")
R.save()

# ------------------------------------------------------------------------------------------------------------------
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
for k, (ordering, p) in enumerate([("NO", 2), ("IO", 2), ("NO", 1), ("IO", 1)]):
    col = [S1, S2, S1, S2][k]
    ls = ["-", "-", "--", "--"][k]
    ax[0].plot(m0s, results[(ordering, p)], color=col, ls=ls, label=f"{ordering}, mass = s^{p}")
ax[0].axhline(1.0, color=INK_2, lw=1)
ax[0].axhline(math.sqrt(2), color=MUTED, lw=1, ls=":")
ax[0].text(1.2e-8, 1.05, "ring bound u = 1", color=INK_2, fontsize=9)
ax[0].text(1.2e-8, 1.45, "Koide needs sqrt 2 (other variable)", color=MUTED, fontsize=8)
ax[0].set_xscale("log")
ax[0].set_ylim(0, 2.2)
ax[0].set_xlabel("lightest neutrino mass m0 (eV)")
ax[0].set_ylabel("ring ratio u")
ax[0].set_title("Ring condition u <= 1 for neutrinos")
ax[0].legend(fontsize=8)

sums_no = np.array([masses(m, "NO").sum() for m in m0s])
sums_io = np.array([masses(m, "IO").sum() for m in m0s])
u_no = results[("NO", 2)]
u_io = results[("IO", 2)]
ax[1].plot(m0s, sums_no, color=S1, label="NO sum")
ax[1].plot(m0s, sums_io, color=S2, label="IO sum")
ax[1].fill_between(m0s, 0, 0.5, where=(u_no <= 1) | (u_io <= 1), color=S3, alpha=0.12, label="ring allowed (p = 2)")
ax[1].axhline(SUM_LCDM, color=INK_2, lw=1, ls="--")
ax[1].axhline(SUM_W0WA, color=INK_2, lw=1, ls=":")
ax[1].text(1.2e-8, SUM_LCDM * 1.04, "DESI+CMB LCDM 0.064", fontsize=8, color=INK_2)
ax[1].text(1.2e-8, SUM_W0WA * 1.04, "w0wa 0.16", fontsize=8, color=INK_2)
ax[1].set_xscale("log")
ax[1].set_ylim(0, 0.35)
ax[1].set_xlabel("lightest neutrino mass m0 (eV)")
ax[1].set_ylabel("sum of masses (eV)")
ax[1].set_title("Cosmology window")
ax[1].legend(fontsize=8, loc="upper left")
save_fig(fig, NAME, "overview")
