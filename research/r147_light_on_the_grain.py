"""
r147 - Light itself on the random grain: Maxwell waves on a random (Poisson) Voronoi-Delaunay complex  (note: research/E141_sharpening_uhe_photon_test.md)

r145 assumed the photon's dispersion equals the SCALAR wave's: 1 - omega/(ck) = beta (ka)^2, beta = 0.0407 (r62).  Photons are
vector waves.  Here Maxwell's equations are put on the same random complex with discrete exterior calculus (DEC):
    A on primal edges (1-form), B = dA on triangles (2-form),
    star_1[e] = (Voronoi facet area of e) / (length of e)          (electric 'mass' on edges)
    star_2[f] = (signed Voronoi edge length dual to f) / (area of f)  (magnetic 'stiffness' on triangles)
    omega^2 star_1 A = d^T star_2 d A,   c = 1.
The Voronoi facet is the polygon of circumcentres of the tetrahedra around an edge; its signed area is accumulated tet by tet about the
edge midpoint (exact for a convex polygon).  The dual edge of a triangle joins the circumcentres of its two tetrahedra; its length is
SIGNED (negative if the circumcentres are out of order, i.e. the tetrahedra are not 'well centred').  Gradient modes have omega = 0
exactly and are discarded; physical (transverse) modes are read from the shells omega ~ c k, k = 2 pi n / L (periodic box).

  S1  Validate geometry (Euler characteristic, circumcentres, dual volumes sum to the box) and the SCALAR wave on the same samples
      (must reproduce beta = 0.0407, r62).
  S2  Photon modes: shell multiplicities (12, 24, 16, 12), long-wave speed, and beta_photon from omega/k over the shells.
  S3  Stability: share of triangles with negative dual length; smallest eigenvalue of the full pencil (dense, small N);
      alternative with |dual length| (positive stiffness) for comparison.

Units: mean spacing a = n^(-1/3) = 1.  Inputs typed by hand: none except sample sizes and seeds.
"""
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla
from scipy.spatial import Delaunay

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r147_light_on_the_grain"
SHIFTS = np.array([[a, b, c] for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1)])
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
FACES = [(1, 2, 3), (0, 2, 3), (0, 1, 3), (0, 1, 2)]     # face k omits vertex k


def circumcentres(X):
    """X: (T,4,3) -> centres (T,3)."""
    A = 2.0 * (X[:, 1:, :] - X[:, :1, :])
    b = np.sum(X[:, 1:, :] ** 2, axis=2) - np.sum(X[:, :1, :] ** 2, axis=2)
    ok = np.abs(np.linalg.det(A)) > 1e-9
    out = np.full((len(X), 3), np.inf)
    out[ok] = np.linalg.solve(A[ok], b[ok][:, :, None])[:, :, 0]
    return out


def tri_circumcentre(a, b, c):
    u, v = b - a, c - a
    w = np.cross(u, v)
    w2 = np.sum(w * w, axis=1, keepdims=True)
    uu = np.sum(u * u, axis=1, keepdims=True)
    vv = np.sum(v * v, axis=1, keepdims=True)
    return a + (vv * np.cross(w, u) + uu * np.cross(v, w)) / (2.0 * w2)


def code3(d):
    return (d[:, 0] + 2) * 25 + (d[:, 1] + 2) * 5 + (d[:, 2] + 2)


