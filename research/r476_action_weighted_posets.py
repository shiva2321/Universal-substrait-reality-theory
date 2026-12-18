"""
r476 / E470 part 2 -- Metropolis sampling of causal sets (natural-labelled partial orders) with an action weight.

Question: does an action-weighted sum over causal sets (a) escape the Kleitman-Rothschild (KR) 3-layer phase and
(b) prefer 3+1 dimensions?  Weight = exp(-E/T), E = sigma * S4 + mu * N0   (S4 = 4D Benincasa-Dowker action, eps=1,
N0 = number of links; sigma = +1 or -1 is the sign ambiguity of the Lorentzian -> Euclidean continuation; mu = link
penalty of Loomis-Carlip / Mathur-Singh-Surya).  Also sigma*S2 (2D action) as a control, and E = 0 (uniform).
Moves: add or remove a single LINK (i<j in a fixed natural labelling), which keeps transitivity.  Honest limits:
  * measure is uniform over NATURAL-LABELLED orders (each unlabelled poset is weighted by its number of natural
    labellings, not 1); the state space is finite N = 30..48, so 'phases' are crossovers;
  * eps = 1 (unsmeared) action; no dimension-3 action exists in the BDG family, so d = 3 can only appear in the observables.
Observables: ordering fraction r, Myrheim-Meyer dimension d_MM, height (longest chain), links/N, S4/N.
Run: python3 r476_action_weighted_posets.py   (4 cores, about 5-8 minutes; needs numpy, numba)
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
OUT = os.path.join(HERE, "results", "r476_action_weighted_posets.txt")
LINES = []


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LINES.append(s)


def f_order(d):
    return gamma(d + 1) * gamma(d / 2.0) / (2.0 * gamma(1.5 * d))


def dim_from_r(r):
    if r >= f_order(1.0001):
        return 1.0
    if r <= f_order(12):
        return 12.0
    return brentq(lambda d: f_order(d) - r, 1.0001, 12.0)


@njit(cache=True)
def counts(R, N):
    """returns N0..N3 (pairs with k elements between), nrel."""
    Nk = np.zeros(4, dtype=np.int64)
    nrel = 0
    for i in range(N):
        for j in range(i + 1, N):
            if R[i, j]:
                nrel += 1
                c = 0
                for k in range(i + 1, j):
                    if R[i, k] and R[k, j]:
                        c += 1
                        if c > 3:
                            break
                if c <= 3:
                    Nk[c] += 1
    return Nk, nrel


@njit(cache=True)
def energy(R, N, mode, sigma, mu):
    Nk, nrel = counts(R, N)
    if mode == 0:
        S = 0.0
    elif mode == 4:
        S = 4.0 / math.sqrt(6.0) * (N - Nk[0] + 9 * Nk[1] - 16 * Nk[2] + 8 * Nk[3])
    else:
        S = 2.0 * (N - 2 * Nk[0] + 4 * Nk[1] - 2 * Nk[2])
    return sigma * S + mu * Nk[0]


@njit(cache=True)
def can_add(R, N, i, j):
    # R[i,j] False. Adding is transitive-consistent iff every a<=i, b>=j already have R[a,b] (except (i,j) itself)
    for a in range(i + 1):
        if a != i and not R[a, i]:
            continue
        for b in range(j, N):
            if b != j and not R[j, b]:
                continue
            if a == i and b == j:
                continue
            if not R[a, b]:
                return False
    return True


@njit(cache=True)
def is_link(R, i, j):
    for k in range(i + 1, j):
        if R[i, k] and R[k, j]:
            return False
    return True


@njit(cache=True)
def run_chain(N, mode, sigma, mu, T, nsteps, nburn, seed, start, Tstart=0.0):
    np.random.seed(seed)
    R = np.zeros((N, N), dtype=np.bool_)
    if start == 1:   # chain
        for i in range(N):
            for j in range(i + 1, N):
                R[i, j] = True
    E = energy(R, N, mode, sigma, mu)
    nmeas = 0
    acc = np.zeros(8)
    Tc = T
    for step in range(nsteps):
        if Tstart > 0.0 and step < nburn:
            Tc = Tstart * (T / Tstart) ** (step / nburn)
        else:
            Tc = T
        i = np.random.randint(0, N - 1)
        j = np.random.randint(i + 1, N)
        if R[i, j]:
            if not is_link(R, i, j):
                continue
            R[i, j] = False
            En = energy(R, N, mode, sigma, mu)
            if En <= E or np.random.random() < math.exp(-(En - E) / Tc):
                E = En
            else:
                R[i, j] = True
        else:
            if not can_add(R, N, i, j):
                continue
            R[i, j] = True
            En = energy(R, N, mode, sigma, mu)
            if En <= E or np.random.random() < math.exp(-(En - E) / Tc):
                E = En
            else:
                R[i, j] = False
        if step >= nburn and step % 200 == 0:
            Nk, nrel = counts(R, N)
            # height
            L = np.ones(N)
            for b in range(N):
                for a in range(b):
                    if R[a, b] and L[a] + 1 > L[b]:
                        L[b] = L[a] + 1
            h = L.max()
            r = nrel / (N * (N - 1) / 2.0)
            S4 = 4.0 / math.sqrt(6.0) * (N - Nk[0] + 9 * Nk[1] - 16 * Nk[2] + 8 * Nk[3])
            acc[0] += r; acc[1] += h; acc[2] += Nk[0] / N; acc[3] += S4 / N; acc[4] += r * r
            nmeas += 1
    return acc / max(nmeas, 1)


def job(args):
    N, mode, sigma, mu, T, seed, start = args
    a = run_chain(N, mode, sigma, mu, T, 1_600_000, 800_000, seed, start)
    return args, a


def job3(args):
    N, mu, T, seed, nst = args
    a = run_chain(N, 4, 1.0, mu, T, nst, nst // 2, seed, 0, 100.0)
    return args, a


def scan3():
    P("")
    P("Scan 3: ANNEALED from T=100 (no hysteresis from the start), sigma=+1 S4, several N, longer runs (N-scaled).")
    P("  A 4D manifold-like phase needs d_MM -> 4, r -> 0.10, height ~ N^(1/4), N0/N ~ O(1) and a stable value as N grows.")
    jobs = []
    for N in (24, 32, 48, 64, 96):
        for mu in (4.0, 8.0):
            for T in (2.0, 3.0, 5.0):
                for rep in range(2):
                    jobs.append((N, mu, T, 900 + len(jobs), 3_000_000 * N // 32))
    with Pool(4) as pool:
        res = pool.map(job3, jobs)
    agg = {}
    for (N, mu, T, seed, nst), a in res:
        agg.setdefault((N, mu, T), []).append(a)
    P(f"{'N':>3} {'mu':>4} {'T':>4} | {'r':>6} {'d_MM':>5} {'height':>6} {'N0/N':>6} {'S4/N':>8}  (mean of 2 annealed chains; r spread)")
    for (N, mu, T), L in sorted(agg.items()):
        m = np.mean(L, axis=0)
        sp = abs(L[0][0] - L[1][0])
        d = dim_from_r(m[0]) if m[0] > 1e-3 else 12.0
        P(f"{N:3d} {mu:4.1f} {T:4.1f} | {m[0]:6.3f} {d:5.2f} {m[1]:6.1f} {m[2]:6.2f} {m[3]:+8.2f}   +-{sp:.3f}")


def main():
    t0 = time.time()
    P("=" * 78)
    P("Metropolis over natural-labelled posets; weight exp(-(sigma*S + mu*N0)/T), link moves; 50% burn-in")
    P("KR reference: r ~ 0.375 (d_MM 2.4), height 3, links N^2/8; a 4D sprinkling of N=32 has r ~ 0.09, height 3, links/N ~ 1.2 (r24).")
    P("Scan 1: N = 40, sigma = +1 / -1, 4D action and 2D action, mu, T.  Scan 2: refine the sigma=+1 S4 corner, two starts, N = 40 and 64.")
    P("=" * 78)
    jobs = []
    for start in (0, 1):
        jobs.append((40, 0, 1.0, 0.0, 1.0, 11 + start, start))
    for mode in (4, 2):
        for sigma in (1.0, -1.0):
            for mu in (0.0, 1.5, 4.0):
                for T in (3.0, 15.0):
                    jobs.append((40, mode, sigma, mu, T, 100 + len(jobs), 0))
    # scan 2
    for N in (40, 64):
        for mu in (4.0, 8.0, 16.0, 32.0):
            for T in (1.0, 3.0, 10.0):
                for start in (0, 1):
                    jobs.append((N, 4, 1.0, mu, T, 500 + len(jobs), start))
    with Pool(4) as pool:
        res = pool.map(job, jobs)
    P(f"{'N':>3} {'action':>6} {'sig':>3} {'mu':>5} {'T':>5} {'st':>2} | {'r':>6} {'d_MM':>5} {'height':>6} {'N0/N':>6} {'S4/N':>8}")
    for (N_, mode, sigma, mu, T, seed, start), a in res:
        r = a[0]
        d = dim_from_r(r) if r > 1e-3 else 12.0
        name = {0: "unif", 4: "S4", 2: "S2"}[mode]
        P(f"{N_:3d} {name:>6} {sigma:+3.0f} {mu:5.1f} {T:5.1f} {start:2d} | {r:6.3f} {d:5.2f} {a[1]:6.1f} {a[2]:6.2f} {a[3]:+8.2f}")
    scan3()
    P(f"runtime {time.time() - t0:.0f} s")
    open(OUT, "w").write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
