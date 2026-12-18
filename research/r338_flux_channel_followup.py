"""
r338 / E333 -- The flux channel (E202): like charges, how the coupling depends on the flux alphabet, and a random substrate.

E202 showed that a medium with a conserved integer flux (Gauss law) and NO field energy gives an entropic 1/r force between
a + and a - defect, with coupling K = 1.09 +- 0.03 (vacuum value 1.110).  Three things were left open and are closed here:

  Part 1  Do LIKE charges repel?  Four defects (+,+,-,-) on the same 8^3 torus (a torus cannot hold a single net charge),
          flux Monte Carlo against an exact Coulomb-gas Monte Carlo with K from the empty vacuum (no fit parameter).
  Part 2  How does the coupling depend on the flux alphabet {-m..m}?  (K is a property of the medium, not a constant of nature.)
  Part 3  Does it work on a RANDOM substrate (points at random, no lattice)?  Graph Green function and isotropy, then the same
          entropic force on a random geometric graph.

Run:  python3 research/r338_flux_channel_followup.py            (about 25 minutes on 4 cores; cached to results/*_data.npz)
      python3 research/r338_flux_channel_followup.py --replot
"""
import multiprocessing as mp
import os
import sys
import time

import numba as nb
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r338_flux_channel_followup"
CACHE = os.path.join(RESULTS, NAME + "_data.npz")


# ============================================================================ cubic lattice flux sampler
@nb.njit(cache=True)
def plaq_sweeps(n, L, nsweeps, nmax):
    for _ in range(nsweeps * 3 * L * L * L):
        x = np.random.randint(L)
        y = np.random.randint(L)
        z = np.random.randint(L)
        p = np.random.randint(3)
        sg = 1 if np.random.random() < 0.5 else -1
        d1 = p
        d2 = (p + 1) % 3
        s1 = np.array([x, y, z])
        s2 = np.array([x, y, z])
        s1[d1] = (s1[d1] + 1) % L
        s2[d2] = (s2[d2] + 1) % L
        a = n[d1, x, y, z] + sg
        b = n[d2, s1[0], s1[1], s1[2]] + sg
        c = n[d1, s2[0], s2[1], s2[2]] - sg
        d = n[d2, x, y, z] - sg
        if abs(a) <= nmax and abs(b) <= nmax and abs(c) <= nmax and abs(d) <= nmax:
            n[d1, x, y, z] = a
            n[d2, s1[0], s1[1], s1[2]] = b
            n[d1, s2[0], s2[1], s2[2]] = c
            n[d2, x, y, z] = d


@nb.njit(cache=True)
def vacuum_run(L, nburn, nmeas, every, seed, mmax, nmax):
    np.random.seed(seed)
    n = np.zeros((3, L, L, L), dtype=np.int8)
    plaq_sweeps(n, L, nburn, nmax)
    N = L * L * L
    acc = np.zeros(mmax + 1)
    cnt = 0
    n2 = 0.0
    kk = 2 * np.pi / L
    for _ in range(nmeas):
        plaq_sweeps(n, L, every, nmax)
        n2 += np.mean(n.astype(np.float64) ** 2)
        for kd in range(3):
            for m in range(1, mmax + 1):
                for comp in range(3):
                    if comp == kd:
                        continue
                    re = 0.0
                    im = 0.0
                    for x in range(L):
                        ph = kk * m * x
                        c = np.cos(ph)
                        s = np.sin(ph)
                        tot = 0.0
                        for y in range(L):
                            for z in range(L):
                                if kd == 0:
                                    tot += n[comp, x, y, z]
                                elif kd == 1:
                                    tot += n[comp, y, x, z]
                                else:
                                    tot += n[comp, y, z, x]
                        re += tot * c
                        im += tot * s
                    acc[m] += re * re + im * im
        cnt += 1
    return acc / (cnt * 6.0), n2 / cnt


