"""
r475 / E470 -- Does a growth rule or an action prefer 3+1 dimensions?  Part 1: yardsticks, actions on sprinklings,
and classical sequential growth (transitive percolation).

Question (coordinator, from referee audit M7): version B (causal set) has no dynamics; the uniform ensemble of
partial orders is dominated by Kleitman-Rothschild (KR) 3-layer sets.  Does (a) a classical sequential growth rule
(Rideout-Sorkin) or (b) an action-weighted sum prefer 3+1 dimensions and escape KR?

This script (part 1) does three things, all numerical:
  A. Calibrate: sprinkle N points into a causal diamond of dimension d = 2..5; measure the Myrheim-Meyer ordering
     fraction r, the dimension read from it, the link density, and evaluate the Benincasa-Dowker (BD) actions for
     d = 2 and d = 4 on those sprinklings.  This answers "which dimension does the 4D action like?" without any
     dynamics: the action of a flat sprinkling of the WRONG dimension is not small.
  B. Transitive percolation (the one-parameter classical sequential growth rule), at several p(N) laws, and test
     manifold-likeness: do three independent dimension readings agree (Myrheim-Meyer, chain-length scaling
     L ~ N^(1/d), and interval abundance N1/N0 against the sprinkling calibration)?
  C. KR check: ordering fraction and height of the growth-rule sets against the KR values (r = 3/8, height 3).

BD actions (Benincasa-Dowker 2010), eps = 1, N_k = pairs x<y with exactly k elements between (N_0 = links):
   S2 = 2 (N - 2 N_0 + 4 N_1 - 2 N_2),   S4 = (4/sqrt 6) (N - N_0 + 9 N_1 - 16 N_2 + 8 N_3).
Run: python3 r475_dimension_sprinkling_and_growth.py   (needs numpy, scipy; about 3-6 min on 4 cores)
"""
import math
import os
import sys
import time

import numpy as np
from scipy.special import gamma
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results", "r475_dimension_sprinkling_and_growth.txt")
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


def sprinkle(N, d, rng):
    """Poisson-like (fixed N) sprinkling into the unit causal diamond |x| + |t| <= 1/2, d = 1 time + (d-1) space."""
    pts = []
    need = N
    while need > 0:
        m = max(need * 8, 1000)
        t = rng.uniform(-0.5, 0.5, m)
        x = rng.uniform(-0.5, 0.5, (m, d - 1))
        ok = np.linalg.norm(x, axis=1) <= 0.5 - np.abs(t)
        pts.append(np.column_stack([t[ok], x[ok]]))
        need -= int(ok.sum())
    pts = np.vstack(pts)[:N]
    order = np.argsort(pts[:, 0])
    return pts[order]


def relation(pts):
    dt = pts[None, :, 0] - pts[:, None, 0]               # t_j - t_i
    dx2 = ((pts[None, :, 1:] - pts[:, None, 1:]) ** 2).sum(-1)
    return (dt > 0) & (dt * dt > dx2)                      # i < j


def stats(R):
    """R[i,j] True if i<j (strict, transitive).  Returns r, links, N_k counts k=0..3, height."""
    N = R.shape[0]
    Rf = R.astype(np.float32)
    C = Rf @ Rf                                            # number of elements between i and j
    rel = R
    nrel = int(rel.sum())
    r = nrel / (N * (N - 1) / 2.0)
    Nk = [int(((C == k) & rel).sum()) for k in range(4)]
    return r, Nk, nrel


def actions(N, Nk):
    S2 = 2.0 * (N - 2 * Nk[0] + 4 * Nk[1] - 2 * Nk[2])
    S4 = (4.0 / math.sqrt(6.0)) * (N - Nk[0] + 9 * Nk[1] - 16 * Nk[2] + 8 * Nk[3])
    return S2, S4


def height(R):
    """length (number of elements) of the longest chain; R is topologically sorted (i<j implies index i<j)."""
    N = R.shape[0]
    L = np.ones(N, dtype=int)
    for j in range(N):
        pred = np.where(R[:j, j])[0]
        if len(pred):
            L[j] = L[pred].max() + 1
    return int(L.max())


# ---------------- A. calibration ----------------
def part_A():
    P("=" * 78)
    P("A. Calibration: sprinklings of dimension d (causal diamond), N points; mean over reps")
    P("=" * 78)
    rng = np.random.default_rng(475)
    table = {}
    for N, reps in ((300, 12), (800, 4)):
        P(f"N = {N}:")
        P("  d | r (MM)   d_MM  | N0/N   N1/N0 | S2/N     S4/N")
        for d in (2, 3, 4, 5):
            rs, n0, n1r, s2, s4, h = [], [], [], [], [], []
            for _ in range(reps):
                pts = sprinkle(N, d, rng)
                R = relation(pts)
                r, Nk, nrel = stats(R)
                S2, S4 = actions(N, Nk)
                rs.append(r); n0.append(Nk[0] / N); n1r.append(Nk[1] / max(Nk[0], 1)); s2.append(S2 / N); s4.append(S4 / N)
                h.append(height(R))
            r = np.mean(rs)
            P(f"  {d} | {r:.4f}  {dim_from_r(r):.2f}  | {np.mean(n0):.3f}  {np.mean(n1r):.3f}  | {np.mean(s2):+8.3f} {np.mean(s4):+8.3f}   (height {np.mean(h):.1f})")
            table[(N, d)] = dict(r=r, n0=np.mean(n0), n1r=np.mean(n1r), s2=np.mean(s2), s4=np.mean(s4), h=np.mean(h))
    return table


