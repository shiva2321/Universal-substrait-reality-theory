"""
r62 - Is the substrate the same in every direction?  Isotropy of a RANDOM substrate (agenda Q2; write-up research/E57_isotropy_random_substrate.md)

E52 (r57) found that on a cubic lattice the entanglement area coefficient eta, and so Jacobson's G = 1/(4 hbar eta), depends on the orientation of the
horizon: (110) +16 %, (111) +27 %, with a cusp at lattice planes.  Hypothesis [guess, agenda Q2]: a random substrate (points scattered at random, as in a
causal set) averages the direction dependence away.  This script tests that with a free scalar field on random Voronoi/Delaunay graphs.

Substrates (lattice units: density 1, so the mean spacing a = n^(-1/d) = 1; hbar = 1):
  * Poisson: N uniform random points on a periodic box (torus).  Neighbours = Delaunay; two choices of couplings:
      - "unit":  every Delaunay bond has stiffness 1, every site mass 1 (the naive random graph);
      - "CFL":   Christ-Friedberg-Lee (1982) weights  w_ij = (Voronoi facet area)/(bond length), site mass = Voronoi cell volume.
                 This is the finite-volume Laplacian; it is exact for linear fields.
  * Lloyd-relaxed: Poisson points moved to their Voronoi centroids 20 times (a more even, partly hyperuniform random set).
  * Square / cubic lattice: the reference (E52).

Tests
  W1  Long-wavelength wave speed vs direction: the homogenised stiffness tensor D (exact, by solving for the non-affine corrector on the torus).
      Speed^2 along n = n.D.n / density.  Anisotropy (max-min)/mean vs N.
  W2  Short-wavelength wave speed vs direction (dispersion, O(k^2 a^2)) and disorder scattering (Rayleigh) from the exact spectrum.
  E1  2D entanglement area coefficient eta(theta) for straight cuts at 9 orientations, sizes L = 30..80; noise across samples vs across positions.
  E2  3D eta for (100), (110), (111) cuts: random vs cubic, same size, same mass.
  E3  Wavy cut: does delta S grow linearly in the amplitude (a cusp, as on the square lattice) or quadratically (smooth continuum area law)?
  B   Comparison with measurements: light-speed isotropy, preferred-frame gravity (PPN alpha_2), photon time of flight (GRB 221009A), and survival of
      PeV photons from the Crab (scattering).

Run:  python3 research/r62_isotropy_random_substrate.py            (about 15-20 min on 4 cores; caches data in results/r62_..._data.npz)
      python3 research/r62_isotropy_random_substrate.py --replot   (re-uses the cache, redraws the figure, reprints the report)
"""
import itertools
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.spatial import ConvexHull, Voronoi

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r62_isotropy_random_substrate"
R = Report(NAME)
T0 = time.time()
CACHE = os.path.join(RESULTS, NAME + "_data.npz")
REPLOT = "--replot" in sys.argv and os.path.exists(CACHE)
# Each section is computed only if its data are not in the cache yet (delete the cache file to recompute everything).
OLD = dict(np.load(CACHE)) if os.path.exists(CACHE) else {}


def need(key):
    return key not in OLD


# ----------------------------------------------------------------------------------------------------------
# Geometry: periodic Voronoi tessellation, Laplacians, homogenisation, Lloyd relaxation
# ----------------------------------------------------------------------------------------------------------
def periodic_voronoi(pts, L, want_centroid=False):
    """Voronoi of points in the torus [0,L)^d.  Returns bonds (I<J, displacement E = x_J - x_I across the torus), facet measure A, cell volume V."""
    N, d = pts.shape
    shifts = np.array(list(itertools.product([-1, 0, 1], repeat=d)))
    allp = np.concatenate([pts + s * L for s in shifts])
    idx = np.tile(np.arange(N), len(shifts))
    c0 = int(np.where((shifts == 0).all(1))[0][0]) * N
    vor = Voronoi(allp)
    C = np.empty((N, d))
    if want_centroid:
        for i in range(N):
            vv = vor.vertices[vor.regions[vor.point_region[c0 + i]]]
            h = ConvexHull(vv)
            m = vv.mean(0)
            tri = vv[h.simplices]
            if d == 2:
                u1, u2 = tri[:, 0] - m, tri[:, 1] - m
                vol = 0.5 * np.abs(u1[:, 0] * u2[:, 1] - u1[:, 1] * u2[:, 0])
                cen = (tri.sum(1) + m) / 3
            else:
                vol = np.abs(np.einsum("ij,ij->i", tri[:, 0] - m, np.cross(tri[:, 1] - m, tri[:, 2] - m))) / 6
                cen = (tri.sum(1) + m) / 4
            C[i] = (vol[:, None] * cen).sum(0) / vol.sum()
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
        if d == 2:
            area = np.linalg.norm(verts[0] - verts[1])
        else:
            n = e / np.linalg.norm(e)
            u = verts - verts.mean(0)
            ax1 = u[0] - n * (u[0] @ n)
            ax1 /= np.linalg.norm(ax1)
            ang = np.arctan2(u @ np.cross(n, ax1), u @ ax1)
            u = u[np.argsort(ang)]
            area = 0.5 * abs(np.sum(np.cross(u, np.roll(u, -1, 0)) @ n))
        if i > j:
            i, j, e = j, i, -e
        bonds[(i, j, tuple(np.round(e, 8)))] = (i, j, e, area)
    vals = list(bonds.values())
    I = np.array([v[0] for v in vals])
    J = np.array([v[1] for v in vals])
    E = np.array([v[2] for v in vals])
    A = np.array([v[3] for v in vals])
    # cell volume by the pyramid rule: each facet is a pyramid base at height l/2 from the site, volume A (l/2) / d
    pyr = A * np.linalg.norm(E, axis=1) / (2 * d)
    V = np.bincount(I, pyr, N) + np.bincount(J, pyr, N)
    return (I, J, E, A, V, C) if want_centroid else (I, J, E, A, V)


def lap(N, I, J, w):
    W = sp.coo_matrix((np.r_[w, w], (np.r_[I, J], np.r_[J, I])), shape=(N, N)).tocsr()
    return (sp.diags(np.asarray(W.sum(1)).ravel()) - W).tocsr()


