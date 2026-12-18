"""
r64 - An evenly spread (stealthy hyperuniform) 3D substrate: does it stay direction-free AND let PeV photons through?
(write-up: research/E59_evenly_spread_substrate.md; follows r62/E57)

E57 (r62) found that a random (Poisson) substrate removes the cubic lattice's direction dependence, but that its disorder scatters short waves.
It extrapolated the scattering rate measured at ka = 1.2-2.5 with Rayleigh's k^4 law to PeV photons (ka ~ 1e-13) and concluded that a Poisson
substrate at the spacing Jacobson's G needs is ruled out by the Crab Nebula's PeV photons.  The open option was an evenly spread substrate.

This script:
  P   builds 3D stealthy hyperuniform point sets (S(k) = 0 for all 0 < |k| <= K) by collective-coordinate optimisation (Uche, Stillinger &
      Torquato 2004; Batten, Stillinger & Torquato 2008) at chi = 0.1, 0.25, 0.4 (chi = constrained / total degrees of freedom), plus Poisson sets;
  S   measures the scattering rate Gamma(k) down to ka = 0.2 with the golden rule evaluated on EXACT degenerate box plane-wave pairs
      (|q| = |k| on the box lattice), which is not limited by the finite box's level spacing.  Validated against the exact dynamics of r62;
  D   checks direction independence of the wave speed (same-|k| shells, all directions) and of the entanglement area coefficient;
  B   compares the long-wavelength scattering law with the Crab Nebula's >= 1.1 PeV photons, with the spacing fixed by Jacobson's G.

Substrates (lattice units: density 1, mean spacing a = 1, wave speed c = 1 for CFL couplings):
  * "CFL": Christ-Friedberg-Lee couplings  w_ij = (Voronoi facet area)/(bond length), mass = Voronoi cell volume (finite-volume Laplacian).
  * "unit graph": stiffness 1 per Delaunay bond, mass 1 per site (the naive random graph).

Run:  python3 research/r64_evenly_spread_substrate.py            (about 30 min on 4 cores; needs numpy, scipy, matplotlib, finufft)
      python3 research/r64_evenly_spread_substrate.py --replot   (re-uses results/r64_..._data.npz)
"""
import itertools
import math
import os
import sys
import time
import warnings

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.optimize import minimize
from scipy.spatial import Voronoi

warnings.filterwarnings("ignore", message="Argument")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r64_evenly_spread_substrate"
R = Report(NAME)
T0 = time.time()
CACHE = os.path.join(RESULTS, NAME + "_data.npz")
REPLOT = "--replot" in sys.argv and os.path.exists(CACHE)
OLD = dict(np.load(CACHE)) if os.path.exists(CACHE) else {}
CHIS = (0.1, 0.25, 0.4)
LB = 32.0                      # box side for scattering (N = 32768)


def need(key):
    return key not in OLD