# ---------------- B. transitive percolation ----------------
def percolation(N, pfun, rng):
    """Rideout-Sorkin transitive percolation with element-dependent p_n.  Returns relation matrix R[i,j]=i<j."""
    R = np.zeros((N, N), dtype=bool)
    for j in range(1, N):
        p = pfun(j)
        pick = rng.random(j) < p
        if pick.any():
            idx = np.where(pick)[0]
            # j is above each chosen i and everything below them
            mask = R[:j, idx].any(axis=1) | pick
            R[:j, j] = mask
    return R


def measure(R):
    N = R.shape[0]
    r, Nk, nrel = stats(R)
    S2, S4 = actions(N, Nk)
    return dict(r=r, dMM=dim_from_r(r) if r > 0 else 12.0, n0=Nk[0] / N, n1r=Nk[1] / max(Nk[0], 1), h=height(R),
                s2=S2 / N, s4=S4 / N)


def part_B(table):
    P("")
    P("=" * 78)
    P("B/C. Classical sequential growth = transitive percolation, p(n) laws; N = 300 and 900")
    P("=" * 78)
    P("KR sets (uniform ensemble): r = 0.375 (d_MM 2.37), height 3, links/N ~ N/8.")
    P("Manifold-like test: d_MM (from r), d_chain (height ~ N^(1/d), from N=300 -> 900), and d_links (N1/N0 against the")
    P("sprinkling calibration at N=800).  Manifold-like means all three agree.")
    rng = np.random.default_rng(476)
    laws = {
        "p=0.002 (fixed)": lambda n: 0.002,
        "p=0.02 (fixed)": lambda n: 0.02,
        "p=0.2 (fixed)": lambda n: 0.2,
        "p=3/n": lambda n: min(1.0, 3.0 / n),
        "p=12/n": lambda n: min(1.0, 12.0 / n),
        "p=40/n": lambda n: min(1.0, 40.0 / n),
        "p=2/sqrt(n)": lambda n: min(1.0, 2.0 / math.sqrt(n)),
        "p=1.2/n^(1/3)": lambda n: min(1.0, 1.2 / n ** (1 / 3)),
        "p=1/n^(2/3)": lambda n: min(1.0, 1.0 / n ** (2 / 3)),
    }
    cal = {d: table[(800, d)] for d in (2, 3, 4, 5)}
    P(f"{'law':>16} | {'r':>6} {'dMM':>5} | {'h300':>5} {'h900':>5} {'dch':>5} | {'N0/N':>6} {'N1/N0':>6} {'d_lnk':>5} | S4/N")
    res = {}
    for name, pf in laws.items():
        m3 = [measure(percolation(300, pf, rng)) for _ in range(4)]
        m9 = [measure(percolation(900, pf, rng)) for _ in range(2)]
        a3 = {k: np.mean([x[k] for x in m3]) for k in m3[0]}
        a9 = {k: np.mean([x[k] for x in m9]) for k in m9[0]}
        dch = math.log(900 / 300) / math.log(a9["h"] / a3["h"]) if a9["h"] > a3["h"] * 1.01 else float("inf")
        # link-based dimension: interpolate N1/N0 over calibration d (monotone?)
        ds = np.array([2, 3, 4, 5.0]); vs = np.array([cal[int(d)]["n1r"] for d in ds])
        v = a9["n1r"]
        dl = float(np.interp(v, vs[np.argsort(vs)], ds[np.argsort(vs)])) if vs.min() <= v <= vs.max() else float("nan")
        P(f"{name:>16} | {a9['r']:.4f} {a9['dMM']:5.2f} | {a3['h']:5.1f} {a9['h']:5.1f} {dch:5.2f} | {a9['n0']:6.3f} {a9['n1r']:6.3f} {dl:5.2f} | {a9['s4']:+8.2f}")
        res[name] = (a9, dch, dl)
    return res


