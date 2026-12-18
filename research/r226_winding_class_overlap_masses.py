"""
r226 / E221 -- Knots as LABELS: do winding classes of a protected fold fix the lepton masses?

Idea tested (the E70/E71 route, now with the winding class doing the work):
  A spin-1/2 zero mode is pinned to a pair of folds (domain walls) of the medium. Its mass is the overlap
  m = M_P * exp(-x), x = M * d (Jackiw-Rebbi; E70 measured m = M exp(-1.01 M d)).
  Put the folds on a hidden rectangular 2-torus with sides a, b. A fold wound (p,q) times around the two cycles
  (gcd(p,q) = 1) is a closed line of length |v|, v = (p a, q b); a wall and its anti-wall sit at the largest
  possible separation, d = Area / (2 |v|) = a b / (2 sqrt(p^2 a^2 + q^2 b^2))   (E71: wound folds space themselves
  evenly). So the topological class (p,q) fixes the exponent through the geometry.
  With u = M a, w = M b:   1/(4 x^2) = p^2 / w^2 * (1/ ... )  -> y_i = p_i^2 A + q_i^2 B,  y = 1/(4 x^2), A = 1/w^2, B = 1/u^2.
  y is LINEAR in (p^2, q^2). So 3 masses with 2 geometry numbers (A,B) give ONE prediction (the third mass), for
  each choice of integer classes.

Inputs: the overall scale M_P (Planck mass), 2 geometry numbers (A,B) fitted to m_e and m_mu. Output: m_tau.
Integers (p,q) for the three generations are CHOICES. How many choices exist and how often does a random mass
triple get an equally good hit? That is the look-elsewhere test (null model: E175).

Run: python3 research/r226_winding_class_overlap_masses.py   (about 1 min)
"""
import os
import sys
from math import gcd

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import m_e_MeV, m_mu_MeV, m_tau_MeV, planck_mass, c, eV  # noqa: E402

NAME = "r226_winding_class_overlap_masses"
MeV_per_kg = c ** 2 / (1e6 * eV)
MP_MEV = planck_mass()[0] * MeV_per_kg
LEP = np.array([m_e_MeV[0], m_mu_MeV[0], m_tau_MeV[0]])
SIG_LNMTAU = m_tau_MeV[1] / m_tau_MeV[0]          # relative error on m_tau (the only imprecise one)


def classes(N):
    return [(p, q) for p in range(0, N + 1) for q in range(0, N + 1) if gcd(p, q) == 1 and (p, q) != (0, 0)]