def homog(N, I, J, E, w, vol):
    """Exact homogenised stiffness tensor: D_ab = (1/V) sum_bonds w (g_a.e + du)(g_b.e + du), with the periodic corrector u minimising the energy."""
    d = E.shape[1]
    m = len(I)
    Lm = lap(N, I, J, w)
    B = sp.coo_matrix((np.r_[w, -w], (np.r_[I, J], np.r_[np.arange(m), np.arange(m)])), shape=(N, m)).tocsr()
    G = []
    for a in range(d):
        u = spl.cg(Lm, B @ E[:, a], rtol=1e-10, atol=1e-10 * math.sqrt(N), maxiter=20000)[0]
        G.append(u[J] - u[I] + E[:, a])
    return np.array([[np.sum(w * G[a] * G[b]) / vol for b in range(d)] for a in range(d)])


def lloyd(pts, L, iters):
    p = pts.copy()
    for _ in range(iters):
        p = periodic_voronoi(p, L, True)[-1] % L
    return p


def s_small_k(pts, L, nmax=3):
    """Mean structure factor S(k) over the smallest box wave vectors (|n| <= nmax).  Poisson: 1.  Hyperuniform: -> 0."""
    out = []
    for n in itertools.product(range(-nmax, nmax + 1), repeat=pts.shape[1]):
        if any(n) and np.linalg.norm(n) <= nmax:
            k = 2 * np.pi * np.array(n) / L
            out.append(abs(np.exp(1j * pts @ k).sum()) ** 2 / len(pts))
    return float(np.mean(out))


def stiffness(pts, L, weights):
    """Return (sparse Laplacian, site masses) for a random substrate."""
    N = len(pts)
    I, J, E, A, V = periodic_voronoi(pts, L)
    if weights == "cfl":
        return lap(N, I, J, A / np.linalg.norm(E, axis=1)), V
    return lap(N, I, J, np.ones(len(I))), np.ones(N)


def kprime(Lm, M, m2):
    """Canonical rescaling phi' = M^(1/2) phi: H = pi'^2/2 + phi'.K'.phi'/2 with K' = M^-1/2 Lap M^-1/2 + m^2 (entanglement of site sets is unchanged)."""
    s = 1 / np.sqrt(M)
    return s[:, None] * Lm.toarray() * s[None, :] + m2 * np.eye(len(M))


def kmat_cubic(n, d, m2):
    N = n ** d
    K = (2 * d + m2) * np.eye(N)
    idx = np.arange(N).reshape((n,) * d)
    for ax in range(d):
        nb = np.roll(idx, -1, axis=ax).ravel()
        K[np.arange(N), nb] -= 1
        K[nb, np.arange(N)] -= 1
    pts = np.array(list(itertools.product(range(n), repeat=d)), float) + 0.5   # +0.5: no site sits exactly on a cut
    return K, pts


# ----------------------------------------------------------------------------------------------------------
# Gaussian-state entropy (same routine as r57)
# ----------------------------------------------------------------------------------------------------------
def corr(K):
    w, v = np.linalg.eigh(K)
    return 0.5 * (v / np.sqrt(w)) @ v.T, 0.5 * (v * np.sqrt(w)) @ v.T


def entropy_xp(x, p):
    w, v = np.linalg.eigh(x)
    xh = (v * np.sqrt(w)) @ v.T
    nu = np.sqrt(np.clip(np.linalg.eigvalsh(xh @ p @ xh), 0.25, None))
    a, b = nu + 0.5, nu - 0.5
    bl = np.where(b > 1e-300, b * np.log(np.where(b > 1e-300, b, 1.0)), 0.0)
    return float(np.sum(a * np.log(a) - bl))


def region_S(X, P, mask):
    return entropy_xp(X[np.ix_(mask, mask)], P[np.ix_(mask, mask)])


def band(pts, L, nv, shift=0.0):
    """Half of the torus between two parallel cuts with integer normal nv: u = (nv.x)/L + shift (mod 1) < 1/2.  Total cut area = 2 L^(d-1) |nv|."""
    return ((pts @ np.array(nv, float)) / L + shift) % 1.0 < 0.5


def fit_line(x, y):
    c, cov = np.polyfit(x, y, 1, cov=True)
    return c, np.sqrt(np.diag(cov))