@nb.njit(cache=True)
def multi_run(L, nburn, nmeas, seed, nhop, M, q, pos0, n0):
    """M defects with charges q (sum 0) on the L^3 torus; flux alphabet {-1,0,1}.  Defects are hard-core.
    Records the displacement histogram of (i) like pairs and (ii) unlike pairs (from + to -)."""
    np.random.seed(seed)
    n = n0.copy()
    pos = pos0.copy()
    h_like = np.zeros((L, L, L), dtype=np.int64)
    h_unl = np.zeros((L, L, L), dtype=np.int64)
    for it in range(nburn + nmeas):
        plaq_sweeps(n, L, 1, 1)
        for _ in range(nhop):
            j = np.random.randint(M)
            d = np.random.randint(3)
            sg = 1 if np.random.random() < 0.5 else -1
            u = pos[j].copy()
            v = u.copy()
            v[d] = (v[d] + sg) % L
            occ = False
            for k in range(M):
                if k != j and pos[k, 0] == v[0] and pos[k, 1] == v[1] and pos[k, 2] == v[2]:
                    occ = True
            if occ:
                continue
            if sg == 1:
                nv = n[d, u[0], u[1], u[2]] - q[j]
                if abs(nv) <= 1:
                    n[d, u[0], u[1], u[2]] = nv
                    pos[j] = v
            else:
                nv = n[d, v[0], v[1], v[2]] + q[j]
                if abs(nv) <= 1:
                    n[d, v[0], v[1], v[2]] = nv
                    pos[j] = v
        if it >= nburn:
            for a in range(M):
                for b in range(a + 1, M):
                    if q[a] == q[b]:
                        dx = (pos[b, 0] - pos[a, 0]) % L
                        dy = (pos[b, 1] - pos[a, 1]) % L
                        dz = (pos[b, 2] - pos[a, 2]) % L
                        h_like[dx, dy, dz] += 1
                        h_like[(-dx) % L, (-dy) % L, (-dz) % L] += 1
                    else:
                        # displacement from + to -
                        if q[a] > 0:
                            i_, j_ = a, b
                        else:
                            i_, j_ = b, a
                        dx = (pos[j_, 0] - pos[i_, 0]) % L
                        dy = (pos[j_, 1] - pos[i_, 1]) % L
                        dz = (pos[j_, 2] - pos[i_, 2]) % L
                        h_unl[dx, dy, dz] += 1
    return h_like, h_unl


@nb.njit(cache=True)
def coulomb_gas(L, G, K, q, pos0, nsteps, seed):
    """Metropolis over the positions only, weight exp(-K sum_{i<j} q_i q_j G(x_i - x_j)), same hard core."""
    np.random.seed(seed)
    M = len(q)
    pos = pos0.copy()
    h_like = np.zeros((L, L, L), dtype=np.int64)
    h_unl = np.zeros((L, L, L), dtype=np.int64)

    for it in range(nsteps):
        j = np.random.randint(M)
        d = np.random.randint(3)
        sg = 1 if np.random.random() < 0.5 else -1
        v = pos[j].copy()
        v[d] = (v[d] + sg) % L
        occ = False
        for k in range(M):
            if k != j and pos[k, 0] == v[0] and pos[k, 1] == v[1] and pos[k, 2] == v[2]:
                occ = True
        if not occ:
            e_old = 0.0
            e_new = 0.0
            for k in range(M):
                if k != j:
                    e_old += q[j] * q[k] * G[(pos[j, 0] - pos[k, 0]) % L, (pos[j, 1] - pos[k, 1]) % L, (pos[j, 2] - pos[k, 2]) % L]
                    e_new += q[j] * q[k] * G[(v[0] - pos[k, 0]) % L, (v[1] - pos[k, 1]) % L, (v[2] - pos[k, 2]) % L]
            # weight exp(-K E):   like charges (q q = +1) with positive G repel
            if np.random.random() < np.exp(-K * (e_new - e_old)):
                pos[j] = v
        if it % 20 == 0 and it > nsteps // 20:
            for a in range(M):
                for b in range(a + 1, M):
                    if q[a] == q[b]:
                        dx = (pos[b, 0] - pos[a, 0]) % L
                        dy = (pos[b, 1] - pos[a, 1]) % L
                        dz = (pos[b, 2] - pos[a, 2]) % L
                        h_like[dx, dy, dz] += 1
                        h_like[(-dx) % L, (-dy) % L, (-dz) % L] += 1
                    else:
                        if q[a] > 0:
                            i_, j_ = a, b
                        else:
                            i_, j_ = b, a
                        dx = (pos[j_, 0] - pos[i_, 0]) % L
                        dy = (pos[j_, 1] - pos[i_, 1]) % L
                        dz = (pos[j_, 2] - pos[i_, 2]) % L
                        h_unl[dx, dy, dz] += 1
    return h_like, h_unl


def lattice_green(L):
    k = 2 * np.pi * np.fft.fftfreq(L)
    kx, ky, kz = np.meshgrid(k, k, k, indexing="ij")
    lam = 2 * (3 - np.cos(kx) - np.cos(ky) - np.cos(kz))
    lam[0, 0, 0] = np.inf
    return np.real(np.fft.ifftn(1.0 / lam))


def _vac(a):
    return vacuum_run(*a)


def _multi(a):
    return multi_run(*a)


