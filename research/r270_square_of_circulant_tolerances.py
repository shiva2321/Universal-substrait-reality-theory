"""
r270 / E265 -- "Mass = (Z3-symmetric circulant)^2": how exact must the symmetry be, and what does the structure ask of a profile?

Why this structure.  E260 showed Koide is "sqrt(m_k) = a (1 + u cos(delta + 2 pi k/3)) with u = sqrt 2".  Two natural origins of
"mass = square of an amplitude":
   (i) a universal (left-right symmetric) seesaw, m = m_D m_D^dagger / M_F with ONE heavy partner mass M_F and m_D a circulant;
   (ii) mass proportional to the height^2 of a profile (a Higgs-like or overlap profile) evaluated at three symmetric sites
        of a hidden ring.
Tested here.

  A. Tolerances.  Starting from the exact structure (u = sqrt 2), break the Z3 / LR / universality symmetries by relative
     amounts xi and measure Q.  What xi keeps Q within the measured precision 5.1e-6?
  B. Profile dictionary.  Wrapped Gaussian, ring Green's function and top-hat profiles: what width gives u = sqrt 2,
     and is any special number produced?  (Aliasing: harmonics n and n+3 are indistinguishable at three sites.)
  C. Scales for the seesaw reading.

Run: python3 research/r270_square_of_circulant_tolerances.py   (about 20 s)
"""
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r270_square_of_circulant_tolerances"
SIGMA_Q = 5.1e-6
DELTA = 2 / 9
U = math.sqrt(2)


def Qm(m):
    m = np.asarray(m, float)
    return m.sum(axis=-1) / np.sqrt(m).sum(axis=-1) ** 2


def circ(c0, c1, c2):
    """c0 + c1 S + c2 S^2 with S the cyclic shift."""
    S = np.roll(np.eye(3), 1, axis=0)
    return c0 * np.eye(3) + c1 * S + c2 * S @ S


def koide_A():
    """Hermitian circulant with eigenvalues 1 + sqrt2 cos(delta + 2 pi k/3)."""
    z = np.exp(1j * DELTA)
    return circ(1.0, (U / 2) * z, (U / 2) * np.conj(z))