if not REPLOT:
    DATA = dict(OLD)

    # ======================================================================================================
    # W1. Long-wavelength wave speed vs direction (homogenised stiffness tensor)
    # ======================================================================================================
    W1 = {}
    rng = np.random.default_rng(11)
    for d, Ns, reps in ([] if not need("W1") else [(2, [400, 1600, 6400, 25600], 8), (3, [343, 1000, 2744, 8000], 6)]):
        for N in Ns:
            L = N ** (1 / d)
            an_u, an_c, cu = [], [], []
            for _ in range(reps):
                pts = rng.random((N, d)) * L
                I, J, E, A, V = periodic_voronoi(pts, L)
                Du = homog(N, I, J, E, np.ones(len(I)), L ** d)
                Dc = homog(N, I, J, E, A / np.linalg.norm(E, axis=1), L ** d)
                eu, ec = np.linalg.eigvalsh(Du), np.linalg.eigvalsh(Dc)
                an_u.append((eu[-1] - eu[0]) / eu.mean())
                an_c.append((ec[-1] - ec[0]) / ec.mean())
                cu.append(eu.mean())
            W1[(d, N)] = (np.mean(an_u), np.std(an_u), np.max(an_c), np.mean(cu))
            print(f"W1 d={d} N={N} done {time.time()-T0:.0f}s", flush=True)
    if W1:
        DATA["W1"] = np.array([[d, N, *v] for (d, N), v in W1.items()])

    # ======================================================================================================
    # W2. Dispersion and scattering from the exact spectrum of the CFL Laplacian
    # ======================================================================================================
    def spectrum_scan(pts, L, nmax, per_shell=4):
        d = pts.shape[1]
        N = len(pts)
        Lm, M = stiffness(pts, L, "cfl")
        K = kprime(Lm, M, 0.0)
        w2, v = np.linalg.eigh(K)
        om = np.sqrt(np.clip(w2, 0, None))
        shells = {}
        for n in itertools.product(range(-nmax, nmax + 1), repeat=d):
            n = np.array(n)
            r = np.linalg.norm(n)
            if r == 0 or r > nmax or n[0] < 0 or (n[0] == 0 and (n[1:] < 0).any()):
                continue
            shells.setdefault(round(r, 6), []).append(n)
        rows = []
        for r, ns in sorted(shells.items()):
            for n in ns[:per_shell]:
                kv = 2 * np.pi * n / L
                k = np.linalg.norm(kv)
                psi = np.sqrt(M) * np.exp(1j * pts @ kv)
                wt = (v.T @ psi.real) ** 2 + (v.T @ psi.imag) ** 2
                wt /= wt.sum()
                win = np.abs(om - k) < 0.5 * k
                wbar = np.sum(wt[win] * om[win]) / wt[win].sum()
                ts = np.linspace(0, 12 * np.pi / k, 300)
                Ct = np.abs((wt[None, :] * np.exp(-1j * om[None, :] * ts[:, None])).sum(1)) ** 2
                m = Ct > 0.3
                gam = np.polyfit(ts[m], -np.log(Ct[m]), 1)[0] if m.sum() > 5 else np.nan
                # angle to the nearest box axis (2D: 0..45 deg; 3D: angle to the nearest of x,y,z)
                ang = math.degrees(math.acos(np.abs(n).max() / np.linalg.norm(n)))
                # level spacing at omega = k (continuum density of states): 2D 2 pi/(V k), 3D 2 pi^2/(V k^2)
                dlev = 2 * np.pi / (L ** 2 * k) if d == 2 else 2 * np.pi ** 2 / (L ** 3 * k ** 2)
                rows.append((k, ang, 1 - wbar / k, gam, dlev))
        return np.array(rows)

    W2 = {}
    rng = np.random.default_rng(12)
    for tag, d, N, nmax, reps, relax in ([] if not need("W2|2D Poisson|0") else [("2D Poisson", 2, 6400, 22, 2, 0), ("2D Lloyd-20", 2, 6400, 22, 1, 20),
                                         ("3D Poisson", 3, 4096, 7, 2, 0), ("3D Poisson N=2744", 3, 2744, 6, 1, 0)]):
        L = N ** (1 / d)
        for rep in range(reps):
            pts = rng.random((N, d)) * L
            if relax:
                pts = lloyd(pts, L, relax)
            W2[(tag, rep)] = (spectrum_scan(pts, L, nmax), s_small_k(pts, L))
            print(f"W2 {tag} rep {rep} done {time.time()-T0:.0f}s", flush=True)
    for (tag, rep), (rows, sk) in W2.items():
        DATA[f"W2|{tag}|{rep}"] = rows
        DATA[f"W2S|{tag}|{rep}"] = np.array([sk])

    # ======================================================================================================
    # E1. 2D entanglement area coefficient vs orientation
    # ======================================================================================================
    M2_2D = 0.04
    OR2 = [(1, 0), (3, 1), (2, 1), (1, 1), (1, 2), (1, 3), (0, 1), (-1, 1), (-1, 2)]
    SHIFTED2 = [(1, 0), (0, 1), (1, 1)]

    def eta_set(X, P, pts, L, ors, shifted, dim):
        out = []
        for o in ors:
            out.append(region_S(X, P, band(pts, L, o)) / (2 * L ** (dim - 1) * np.linalg.norm(o)))
        for o in shifted:
            out.append(region_S(X, P, band(pts, L, o, 0.25)) / (2 * L ** (dim - 1) * np.linalg.norm(o)))
        return out

    if need("E1"):
        rng = np.random.default_rng(31)
        E1 = []
        K, pc = kmat_cubic(60, 2, M2_2D)
        X, P = corr(K)
        DATA["E1_square"] = np.array(eta_set(X, P, pc + np.array([1e-3, 3e-3]), 60.0, OR2, SHIFTED2, 2))
        print(f"E1 square done {time.time()-T0:.0f}s", flush=True)
        for Lb, reps in [(30, 12), (45, 8), (60, 6), (80, 3)]:
            for rep in range(reps):
                pts = rng.random((Lb * Lb, 2)) * Lb
                Lm, M = stiffness(pts, float(Lb), "cfl")
                X, P = corr(kprime(Lm, M, M2_2D))
                E1.append([Lb, rep] + eta_set(X, P, pts, float(Lb), OR2, SHIFTED2, 2))
            print(f"E1 L={Lb} done {time.time()-T0:.0f}s", flush=True)
        DATA["E1"] = np.array(E1)

    # ======================================================================================================
    # E2. 3D entanglement: (100), (110), (111) cuts, random vs cubic (L = 16, m^2 = 0.25)
    # ======================================================================================================
    M2_3D = 0.25
    OR3 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, -1, 0), (1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]
    SHIFTED3 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    if need("E2"):
        rng = np.random.default_rng(32)
        K, pc = kmat_cubic(16, 3, M2_3D)
        X, P = corr(K)
        DATA["E2_cubic"] = np.array(eta_set(X, P, pc + np.array([1e-3, 3e-3, 7e-3]), 16.0, OR3, SHIFTED3, 3))
        print(f"E2 cubic done {time.time()-T0:.0f}s", flush=True)
        E2 = []
        for rep in range(4):
            pts = rng.random((16 ** 3, 3)) * 16.0
            Lm, M = stiffness(pts, 16.0, "cfl")
            X, P = corr(kprime(Lm, M, M2_3D))
            E2.append(eta_set(X, P, pts, 16.0, OR3, SHIFTED3, 3))
            print(f"E2 random rep {rep} done {time.time()-T0:.0f}s", flush=True)
        DATA["E2"] = np.array(E2)

    # ======================================================================================================
    # E3. Wavy cut on the 2D torus (L = 60, m^2 = 0.04): band between y = y0 + h sin(2 pi x/L + phi) and y0 + L/2 + h sin(2 pi x/L + phi).
    #     Each sample is cut with 4 phases phi and both signs of h; delta S is averaged over these 8 versions to beat down site noise.
    # ======================================================================================================
    HS = np.array([0, 1, 2, 3, 4, 6, 8], float)
    PHASES = np.arange(4) * np.pi / 2

    def wavy(pts, L, h, phi):
        y = (pts[:, 1] - 0.25 * L - h * np.sin(2 * np.pi * pts[:, 0] / L + phi)) % L
        return y < L / 2

    def wavy_scan(X, P, pts):
        s0 = region_S(X, P, wavy(pts, 60.0, 0.0, 0.0))
        out = np.zeros((len(PHASES) * 2, len(HS)))
        for i, (phi, sg) in enumerate(itertools.product(PHASES, (1, -1))):
            out[i] = [0.0] + [region_S(X, P, wavy(pts, 60.0, sg * h, phi)) - s0 for h in HS[1:]]
        return out

    if need("E3v2"):
        rng = np.random.default_rng(33)
        K, pc = kmat_cubic(60, 2, M2_2D)
        X, P = corr(K)
        DATA["E3_square"] = wavy_scan(X, P, pc + np.array([1e-3, 3e-3]))
        E3, eta3 = [], []
        for rep in range(6):
            pts = rng.random((3600, 2)) * 60.0
            Lm, M = stiffness(pts, 60.0, "cfl")
            X, P = corr(kprime(Lm, M, M2_2D))
            E3.append(wavy_scan(X, P, pts))
            eta3.append(region_S(X, P, wavy(pts, 60.0, 0.0, 0.0)) / 120.0)   # eta of this sample from the straight cut
            print(f"E3 rep {rep} done {time.time()-T0:.0f}s", flush=True)
        DATA["E3v2"] = np.array(E3)
        DATA["E3_eta"] = np.array(eta3)
        DATA["HS"] = HS
    os.makedirs(RESULTS, exist_ok=True)
    np.savez(CACHE, **DATA)