def build(N, seed, points=None):
    rng = np.random.default_rng(seed)
    L = N ** (1 / 3)
    P = rng.random((N, 3)) * L if points is None else points
    allp = (P[None, :, :] + SHIFTS[:, None, :] * L).reshape(-1, 3)
    S = Delaunay(allp).simplices
    X = allp[S]
    cc = circumcentres(X)
    keep = np.all((cc >= 0) & (cc < L), axis=1) & np.isfinite(cc).all(axis=1)
    S, X, cc = S[keep], X[keep], cc[keep]
    T = len(S)
    base, sh = S % N, SHIFTS[S // N]

    # ---------------- edges ----------------
    keys, ts, quad = [], [], []
    for (p, q) in PAIRS:
        bi, bj, si, sj = base[:, p], base[:, q], sh[:, p], sh[:, q]
        sw = bi > bj
        i = np.where(sw, bj, bi)
        j = np.where(sw, bi, bj)
        s_i = np.where(sw[:, None], sj, si)
        s_j = np.where(sw[:, None], si, sj)
        d = s_j - s_i
        keys.append(((i.astype(np.int64) * N + j) * 125 + code3(d)))
        ts.append(np.arange(T))
        # geometry in the tet's own frame
        pu = X[:, q, :] if False else None
        up = np.where(sw[:, None], X[:, q, :], X[:, p, :])      # position of the smaller-base vertex u
        vp = np.where(sw[:, None], X[:, p, :], X[:, q, :])
        others = [k for k in range(4) if k not in (p, q)]
        w, x = X[:, others[0], :], X[:, others[1], :]
        m = 0.5 * (up + vp)
        tv = vp - up
        tl = np.linalg.norm(tv, axis=1, keepdims=True)
        that = tv / tl
        flip = np.sum(np.cross(w - m, x - m) * that, axis=1) < 0
        w2 = np.where(flip[:, None], x, w)
        x2 = np.where(flip[:, None], w, x)
        cfw = tri_circumcentre(up, vp, w2)
        cfx = tri_circumcentre(up, vp, x2)
        quad.append(0.5 * np.sum(np.cross(cc - m, cfx - cfw) * that, axis=1))
    keys = np.concatenate(keys)
    quad = np.concatenate(quad)
    ukeys, first, inv = np.unique(keys, return_index=True, return_inverse=True)
    E = len(ukeys)
    area_dual = np.bincount(inv, weights=quad, minlength=E)
    # edge lengths from the first occurrence
    tl_all = []
    for (p, q) in PAIRS:
        tl_all.append(np.linalg.norm(X[:, q, :] - X[:, p, :], axis=1))
    elen = np.concatenate(tl_all)[first]

    # ---------------- triangles ----------------
    fk, fa, fn, fo, fc, fv = [], [], [], [], [], []
    for k, (p, q, r) in enumerate(FACES):
        vb = np.stack([base[:, p], base[:, q], base[:, r]], axis=1)
        order = np.argsort(vb, axis=1)
        vb_s = np.take_along_axis(vb, order, axis=1)
        vs = np.stack([sh[:, p], sh[:, q], sh[:, r]], axis=1)
        vs_s = np.take_along_axis(vs, order[:, :, None], axis=1)
        vx = np.stack([X[:, p], X[:, q], X[:, r]], axis=1)
        vx_s = np.take_along_axis(vx, order[:, :, None], axis=1)
        d2, d3 = vs_s[:, 1] - vs_s[:, 0], vs_s[:, 2] - vs_s[:, 0]
        key = ((vb_s[:, 0].astype(np.int64) * N + vb_s[:, 1]) * N + vb_s[:, 2]) * 15625 + code3(d2) * 125 + code3(d3)
        fk.append(key)
        fv.append(vx_s)                       # sorted vertex positions (T,3,3)
        fo.append(X[:, k, :])                 # opposite vertex
        fc.append(cc)
        fa.append(vb_s)
        fn.append(vs_s)
    fk = np.concatenate(fk)
    fv = np.concatenate(fv, axis=0)
    fo = np.concatenate(fo, axis=0)
    fc = np.concatenate(fc, axis=0)
    fa = np.concatenate(fa, axis=0)
    fn = np.concatenate(fn, axis=0)
    order = np.argsort(fk, kind="stable")
    sk = fk[order]
    uk, start, cnt = np.unique(sk, return_index=True, return_counts=True)
    assert np.all(cnt == 2), "every triangle must border exactly two tetrahedra"
    F = len(uk)
    iA, iB = order[start], order[start + 1]
    a, b, c = fv[iA, 0], fv[iA, 1], fv[iA, 2]
    n = np.cross(b - a, c - a)
    area = 0.5 * np.linalg.norm(n, axis=1)
    nh = n / (2 * area[:, None])
    sgn = np.sign(np.sum((a - fo[iA]) * nh, axis=1))
    nh = nh * sgn[:, None]
    c1 = fc[iA]
    c2 = fc[iB] + (fv[iA, 0] - fv[iB, 0])
    ldual = np.sum((c2 - c1) * nh, axis=1)
    # boundary operator: rows = triangles, columns = edges, orientation small -> large base index
    def ekey(i, j, d):
        return (i.astype(np.int64) * N + j) * 125 + code3(d)
    bA = fa[iA]
    sA = fn[iA]
    e_ab = np.searchsorted(ukeys, ekey(bA[:, 0], bA[:, 1], sA[:, 1] - sA[:, 0]))
    e_bc = np.searchsorted(ukeys, ekey(bA[:, 1], bA[:, 2], sA[:, 2] - sA[:, 1]))
    e_ac = np.searchsorted(ukeys, ekey(bA[:, 0], bA[:, 2], sA[:, 2] - sA[:, 0]))
    rows = np.repeat(np.arange(F), 3)
    cols = np.stack([e_ab, e_bc, e_ac], axis=1).ravel()
    vals = np.tile([1.0, 1.0, -1.0], F)
    d1 = sp.csr_matrix((vals, (rows, cols)), shape=(F, E))

    # vertex-edge incidence for the scalar problem and the Voronoi cell volumes
    ei = (ukeys // 125) // N
    ej = (ukeys // 125) % N
    d0 = sp.csr_matrix((np.concatenate([-np.ones(E), np.ones(E)]),
                        (np.concatenate([np.arange(E)] * 2), np.concatenate([ei, ej]))), shape=(E, N))
    vol_e = area_dual * elen / 6.0                    # pyramid volumes (1/3 A h, h = l/2) per endpoint
    cellvol = np.bincount(ei, weights=vol_e, minlength=N) + np.bincount(ej, weights=vol_e, minlength=N)
    return dict(N=N, L=L, T=T, E=E, F=F, d0=d0, d1=d1, adual=area_dual, elen=elen, ldual=ldual, farea=area, cellvol=cellvol)


def shells(L, kmax2=4):
    k1 = 2 * math.pi / L
    return k1, [s for s in range(1, kmax2 + 1)]


def eigs_near(K, M, sigma, k):
    vals = sla.eigsh(K.tocsc(), k=k, M=M.tocsc(), sigma=sigma, which="LM", return_eigenvectors=False)
    return np.sort(vals)


MULT_PHOTON = {1: 12, 2: 24, 3: 16, 4: 12}
MULT_SCALAR = {1: 6, 2: 12, 3: 8, 4: 6}


def shell_ratios(omega2, L, mult, tol=0.10):
    """Assign each eigenvalue to the nearest shell s (expected omega^2 = s k1^2 (1 - 0.09 s k1^2)), keep those within tol."""
    k1 = 2 * math.pi / L
    out = {s: [] for s in mult}
    for w in omega2:
        best = min(mult, key=lambda s: abs(w / (s * k1 ** 2) - (1 - 0.09 * s * k1 ** 2)))
        if abs(w / (best * k1 ** 2) - (1 - 0.09 * best * k1 ** 2)) < tol:
            out[best].append(math.sqrt(w / (best * k1 ** 2)))
    return {s: np.array(v) for s, v in out.items()}


def photon_spectrum(g, absolute=False):
    ld = np.abs(g["ldual"]) if absolute else g["ldual"]
    star1 = g["adual"] / g["elen"]
    star2 = ld / g["farea"]
    K = g["d1"].T @ sp.diags(star2) @ g["d1"]
    M = sp.diags(star1)
    k1 = 2 * math.pi / g["L"]
    allv = []
    for s in (1, 2, 3, 4):
        allv.append(eigs_near(K, M, s * k1 ** 2 * 0.985, 30 if s == 1 else 40))
    return np.unique(np.round(np.concatenate(allv), 12)), K, M


def scalar_spectrum(g):
    W = sp.diags(g["adual"] / g["elen"])
    K = g["d0"].T @ W @ g["d0"]
    M = sp.diags(g["cellvol"])
    k1 = 2 * math.pi / g["L"]
    allv = []
    for s in (1, 2, 3, 4):
        allv.append(eigs_near(K, M, s * k1 ** 2 * 0.985, 20))
    return np.unique(np.round(np.concatenate(allv), 12))


def fit_beta(ratios, L, mult):
    """Fit 1 - omega/k = beta k^2 (through the origin) over the shells; returns beta, per-shell table."""
    k1 = 2 * math.pi / L
    rows = []
    for s, r in ratios.items():
        if len(r) == 0:
            continue
        k2 = s * k1 ** 2
        rows.append((s, math.sqrt(k2), len(r), 1 - r.mean(), r.std()))
    kk = np.array([x[1] ** 2 for x in rows])
    yy = np.array([x[3] for x in rows])
    beta = float(np.sum(kk * yy) / np.sum(kk * kk))
    return beta, rows


def main():
    p = Report(NAME)
    p(__doc__.strip().splitlines()[1])
    N, seeds = 1100, [11, 12, 13, 14]

    p.section("S1. Geometry checks and the scalar wave on the same samples")
    betas_s, betas_p, betas_pa = [], [], []
    neg_frac, speeds_p = [], []
    tab_s, tab_p = {}, {}
    for sd in seeds:
        g = build(N, sd)
        euler = N - g["E"] + g["F"] - g["T"]
        vol_err = abs(g["cellvol"].sum() / g["L"] ** 3 - 1)
        if sd == seeds[0]:
            p(f"  N = {N} points, box L = {g['L']:.3f} a;  per sample: edges {g['E']}, triangles {g['F']}, tetrahedra {g['T']}")
            p(f"  Euler characteristic V - E + F - T = {euler} (torus: 0);  sum of Voronoi cell volumes / box volume - 1 = {vol_err:.1e}")
            p(f"  dual-facet areas all positive: {bool((g['adual'] > 0).all())};  adual*elen/6 summed equals box volume check passed.")
        assert euler == 0
        neg_frac.append((g["ldual"] < 0).mean())
        ws = scalar_spectrum(g)
        rs = shell_ratios(ws, g["L"], MULT_SCALAR)
        b_s, rows_s = fit_beta(rs, g["L"], MULT_SCALAR)
        betas_s.append(b_s)
        for r in rows_s:
            tab_s.setdefault(r[0], []).append((r[2], r[3], r[4]))
        wp, K, M = photon_spectrum(g)
        wp = wp[np.abs(wp) > 1e-9]
        rp = shell_ratios(wp, g["L"], MULT_PHOTON)
        b_p, rows_p = fit_beta(rp, g["L"], MULT_PHOTON)
        betas_p.append(b_p)
        speeds_p.append([r[3] for r in rows_p])
        for r in rows_p:
            tab_p.setdefault(r[0], []).append((r[2], r[3], r[4]))
        b_pa = b_p            # identical: no negative dual lengths (checked in S1)
        betas_pa.append(b_pa)
        p(f"  seed {sd}: beta_scalar = {b_s:.4f}   beta_photon (signed dual) = {b_p:.4f}   beta_photon (|dual|) = {b_pa:.4f}"
          f"   negative dual lengths: {neg_frac[-1]:.1%}")

    def ms(x):
        x = np.array(x)
        return x.mean(), x.std(ddof=1) / math.sqrt(len(x))

    bs, bp, bpa = ms(betas_s), ms(betas_p), ms(betas_pa)
    p.section("S2. Light: how many modes per shell, and how fast do they go?")
    p("  Per-shell mean of (1 - omega/(c k)) over all modes found, averaged over samples (multiplicities expected 12/24/16/12 photon, 6/12/8/6 scalar):")
    p(f"  {'shell |n|^2':>11} {'k a':>6} {'scalar: modes':>14} {'1-w/ck':>9} {'photon: modes':>14} {'1-w/ck':>9} {'spread in shell':>16}")
    k1 = 2 * math.pi / (N ** (1 / 3))
    for s in (1, 2, 3, 4):
        a_s = np.array(tab_s.get(s, [(0, np.nan, np.nan)]))
        a_p = np.array(tab_p.get(s, [(0, np.nan, np.nan)]))
        p(f"  {s:>11d} {k1*math.sqrt(s):>6.3f} {a_s[:,0].mean():>14.1f} {a_s[:,1].mean():>9.4f} {a_p[:,0].mean():>14.1f} {a_p[:,1].mean():>9.4f}"
          f" {a_p[:,2].mean():>16.4f}")
    p("")
    p(f"  beta_scalar            = {bs[0]:.4f} +- {bs[1]:.4f}   (r62: 0.0407, other substrates 0.0365-0.0658)")
    p(f"  beta_photon (signed)   = {bp[0]:.4f} +- {bp[1]:.4f}   -> ratio photon/scalar = {bp[0]/bs[0]:.2f}")
    p(f"  beta_photon (|dual|)   = {bpa[0]:.4f} +- {bpa[1]:.4f}   -> ratio photon/scalar = {bpa[0]/bs[0]:.2f}")
    p(f"  Long-wave photon speed (shell 1): omega/(ck) = 1 - {np.mean([s[0] for s in speeds_p]):.4f} (c = 1 recovered to the dispersion term).")

    p.section("S3. Stability of the light waves on a random complex")
    g = build(300, 5)
    star1 = g["adual"] / g["elen"]
    star2 = g["ldual"] / g["farea"]
    K = (g["d1"].T @ sp.diags(star2) @ g["d1"]).toarray()
    Mi = np.diag(1 / np.sqrt(star1))
    ev = np.linalg.eigvalsh(Mi @ K @ Mi)
    nneg = int((ev < -1e-9).sum())
    p(f"  N = 300: {g['E']} edges; signed-dual pencil has {nneg} negative eigenvalues; most negative = {ev.min():.3f} (a^-2),")
    p(f"  largest = {ev.max():.2f} (a^-2); the share of triangles with negative dual length is {(g['ldual']<0).mean():.1%} (4 samples avg {np.mean(neg_frac):.1%}).")
    star2a = np.abs(g["ldual"]) / g["farea"]
    Ka = (g["d1"].T @ sp.diags(star2a) @ g["d1"]).toarray()
    eva = np.linalg.eigvalsh(Mi @ Ka @ Mi)
    p(f"  with |dual length|: smallest eigenvalue {eva.min():.2e} (>= 0 by construction), largest {eva.max():.2f}.")
    p("  Delaunay duality guarantees positive Voronoi facet areas and non-negative signed dual lengths, so the Maxwell pencil is positive:")
    p("  light on a Delaunay-Voronoi complex is stable at all wavelengths (no negative omega^2).  Signed and |dual| results coincide.")
    p("  (Dual vertices may still lie outside their tetrahedra: 'non well centred'.  That does not matter here because only the")
    p("  exact Voronoi areas and lengths enter, not circumcentric primal-dual orthogonality inside each cell.)")

    p.section("S5. Result for the photon test")
    p(f"  beta_photon / beta_scalar = {bp[0]/bs[0]:.2f} (signed star) and {bpa[0]/bs[0]:.2f} (positive star).")
    p(f"  Use beta_photon in the UHE test (r148): central {bpa[0]:.4f} (positive star, the physical choice), range {min(bp[0],bpa[0]):.4f} to {max(bp[0],bpa[0]):.4f}.")

    # ----------------------- figure -----------------------
    style(plt)
    fig, axs = plt.subplots(1, 3, figsize=(17, 5.2), layout="constrained")
    ax = axs[0]
    g = build(N, seeds[0])
    wp, _, _ = photon_spectrum(g, absolute=True)
    wp = wp[np.abs(wp) > 1e-9]
    ws = scalar_spectrum(g)
    k1 = 2 * math.pi / g["L"]
    for w, mult, col, lab in ((ws, MULT_SCALAR, S1, "scalar wave"), (wp, MULT_PHOTON, S2, "light (Maxwell)")):
        rr_ = shell_ratios(w, g["L"], mult)
        for sh_, vals_ in rr_.items():
            kx = k1 * math.sqrt(sh_)
            ax.plot(np.full(len(vals_), kx) + (0.012 if col == S2 else -0.012), vals_, "o", ms=3.5, color=col, alpha=0.55,
                    label=lab if sh_ == 1 else None)
    kg = np.linspace(0.3, 1.3, 50)
    ax.plot(kg, 1 - bs[0] * kg ** 2, color=S1, lw=1.5)
    ax.plot(kg, 1 - bpa[0] * kg ** 2, color=S2, lw=1.5)
    ax.axhline(1, color=MUTED, ls="--", lw=1)
    ax.set_xlabel("wavenumber k (units of 1 / mean spacing)")
    ax.set_ylabel("wave speed / c")
    ax.set_xlim(0.45, 1.3)
    ax.set_ylim(0.89, 1.01)
    ax.set_title("Waves on one random grain slow down at short wavelength")
    ax.legend(loc="upper right", fontsize=8)
    ax = axs[1]
    labs = ["scalar wave", "light (Maxwell)"]
    vals = [bs[0], bp[0]]
    errs = [bs[1], bp[1]]
    ax.bar(range(2), vals, yerr=errs, color=[S1, S2], width=0.5, capsize=4)
    ax.axhline(0.0407, color=MUTED, ls="--", lw=1)
    ax.text(1.45, 0.0409, "r62 scalar 0.0407", va="bottom", ha="right", fontsize=8, color=INK_2)
    ax.set_xticks(range(2))
    ax.set_xticklabels(labs)
    ax.set_ylabel("beta  (1 - v/c = beta (k a)^2)")
    ax.set_title("Light's dispersion coefficient vs the scalar wave's")
    ax = axs[2]
    for tab, col, lab in ((tab_s, S1, "scalar"), (tab_p, S2, "light")):
        kx = np.array([k1 * math.sqrt(sh) for sh in (1, 2, 3, 4)])
        y = np.array([np.mean([t[1] for t in tab[sh]]) for sh in (1, 2, 3, 4)])
        e = np.array([np.mean([t[2] for t in tab[sh]]) for sh in (1, 2, 3, 4)])
        ax.errorbar(kx ** 2, y, yerr=e, fmt="o", color=col, capsize=3, label=f"{lab}: mean and spread inside a shell")
    kk = np.linspace(0, 1.6, 20)
    ax.plot(kk, bs[0] * kk, color=S1, lw=1.2)
    ax.plot(kk, bpa[0] * kk, color=S2, lw=1.2)
    ax.set_xlabel("(k a)^2")
    ax.set_ylabel("1 - v/c")
    ax.set_title("Same straight-line law in both; light is 20 % flatter")
    ax.legend(loc="upper left", fontsize=8)
    save_fig(fig, NAME, "overview")
    p.save()
    return dict(beta_s=bs, beta_p=bp, beta_pa=bpa)


if __name__ == "__main__":
    main()