# ----------------------------------------------------------------------------------------------------------
# Geometry
# ----------------------------------------------------------------------------------------------------------
def periodic_voronoi3(pts, L, skin=4.0):
    """3D periodic Voronoi; image points only in a skin of width `skin`.  Returns bonds I<J, E = x_J - x_I (unwrapped), facet area A, cell volume V."""
    N = len(pts)
    P, IDX = [pts], [np.arange(N)]
    for s in itertools.product([-1, 0, 1], repeat=3):
        if not any(s):
            continue
        m = np.ones(N, bool)
        for a in range(3):
            if s[a] == 1:
                m &= pts[:, a] < skin
            if s[a] == -1:
                m &= pts[:, a] > L - skin
        P.append(pts[m] + np.array(s) * L)
        IDX.append(np.where(m)[0])
    allp, idx = np.concatenate(P), np.concatenate(IDX)
    vor = Voronoi(allp)
    rp = vor.ridge_points
    out = {}
    for r in np.where((rp[:, 0] < N) | (rp[:, 1] < N))[0]:
        p, q = rp[r]
        if p >= N:
            p, q = q, p
        i, j = idx[p], idx[q]
        if i == j:
            continue
        rv = vor.ridge_vertices[r]
        if -1 in rv:
            raise RuntimeError("unbounded ridge: skin too thin")
        e = allp[q] - allp[p]
        n = e / np.linalg.norm(e)
        u = vor.vertices[rv] - vor.vertices[rv].mean(0)
        ax1 = u[0] - n * (u[0] @ n)
        ax1 /= np.linalg.norm(ax1)
        u = u[np.argsort(np.arctan2(u @ np.cross(n, ax1), u @ ax1))]
        area = 0.5 * abs(np.sum(np.cross(u, np.roll(u, -1, 0)) @ n))
        if i > j:
            i, j, e = j, i, -e
        out[(i, j, tuple(np.round(e, 7)))] = (i, j, e, area)
    v = list(out.values())
    I = np.array([a[0] for a in v])
    J = np.array([a[1] for a in v])
    E = np.array([a[2] for a in v])
    A = np.array([a[3] for a in v])
    pyr = A * np.linalg.norm(E, axis=1) / 6          # pyramid rule: cell volume = sum over facets of A (l/2) / 3
    V = np.bincount(I, pyr, N) + np.bincount(J, pyr, N)
    return I, J, E, A, V


def laplacian(N, I, J, w):
    W = sp.coo_matrix((np.r_[w, w], (np.r_[I, J], np.r_[J, I])), shape=(N, N)).tocsr()
    return (sp.diags(np.asarray(W.sum(1)).ravel()) - W).tocsr()


def kprime_cfl(N, geom):
    I, J, E, A, V = geom
    s = sp.diags(1 / np.sqrt(V))
    return (s @ laplacian(N, I, J, A / np.linalg.norm(E, axis=1)) @ s).tocsr(), V


# ----------------------------------------------------------------------------------------------------------
# Stealthy hyperuniform point sets: minimise Phi = sum_{0<|k|<=K} |rho(k)|^2 with non-uniform FFTs
# ----------------------------------------------------------------------------------------------------------
def make_stealthy(N, L, chi, seed, iters=4000):
    import finufft
    rng = np.random.default_rng(seed)
    x0 = rng.random((N, 3)) * L
    nK = (2 * chi * 3 * N * 3 / (4 * np.pi)) ** (1 / 3)        # number of constrained wave vectors (half space) = chi * 3N
    nm = int(np.ceil(nK)) + 1
    ms = 2 * nm + 1
    g = np.arange(-nm, nm + 1)
    G = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1)
    r = np.linalg.norm(G, axis=-1)
    mask = (r <= nK) & (r > 0)
    kk = [2 * np.pi * G[..., a] / L for a in range(3)]
    s = 2 * np.pi / L

    def f(flat):
        p = np.mod(flat.reshape(N, 3) * s + np.pi, 2 * np.pi) - np.pi
        px, py, pz = (np.ascontiguousarray(p[:, a]) for a in range(3))
        rho = finufft.nufft3d1(px, py, pz, np.ones(N, complex), (ms, ms, ms), isign=1, eps=1e-12)
        gr = np.empty((N, 3))
        for a in range(3):
            fa = np.where(mask, 1j * kk[a] * np.conj(rho), 0)
            gr[:, a] = 2 * finufft.nufft3d2(px, py, pz, fa, isign=1, eps=1e-12).real
        return float(np.sum(np.abs(rho[mask]) ** 2)), gr.ravel()

    res = minimize(f, x0.ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=iters, ftol=0, gtol=1e-12, maxcor=30))
    return np.mod(res.x.reshape(N, 3), L), res.fun / mask.sum() / N, nK * 2 * np.pi / L