def sing(Mx):
    return np.sort(np.linalg.svd(Mx, compute_uv=False))


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r270 / E265 -- tolerances of 'mass = (Z3 circulant)^2' and the profile dictionary")
    rng = np.random.default_rng(270)
    A = koide_A()
    ev = np.linalg.eigvalsh(A)
    m0 = ev ** 2
    R(f"  exact structure: eigenvalues of A = {np.array2string(np.sort(ev), precision=5)}; masses = squares {np.array2string(np.sort(m0), precision=5)};"
      f"  Q = {Qm(m0):.10f}")

    # ------------------------------------------------------------------ A
    R.section("A. How exact must the symmetric structure be?  Q after breaking it by a relative amount xi")
    xis = np.logspace(-6, -1, 11)
    nrep = 4000
    out = {}
    # (1) heavy-partner mass splitting: m_k = lam_k^2 / (1 + eps_k)
    lam = np.linalg.eigvalsh(A)
    res = []
    for xi in xis:
        eps = rng.normal(0, xi, size=(nrep, 3))
        mm = (lam ** 2)[None, :] / (1 + eps)
        res.append(np.sqrt(np.mean((Qm(mm) - Qm(m0)) ** 2)))
    out["heavy-partner masses not equal (M_F splitting)"] = np.array(res)
    # (2) hop asymmetry: eigenvalue of T = 1 + c e^{i x} + c(1+eta) e^{-i x}; mass = |.|^2
    res = []
    xk = DELTA + 2 * np.pi * np.arange(3) / 3
    for xi in xis:
        mu = 1 + (U / 2) * np.exp(1j * xk) + (U / 2) * (1 + xi) * np.exp(-1j * xk)
        res.append(abs(Qm(np.abs(mu) ** 2) - Qm(m0)))
    out["hop asymmetry |c(+)| != |c(-)| (non-Hermitian circulant)"] = np.array(res)
    # (3) left-right mismatch: m = A (A + xi E)^dagger, E random complex with ||E||_F = ||A||_F
    res = []
    for xi in xis:
        dq = []
        for _ in range(400):
            E = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
            E *= np.linalg.norm(A) / np.linalg.norm(E)
            dq.append(Qm(sing(A @ (A + xi * E).conj().T)) - Qm(m0))
        res.append(np.sqrt(np.mean(np.array(dq) ** 2)))
    out["left-right mismatch (random breaking of m_R = m_L^dagger)"] = np.array(res)
    # (4) Z3-breaking in the circulant itself: A + xi E random
    res = []
    for xi in xis:
        dq = []
        for _ in range(400):
            E = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
            E = (E + E.conj().T) / 2
            E *= np.linalg.norm(A) / np.linalg.norm(E)
            dq.append(Qm(sing((A + xi * E) @ (A + xi * E).conj().T)) - Qm(m0))
        res.append(np.sqrt(np.mean(np.array(dq) ** 2)))
    out["Z3 breaking inside the circulant (random Hermitian term)"] = np.array(res)
    R(f"  required: |Q - 2/3| below the measured precision {SIGMA_Q:.1e}.  rms |delta Q| at relative breaking xi:")
    hdr = "    xi:" + "".join(f"{x:10.1e}" for x in xis)
    R(hdr)
    tol = {}
    for k, v in out.items():
        R(f"    {k[:52]:52s}" + "".join(f"{x:10.1e}" for x in v))
        # tolerance by interpolation on log-log
        lx, lv = np.log(xis), np.log(np.maximum(v, 1e-30))
        t = np.exp(np.interp(math.log(SIGMA_Q), lv, lx))
        tol[k] = t
    R("  largest xi that keeps rms |delta Q| < 5.1e-6:")
    for k, t in tol.items():
        R(f"    {k:60s}: xi < {t:.1e}")
    R("  => partner masses must be degenerate to ~4e-5, and the circulant's symmetry exact to a few 1e-5 to 1e-4.  Exact discrete")
    R("     symmetries (an unbroken Z3 acting on the three sites, with M_F carried by one heavy mode) give that for free; any")
    R("     approximate or radiatively broken symmetry does not.")

    # ------------------------------------------------------------------ B
    R.section("B. Profile dictionary: what profile on the three sites gives u = sqrt 2?")
    nmax = 60
    n = np.arange(-nmax, nmax + 1)

    def u_of(h):
        h0 = h[n % 3 == 0].sum()
        h1 = h[n % 3 == 1].sum()
        return 2 * h1 / h0

    def gaus(w):
        return np.exp(-n.astype(float) ** 2 * w ** 2 / 2)

    def green(mu):
        return 1.0 / (n.astype(float) ** 2 + mu ** 2)

    from scipy.special import ive

    def vonmises(kappa):
        return ive(np.abs(n), kappa)     # Fourier coefficients of exp(kappa cos x), up to a common factor

    w0 = math.sqrt(math.log(2))
    wg = brentq(lambda w: u_of(gaus(w)) - U, 0.3, 3.0)
    mg = brentq(lambda mu: u_of(green(mu)) - U, 0.3, 20.0)
    kg = brentq(lambda k: u_of(vonmises(k)) - U, 0.05, 60.0)
    R(f"  wrapped Gaussian (heat-kernel) profile, standard deviation w on a circle of circumference 2 pi:")
    R(f"     without aliasing (only n = 0, +-1):  u = 2 exp(-w^2/2) = sqrt 2  ->  w^2 = ln 2, w = {w0:.4f} rad = {math.degrees(w0):.1f} deg")
    R(f"     with all aliased harmonics:           w = {wg:.4f} rad = {math.degrees(wg):.1f} deg  = {math.degrees(wg) / 120:.3f} of the site spacing; w^2 = {wg ** 2:.4f}")
    R(f"  ring Green's function (Yukawa, mass mu in units of 1/radius):  mu = {mg:.4f}, mu^2 = {mg ** 2:.4f}  (no aliasing: mu^2 = 1 + sqrt2 = {1 + math.sqrt(2):.4f})")
    R(f"  von Mises (circular Gaussian) profile exp(kappa cos x):  kappa = {kg:.4f}  (equivalent std {1 / math.sqrt(kg):.3f} rad = {math.degrees(1 / math.sqrt(kg)):.1f} deg)")
    R(f"  and the profile centre sits {math.degrees(DELTA):.2f} deg = {math.degrees(DELTA) / 120:.3f} of a spacing from the heaviest site (delta = 2/9 rad).")
    heights = 1 + U * np.cos(DELTA + 2 * np.pi * np.arange(3) / 3)
    R(f"  profile heights at the three sites (tau, e, mu; this sign of delta puts the electron at k = 1): {np.array2string(heights / heights[0], precision=4)}; masses ~ height^2.")
    R("  None of w^2 = ln 2, mu^2 = 1 + sqrt 2, kappa = %.2f" % kg + ", or the 12.7 deg displacement is a number the medium has been shown")
    R("  to supply.  The dictionary re-expresses u = sqrt 2 as one shape parameter of one profile; it adds no prediction.")

    # ------------------------------------------------------------------ C
    R.section("C. Scales if the square is a universal seesaw")
    v = 174.0
    mt = 1776.93e-3
    R(f"  m_tau = y_tau^2 v^2 / M_F with v = {v:.0f} GeV:   M_F = y^2 * {v ** 2 / mt / 1e3:.1f} TeV;  y = 1 -> {v ** 2 / mt / 1e3:.0f} TeV,  y = 0.1 -> {0.01 * v ** 2 / mt / 1e3:.2f} TeV.")
    R(f"  Direct searches for vector-like leptons exclude partners below roughly 1 TeV (typed from memory), so y_tau >~ {math.sqrt(1.0 / (v ** 2 / mt / 1e3)):.2f}")
    R("  would be needed; partners at 1-20 TeV are what this reading predicts (a prediction of the reading, not of the medium).")
    R("  In the ring picture of E70/E71 the natural heavy partner is the first excited (massive) mode of the same zero-mode")
    R("  profile, which has one mass M for all three sites by the Z3 symmetry: universality of M_F is then not extra tuning.")

    style(plt)
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    for (k, v_), c in zip(out.items(), (S1, S2, S3, MUTED)):
        ax.loglog(xis, np.maximum(v_, 1e-12), color=c, label=k[:42])
    ax.axhline(SIGMA_Q, color=INK_2, ls="--")
    ax.set_xlabel("relative symmetry breaking xi")
    ax.set_ylabel("rms |delta Q|")
    ax.set_title("how exact must the Z3 / LR / universality symmetries be?")
    ax.legend(fontsize=7)
    save_fig(fig, NAME, "tolerances")
    R.save()


if __name__ == "__main__":
    main()
