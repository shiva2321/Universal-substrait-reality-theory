"""
r165 - Light (a Maxwell vector field) on the same random cells as the scalar substrate waves.   (E160, part A)

Question (Shivam / coordinator, 2026-12-13): "explain light speed and moving observers from the bits themselves".
First step: if the substrate is a random cell complex (E57/E59), does LIGHT - a vector field with two polarisations -
live on the same cells, travel at the SAME long-wave speed as the scalar waves, keep direction-independence, and have
no spurious third (longitudinal) polarisation?

Method: discrete exterior calculus (DEC) on the periodic Delaunay / Voronoi complex.
  * 0-forms (scalar waves) on points, 1-forms (vector potential A) on Delaunay edges, 2-forms (flux B) on Delaunay faces.
  * d0, d1 are pure incidence matrices (d1 d0 = 0 exactly, so gauge modes are exact).
  * Hodge stars from the circumcentric (Voronoi) dual, built from signed elementary pieces per tetrahedron:
        |e*|  = sum_t sum_{f in t, f > e} 1/2 h_fe h_tf          (Voronoi facet dual to edge e)
        |f*|  = sum_t h_tf                                         (Voronoi edge dual to face f)
        |v*|  = sum (1/6)(|e|/2) h_fe h_tf over pieces touching v   (Voronoi cell volume)
    star0 = |v*|, star1 = |e*|/|e|, star2 = |f*|/|f|.  These are the "geometry-consistent" (CFL) couplings of E59.
  * Scalar wave:   M0 phi'' = - d0^T star1 d0 phi              (E57/E59 operator)
    Maxwell:       star1 A''  = - d1^T star2 d1 A                (temporal gauge; E = -A', B = d1 A)
  * The gauge modes are lifted by adding s * star1 d0 star0^-1 d0^T star1 (s = 60). Because d1 d0 = 0 this is an exact
    decoupling: spectrum = {transverse light} U {s x scalar spectrum} U {3 harmonic zeros}.
  * Exact eigenvalues near the lowest box shells k = 2 pi n / L (shift-invert Lanczos).

Contrast: the "naive" complex with all Hodge stars = 1 (equal bonds and masses, the E59 'unit graph').

Outputs: results/r165_light_on_the_cells.txt, figures/r165_light_on_the_cells_overview.png
Run time ~ 10 min on 4 cores (stealthy point set + 3 parallel sparse LU / eigen-solves, ~2 GB each).  Needs numpy, scipy, matplotlib, finufft.
"""
import itertools
import os
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.spatial import Delaunay

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r165_light_on_the_cells"
R = Report(NAME)
CACHE = os.path.join(RESULTS, NAME + "_data.npz")
L = 16
N = L ** 3


# ---------------------------------------------------------------------------------------------------------------------
# Periodic Delaunay / Voronoi complex with circumcentric Hodge stars
# ---------------------------------------------------------------------------------------------------------------------
def circ_tri(a, b, c):
    ab, ac = b - a, c - a
    n = np.cross(ab, ac)
    num = (np.sum(ac * ac, -1)[:, None] * np.cross(n, ab) + np.sum(ab * ab, -1)[:, None] * np.cross(ac, n))
    return a + num / (2 * np.sum(n * n, -1))[:, None]


def circ_tet(p):
    a = p[:, 0]
    Amat = 2 * (p[:, 1:] - a[:, None, :])
    rhs = np.sum(p[:, 1:] ** 2, -1) - np.sum(a * a, -1)[:, None]
    return np.linalg.solve(Amat, rhs[..., None])[..., 0]


