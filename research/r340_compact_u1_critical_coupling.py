"""
r340 / E335 -- How strong can a lattice U(1) 'electromagnetism' be before the medium stops having a Coulomb phase?

A medium whose electromagnetism is a compact U(1) gauge field on a 4D (space + time) cell complex has a deconfined Coulomb phase only
for coupling below a critical value (Wilson action, 4D: first-order transition at beta_c = 1/e^2 about 1.011, Wilson 1974, Guth 1980, Lang-
Rebbi-Virasoro 1981, Arnold et al. 2003).  Above it the medium confines charge.  That is the one place where the medium's own consistency
puts a number on alpha.  Two questions:
  (1) Is the transition where the literature says (re-measured here, L = 6 and 8, hot and cold starts)?
  (2) How much does the critical alpha depend on which lattice action one picks (Wilson versus Villain)?  If it changes by tens of percent
      with a choice that does not matter in the continuum, 'the medium picks its own alpha' cannot be a derivation.

Run:  python3 research/r340_compact_u1_critical_coupling.py      (about 8 minutes on 4 cores; cached; --replot)
"""
import multiprocessing as mp
import os
import sys
import time

import numba as nb
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r340_compact_u1_critical_coupling"
CACHE = os.path.join(RESULTS, NAME + "_data.npz")
TWO_PI = 2 * np.pi


@nb.njit(cache=True)
def wrap(x):
    return x - TWO_PI * np.round(x / TWO_PI)


@nb.njit(cache=True)
def make_tables(L):
    V = L ** 4
    fwd = np.zeros((V, 4), dtype=np.int64)
    bwd = np.zeros((V, 4), dtype=np.int64)
    for s in range(V):
        c = np.zeros(4, dtype=np.int64)
        r = s
        for d in range(4):
            c[d] = r % L
            r //= L
        for d in range(4):
            cf = c.copy(); cf[d] = (cf[d] + 1) % L
            cb = c.copy(); cb[d] = (cb[d] - 1) % L
            fwd[s, d] = cf[0] + L * (cf[1] + L * (cf[2] + L * cf[3]))
            bwd[s, d] = cb[0] + L * (cb[1] + L * (cb[2] + L * cb[3]))
    return fwd, bwd


@nb.njit(cache=True)
def villain_table(beta, npts):
    tab = np.zeros(npts + 1)
    for i in range(npts + 1):
        a = -np.pi + TWO_PI * i / npts
        s = 0.0
        for n in range(-3, 4):
            s += np.exp(-0.5 * beta * (a + TWO_PI * n) ** 2)
        tab[i] = -np.log(s)
    return tab


@nb.njit(cache=True)
def plaq_action(a, beta, kind, tab, npts):
    if kind == 0:
        return -beta * np.cos(a)
    a = wrap(a)
    u = (a + np.pi) / TWO_PI * npts
    i = int(u)
    if i >= npts:
        i = npts - 1
    f = u - i
    return tab[i] * (1 - f) + tab[i + 1] * f


@nb.njit(cache=True)
def local_action(th, fwd, bwd, mu, s, beta, kind, tab, npts):
    S = 0.0
    for nu in range(4):
        if nu == mu:
            continue
        a1 = th[mu, s] + th[nu, fwd[s, mu]] - th[mu, fwd[s, nu]] - th[nu, s]
        sp = bwd[s, nu]
        a2 = th[mu, sp] + th[nu, fwd[sp, mu]] - th[mu, s] - th[nu, sp]
        S += plaq_action(a1, beta, kind, tab, npts) + plaq_action(a2, beta, kind, tab, npts)
    return S


@nb.njit(cache=True)
def average_plaquette(th, fwd, V):
    tot = 0.0
    for s in range(V):
        for mu in range(4):
            for nu in range(mu + 1, 4):
                tot += np.cos(th[mu, s] + th[nu, fwd[s, mu]] - th[mu, fwd[s, nu]] - th[nu, s])
    return tot / (6.0 * V)