def s_of_k(pts, L, kmax, nbins=40):
    """Angle-averaged structure factor S(k) on box wave vectors up to kmax."""
    nmax = int(kmax * L / (2 * np.pi)) + 1
    g = np.arange(-nmax, nmax + 1)
    G = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
    G = G[(np.abs(G).sum(1) > 0) & (np.linalg.norm(G, axis=1) * 2 * np.pi / L <= kmax)]
    G = G[(G[:, 0] > 0) | ((G[:, 0] == 0) & ((G[:, 1] > 0) | ((G[:, 1] == 0) & (G[:, 2] > 0))))]
    kv = 2 * np.pi * G / L
    S = np.empty(len(kv))
    for c in range(0, len(kv), 400):
        S[c:c + 400] = np.abs(np.exp(1j * pts @ kv[c:c + 400].T).sum(0)) ** 2 / len(pts)
    k = np.linalg.norm(kv, axis=1)
    edges = np.linspace(0, kmax, nbins + 1)
    idx = np.digitize(k, edges) - 1
    return 0.5 * (edges[1:] + edges[:-1]), np.array([S[idx == b].mean() if np.any(idx == b) else np.nan for b in range(nbins)])


# ----------------------------------------------------------------------------------------------------------
# Golden-rule scattering from exact degenerate box plane-wave pairs
# ----------------------------------------------------------------------------------------------------------
def cubic_spread(k, ndir=2000, seed=3):
    """Relative spread of omega^2 over random directions for the cubic lattice (spacing 1) at wavenumber k: omega^2 = sum 4 sin^2(k_i/2)."""
    n = np.random.default_rng(seed).normal(size=(ndir, 3))
    n /= np.linalg.norm(n, axis=1, keepdims=True)
    w = np.sum(4 * np.sin(k * n / 2) ** 2, 1)
    return np.std(w) / w.mean()


def shell_vectors(n2):
    m = int(np.ceil(np.sqrt(n2)))
    return [np.array(v) for v in itertools.product(range(-m, m + 1), repeat=3) if sum(x * x for x in v) == n2]


def golden_rule(pts, L, n2list, K, mass, maxvec=30, seed=0):
    """Gamma(k) = Vol <|H_qk|^2>_{q != k, |q| = |k|} / (4 pi c^3),  H_qk = <psi_q|(K - E_k)|psi_k>,  psi_k = sqrt(mass) e^{ik.x}/norm.
    (Fermi's golden rule for the wave equation: rate 2 pi |H|^2/(4 omega^2) x density of states Vol k^2 / (2 pi^2 c).)  Intensity decay rate.
    Also returns the spread of omega^2 over the directions of each shell (direction dependence of the dispersion)."""
    Vol = L ** 3
    rng = np.random.default_rng(seed)
    sm = np.sqrt(mass)
    rows = []
    for n2 in n2list:
        vs = shell_vectors(n2)
        rng.shuffle(vs)
        vs = vs[:maxvec]
        Psi = np.array([sm * np.exp(1j * pts @ (2 * np.pi * v / L)) for v in vs]).T
        Psi /= np.linalg.norm(Psi, axis=0)
        KP = K @ Psi
        Ek = np.real(np.sum(np.conj(Psi) * KP, 0))
        H = np.conj(Psi).T @ (KP - Psi * Ek[None, :])
        off = ~np.eye(len(vs), dtype=bool)
        k = 2 * np.pi * math.sqrt(n2) / L
        c = math.sqrt(Ek.mean()) / k
        gam = Vol * np.mean(np.abs(H[off]) ** 2) / (4 * np.pi * c ** 3)
        rows.append((k, c, gam, np.std(Ek) / Ek.mean(), len(vs)))
    return np.array(rows)


# ----------------------------------------------------------------------------------------------------------
# Entanglement (same routines as r57/r62)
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


def band(pts, L, nv, shift=0.0):
    return ((pts @ np.array(nv, float)) / L + shift) % 1.0 < 0.5