def best_miss(xs, N, want_list=False):
    """xs: array (T,3) of exponents x_e,x_mu,x_tau. For every ordered triple of DISTINCT classes (c_e,c_mu,c_tau)
    solve y_i = p_i^2 A + q_i^2 B for (A,B) from e and mu (needs A,B>0), predict x_tau. Return per target the
    smallest |x_tau_pred - x_tau| and the number of triples with that miss below 1e-2, 1e-3, 1e-4."""
    C = np.array(classes(N), float)
    n = len(C)
    P2, Q2 = C[:, 0] ** 2, C[:, 1] ** 2
    ii, jj = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    ii, jj = ii.ravel(), jj.ravel()
    det = P2[ii] * Q2[jj] - Q2[ii] * P2[jj]
    ok = (ii != jj) & (np.abs(det) > 1e-9)
    ii, jj, det = ii[ok], jj[ok], det[ok]
    T = xs.shape[0]
    y = 1.0 / (4 * xs ** 2)
    best = np.full(T, np.inf)
    cnt = np.zeros((T, 3), int)
    detail = None
    for t in range(T):
        A = (y[t, 0] * Q2[jj] - Q2[ii] * y[t, 1]) / det
        B = (P2[ii] * y[t, 1] - y[t, 0] * P2[jj]) / det
        good = (A > 0) & (B > 0)
        if not good.any():
            continue
        Ag, Bg, ig, jg = A[good], B[good], ii[good], jj[good]
        y3 = P2[None, :] * Ag[:, None] + Q2[None, :] * Bg[:, None]          # (pairs, k)
        x3 = 1.0 / (2 * np.sqrt(y3))
        miss = np.abs(x3 - xs[t, 2])
        kk = np.arange(n)[None, :]
        miss[(kk == ig[:, None]) | (kk == jg[:, None])] = np.inf
        best[t] = miss.min()
        for s, tol in enumerate((1e-2, 1e-3, 1e-4)):
            cnt[t, s] = int((miss < tol).sum())
        if want_list and t == 0:
            order = np.argsort(miss, axis=None)[:8]
            detail = [(tuple(int(v) for v in C[ig[o // n]]), tuple(int(v) for v in C[jg[o // n]]),
                       tuple(int(v) for v in C[o % n]), float(x3[o // n, o % n] - xs[t, 2])) for o in order]
    return best, cnt, detail


def null_exponents(T, rng):
    """Random triples with the lepton spread: electron fixed, others log-uniform between electron and tau."""
    width = np.log(LEP[2] / LEP[0])
    u = np.sort(rng.uniform(0, width, size=(T, 2)), axis=1)
    lnm = np.log(LEP[0]) + np.concatenate([np.zeros((T, 1)), u], axis=1)
    return np.log(MP_MEV) - lnm


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r226 / E221 -- winding classes of a protected fold as the generation label; masses from overlap")
    x_lep = np.log(MP_MEV / LEP)
    R(f"  Planck mass = {MP_MEV:.4e} MeV;  exponents x = ln(M_P/m): e {x_lep[0]:.4f}, mu {x_lep[1]:.4f}, tau {x_lep[2]:.4f}")
    R(f"  x ratios: x_mu/x_e = {x_lep[1] / x_lep[0]:.4f}, x_tau/x_e = {x_lep[2] / x_lep[0]:.4f}")
    R(f"  measurement precision of ln m_tau: {SIG_LNMTAU:.1e} (muon and electron are known to ~1e-8)")

    R.section("A. The model's one structural prediction")
    R("  y_i = 1/(4 x_i^2) = p_i^2 A + q_i^2 B.  So y_tau is a fixed linear combination of y_e and y_mu with")
    R("  coefficients set by the integer classes. The data:")
    y = 1 / (4 * x_lep ** 2)
    R(f"  y_e = {y[0]:.6e},  y_mu = {y[1]:.6e},  y_tau = {y[2]:.6e}   (y_tau - y_mu)/(y_mu - y_e) = {(y[2] - y[1]) / (y[1] - y[0]):.4f}")

    R.section("B. Scan over small integer classes (look-elsewhere count)")
    rng = np.random.default_rng(225)
    summary = {}
    for N in (2, 3, 4, 6, 8):
        b, cnt, detail = best_miss(x_lep[None, :], N, want_list=True)
        nclass = len(classes(N))
        ntrip = nclass * (nclass - 1) * (nclass - 2)
        TT = 600 if N <= 6 else 300
        nb, ncnt, _ = best_miss(null_exponents(TT, rng), N)
        # fraction of random triples whose BEST integer assignment is at least as good as the leptons'
        p_best = float((nb <= b[0]).mean())
        summary[N] = (b[0], nb, p_best, nclass, ntrip)
        R(f"  classes with p,q <= {N}: {nclass} classes, {ntrip} ordered assignments")
        R(f"    leptons: best miss in ln m_tau = {b[0]:.2e}  ({b[0] / SIG_LNMTAU:.1f} sigma of the tau mass);"
          f"  assignments within 1e-2/1e-3/1e-4: {cnt[0, 0]}/{cnt[0, 1]}/{cnt[0, 2]}")
        R(f"    random triples ({TT}): median best miss {np.median(nb):.2e}; "
          f"fraction with a best miss as good as the leptons': {p_best:.2f}")
        if N in (4, 8) and detail:
            R("    leptons' best assignments (class of e, mu, tau; miss in ln m_tau):")
            for d in detail[:4]:
                R(f"      e={d[0]}, mu={d[1]}, tau={d[2]}   miss {d[3]:+.2e}")

    R.section("C. 'Natural' patterns with no integer freedom (first generations = shortest classes)")
    pats = {"(1,0),(1,1),(2,1)": [(1, 0), (1, 1), (2, 1)], "(1,0),(1,1),(1,2)": [(1, 0), (1, 1), (1, 2)],
            "(1,0),(0,1),(1,1)": [(1, 0), (0, 1), (1, 1)], "(1,0),(2,1),(3,1)": [(1, 0), (2, 1), (3, 1)],
            "(1,0),(1,1),(1,3)": [(1, 0), (1, 1), (1, 3)], "(1,1),(1,2),(1,3)": [(1, 1), (1, 2), (1, 3)],
            "(1,1),(2,1),(3,1)": [(1, 1), (2, 1), (3, 1)], "(1,2),(1,3),(1,4)": [(1, 2), (1, 3), (1, 4)]}
    for name, cl in pats.items():
        M = np.array([[cl[0][0] ** 2, cl[0][1] ** 2], [cl[1][0] ** 2, cl[1][1] ** 2]], float)
        if abs(np.linalg.det(M)) < 1e-9:
            R(f"  {name:22s} singular"); continue
        A, B = np.linalg.solve(M, y[:2])
        if A <= 0 or B <= 0:
            R(f"  {name:22s} needs a negative geometry number (no solution)"); continue
        y3 = cl[2][0] ** 2 * A + cl[2][1] ** 2 * B
        x3 = 1 / (2 * np.sqrt(y3))
        R(f"  {name:22s} predicts m_tau = {MP_MEV * np.exp(-x3):9.4g} MeV (measured 1776.93)  miss in ln m = {x3 - x_lep[2]:+.3f}")
    R("  Eight natural patterns were tried; none comes within a few percent of the tau mass unless an integer")
    R("  choice is tuned (section B).")

    R.save()

    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.5))
    a = ax[0]
    Ns = [2, 3, 4, 6, 8]
    for k, N in enumerate(Ns):
        b0, nb, pb, ncl, ntr = summary[N]
        parts = a.violinplot([np.log10(nb[np.isfinite(nb)] + 1e-12)], positions=[k], widths=0.7, showextrema=False)
        for pc in parts["bodies"]:
            pc.set_facecolor(S1); pc.set_alpha(0.35)
        a.plot([k - 0.35, k + 0.35], [np.log10(b0)] * 2, color=S2, lw=3)
    a.set_xticks(range(len(Ns)))
    a.set_xticklabels([f"p,q <= {N}\n({len(classes(N))} classes)" for N in Ns])
    a.set_ylabel("log10 of best miss in ln m_tau")
    a.set_title("Best integer choice: leptons (orange bar) vs random mass triples (blue)")
    b = ax[1]
    for k, N in enumerate(Ns):
        b.bar(k, summary[N][2], color=S3)
        b.text(k, summary[N][2] + 0.02, f"{summary[N][2]:.2f}", ha="center", color=INK_2)
    b.set_xticks(range(len(Ns)))
    b.set_xticklabels([f"p,q <= {N}" for N in Ns])
    b.set_ylim(0, 1.05)
    b.set_ylabel("fraction of random triples doing as well")
    b.set_title("Chance of a hit this good by luck (1 = no evidence)")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