def smeared_actions(R, eps):
    """Smeared BD actions (Dowker-Glaser), sign convention of this script (S = 0 on flat in its own dimension, like
    the unsmeared S2, S4 above; eps = 1 reproduces them).  n(y,x) = elements strictly between."""
    N = R.shape[0]
    Rf = R.astype(np.float32)
    n = (Rf @ Rf).astype(np.float64)
    q = 1.0 - eps
    nn = n[R]
    with np.errstate(all="ignore"):
        if eps >= 1.0:
            f2 = np.where(nn == 0, 1.0, np.where(nn == 1, -2.0, np.where(nn == 2, 1.0, 0.0)))
            f4 = np.where(nn == 0, 1.0, np.where(nn == 1, -9.0, np.where(nn == 2, 16.0, np.where(nn == 3, -8.0, 0.0))))
        else:
            qn = q ** nn
            f2 = qn * (1 - 2 * eps * nn / q + eps ** 2 * nn * (nn - 1) / (2 * q ** 2))
            f4 = qn * (1 - 9 * eps * nn / q + 8 * eps ** 2 * nn * (nn - 1) / q ** 2
                       - 4 * eps ** 3 * nn * (nn - 1) * (nn - 2) / (3 * q ** 3))
    S2 = -4 * eps * (-0.5 * N + eps * f2.sum())
    S4 = -(4 / math.sqrt(6)) * math.sqrt(eps) * (-N + eps * f4.sum())
    return S2, S4


def part_A2():
    P("")
    P("=" * 78)
    P("A2. Smeared BD actions on sprinklings of dimension d (S/N); eps = smearing; N = 1200, 2 reps")
    P("    a dimension is 'preferred' by a weight exp(-S) if S/N is lowest there (and by exp(+S) if highest)")
    P("=" * 78)
    rng = np.random.default_rng(477)
    P("   eps  |  action | d=2      d=3      d=4      d=5")
    for eps in (1.0, 0.3, 0.1, 0.05):
        row2, row4 = [], []
        for d in (2, 3, 4, 5):
            a2, a4 = [], []
            for _ in range(2):
                R = relation(sprinkle(1200, d, rng))
                s2, s4 = smeared_actions(R, eps)
                a2.append(s2 / 1200); a4.append(s4 / 1200)
            row2.append(np.mean(a2)); row4.append(np.mean(a4))
        P(f"  {eps:5.2f} |  S2/N   | " + "  ".join(f"{v:+8.3f}" for v in row2))
        P(f"  {eps:5.2f} |  S4/N   | " + "  ".join(f"{v:+8.3f}" for v in row4))


def part_D(table):
    P("")
    P("=" * 78)
    P("D. Scan of growth laws p(n) = c / n^g at N = 600: is ANY law manifold-like at some dimension 3-5?")
    P("   manifold-like score = |log(N0/N measured / N0/N of sprinkling at same d_MM)| (interpolated in d, N=800 table)")
    P("   and dch (chain-length dimension) must agree with d_MM.")
    P("=" * 78)
    rng = np.random.default_rng(478)
    ds = np.array([2.0, 3.0, 4.0, 5.0])
    n0cal = np.array([table[(800, int(d))]["n0"] for d in ds])
    rcal = np.array([table[(800, int(d))]["r"] for d in ds])
    best = []
    for g in np.arange(0.0, 2.01, 0.25):
        for c in np.logspace(-3, 2.5, 28):
            pf = (lambda n, c=c, g=g: min(1.0, c / n ** g))
            R3 = percolation(250, pf, rng)
            R6 = percolation(700, pf, rng)
            m3, m6 = measure(R3), measure(R6)
            if m6["h"] <= m3["h"] * 1.02:
                continue
            dch = math.log(700 / 250) / math.log(m6["h"] / m3["h"])
            dmm = m6["dMM"]
            if not (2.0 <= dmm <= 5.0) or not (0.8 < dch/dmm < 1.25):
                continue
            # sprinkling reference N0/N at this d_MM (interpolate r -> d -> n0, at N=700~800)
            n0ref = float(np.interp(dmm, ds, n0cal))
            score = abs(math.log(max(m6["n0"], 1e-9) / n0ref))
            best.append((score, g, c, m6["r"], dmm, dch, m6["n0"], n0ref))
    best.sort()
    P("  scanned 252 laws (g 0..2 step 0.25, c 28 values log 1e-3..300)")
    if not best:
        P('  NO law passes both the d_MM-range and the chain-dimension agreement test'); return
    P("  g     c      r     d_MM   d_chain  N0/N  N0/N(sprinkle same d)  score")
    for sc, g, c, r, dmm, dch, n0, n0r in best[:10]:
        P(f"  {g:3.1f} {c:7.3f} {r:6.3f} {dmm:5.2f}  {dch:6.2f}  {n0:6.2f}  {n0r:8.2f}            {sc:5.2f}")
    P(f"  ({len(best)} had d_MM in [2,5] AND chain dimension within 25% of d_MM; best score {best[0][0] if best else float('nan'):.2f} = N0/N off by a factor {math.exp(best[0][0]) if best else float('nan'):.1f})")


if __name__ == "__main__":
    t0 = time.time()
    tab = part_A()
    res = part_B(tab)
    part_A2()
    part_D(tab)
    P(f"\nruntime {time.time() - t0:.0f} s")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w").write("\n".join(LINES) + "\n")