D = dict(np.load(CACHE))
OR2 = [(1, 0), (3, 1), (2, 1), (1, 1), (1, 2), (1, 3), (0, 1), (-1, 1), (-1, 2)]
OR3 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, -1, 0), (1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]
HS = D["HS"]
R(f"r62: isotropy of a random substrate.  Lattice units: density 1 (mean spacing a = 1), hbar = 1; CFL wave speed c = 1.")

# ----------------------------------------------------------------------------------------------------------
R.section("W1. Long-wavelength wave speed vs direction: homogenised stiffness tensor D of one random sample (exact corrector solve)")
R("  speed^2 along n = n.D.n / (mass density).  Anisotropy = (largest - smallest eigenvalue of D) / mean.  Speed anisotropy = half of that.")
R(f"  {'d':>2} {'N':>6} {'unit graph: aniso (mean +- sd)':>32} {'mean D':>8} {'CFL weights: max aniso':>24}")
W1 = D["W1"]
for row in W1:
    d, N, am, asd, ac, cu = row
    R(f"  {int(d):>2} {int(N):>6} {am:>20.4f} +- {asd:.4f} {cu:>12.3f} {ac:>20.1e}")
W1FIT = {}
for d in (2, 3):
    r = W1[W1[:, 0] == d]
    (p, c0), _ = np.polyfit(np.log(r[:, 1]), np.log(r[:, 2]), 1), None
    W1FIT[d] = (p, math.exp(c0))
    R(f"  d={d}: unit-graph anisotropy ~ {math.exp(c0):.2f} N^({p:.3f})   (central limit: N^-0.5).")
R("  CFL weights: D = identity to rounding error in EVERY sample.  Reason [exact identity]: sum over Voronoi facets of (A/l) e e^T = V x identity,")
R("  and a linear field is an exact solution (each closed cell has sum A n = 0), so the corrector vanishes.  The long-wavelength speed is")
R("  exactly isotropic sample by sample, not only on average.  The naive unit graph is isotropic only on average, with sample noise ~ N^-1/2.")

# ----------------------------------------------------------------------------------------------------------
R.section("W2. Short waves: dispersion  1 - omega/(c k) = beta (k a)^2 + ...  and disorder scattering rate Gamma (CFL substrates)")
W2keys = sorted({k.split("|")[1] for k in D if k.startswith("W2|")})
BETA = {}
SCAT = {}
for tag in W2keys:
    reps = sorted(k for k in D if k.startswith(f"W2|{tag}|"))
    rows = np.concatenate([D[k] for k in reps])
    sk = np.mean([D[k.replace("W2|", "W2S|")][0] for k in reps])
    d = 2 if tag.startswith("2D") else 3
    sel = rows[:, 0] <= 0.8
    # beta per angle class: fit (1-omega/k) = beta k^2 + b4 k^4 over k <= 0.8
    angs = rows[:, 1]
    if d == 2:
        classes = [("near axis (<15 deg)", angs < 15), ("15-30 deg", (angs >= 15) & (angs < 30)), ("near diagonal (>=30 deg)", angs >= 30)]
    else:
        classes = [("near (100) (<20 deg)", angs < 20), ("20-40 deg", (angs >= 20) & (angs < 40)), ("near (111) (>=40 deg)", angs >= 40)]
    R(f"  {tag}: {len(reps)} sample(s), small-k structure factor S = {sk:.3f} (Poisson 1).")
    bl = []
    for lab_, m in classes:
        mm = sel & m & (rows[:, 0] > 0)
        if mm.sum() < 3:
            continue
        A_ = np.vstack([rows[mm, 0] ** 2, rows[mm, 0] ** 4]).T
        (b2, b4), *_ = np.linalg.lstsq(A_, rows[mm, 2], rcond=None)
        bl.append(b2)
        R(f"      beta [{lab_:>24}] = {b2:.4f}   ({mm.sum()} wave vectors, k <= 0.8)")
    BETA[tag] = bl
    R(f"      spread of beta between angle classes: {(max(bl)-min(bl))/np.mean(bl)*100:.1f} %")
    # scattering: keep points where Gamma > 3 x level spacing (resolvable) and k <= 2.5
    ok = np.isfinite(rows[:, 3]) & (rows[:, 3] > 3 * rows[:, 4]) & (rows[:, 0] <= 2.5)
    if ok.sum() > 4:
        (pp, lc), err = fit_line(np.log(rows[ok, 0]), np.log(rows[ok, 3]))
        Bfix = float(np.exp(np.mean(np.log(rows[ok, 3]) - (d + 1) * np.log(rows[ok, 0]))))
        SCAT[tag] = (pp, err[0], Bfix, rows[ok, 0].min(), rows[ok, 0].max(), rows[ok])
        R(f"      scattering: Gamma ~ k^{pp:.2f} +- {err[0]:.2f} over k = {rows[ok,0].min():.2f}..{rows[ok,0].max():.2f} ({ok.sum()} resolvable points;"
          f" Rayleigh predicts k^{d+1});  with the Rayleigh power fixed: Gamma = {Bfix:.4f} c k^{d+1} a^{d}")
        # anisotropy of Gamma: residual vs angle
        res = np.log(rows[ok, 3]) - (lc + pp * np.log(rows[ok, 0]))
        lo, hi = res[rows[ok, 1] < 15].mean(), res[rows[ok, 1] >= 30].mean()
        R(f"      Gamma near axis vs near diagonal (mean log residual): {lo:+.3f} vs {hi:+.3f}  (no direction dependence beyond noise if similar)")