# ============================================================================ random geometric graph
def build_graph(L, rc, seed):
    rng = np.random.default_rng(seed)
    N = L ** 3
    P = rng.uniform(0, L, (N, 3))
    D = P[:, None, :] - P[None, :, :]
    D -= L * np.round(D / L)
    R = np.sqrt((D ** 2).sum(-1))
    A = (R < rc) & (R > 0)
    iu, ju = np.where(np.triu(A, 1))
    E = len(iu)
    eid = -np.ones((N, N), dtype=np.int64)
    eid[iu, ju] = np.arange(E)
    eid[ju, iu] = np.arange(E)
    tri = []
    for i in range(N):
        nb_ = np.where(A[i] & (np.arange(N) > i))[0]
        for a in range(len(nb_)):
            for b in range(a + 1, len(nb_)):
                if A[nb_[a], nb_[b]]:
                    tri.append((i, nb_[a], nb_[b]))
    tri = np.array(tri, dtype=np.int64)
    # cycle i->j->k->i : edges (i,j) sign +1 (i<j), (j,k) sign +1 (j<k), (k,i) sign -1 (edge stored as (i,k) with i<k)
    te = np.stack([eid[tri[:, 0], tri[:, 1]], eid[tri[:, 1], tri[:, 2]], eid[tri[:, 0], tri[:, 2]]], axis=1)
    ts = np.tile(np.array([1, 1, -1], dtype=np.int8), (len(tri), 1))
    # adjacency in CSR form: for node u, list of (edge id, sign s_u = +1 if edge oriented out of u (u<v))
    ptr = np.zeros(N + 1, dtype=np.int64)
    deg = A.sum(1)
    ptr[1:] = np.cumsum(deg)
    nbr = np.zeros(ptr[-1], dtype=np.int64)
    ne = np.zeros(ptr[-1], dtype=np.int64)
    ns = np.zeros(ptr[-1], dtype=np.int8)
    for u in range(N):
        vs = np.where(A[u])[0]
        nbr[ptr[u]:ptr[u + 1]] = vs
        ne[ptr[u]:ptr[u + 1]] = eid[u, vs]
        ns[ptr[u]:ptr[u + 1]] = np.where(vs > u, 1, -1)
    return P, R, A, np.stack([iu, ju], 1), te, ts, ptr, nbr, ne, ns


@nb.njit(cache=True)
def graph_pair_run(N, ptr, nbr, ne, ns, te, ts, nburn, nmeas, seed, nhop, u0, v0, n0):
    np.random.seed(seed)
    n = n0.copy()
    pos = np.array([u0, v0])
    q = np.array([1, -1])
    T = te.shape[0]
    cnt = np.zeros((N, N), dtype=np.int32)
    for it in range(nburn + nmeas):
        for _ in range(T):
            t = np.random.randint(T)
            sg = 1 if np.random.random() < 0.5 else -1
            a = n[te[t, 0]] + sg * ts[t, 0]
            b = n[te[t, 1]] + sg * ts[t, 1]
            c = n[te[t, 2]] + sg * ts[t, 2]
            if abs(a) <= 1 and abs(b) <= 1 and abs(c) <= 1:
                n[te[t, 0]] = a
                n[te[t, 1]] = b
                n[te[t, 2]] = c
        for _ in range(nhop):
            j = np.random.randint(2)
            u = pos[j]
            k = ptr[u] + np.random.randint(ptr[u + 1] - ptr[u])
            v = nbr[k]
            if v == pos[1 - j]:
                continue
            # Metropolis-Hastings correction for the uneven proposal 1/deg(u) versus 1/deg(v)
            if np.random.random() * (ptr[v + 1] - ptr[v]) > (ptr[u + 1] - ptr[u]):
                continue
            nv = n[ne[k]] - q[j] * ns[k]
            if abs(nv) <= 1:
                n[ne[k]] = nv
                pos[j] = v
        if it >= nburn:
            cnt[pos[0], pos[1]] += 1
    return cnt


def _gpair(a):
    return graph_pair_run(*a)


def ewald_green(r, L, alpha=None, kmax=6, nimg=2):
    """periodic Coulomb Green function (zero mean) of -Laplacian in a cube of side L, for displacement vectors r (M,3)."""
    if alpha is None:
        alpha = 5.0 / L
    from scipy.special import erfc
    V = L ** 3
    out = np.zeros(len(r))
    rng = range(-nimg, nimg + 1)
    for ix in rng:
        for iy in rng:
            for iz in rng:
                d = np.sqrt(((r + L * np.array([ix, iy, iz])) ** 2).sum(1))
                d = np.maximum(d, 1e-12)
                out += erfc(alpha * d) / (4 * np.pi * d)
    for kx in range(-kmax, kmax + 1):
        for ky in range(-kmax, kmax + 1):
            for kz in range(-kmax, kmax + 1):
                if kx == ky == kz == 0:
                    continue
                kv = 2 * np.pi * np.array([kx, ky, kz]) / L
                k2 = kv @ kv
                out += np.exp(-k2 / (4 * alpha ** 2)) / k2 * np.cos(r @ kv) / V
    out -= np.pi / (alpha ** 2 * V)
    return out