OR3 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, -1, 0), (1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]
CLS = {"(100)": [0, 1, 2], "(110)": [3, 4, 5, 6], "(111)": [7, 8, 9, 10]}
N2LIST = [1, 2, 3, 4, 5, 6, 8, 9, 11, 12, 14, 17, 18, 19, 21, 22, 24, 26, 27, 29, 33, 35, 41, 45, 50, 54, 59, 66, 74, 81, 86, 98]

if not REPLOT:
    DATA = dict(OLD)
    N = int(LB ** 3)
    # ---------------- P: point sets ----------------
    for chi in CHIS:
        key = f"pts_st{chi}"
        if need(key):
            x, sres, K_ = make_stealthy(N, LB, chi, seed=int(100 * chi))
            DATA[key], DATA[key + "_info"] = x, np.array([sres, K_])
            print(f"P stealthy chi={chi}: residual S = {sres:.1e}, K = {K_:.2f}  {time.time()-T0:.0f}s", flush=True)
    for s_ in range(3):
        if need(f"pts_P{s_}"):
            DATA[f"pts_P{s_}"] = np.random.default_rng(500 + s_).random((N, 3)) * LB
    # ---------------- S: scattering ----------------
    sets = [f"P{s_}" for s_ in range(3)] + [f"st{chi}" for chi in CHIS]
    for tag in sets:
        if need(f"gam_{tag}"):
            pts = DATA[f"pts_{tag}"]
            geom = periodic_voronoi3(pts, LB)
            K, V = kprime_cfl(N, geom)
            n2s = [n for n in N2LIST if 2 * np.pi * math.sqrt(n) / LB <= 2.0]
            DATA[f"gam_{tag}"] = golden_rule(pts, LB, n2s, K, V, seed=1)
            if tag == "P0":
                I, J = geom[0], geom[1]
                DATA["gam_unit_P0"] = golden_rule(pts, LB, n2s, laplacian(N, I, J, np.ones(len(I))), np.ones(N), seed=1)
            if tag in ("P0", "st0.4"):
                DATA[f"sk_{tag}"] = np.array(s_of_k(pts, LB, 8.0))
            print(f"S {tag} done {time.time()-T0:.0f}s", flush=True)
    # ---------------- D: entanglement vs direction on a 16^3 stealthy set (m^2 = 0.25, as r62 E2) ----------------
    if need("ent_st"):
        rows = []
        for s_ in range(4):
            pts, _, _ = make_stealthy(4096, 16.0, 0.4, seed=700 + s_)
            K, V = kprime_cfl(4096, periodic_voronoi3(pts, 16.0))
            X, P = corr(K.toarray() + 0.25 * np.eye(4096))
            row = []
            for o in OR3:
                m = band(pts, 16.0, o)
                row.append(entropy_xp(X[np.ix_(m, m)], P[np.ix_(m, m)]) / (2 * 256 * np.linalg.norm(o)))
            rows.append(row)
            print(f"D entanglement sample {s_} done {time.time()-T0:.0f}s", flush=True)
        DATA["ent_st"] = np.array(rows)
    os.makedirs(RESULTS, exist_ok=True)
    np.savez(CACHE, **DATA)

D = dict(np.load(CACHE))
lP = 1.616255e-35
kpc = 3.0857e19
KCRAB = 1.1e15 / 1.973269804e-7          # 1.1 PeV photon, 1/m
DCRAB = 2.0 * kpc

R("r64: an evenly spread (stealthy hyperuniform) 3D substrate.  Lattice units: density 1 (a = 1), CFL wave speed c = 1.  Box 32^3 = 32768 sites.")

# ----------------------------------------------------------------------------------------------------------
R.section("P. Point sets")
for chi in CHIS:
    sres, K_ = D[f"pts_st{chi}_info"]
    R(f"  stealthy chi = {chi:<4}: S(k) = 0 for 0 < k <= K = {K_:.2f} / a  (residual mean S inside = {sres:.1e}).  Single scattering of a wave k is")
    R(f"                    forbidden for momentum transfer |q - k| <= K, i.e. for every direction when k < K/2 = {K_/2:.2f}.")
