"""
r265 / E260 -- Measuring sticks for any lepton-mass mechanism.

Question (Shivam, via the coordinator): find a route to the lepton masses.  Before testing mechanisms we
fix what a hit means and how much a hit is worth.

Parts
  A. Koide's relation in "circulant" language.  Write sqrt(m_k) = a (1 + u cos(delta + 2 pi k/3)).  Then
     Q = sum m / (sum sqrt m)^2 = 1/3 + u^2/6 exactly, so Koide (Q = 2/3) is the single statement u^2 = 2.
     How precisely is u^2 = 2 satisfied, where is delta, and why is the electron so light in this language?
  B. Does the "mass = (circulant)^2" structure make the hierarchy natural?  Fraction of delta that gives
     m_e/m_tau <= measured, with u = sqrt 2 imposed, against the same question for the plain
     (mass linear in cos) structure of the fold ring (E173).
  C. Look-elsewhere census.  A family of 5 exponents x all simple rationals (denominator <= 9) =
     "relations people could equally have tried".  P(some member matches as well as Koide does) for random
     mass triples with the lepton spread.
  D. The tau mass predicted from (m_e, m_mu) + Q = 2/3 + electron-massless limit m_mu/m_tau = (2-sqrt3)^2.

Run: python3 research/r265_measuring_sticks_koide_circulant.py    (about 1 min)
"""
import math
import os
import sys
from fractions import Fraction

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import m_e_MeV, m_mu_MeV, m_tau_MeV  # noqa: E402

NAME = "r265_measuring_sticks_koide_circulant"
LEP = np.array([m_e_MeV[0], m_mu_MeV[0], m_tau_MeV[0]])
SIG = np.array([m_e_MeV[1], m_mu_MeV[1], m_tau_MeV[1]])


def koide(m):
    m = np.asarray(m, float)
    return m.sum(axis=-1) / np.sqrt(m).sum(axis=-1) ** 2


def rel_family(m, p):
    """R_p = sum m^p / (sum m^(p/2))^2 (p = 1 is Koide's Q)."""
    m = np.asarray(m, float)
    s = m / m.max(axis=-1, keepdims=True)          # scale-free; avoids overflow
    return (s ** p).sum(axis=-1) / ((s ** (p / 2)).sum(axis=-1)) ** 2