def _rows(tag):
    return np.concatenate([D[k] for k in sorted(D) if k.startswith(f"W2|{tag}|")])
rp_, rl_ = _rows("2D Poisson"), _rows("2D Lloyd-20")
GAM_RATIO = {}
for k0 in (1.2, 1.5):
    sp_ = np.abs(rp_[:, 0] - k0) < 0.1
    sl_ = np.abs(rl_[:, 0] - k0) < 0.1
    GAM_RATIO[k0] = np.nanmedian(rl_[sl_, 3]) / np.nanmedian(rp_[sp_, 3])
R("  Lloyd-relaxed vs Poisson (2D), same k: Gamma(Lloyd)/Gamma(Poisson) = " + ", ".join(f"{v:.3f} at k = {k}" for k, v in GAM_RATIO.items())
  + "  (Lloyd values near the resolution limit; upper bounds).")
sq_beta = (1 / 24, 1 / 48)
R(f"  Reference, square lattice: omega = 2 sqrt(sin^2(kx/2) + sin^2(ky/2)): beta(axis) = 1/24 = {1/24:.4f}, beta(diagonal) = 1/48 = {1/48:.4f}: 100 % anisotropy.")
R(f"  Reference, cubic lattice: beta(n) = (n_x^4+n_y^4+n_z^4)/24: (100) {1/24:.4f}, (111) {1/72:.4f}: a factor 3.")

# ----------------------------------------------------------------------------------------------------------
R.section("E1. 2D entanglement: area coefficient eta(theta) of straight cuts, CFL Poisson substrate, m^2 = 0.04 (as E52)")
sqv = D["E1_square"]
R("  Square lattice 60 x 60 (E52 reproduced): eta(theta)/eta(0) = " + ", ".join(f"{o}: {sqv[i]/sqv[0]:.3f}" for i, o in enumerate(OR2[:4])) + f";  eta(0) = {sqv[0]:.5f}")
E1 = D["E1"]
no = len(OR2)
E1SUM = {}
R(f"  {'L':>4} {'samples':>7} {'<eta>':>8} {'sd(eta) across samples':>23} {'sd across 9 angles':>19} {'sd across 2 positions':>22} {'ensemble eta(theta)/<eta>: min..max':>38}")
for Lb in sorted(set(E1[:, 0])):
    r = E1[E1[:, 0] == Lb][:, 2:]
    eta_or = r[:, :no]
    eta_sh = r[:, no:]
    base = np.array([eta_or[:, OR2.index(o)] for o in [(1, 0), (0, 1), (1, 1)]]).T
    mean = eta_or.mean()
    sd_samples = np.std(eta_or.mean(1), ddof=1) / mean if len(r) > 1 else np.nan
    sd_angles = np.mean(np.std(eta_or, axis=1, ddof=1)) / mean
    sd_pos = np.sqrt(np.mean((base - eta_sh) ** 2) / 2) / mean
    ens = eta_or.mean(0) / mean
    ens_err = eta_or.std(0, ddof=1) / np.sqrt(len(r)) / mean
    E1SUM[int(Lb)] = (mean, sd_samples, sd_angles, sd_pos, ens, ens_err)
    R(f"  {int(Lb):>4} {len(r):>7} {mean:>8.5f} {sd_samples*100:>21.2f} % {sd_angles*100:>17.2f} % {sd_pos*100:>20.2f} % {ens.min():>18.3f} .. {ens.max():.3f}")
Ls = np.array(sorted(E1SUM))
pa = np.polyfit(np.log(Ls), np.log([E1SUM[l][2] for l in Ls]), 1)[0]
pp_ = np.polyfit(np.log(Ls), np.log([E1SUM[l][3] for l in Ls]), 1)[0]
R(f"  Scaling with size: sd across angles ~ L^{pa:.2f}, sd across positions ~ L^{pp_:.2f}  (independent boundary pieces: L^-0.5).")
# Pooled test of 'eta does not depend on theta': per-cut noise modelled as sigma_L / sqrt(|n|) (a cut with normal (p,q) is |n| times longer),
# sigma_L estimated from ALL cuts at that size (individual 3-12-sample standard deviations are too noisy to use as error bars).
LEN2 = np.array([np.hypot(*o) for o in OR2])
chi2_tot, dof_tot = 0.0, 0
R("  Pooled test (noise model sigma_L/sqrt(|n|), sigma_L from all cuts at that size):")
for Lb in Ls:
    r = E1[E1[:, 0] == Lb][:, 2:2 + no]
    z = (r / r.mean(1, keepdims=True) - 1) * np.sqrt(LEN2)          # within-sample deviations, scaled to a (1,0)-length cut
    sig = np.sqrt(np.sum(z ** 2) / (z.size - len(r)))
    dev = r.mean(0) / r.mean() - 1
    err = sig / np.sqrt(LEN2) / np.sqrt(len(r))
    c2 = float(np.sum((dev / err) ** 2))
    chi2_tot += c2
    dof_tot += no - 1
    E1SUM[int(Lb)] = E1SUM[int(Lb)][:5] + (err, sig)
    R(f"    L = {int(Lb):>2}: sigma_L = {sig*100:.1f} %;  chi^2 = {c2:.1f} for {no-1} dof;  largest |deviation| = {np.max(np.abs(dev))*100:.1f} % ({np.max(np.abs(dev)/err):.1f} sigma)")