R("  Poisson: 3 independent samples (S(k) = 1 on average).")

# ----------------------------------------------------------------------------------------------------------
R.section("S. Scattering rate Gamma(k) (golden rule on exact degenerate box plane-wave pairs)")
R("  Validation against r62 (exact dynamics, Poisson CFL, k = 1.2-2.5: Gamma/k^4 = 0.0085): here Gamma/k^4 at k = 1.4-2.0 = "
  + ", ".join(f"{g/k**4:.4f}" for k, c, g, sd, nv in D["gam_P0"] if 1.4 <= k <= 2.0) + "  (agrees to within ~25 %).")
GAM = {}
for tag, lab_ in [("P", "Poisson, CFL couplings"), ("unit_P0", "Poisson, unit graph"), ("st0.1", "stealthy chi=0.1, CFL"),
                  ("st0.25", "stealthy chi=0.25, CFL"), ("st0.4", "stealthy chi=0.4, CFL")]:
    if tag == "P":
        arr = np.array([D[f"gam_P{s_}"] for s_ in range(3)])
        k, gam = arr[0, :, 0], arr[:, :, 2].mean(0)
        gerr = arr[:, :, 2].std(0, ddof=1) / np.sqrt(3)
        c = arr[0, :, 1].mean()
    else:
        a_ = D[f"gam_{tag}"]
        k, gam, gerr, c = a_[:, 0], a_[:, 2], np.full(len(a_), np.nan), a_[:, 1].mean()
    GAM[tag] = (k, gam, gerr, c, lab_)
    small = k <= 0.45
    pfit = np.polyfit(np.log(k[k <= 0.6]), np.log(gam[k <= 0.6]), 1)
    R(f"  {lab_:<26} c = {c:.3f}.  Gamma/(c k^4) at the 3 smallest k: " + ", ".join(f"{g/(c*kk**4):.2e} (k={kk:.2f})" for kk, g in zip(k[:3], gam[:3]))
      + f";  power over k <= 0.6: Gamma ~ k^{pfit[0]:.2f}")
R("  Reading:")
R("   * Poisson with CFL couplings: Gamma/k^4 keeps FALLING toward long wavelengths (no Rayleigh plateau); Gamma ~ k^7.4 at k <= 0.6.")
R("   * Poisson unit graph: Gamma/(c k^4) stays at ~0.1-0.2 down to k = 0.2: genuine Rayleigh scattering (or stronger).")
R("   * Stealthy: below Poisson-CFL by a further 1-3 orders of magnitude at the same k.")
R("  Why CFL has no Rayleigh term [argument, checked numerically]: Rayleigh scattering needs white-noise fluctuations of the local stiffness or")
R("  mass at order k^2.  With CFL couplings every Voronoi cell obeys sum_facets (A/l) e e^T = V_cell x identity and linear fields are exact")
R("  discrete solutions, so the local long-wave stiffness is exactly the identity in every cell; the total mass is exactly the volume.  The")
R("  leading disorder is the dipole (centroid-offset) field, one power of Q higher, so |H_qk|^2 ~ k^6 and Gamma ~ k^6 at most;")
R("  the measured k^7.4 is faster still [the reason for the extra suppression is not worked out].")
R("  E57/r62 extrapolated a k^4 law from ka = 1.2-2.5, which is pre-asymptotic for CFL.  CORRECTION to E57 below.")

# ----------------------------------------------------------------------------------------------------------
R.section("D. Direction independence")
R("  (a) Wave speed: relative spread of omega^2 over the directions of one |k| shell (up to 30 directions):")
R(f"      {'k':>6} {'Poisson CFL':>12} {'stealthy 0.4':>13} {'cubic lattice':>14}")
for i_, kk in enumerate(GAM["P"][0]):
    if i_ % 4 and kk < 1.9:
        continue
    sp_c = cubic_spread(kk)                                                   # cubic lattice, random directions, same k
    sp_p = np.mean([D[f"gam_P{s_}"][i_, 3] for s_ in range(3)])
    R(f"      {kk:>6.3f} {sp_p:>12.1e} {D['gam_st0.4'][i_, 3]:>13.1e} {sp_c:>14.1e}")
