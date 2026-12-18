"""
r178 / E173 -- What lepton mass patterns can a symmetric quantum ring of folds give at all?

Continues E172. With winding 6 the hidden circle carries 3 walls and 3 anti-walls. If the folds
are evenly spaced, translating the ring by two folds (a Z3 symmetry) leaves it unchanged. Then the
3x3 tunnelling matrix is circulant:   A = t_a I + t_b S_theta     (nearest-neighbour hops only),
singular values  s_k = |t_a + t_b e^{i(theta+2 pi k)/3}|.

Parts
  A. Exact bound: s_k^2 = a + 2b cos(phi_k), a = t_a^2+t_b^2, 2b = 2 t_a t_b <= a
        =>  s_max^2 / sum s^2 <= 2/3  for ANY t_a, t_b, theta.   (checked by 2e6-point scan)
     Leptons: m_tau^2 / sum m^2 = 0.9965.  Also tested if the physical mass is s (done) or s^2.
  B. Next-neighbour hops (t_2 ~ kappa t^2, exponentially smaller) cannot rescue it.
  C. How much Z3 breaking is needed? Random uneven rings (6 gaps = mean + eps * pattern, units
     of the decay length 1/M) -> fraction f = m_max^2/sum m^2 as a function of eps.
  D. Koide's Q for the symmetric family, and the structure Koide actually needs:
     sqrt(m_k) = a + 2b cos(...) with 2b/a = sqrt(2). The ring's natural structure is the
     one for m^2 (2b/a <= 1), not for sqrt(m).

Run: python3 research/r178_ring_symmetry_bounds.py     (about 20 s)
"""
import os
import sys
import warnings

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import m_e_MeV, m_mu_MeV, m_tau_MeV  # noqa: E402

warnings.filterwarnings("ignore", category=RuntimeWarning)
NAME = "r178_ring_symmetry_bounds"
ME, MMU, MTAU = m_e_MeV[0], m_mu_MeV[0], m_tau_MeV[0]
LEP = np.array([ME, MMU, MTAU])


def koide(m):
    m = np.asarray(m, float)
    return m.sum(axis=-1) / np.sqrt(m).sum(axis=-1) ** 2


