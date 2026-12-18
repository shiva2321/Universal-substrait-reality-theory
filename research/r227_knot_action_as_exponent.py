"""
r227 / E222 -- Knots as labels, with the mass set by the knot's own action:  m_i = M_P * exp(-kappa * S(Q_i)).

Idea (instanton / dimensional-transmutation style, E171): a tiny mass is e^(-action). If the action is the
energy of the knotted soliton of Hopf number Q, S(Q) ~ Q^p with 3/4 <= p <= 1 (Faddeev-Skyrme: p = 3/4 at
large Q, proved two-sided by Lin & Yang 2004; massive or BPS-like variants approach p = 1).
Then x_i = ln(M_P/m_i) = kappa Q_i^p with ONE constant kappa (fixed by the electron). The leptons' exponents
x = 51.53, 46.20, 43.37 DECREASE with mass, so the electron has the LARGEST Q.
The two ratios x_mu/x_e = 0.8965 and x_tau/x_e = 0.8418 must be reproduced by integer ratios
(Q_mu/Q_e)^p and (Q_tau/Q_e)^p. How good can integers get, and how special are the leptons?
Null model: same as E175/r225 (random triples with the lepton mass spread).

Run: python3 research/r227_knot_action_as_exponent.py   (about 1 minute)
"""
import os
import sys

import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import m_e_MeV, m_mu_MeV, m_tau_MeV, planck_mass, c, eV  # noqa: E402

NAME = "r227_knot_action_as_exponent"
MP_MEV = planck_mass()[0] * c ** 2 / (1e6 * eV)
LEP = np.array([m_e_MeV[0], m_mu_MeV[0], m_tau_MeV[0]])


def triples(qmax):
    """All integer triples qmax >= Qe > Qmu > Qtau >= 1, as (log(Qmu/Qe), log(Qtau/Qe)) and the triples."""
    pts, tri = [], []
    for qe in range(3, qmax + 1):
        a = np.arange(2, qe)
        mu, ta = np.meshgrid(a, np.arange(1, qe - 1), indexing="ij")
        mu, ta = mu.ravel(), ta.ravel()
        ok = ta < mu
        mu, ta = mu[ok], ta[ok]
        pts.append(np.stack([np.log(mu / qe), np.log(ta / qe)], 1))
        tri.append(np.stack([np.full(len(mu), qe), mu, ta], 1))
    return np.concatenate(pts), np.concatenate(tri)


def targets_from_masses(lnm, p):
    x = np.log(MP_MEV) - lnm
    return np.stack([np.log(x[:, 1] / x[:, 0]) / p, np.log(x[:, 2] / x[:, 0]) / p], 1)   # target log Q ratios


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r227 / E222 -- exponent = knot action: x_i = kappa * Q_i^p, one constant kappa")
    x = np.log(MP_MEV / LEP)
    R(f"  x_e, x_mu, x_tau = {x[0]:.4f}, {x[1]:.4f}, {x[2]:.4f};  ratios {x[1] / x[0]:.5f}, {x[2] / x[0]:.5f}")
    rng = np.random.default_rng(227)
    width = np.log(LEP[2] / LEP[0])
    T = 2000
    u = np.sort(rng.uniform(0, width, size=(T, 2)), axis=1)
    lnm_null = np.log(LEP[0]) + np.concatenate([np.zeros((T, 1)), u], axis=1)

    out = {}
    for p in (0.75, 1.0):
        R.section(f"p = {p}: x ~ Q^{p}")
        tl = targets_from_masses(np.log(LEP)[None, :], p)[0]
        R(f"  needed ratios: Q_mu/Q_e = {np.exp(tl[0]):.4f}, Q_tau/Q_e = {np.exp(tl[1]):.4f}")
        R(f"  (so the muon has a LOWER knot number than the electron, the tau lower still; the electron needs Q_e >= 2)")
        for qmax in (30, 100, 300):
            pts, tri = triples(qmax)
            tree = cKDTree(pts)
            # nearest in the max norm of the relative error of the Q ratios; the x ratio error is p times that
            d, idx = tree.query(tl, p=np.inf)
            best = tri[idx]
            miss_x = p * d                                    # relative error of the x-ratios
            nd, _ = tree.query(targets_from_masses(lnm_null, p), p=np.inf)
            p_luck = float(((p * nd) <= miss_x).mean())
            # translate into mass error: dx = x * (relative error) ; dm/m = dx
            R(f"  Q <= {qmax:3d}: {len(pts):8d} integer triples; best (Q_e,Q_mu,Q_tau) = {tuple(int(v) for v in best)}, "
              f"relative miss in the x ratios {miss_x:.1e} -> mass error up to {100 * (np.exp(x[0] * miss_x) - 1):.1f} % "
              f"(ln m error {x[0] * miss_x:.4f});  random triples as good: {p_luck:.2f}")
            out[(p, qmax)] = (miss_x, nd * p, p_luck)
    R("")
    R("  Reading: the integers reach a few-percent to sub-percent mass error only for knot numbers of 30 to 300")
    R("  (x_e = 51.5 amplifies any relative error in the exponent ratios 51-fold in ln m). The true masses are known")
    R("  to 2e-8 (e, mu) and 5e-5 (tau), so no integer triple in this range matches them. The leptons are never")
    R("  better matched than a typical random triple, except one cell of six (p = 1, Q <= 30: 5 % of random")
    R("  triples do as well; with six cells tried, one such cell is expected by chance about 26 % of the time).")
    R.save()

    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.4))
    for k, p in enumerate((0.75, 1.0)):
        a = ax[k]
        for j, qmax in enumerate((30, 100, 300)):
            miss, nulls, pl = out[(p, qmax)]
            vp = a.violinplot([np.log10(nulls + 1e-12)], positions=[j], widths=0.7, showextrema=False)
            for pc in vp["bodies"]:
                pc.set_facecolor(S1); pc.set_alpha(0.35)
            a.plot([j - 0.35, j + 0.35], [np.log10(miss)] * 2, color=S2, lw=3)
        a.set_xticks(range(3))
        a.set_xticklabels([f"Q <= {q}" for q in (30, 100, 300)])
        a.set_ylabel("log10 relative miss of the two exponent ratios")
        a.set_title(f"x ~ Q^{p}: leptons (orange) vs random mass triples (blue)")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