from scipy.stats import chi2 as _chi2  # noqa: E402
R(f"    all sizes: chi^2 = {chi2_tot:.1f} for {dof_tot} dof, p = {_chi2.sf(chi2_tot, dof_tot):.2f}.  Square lattice for comparison: +10 to +12 % at every tilted angle.")
e60 = E1SUM[60]
R("  Ensemble mean at L = 60, eta(theta)/<eta> (pooled errors): " + ", ".join(f"{o}: {e60[4][i]:.3f}+-{e60[5][i]:.3f}" for i, o in enumerate(OR2)))
R("  Reading: the ensemble-mean eta(theta) is flat within the pooled errors (p above), while the square lattice is 10-12 % off at every tilted")
R("  angle.  Within one sample, eta differs between directions by about as much as two parallel cuts of the SAME direction at different")
R("  positions differ (compare sigma_L with the 'positions' column for |n| = 1 cuts): position noise from which random sites sit at the cut,")
R("  not a direction dependence.  The noise falls with size (sigma_L ~ L^-0.6 here; L^-1/2 expected for independent boundary pieces).")

# ----------------------------------------------------------------------------------------------------------
R.section("E2. 3D entanglement, L = 16, m^2 = 0.25: (100), (110), (111) cuts, cubic lattice vs 4 random CFL samples")
cu = D["E2_cubic"]
cls = {"(100)": [0, 1, 2], "(110)": [3, 4, 5, 6], "(111)": [7, 8, 9, 10]}
c100 = cu[cls["(100)"]].mean()
R("  cubic:  " + ", ".join(f"{k} {cu[v].mean()/c100:.3f}" for k, v in cls.items()) + f"   (eta(100) = {c100:.5f};  E52 massless: 1.157, 1.268)")
E2 = D["E2"]
E2SUM = {}
for k, v in cls.items():
    vals = E2[:, v].mean(1)
    E2SUM[k] = vals
r100 = E2SUM["(100)"]
for k in cls:
    rat = E2SUM[k] / r100
    R(f"  random {k}: eta = {E2SUM[k].mean():.5f} (per-sample ratio to (100): {', '.join(f'{x:.3f}' for x in rat)};  mean {rat.mean():.3f} +- {rat.std(ddof=1)/2:.3f})")
pos3 = np.sqrt(np.mean((E2[:, 0:3] - E2[:, 11:14]) ** 2) / 2) / E2[:, :11].mean()
ang3 = np.mean(np.std(E2[:, :11], axis=1, ddof=1)) / E2[:, :11].mean()
R(f"  random: sd across the 11 cut orientations {ang3*100:.2f} %, sd between two positions of the same cut {pos3*100:.2f} %.")
ETA3_RATIO = E2[:, :11].mean() / cu[:3].mean()
R(f"  eta(random) / eta(cubic, 100) = {ETA3_RATIO:.3f} at equal density.")

# ----------------------------------------------------------------------------------------------------------
R.section("E3. Wavy cut  y = y0 + h sin(2 pi x / L)  on a 60 x 60 torus: is the area law smooth (delta S ~ h^2) or cusped (delta S ~ |h|)?")
E3v = D["E3v2"]                                   # (samples, 8 versions, h)
dS_sq = D["E3_square"].mean(0)
eta_r = D["E3_eta"]
per = E3v.mean(1)                                  # per-sample average over the 8 versions
mr = per.mean(0)
er = per.std(0, ddof=1) / np.sqrt(len(per))
cont = 2 * eta_r.mean() * np.pi ** 2 * HS ** 2 / 60.0          # two boundaries, each lengthened by L (pi h / L)^2
A3 = np.vstack([HS, HS ** 2]).T
(sq1, sq2), *_ = np.linalg.lstsq(A3, dS_sq, rcond=None)
w3 = 1 / np.maximum(er, 1e-9)
(r1, r2), res3, *_ = np.linalg.lstsq(A3[1:] * w3[1:, None], mr[1:] * w3[1:], rcond=None)
cov3 = np.linalg.inv((A3[1:] * w3[1:, None]).T @ (A3[1:] * w3[1:, None]))
r1e, r2e = np.sqrt(np.diag(cov3))
R(f"  Each sample: 4 phases x 2 signs of h averaged; {len(per)} random samples.")
R(f"  h:                      " + " ".join(f"{h:>7.0f}" for h in HS))
R(f"  square  delta S:        " + " ".join(f"{x:>7.3f}" for x in dS_sq) + f"   fit: {sq1:.3f} h + {sq2:.4f} h^2")
R(f"  random  delta S (mean): " + " ".join(f"{x:>7.3f}" for x in mr) + f"   weighted fit: ({r1:.3f} +- {r1e:.3f}) h + ({r2:.4f} +- {r2e:.4f}) h^2")
R(f"  random  std. error:     " + " ".join(f"{x:>7.3f}" for x in er))
R(f"  smooth continuum law:   " + " ".join(f"{x:>7.3f}" for x in cont) + f"   (= 2 eta pi^2 h^2 / L = {2*eta_r.mean()*np.pi**2/60:.4f} h^2, eta = {eta_r.mean():.4f} from the same samples)")
R(f"  Linear (cusp) coefficient: square {sq1:.3f} (E52: 0.243), random {r1:.3f} +- {r1e:.3f}.  Quadratic coefficient, random: {r2:.4f} +- {r2e:.4f}"
  f" vs smooth law {2*eta_r.mean()*np.pi**2/60:.4f}.")
sd_site = E3v.std(1, ddof=1).mean(0)
R("  Site noise of one version (sd over the 8 versions of a sample): " + " ".join(f"{x:.3f}" for x in sd_site) + "  nats: a random substrate's")
R("  area law is smooth on average but each individual cut carries O(0.1-0.3) nats of noise from which sites it happens to cross.")