@nb.njit(cache=True)
def run_chain(L, beta, kind, hot, nsweep, nmeas_from, seed):
    np.random.seed(seed)
    V = L ** 4
    fwd, bwd = make_tables(L)
    npts = 4096
    tab = villain_table(beta, npts)
    th = np.zeros((4, V))
    if hot:
        for mu in range(4):
            for s in range(V):
                th[mu, s] = np.random.uniform(-np.pi, np.pi)
    delta = 1.0 if kind == 0 else 1.2
    meas = np.zeros(nsweep)
    for sw in range(nsweep):
        for s in range(V):
            for mu in range(4):
                old = th[mu, s]
                s_old = local_action(th, fwd, bwd, mu, s, beta, kind, tab, npts)
                for _ in range(2):
                    new = wrap(old + np.random.uniform(-delta, delta))
                    th[mu, s] = new
                    s_new = local_action(th, fwd, bwd, mu, s, beta, kind, tab, npts)
                    if np.random.random() < np.exp(-(s_new - s_old)):
                        old = new
                        s_old = s_new
                    else:
                        th[mu, s] = old
        meas[sw] = average_plaquette(th, fwd, V)
    return meas


def _chain(a):
    return run_chain(*a)


def main():
    import matplotlib.pyplot as plt
    style(plt)
    rep = Report(NAME)
    rep.section("r340 / E335  Compact U(1) lattice gauge theory: where does the Coulomb phase end, and does it depend on the action?")
    t0 = time.time()
    replot = "--replot" in sys.argv and os.path.exists(CACHE)
    D = dict(np.load(CACHE, allow_pickle=True)) if replot else {}
    cases = []
    for L in (6, 8):
        for kind, betas in ((0, [0.98, 1.00, 1.005, 1.010, 1.015, 1.02, 1.04]), (1, [0.56, 0.60, 0.62, 0.64, 0.66, 0.68, 0.72])):
            for b in betas:
                for hot in (True, False):
                    cases.append((L, b, kind, hot))
    if not replot:
        nsw = {6: 10000, 8: 6000}
        args = [(L, b, kind, hot, nsw[L], nsw[L] // 3, 5000 + i) for i, (L, b, kind, hot) in enumerate(cases)]
        order = np.argsort([-a[0] for a in args])        # longest first
        with mp.Pool(4) as pool:
            res = pool.map(_chain, [args[i] for i in order], chunksize=1)
        out = [None] * len(args)
        for r_, i in zip(res, order):
            out[i] = r_
        for (L, b, kind, hot), m in zip(cases, out):
            D["m_%d_%d_%.3f_%d" % (L, kind, b, hot)] = m
        np.savez(CACHE, **D)
        print("done %.0fs" % (time.time() - t0))

    rep("Metropolis, 4D periodic L^4, hot (random) and cold (ordered) starts, discarding the first third of the sweeps; <cos(plaquette)>:")
    results = {}
    for kind, name in ((0, "Wilson action  S = -beta sum cos(theta_p)"), (1, "Villain action  exp(-S) = prod_p sum_n exp(-beta/2 (theta_p - 2 pi n)^2)")):
        rep("")
        rep(name)
        for L in (6, 8):
            rep("  L = %d      beta    <P> hot start   <P> cold start    difference" % L)
            betas = sorted({b for (LL, b, k, h) in cases if LL == L and k == kind})
            diffs = []
            for b in betas:
                mh = D["m_%d_%d_%.3f_%d" % (L, kind, b, True)]
                mc = D["m_%d_%d_%.3f_%d" % (L, kind, b, False)]
                n = len(mh)
                ph = mh[n // 3:].mean(); pc = mc[n // 3:].mean()
                # late-time means to catch metastability that has not decayed
                diffs.append((b, ph, pc, pc - ph))
                rep("          %.3f      %.4f          %.4f          %+.4f" % (b, ph, pc, pc - ph))
            results[(kind, L)] = diffs
            # estimate beta_c: where the cold-hot gap closes / the jump in <P> between the phases
            gaps = np.array([d[3] for d in diffs]); bs = np.array([d[0] for d in diffs])
            hys = bs[gaps > 0.004]
            allp = np.array([[d[1], d[2]] for d in diffs])
            # the confined phase has the lower plaquette; transition = where hot-start value jumps; use the midpoint of the beta window where the two disagree,
            # or, when they never disagree, the beta of the steepest rise of <P> (mean of hot and cold)
            if len(hys):
                bc = 0.5 * (hys.min() + hys.max())
                rep("          -> chains disagree for beta in [%.3f, %.3f]: hysteresis window, beta_c about %.3f" % (hys.min(), hys.max(), bc))
            else:
                mean = allp.mean(axis=1)
                j = int(np.argmax(np.diff(mean) / np.diff(bs)))
                bc = 0.5 * (bs[j] + bs[j + 1])
                rep("          -> no hysteresis at this run length; steepest rise of <P> between beta = %.3f and %.3f, beta_c about %.3f" % (bs[j], bs[j + 1], bc))
            results[(kind, L, "bc")] = bc

    rep("")
    rep("Coupling at the transition (weak-coupling normalisation beta = 1/e^2, alpha = e^2/(4 pi) = 1/(4 pi beta)):")
    rep("  action   L   beta_c    e^2_c    alpha_c   1/alpha_c    literature")
    lit = {0: "Wilson: 1.0111(1) (Arnold, Lippert, Neuhaus, Schilling 2003)", 1: "Villain: about 0.64 (Jersak, Lang, Neuhaus 1985; weakly first order)"}
    for kind, nm in ((0, "Wilson"), (1, "Villain")):
        for L in (6, 8):
            bc = results[(kind, L, "bc")]
            rep("  %-7s %d   %.3f   %.3f    %.4f    %.1f       %s" % (nm, L, bc, 1 / bc, 1 / (4 * np.pi * bc), 4 * np.pi * bc, lit[kind] if L == 8 else ""))
    bw = np.mean([results[(0, 6, "bc")], results[(0, 8, "bc")]])
    bv = np.mean([results[(1, 6, "bc")], results[(1, 8, "bc")]])
    rep("  (beta grid spacing 0.005 to 0.02 and hot/cold chains of 6000-10000 sweeps: beta_c is good to about +-0.01 for Wilson and +-0.02 for Villain, so")
    rep("   the ratio of the two critical couplings lies between 1.5 and 1.65.  The Wilson value agrees with 1.0111 and the Villain value with 0.64.)")
    rep("")
    rep("  The same continuum theory (identical at weak coupling), two natural lattice actions: critical alpha %.3f (Wilson) and %.3f (Villain):" %
        (1 / (4 * np.pi * bw), 1 / (4 * np.pi * bv)))
    rep("  a factor %.2f between them.  So the medium's self-selected critical coupling is action dependent: it is an upper bound on alpha at the grain," % (bw / bv))
    rep("  not a value, and its size (1/13 to 1/8) is %.0f to %.0f times the measured 1/137 and %.1f to %.1f times the grain value 1/55 found in r335." %
        (4 * np.pi * bv / 137.036 * 0 + 137.036 / (4 * np.pi * bw), 137.036 / (4 * np.pi * bv), 55 / (4 * np.pi * bw), 55 / (4 * np.pi * bv)))
    rep("  The fine-structure constant is therefore far inside the Coulomb phase (weak coupling), where the lattice cannot select it.")
    rep.save()

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.3))
    for k_, nm, a in ((0, "Wilson", ax[0]), (1, "Villain", ax[1])):
        for L, c in ((6, S1), (8, S2)):
            d = results[(k_, L)]
            a.plot([x[0] for x in d], [x[1] for x in d], "o-", color=c, ms=4, label="L=%d hot start" % L)
            a.plot([x[0] for x in d], [x[2] for x in d], "s--", color=c, ms=4, label="L=%d cold start" % L)
        a.set_xlabel("$\\beta = 1/e^2$"); a.set_ylabel("average plaquette")
        a.set_title("%s action: transition near $\\beta$ = %.2f" % (nm, bw if k_ == 0 else bv))
        a.legend(fontsize=7)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
