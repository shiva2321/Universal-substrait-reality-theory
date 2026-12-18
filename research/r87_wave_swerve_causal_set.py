"""
r87 - Do waves on a causal set swerve?  (standalone note: research/E82_waves_on_a_causal_set.md)

Candidate B (E80/E81) is a substrate of points scattered at random in SPACETIME (a causal set): one light cone by symmetry, but
known 'swerves' (random momentum kicks, Dowker-Henson-Sorkin 2004) that E81 could only estimate dimensionally.  Here the question
is put to a wave instead of a particle: take the smeared Benincasa-Dowker d'Alembertian B_eps (Sorkin 2007; Aslanbeigi,
Saravani & Sorkin 2014), sprinkle points at random, and evolve a wave packet with the retarded equation  B_eps phi = 0.

  P0  Exact checks of the operator  (weights sum to 0; the mean of B_eps on a constant is exactly 0 via E[N_n] = ln - psi(n+1);
      the 4D mean on a plane wave equals box-phi once the prefactor sqrt(eps)*4/sqrt(6) is used).
  P1  Noise of one application of B_eps (2D): size vs eps and vs how far back the ancestors are collected (box depth).
  P2  Retarded evolution of a packet (2D): how fast is the wave scrambled?  Growth rate kappa(eps) with seeds.
  P3  Does kappa depend on the wave's wavelength (k0 from 0.015 to 0.48) or on the slab depth t0?
  P4  Where does the scrambled power sit in momentum space?
  P5  Same one-step noise in 3+1 dimensions: does it grow with box depth faster than in 2D?
  P6  What this means for candidate B (labelled guesses).

Units: sprinkling density rho = 1 (so the discreteness length l = 1); eps in (0,1] is the smearing; the nonlocality length is
l_k = l * eps^(-1/d).  Full run: about 20 min on 4 cores (needs numpy, scipy, matplotlib, numba).  Results are cached in
results/r87_wave_swerve_causal_set_data.pkl; `python r87_wave_swerve_causal_set.py --replot` rebuilds text and figure in seconds.
"""
import collections
import math
import os
import pickle
import sys
import time
from multiprocessing import Pool

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_r87")
import matplotlib
import matplotlib.ticker

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from numba import njit
from scipy.integrate import quad
from scipy.special import digamma, kv

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r87_wave_swerve_causal_set"
CACHE = os.path.join(RESULTS, NAME + "_data.pkl")
RHO = 1.0
REPLOT = "--replot" in sys.argv
rep = Report(NAME)

# ----------------------------------------------------------------------------------------------------------------------
#  Core 2D machinery
# ----------------------------------------------------------------------------------------------------------------------


def weights2(eps, nmax):
    """phi(x) = sum_y W[n_y] phi(y) is B_eps phi = 0 in 2D; n_y = number of points between y and x (Sorkin; smeared form)."""
    W = np.zeros(nmax + 1)
    for k in range(nmax + 1):
        a = 2 * (1 - eps) ** k
        b = -4 * k * eps * (1 - eps) ** (k - 1) if k >= 1 else 0.0
        c = k * (k - 1) * eps ** 2 * (1 - eps) ** (k - 2) if k >= 2 else 0.0
        W[k] = eps * (a + b + c)
    return W


@njit(cache=True)
def evolve(t, x, phi, is_init, W, nmax, prune, rho, src, out):
    """For each non-initial point (points sorted by t): out[i] = sum over past points y of W[n_y]*src[y].
    n_y = number of other points z with y < z < i in the causal order, counted with a Fenwick tree."""
    N = len(t)
    u = t - x
    v = t + x
    cu = np.empty(N)
    cv = np.empty(N)
    cj = np.empty(N, np.int64)
    for i in range(N):
        if is_init[i]:
            continue
        m = 0
        ui = u[i]
        vi = v[i]
        for j in range(i):
            du = ui - u[j]
            dv = vi - v[j]
            if du > 0 and dv > 0 and 0.5 * rho * du * dv < prune:
                cu[m] = u[j]
                cv[m] = v[j]
                cj[m] = j
                m += 1
        if m == 0:
            out[i] = 0.0
            continue
        ou = np.argsort(-cu[:m])
        rv = np.argsort(np.argsort(cv[:m]))
        bit = np.zeros(m + 1, np.int64)
        s = 0.0
        ins = 0
        for q in range(m):
            jj = ou[q]
            r = rv[jj]
            c = 0
            k = r + 1
            while k > 0:
                c += bit[k]
                k -= k & (-k)
            n = ins - c
            if n <= nmax:
                s += W[n] * src[cj[jj]]
            k = r + 1
            while k <= m:
                bit[k] += 1
                k += k & (-k)
            ins += 1
        out[i] = s
    return out