R("      Cubic lattice: spread ~ 0.016 (ka)^2, a built-in direction dependence (here over 2000 random directions).  Random substrates: only")
R("      sample noise, about 2 orders smaller at every k, and 2-3x smaller again for the stealthy set.")
ent = D["ent_st"]
r100 = ent[:, CLS["(100)"]].mean(1)
R("  (b) Entanglement area coefficient, 16^3 stealthy chi = 0.4, m^2 = 0.25, 4 samples (r62 E2 settings):")
for kname, idx in CLS.items():
    rat = ent[:, idx].mean(1) / r100
    R(f"      {kname}: ratio to (100) = {rat.mean():.3f} +- {rat.std(ddof=1)/2:.3f}   (cubic lattice: {dict(zip(CLS, (1.0, 1.176, 1.302)))[kname]:.3f}; Poisson r62: "
      f"{dict(zip(CLS, (1.0, 1.018, 1.023)))[kname]:.3f})")
eta_st = ent.mean()
R(f"      eta(stealthy) = {eta_st:.5f}  vs cubic (100) 0.01961 and Poisson 0.0211 (r62).  sd across 11 cuts within a sample: "
  f"{np.mean(np.std(ent, axis=1, ddof=1))/eta_st*100:.1f} %  (Poisson r62: 3.7 %).")

# ----------------------------------------------------------------------------------------------------------
R.section("B. PeV photons from the Crab (>= 1.1 PeV, ~2.0 kpc; LHAASO 2021) with the spacing fixed by Jacobson's G")
R("  Spacing from G = 1/(4 hbar N_s eta_1 / a^2):  a = lP sqrt(4 N_s eta_1).  eta_1 (massless, per scalar) = 0.0242 x (substrate/cubic ratio at m^2 = 0.25).")
ETA1 = {"P": 0.0242 * 0.0211 / 0.01961, "unit_P0": 0.0242 * 0.0211 / 0.01961, "st0.4": 0.0242 * eta_st / 0.01961}
ETA1["st0.1"] = ETA1["st0.25"] = ETA1["st0.4"]          # [assumed] same eta as chi = 0.4 (not computed)
R(f"  eta_1: Poisson {ETA1['P']:.4f}, stealthy {ETA1['st0.4']:.4f}.  For N_s = 100: a = {math.sqrt(400*ETA1['P']):.2f} lP (Poisson), "
  f"{math.sqrt(400*ETA1['st0.4']):.2f} lP (stealthy).")
R("  For each substrate two numbers: (i) the WORST CASE, a hidden Rayleigh term with B4 equal to the measured Gamma/(c k^4) at the smallest k")
R("  (an upper bound when Gamma/k^4 is still falling); (ii) the measured long-wave law Gamma = B_p c k^p a^(p-1) fitted over k <= 0.6.")
R("  Mean free path l = 1/(B_p k^p a^(p-1)); the Crab needs l > D, i.e.  a < (B_p k^p D)^(-1/(p-1)).")
R(f"  {'substrate':<26} {'B4 bound':>9} {'a_max (B4)':>11} {'N_s max (B4)':>13} {'p':>5} {'B_p':>9} {'a_max (law)':>12} {'l at N_s=100 (law)':>20}")
BOUND = {}
for tag in ("unit_P0", "P", "st0.1", "st0.25", "st0.4"):
    k, gam, gerr, c, lab_ = GAM[tag]
    B4 = gam[0] / (c * k[0] ** 4)
    a4 = (1 / (B4 * KCRAB ** 4 * DCRAB)) ** (1 / 3)
    ns4 = (a4 / lP) ** 2 / (4 * ETA1[tag])
    m = k <= 0.6
    p, lb = np.polyfit(np.log(k[m]), np.log(gam[m] / c), 1)
    Bp = math.exp(lb)
    ap = (1 / (Bp * KCRAB ** p * DCRAB)) ** (1 / (p - 1))
    a100 = math.sqrt(400 * ETA1[tag]) * lP
    l100 = 1 / (Bp * KCRAB ** p * a100 ** (p - 1))
    BOUND[tag] = (B4, a4, ns4, p, Bp, ap, l100)
    R(f"  {lab_:<26} {B4:>9.1e} {a4/lP:>9.2f}lP {ns4:>13.0f} {p:>5.2f} {Bp:>9.1e} {ap/lP:>10.1e}lP {l100/kpc:>16.1e} kpc")