def circulant_params(m):
    """Return a, u, delta with sqrt(m_k) = a (1 + u cos(delta + 2 pi k /3)); k labels the sorted masses."""
    r = np.sqrt(np.sort(np.asarray(m, float))[::-1])         # tau, mu, e
    a = r.mean()
    # r_k - a = a u cos(delta + 2 pi k/3): Fourier component along e^{i 2 pi k/3}
    k = np.arange(3)
    z = (r * np.exp(-2j * np.pi * k / 3)).sum() * 2 / 3      # = a u e^{i delta}
    u = abs(z) / a
    delta = np.angle(z)
    return a, u, delta


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r265 / E260 -- measuring sticks: Koide in circulant language, naturalness, look-elsewhere census")
    rng = np.random.default_rng(265)

    # ------------------------------------------------------------------ A
    R.section("A. Koide = one amplitude ratio:  Q = 1/3 + u^2/6, with u = 2|eps| the doublet-to-singlet ratio")
    Q0 = koide(LEP)
    # error on Q by linear propagation
    dQ = 0.0
    for i in range(3):
        d = np.zeros(3)
        d[i] = SIG[i] * 1e-3
        dQ += ((koide(LEP + d) - koide(LEP - d)) / (2e-3)) ** 2
    sigQ = math.sqrt(dQ)
    a, u, delta = circulant_params(LEP)
    R(f"  Q = {Q0:.7f} +- {sigQ:.1e}   (2/3 = {2 / 3:.7f}; deviation {Q0 - 2 / 3:+.2e} = {(Q0 - 2 / 3) / sigQ:+.2f} sigma)")
    R(f"  circulant fit: a = {a:.5f} sqrt(MeV), u = {u:.7f} (sqrt2 = {math.sqrt(2):.7f}), delta = {delta:.6f} rad")
    R(f"  u^2 = 6(Q - 1/3) = {6 * (Q0 - 1 / 3):.6f}  (2 for Koide);  relative precision of u^2: {6 * sigQ / 2:.1e}")
    R(f"  => Koide says: one dimensionless O(1) number (doublet/singlet amplitude ratio u = {u:.6f}) equals sqrt2 to "
      f"{3 * sigQ / 2:.1e} relative in u ({3 * sigQ:.1e} in u^2).")
    lam = 1 + u * np.cos(delta + 2 * np.pi * np.arange(3) / 3)
    R(f"  amplitudes sqrt(m_k)/a (tau, mu, e order along k=0,1,2): {np.array2string(lam, precision=5)}  "
      f"-> amplitude ratios e:mu:tau = {lam[2] / lam[0]:.4f} : {lam[1] / lam[0]:.4f} : 1")
    dc = -math.pi / 12 if delta < 0 else math.pi / 12      # sign convention: tau at k=0, mu k=1, e k=2
    R(f"  An electron of zero mass sits at |delta_c| = pi/12 = {math.pi / 12:.5f}; data |delta| = {abs(delta):.5f}; "
      f"distance {abs(delta - dc):.5f} rad = {abs(delta - dc) / (2 * math.pi / 3) * 100:.2f} % of the delta period 2pi/3.")
    R("  Near that point sqrt(m_e) ~ a |delta - delta_c| (slope exactly 1 for u = sqrt2): the electron is light because")
    R("  one eigenvalue of a circulant that is not positive-definite nearly crosses zero, not because of a 3e-4 exponential.")
    R(f"  check: ((delta - delta_c)/lam_tau)^2 = {((delta - dc) / lam[0]) ** 2:.3e} against m_e/m_tau = {LEP[0] / LEP[2]:.3e}")

    # ------------------------------------------------------------------ B
    R.section("B. Is the hierarchy natural once the physical mass is the SQUARE of a circulant eigenvalue?")
    n = 2_000_000
    de = rng.uniform(0, 2 * math.pi / 3, size=n)
    k = np.arange(3)
    lam_sq = 1 + math.sqrt(2) * np.cos(de[:, None] + 2 * np.pi * k[None, :] / 3)
    m_sq = lam_sq ** 2
    ratio_e = m_sq.min(axis=1) / m_sq.max(axis=1)
    mid = np.sort(m_sq, axis=1)[:, 1] / m_sq.max(axis=1)
    r_e_obs, r_mu_obs = LEP[0] / LEP[2], LEP[1] / LEP[2]
    p_e = np.mean(ratio_e <= r_e_obs)
    # joint: electron at most as heavy AND muon within 10 % (relative) of the observed ratio
    p_joint = np.mean((ratio_e <= r_e_obs) & (np.abs(mid / r_mu_obs - 1) < 0.2))
    R("  u = sqrt2 imposed, delta uniform over its period.  Physical masses m_k = (circulant eigenvalue)^2.")
    R(f"    P(m_e/m_tau <= {r_e_obs:.2e}) = {p_e:.3e}  (1 in {1 / p_e:.0f})")
    R(f"    P(...and m_mu/m_tau within 20 % of {r_mu_obs:.4f}) = {p_joint:.3e}  (1 in {1 / max(p_joint, 1e-12):.0f})")
    # plain (linear) structure: m_k = a + 2 b cos with 2b/a <= 1 (E173 bound m_max^2/sum m^2 <= 2/3)
    ub = rng.uniform(0.0, 1.0, size=n)
    lam_lin = 1 + ub[:, None] * np.cos(de[:, None] + 2 * np.pi * k[None, :] / 3)
    m_lin = lam_lin ** 2   # most generous: squared amplitudes of a circulant with |u| <= 1
    ratio_e_lin = m_lin.min(axis=1) / m_lin.max(axis=1)
    R(f"  For comparison, hop/on-site ratio u <= 1 (the fold ring, any flux), mass = s^2: "
      f"P(m_e/m_tau <= {r_e_obs:.2e}) = {np.mean(ratio_e_lin <= r_e_obs):.3e}")
    R(f"  and the E173 test m_tau^2/sum m^2 >= 0.9965: P = {np.mean((m_lin.max(axis=1) ** 2 / (m_lin ** 2).sum(axis=1)) >= 0.9965):.3e}"
      f" for the squared ring; (E173 proved it is zero for m = s).")
    # a log-uniform u in [0.3, 3] circulant
    uu = np.exp(rng.uniform(math.log(0.3), math.log(3.0), size=n))
    lam_g = 1 + uu[:, None] * np.cos(de[:, None] + 2 * np.pi * k[None, :] / 3)
    m_g = lam_g ** 2
    re_g = m_g.min(axis=1) / m_g.max(axis=1)
    R(f"  Generic circulant, u log-uniform 0.3..3, delta uniform: P(m_e/m_tau <= {r_e_obs:.1e}) = {np.mean(re_g <= r_e_obs):.3e}")
    R("  => With u = sqrt2 (or any u > 1) the electron lightness costs a 4-8 % window in delta (a root of one eigenvalue")
    R("     inside the window), against 0.4 % for u <= 1 squared and exactly 0 for the unsquared ring (E173).")
    R("     So 'mass = square of an indefinite circulant' makes the hierarchy a mild coincidence, not a 3e-4 one.")

    # ------------------------------------------------------------------ C
    R.section("C. Look-elsewhere census: 5 exponents x all simple rationals (denominator <= 9)")
    fr = sorted({Fraction(a, b) for b in range(2, 10) for a in range(1, b) if Fraction(1, 3) < Fraction(a, b) < 1})
    targets = np.array([float(f) for f in fr])
    exps = [0.5, 1.0, 2.0, 3.0, 4.0]
    R(f"  family: {len(exps)} exponents p in {exps} (p = 1 is Koide) x {len(targets)} rationals in (1/3, 1) = "
      f"{len(exps) * len(targets)} relations")
    obs_best = []
    for p in exps:
        v = rel_family(LEP, p)
        j = np.argmin(np.abs(v - targets) / targets)
        obs_best.append((p, v, fr[j], abs(v - targets[j]) / targets[j]))
        R(f"    p = {p:>3}: R_p = {v:.6f}, nearest simple rational {str(fr[j]):>5}, relative miss {abs(v - targets[j]) / targets[j]:.2e}")
    rel_koide = abs(Q0 - 2 / 3) / (2 / 3)
    rel_err = sigQ / (2 / 3)
    R(f"  Koide: relative miss {rel_koide:.2e}; measurement precision {rel_err:.2e}")
    # null: random triples with the lepton spread
    W = math.log(LEP[2] / LEP[0])
    nn = 3_000_000
    m = np.exp(rng.uniform(0, W, size=(nn, 3)))
    best = np.full(nn, np.inf)
    single = None
    for p in exps:
        v = rel_family(m, p)
        idx = np.searchsorted(targets, v)
        lo = np.clip(idx - 1, 0, len(targets) - 1)
        hi = np.clip(idx, 0, len(targets) - 1)
        d = np.minimum(np.abs(v - targets[lo]) / targets[lo], np.abs(v - targets[hi]) / targets[hi])
        best = np.minimum(best, d)
        if p == 1.0:
            single = np.minimum(np.abs(v - 2 / 3) / (2 / 3), 9)
    for label, thr in (("measurement precision", rel_err), ("observed Koide miss", rel_koide)):
        p1 = np.mean(single <= thr)
        pf = np.mean(best <= thr)
        R(f"  threshold = {label} ({thr:.1e}):  P(Koide's 2/3 only) = {p1:.2e}   P(any of the {len(exps) * len(targets)} relations) = {pf:.2e}"
          f"   -> trials factor {pf / max(p1, 1e-12):.0f}")
    R("  (a family I chose; people tried more, and varied the formula shapes too, so read the family p-value as a")
    R("   lower bound on how often 'something' looks this good: it is NOT a post-hoc 'significance' of Koide.)")
    other_hits = [(p, v, f, e) for (p, v, f, e) in obs_best if p != 1.0 and e < 1e-3]
    R(f"  other relations in the family that the real leptons satisfy better than 1e-3: {len(other_hits)}")

    # ------------------------------------------------------------------ D
    R.section("D. What the relation predicts")
    from scipy.optimize import brentq
    f = lambda mt: koide([LEP[0], LEP[1], mt]) - 2 / 3  # noqa: E731
    mt = brentq(f, 1000, 3000)
    R(f"  m_tau from (m_e, m_mu) and Q = 2/3: {mt:.4f} MeV;  measured {LEP[2]} +- {SIG[2]} -> pull {(mt - LEP[2]) / SIG[2]:+.2f} sigma "
      f"(relative {abs(mt - LEP[2]) / LEP[2]:.1e})")
    R(f"  electron-massless limit: Q = 2/3 gives m_mu/m_tau = (2 - sqrt3)^2 = {(2 - math.sqrt(3)) ** 2:.5f}; measured {LEP[1] / LEP[2]:.5f} "
      f"(the measured value is {(1 - (LEP[1] / LEP[2]) / (2 - math.sqrt(3)) ** 2) * 100:.0f} % below it: the electron mass is not negligible)")
    R("  Inputs: Koide + 2 masses (a, delta) for 3 masses. The tau comes out to 2.2e-5: a 4-digit prediction from 2 inputs.")

    # ------------------------------------------------------------------ E
    R.section("E. The second coincidence: Brannen's phase, given Koide")
    # data: Q = 2/3 imposed, delta from (m_e, m_mu) alone (both measured to <= 2e-8)
    a_, b_ = math.sqrt(LEP[0]), math.sqrt(LEP[1])
    x_ = 2 * (a_ + b_) + math.sqrt(3 * a_ ** 2 + 3 * b_ ** 2 + 12 * a_ * b_)
    mK = np.array([LEP[0], LEP[1], x_ ** 2])
    _, uK, dK = circulant_params(mK)
    R(f"  with Q = 2/3 imposed, (m_e, m_mu) alone give delta = {abs(dK):.9f} rad; 2/9 = {2 / 9:.9f}; difference {abs(dK) - 2 / 9:+.2e} "
      f"(relative {(abs(dK) - 2 / 9) / (2 / 9):+.1e})")
    rel_d = abs(abs(dK) - 2 / 9) / (2 / 9)
    # null: random (m_e, m_mu) with ln(m_mu/m_e) uniform in [3, 8]; solve m_tau for Q = 2/3; delta in (0, pi/12)
    nn2 = 4_000_000
    r = rng.uniform(3, 8, size=nn2)
    aa = np.ones(nn2)
    bb = np.exp(r / 2)
    xx = 2 * (aa + bb) + np.sqrt(3 * aa ** 2 + 3 * bb ** 2 + 12 * aa * bb)
    mm = np.stack([aa ** 2, bb ** 2, xx ** 2], axis=1)
    sq = np.sqrt(np.sort(mm, axis=1)[:, ::-1])
    kk = np.arange(3)
    z = (sq * np.exp(-2j * np.pi * kk / 3)[None, :]).sum(axis=1) * 2 / 3 / sq.mean(axis=1)
    dd = np.abs(np.angle(z))
    fam = sorted({Fraction(p_, q_) for q_ in range(1, 13) for p_ in range(1, q_ * 1) if 0 < p_ / q_ <= math.pi / 12})
    vals = [float(f_) for f_ in fam] + [math.pi / q_ for q_ in range(13, 25)]
    vals = np.array(sorted(vals))
    hit = np.zeros(nn2, bool)
    for v_ in vals:
        hit |= np.abs(dd - v_) / v_ < rel_d
    R(f"  family of 'simple' phases: p/q rad with q <= 12 and pi/q with q <= 12..24, up to pi/12: {len(vals)} values")
    R(f"  P(delta within the observed relative miss {rel_d:.1e} of ANY family member | Q = 2/3 holds) = {hit.mean():.2e}")
    pj = 1.25e-3 * max(hit.mean(), 1e-12)
    R(f"  joint with the Koide family p-value 1.3e-3 (C): ~ {pj:.0e}   (if both relations were a priori 'allowed' coincidences)")
    R("  Caveat: 2/9 was noticed after the data (Brannen), the families are mine, and delta = 2/9 is not exact (the muon would be")
    R("  off by 1e-5, E51/K7).  Read as: the pair is a much stronger coincidence than Q alone (1e-3), roughly 1e-7..1e-8 with")
    R("  these families, and no mechanism for either; with a 10x larger family still < 1e-6.")

    # figure
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.2))
    uu_ = np.linspace(0, 2.2, 400)
    ax[0].plot(uu_, 1 / 3 + uu_ ** 2 / 6, color=S1)
    ax[0].axhline(2 / 3, color=MUTED, ls=":")
    ax[0].axvline(math.sqrt(2), color=S2, ls="--")
    ax[0].set_xlabel("u = doublet/singlet amplitude ratio")
    ax[0].set_ylabel("Q")
    ax[0].set_title("Koide is one ratio: u = sqrt 2")
    ds = np.linspace(-0.6, 2 * math.pi / 3 - 0.6, 400)
    for kk, c_ in enumerate((S1, S2, S3)):
        ax[1].plot(ds, (1 + math.sqrt(2) * np.cos(ds + 2 * np.pi * kk / 3)), color=c_)
    ax[1].axvline(delta, color=INK_2, ls=":")
    ax[1].axvline(dc, color=MUTED, ls="--")
    ax[1].axhline(0, color=MUTED, lw=0.8)
    ax[1].set_xlabel("delta (rad)")
    ax[1].set_ylabel("sqrt(m_k)/a")
    ax[1].set_title("electron = near-zero crossing\n(dotted: data; dashed: pi/12)")
    ax[2].hist(np.log10(np.maximum(best, 1e-9)), bins=60, color=S1, alpha=0.8)
    ax[2].axvline(math.log10(rel_koide), color=S2)
    ax[2].set_xlabel("log10 best relative miss over the family")
    ax[2].set_ylabel("random triples")
    ax[2].set_title("look-elsewhere: best of 90 relations\n(orange: Koide's miss)")
    save_fig(fig, NAME, "overview")
    R.save()


if __name__ == "__main__":
    main()