def sprinkle_cone(rng, T, t0, sig):
    """Poisson points (density 1) in the trapezoid t in [-t0,T], |x| <= 4 sig + (t + t0): the future of the initial packet support."""
    W0 = 4 * sig
    n = rng.poisson(RHO * (T + t0) * (2 * W0 + (T + t0)))
    t = rng.uniform(-t0, T, n)
    x = rng.uniform(-1, 1, n) * (W0 + (t + t0))
    o = np.argsort(t)
    return t[o], x[o]


def binned(xs, ps, ids, lo, w):
    b = np.floor((xs - lo) / w).astype(int)
    nb = b.max() + 1
    cnt = np.bincount(b, minlength=nb)
    pb = np.bincount(b, weights=ps, minlength=nb)
    ib = np.bincount(b, weights=ids, minlength=nb)
    ok = cnt > 0
    return pb[ok] / cnt[ok], ib[ok] / cnt[ok], cnt[ok]


def job_evolve(args):
    eps, seed, T, t0, k0, sig = args
    rng = np.random.default_rng(7919 * seed + int(eps * 100000) + 13 * t0 + int(k0 * 1000))
    nmax = int(20 / eps)
    prune = nmax + 5 * math.sqrt(nmax) + 10
    W = weights2(eps, nmax)
    t, x = sprinkle_cone(rng, T, t0, sig)
    ideal = np.cos(k0 * (x - t)) * np.exp(-((x - t) ** 2) / (2 * sig ** 2))     # exact right-moving packet
    is_init = t < 0
    phi = np.where(is_init, ideal, 0.0)
    evolve(t, x, phi, is_init, W, nmax, prune, RHO, phi, phi)
    rows = []
    for tf in np.arange(2.0, T, 4.0):
        sel = (t >= tf) & (t < tf + 2)
        xs = x[sel]
        inw = np.abs(xs - tf) < 3 * sig + 30
        xs, ps, ids = xs[inw], phi[sel][inw], ideal[sel][inw]
        a = np.sum(ps * ids) / np.sum(ids ** 2)
        d = ps - a * ids
        spt = math.sqrt(np.mean(d ** 2) / np.mean(ids ** 2))                    # point-level scattered rms / signal rms
        lo = tf - 3 * sig - 30
        pb6, ib6, c6 = binned(xs, ps, ids, lo, 6.0)
        pb12, ib12, c12 = binned(xs, ps, ids, lo, 12.0)
        a6 = np.sum(pb6 * ib6) / np.sum(ib6 ** 2)
        a12 = np.sum(pb12 * ib12) / np.sum(ib12 ** 2)
        v6 = np.mean((pb6 - a6 * ib6) ** 2)
        v12 = np.mean((pb12 - a12 * ib12) ** 2)
        s12 = math.sqrt(v12 / np.mean(ib12 ** 2))                               # coarse-grained (12-wide bins) scattered/signal
        rows.append((tf, a, spt, s12))
    return dict(eps=eps, seed=seed, T=T, t0=t0, k0=k0, sig=sig, N=len(t), rows=np.array(rows))


def job_depth(args):
    """One-step noise of B_eps on phi = 1 (the 'random mass' V = sum_y W[n_y] - 1), versus depth D of the collected past."""
    eps, seed, T = args
    rng = np.random.default_rng(555 + seed + int(eps * 1000))
    nmax = int(20 / eps)
    prune = nmax + 5 * math.sqrt(nmax) + 10
    W = weights2(eps, nmax)
    t, x = sprinkle_cone(rng, T, 0.0, 30.0)
    ones = np.ones(len(t))
    out = np.zeros(len(t))
    evolve(t, x, out, np.zeros(len(t), bool), W, nmax, prune, RHO, ones, out)
    res = []
    for D in (5, 10, 20, 40, 80, 160):
        sel = (t >= D) & (t < D * 1.15) & (np.abs(x) < 40)
        vv = out[sel] - 1.0
        res.append((D, vv.mean(), vv.var(), int(sel.sum())))
    return eps, seed, res