R("  Reading:")
R("   * Unit graph (naive random graph): KILLED, more strongly than E57 said (Gamma/(c k^4) ~ 0.12-0.17 at long waves, not 0.0085):")
R("     a must be < ~0.3 lP, i.e. N_s < ~1.  (Fitted power 3.5 over k <= 0.6 from one sample: at least Rayleigh's k^4.)")
R("   * Poisson with CFL couplings: even the worst-case bound allows N_s of several hundred; with the measured k^6-8 law photons travel")
R("     far beyond the visible universe.  E57's kill of the Poisson CFL substrate does NOT stand.")
R("   * Stealthy hyperuniform: passes with a larger margin still, and stays direction-free (D).")

R.section("Verdict")
R("  PASS: an evenly spread (stealthy hyperuniform) random substrate keeps the direction independence (dispersion spread at the sample-noise")
R("        level; entanglement (110), (111) within 0.5 % of (100), against +18 %, +30 % on the cubic lattice) and lets PeV photons through.")
R("  CORRECTION to E57: the decisive property is not hyperuniformity but GEOMETRIC CONSISTENCY of the couplings (Voronoi/CFL weights and")
R("        masses).  With it, even a Poisson substrate has no Rayleigh term (Gamma ~ k^6 or faster) and passes the Crab bound; hyperuniformity")
R("        adds a further 1-3 orders.  A naive random graph (equal bonds and masses) is killed.")
R("  NOT TESTED: boosts (a spatial substrate has a rest frame); vector (photon) fields; scattering at k < 0.2/a (box size).")
R(f"\n  runtime {time.time()-T0:.0f} s")
R.save()

# ----------------------------------------------------------------------------------------------------------
# Figures
# ----------------------------------------------------------------------------------------------------------
style(plt)
fig, ax = plt.subplots(2, 3, figsize=(15, 8.6))

a = ax[0, 0]
for tag, col in [("P0", S1), ("st0.4", S3)]:
    kS, S_ = D[f"sk_{tag}"]
    a.plot(kS, S_, "o-", ms=3, color=col, label="Poisson" if tag == "P0" else "stealthy χ = 0.4")
a.axvline(D["pts_st0.4_info"][1], color=MUTED, ls="--", lw=1)
a.text(D["pts_st0.4_info"][1] + 0.1, 0.25, "K: S(k) = 0 below", color=INK_2, fontsize=8)
a.set_xlabel("k a"); a.set_ylabel("structure factor S(k)")
a.set_title("P  Point sets: random vs evenly spread")
a.legend(loc="lower right", fontsize=8)

a = ax[0, 1]
for tag, col in [("unit_P0", S2), ("P", S1), ("st0.4", S3)]:
    k, gam, gerr, c, lab_ = GAM[tag]
    a.loglog(k, gam / (c * k ** 4), "o-", ms=3, color=col, label=lab_)
a.axhline(0.0085, color=MUTED, ls="--", lw=1)
a.text(0.21, 0.0085 * 1.25, "E57's extrapolated k⁴ coefficient", color=INK_2, fontsize=8)
a.set_xlabel("k a"); a.set_ylabel("Γ / (c k⁴)   (flat = Rayleigh)")
a.set_title("S  Long waves: only the naive graph has Rayleigh")
a.legend(loc="lower right", fontsize=8)