# ----------------------------------------------------------------------------------------------------------
R.section("B. Comparison with measurements (photon = substrate wave, spacing a; Planck length lP = 1.616e-35 m, E_P = 1.221e19 GeV)")
lP = 1.616255e-35
hbarc_eVm = 1.973269804e-7
kpc = 3.0857e19
# (1) Light-speed isotropy
R("  (1) Light-speed anisotropy, laboratory: |dc/c| < ~1e-18 (Nagel et al., Nat. Commun. 6, 8174 (2015); rotating cryogenic sapphire resonators).")
p2, c2 = W1FIT[3]
Ncav = (0.01 / lP) ** 3
R(f"      CFL substrate: exactly 0 at long wavelength.  Unit graph: speed anisotropy ~ {c2/2:.2f} N^({p2:.2f}); a 1 cm cavity at a = lP holds N = {Ncav:.1e} sites")
R(f"      -> {c2/2*Ncav**p2:.0e}.  PASS by ~{-math.log10(c2/2*Ncav**p2)-18:.0f} orders.  (Dispersion at optical k: beta (ka)^2 ~ 1e-58.  PASS.)")
# (2) Preferred-direction gravity
R("  (2) Direction-dependent G: |alpha_2-hat| < 1.6e-9 (95 %; Shao et al., CQG 30, 165019 (2013), solitary pulsars).")
R(f"      Ensemble eta is direction-free (E1, E2); the per-patch noise falls as (a/size)^((d-1)/2): 3D, sd ~ {pos3*100:.1f} % x (16 a / l)^1 for a patch of side l.")
noise_1m = pos3 * 16 * lP / 1.0
R(f"      For a 1 m patch at a = lP: ~{noise_1m:.0e}.  PASS by ~{-math.log10(noise_1m)-9:.0f} orders.  The cubic lattice's 27 % FAILS by ~8 orders.")
# (3) time of flight
beta3 = np.mean(BETA["3D Poisson"])
Eqg2 = 1 / math.sqrt(2 * beta3)          # in units of E_a = hbar c / a ; group velocity v = 1 - 3 beta (ka)^2 = 1 - (3/2)(E/E_QG2)^2
R("  (3) Photon time of flight, quadratic term: E_QG,2 > 6e-8 E_P (95 %; LHAASO, GRB 221009A, PRL 133, 071501 (2024), arXiv:2402.06009).")
R(f"      Random substrate: v_g = c [1 - 3 beta (ka)^2], beta = {beta3:.4f}  ->  E_QG,2 = (hbar c / a) / sqrt(2 beta) = {Eqg2:.2f} (lP/a) E_P.  PASS for a < {Eqg2/6e-8:.0e} lP.")
R("      Linear term (E_QG,1 > 10 E_P): absent; odd powers of k vanish for a parity-symmetric ensemble.  PASS.")
# (4) Scattering
sc = SCAT["3D Poisson"]
B3 = sc[2]
Ecrab = 1.1e15
Dcrab = 2.0 * kpc
kcrab = Ecrab / hbarc_eVm
a_max = (1 / (B3 * kcrab ** 4 * Dcrab)) ** (1 / 3)
mfp_lp = 1 / (B3 * kcrab ** 4 * lP ** 3)
R("  (4) Scattering by the disorder itself (Rayleigh): Gamma = B c k^4 a^3, mean free path l = 1 / (B k^4 a^3).")
R(f"      Measured (3D CFL Poisson, k = {sc[3]:.2f}..{sc[4]:.2f}): power {sc[0]:.2f} +- {sc[1]:.2f}; B = {B3:.4f} with the k^4 law fixed.")
R(f"      Crab Nebula: photons >= 1.1 PeV detected (LHAASO, Science 373, 425 (2021)), distance ~2.0 kpc.  k = {kcrab:.2e} /m.")
R(f"      At a = lP: mean free path = {mfp_lp/kpc:.2f} kpc  ->  survival exp(-D/l) = {math.exp(-Dcrab/mfp_lp):.2f} if scattering removes a photon from the beam.")
R(f"      Requiring l > D: a < {a_max:.2e} m = {a_max/lP:.2f} lP.  The bound scales as B^(-1/3), so a factor 10 error in B moves it by only 2.2x.")
# Jacobson self-consistency
eta3_massless = 0.02418 * ETA3_RATIO       # E52 massless cubic (100) x measured random/cubic ratio at m^2 = 0.25 [approximation]
R("  (5) Jacobson self-consistency: G = 1/(4 hbar eta_total) with eta_total = N_s eta_1 / a^2 (N_s scalar-equivalent species).")
R(f"      eta_1(random) ~ {eta3_massless:.4f} [E52 massless cubic value x this script's random/cubic ratio; approximate].  Then a = lP sqrt(4 N_s eta_1):")
for Ns in (1, 10, 100):
    a_ = math.sqrt(4 * Ns * eta3_massless)
    R(f"        N_s = {Ns:>3}: a = {a_:.2f} lP  ->  Crab mean free path {1/(B3*kcrab**4*(a_*lP)**3)/kpc:.3f} kpc  ({'survives' if a_ < a_max/lP else 'KILLED'})")
Ns_crit = (a_max / lP) ** 2 / (4 * eta3_massless)
R(f"      Kill threshold: N_s > {Ns_crit:.1f}.  The Standard Model has ~100 field degrees of freedom (bosons 28 + fermions 90 x 7/8).")
gr = max(GAM_RATIO.values())
a_l = a_max * gr ** (-1 / 3)
R(f"      Locally ordered random substrate (2D Lloyd ratio {gr:.3f} applied to 3D [guess]): a < {a_l/lP:.1f} lP, kill threshold N_s > {(a_l/lP)**2/(4*eta3_massless):.0f}:")
R("      borderline for the Standard Model.  How far a random-but-even substrate can push B down is the open question.")
R("      [guess] Photons are vector waves, not scalars; Rayleigh scattering of a vector wave on the same disorder has a B of the same order.")

R.section("Verdict")
R("  PASS (rotations): a random substrate restores direction independence.  The long-wavelength speed is exactly isotropic per sample (CFL);")
R("        the entanglement area coefficient has no direction dependence beyond position noise; the noise falls with size; the cusp of the square")
R("        lattice is absent.  Every rotational-isotropy bound is passed by tens of orders of magnitude.")
R("  KILL (disorder) for a Poisson substrate at the Planck spacing: the same randomness scatters short waves.  With the spacing that Jacobson's")
R("        G requires for the Standard Model's field content, PeV photons from the Crab would not reach us.  Order (a crystal) gives anisotropy;")
R("        disorder (a Poisson gas) gives scattering.  The escape left open: a random but hyperuniform substrate (no long-wavelength density")
R("        fluctuations), which is isotropic and, in optics, transparent [guess; not computed beyond the Lloyd test in W2].")
R("  NOT TESTED: boosts.  A spatial random lattice has a rest frame; only a spacetime (causal-set) sprinkling is boost-invariant in distribution")
R("        (Bombelli, Henson & Sorkin 2009).  Loop corrections turn Planck-scale frame dependence into large low-energy effects (Collins et al. 2004).")
R(f"\n  runtime {time.time()-T0:.0f} s")
R.save()

# ----------------------------------------------------------------------------------------------------------
# Figure
# ----------------------------------------------------------------------------------------------------------
style(plt)
fig, ax = plt.subplots(2, 3, figsize=(15, 8.6))

