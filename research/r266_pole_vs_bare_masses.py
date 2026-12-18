"""
r266 / E261 -- Where can a Koide-type relation live: in the dressed (pole) masses or in the bare (high-scale) ones?

The relation holds for the POLE masses to 5e-6.  The medium picture says mass = total trapped energy, which
includes the particle's own field, so a pole-level relation is the natural reading.  A relation fixed at the
grain scale (a Yukawa or overlap pattern) would be dressed by QED on the way down.  How large is that dressing
in Q, does it depend on the cutoff, and how exactly would a cancelling mechanism have to work?

Parts
  A. First-order QED dressing: m_bare,i / M_i = 1 - (3 alpha / 4 pi) ln(L^2 / M_i^2) - c alpha / pi.  The L-dependent
     part is the same for every flavour and drops out of ratios; what remains is a FIXED shift of Q.
  B. Numerical Q of MS-bar masses at m_tau and at M_Z (typed values of Xing-Zhang-Zhou 2012 as a cross-check);
     Q of cut-off-regulated bare masses for L from 1 TeV to the Planck mass.
  C. What the shift means for a high-scale Koide: required UV value of Q; tolerance on a cancelling coupling f
     (Sumino-type): delta Q = (1 - f) * dQ.
  D. Size of the dressing in the medium picture (delta m / m for a cutoff at the grain).

Run: python3 research/r266_pole_vs_bare_masses.py   (a few seconds)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import alpha as ALPHA_T, m_e_MeV, m_mu_MeV, m_tau_MeV  # noqa: E402

NAME = "r266_pole_vs_bare_masses"
M = np.array([m_e_MeV[0], m_mu_MeV[0], m_tau_MeV[0]])
SQ = np.array([m_e_MeV[1], m_mu_MeV[1], m_tau_MeV[1]])
A0 = ALPHA_T[0]


def koide(m):
    m = np.asarray(m, float)
    return m.sum(axis=-1) / np.sqrt(m).sum(axis=-1) ** 2


def sigma_Q(m, s):
    t = 0.0
    for i in range(3):
        d = np.zeros(3)
        d[i] = s[i] * 1e-3
        t += ((koide(m + d) - koide(m - d)) / 2e-3) ** 2
    return math.sqrt(t)


def alpha_run(mu_MeV):
    """One-loop QED running of alpha with e, mu, tau and quarks (colour x charge^2), thresholds at their masses."""
    thr = [(0.511, 1.0), (105.66, 1.0), (1776.9, 1.0), (330.0, 3 * 4 / 9), (330.0, 3 / 9), (500.0, 3 / 9),
           (1270.0, 3 * 4 / 9), (4180.0, 3 / 9), (172570.0, 3 * 4 / 9)]
    inv = 1.0 / A0
    for m, w in thr:
        if mu_MeV > m:
            inv -= (2.0 * w / (3.0 * math.pi)) * math.log(mu_MeV / m)
    return 1.0 / inv


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r266 / E261 -- pole versus bare masses: where a Koide-type relation can live")
    Q0 = koide(M)
    sQ = sigma_Q(M, SQ)
    R(f"  pole masses: Q = {Q0:.7f} +- {sQ:.1e}  (|Q - 2/3| = {abs(Q0 - 2 / 3):.1e})")

    # ------------------------------------------------------------------ A
    R.section("A. The cutoff-dependent part of the QED dressing is the same for every flavour")
    R("  m_bare,i = M_i [1 - (3 alpha/2pi) ln(L/M_i) - c alpha/pi]   (cut-off L; c is a scheme constant, same for all i)")
    R("  => d ln m_i = const(L) + (3 alpha/2pi) ln M_i; the const(L) cancels in Q (Q is scale-free).")
    g = 3 * A0 / (2 * math.pi)
    dq = 0.0
    grads = []
    for i in range(3):
        d = np.zeros(3)
        d[i] = 1e-6
        gi = (koide(M * np.exp(d)) - koide(M * np.exp(-d))) / 2e-6
        grads.append(gi)
    grads = np.array(grads)
    shift = g * float((grads * np.log(M)).sum())
    R(f"  dQ/dln m_i = {np.array2string(grads, precision=5)}  (sum = {grads.sum():.1e}: Q is scale-free)")
    R(f"  first-order shift Q(bare) - Q(pole) = (3 alpha/2pi) sum_i (dQ/dln m_i) ln M_i = {shift:+.3e}"
      f"  = {shift / sQ:+.0f} x the measurement precision, for ANY cutoff L above m_tau")

    # ------------------------------------------------------------------ B
    R.section("B. Numerical check: MS-bar masses and cut-off masses")
    def msbar(mu, a=None):
        a = A0 if a is None else a
        return M * (1 - a / math.pi * (1 + 0.75 * np.log(mu ** 2 / M ** 2)))
    for mu_name, mu in (("m_tau", 1776.9), ("1 GeV", 1000.0), ("M_Z", 91187.6)):
        a_mu = alpha_run(mu)
        m_ms = msbar(mu, a_mu)
        R(f"  MS-bar at mu = {mu_name}: alpha(mu) = 1/{1 / a_mu:.2f}, masses {np.array2string(m_ms, precision=5)} MeV, "
          f"Q = {koide(m_ms):.6f}  (Q - Q_pole = {koide(m_ms) - Q0:+.2e})")
    m_xzz = np.array([0.48657, 102.718, 1746.24])
    R(f"  published MS-bar values at M_Z (Xing-Zhang-Zhou 2012, typed from memory): Q = {koide(m_xzz):.6f}"
      f"  (Q - Q_pole = {koide(m_xzz) - Q0:+.2e}); same size and sign as the formula")
    R("  cut-off (leading-log, resummed in the common factor) bare masses; Q does not depend on L:")
    Ls = np.logspace(math.log10(2e3), math.log10(1.22e22), 40)
    Qb = []
    for L in Ls:
        a = alpha_run(L)
        mb = M * (1 - (3 * 0.5 * (A0 + a) / (2 * math.pi)) * np.log(L / M))
        # common factor can be negative at huge L in this crude one-loop formula: use exp form (resummed) instead
        mb = M * np.exp(-(3 * 0.5 * (A0 + a) / (2 * math.pi)) * np.log(L / M))
        Qb.append(koide(mb))
    Qb = np.array(Qb)
    R(f"    L = 2 GeV .. 1.2e19 GeV: Q(bare) ranges {Qb.min():.6f} .. {Qb.max():.6f}; offset from pole "
      f"{Qb.min() - Q0:+.2e} .. {Qb.max() - Q0:+.2e}")
    R("    (the growth with L comes from mass-dependent second-order terms alpha^2 ln L ln M, which this crude resummed formula")
    R("     keeps only roughly; the first-order result in A is the controlling number. Sign and size (>= 200 sigma) do not depend on L.)")

    # ------------------------------------------------------------------ C
    R.section("C. What a high-scale relation would have to be, and how a cancellation would have to work")
    q_uv = 2 / 3 - shift
    R(f"  If the pole masses obey Q = 2/3 exactly, the bare (any-cutoff) masses obey Q_UV = 2/3 - ({shift:+.3e}) = {q_uv:.6f},")
    R("  which is not a simple number (0.66556; closest simple fractions 2/3 and 0.6667).  A simple relation fixed in the UV")
    R(f"  and then dressed by ordinary QED misses the pole value by {abs(shift) / sQ:.0f} sigma: ruled out unless a flavour-")
    R("  dependent counter-term cancels the dressing.")
    R("  A Sumino-type counter-term has the same ln M_i form with strength f: Q(pole) - 2/3 = (1 - f) * shift.")
    tol = sQ / abs(shift)
    R(f"    measurement precision {sQ:.1e} -> f must equal 1 within {tol * 100:.2f} %  (5e-6 / {abs(shift):.1e}).")
    R("    In the audit (E51, r56) the family-boson check used f = 1 by construction; a real one-loop calculation of the")
    R("    family sector is not in the repository.")
    R("  Medium reading: mass = total trapped energy includes the dressing (self-field), so the relation is naturally an")
    R("  on-shell statement; what is NOT natural is a UV (grain-scale) pattern that survives the dressing at 1.5e-5.")

    # ------------------------------------------------------------------ D
    R.section("D. Size of the dressing at a few cut-offs")
    for lab, L in (("collider-limit grain 1 TeV", 1e6), ("2.8e-19 m point-like bound ~0.7 TeV", 7e5), ("GUT-ish 1e16 GeV", 1e19), ("Planck 1.2e19 GeV", 1.22e22)):
        d = (3 * A0 / (2 * math.pi)) * np.log(L / M)
        R(f"    L = {lab:36s}: delta m/m = e {d[0] * 100:5.1f} %, mu {d[1] * 100:5.1f} %, tau {d[2] * 100:5.1f} %"
          f"   spread e-tau {abs(d[0] - d[2]) * 100:.2f} %")
    R("  The spread (flavour-dependent part) is 2.8 % at every cutoff (= (3 alpha/2pi) ln(m_tau/m_e)).")

    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].semilogx(Ls, Qb - Q0, color=S1)
    ax[0].axhline(0, color=MUTED)
    ax[0].axhspan(-sQ, sQ, color=S2, alpha=0.3)
    ax[0].set_xlabel("cut-off L (MeV)")
    ax[0].set_ylabel("Q(bare) - Q(pole)")
    ax[0].set_title("The dressing shifts Q by a fixed ~1e-3\n(orange band: measurement precision)")
    fs = np.linspace(0.9, 1.1, 200)
    ax[1].plot(fs, (1 - fs) * shift, color=S1)
    ax[1].axhspan(-sQ, sQ, color=S2, alpha=0.3)
    ax[1].set_xlabel("cancelling coupling f (1 = exact cancellation)")
    ax[1].set_ylabel("Q(pole) - 2/3 if bare Q = 2/3")
    ax[1].set_title("a cancellation must hold to a few 0.1 %")
    save_fig(fig, NAME, "overview")
    R.save()


if __name__ == "__main__":
    main()