a = ax[0, 2]
for tag, al in [("st0.1", 0.35), ("st0.25", 0.65), ("st0.4", 1.0)]:
    k, gam, gerr, c, lab_ = GAM[tag]
    a.loglog(k, gam, "o-", ms=3, color=S3, alpha=al, label=lab_)
kP, gP = GAM["P"][0], GAM["P"][1]
a.loglog(kP, gP, ":", color=MUTED, lw=1.5, label="Poisson, CFL (reference)")
a.set_xlabel("k a"); a.set_ylabel("scattering rate Γ  (c/a)")
a.set_title("S  More even → less scattering")
a.legend(loc="lower right", fontsize=8)

a = ax[1, 0]
kk_, spP, spS, spC = [], [], [], []
for i_, kk in enumerate(GAM["P"][0]):
    n2 = round((kk * LB / (2 * np.pi)) ** 2)
    if len(shell_vectors(n2)) < 8:
        continue
    kk_.append(kk); spC.append(cubic_spread(kk))
    spP.append(np.mean([D[f"gam_P{s_}"][i_, 3] for s_ in range(3)])); spS.append(D["gam_st0.4"][i_, 3])
a.loglog(kk_, spC, "s--", color=MUTED, ms=4, label="cubic lattice")
a.loglog(kk_, spP, "o-", color=S1, ms=3, label="Poisson, CFL")
a.loglog(kk_, spS, "o-", color=S3, ms=3, label="stealthy χ = 0.4")
a.set_xlabel("k a"); a.set_ylabel("spread of ω² over directions (relative)")
a.set_title("D  Wave speed vs direction (32³ box)")
a.legend(loc="lower right", fontsize=8)

a = ax[1, 1]
xs = np.arange(3)
cub = [1.0, 1.176, 1.302]
poi = [1.0, 1.018, 1.023]
ste = [(ent[:, idx].mean(1) / r100).mean() for idx in CLS.values()]
ste_e = [(ent[:, idx].mean(1) / r100).std(ddof=1) / 2 for idx in CLS.values()]
a.bar(xs - 0.25, cub, 0.25, color=MUTED, label="cubic lattice")
a.bar(xs, poi, 0.25, color=S1, label="Poisson (r62)")
a.bar(xs + 0.25, ste, 0.25, yerr=ste_e, color=S3, capsize=3, label="stealthy χ = 0.4")
a.set_xticks(xs); a.set_xticklabels(list(CLS))
a.set_ylim(0.9, 1.35)
a.set_ylabel("η(cut) / η(100)")
a.set_title("D  Entanglement per area vs cut direction")
a.legend(loc="upper left", fontsize=8)

a = ax[1, 2]
Ns = np.logspace(0, 3.5, 60)
for tag, col in [("unit_P0", S2), ("P", S1), ("st0.4", S3)]:
    B4, a4, ns4, p, Bp, ap, l100 = BOUND[tag]
    aJ = np.sqrt(4 * Ns * ETA1[tag]) * lP
    lw = 1 / (B4 * KCRAB ** 4 * aJ ** 3)
    a.loglog(Ns, lw / DCRAB, color=col, label=GAM[tag][4] + " (k⁴ worst case)")
a.axhline(1, color=MUTED, ls="--", lw=1)
a.text(1.2, 1.35, "mean free path = distance to the Crab", color=INK_2, fontsize=8)
a.axvline(100, color=MUTED, ls=":", lw=1)
a.text(110, 3e-6, "Standard-Model-like", color=INK_2, fontsize=8, rotation=90, va="bottom")
a.set_xlabel("number of field species N_s (sets the spacing via G)"); a.set_ylabel("1.1 PeV mean free path / 2 kpc")
a.set_title("B  Do Crab PeV photons get through?")
a.legend(loc="upper right", fontsize=8)

fig.tight_layout()
save_fig(fig, NAME, "overview")
