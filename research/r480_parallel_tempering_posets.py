"""
r480 / E475 -- Bigger dimension run: parallel tempering over natural-labelled causal sets with an INCREMENTAL action.

Same model as r476 (weight exp(-(S4 + mu*N0)/T), sigma = +1 sign, link add/remove moves) but with
  * incremental updates of the 'elements between' matrix C (O(N) per accepted move instead of O(N^3) per proposal),
  * parallel tempering over a ladder of temperatures (replica exchange), so the chain is not stuck in the empty or chain state,
  * sizes N = 48 ... 256.
Manifold-likeness is judged against the 4D sprinkling at the SAME N: ordering fraction r, height, links per element.
Reference 4D sprinklings (this script measures them): see output.
Run: python3 r480_parallel_tempering_posets.py N mu nsweeps   (one job); python3 r480_... all  (the scan, 4 processes)
"""
import math
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
from numba import njit
from scipy.special import gamma
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results", "r480_parallel_tempering_posets.txt")
K4 = 4.0 / math.sqrt(6.0)


def f_order(d):
    return gamma(d + 1) * gamma(d / 2.0) / (2.0 * gamma(1.5 * d))


def dim_from_r(r):
    if r >= f_order(1.0001):
        return 1.0
    if r <= f_order(12):
        return 12.0
    return brentq(lambda d: f_order(d) - r, 1.0001, 12.0)


@njit(cache=True)
def energy_from_H(H, N, mu):
    return K4 * (N - H[0] + 9 * H[1] - 16 * H[2] + 8 * H[3]) + mu * H[0]


@njit(cache=True)
def sweep(R, C, H, N, mu, T, nprop, Dl, Ul):
    """nprop link-toggle proposals on one replica. R bool NxN, C int32 NxN, H int64[4] counts of pairs with C=k."""
    E = energy_from_H(H, N, mu)
    dH = np.zeros(4, dtype=np.int64)
    for _ in range(nprop):
        i = np.random.randint(0, N - 1)
        j = np.random.randint(i + 1, N)
        if R[i, j]:
            if C[i, j] != 0:
                continue
            sgn = -1
        else:
            sgn = 1
        # lists of down-set of i (a<i, R[a,i]) and up-set of j (b>j, R[j,b])
        nd = 0
        for a in range(i):
            if R[a, i]:
                Dl[nd] = a
                nd += 1
        nu = 0
        for b in range(j + 1, N):
            if R[j, b]:
                Ul[nu] = b
                nu += 1
        if sgn == 1:
            ok = True
            # need R[a,b] for a in D+(i), b in U+(j) except (i,j): i.e. (a,j),(i,b),(a,b) all related
            for x in range(nd):
                if not R[Dl[x], j]:
                    ok = False
                    break
            if not ok:
                continue
            for y in range(nu):
                if not R[i, Ul[y]]:
                    ok = False
                    break
            if not ok:
                continue
            for x in range(nd):
                a = Dl[x]
                for y in range(nu):
                    if not R[a, Ul[y]]:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
        # delta of H
        dH[0] = 0; dH[1] = 0; dH[2] = 0; dH[3] = 0
        if sgn == 1:
            dH[0] += 1
        else:
            dH[0] -= 1
        for y in range(nu):
            c = C[i, Ul[y]]
            if c <= 3:
                dH[c] -= 1
            c2 = c + sgn
            if c2 <= 3:
                dH[c2] += 1
        for x in range(nd):
            c = C[Dl[x], j]
            if c <= 3:
                dH[c] -= 1
            c2 = c + sgn
            if c2 <= 3:
                dH[c2] += 1
        Hn0 = H[0] + dH[0]; Hn1 = H[1] + dH[1]; Hn2 = H[2] + dH[2]; Hn3 = H[3] + dH[3]
        En = K4 * (N - Hn0 + 9 * Hn1 - 16 * Hn2 + 8 * Hn3) + mu * Hn0
        if En <= E or np.random.random() < math.exp(-(En - E) / T):
            E = En
            H[0] = Hn0; H[1] = Hn1; H[2] = Hn2; H[3] = Hn3
            for y in range(nu):
                C[i, Ul[y]] += sgn
            for x in range(nd):
                C[Dl[x], j] += sgn
            R[i, j] = sgn == 1
            C[i, j] = 0
    return E


@njit(cache=True)
def observe(R, N):
    nrel = 0
    L = np.ones(N)
    for b in range(N):
        for a in range(b):
            if R[a, b]:
                nrel += 1
                if L[a] + 1 > L[b]:
                    L[b] = L[a] + 1
    return nrel / (N * (N - 1) / 2.0), L.max()