def job_spectrum(args):
    eps, seed = args
    T, t0, k0, sig = 100, 20, 0.12, 30.0
    rng = np.random.default_rng(31 * seed + int(eps * 100000) + 5)
    nmax = int(20 / eps)
    prune = nmax + 5 * math.sqrt(nmax) + 10
    W = weights2(eps, nmax)
    t, x = sprinkle_cone(rng, T, t0, sig)
    ideal = np.cos(k0 * (x - t)) * np.exp(-((x - t) ** 2) / (2 * sig ** 2))
    is_init = t < 0
    phi = np.where(is_init, ideal, 0.0)
    evolve(t, x, phi, is_init, W, nmax, prune, RHO, phi, phi)
    ks = np.linspace(-2.5, 2.5, 501)
    out = []
    for tf in (10, 50, 98):
        sel = (t >= tf) & (t < tf + 2) & (np.abs(x - tf) < 3 * sig + 30)
        xs, ps, ids = x[sel], phi[sel], ideal[sel]
        a = np.sum(ps * ids) / np.sum(ids ** 2)
        d = ps - a * ids
        ph = np.exp(-1j * np.outer(ks, xs))
        Pd = np.abs(ph @ d) ** 2 / len(xs)
        Pi = np.abs(ph @ ids) ** 2 / len(xs)
        out.append((tf, ks, Pd, Pi))
    return eps, seed, out


# ----------------------------------------------------------------------------------------------------------------------
#  3+1 D machinery (one-step only)
# ----------------------------------------------------------------------------------------------------------------------


def f4(n, eps):
    n = np.asarray(n, float)
    e = eps
    return e * (1 - e) ** n * (1 - 9 * e * n / (1 - e) + 8 * e ** 2 * n * (n - 1) / (1 - e) ** 2
                              - 4 * e ** 3 * n * (n - 1) * (n - 2) / (3 * (1 - e) ** 3))


@njit(cache=True)
def counts4(pt, px, py, pz, nmax):
    M = len(pt)
    n = np.zeros(M, np.int64)
    for i in range(M):
        c = 0
        for j in range(M):
            if j == i:
                continue
            dt = pt[j] - pt[i]
            if dt > 0:
                dx = px[j] - px[i]
                dy = py[j] - py[i]
                dz = pz[j] - pz[i]
                if dt * dt > dx * dx + dy * dy + dz * dz:
                    c += 1
                    if c > nmax:
                        break
        n[i] = c
    return n


def sample_past_cone(rng, T):
    N = rng.poisson(RHO * 4 * math.pi / 9 * T ** 4)
    s = T * rng.random(N) ** 0.25
    r = s * rng.random(N) ** (1 / 3.0)
    cth = rng.uniform(-1, 1, N)
    ph = rng.uniform(0, 2 * np.pi, N)
    sth = np.sqrt(1 - cth ** 2)
    return -s, r * sth * np.cos(ph), r * sth * np.sin(ph), r * cth


def job_4d(args):
    eps, T, nseed, seed0 = args
    rng = np.random.default_rng(seed0)
    nmax = int(14 / eps)
    Wt = f4(np.arange(nmax + 1), eps)
    out = np.zeros(nseed)
    for s in range(nseed):
        pt, px, py, pz = sample_past_cone(rng, T)
        n = counts4(pt, px, py, pz, nmax)
        out[s] = np.sum(Wt[n[n <= nmax]]) - 1.0        # bracket of B_eps on phi = 1 (prefactor sqrt(eps)*4/sqrt(6) applied later)
    return out


def ebar4(kap, eps, rho=1.0):
    """Exact mean of the bracket (with prefactor 4/sqrt6) of B_eps on cos(kap z) in 3+1 D, via the hyperboloid integral K_1."""
    def g(tau):
        s = eps * rho * math.pi * tau ** 4 / 24
        return math.exp(-s) * (1 - 9 * s + 8 * s ** 2 - 4 / 3 * s ** 3)

    tmax = (24 * 60 / (rho * math.pi * eps)) ** 0.25
    I, _ = quad(lambda tau: tau ** 3 * g(tau) * 4 * math.pi * kv(1, kap * tau) / (kap * tau), 0, tmax, limit=400, epsabs=1e-13)
    return 4 / math.sqrt(6) * (-1 + rho * eps * I)


# ----------------------------------------------------------------------------------------------------------------------
#  Run (or load) everything
# ----------------------------------------------------------------------------------------------------------------------
EPS_LIST = [0.3, 0.2, 0.14, 0.1, 0.07, 0.05, 0.035, 0.025, 0.018]