def build_complex(pts, L, skin=4.0):
    N = len(pts)
    P, IDX, SH = [pts], [np.arange(N)], [np.zeros((N, 3), int)]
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
        SH.append(np.tile(np.array(s), (m.sum(), 1)))
    X, ID, SHF = np.concatenate(P), np.concatenate(IDX), np.concatenate(SH)
    tri = Delaunay(X)
    T = tri.simplices
    cen = X[T].mean(1)
    T = T[np.all((cen >= 0) & (cen < L), 1)]
    nT = len(T)
    Xt = X[T]                       # (nT,4,3)
    ct = circ_tet(Xt)

    def code(ds):                   # shift difference in {-1,0,1}^3 (or +-2 -> error) -> 0..124
        assert np.all(np.abs(ds) <= 2)
        return ((ds[..., 0] + 2) * 25 + (ds[..., 1] + 2) * 5 + (ds[..., 2] + 2))

    def edge_key(pa, pb):           # padded indices -> canonical key, sign (+1 if pa->pb is low->high)
        ia, ib = ID[pa], ID[pb]
        sw = ia > ib
        lo = np.where(sw, pb, pa)
        hi = np.where(sw, pa, pb)
        key = (ID[lo].astype(np.int64) * N + ID[hi]) * 125 + code(SHF[hi] - SHF[lo])
        return key, np.where(sw, -1, 1), lo, hi

    def face_key(pa, pb, pc):
        trip = np.stack([pa, pb, pc], 1)
        order = np.argsort(ID[trip], 1, kind="stable")
        s = np.take_along_axis(trip, order, 1)
        q0, q1, q2 = s[:, 0], s[:, 1], s[:, 2]
        key = ((ID[q0].astype(np.int64) * N + ID[q1]) * N + ID[q2]) * 15625 + code(SHF[q1] - SHF[q0]) * 125 + code(SHF[q2] - SHF[q0])
        return key, q0, q1, q2

    # pieces: for each tet, each face (opposite vertex o), each edge of that face (third vertex w)
    ekeys, epieces, vpieces_lo, vpieces_hi, vvals = [], [], [], [], []
    fkeys, fpieces = [], []
    fq = []
    for o in range(4):
        fv = [v for v in range(4) if v != o]
        A, B, C = Xt[:, fv[0]], Xt[:, fv[1]], Xt[:, fv[2]]
        cf = circ_tri(A, B, C)
        nrm = np.cross(B - A, C - A)
        nrm /= np.linalg.norm(nrm, axis=1)[:, None]
        sg = np.sign(np.sum((Xt[:, o] - A) * nrm, 1))
        h_tf = np.sum((ct - cf) * nrm, 1) * sg
        k, q0, q1, q2 = face_key(T[:, fv[0]], T[:, fv[1]], T[:, fv[2]])
        fkeys.append(k)
        fpieces.append(h_tf)
        fq.append(np.stack([q0, q1, q2], 1))
        for (u, v, w) in [(0, 1, 2), (1, 2, 0), (0, 2, 1)]:
            pu, pv, pw = T[:, fv[u]], T[:, fv[v]], T[:, fv[w]]
            xu, xv, xw = X[pu], X[pv], X[pw]
            me = 0.5 * (xu + xv)
            t = (xv - xu)
            le = np.linalg.norm(t, axis=1)
            t /= le[:, None]
            uu = (xw - me) - np.sum((xw - me) * t, 1)[:, None] * t
            uu /= np.linalg.norm(uu, axis=1)[:, None]
            h_fe = np.sum((cf - me) * uu, 1)
            k, sgn, lo, hi = edge_key(pu, pv)
            ekeys.append(k)
            epieces.append(0.5 * h_fe * h_tf)
            vpieces_lo.append(ID[lo])
            vpieces_hi.append(ID[hi])
            vvals.append(le * h_fe * h_tf / 12.0)
    ekeys = np.concatenate(ekeys)
    eu, einv = np.unique(ekeys, return_inverse=True)
    estar_area = np.bincount(einv, np.concatenate(epieces))
    vvals = np.concatenate(vvals)
    vol = np.bincount(np.concatenate(vpieces_lo), vvals, N) + np.bincount(np.concatenate(vpieces_hi), vvals, N)
    fkeys = np.concatenate(fkeys)
    fu, fidx, finv = np.unique(fkeys, return_index=True, return_inverse=True)
    fdual = np.bincount(finv, np.concatenate(fpieces))
    fq = np.concatenate(fq)[fidx]          # representative padded vertices (sorted by id) per face
    # edge geometry from keys
    lo_id = (eu // 125) // N
    hi_id = (eu // 125) % N
    cd = eu % 125
    dsh = np.stack([cd // 25 - 2, (cd // 5) % 5 - 2, cd % 5 - 2], 1)
    evec = pts[hi_id] + dsh * L - pts[lo_id]
    elen = np.linalg.norm(evec, axis=1)
    nE = len(eu)
    d0 = sp.coo_matrix((np.r_[-np.ones(nE), np.ones(nE)], (np.r_[np.arange(nE), np.arange(nE)], np.r_[lo_id, hi_id])), shape=(nE, N)).tocsr()
    # faces: d1 rows = +e(q0,q1) + e(q1,q2) - e(q0,q2) ; all oriented low->high id
    nF = len(fu)
    cols, vals = [], []
    for (a, b, s) in [(0, 1, 1), (1, 2, 1), (0, 2, -1)]:
        k, sgn, _, _ = edge_key(fq[:, a], fq[:, b])
        pos = np.searchsorted(eu, k)
        assert np.all(eu[pos] == k)
        cols.append(pos)
        vals.append(s * sgn)
    d1 = sp.coo_matrix((np.concatenate(vals), (np.tile(np.arange(nF), 3), np.concatenate(cols))), shape=(nF, nE)).tocsr()
    xa, xb, xc = X[fq[:, 0]], X[fq[:, 1]], X[fq[:, 2]]
    fn = np.cross(xb - xa, xc - xa)
    farea = 0.5 * np.linalg.norm(fn, axis=1)
    fn /= (2 * farea)[:, None]
    return dict(d0=d0, d1=d1, vol=vol, edual=estar_area, elen=elen, evec=evec, fdual=fdual, farea=farea, fn=fn,
                nT=nT, N=N)


def check_identities(cx, L):
    V = L ** 3
    t = cx["evec"] / cx["elen"][:, None]
    Se = np.einsum("e,ei,ej->ij", cx["edual"] * cx["elen"], t, t) / V
    Sf = np.einsum("f,fi,fj->ij", cx["fdual"] * cx["farea"], cx["fn"], cx["fn"]) / V
    return dict(vol=cx["vol"].sum() / V, Se=Se, Sf=Sf, dd=abs(cx["d1"] @ cx["d0"]).max(),
                neg_e=int((cx["edual"] < -1e-12).sum()), neg_f=int((cx["fdual"] < -1e-12).sum()),
                neg_v=int((cx["vol"] <= 0).sum()), nE=len(cx["elen"]), nF=len(cx["farea"]))


def operators(cx, naive=False, s_gauge=60.0):
    if naive:
        st0 = np.ones(cx["N"]); st1 = np.ones(len(cx["elen"])); st2 = np.ones(len(cx["farea"]))
        # scale naive stars so the scalar long-wave speed is ~1 (fair comparison of RATIOS only)
    else:
        st0 = cx["vol"]; st1 = cx["edual"] / cx["elen"]; st2 = cx["fdual"] / cx["farea"]
    d0, d1 = cx["d0"], cx["d1"]
    i0 = sp.diags(1 / np.sqrt(st0)); i1 = sp.diags(1 / np.sqrt(st1))
    K0 = (i0 @ d0.T @ sp.diags(st1) @ d0 @ i0).tocsc()
    S1h = sp.diags(np.sqrt(st1))
    K1 = (i1 @ d1.T @ sp.diags(st2) @ d1 @ i1 + s_gauge * S1h @ d0 @ sp.diags(1 / st0) @ d0.T @ S1h).tocsc()
    return K0, K1


def low_spectrum(K, nev, sigma=-1e-3):
    w = spl.eigsh(K, k=nev, sigma=sigma, which="LM", return_eigenvectors=False, tol=1e-10)
    return np.sort(w)


SHELLS = [1, 2, 3, 4]


def shell_counts():
    g = np.arange(-3, 4)
    G = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
    n2 = (G ** 2).sum(1)
    return {s: int((n2 == s).sum()) for s in SHELLS}


def split_shells(w, mult, nzero):
    w = w[nzero:]
    out, i = {}, 0
    for s in SHELLS:
        m = mult[s]
        if i + m > len(w):
            break
        out[s] = w[i:i + m]
        i += m
    return out


# Stealthy hyperuniform points: copied from r64 (r64 has no __main__ guard, so importing it re-runs it)
from scipy.optimize import minimize  # noqa: E402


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



def make_points():
    pts = {}
    rng = np.random.default_rng(165)
    pts["poisson_a"] = rng.random((N, 3)) * L
    t0 = time.time()
    p, resid, K = make_stealthy(N, float(L), 0.4, seed=165, iters=4000)
    R(f"stealthy chi=0.4 point set: residual S per constrained k = {resid:.1e}, K = {K:.3f}/a, {time.time()-t0:.0f}s")
    pts["stealthy"] = p
    return pts


def analyse(name, p, mult, nev0, nev1):
    out = []
    R_ = out.append
    t0 = time.time()
    cx = build_complex(p, float(L))
    ident = check_identities(cx, L)
    if not name.startswith("naive"):
        R_("")
        R_("=" * 78)
        R_(f"[{name}] complex and Hodge-star identities")
        R_("=" * 78)
        R_(f"tets {cx['nT']}, edges {ident['nE']}, faces {ident['nF']};  Euler V-E+F-T = {N-ident['nE']+ident['nF']-cx['nT']} (3-torus: 0)")
        R_(f"max |d1 d0| = {ident['dd']:.0f} (exact sequence: 0)")
        R_(f"sum of Voronoi cell volumes / L^3 = {ident['vol']:.12f}")
        R_(f"negative dual measures: edges {ident['neg_e']}, faces {ident['neg_f']}, cells {ident['neg_v']}")
        R_(f"max |sum_e |e||e*| t t^T / V - I| = {np.abs(ident['Se']-np.eye(3)).max():.1e}   (identity -> permittivity exactly 1)")
        R_(f"max |sum_f |f||f*| n n^T / V - I| = {np.abs(ident['Sf']-np.eye(3)).max():.1e}   (identity -> permeability exactly 1)")
    K0, K1 = operators(cx, naive=name.startswith("naive"))
    w0 = low_spectrum(K0, nev0)
    w1 = low_spectrum(K1, nev1)
    nz1 = int((w1 < 1e-8).sum())
    nz0 = int((w0 < 1e-8).sum())
    sh0 = split_shells(w0, mult, nz0)
    sh1 = split_shells(w1, {k: 2 * v for k, v in mult.items()}, nz1)
    d = dict(w0=w0, w1=w1, nz0=nz0, nz1=nz1)
    R_("")
    R_("=" * 78)
    R_(f"[{name}] spectrum  ({time.time()-t0:.0f}s)")
    R_("=" * 78)
    R_(f"zero modes: scalar {nz0} (expect 1), light {nz1} (expect 3 harmonic = uniform A on the 3-torus)")
    R_(" n^2   k      #sc #ph   c_scalar   c_light   c_light/c_scalar   spread_sc  spread_ph  gap-to-next(ph)")
    for s in SHELLS:
        if s not in sh0 or s not in sh1:
            continue
        k = 2 * np.pi * np.sqrt(s) / L
        a, b = sh0[s], sh1[s]
        cs, cl = np.sqrt(a.mean()) / k, np.sqrt(b.mean()) / k
        nxt = sh1.get(s + 1)
        gap = (nxt.min() - b.max()) / b.mean() if nxt is not None else np.nan
        R_(f" {s:2d}  {k:.4f}  {len(a):3d} {len(b):3d}   {cs:.6f}   {cl:.6f}   {cl/cs:.6f}        "
           f"{np.std(np.sqrt(a))/np.sqrt(a).mean():.1e}    {np.std(np.sqrt(b))/np.sqrt(b).mean():.1e}    {gap:+.2e}")
        d[f"s{s}"] = (k, cs, cl, np.std(np.sqrt(a)) / np.sqrt(a).mean(), np.std(np.sqrt(b)) / np.sqrt(b).mean())
    ks = np.array([d[f"s{s}"][0] for s in SHELLS if f"s{s}" in d])
    cs2 = np.array([d[f"s{s}"][1] for s in SHELLS if f"s{s}" in d]) ** 2
    cl2 = np.array([d[f"s{s}"][2] for s in SHELLS if f"s{s}" in d]) ** 2
    ps = np.polyfit(ks ** 2, cs2, 1)
    pl = np.polyfit(ks ** 2, cl2, 1)
    d["fit"] = (np.sqrt(ps[1]), -ps[0] / ps[1], np.sqrt(pl[1]), -pl[0] / pl[1])
    R_(f"fit c^2 = c0^2 (1 - beta k^2):  scalar c0 = {np.sqrt(ps[1]):.5f}, beta = {-ps[0]/ps[1]:.4f};"
       f"   light c0 = {np.sqrt(pl[1]):.5f}, beta = {-pl[0]/pl[1]:.4f};   c0_light/c0_scalar - 1 = {np.sqrt(pl[1]/ps[1])-1:+.2e}")
    return out, d


def main():
    style(plt)
    R.section("r165  Light on the same random cells as scalar waves (DEC Maxwell on the Voronoi-Delaunay complex)")
    R(f"box L = {L}, N = {N} points (mean spacing a = 1), periodic.  Hodge stars from the circumcentric (Voronoi) dual.")
    if os.path.exists(CACHE):
        old = dict(np.load(CACHE, allow_pickle=True))
        pts = {k: old["pts_" + k] for k in ("poisson_a", "stealthy")}
        R("(point sets loaded from cache)")
    else:
        pts = make_points()
    mult = shell_counts()
    R("box plane-wave shell multiplicities (scalar):", mult, " -> photon expects 2x (two polarisations)")
    nev0 = 1 + sum(mult.values())
    nev1 = 3 + 2 * sum(mult.values())
    jobs = [("poisson_a", "poisson_a"), ("stealthy", "stealthy"), ("naive_poisson_a", "poisson_a")]
    from multiprocessing import Pool
    with Pool(3) as pool:
        outs = pool.starmap(analyse, [(n, pts[b], mult, nev0, nev1) for n, b in jobs])
    data = {}
    for (n, _), (lines, d) in zip(jobs, outs):
        for ln in lines:
            R(ln)
        data[n] = d
    np.savez(CACHE, **{"pts_" + k: v for k, v in pts.items()},
             **{f"{n}_{q}": np.asarray(v, dtype=object) for n, d in data.items() for q, v in d.items()})

    # -------------------------------------------------------------------------------- figure
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
    for name, col, lab in [("poisson_a", S1, "Poisson (CFL stars)"), ("stealthy", S3, "Evenly spread (CFL stars)"),
                           ("naive_poisson_a", S2, "Poisson, all stars = 1")]:
        d = data[name]
        ks = [d[f"s{s}"][0] for s in SHELLS if f"s{s}" in d]
        ax[0].plot(ks, [d[f"s{s}"][2] / d[f"s{s}"][1] for s in SHELLS if f"s{s}" in d], "o-", color=col, label=lab)
    ax[0].axhline(1, color=MUTED, ls="--", lw=1)
    ax[0].set_xlabel("wave number k (1 / mean spacing)")
    ax[0].set_ylabel("speed of light / speed of scalar waves")
    ax[0].set_title("Light vs scalar speed on the same cells")
    ax[0].legend(fontsize=8)
    for name, col, lab in [("poisson_a", S1, "Poisson"), ("stealthy", S3, "Evenly spread")]:
        d = data[name]
        ks = np.array([d[f"s{s}"][0] for s in SHELLS if f"s{s}" in d])
        ax[1].plot(ks, [d[f"s{s}"][2] for s in SHELLS if f"s{s}" in d], "o-", color=col, label=lab + ", light")
        ax[1].plot(ks, [d[f"s{s}"][1] for s in SHELLS if f"s{s}" in d], "s--", color=col, alpha=0.6, label=lab + ", scalar")
    ax[1].axhline(1, color=MUTED, ls="--", lw=1)
    ax[1].set_xlabel("wave number k")
    ax[1].set_ylabel("wave speed (continuum c = 1)")
    ax[1].set_title("Both speeds tend to c = 1 as k -> 0")
    ax[1].legend(fontsize=7)
    d = data["poisson_a"]
    w1 = d["w1"][d["nz1"]:]
    w0 = d["w0"][d["nz0"]:]
    ax[2].plot(np.arange(len(w1)), np.sqrt(w1) * L / (2 * np.pi), ".", color=S1, ms=4, label="light modes")
    ax[2].plot(np.arange(len(w0)) * 2, np.sqrt(w0) * L / (2 * np.pi), ".", color=S2, ms=4, label="scalar modes (index x2)")
    for s in SHELLS:
        ax[2].axhline(np.sqrt(s), color=MUTED, ls=":", lw=0.8)
    ax[2].set_xlabel("mode number")
    ax[2].set_ylabel("omega L / 2 pi  (dotted: sqrt(n^2) of the box shells)")
    ax[2].set_title("Poisson cells: light modes come in 2x shells")
    ax[2].legend(fontsize=8)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    R.save()


if __name__ == "__main__":
    main()