a = ax[0, 0]
for d, col, lab_ in [(2, S1, "2D unit graph"), (3, S2, "3D unit graph")]:
    r = W1[W1[:, 0] == d]
    a.errorbar(r[:, 1], r[:, 2], yerr=r[:, 3], fmt="o", color=col, label=lab_, capsize=3)
    nn = np.logspace(np.log10(r[:, 1].min()), np.log10(r[:, 1].max()), 50)
    a.plot(nn, W1FIT[d][1] * nn ** W1FIT[d][0], color=col, lw=1, alpha=0.6)
a.text(0.03, 0.06, "CFL (finite-volume) weights: anisotropy = 0\n(≤ 1e-15, rounding) in every sample", transform=a.transAxes, color=S3, fontsize=9)
a.set_ylim(1.5e-3, 0.3)
a.set_xscale("log"); a.set_yscale("log")
a.set_xlabel("sites in the sample N"); a.set_ylabel("wave-speed² anisotropy (max−min)/mean")
a.set_title("W1  Long-wave speed: direction noise per sample")
a.legend(loc="upper right", fontsize=8)

a = ax[0, 1]
for tag, col in [("2D Poisson", S1), ("3D Poisson", S2), ("2D Lloyd-20", S3)]:
    reps = sorted(k for k in D if k.startswith(f"W2|{tag}|"))
    rows = np.concatenate([D[k] for k in reps])
    m = rows[:, 0] <= 1.2
    a.scatter(rows[m, 0], rows[m, 2], s=9, color=col, alpha=0.7, label=f"{tag}, all directions")
kk = np.linspace(0, 1.2, 100)
a.plot(kk, 1 - 2 * np.sin(kk / 2) / kk, "--", color=MUTED, lw=1, label="square lattice, along an axis")
a.plot(kk, 1 - 2 * np.sqrt(2) * np.sin(kk / (2 * np.sqrt(2))) / kk, ":", color=MUTED, lw=1.3, label="square lattice, diagonal")
a.set_xlabel("k a"); a.set_ylabel("1 − ω / (c k)  (slowing of short waves)")
a.set_title("W2  Dispersion: one curve for all directions")
a.legend(loc="upper left", fontsize=8)

a = ax[0, 2]
for tag, col in [("2D Poisson", S1), ("3D Poisson", S2), ("2D Lloyd-20", S3)]:
    if tag not in SCAT:
        continue
    pp, pe, Bf, kmin, kmax, rows = SCAT[tag]
    d = 2 if tag.startswith("2D") else 3
    if tag == "2D Lloyd-20":
        a.loglog(rows[:, 0], rows[:, 3], "o", ms=3, color=col, alpha=0.7, label=f"{tag} (only k > 1.4 resolvable)")
        continue
    a.loglog(rows[:, 0], rows[:, 3], "o", ms=3, color=col, alpha=0.7, label=f"{tag}: fit Γ ∝ k^{pp:.1f}")
    kk = np.logspace(np.log10(kmin), np.log10(kmax), 20)
    if d == 3:
        a.loglog(kk, Bf * kk ** 4, color=col, lw=1, label=f"Γ = {Bf:.4f} k⁴ (used for photons)")
a.set_xlabel("k a"); a.set_ylabel("scattering rate Γ  (units c/a)")
a.set_title("W2  Disorder scatters short waves (Rayleigh)")
a.legend(loc="lower right", fontsize=8)

a = ax[1, 0]
th = np.array([math.degrees(math.atan2(o[1], o[0])) for o in OR2])
o_ = np.argsort(th)
for Lb, col in [(30, S2), (60, S1)]:
    s_ = E1SUM[Lb]
    a.errorbar(th[o_], s_[4][o_], yerr=s_[5][o_], fmt="o-", color=col, capsize=3, label=f"random, L = {Lb} (ensemble mean)")
sq_th = np.array([min(abs(t) % 90, 90 - abs(t) % 90) for t in th])
sq_eta = np.interp(sq_th, [0, 18.43, 26.57, 45], [1, sqv[1] / sqv[0], sqv[2] / sqv[0], sqv[3] / sqv[0]])
a.plot(th[o_], sq_eta[o_] / np.mean(sq_eta), "s--", color=MUTED, ms=4, label="square lattice (E52), scaled to its mean")
a.set_xlabel("cut normal angle θ (deg)"); a.set_ylabel("η(θ) / mean η")
a.set_title("E1  2D area coefficient vs cut direction")
a.legend(loc="upper left", fontsize=8)
a.set_ylim(0.9, 1.13)

a = ax[1, 1]
Lsr = np.array(sorted(E1SUM))
a.loglog(Lsr, [E1SUM[l][6] for l in Lsr], "o-", color=S1, label="between directions (pooled, per |n| = 1 cut)")
a.loglog(Lsr, [E1SUM[l][3] for l in Lsr], "s--", color=S2, label="between 2 positions, same direction")
a.loglog(Lsr, E1SUM[30][6] * (Lsr / 30.0) ** -0.5, ":", color=MUTED, lw=1)
a.text(Lsr[-2], E1SUM[30][6] * (Lsr[-2] / 30.0) ** -0.5 * 0.9, "∝ L^−1/2", color=INK_2, fontsize=8, ha="left", va="top")
a.text(Lsr[-1], 0.031, "L = 80: 3 samples", color=INK_2, fontsize=8, ha="right")
a.set_ylim(0.028, 0.13)
a.set_xlabel("torus side L (a)"); a.set_ylabel("relative spread of η in one sample")
a.set_title("E1  Noise of η in one sample vs size")
a.legend(loc="upper right", fontsize=8)

a = ax[1, 2]
a.plot(HS, dS_sq, "s-", color=MUTED, label="square lattice (cusp: linear)")
a.errorbar(HS, mr, yerr=er, fmt="o-", color=S1, capsize=3, label=f"random, {len(per)} samples x 8 cuts")
a.plot(HS, cont, "--", color=S3, label="smooth area law 2η π² h²/L")
a.set_xlabel("wave amplitude h (a)"); a.set_ylabel("δS (nats)")
a.set_title("E3  Wavy cut: random substrate vs square-lattice cusp")
a.legend(loc="upper left", fontsize=8)

fig.tight_layout()
save_fig(fig, NAME, "overview")