def compute():
    D = {}
    t00 = time.time()
    with Pool(4) as p:
        jobs = [(e, s, 160, 20, 0.12, 30.0) for e in EPS_LIST[:7] for s in range(3)]
        jobs += [(e, s, 240, 20, 0.12, 30.0) for e in EPS_LIST[7:] for s in range(3)]
        D["eps_scan"] = p.map(job_evolve, jobs, chunksize=1)
        print(f"[eps scan done {time.time() - t00:.0f}s]", flush=True)
        jobs = []
        for k0, sig in [(0.06, 60.0), (0.24, 30.0), (0.48, 30.0)]:
            jobs += [(0.07, s, 140, 20, k0, sig) for s in range(3)]
        for t0 in (10, 40):
            jobs += [(0.07, s, 140, t0, 0.12, 30.0) for s in range(3)]
        jobs += [(0.07, s, 100, 20, 0.03, 100.0) for s in range(3)]
        jobs += [(0.07, 3, 100, 20, 0.015, 200.0)]
        D["k0_t0_scan"] = p.map(job_evolve, jobs, chunksize=1)
        print(f"[k0/t0 scan done {time.time() - t00:.0f}s]", flush=True)
        D["depth2d"] = p.map(job_depth, [(e, s, 190) for e in (0.3, 0.1, 0.03) for s in range(2)], chunksize=1)
        D["spectrum"] = p.map(job_spectrum, [(0.1, 0), (0.1, 1), (0.05, 0), (0.05, 1)], chunksize=1)
        print(f"[depth/spectrum done {time.time() - t00:.0f}s]", flush=True)
        d4 = {}
        for eps in (0.3, 0.1, 0.03):
            for T in (3, 4.5, 6, 8):
                ns = 800 if T <= 6 else 400
                R = p.map(job_4d, [(eps, T, ns // 4, 77 * int(T * 10) + int(eps * 1000) + i) for i in range(4)])
                v = np.concatenate(R)
                d4[(eps, T)] = (v.mean(), v.std(), len(v))
        D["noise4d"] = d4
        print(f"[4D done {time.time() - t00:.0f}s]", flush=True)
    os.makedirs(RESULTS, exist_ok=True)
    pickle.dump(D, open(CACHE, "wb"))
    return D


if __name__ == "__main__":
    if os.path.exists(CACHE):
        D = pickle.load(open(CACHE, "rb"))
        print("[using cached data; delete the .pkl to recompute]")
    else:
        if REPLOT:
            sys.exit("no cache to replot from")
        D = compute()

    # ------------------------------------------------------------------------------------------------------------------
    rep.section("P0. Exact checks of the operator")
    rep("    2D: sum_n W[n] = 0 exactly, and the mean of 'sum_y W[n_y]' on a constant field is -sum_n W[n] psi(n+1)  (since the expected")
    rep("    number of ancestors with n points between is ln(rho L^2/2) - psi(n+1)); the equation B phi = 0 on phi = 1 needs this to be 1.")
    rep("      eps      sum W          -sum W psi(n+1)")
    for e in (0.5, 0.2, 0.1, 0.05, 0.02):
        W = weights2(e, int(60 / e))
        rep(f"      {e:5.2f}   {W.sum():+.1e}      {-(W * digamma(np.arange(len(W)) + 1)).sum():.12f}")
    rep("    -> exactly 1: the mean of the smeared operator reproduces the ordinary wave operator, at every eps.   [proved]")
    rep("    3+1 D: exact mean of B_eps on cos(kappa z) from the hyperboloid integral (Bessel K1), divided by -kappa^2, for the prefactor 4/sqrt6:")
    rep("      eps    ratio(kappa=0.03)  ratio(kappa=0.1)   ratio * sqrt(eps)  (kappa=0.03)")
    for e in (0.5, 0.3, 0.1, 0.03):
        r1 = ebar4(0.03, e) / (-0.03 ** 2)
        r2 = ebar4(0.1, e) / (-0.1 ** 2)
        rep(f"      {e:4.2f}   {r1:10.4f}         {r2:10.4f}         {r1 * math.sqrt(e):10.4f}")
    rep("    -> the 3+1 D operator with prefactor 4/sqrt6 gives eps^(-1/2) times the wave operator; the right smeared prefactor is")
    rep("       sqrt(eps)*4/sqrt6 (= 4/(sqrt6 l_k^2), l_k = l eps^(-1/4)); the residual 1-2% is the nonlocal form factor ~ (kappa l_k)^2.   [computed]")

    # ------------------------------------------------------------------------------------------------------------------
    rep.section("P1. Noise of one application of B_eps (2D): the 'random mass' V = sum_y W[n_y] - 1 on phi = 1")
    rep("    Collect ancestors out to a depth D back in time; the variance of V (per point) is:")
    by = collections.defaultdict(list)
    for e, s, res in D["depth2d"]:
        by[e].append(res)
    rep("      eps     D=5     D=10    D=20    D=40    D=80    D=160    (mean V over all D within +-0.05: the mean is zero)")
    depth_tab = {}
    for e in sorted(by, reverse=True):
        var = np.mean([[r[2] for r in res] for res in by[e]], axis=0)
        mean_all = np.mean([[r[1] for r in res[1:]] for res in by[e]])
        depth_tab[e] = var
        rep(f"      {e:4.2f}  " + " ".join(f"{v:7.3f}" for v in var) + f"     mean V = {mean_all:+.3f}")
    Ds = np.array([5, 10, 20, 40, 80, 160], float)
    rep("    Growth with depth: slope of Var V against ln D over D = 20..160:")
    for e in sorted(by, reverse=True):
        pf = np.polyfit(np.log(Ds[2:]), depth_tab[e][2:], 1)
        rep(f"      eps={e:4.2f}: Var V = {pf[1]:+.3f} + {pf[0]:.3f} ln D   (Var(160)/Var(20) = {depth_tab[e][5] / depth_tab[e][2]:.2f})")
    es = np.array(sorted(by, reverse=True))
    vD160 = np.array([depth_tab[e][5] for e in es])
    pw = np.polyfit(np.log(es), np.log(vD160), 1)
    rep(f"    Var V(D=160) ~ eps^{pw[0]:.2f};  rms V ~ eps^{pw[0] / 2:.2f}  (noise per point), slowly (log) rising with depth.   [computed]")

    # ------------------------------------------------------------------------------------------------------------------
    rep.section("P2. Retarded evolution of a right-moving packet (k0 = 0.12 l^-1, sigma = 30 l, 3 seeds per eps)")
    rep("    Observable: s(t) = rms of (field - best-fit multiple of the exact packet) / rms of the packet, on a time slab of width 2,")
    rep("    point-level and after averaging in x-bins of width 12 (the two agree: the scrambling is long-wavelength, not UV sampling noise).")
    byE = collections.defaultdict(list)
    for r in D["eps_scan"]:
        byE[r["eps"]].append(r)
    rep("      eps   N points   s(t=2)   s(26)   s(50)   s(98)   s(146)   | kappa [1/l] (fit of ln s over t>=30, mean +- sem)   t_1 [l] (s=1)")
    kap = {}
    for e in EPS_LIST:
        rs = byE[e]
        t = rs[0]["rows"][:, 0]
        m = t >= 30
        s2 = np.mean([r["rows"][:, 3] ** 2 for r in rs], axis=0)
        ks = np.array([np.polyfit(t[m], np.log(r["rows"][m, 3] ** 2), 1)[0] / 2 for r in rs])
        kap[e] = (ks.mean(), ks.std(ddof=1) / math.sqrt(len(ks)))
        sp = np.sqrt(np.mean([r["rows"][:, 2] ** 2 for r in rs], axis=0))
        cross = np.where(np.sqrt(s2) >= 1.0)[0]
        t1 = (t[cross[0]] if len(cross) else float("nan"))
        idx = [0, 6, 12, 24, 36]
        cols = " ".join(f"{sp[i]:7.2f}" if i < len(t) else "      -" for i in idx)
        rep(f"      {e:5.3f} {rs[0]['N']:7d}  {cols}   |  {kap[e][0]:.4f} +- {kap[e][1]:.4f}        {t1:6.0f}")
    es = np.array(EPS_LIST)
    ka = np.array([kap[e][0] for e in es])
    ke = np.array([max(kap[e][1], 0.1 * kap[e][0]) for e in es])
    sel = es <= 0.2
    X = np.log(es[sel])
    Y = np.log(ka[sel])
    wt = 1 / (ke[sel] / ka[sel]) ** 2
    A = np.vstack([X, np.ones_like(X)]).T
    cov = np.linalg.inv(A.T @ (A * wt[:, None]))
    sol = cov @ (A.T @ (wt * Y))
    p_exp, lnA = sol
    rep(f"    Power-law fit kappa = A eps^p over eps <= 0.2:  p = {p_exp:.2f} +- {math.sqrt(cov[0, 0]):.2f},  A = {math.exp(lnA):.2f}")
    p15 = 1.5
    A15 = float(np.exp(np.sum(wt * (Y - p15 * X)) / np.sum(wt)))
    rep(f"    With p fixed to 1.5:  kappa = {A15:.2f} eps^1.5  (per l).  The wave amplitude e-folds in 1/kappa; energy in 1/(2 kappa).   [computed]")
    rep("    The projection of the field onto the exact packet stays near 1: the packet is not amplified, the field AROUND it grows.")

    # ------------------------------------------------------------------------------------------------------------------
    rep.section("P3. Does the growth rate depend on the wavelength of the wave, or on the slab depth t0?   (eps = 0.07)")
    groups = collections.defaultdict(list)
    for r in D["k0_t0_scan"]:
        groups[(r["k0"], r["t0"])].append(r)
    groups[(0.12, 20)] = byE[0.07]
    rep("      k0 [1/l]   wavelength   sigma   t0    kappa (mean +- sem, 3-4 seeds)")
    k0tab = []
    for key in sorted(groups):
        g = groups[key]
        t = g[0]["rows"][:, 0]
        m = t >= 30
        ks = np.array([np.polyfit(t[m], np.log(r["rows"][m, 3] ** 2), 1)[0] / 2 for r in g])
        sem = ks.std(ddof=1) / math.sqrt(len(ks)) if len(ks) > 1 else float("nan")
        rep(f"      {key[0]:6.3f}     {2 * math.pi / key[0]:7.0f}   {g[0]['sig']:5.0f}  {key[1]:3d}    {ks.mean():.4f} +- " + (f"{sem:.4f}" if len(ks) > 1 else "n/a (1 seed)"))
        k0tab.append((key[0], key[1], ks.mean(), sem if len(ks) > 1 else 0.0))
    kk = [(a, c) for a, b, c, d in k0tab if b == 20]
    rep(f"    Over a factor {max(a for a, _ in kk) / min(a for a, _ in kk):.0f} in wavenumber (t0 = 20) kappa varies between {min(c for _, c in kk):.3f} and {max(c for _, c in kk):.3f}:")
    rep("    no sign of switching off for long waves (if anything it rises slowly, like a log).  Slab depth t0 10 -> 40 changes it by ~1.5x (log-like).   [computed]")

    # ------------------------------------------------------------------------------------------------------------------
    rep.section("P4. Where does the scrambled power sit in momentum space?  (k0 = 0.12; NUDFT of the field minus packet on a time slab)")
    rep("      eps  seed  t     excess power in |k|<0.5 / total(|k|<2)   within 0.1 of k0   peak k   mean k   width")
    spec_summary = []
    for eps, seed, out in D["spectrum"]:
        for tf, ks_, Pd, Pi in out:
            floor = np.mean(Pd[np.abs(ks_) > 2.0])
            ex = Pd - floor
            tot = np.sum(ex[np.abs(ks_) <= 2.0])
            low = np.sum(ex[np.abs(ks_) <= 0.5])
            near = np.sum(ex[np.abs(ks_ - 0.12) <= 0.1])
            msk = np.abs(ks_) <= 0.6
            kmean = np.sum(ks_ * ex * msk) / np.sum(ex * msk)
            kw2 = np.sum((ks_ - kmean) ** 2 * ex * msk) / np.sum(ex * msk)
            kw = math.sqrt(kw2) if kw2 > 0 else float("nan")
            pk = ks_[np.argmax(np.where(msk, Pd, 0))]
            spec_summary.append((eps, seed, tf, low / tot, near / tot, pk, kmean, kw))
            rep(f"      {eps:4.2f}  {seed}   {tf:3d}   {low / tot:6.2f}                          {near / tot:5.2f}            {pk:+.2f}    {kmean:+.2f}    {kw:.2f}")
    sm = np.array([s[3:] for s in spec_summary])
    rep("    (fractions slightly above 1 come from the white-floor subtraction; the 'width' is nan when that subtraction leaves a negative second moment.)")
    rep(f"    Median: {np.nanmedian(sm[:, 0]) * 100:.0f}% of the scrambled power lies in |k| < 0.5 (the packet's own k0 = 0.12), {np.nanmedian(sm[:, 1]) * 100:.0f}% within 0.1 of k0;")
    rep(f"    it is centred on k ~ 0 (mean k = {np.nanmean(sm[:, 3]):+.2f}), width ~ {np.nanmedian(sm[:, 4]):.2f}.  So the packet's power leaks into a random")
    rep("    long-wavelength field, not into a shifted copy of the packet.  In swerve language: <dk> = 0, <dk^2> grows; no preferred direction.   [computed]")

    # ------------------------------------------------------------------------------------------------------------------
    rep.section("P5. The same one-step noise in 3+1 dimensions (phi = 1, bracket of B_eps, ancestors collected out to depth T)")
    rep("      eps    T=3      T=4.5    T=6      T=8     (std of the bracket; mean is 0 once T > ~4 l_k)       std ~ T^a (T=4.5..8)")
    t4 = (3, 4.5, 6, 8)
    sd4 = {}
    for e in (0.3, 0.1, 0.03):
        sd = np.array([D["noise4d"][(e, T)][1] for T in t4])
        sd4[e] = sd
        a_ = np.polyfit(np.log(t4[1:]), np.log(sd[1:]), 1)[0]
        rep(f"      {e:4.2f}  " + " ".join(f"{v:7.3f}" for v in sd) + f"                                    a = {a_:.2f}")
    rep("    B_eps noise rms = sqrt(eps) * 4/sqrt6 * std:")
    ratio = []
    for e in (0.3, 0.1, 0.03):
        nb = math.sqrt(e) * 4 / math.sqrt(6) * sd4[e]
        ratio.append(nb[3] / (e ** 1.5 * 8))
        rep(f"      eps={e:4.2f}:  " + " ".join(f"{v:7.3f}" for v in nb) + f"     noise/(eps^1.5 T) at T=8: {ratio[-1]:.1f}")
    rep(f"    So in 3+1 D the point noise rises as a POWER of the depth, std ~ T^{np.mean([np.polyfit(np.log(t4[1:]), np.log(sd4[e][1:]), 1)[0] for e in sd4]):.1f} over T = 4.5..8 (a straight T^1 is the large-T expectation; the range is too short to separate them),")
    rep(f"    against ln-like growth in 2D (variance x1.6 for 8x the depth).  At T = 8 the B_eps noise is {np.mean(ratio):.0f} eps^1.5 (T/l) l^-2 (13-15 for all three eps).")
    rep("    Cause: ancestors that sit near the light cone far away are infinitely many in a Lorentz-invariant sprinkling (infinite valency,")
    rep("    Bombelli-Lee-Meyer-Sorkin 1987); their number grows like the hyperbolic volume ~ e^((d-2) eta), a power of the depth in 3+1 D, only ln in 2D.   [computed + known]")

    # ------------------------------------------------------------------------------------------------------------------
    rep.section("P6. What this means for candidate B  (every line here is a [guess]: it extends a 2D toy to the real world)")
    c_m = 299792458.0
    lP = 1.616255e-35
    T_univ = 13.8e9 * 3.156e7 * c_m / lP        # Hubble-ish travel length in Planck lengths
    rep(f"    Travel length 13.8 Gyr = {T_univ:.1e} l_P.  If the discreteness length is l = l_P and the 2D toy law kappa = {A15:.2f} eps^1.5 / l held:")
    rep("      require 2 kappa T <~ 1 (energy of a wave must not grow by more than ~e over the age of the Universe):")
    eps_need = (1 / (2 * A15 * T_univ)) ** (1 / 1.5)
    lk_2d = lP * eps_need ** -0.5
    rep(f"      eps <~ {eps_need:.1e}   ->  l_k = l eps^(-1/2) >~ {lk_2d / lP:.1e} l_P = {lk_2d:.1e} m")
    rep("    A nonlocal d'Alembertian with l_k that long changes propagation at energies ~ hbar c / l_k:")
    for lk in (lk_2d, 1e-19, 1e-17):
        rep(f"      l_k = {lk:.1e} m  ->  E ~ {1.97327e-7 / lk:.2e} eV")
    rep(f"    Collider-type tests of locality reach ~TeV (l_k <~ 2e-19 m).  The toy needs l_k >~ {lk_2d / 2e-19:.0e} times that.   [guess: 2D toy, retarded B eps phi = 0]")
    rep("    Same exercise with the 3+1 D point noise, taking std linear in T (over-strict: in the 2D toy the evolution is far milder than 'noise > signal at a point'):")
    for lab_, k_inv in [("visible light (500 nm)", 5e-7 / (2 * math.pi)), ("1 TeV gamma ray", 1.97327e-7 / 1e12)]:
        k_l = lP / k_inv
        # point noise ~ R eps^1.5 T l^-2 must be < k^2:  R (l/l_k)^6 (T/l) < (k l)^2   ->  l_k > l (R T/l / (k l)^2)^(1/6)
        lk4 = lP * (np.mean(ratio) * T_univ / k_l ** 2) ** (1 / 6)
        rep(f"      {lab_:24s}: l_k >~ {lk4:.1e} m")
    rep("    [guess] Either way the smearing scale l_k must be many orders longer than the Planck length (the spacing), i.e. candidate B also needs one")
    rep("    large dimensionless ratio (l_k / l_P ~ 1e20 in the toy), comparable in size to the 1e-23 species tuning of candidate A (E80).")
    rep("    What is NOT shown here: a 3+1 D evolution (too big for this container), other regularisations, particles rather than waves,")
    rep("    gauge (derivative-coupled) fields, where a constant field is pure gauge and the k ~ 0 growth seen here may not appear.")

    # ------------------------------------------------------------------------------------------------------------------
    style(plt)
    fig, axs = plt.subplots(2, 3, figsize=(15.5, 8.6))
    # (a) s(t)
    ax = axs[0, 0]
    for e, col in [(0.2, S2), (0.07, S1), (0.03 if 0.03 in byE else 0.035, S3)]:
        rs = byE[e]
        t = rs[0]["rows"][:, 0]
        s = np.sqrt(np.mean([r["rows"][:, 3] ** 2 for r in rs], axis=0))
        ax.semilogy(t, s, color=col, label=f"eps = {e}")
    ax.axhline(1, color=MUTED, lw=1, ls="--")
    ax.set_xlabel("time t  [l]")
    ax.set_ylabel("scrambled part / packet  (coarse-grained)")
    ax.set_title("(a) The wave is scrambled, exponentially")
    ax.legend(loc="upper left")
    # (b) kappa vs eps
    ax = axs[0, 1]
    ax.errorbar(es, ka, yerr=[kap[e][1] for e in es], fmt="o", color=S1, label="measured (3 seeds)")
    xx = np.logspace(math.log10(0.015), math.log10(0.35), 50)
    ax.plot(xx, A15 * xx ** 1.5, color=S2, label=f"{A15:.2f} eps^1.5")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("smearing eps  (nonlocality length l_k = l / sqrt(eps))")
    ax.set_ylabel("growth rate kappa  [1/l]")
    ax.set_xticks([0.02, 0.05, 0.1, 0.2])
    ax.set_xticklabels(["0.02", "0.05", "0.1", "0.2"])
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_title("(b) Rate falls as eps^1.5, never to zero")
    ax.legend(loc="upper left")
    # (c) kappa vs k0
    ax = axs[0, 2]
    kk = sorted([(a, c, d) for a, b, c, d in k0tab if b == 20])
    ax.errorbar([a for a, _, _ in kk], [c for _, c, _ in kk], yerr=[d for _, _, d in kk], fmt="o-", color=S1)
    ax.set_xscale("log")
    ax.set_ylim(0, 0.05)
    ax.set_xlabel("wavenumber of the wave k0  [1/l]")
    ax.set_ylabel("growth rate kappa  [1/l]")
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_xticks([0.02, 0.05, 0.1, 0.2, 0.5])
    ax.set_xticklabels(["0.02", "0.05", "0.1", "0.2", "0.5"])
    ax.set_title("(c) Does not switch off for long waves (eps = 0.07)")
    # (d) spectrum
    ax = axs[1, 0]
    eps_, seed_, out = D["spectrum"][0]
    tf, ks_, Pd, Pi = out[1]
    fl = np.mean(Pd[np.abs(ks_) > 2.0])
    msk = np.abs(ks_) <= 1.0
    ax.semilogy(ks_[msk], Pi[msk] / Pi.max(), color=S1, label="exact packet")
    ax.semilogy(ks_[msk], np.maximum(Pd[msk] - fl, 1e-4 * Pd.max()) / Pd.max(), color=S2, label=f"scrambled part (t = {tf}, eps = {eps_})")
    ax.set_ylim(1e-4, 3)
    ax.axvline(0.12, color=MUTED, lw=1, ls="--")
    ax.set_xlabel("wavenumber k  [1/l]")
    ax.set_ylabel("power (each curve scaled to its own peak)")
    ax.set_title("(d) Scrambled power sits at long wavelengths")
    ax.legend(loc="upper right", fontsize=8)
    # (e) 2D variance vs depth
    ax = axs[1, 1]
    for e, col in [(0.3, S2), (0.1, S1), (0.03, S3)]:
        ax.loglog(Ds, depth_tab[e], "o-", color=col, label=f"2D, eps = {e}")
    ax.set_xlabel("depth D of past collected  [l]")
    ax.set_ylabel("Var of V = sum W - 1")
    ax.set_title("(e) 2D: variance rises like ln D")
    ax.legend(loc="lower right")
    # (f) 4D std vs T
    ax = axs[1, 2]
    for e, col in [(0.3, S2), (0.1, S1), (0.03, S3)]:
        ax.loglog(t4, sd4[e], "o-", color=col, label=f"3+1D, eps = {e}")
    ax.loglog(t4, 0.6 * np.array(t4) ** 1.3, color=MUTED, ls="--", lw=1, label="power T^1.3 (guide)")
    ax.set_xlabel("depth T of past collected  [l]")
    ax.set_ylabel("std of the bracket")
    ax.set_xticks([3, 4.5, 6, 8])
    ax.set_xticklabels(["3", "4.5", "6", "8"])
    ax.set_title("(f) 3+1D: std rises as a power of T")
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.legend(loc="lower right")
    fig.suptitle("r87: waves on a causal set (smeared Benincasa-Dowker operator, retarded evolution)", fontweight="bold")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    rep.save()