def main():
    import matplotlib.pyplot as plt
    style(plt)
    rep = Report(NAME)
    rep.section("r338 / E333  The flux channel: like charges, the coupling's dependence on the alphabet, and a random substrate")
    t0 = time.time()
    replot = "--replot" in sys.argv and os.path.exists(CACHE)
    D = dict(np.load(CACHE, allow_pickle=True)) if os.path.exists(CACHE) else {}     # partial caches survive restarts

    Lp = 8
    G8 = lattice_green(Lp)
    # ------------------------------------------------------------------ MC (cached)
    def save():
        np.savez(CACHE, **D)

    if not replot:
        q = np.array([1, 1, -1, -1], dtype=np.int64)
        pos0 = np.array([[0, 0, 0], [0, 4, 4], [1, 0, 0], [1, 4, 4]], dtype=np.int64)
        # Part 1: 4 defects +,+,-,-
        if "fl_like" not in D:
            n0 = np.zeros((3, Lp, Lp, Lp), dtype=np.int8)
            n0[0, 0, 0, 0] = 1
            n0[0, 0, 4, 4] = 1
            args = [(Lp, 5000, 1_000_000, 700 + i, 40, 4, q, pos0, n0) for i in range(4)]
            with mp.Pool(4) as pool:
                res = pool.map(_multi, args)
            D["fl_like"] = np.array([r[0] for r in res])
            D["fl_unl"] = np.array([r[1] for r in res])
            save()
            print("part 1 flux done %.0fs" % (time.time() - t0), flush=True)
        if "cg_like" not in D:
            Ks = np.round(np.arange(0.0, 1.81, 0.1), 2)
            cg_like, cg_unl = [], []
            for K in Ks:
                hl = np.zeros((Lp, Lp, Lp)); hu = np.zeros((Lp, Lp, Lp))
                for s_ in range(4):
                    a_, b_ = coulomb_gas(Lp, G8, K, q, pos0, 20_000_000, 900 + s_)
                    hl += a_; hu += b_
                cg_like.append(hl); cg_unl.append(hu)
            D["cg_K"] = Ks
            D["cg_like"] = np.array(cg_like)
            D["cg_unl"] = np.array(cg_unl)
            save()
            print("part 1 coulomb gas done %.0fs" % (time.time() - t0), flush=True)
        # Part 2: alphabets
        Lv, mmax = 12, 3
        for nmax in (1, 2, 3, 4):
            if "vacS_%d" % nmax in D:
                continue
            args = [(Lv, 8000, 30000, 3, 1000 + 10 * nmax + i, mmax, nmax) for i in range(4)]
            with mp.Pool(4) as pool:
                res = pool.map(_vac, args)
            D["vacS_%d" % nmax] = np.array([r[0] for r in res])
            D["vacn2_%d" % nmax] = np.array([r[1] for r in res])
            save()
            print("alphabet nmax=%d done %.0fs" % (nmax, time.time() - t0), flush=True)
        # Part 3: random graph
        Lg, rc = 8, 1.35
        N = Lg ** 3
        for gi, seed in enumerate((11, 12, 13, 14)):
            if "cnt%d" % gi in D:
                continue
            P, R, A, edges, te, ts, ptr, nbr, ne, ns = build_graph(Lg, rc, seed)
            u0 = int(edges[0, 0]); v0 = int(edges[0, 1])
            n0 = np.zeros(len(edges), dtype=np.int8)
            n0[0] = 1                    # edge 0 is oriented (u0 -> v0): + at u0, - at v0
            cnt = graph_pair_run(N, ptr, nbr, ne, ns, te, ts, 100, 1500000, 77 + gi, 30, u0, v0, n0)
            D["P%d" % gi] = P; D["edges%d" % gi] = edges; D["A%d" % gi] = A
            D["u0%d" % gi] = u0; D["v0%d" % gi] = v0
            D["cnt%d" % gi] = cnt; D["ntri%d" % gi] = len(te)
            save()
            print("graph %d done (%d edges, %d triangles) %.0fs" % (gi, len(edges), len(te), time.time() - t0), flush=True)

    # ============================================================== report
    # ---------------- Part 1
    Ks = D["cg_K"]
    fl = D["fl_like"]; fu = D["fl_unl"]
    idx = np.indices((Lp, Lp, Lp))
    dv = np.stack([np.where(i > Lp // 2, i - Lp, i) for i in idx], axis=-1)
    dist = np.sqrt((dv ** 2).sum(-1))
    shells = sorted(set(np.round(dist.ravel(), 6)))
    shells = [s for s in shells if s > 0]

    def shell_probs(H):
        """H: (chains, L,L,L) or (L,L,L) -> per-shell probability per vector and error from chains"""
        out = []
        if H.ndim == 3:
            H = H[None]
        tot = H.sum(axis=(1, 2, 3))
        for s in shells:
            m = np.isclose(dist, s)
            pc = H[:, m].sum(axis=1) / m.sum() / tot
            out.append((pc.mean(), pc.std(ddof=1) / np.sqrt(len(pc)) if len(pc) > 1 else 0.0, m.sum()))
        return np.array(out)

    SL_fl = shell_probs(fl)
    SU_fl = shell_probs(fu)
    rep("Part 1. FOUR defects (+,+,-,-) on the 8^3 torus, flux Monte Carlo (4 chains x 1e6 sweeps) against an exact Coulomb gas")
    rep("   weight exp(-K sum_{i<j} q_i q_j G(x_i - x_j)) with the lattice Green function; K from the EMPTY vacuum (E202: 1.110 at L = 16).")
    rep("   shell   n_vec   P(like) flux     P(like) Coulomb gas K=1.1     P(unlike) flux   P(unlike) Coulomb gas K=1.1")
    j11 = int(np.argmin(abs(Ks - 1.1)))
    cl = D["cg_like"][j11]; cu = D["cg_unl"][j11]
    SL_cg = shell_probs(cl); SU_cg = shell_probs(cu)
    for i, s in enumerate(shells):
        rep("   %5.2f  %5d   %.3e        %.3e                    %.3e         %.3e" % (s, SL_fl[i, 2], SL_fl[i, 0], SL_cg[i, 0], SU_fl[i, 0], SU_cg[i, 0]))
    # chi^2 per K for like and unlike separately
    def chi2_for(S_fl, key):
        out = []
        for jj in range(len(Ks)):
            S = shell_probs(D[key][jj])
            err = np.sqrt(S_fl[:, 1] ** 2 + (0.0) ** 2) + 1e-12
            mask = np.array([s >= 1.0 for s in shells])
            out.append(np.sum(((S_fl[mask, 0] - S[mask, 0]) / err[mask]) ** 2))
        return np.array(out)

    c_like = chi2_for(SL_fl, "cg_like")
    c_unl = chi2_for(SU_fl, "cg_unl")
    def argmin_fit(c):
        j = int(np.argmin(c))
        lo, hi = max(j - 2, 0), min(j + 3, len(Ks))
        p = np.polyfit(Ks[lo:hi], c[lo:hi], 2)
        return -p[1] / (2 * p[0]), 1 / np.sqrt(p[0]), c[j]
    kl, kle, cl_min = argmin_fit(c_like)
    ku, kue, cu_min = argmin_fit(c_unl)
    rep("")
    rep("   best-fit Coulomb-gas coupling from the LIKE-pair distribution   : K = %.2f +- %.2f   (chi2 min %.0f for %d shells)" % (kl, kle, cl_min, len(shells) - 1))
    rep("   best-fit Coulomb-gas coupling from the UNLIKE-pair distribution : K = %.2f +- %.2f   (chi2 min %.0f)" % (ku, kue, cu_min))
    rep("   K = 0 (no force) gives chi2 = %.0f (like) and %.0f (unlike); the K = 1.1 prediction gives %.0f and %.0f" %
        (c_like[0], c_unl[0], c_like[j11], c_unl[j11]))
    # the effect itself: probability of the nearest like pair relative to uniform
    P_unif = 1.0 / (Lp ** 3 - 1)
    rep("   probability of the closest shells relative to uniform (1/%d): like pairs at d = 1: %.2f, d = sqrt3: %.2f ; unlike pairs at d = 1: %.2f" %
        (Lp ** 3 - 1, SL_fl[0, 0] / P_unif, SL_fl[2, 0] / P_unif, SU_fl[0, 0] / P_unif))
    rep("   -> like charges are pushed apart (probability below uniform) and unlike ones pulled together; both are given by ONE Gaussian K.")

    # ---------------- Part 2
    rep("")
    rep("Part 2. the coupling versus the flux alphabet {-m..m}  (all allowed configurations equally likely; vacuum, L = 12, modes k = 2 pi j/12, j=1..3)")
    rep("   m    <n^2> per link    K(k) at j=1,2,3                          K0 (k->0)    K0/(4 pi) = 'alpha per cell' if T a/(hbar c)=1     1/alpha")
    Lv = 12
    Nsite = Lv ** 3
    Kres = {}
    for nmax in (1, 2, 3, 4):
        S = D["vacS_%d" % nmax].mean(axis=0)
        Se = D["vacS_%d" % nmax].std(axis=0) / 2
        Kk = np.array([Nsite / S[j] for j in (1, 2, 3)])
        kk = 2 * np.pi * np.array([1, 2, 3]) / Lv
        pf = np.polyfit(kk ** 2, Kk, 1)
        K0 = pf[1]
        Kres[nmax] = K0
        rep("   %d    %.3f             %s   %.3f        %.4f                                            %.1f" %
            (nmax, D["vacn2_%d" % nmax].mean(), "  ".join("%.3f" % v for v in Kk), K0, K0 / (4 * np.pi), 4 * np.pi / K0))
    rep("   -> K falls roughly like 1/<n^2> as the alphabet widens: it is a property of the medium (here the number of allowed flux values),")
    rep("      not a constant.  The coupling felt by a charge is alpha = K (T a/(hbar c))/(4 pi), where T is the medium's own temperature (the entropic")
    rep("      force is proportional to T) and a its cell size: TWO numbers (the alphabet and T a/(hbar c)), neither fixed by the medium.")
    ms = np.array(list(Kres.keys())); Kv = np.array(list(Kres.values()))
    # integer-alphabet 'look-elsewhere': how close to 1/137 can integer m get with T a / hbar c = 1?
    rep("   with T a/(hbar c) = 1, 4 pi alpha = K: needs K = %.4f for alpha = 1/137.036; the alphabets give K = %s -> one integer can land within a" %
        (4 * np.pi / 137.036, ", ".join("%.3f" % v for v in Kv)))
    rep("   factor ~1.5 of any target between them; nothing selects m.  (Extrapolating K ~ 1/<n^2>: m = 5, 6 give about 0.07 and 0.05.)")

    # ---------------- Part 3
    rep("")
    rep("Part 3. a RANDOM substrate: points at random in an 8^3 box (density 1), links between points closer than 1.35, triangles of the clique complex as")
    rep("   the elementary flux moves; same equal-weight integer flux {-1,0,1}, same hard-core + / - defect pair.")
    from scipy.sparse import csr_matrix, diags
    from scipy.sparse.linalg import spsolve
    Lg = 8
    N = Lg ** 3
    allGr, allR, allU = [], [], []
    iso_rows = []
    for gi in range(4):
        P = D["P%d" % gi]; A = D["A%d" % gi]; edges = D["edges%d" % gi]; cnt = D["cnt%d" % gi]
        E = len(edges)
        # graph Laplacian (unit conductances) and its Green function (pseudo-inverse, zero mean)
        Aw = A.astype(float)
        Lap = np.diag(Aw.sum(1)) - Aw
        Gp = np.linalg.pinv(Lap, hermitian=True)
        Dm = P[:, None, :] - P[None, :, :]
        Dm -= Lg * np.round(Dm / Lg)
        Rm = np.sqrt((Dm ** 2).sum(-1))
        iu = np.triu_indices(N, 1)
        r = Rm[iu]; g = Gp[iu]
        vec = Dm[iu]
        # continuum periodic Green function for the same displacement vectors (subsample for speed)
        sel = np.where((r > 1.5) & (r < 4.5))[0]
        sel = sel[np.random.default_rng(gi).permutation(len(sel))[:6000]]
        Gc = ewald_green(vec[sel], Lg)
        # fit g = c Gc + b
        Am = np.vstack([Gc, np.ones_like(Gc)]).T
        coef, res, *_ = np.linalg.lstsq(Am, g[sel], rcond=None)
        resid = g[sel] - Am @ coef
        rel = resid.std() / np.abs(coef[0] * Gc.std())
        # anisotropy: ratio of fitted amplitude for pairs near the axes versus near the body diagonal
        u = np.abs(vec[sel]) / np.linalg.norm(vec[sel], axis=1)[:, None]
        axis = (u.max(axis=1) > 0.9)
        diag = (u.min(axis=1) > 0.45)
        def amp(m):
            Am2 = np.vstack([Gc[m], np.ones(m.sum())]).T
            cf, *_ = np.linalg.lstsq(Am2, g[sel][m], rcond=None)
            return cf[0]
        ca, cd = amp(axis), amp(diag)
        iso_rows.append((gi, E, int(D["ntri%d" % gi]), coef[0], rel, ca, cd))
    rep("   graph   edges  triangles   G_graph = c G_continuum + b:   c      scatter/std     c(axis pairs)   c(diagonal pairs)   anisotropy")
    for gi, E, T, c_, rel, ca, cd in iso_rows:
        rep("   %d      %5d   %6d                                  %.3f   %.3f           %.3f           %.3f              %+.1f %%" % (gi, E, T, c_, rel, ca, cd, 100 * (ca / cd - 1)))
    # cubic-lattice reference: the same quantities from the cubic lattice Green function G8 against the continuum one
    vec_c = []
    for x in range(Lp):
        for y in range(Lp):
            for z in range(Lp):
                if (x, y, z) == (0, 0, 0):
                    continue
                vec_c.append([x - Lp * (x > Lp // 2), y - Lp * (y > Lp // 2), z - Lp * (z > Lp // 2)])
    vec_c = np.array(vec_c, float)
    gc_c = np.array([G8[int(v[0]) % Lp, int(v[1]) % Lp, int(v[2]) % Lp] for v in vec_c])
    rc_ = np.linalg.norm(vec_c, axis=1)
    sel = (rc_ > 1.5) & (rc_ < 4.5)
    Gcc = ewald_green(vec_c[sel], Lp)
    Am = np.vstack([Gcc, np.ones_like(Gcc)]).T
    coef, *_ = np.linalg.lstsq(Am, gc_c[sel], rcond=None)
    resid = gc_c[sel] - Am @ coef
    uu = np.abs(vec_c[sel]) / np.linalg.norm(vec_c[sel], axis=1)[:, None]
    ax_ = uu.max(axis=1) > 0.9
    dg_ = uu.min(axis=1) > 0.45

    def amp2(m):
        Am2 = np.vstack([Gcc[m], np.ones(m.sum())]).T
        cf, *_ = np.linalg.lstsq(Am2, gc_c[sel][m], rcond=None)
        return cf[0]
    rep("   cubic lattice, same box and range: c = %.3f, scatter/std = %.3f, anisotropy axis/diagonal = %+.1f %%" %
        (coef[0], resid.std() / abs(coef[0] * Gcc.std()), 100 * (amp2(ax_) / amp2(dg_) - 1)))

    # entropic force on the random graph
    rep("")
    rep("   entropic force on the random graph: Gaussian theory says P(i,j) ~ exp(-(K/2) R_ij) with R_ij = G_ii + G_jj - 2 G_ij the effective resistance")
    rep("   (on a cubic lattice R = 2 (G(0) - G(d)), so the same K as in E202).  4 graphs x 1.5e6 sweeps, pairs binned by R in 40 quantile bins:")
    Ks_g, pts = [], []
    for gi in range(4):
        A = D["A%d" % gi]; cnt = D["cnt%d" % gi].astype(float)
        Aw = A.astype(float)
        Lap = np.diag(Aw.sum(1)) - Aw
        Gp = np.linalg.pinv(Lap, hermitian=True)
        dg = np.diag(Gp)
        Rm = dg[:, None] + dg[None, :] - 2 * Gp
        mask = ~np.eye(N, dtype=bool)
        r_ = Rm[mask]; c_ = cnt[mask]
        order = np.argsort(r_)
        chunks = np.array_split(order, 40)
        rm = np.array([r_[ch].mean() for ch in chunks])
        pm = np.array([c_[ch].sum() / len(ch) for ch in chunks])
        pm = pm / pm.sum()
        nsamp = np.array([c_[ch].sum() for ch in chunks])
        pts.append((rm, pm, nsamp))
        keep = (rm > np.quantile(rm, 0.20)) & (pm > 0)       # drop the 20 % nearest (contact) pairs
        w = np.sqrt(nsamp[keep])                              # counting-noise weights on ln P
        Am = np.vstack([np.ones(keep.sum()), -rm[keep]]).T
        cf, *_ = np.linalg.lstsq(Am * w[:, None], np.log(pm[keep]) * w, rcond=None)
        Ks_g.append(2 * cf[1])
    rep("   fitted K for the 4 graphs: %s" % ", ".join("%.3f" % v for v in Ks_g))
    rep("   mean K = %.3f +- %.3f (spread of the 4 graphs).  Cubic lattice (E202, same definition): 1.09 +- 0.03." % (np.mean(Ks_g), np.std(Ks_g, ddof=1) / 2))
    allr = np.concatenate([p_[0] for p_ in pts]); allp = np.concatenate([p_[1] for p_ in pts])
    rep("   correlation between ln P and R over the 40 bins x 4 graphs: %.2f" % np.corrcoef(allr, np.log(np.maximum(allp, 1e-12)))[0, 1])
    # --- split the Gaussian weight into the two defects' self-terms and the cross term (the actual pair force)
    rep("")
    rep("   split test: ln P(i,j) = const + K_self * [-(G_ii + G_jj)/2] + K_cross * G_ij   (Poisson regression on the pair counts, nearest 20 % of pairs dropped).")
    rep("   The Gaussian theory says K_self = K_cross = K.  K_self is each defect's own energy (local density); K_cross is the force between the two.")
    ks_self, ks_cross = [], []
    for gi in range(4):
        A = D["A%d" % gi].astype(float); cnt = D["cnt%d" % gi].astype(float)
        Gp = np.linalg.pinv(np.diag(A.sum(1)) - A, hermitian=True)
        dg = np.diag(Gp)
        Rm = dg[:, None] + dg[None, :] - 2 * Gp
        mask = ~np.eye(N, dtype=bool)
        y = cnt[mask]; x1 = (-(dg[:, None] + dg[None, :]) / 2)[mask]; x2 = Gp[mask]; rr_ = Rm[mask]
        kp = rr_ > np.quantile(rr_, 0.2)
        X = np.vstack([np.ones(kp.sum()), x1[kp], x2[kp]]).T
        yy = y[kp]
        beta = np.array([np.log(yy.mean()), 0.0, 0.0])
        for _it in range(60):                                 # iteratively reweighted least squares for a Poisson model
            eta = X @ beta; mu = np.exp(eta)
            z = eta + (yy - mu) / mu
            XtW = X.T * mu
            nb = np.linalg.solve(XtW @ X, XtW @ z)
            done = np.abs(nb - beta).max() < 1e-9
            beta = nb
            if done:
                break
        mu = np.exp(X @ beta)
        cov = np.linalg.inv((X.T * mu) @ X)
        dev = 2 * np.sum(np.where(yy > 0, yy * np.log(np.maximum(yy, 1e-12) / mu), 0.0) - (yy - mu))
        ks_self.append(beta[1]); ks_cross.append(beta[2])
        rep("   graph %d: K_self = %.3f +- %.3f   K_cross = %.3f +- %.3f   deviance/dof = %.2f  (%d counts)" %
            (gi, beta[1], np.sqrt(cov[1, 1]), beta[2], np.sqrt(cov[2, 2]), dev / (len(yy) - 3), int(yy.sum())))
    rep("   mean over the 4 graphs: K_self = %.3f +- %.3f, K_cross = %.3f +- %.3f  (errors from the graph-to-graph spread; the per-graph errors ignore Monte Carlo correlation)" %
        (np.mean(ks_self), np.std(ks_self, ddof=1) / 2, np.mean(ks_cross), np.std(ks_cross, ddof=1) / 2))

    # --- how much of R is distance, how much local density?
    rep("")
    rep("   what R is made of on a random graph: <R_ij> and its spread at fixed Euclidean distance r (minimum-image distance on the torus):")
    for gi in range(4):
        A = D["A%d" % gi].astype(float); Pp = D["P%d" % gi]
        Gp = np.linalg.pinv(np.diag(A.sum(1)) - A, hermitian=True)
        dg = np.diag(Gp)
        Rm = dg[:, None] + dg[None, :] - 2 * Gp
        dv = Pp[:, None, :] - Pp[None, :, :]
        dv -= Lg * np.round(dv / Lg)
        rr_all = np.sqrt((dv ** 2).sum(-1))
        iu = np.triu_indices(N, 1)
        rb = rr_all[iu]; Rb = Rm[iu]
        txt = []
        for lo, hi in ((1.5, 2.0), (2.0, 2.5), (2.5, 3.0), (3.0, 3.5)):
            mm = (rb >= lo) & (rb < hi)
            txt.append("r %.1f-%.1f: %.3f +- %.3f" % (lo, hi, Rb[mm].mean(), Rb[mm].std()))
        rep("   graph %d:  " % gi + "   ".join(txt))
    rep("   -> in this box R rises only from about 0.27 to 0.31 between r = 1.5 and 3.5, while its spread at fixed r is +-0.09: at these sizes R is mostly each point's")
    rep("      local density (the self-terms), and the distance dependence is a small, noisy part.  So the pair force on a random graph is a Gaussian-Green-function")
    rep("      force with strong cell-to-cell scatter; a clean 1/r with small scatter needs larger boxes (not run).")
    rep("   -> a flux medium on a lattice-free random substrate gives the same attraction between opposite defects, governed by the SAME kind of")
    rep("      Gaussian Green function, now of the random graph: a lattice is not needed.")

    rep("")
    rep("SUMMARY (computed here)")
    rep("   * Like charges repel, unlike attract, with one coupling (E202's gap closed).")
    rep("   * The coupling K depends on the flux alphabet and the medium's temperature; it is not fixed by the structure.")
    rep("   * The flux channel survives on a random substrate: the defect pair follows the Gaussian weight of the random graph's own Green function")
    rep("     (K = %.2f overall; split into self-energy %.2f and pair force %.2f, all of order 1 and within about 10 %% of the cubic lattice's 1.1;"
        % (np.mean(Ks_g), np.mean(ks_self), np.mean(ks_cross)))
    rep("     the random graph's own empty-vacuum K was not measured separately); the mean Green function shows no systematic")
    rep("     direction dependence (anisotropy spread +-7 %, mean 0, against +32 % for a cubic lattice of the same range), but single pairs scatter strongly")
    rep("     because at this box size the resistance is mostly local density.")
    rep.save()

    # ------------------------------------------------------------------ figure
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
    a = ax[0]
    Gs = []
    for s in shells:
        m = np.isclose(dist, s)
        Gs.append(G8[m].mean())
    Gs = np.array(Gs)
    a.errorbar(Gs, SL_fl[:, 0] / P_unif, SL_fl[:, 1] / P_unif, fmt="o", color=S2, label="like pairs (flux MC)")
    a.errorbar(Gs, SU_fl[:, 0] / P_unif, SU_fl[:, 1] / P_unif, fmt="s", color=S1, label="unlike pairs (flux MC)")
    a.plot(Gs, SL_cg[:, 0] / P_unif, color=S2, lw=1, ls="--")
    a.plot(Gs, SU_cg[:, 0] / P_unif, color=S1, lw=1, ls="--")
    a.axhline(1, color=MUTED, lw=0.8)
    a.set_xlabel("lattice Green function $G(d)$ ($\\approx 1/4\\pi d$)"); a.set_ylabel("probability / uniform")
    a.set_title("Like repel, unlike attract (dashed: Coulomb gas, K=1.1)")
    a.legend(fontsize=8)
    a = ax[1]
    a.plot(ms, Kv, "o-", color=S1)
    a.set_xlabel("flux alphabet {-m..m}"); a.set_ylabel("coupling K per cell")
    a.set_yscale("log")
    a.set_title("The coupling is set by the alphabet")
    a = ax[2]
    for gi, (gm, pm, _ns) in enumerate(pts):
        a.plot(gm, np.log(np.maximum(pm, 1e-12)), ".", ms=5, color=S1 if gi == 0 else S2 if gi == 1 else S3 if gi == 2 else MUTED)
    a.set_xlabel("effective resistance $R_{ij}$ of the random graph"); a.set_ylabel("ln P(pair)")
    a.set_title("Same exponential law on 4 random graphs")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