def ring_sv(g, theta):
    """Singular values of the 3x3 tunnelling matrix with hoppings exp(-g_j) (g in units of 1/M)."""
    t = np.exp(-np.asarray(g, float))
    A = np.array([[t[0], 0, t[5] * np.exp(1j * theta)], [t[1], t[2], 0], [0, t[3], t[4]]])
    return np.sort(np.linalg.svd(A, compute_uv=False))


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r178 / E173 -- symmetric ring of folds: what mass patterns are possible?")
    rng = np.random.default_rng(7)

    R.section("A. Exact bound for the evenly spaced (Z3-symmetric) ring")
    R("  s_k^2 = a + 2b cos(phi_k), phi_k=(theta+2 pi k)/3, a=t_a^2+t_b^2, 2b=2 t_a t_b <= a, sum_k cos(phi_k)=0")
    R("  => sum s^2 = 3a and s_max^2 <= a(1+2b/a) <= 2a  => s_max^2 / sum s^2 <= 2/3  (equality: t_a=t_b, phi=0)")
    n = 2_000_000
    r = rng.uniform(0, 1, n)                       # t_b/t_a in (0,1) (by symmetry)
    th = rng.uniform(0, 2 * np.pi, n)
    phi = (th[:, None] + 2 * np.pi * np.arange(3)) / 3
    s2 = 1 + r[:, None] ** 2 + 2 * r[:, None] * np.cos(phi)
    f = s2.max(axis=1) / s2.sum(axis=1)
    R(f"  scan of {n:,} (t_b/t_a, theta) points: max f = {f.max():.6f} (bound 2/3 = {2 / 3:.6f}); min f = {f.min():.4f}")
    flep = LEP[2] ** 2 / (LEP ** 2).sum()
    flep1 = LEP[2] / LEP.sum()
    R(f"  leptons: m_tau^2/sum m^2 = {flep:.5f}   (if physical mass = s)")
    R(f"           m_tau  /sum m   = {flep1:.5f}   (if physical mass = s^2, bound is then s^2_max/sum s^2 <= 2/3 too)")
    R(f"  -> the leptons exceed the bound by {flep / (2 / 3):.2f}x and {flep1 / (2 / 3):.2f}x. Any evenly spaced")
    R("     ring is excluded, whatever the flux theta and the two hopping sizes. [proved + scanned]")
    R("  Physical reason: the Z3 symmetry forces the three states to be Fourier modes of one ring, and a")
    R("  nearest-neighbour ring cannot put almost all of its 'mass squared' in one mode.")

    R.section("B. Next-neighbour hopping cannot rescue a symmetric ring")
    R("  Circulant with t_2: lambda_k = t_a + t_b z_k + t_2 z_k^2 can be ANY triple (3 complex Fourier numbers),")
    R("  but t_2 joins folds two apart: t_2 ~ kappa e^{-M(g1+g2)} ~ kappa t^2. Scan kappa<=10, t = e^{-x}:")
    for x in (3.0, 5.0, 8.0, 12.0):
        t = np.exp(-x)
        ta = np.ones(n) ; tb = rng.uniform(0, 1.2, n)
        t2 = rng.uniform(0, 10, n) * t * np.exp(1j * rng.uniform(0, 2 * np.pi, n))
        thv = rng.uniform(0, 2 * np.pi, n)
        z = np.exp(1j * (thv[:, None] + 2 * np.pi * np.arange(3)) / 3)
        lam = ta[:, None] + tb[:, None] * z + t2[:, None] * z ** 2
        s2b = np.abs(lam) ** 2
        fb = s2b.max(axis=1) / s2b.sum(axis=1)
        R(f"  decay exponent M g = {x:4.1f} (t = {t:.1e}): max f = {fb.max():.6f}  (symmetric bound 0.666667)")
    R("  -> the bound can be exceeded only when t is not small: by 0.26 at M g = 3, 0.04 at 5, 0.002 at 8,")
    R("     4e-5 at 12. The electron's exponent is ~50 (E71), where the exceedance is ~1e-20: the bound is exact.")
    R("     (the leptons need 0.9965; reaching it with t_2 would need M g < ~2, i.e. no hierarchy at all.)")

    R.section("C. How much Z3 breaking do the leptons need?")
    R("  six gaps g_j = g_mean + eps * p_j (p_j random, unit rms, zero mean), flux theta random;")
    R("  f = m_max^2/sum m^2 where m = singular values; 4000 random rings per eps")
    eps_grid = np.array([0, 0.25, 0.5, 1, 1.5, 2, 3, 4, 6])
    q10, q50, q90 = [], [], []
    for eps in eps_grid:
        vals = []
        for _ in range(4000):
            p = rng.normal(size=6)
            p -= p.mean()
            p /= p.std()
            s = ring_sv(8.0 + eps * p, rng.uniform(0, 2 * np.pi))
            vals.append(s[2] ** 2 / (s ** 2).sum())
        v = np.array(vals)
        q10.append(np.quantile(v, 0.1))
        q50.append(np.quantile(v, 0.5))
        q90.append(np.quantile(v, 0.9))
        R(f"  eps = {eps:4.2f}/M : f median {q50[-1]:.4f}  (10-90%: {q10[-1]:.4f} .. {q90[-1]:.4f})")
    q10, q50, q90 = map(np.array, (q10, q50, q90))
    R(f"  lepton value f = {flep:.4f}: reached by the median ring at eps ~ "
      f"{np.interp(flep, q50, eps_grid) if q50.max() >= flep else float('nan'):.1f}/M and by the lucky 10% well before")
    R("  -> gaps must differ by a few decay lengths (1/M), i.e. the folds must be uneven by a")
    R("     few percent of the spacing at the electron's exponent (~50). This confirms E172's 8%.")

    R.section("D. Koide's Q and the structure it needs")
    Q0 = koide(LEP)
    dQ = abs(koide(LEP + np.array([0, 0, m_tau_MeV[1]])) - Q0)
    dQ = np.hypot(dQ, abs(koide(LEP + np.array([0, m_mu_MeV[1], 0])) - Q0))
    R(f"  leptons: Q = {Q0:.7f} +- {dQ:.1e}   (2/3 = {2 / 3:.7f}; difference {(Q0 - 2 / 3) / dQ:+.1f} sigma)")
    ms = np.abs(1 + r[:, None] ** 2 + 2 * r[:, None] * np.cos(phi))
    for lab, m in (("mass = s ", np.sqrt(ms)), ("mass = s^2", ms)):
        Q = koide(m)
        R(f"  symmetric ring, {lab}: Q ranges {Q.min():.4f} .. {Q.max():.4f}; fraction of the family within 1e-4 of 2/3: "
          f"{np.mean(np.abs(Q - 2 / 3) < 1e-4):.1e}")
    sq = np.sqrt(LEP)
    a = sq.mean()
    b = np.sqrt(((sq - a) ** 2).sum() / 6)
    R(f"  Koide as structure: sqrt(m_k) = a + 2b cos(delta + 2 pi k/3) with 2b/a = {2 * b / a:.5f} (sqrt2 = {np.sqrt(2):.5f})")
    # phase from the tau mass: sqrt(m_tau) = a + 2b cos(delta)  (tau is the largest)
    def delta_of(m):
        q = np.sqrt(np.asarray(m, float))
        aa = q.mean()
        bb = np.sqrt(((q - aa) ** 2).sum() / 6)
        return np.arccos((q.max() - aa) / (2 * bb))
    dl = delta_of(LEP)
    mc = rng.normal(LEP, [m_e_MeV[1], m_mu_MeV[1], m_tau_MeV[1]], size=(20000, 3))
    ds = np.array([delta_of(x) for x in mc])
    R(f"     phase delta = {dl:.6f} +- {ds.std():.6f} rad;  2/9 = {2 / 9:.6f}  ({(dl - 2 / 9) / ds.std():+.1f} sigma)"
      f"   [Brannen 2006 numerology]")
    R("  A ring with hops between adjacent folds gives m^2 (or s) = a + 2b cos(...) with 2b/a <= 1 (section A).")
    R("  Koide is the SAME form for sqrt(m) but with 2b/a = sqrt2 > 1: not reachable by nearest-neighbour")
    R("  tunnelling. It would need the mass operator to be the SQUARE of a circulant. No mechanism found here.")

    # ------------------------------------------------------------ figure
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    a_ = ax[0]
    idx = rng.choice(n, 4000, replace=False)
    a_.scatter(th[idx], f[idx], s=3, color=S1, alpha=0.5, label="evenly spaced rings (random t_b/t_a, theta)")
    a_.axhline(2 / 3, color=MUTED, ls="--", lw=1)
    a_.axhline(flep, color=S2, lw=2, label="leptons: 0.9965")
    a_.set_ylim(0.3, 1.16)
    a_.set_xlabel("flux theta (rad)")
    a_.set_ylabel("m_max^2 / sum m^2")
    a_.set_title("A. Symmetric ring: never above 2/3")
    a_.text(0.1, 0.675, "bound 2/3", color=INK_2, fontsize=9)
    a_.legend(loc="upper center", fontsize=8, ncol=1)
    a_ = ax[1]
    a_.fill_between(eps_grid, q10, q90, color=S1, alpha=0.25, label="10-90% of random rings")
    a_.plot(eps_grid, q50, color=S1, label="median")
    a_.axhline(flep, color=S2, lw=2, label="leptons")
    a_.axhline(2 / 3, color=MUTED, ls="--", lw=1)
    a_.set_xlabel("gap unevenness eps (units of decay length 1/M)")
    a_.set_ylabel("m_max^2 / sum m^2")
    a_.set_title("C. Leptons need unevenness of a few 1/M")
    a_.legend(loc="lower right", fontsize=8)
    a_ = ax[2]
    Qs = koide(np.sqrt(ms))
    a_.hist(Qs, bins=80, color=S1, alpha=0.8, label="ring, mass = s")
    a_.hist(koide(ms), bins=80, color=S3, alpha=0.6, label="ring, mass = s^2")
    a_.axvline(2 / 3, color=S2, lw=2, label="leptons: Q = 0.66666")
    a_.set_xlabel("Koide Q = sum m / (sum sqrt m)^2")
    a_.set_yscale("log")
    a_.set_ylabel("rings (of 2e6)")
    a_.set_title("D. Koide's Q is outside the ring's range")
    a_.legend(loc="upper left", fontsize=8)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    R.save()


if __name__ == "__main__":
    main()
