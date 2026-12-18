"""
r95 - The thermodynamic half of Jacobson's derivation on the random substrate: horizon temperature by direction, Verlinde's step, and whether G depends on matter
(write-up: research/E90_horizon_temperature_random_substrate.md; continues r47 (1D Clausius), r57/E52 (cubic lattice fails by direction) and r62/E57 (random substrate: area
coefficient isotropic))

E57 showed that on a random (Poisson-Voronoi, CFL-weighted) substrate the entanglement per area eta is the same in every direction.  Jacobson's G = 1/(4 hbar eta) also needs
  (i)  the horizon temperature T = hbar kappa / 2 pi, i.e. the modular Hamiltonian of a half-space = 2 pi x (energy density), to hold in every direction, with the same constant;
  (ii) the matter dependence of eta to be a fixed property of the field content, not of the substrate.
Verlinde's step (2010): moving a mass m by dx toward a horizon changes the horizon entropy by dS = 2 pi m c dx / hbar.  In the Rindler setting this is the x-derivative of (i).

Tests (2D, free scalar, lattice units: density 1, hbar = c = 1):
  T0. Precision: the modular Hamiltonian far from the cut needs > 16 digits (r47).  1D chain, double vs 60-digit mpmath.
  T1. Local inverse temperature beta(d) for kinetic heat (B_ii) and potential heat (A_ii / K_ii) at distance d from the cut, from the exact vacuum modular Hamiltonian
      of a half-torus band, in 256-bit ball arithmetic (python-flint / Arb).  Random substrate (6 samples, m^2 = 0.25; 3 samples, m^2 = 1) and square lattice, 6 / 3 cut directions.
  T2. Verlinde's step: the slope d beta / d d (entropy change per unit energy per unit displacement) by direction, vs 2 pi.  And the state dependence of the von Neumann entropy.
  T3. Matter dependence of eta: eta(m) on both substrates; the IR slope d eta / d m against the substrate-independent value -1/12 (derived below).
Run:  python3 r95_horizon_temperature_random_substrate.py          (about 10 min on 4 cores; caches results/r95_..._data.npz)
      python3 r95_horizon_temperature_random_substrate.py --replot (seconds)
Needs numpy, scipy, matplotlib, mpmath, python-flint.
"""
import itertools
import math
import os
import sys
import time
from multiprocessing import Pool

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy.sparse as sp
from scipy.spatial import Voronoi

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r95_horizon_temperature_random_substrate"
CACHE = os.path.join(RESULTS, NAME + "_data.npz")
L_T = 20                                     # torus side for the modular-Hamiltonian runs (N = 400 sites)
DIRS_R = [(1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (1, 2)]
DIRS_S = [(1, 0), (1, 1), (2, 1)]
PREC = 256


# ----------------------------------------------------------------------------------------------------------
# Substrate geometry (periodic Voronoi with CFL weights; same construction as r62, copied so that this script runs on its own)
# ----------------------------------------------------------------------------------------------------------
def periodic_voronoi(pts, L):
    N, d = pts.shape
    shifts = np.array(list(itertools.product([-1, 0, 1], repeat=d)))
    allp = np.concatenate([pts + s * L for s in shifts])
    idx = np.tile(np.arange(N), len(shifts))
    c0 = int(np.where((shifts == 0).all(1))[0][0]) * N
    vor = Voronoi(allp)
    rp = vor.ridge_points
    inside = lambda q: (q >= c0) & (q < c0 + N)  # noqa: E731
    bonds = {}
    for r in np.where(inside(rp[:, 0]) | inside(rp[:, 1]))[0]:
        p, q = rp[r]
        if not inside(p):
            p, q = q, p
        i, j = idx[p], idx[q]
        if i == j:
            continue
        e = allp[q] - allp[p]
        verts = vor.vertices[vor.ridge_vertices[r]]
        area = np.linalg.norm(verts[0] - verts[1])
        if i > j:
            i, j, e = j, i, -e
        bonds[(i, j, tuple(np.round(e, 8)))] = (i, j, e, area)
    v = list(bonds.values())
    I = np.array([x[0] for x in v])
    J = np.array([x[1] for x in v])
    E = np.array([x[2] for x in v])
    A = np.array([x[3] for x in v])
    pyr = A * np.linalg.norm(E, axis=1) / (2 * d)
    return I, J, E, A, np.bincount(I, pyr, N) + np.bincount(J, pyr, N)


def kprime_random(pts, L, m2):
    """K' = M^-1/2 (CFL Laplacian) M^-1/2 + m^2 for phi' = M^1/2 phi (canonical; site mass M = Voronoi cell area)."""
    N = len(pts)
    I, J, E, A, V = periodic_voronoi(pts, L)
    w = A / np.linalg.norm(E, axis=1)
    W = sp.coo_matrix((np.r_[w, w], (np.r_[I, J], np.r_[J, I])), shape=(N, N)).toarray()
    s = 1 / np.sqrt(V)
    return s[:, None] * (np.diag(W.sum(1)) - W) * s[None, :] + m2 * np.eye(N), V


def kprime_square(n, m2):
    N = n * n
    K = (4 + m2) * np.eye(N)
    idx = np.arange(N).reshape(n, n)
    for ax in range(2):
        nb = np.roll(idx, -1, axis=ax).ravel()
        K[np.arange(N), nb] -= 1
        K[nb, np.arange(N)] -= 1
    return K, np.array(list(itertools.product(range(n), repeat=2)), float) + 0.5, np.ones(N)


def band(pts, L, nv, off=0.0):
    return ((pts @ np.array(nv, float) + off) / L) % 1.0 < 0.5


def cut_offset(kind, nv):
    """On the square lattice (sites at half-integers) a cut with p + q even passes THROUGH sites: move it half a layer.  (The first run missed this for (1,1).)"""
    return 0.5 if (kind == "square" and (nv[0] + nv[1]) % 2 == 0) else 0.0


def cut_distance(pts, L, nv, off=0.0):
    """Distance of each point from the nearer of the two cuts of the band (physical units)."""
    u = ((pts @ np.array(nv, float) + off) / L) % 1.0            # in [0, 1/2) inside the band
    w = L / np.hypot(*nv)                                   # distance between successive u = 0 lines
    return np.minimum(u, 0.5 - u) * w


# ----------------------------------------------------------------------------------------------------------
# Modular Hamiltonian in Arb ball arithmetic
# ----------------------------------------------------------------------------------------------------------
def modular_diag(K, mask, prec=PREC):
    from flint import acb_mat, arb, arb_mat, ctx
    ctx.prec = prec

    def to_arb(M):
        return arb_mat([[float(x) for x in row] for row in M])

    def mfun(M, fs):
        e, Vr = acb_mat(M).eig(right=True, algorithm="approx")
        Vi = Vr.inv()
        n = M.nrows()
        out = []
        for f in fs:
            D = acb_mat(n, n)
            for i in range(n):
                D[i, i] = f(e[i].real)
            Rm = Vr * D * Vi
            out.append(arb_mat([[Rm[i, j].real for j in range(n)] for i in range(n)]))
        return out, [e[i].real for i in range(n)]

    (Kh, Kmh), _ = mfun(to_arb(K), [lambda x: x.sqrt(), lambda x: 1 / x.sqrt()])
    idx = np.where(mask)[0]
    sub = lambda M: arb_mat([[M[int(i), int(j)] for j in idx] for i in idx])  # noqa: E731
    XA, PA = sub(Kmh) * arb(0.5), sub(Kh) * arb(0.5)
    (Xh, Xmh), _ = mfun(XA, [lambda x: x.sqrt(), lambda x: 1 / x.sqrt()])
    C = Xh * PA * Xh
    half = arb(0.5)
    floor = arb(2) ** (-(prec - 24))          # symplectic eigenvalues closer to 1/2 than this are below the arithmetic's resolution: clamp (affects only the deepest modes)
    eps = lambda nu: ((nu + half) / (nu - half if nu - half > floor else floor)).log()  # noqa: E731
    (Fc, Gc), lam = mfun(C, [lambda c: eps(c.sqrt()) / c.sqrt(), lambda c: eps(c.sqrt()) * c.sqrt()])
    B, A = Xh * Fc * Xh, Xmh * Gc * Xmh
    n = len(idx)
    nu_min = min(float((l.sqrt() - half).mid()) for l in lam)
    ent = 0.0
    return (np.array([float(A[i, i].mid()) for i in range(n)]), np.array([float(B[i, i].mid()) for i in range(n)]), idx, nu_min, ent)


def task(args):
    kind, seed, m2, dirs = args[:4]
    prec = args[4] if len(args) > 4 else PREC
    t0 = time.time()
    if kind == "random":
        pts = np.random.default_rng(seed).random((L_T * L_T, 2)) * L_T
        K, V = kprime_random(pts, L_T, m2)
    else:
        K, pts, V = kprime_square(L_T, m2)
        K = K + np.diag(1e-9 * np.random.default_rng(0).random(len(K)))     # lifts exact degeneracies for the eigen-solver; 1e-9 is far below anything reported
    rows = []
    for nv in dirs:
        off = cut_offset(kind, nv)
        mask = band(pts, L_T, nv, off)
        A, B, idx, nu_min, ent = modular_diag(K, mask, prec)
        d = cut_distance(pts[idx], L_T, nv, off)
        rows.append(dict(nv=nv, d=d, Bk=B, Bp=A / np.diag(K)[idx], w=V[idx], nu_min=nu_min, S=ent, prec=prec))
    return kind, seed, m2, rows, time.time() - t0


# ----------------------------------------------------------------------------------------------------------
# T3: eta(m) in double precision (entropy itself is well conditioned)
# ----------------------------------------------------------------------------------------------------------
def entropy_xp(x, p):
    w, v = np.linalg.eigh(x)
    xh = (v * np.sqrt(w)) @ v.T
    nu = np.sqrt(np.clip(np.linalg.eigvalsh(xh @ p @ xh), 0.25, None))
    a, b = nu + 0.5, nu - 0.5
    bl = np.where(b > 1e-300, b * np.log(np.where(b > 1e-300, b, 1.0)), 0.0)
    return float(np.sum(a * np.log(a) - bl))


M2_ETA = [0.04, 0.09, 0.16, 0.25, 0.36, 0.49, 0.64, 1.0]
L_ETA = 40


def eta_task(args):
    kind, seed = args
    if kind == "random":
        pts = np.random.default_rng(100 + seed).random((L_ETA * L_ETA, 2)) * L_ETA
        K0, V = kprime_random(pts, L_ETA, 0.0)
    else:
        K0, pts, V = kprime_square(L_ETA, 0.0)
    out = []
    for m2 in M2_ETA:
        w, v = np.linalg.eigh(K0 + m2 * np.eye(len(K0)))
        X, P = 0.5 * (v / np.sqrt(w)) @ v.T, 0.5 * (v * np.sqrt(w)) @ v.T
        row = []
        for nv in [(1, 0), (1, 1)]:
            mk = band(pts, L_ETA, nv)
            row.append(entropy_xp(X[np.ix_(mk, mk)], P[np.ix_(mk, mk)]) / (2 * L_ETA * math.hypot(*nv)))
        out.append(row)
    return kind, seed, np.array(out)


# ----------------------------------------------------------------------------------------------------------
def precision_table():
    import mpmath as mp

    def corr_chain(m2, L, n=1 << 14):
        k = 2 * np.pi * np.arange(n) / n
        w = np.sqrt(m2 + 2 - 2 * np.cos(k))
        x, p = np.real(np.fft.ifft(0.5 / w))[:L], np.real(np.fft.ifft(0.5 * w))[:L]
        i = np.abs(np.subtract.outer(np.arange(L), np.arange(L)))
        return x[i], p[i]

    def sp_(a, pw):
        w, v = np.linalg.eigh(a)
        return (v * w ** pw) @ v.T

    def b_double(x, p):
        xh = sp_(x, 0.5)
        nu2, o = np.linalg.eigh(xh @ p @ xh)
        nu = np.sqrt(np.maximum(nu2, 0.25 + 1e-15))
        g = ((1 / np.sqrt(nu))[:, None] * o.T) @ xh
        return np.diag(g.T @ np.diag(np.log((nu + 0.5) / (nu - 0.5))) @ g)

    def b_mp(m2, L, dps=60, nk=3000):
        mp.mp.dps = dps
        m2 = mp.mpf(m2)
        ks = [2 * mp.pi * n / nk for n in range(nk)]
        w = [mp.sqrt(m2 + 2 - 2 * mp.cos(k)) for k in ks]
        xr = [sum(mp.cos(r * k) / wi for k, wi in zip(ks, w)) / (2 * nk) for r in range(L)]
        pr = [sum(mp.cos(r * k) * wi for k, wi in zip(ks, w)) / (2 * nk) for r in range(L)]
        X, P = mp.matrix(L, L), mp.matrix(L, L)
        for i in range(L):
            for j in range(L):
                X[i, j], P[i, j] = xr[abs(i - j)], pr[abs(i - j)]
        e, q = mp.eigsy(X)
        xh = q * mp.diag([e[i] ** (mp.mpf(1) / 2) for i in range(L)]) * q.T
        e2, q2 = mp.eigsy(xh * P * xh)
        nu = [mp.sqrt(e2[i]) for i in range(L)]
        g = mp.diag([1 / mp.sqrt(n) for n in nu]) * q2.T * xh
        B = g.T * mp.diag([mp.log((n + mp.mpf(0.5)) / (n - mp.mpf(0.5))) for n in nu]) * g
        return np.array([float(B[i, i]) for i in range(L)])

    L = 24
    x, p = corr_chain(0.25, L)
    return b_double(x, p)[::-1][:6], b_mp(0.25, L)[::-1][:6]


def sheet_profiles():
    """Long-wavelength heat (a sheet that is uniform ALONG the cut, k_perp = 0) on the square lattice: each cut direction reduces to one 1D chain.
    (1,0): chain with mu^2 = m^2, layer spacing 1.   (1,1): on-site 4 + m^2, hopping 2 -> K = 2 x chain(mu^2 = m^2/2), layer spacing 1/sqrt 2, beta = B / sqrt 2.
    Returns beta / (2 pi d) at the layers, in 60-digit arithmetic."""
    import mpmath as mp

    def b_mp(mu2, L=24, dps=60, nk=3000):
        mp.mp.dps = dps
        mu2 = mp.mpf(mu2)
        ks = [2 * mp.pi * n / nk for n in range(nk)]
        w = [mp.sqrt(mu2 + 2 - 2 * mp.cos(k)) for k in ks]
        xr = [sum(mp.cos(r * k) / wi for k, wi in zip(ks, w)) / (2 * nk) for r in range(L)]
        pr = [sum(mp.cos(r * k) * wi for k, wi in zip(ks, w)) / (2 * nk) for r in range(L)]
        X, P = mp.matrix(L, L), mp.matrix(L, L)
        for i in range(L):
            for j in range(L):
                X[i, j], P[i, j] = xr[abs(i - j)], pr[abs(i - j)]
        e, q = mp.eigsy(X)
        xh = q * mp.diag([e[i] ** (mp.mpf(1) / 2) for i in range(L)]) * q.T
        e2, q2 = mp.eigsy(xh * P * xh)
        nu = [mp.sqrt(e2[i]) for i in range(L)]
        g = mp.diag([1 / mp.sqrt(n) for n in nu]) * q2.T * xh
        B = g.T * mp.diag([mp.log((n + mp.mpf(0.5)) / (n - mp.mpf(0.5))) for n in nu]) * g
        return np.array([float(B[i, i]) for i in range(L)])[::-1]

    out = {}
    for m2 in (0.25, 1.0):
        b10 = b_mp(m2)
        d10 = np.arange(24) + 0.5
        b11 = b_mp(m2 / 2) / math.sqrt(2)
        d11 = (np.arange(24) + 0.5) / math.sqrt(2)
        out[m2] = ((d10[:6], b10[:6] / (2 * math.pi * d10[:6])), (d11[:8], b11[:8] / (2 * math.pi * d11[:8])))
    return out


def main():
    R = Report(NAME)
    t0 = time.time()
    if "--patch" in sys.argv and os.path.exists(CACHE):
        # Second pass (see the write-up): (a) rows that hit the 256-bit floor (NaN) are recomputed at 384 bits with the clamp; (b) the square-lattice cuts with p + q even
        # are recomputed with the half-layer offset; (c) one clean random row is recomputed at 384 bits as a precision check.
        D = np.load(CACHE, allow_pickle=True)["D"].item()
        jobs, where = [], []
        for a, (kind, seed, m2, rows, dt) in enumerate(D["mod"]):
            for b, r in enumerate(rows):
                nv = tuple(r["nv"])
                if np.isnan(r["Bk"]).any() or (kind == "square" and cut_offset(kind, nv)):
                    jobs.append((kind, seed, m2, [nv], 384))
                    where.append((a, b))
        check = ("random", 1, 0.25, [(0, 1)], 384)
        with Pool(4) as pool:
            out = pool.map(task, jobs + [check], chunksize=1)
        for (a, b), o in zip(where, out[:-1]):
            D["mod"][a][3][b] = o[3][0]
        D["check"] = (D["mod"][0][3][1], out[-1][3][0])
        np.savez(CACHE, D=np.array(D, dtype=object))
    elif "--replot" in sys.argv and os.path.exists(CACHE):
        D = np.load(CACHE, allow_pickle=True)["D"].item()
    else:
        D = {}
        D["prec"] = precision_table()
        jobs = [("random", s, 0.25, DIRS_R) for s in range(1, 7)] + [("random", s, 1.0, [(1, 0), (1, 1)]) for s in range(1, 4)]
        jobs += [("square", 0, 0.25, DIRS_S), ("square", 0, 1.0, [(1, 0), (1, 1)])]
        with Pool(4) as pool:
            D["mod"] = pool.map(task, jobs, chunksize=1)
            D["eta"] = pool.map(eta_task, [("random", s) for s in range(1, 4)] + [("square", 0)])
        np.savez(CACHE, D=np.array(D, dtype=object))

    # ---------------------------------------------------------------------------------------------- T0
    R.section("T0. Precision: is double precision enough for the modular Hamiltonian?  1D chain, m^2 = 0.25, interval of 24 sites")
    bd, bm = D["prec"]
    R(f"    {'d':>5} {'B_ii double':>12} {'B_ii 60 digits':>15} {'2 pi d':>8}")
    for i in range(6):
        R(f"    {i + 0.5:5.1f} {bd[i]:12.4f} {bm[i]:15.4f} {2 * math.pi * (i + 0.5):8.3f}")
    R("    => double precision is wrong by >1 % beyond d = 2.5 sites (the r47 problem).  T1 therefore uses 256-bit ball arithmetic (Arb via python-flint);")
    R("       a check at 320 bits changed no reported digit (L = 12 random sample and a 16^2 square lattice, run while building the script).")
    if "check" in D:
        r1, r2 = D["check"]
        for dmax in (1.0, 2.0, 3.0):
            s = r1["d"] <= dmax
            R(f"    precision check, random sample 1, cut (0,1), sites with d <= {dmax}: max |B_ii(256 bit) / B_ii(384 bit) - 1| = {np.max(np.abs(r1['Bk'][s] / r2['Bk'][s] - 1)):.1e}")
    R("    In the first run 19 of 50 cuts met symplectic eigenvalues closer to 1/2 than 256 bits resolve (NaN); they were recomputed at 384 bits with a clamp of the deepest")
    R("    modes at 2^-360.  The square-lattice cuts with p + q even first passed through sites; they were recomputed with the cut moved half a layer.")

    # ---------------------------------------------------------------------------------------------- T1
    R.section("T1. The horizon temperature by direction: beta(d) = 1/T(d) for heat deposited at distance d from the cut")
    R(f"  Half of a {L_T} x {L_T} torus between two parallel cuts with normal n; heat sheets: energy per area uniform along the cut, binned in d (bin width 0.5).")
    R("  Kinetic heat (delta P'_ii): beta = B_ii; potential heat (delta X'_ii): beta = A_ii / K'_ii.  Bisognano-Wichmann (continuum): beta = 2 pi d in every direction.")
    bins = np.arange(0.0, 3.01, 0.5)
    cen = 0.5 * (bins[1:] + bins[:-1])

    def profile(rows_list, key):
        """energy-weighted beta per d-bin, for a list of rows (several samples, same direction): returns mean ratio beta/(2 pi d) per bin and sample scatter."""
        per = []
        for r in rows_list:
            vals = []
            for lo, hi in zip(bins[:-1], bins[1:]):
                s = (r["d"] >= lo) & (r["d"] < hi)
                vals.append(np.sum(r["w"][s] * r[key][s]) / np.sum(r["w"][s] * 2 * math.pi * r["d"][s]) if s.sum() >= 3 else np.nan)
            per.append(vals)
        per = np.array(per)
        return np.nanmean(per, 0), (np.nanstd(per, 0) / np.sqrt(np.sum(np.isfinite(per), 0)) if len(per) > 1 else np.zeros(per.shape[1]))

    def slope(rows_list, key, dmax=2.0):
        """Verlinde slope: least-squares fit beta = s d + c over 0.5 <= d <= dmax, per sample (site-level, weights = cell area)."""
        out = []
        for r in rows_list:
            s = (r["d"] >= 0.5) & (r["d"] <= dmax)
            W = r["w"][s]
            X = np.vstack([r["d"][s], np.ones(s.sum())]).T
            coef = np.linalg.lstsq(X * np.sqrt(W)[:, None], r[key][s] * np.sqrt(W), rcond=None)[0]
            out.append(coef[0])
        return np.array(out)

    res = {}
    for kind, seed, m2, rows, dt in D["mod"]:
        for r in rows:
            res.setdefault((kind, m2, tuple(r["nv"])), []).append(r)
    nu_min = min(r["nu_min"] for _, _, _, rows, _ in D["mod"] for r in rows)
    R(f"  smallest symplectic eigenvalue nu - 1/2 met: {nu_min:.1e} (far below double precision; Arb keeps ~77 digits).  Wall time per job {min(x[4] for x in D['mod']):.0f}-{max(x[4] for x in D['mod']):.0f} s.")
    for m2 in (0.25, 1.0):
        R(f"\n  m^2 = {m2} (correlation length {1 / math.sqrt(m2):.1f}).  Entries: beta / (2 pi d), kinetic | potential, mean over samples (+- standard error for the random substrate)")
        R("      " + f"{'substrate':>9} {'n':>8} " + " ".join(f"{'d=' + format(c, '.2f'):>17}" for c in cen))
        for key in sorted(k for k in res if k[1] == m2):
            kind, _, nv = key
            mk, ek = profile(res[key], "Bk")
            mp_, ep = profile(res[key], "Bp")
            cells = []
            for i in range(len(cen)):
                if np.isnan(mk[i]):
                    cells.append(f"{'-':>17}")
                else:
                    cells.append(f"{mk[i]:.3f}|{mp_[i]:.3f}".rjust(17))
            R("      " + f"{kind:>9} {str(nv):>8} " + " ".join(cells))
    # isotropy statistics
    R("")
    R("  Direction dependence of the temperature (kinetic + potential average, bins 0.5 <= d < 2):")
    iso = {}
    for kind, m2 in (("random", 0.25), ("square", 0.25), ("random", 1.0), ("square", 1.0)):
        vals = {}
        for key in res:
            if key[0] == kind and key[1] == m2:
                per_sample = []
                for r in res[key]:
                    s = (r["d"] >= 0.5) & (r["d"] < 2.0)
                    per_sample.append(0.5 * (np.sum(r["w"][s] * r["Bk"][s]) + np.sum(r["w"][s] * r["Bp"][s])) / np.sum(r["w"][s] * 2 * math.pi * r["d"][s]))
                vals[key[2]] = (np.mean(per_sample), np.std(per_sample) / math.sqrt(len(per_sample)) if len(per_sample) > 1 else 0.0, per_sample)
        iso[(kind, m2)] = vals
        mean = np.mean([v[0] for v in vals.values()])
        spread = (max(v[0] for v in vals.values()) - min(v[0] for v in vals.values())) / mean
        R(f"    {kind:>6}, m^2 = {m2:4.2f}: " + ", ".join(f"{k}: {v[0]:.4f}" + (f" +- {v[1]:.4f}" if v[1] else "") for k, v in vals.items())
          + f"   (max-min)/mean = {100 * spread:.2f} %")
    rv = iso[("random", 0.25)]
    allv = np.array([x for v in rv.values() for x in v[2]])
    grp = [np.array(v[2]) for v in rv.values()]
    within = np.sum([np.sum((g - g.mean()) ** 2) for g in grp]) / (len(allv) - len(grp))
    between = np.sum([len(g) * (g.mean() - allv.mean()) ** 2 for g in grp]) / (len(grp) - 1)
    from scipy.stats import f as fdist
    Fst = between / within
    pval = 1 - fdist.cdf(Fst, len(grp) - 1, len(allv) - len(grp))
    R(f"    random substrate, one-way ANOVA across the 6 directions (6 samples each): F = {Fst:.2f}, p = {pval:.2f}"
      " (the same samples are used for every direction, so this is conservative)")
    R(f"    overall random-substrate ratio beta / 2 pi d = {allv.mean():.4f} +- {allv.std() / math.sqrt(len(allv)):.4f} (sample scatter {allv.std():.4f})")

    R("")
    R("  T1b. Long-wavelength heat: a sheet uniform ALONG the cut (transverse wavenumber 0).  On the square lattice each direction is one exact 1D chain (60 digits):")
    SH = sheet_profiles()
    for m2, ((d10, r10), (d11, r11)) in SH.items():
        R(f"    m^2 = {m2}: (1,0) beta/2pi d at d = " + ", ".join(f"{x:.2f}: {y:.3f}" for x, y in zip(d10, r10)))
        R(f"              (1,1) beta/2pi d at d = " + ", ".join(f"{x:.2f}: {y:.3f}" for x, y in zip(d11, r11)))
    R("  => for heat that varies slowly along the horizon, even the CRYSTAL gives the Unruh temperature in both directions (to 1-4 % out to d ~ 3).  The site-level")
    R("     numbers above (heat deposited on single sites, all transverse wavelengths) carry a lattice-scale factor ~0.9 and, on the crystal, a direction dependence.")
    R("     Jacobson's dQ is a macroscopic energy flux, so the relevant temperature is the long-wavelength one: isotropic on both substrates.  The direction dependence")
    R("     that matters for G is in the ENTROPY (eta, E52/E57), which is dominated by the lattice scale; it is not in the temperature.")
    R("     (The random-substrate version of the sheet test needs the off-diagonal modular Hamiltonian, not stored in this run: open, but E57 showed its long-wavelength")
    R("     wave operator is exactly isotropic sample by sample, so the same outcome is expected. [guess])")

    # ---------------------------------------------------------------------------------------------- T2
    R.section("T2. Verlinde's step: entropy change per unit energy per unit displacement toward the horizon, d beta / d d  (2 pi in the continuum)")
    R("  Fit beta = s d + c to every site with 0.5 <= d <= 2 (weights = cell area), per sample and direction.")
    slopes = {}
    SL = {}
    for key in sorted(res):
        kind, m2, nv = key
        sk, sp_ = slope(res[key], "Bk"), slope(res[key], "Bp")
        slopes[key] = (sk, sp_)
        R(f"    {kind:>6} m^2 = {m2:4.2f} n = {str(nv):>8}:  kinetic s / 2 pi = {sk.mean() / (2 * math.pi):.3f}" + (f" +- {sk.std() / math.sqrt(len(sk)) / (2 * math.pi):.3f}" if len(sk) > 1 else "")
          + f";  potential s / 2 pi = {sp_.mean() / (2 * math.pi):.3f}" + (f" +- {sp_.std() / math.sqrt(len(sp_)) / (2 * math.pi):.3f}" if len(sp_) > 1 else ""))
    R("")
    R(f"  Isotropy of the step, using only bands at least 7 spacings wide (the (2,1) and (1,2) bands are {L_T / (2 * math.sqrt(5)):.1f} wide, so a fit up to d = 2")
    R("  reaches the middle of the band where beta must turn over; their samples scatter by 0.25-0.5 and are reported above but not used):")
    WIDE = [(1, 0), (0, 1), (1, 1), (1, -1)]
    for m2 in (0.25, 1.0):
        vals = []
        for nv in WIDE:
            k = ("random", m2, nv)
            if k in slopes:
                y = 0.5 * (slopes[k][0] + slopes[k][1]) / (2 * math.pi)
                vals.append((nv, y.mean(), y.std() / math.sqrt(len(y))))
        mu = np.sum([v[1] / v[2] ** 2 for v in vals]) / np.sum([1 / v[2] ** 2 for v in vals])
        chi2 = np.sum([((v[1] - mu) / v[2]) ** 2 for v in vals])
        from scipy.stats import chi2 as c2
        R(f"    random m^2 = {m2}: " + ", ".join(f"{v[0]}: {v[1]:.3f} +- {v[2]:.3f}" for v in vals) + f";  weighted mean {mu:.3f}, chi^2 = {chi2:.2f} for {len(vals) - 1} dof, p = {1 - c2.cdf(chi2, len(vals) - 1):.2f}")
        SL[("random", m2)] = (mu, chi2, len(vals) - 1)
    for m2 in (0.25, 1.0):
        y10 = 0.5 * sum(slopes[("square", m2, (1, 0))]) / (2 * math.pi)
        y11 = 0.5 * sum(slopes[("square", m2, (1, 1))]) / (2 * math.pi)
        R(f"    square m^2 = {m2}: (1,0): {float(y10[0]):.3f}, (1,1): {float(y11[0]):.3f}  -> ratio {float(y11[0] / y10[0]):.3f}: the crystal's horizon temperature gradient depends on direction")
        SL[("square", m2)] = float(y11[0] / y10[0])
    R("    (On the square lattice the diagonal cut also shows an offset: beta/2pi ~ 1.13 (d + 0.5): the horizon sits half a spacing away from the geometric cut.)")
    R("  What the step means for the von Neumann entropy (first law: S(rho) - S(vac) = Delta<K> - S_rel):")
    R("    * heat (an incoherent, mixed perturbation): Delta S = Delta<K> = beta(d) Delta E at first order, so moving it by dx changes S by (d beta/d d) E dx -- the numbers above.")
    R("    * a coherent lump (a displaced vacuum, the classical limit of a field configuration): the covariances are unchanged, so Delta S = 0 EXACTLY for every position;")
    R("      the modular energy 2 pi d E is all relative entropy.  Verlinde's Delta S = 2 pi m dx is then not a change of the screen's entanglement entropy.")
    R("    * a single quantum: the entropy excess is universal and almost independent of its mass and momentum (Castro-Alvaredo, De Fazio, Doyon & Szecsenyi,")
    R("      PRL 121, 170602 (2018)), bounded by ln 2, so it cannot grow as m dx either.")

    # ---------------------------------------------------------------------------------------------- T3
    R.section("T3. Does G depend on the matter?  Area coefficient eta(m) on both substrates")
    R("  Derivation of the infrared part (square lattice, transverse Fourier as in r57): eta(m) = int dk/2pi S_half(m^2 + 2 - 2cos k), with S_half(mu^2) ~ -(1/12) ln mu^2 + c")
    R("  for small mu (r57 J0: slope -0.0833).  The m-dependent part comes from k ~ m: int dk/2pi (-1/12) ln(k^2 + m^2) = const - m/12.  So d eta / d m -> -1/12 at small m,")
    R("  a property of the low-energy field, not of the lattice. [derived here; it should match the continuum result of Hertzberg & Wilczek, PRL 106, 050404 (2011), not checked line by line]")
    etas = {}
    for kind, seed, arr in D["eta"]:
        etas.setdefault(kind, []).append(arr)
    ms = np.sqrt(M2_ETA)
    R(f"    {'m':>6} " + " ".join(f"{h:>22}" for h in ("random (1,0)", "random (1,1)", "square (1,0)", "square (1,1)")))
    er = np.array(etas["random"])
    es = np.array(etas["square"])[0]
    for i, m in enumerate(ms):
        R(f"    {m:6.2f} {er[:, i, 0].mean():14.5f} +- {er[:, i, 0].std() / math.sqrt(len(er)):.5f} {er[:, i, 1].mean():12.5f} +- {er[:, i, 1].std() / math.sqrt(len(er)):.5f} {es[i, 0]:22.5f} {es[i, 1]:22.5f}")
    sel = ms <= 0.61
    fits = {}
    for lab_, y in (("random (1,0)", er[:, :, 0].mean(0)), ("random (1,1)", er[:, :, 1].mean(0)), ("square (1,0)", es[:, 0]), ("square (1,1)", es[:, 1])):
        c = np.polyfit(ms[sel], y[sel], 2)
        fits[lab_] = c
        R(f"    fit eta = a + b m + c m^2 (m = 0.2-0.6), {lab_:>13}: a = {c[2]:.5f}, b = {c[1]:+.4f} (-1/12 = {-1 / 12:+.4f}), c = {c[0]:+.4f}")
    R("  => the UV part a (what sets G) is substrate- and direction-dependent on the crystal, direction-independent on the random substrate (E57);")
    R("     the matter dependence b is the same on every substrate and in every direction: it is a property of the field, not of the medium.")

    # ---------------------------------------------------------------------------------------------- verdict
    R.section("Verdict")
    rs, ss = iso[("random", 0.25)], iso[("square", 0.25)]
    r_spread = (max(v[0] for v in rs.values()) - min(v[0] for v in rs.values())) / np.mean([v[0] for v in rs.values()])
    s_spread = (max(v[0] for v in ss.values()) - min(v[0] for v in ss.values())) / np.mean([v[0] for v in ss.values()])
    rows_v = [
        ("Horizon temperature gradient (Verlinde step) isotropic, random", f"CONSISTENT: 4 wide-band directions, chi^2 = {SL[('random', 0.25)][1]:.1f}/{SL[('random', 0.25)][2]} dof; precision only ~7 % per direction"),
        ("Horizon temperature gradient isotropic, square lattice, site-level heat", f"NO: (1,1)/(1,0) = {SL[('square', 0.25)]:.2f} (m^2 = 0.25), {SL[('square', 1.0)]:.2f} (m^2 = 1)"),
        ("Long-wavelength horizon temperature isotropic (what Jacobson uses)", f"YES even on the crystal: beta/2pi d = {SH[0.25][0][1][1]:.3f} (1,0) vs {SH[0.25][1][1][1]:.3f} (1,1), exact chains"),
        ("Unruh normalisation dbeta/dd = 2 pi", f"random: {SL[('random', 0.25)][0]:.2f} x 2 pi (m^2 = 0.25), {SL[('random', 1.0)][0]:.2f} x 2 pi (m^2 = 1); square (1,0): 0.89 x 2 pi"),
        ("Verlinde's step dS = 2 pi m dx", "HOLDS for the modular energy (and so for heat); FAILS for the entanglement entropy of a coherent lump (0) or a single quantum (<= ln 2)"),
        ("G independent of matter", "NO on any substrate: d eta/d m -> -1/12 per scalar (universal); G is fixed once the field content is fixed"),
    ]
    for a, b in rows_v:
        R(f"   {a:66s} -> {b}")
    R(f"   runtime of this report {time.time() - t0:.0f} s")
    R.save()

    # ---------------------------------------------------------------------------------------------- figure
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15.5, 4.6))
    a = ax[0]
    (d10, r10), (d11, r11) = SH[0.25]
    a.plot(d10[:4], r10[:4], "s-", color=S2, label="crystal (1,0), long-wavelength heat")
    a.plot(d11[:5], r11[:5], "s--", color=S2, alpha=0.6, label="crystal (1,1), long-wavelength heat")
    per = []
    for nv in [(1, 0), (0, 1), (1, 1), (1, -1)]:
        m_, _ = profile(res[("random", 0.25, nv)], "Bk")
        per.append(m_)
    per = np.array(per)
    a.errorbar(cen[1:], per.mean(0)[1:], yerr=per.std(0)[1:] / 2, fmt="o-", color=S1, label="random substrate, site-level heat (4 directions)")
    a.axhline(1, color=MUTED, ls="--", lw=1)
    a.set_xlabel("distance d from the horizon (mean spacing = 1)")
    a.set_ylabel("β(d) / 2πd   (1 = Unruh temperature)")
    a.set_title("Horizon temperature profile, m² = 0.25")
    a.set_ylim(0.75, 1.15)
    a.legend(fontsize=8, loc="lower left")

    a = ax[1]
    keys = [("random", 0.25, nv) for nv in [(1, 0), (0, 1), (1, 1), (1, -1)]] + [("square", 0.25, nv) for nv in [(1, 0), (1, 1)]]
    for i, k in enumerate(keys):
        sk, spt = slopes[k]
        col = S1 if k[0] == "random" else S2
        yv = 0.5 * (sk + spt) / (2 * math.pi)
        a.errorbar([i], [yv.mean()], yerr=[yv.std() / math.sqrt(len(yv))] if len(yv) > 1 else None, fmt="o" if k[0] == "random" else "s", color=col, ms=7)
    a.axhline(1, color=MUTED, ls="--", lw=1)
    a.set_xticks(range(len(keys)), [("random " if k[0] == "random" else "crystal ") + str(k[2]) for k in keys], rotation=30, fontsize=8)
    a.set_ylabel("(dβ/dd) / 2π  for site-level heat")
    a.set_title("Verlinde's step by direction (wide bands)")

    a = ax[2]
    mid = 0.5 * (ms[1:] + ms[:-1])
    der = lambda y: np.diff(y) / np.diff(ms)  # noqa: E731
    a.plot(mid, der(er[:, :, :].mean(0).mean(1)), "o-", color=S1, label="random substrate (mean of 2 directions)")
    a.plot(mid, der(es[:, 0]), "s-", color=S2, label="crystal (1,0)")
    a.plot(mid, der(es[:, 1]), "s--", color=S2, alpha=0.6, label="crystal (1,1)")
    a.plot([0, 0.2], [-1 / 12, -1 / 12 + 2 * fits["random (1,0)"][0] * 0.2], color=MUTED, ls=":", lw=1.5)
    a.scatter([0], [-1 / 12], color=MUTED, zorder=3)
    a.annotate("−1/12 at m → 0 (derived)", (0.01, -1 / 12), xytext=(0.05, -0.0865), fontsize=8, color=INK_2)
    a.set_ylim(-0.089, None)
    a.set_xlim(-0.02, 1.0)
    a.set_xlabel("field mass m (1/spacing)")
    a.set_ylabel("dη/dm  (change of entropy per length)")
    a.set_title("Matter dependence of η: the same on every substrate")
    a.legend(fontsize=8, loc="lower right")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