@njit(cache=True)
def run_pt(N, mu, Ts, nsweeps, nburn, seed, prop_per_sweep):
    np.random.seed(seed)
    nrep = len(Ts)
    Rs = np.zeros((nrep, N, N), dtype=np.bool_)
    Cs = np.zeros((nrep, N, N), dtype=np.int32)
    Hs = np.zeros((nrep, 4), dtype=np.int64)
    Es = np.zeros(nrep)
    slot = np.arange(nrep)      # slot[k] = replica index currently at temperature k
    Dl = np.zeros(N, dtype=np.int64)
    Ul = np.zeros(N, dtype=np.int64)
    acc = np.zeros((nrep, 5))
    cnt = np.zeros(nrep)
    nswap = np.zeros(nrep)
    for rep in range(nrep):
        Es[rep] = energy_from_H(Hs[rep], N, mu)
    for s in range(nsweeps):
        for k in range(nrep):
            rep = slot[k]
            Es[rep] = sweep(Rs[rep], Cs[rep], Hs[rep], N, mu, Ts[k], prop_per_sweep, Dl, Ul)
        # swaps
        for k in range(s % 2, nrep - 1, 2):
            a = slot[k]; b = slot[k + 1]
            d = (1.0 / Ts[k] - 1.0 / Ts[k + 1]) * (Es[a] - Es[b])
            if d >= 0 or np.random.random() < math.exp(d):
                slot[k] = b; slot[k + 1] = a
                nswap[k] += 1
        if s >= nburn and s % 20 == 0:
            for k in range(nrep):
                rep = slot[k]
                r, h = observe(Rs[rep], N)
                H = Hs[rep]
                S4 = K4 * (N - H[0] + 9 * H[1] - 16 * H[2] + 8 * H[3])
                acc[k, 0] += r; acc[k, 1] += h; acc[k, 2] += H[0] / N; acc[k, 3] += S4 / N; acc[k, 4] += r * r
                cnt[k] += 1
    for k in range(nrep):
        acc[k] /= max(cnt[k], 1)
    return acc, nswap / max(nsweeps / 2, 1)


def sprinkle_ref(N, d, rng, reps=3):
    rs, hs, ls = [], [], []
    for _ in range(reps):
        pts = []
        need = N
        while need > 0:
            m = max(need * 8, 1000)
            t = rng.uniform(-0.5, 0.5, m); x = rng.uniform(-0.5, 0.5, (m, d - 1))
            ok = np.linalg.norm(x, axis=1) <= 0.5 - np.abs(t)
            pts.append(np.column_stack([t[ok], x[ok]])); need -= int(ok.sum())
        pts = np.vstack(pts)[:N]; pts = pts[np.argsort(pts[:, 0])]
        dt = pts[None, :, 0] - pts[:, None, 0]
        dx2 = ((pts[None, :, 1:] - pts[:, None, 1:]) ** 2).sum(-1)
        R = (dt > 0) & (dt * dt > dx2)
        Rf = R.astype(np.float32); Cm = Rf @ Rf
        rs.append(R.sum() / (N * (N - 1) / 2)); ls.append(((Cm == 0) & R).sum() / N)
        L = np.ones(N)
        for b in range(N):
            p = np.where(R[:b, b])[0]
            if len(p):
                L[b] = L[p].max() + 1
        hs.append(L.max())
    return np.mean(rs), np.mean(hs), np.mean(ls)


TS = np.geomspace(1.0, 12.0, 14)


def job(args):
    N, mu, nsweeps = args
    t0 = time.time()
    acc, sw = run_pt(N, mu, TS, nsweeps, nsweeps // 2, 1000 + N + int(mu), N * N // 2)
    return args, acc, sw, time.time() - t0


def fmt(args, acc, sw, dt, ref):
    N, mu, ns = args
    out = [f"N = {N}, mu = {mu}, sweeps = {ns}, run {dt:.0f} s; swap acceptance per pair: " + " ".join(f"{x:.2f}" for x in sw[:-1]),
           "  T      r      d_MM  height  N0/N    S4/N     (4D sprinkling same N: r %.3f, d_MM %.2f, height %.1f, links/N %.2f)" % (ref[0], dim_from_r(ref[0]), ref[1], ref[2])]
    for k, T in enumerate(TS):
        r = acc[k, 0]
        out.append(f"  {T:4.1f} {r:7.3f} {dim_from_r(r) if r > 1e-3 else 12.0:6.2f} {acc[k,1]:6.1f} {acc[k,2]:6.2f} {acc[k,3]:+8.2f}")
    return "\n".join(out)


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] != "all":
        N, mu, ns = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
        rng = np.random.default_rng(1)
        a = job((N, mu, ns))
        print(fmt(*a, sprinkle_ref(N, 4, rng)))
    else:
        jobs = [(48, 4.0, 4000), (48, 8.0, 4000), (96, 4.0, 3000), (96, 8.0, 3000),
                (160, 4.0, 1500), (160, 8.0, 1500), (256, 4.0, 700), (256, 8.0, 700)]
        rng = np.random.default_rng(1)
        refs = {N: sprinkle_ref(N, 4, rng) for N in sorted({j[0] for j in jobs})}
        lines = ["PT over natural-labelled posets, sigma=+1, S4 + mu*N0, T ladder " + str(list(TS))]
        with Pool(4) as pool:
            for a in pool.imap(job, jobs):
                s = fmt(*a, refs[a[0][0]])
                print(s, flush=True)
                lines.append(s)
        open(OUT, "w").write("\n".join(lines) + "\n")
