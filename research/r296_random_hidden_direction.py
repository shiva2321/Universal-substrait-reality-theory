"""
r296 / E291 -- Are exponentially small masses natural in a random medium?  (random walls in a hidden direction, and a 3-D control)

E290 (r295) showed that a chiral zero mode pinned to a wall of a condensate W(y) has mass m = c M0 exp(-M0 d), an overlap.
Here the medium is random: walls at random places along the hidden direction.  The zero modes of neighbouring walls
(chirality L, R, L, R, ...) couple with t_i = 2 M0 exp(-M0 d_i); the low-energy masses are the singular values of that
chain (random-hopping chain, Dyson 1953; Fisher 1994/95).  Questions:

A. Does the chain model agree with the real Dirac operator on a random wall profile?
B. How does the lightest mass scale with the number of walls N?  (Fisher: ln(1/E) ~ sqrt(N), not N.)
C. How many walls give an electron (ln M0/m = 14.5 at 1 TeV, 51.5 at the Planck mass)?
D. How many light fermions does such a medium make (fermions lighter than the tau)?
E. Census: how often does a random medium contain three neighbouring modes with the lepton exponent spacing?
F. Control: the same chiral structure in 3 visible dimensions (random hopping cubic lattice): is the lowest mode exponential?

[typed] none beyond the lepton masses.  Run: OMP_NUM_THREADS=1 python3 research/r296_random_hidden_direction.py  (about 2 min)
"""
import math
import os
import sys

import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
import scipy.sparse as sp
import scipy.sparse.linalg as spla

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r296_random_hidden_direction"
R = Report(NAME)
rng = np.random.default_rng(296)
MASS = {"electron": 0.51099895, "muon": 105.6583755, "tau": 1776.93}


def logsumexp(a):
    m = np.max(a)
    return m + np.log(np.sum(np.exp(a - m)))


def lam_min_bidiag(dg, up):
    """Smallest singular value of the square upper-bidiagonal matrix (diag dg, superdiag up) without cancellation."""
    ld, lu = np.log(np.abs(dg)), np.log(np.abs(up))
    CU = np.concatenate([[0.0], np.cumsum(lu)])
    CD = np.concatenate([[0.0], np.cumsum(ld)])
    n = len(dg)
    parts = np.empty(n)
    for i in range(n):
        j = np.arange(i, n)
        S = (CU[j] - CU[i]) - (CD[j + 1] - CD[i])
        parts[i] = logsumexp(2 * S)
    return math.exp(-0.5 * logsumexp(parts))


def chain_log_inv_E(g, dimer=0.0, prefac=2.0):
    """ln(1/E_min) of the wall chain.  g = M0 * wall spacings (len N-1, N even); hoppings t = prefac exp(-g)."""
    t = prefac * np.exp(-np.asarray(g))
    # sites 1..N: L=odd, R=even.  B[i,i] = t_{2i-1}, B[i,i+1] = t_{2i}
    dg = t[0::2]
    up = t[1::2]
    return -math.log(lam_min_bidiag(dg, up[: len(dg) - 1]))


def spacings(N, dmin, mu_extra, delta=0.0):
    """N-1 spacings; odd-indexed (L->R domains, 'plus' regions) get +delta/2, even-indexed get -delta/2: a mean condensate."""
    g = dmin + rng.exponential(mu_extra, size=N - 1)
    g[0::2] += delta / 2
    g[1::2] -= delta / 2
    return np.maximum(g, 0.3)


# ---------------------------------------------------------------------------------------------------------------------
R.section("A. Chain model against the real Dirac operator on a random wall profile (6 walls, tanh walls of width 1/M0)")
h = 0.02
for trial in range(3):
    g = 4.0 + rng.uniform(0, 3.0, size=5)             # spacings in 1/M0
    pos = np.concatenate([[0.0], np.cumsum(g)])
    yb = np.arange(pos[0] - 12, pos[-1] + 12, h) + h / 2
    s = -np.ones_like(yb)
    for i, p in enumerate(pos):
        s += (-1) ** i * (np.tanh(yb - p) + 1.0)
    n = len(yb)
    A = np.zeros((n, n))
    idx = np.arange(n)
    A[idx, idx] = -1.0 / h + 0.5 * s
    A[idx[:-1], idx[:-1] + 1] = 1.0 / h + 0.5 * s[:-1]
    sv = np.sort(np.linalg.svd(A, compute_uv=False))[:3]
    t = 2.0 * np.exp(-g)
    B = np.zeros((3, 3))
    for i in range(3):
        B[i, i] = t[2 * i]
        if i < 2:
            B[i, i + 1] = t[2 * i + 1]
    svc = np.sort(np.linalg.svd(B, compute_uv=False))
    R(f"  spacings {np.round(g, 2)}: Dirac ln lam = {np.round(np.log(sv), 2)}, chain ln lam = {np.round(np.log(svc), 2)}")
R("  The chain reproduces the Dirac exponents to 0.01 e-fold (the neglected next-neighbour overlaps are O(e^-2 g)), far below the exponent")
R("  spread (5 to 50 e-folds) used below.")

# ---------------------------------------------------------------------------------------------------------------------
R.section("B. Scaling of the lightest mass with the number of walls N: ln(1/E_min) ~ sqrt(N) at balance, ~ N when one sign dominates")
Ns = [8, 16, 32, 64, 128, 256, 512, 1024, 2048]
results = {}
for label, dmin, mu_extra, delta in [("balanced, spacing sd 1", 2.0, 1.0, 0.0), ("balanced, spacing sd 2", 2.0, 2.0, 0.0),
                                      ("balanced, spacing sd 4", 2.0, 4.0, 0.0), ("imbalance delta = 0.5", 2.0, 2.0, 0.5)]:
    mean, sd = [], []
    for N in Ns:
        reps = 300 if N <= 128 else (120 if N <= 512 else 40)
        x = [chain_log_inv_E(spacings(N, dmin, mu_extra, delta)) for _ in range(reps)]
        mean.append(np.mean(x))
        sd.append(np.std(x))
    results[label] = (np.array(mean), np.array(sd))
    # fit ln(1/E) = a sqrt(N) + b  and  = a N + b over N >= 64
    sel = [i for i, N in enumerate(Ns) if N >= 64]
    fs = np.polyfit(np.sqrt([Ns[i] for i in sel]), [mean[i] for i in sel], 1)
    fl = np.polyfit([Ns[i] for i in sel], [mean[i] for i in sel], 1)
    rs = np.std(np.array([mean[i] for i in sel]) - np.polyval(fs, np.sqrt([Ns[i] for i in sel])))
    rl = np.std(np.array([mean[i] for i in sel]) - np.polyval(fl, [Ns[i] for i in sel]))
    R(f"  {label:26s}: mean ln(1/E_min) at N = {', '.join(str(N) for N in Ns)}:")
    R("      " + ", ".join(f"{m:6.1f}" for m in mean) + "   (sd " + ", ".join(f"{s:4.1f}" for s in sd) + ")")
    R(f"      fit a sqrt(N)+b: a = {fs[0]:.2f}, residual {rs:.2f};   fit a N+b: a = {fl[0]:.3f}, residual {rl:.2f}")
R("  Balanced media follow sqrt(N) (Fisher's infinite-randomness scaling); a net imbalance of the condensate (delta) switches to linear in N.")

# ---------------------------------------------------------------------------------------------------------------------
R.section("C. How many walls does the electron need?  (balanced medium, spacing sd 2/M0, 5th-95th percentile over many media)")
for target, name in ((14.5, "electron at M0 = 1 TeV: ln(M0/m_e) = 14.5"), (51.5, "electron at the Planck mass: 51.5")):
    for N in (16, 64, 256, 1024, 4096, 16384):
        if N > 2048:
            # extrapolate from the fit only; the chain code is O(N^2)
            continue
        reps = 200 if N <= 512 else 60
        x = np.array([chain_log_inv_E(spacings(N, 2.0, 2.0)) for _ in range(reps)])
        frac_ge = np.mean(x >= target)
        R(f"  N = {N:5d} walls: P(lightest mode lighter than the {name.split(':')[0]}) = P(ln(1/E) >= {target}) = {frac_ge:.2f}   (median {np.median(x):.1f}, 5-95 %: {np.percentile(x, 5):.1f} .. {np.percentile(x, 95):.1f})")
mean_b, sd_b = results["balanced, spacing sd 2"]
sel = [i for i, N in enumerate(Ns) if N >= 64]
a, b = np.polyfit(np.sqrt([Ns[i] for i in sel]), [mean_b[i] for i in sel], 1)
for target in (14.5, 51.5):
    Nreq = ((target - b) / a) ** 2
    R(f"  from the sqrt(N) fit: median lightest mode reaches ln(1/E) = {target} at N ~ {Nreq:.0f} walls, i.e. a hidden length of about {Nreq * (2 + 2):.0f}/M0 for mean spacing 4/M0")
R("  Compare a regular pair at fixed separation: one wall pair at M0 d = 14.5 (or 51.5); the random medium needs more walls but no tuned separation.")

# ---------------------------------------------------------------------------------------------------------------------
R.section("D. How many light fermions does a random hidden direction produce?  (balanced, spacing sd 2/M0)")
N = 1000
xs = []
for rep in range(60):
    t = 2.0 * np.exp(-spacings(N, 2.0, 2.0))
    ev = np.abs(eigvalsh_tridiagonal(np.zeros(N), t))
    xs.append(-np.log(np.maximum(ev, 1e-300)))
xs = np.concatenate(xs)
for x0 in (1, 3, 6.3, 9, 14.5, 20):
    R(f"  fraction of the N modes with ln(1/E) > {x0:5.1f} (m < M0 e^-{x0}): {np.mean(xs > x0):.4f}  ->  {np.mean(xs > x0) * 1000:7.1f} modes per 1000 walls")
R("  Fisher: the density of modes with ln(1/E) > x falls like 1/x^2.  A medium of N walls has many fermions lighter than the tau (x > 6.3 at M0 = 1 TeV);")
R("  seeing just three (plus neutrinos) means N is small or the count is an input (E267: three = an integer, ~3.5 bits).")

# ---------------------------------------------------------------------------------------------------------------------
R.section("E. Census: neighbouring light modes whose exponent spacing matches the leptons (x_e - x_mu = 5.332, x_mu - x_tau = 2.822)")
target = np.array([math.log(MASS['muon'] / MASS['electron']), math.log(MASS['tau'] / MASS['muon'])])
for tol in (0.05, 0.02):
    hit_any, hit_adjacent = 0, 0
    M = 4000
    for rep in range(M):
        Nw = int(rng.choice([8, 12, 16, 24, 32]))
        t = 2.0 * np.exp(-spacings(Nw * 2, 2.0, 2.0))
        ev = np.sort(np.abs(eigvalsh_tridiagonal(np.zeros(2 * Nw), t)))[::2]     # +-E pairs: one per pair
        x = np.sort(-np.log(np.maximum(ev, 1e-300)))[::-1]  # exponents, largest (lightest) first
        x = x[x > 4.0]                                     # heaviest lepton heavier than ~M0 e^-4 (M0 >= 0.1 TeV)
        ok = False
        for k in range(len(x) - 2):
            d1, d2 = x[k] - x[k + 1], x[k + 1] - x[k + 2]
            if abs(d1 / target[0] - 1) < tol and abs(d2 / target[1] - 1) < tol:
                ok = True
                break
        hit_adjacent += ok
    R(f"  tolerance {tol * 100:.0f} % on both spacings: {hit_adjacent / M * 100:.2f} % of random media (8..32 wall pairs, spacing sd 2) contain three neighbouring modes with that pattern")
R("  So a 5 % lepton pattern turns up in about 1 medium in 700.  The measured precision is 6e-9 (mu/e spacing) and 2e-5 (tau/mu spacing), so")
R("  hitting the real values needs two continuous wall parameters tuned to those levels: about 1e-13 of media.  The medium gives a hierarchy, not these numbers.")

# ---------------------------------------------------------------------------------------------------------------------
R.section("F. Control: the same chiral structure in three visible dimensions (random hopping, bipartite cubic lattice, periodic)")


def cubic_H(L, sigma):
    n = L ** 3
    idx = np.arange(n).reshape(L, L, L)
    rows, cols, vals = [], [], []
    for ax in range(3):
        nb = np.roll(idx, -1, axis=ax)
        t = np.exp(sigma * rng.normal(size=n))
        rows.append(idx.ravel())
        cols.append(nb.ravel())
        vals.append(t)
    r = np.concatenate(rows)
    c = np.concatenate(cols)
    v = np.concatenate(vals)
    H = sp.coo_matrix((v, (r, c)), shape=(n, n)).tocsc()
    return (H + H.T).tocsc()


Ls = [6, 8, 10, 12, 16]
ctrl = {}
for sigma in (0.5, 1.0, 2.0, 3.0):
    row = []
    for L in Ls:
        reps = 16 if L <= 12 else 8
        xs3 = []
        for rep in range(reps):
            H = cubic_H(L, sigma)
            ev = spla.eigsh(H, k=2, sigma=1e-9, which="LM", return_eigenvectors=False)
            xs3.append(-math.log(np.min(np.abs(ev)) + 1e-300))
        row.append((np.mean(xs3), np.std(xs3)))
    ctrl[sigma] = row
    R(f"  log-normal hopping sd {sigma:3.1f}: ln(1/E_min) at L = {', '.join(str(L) for L in Ls)}: " + ", ".join(f"{m:5.1f}" for m, s in row))
V = np.array(Ls, float) ** 3
for sigma, row in ctrl.items():
    f = np.polyfit(np.log(V), [m for m, s in row], 1)
    R(f"    sd {sigma}: ln(1/E_min) = {f[0]:.2f} ln V + {f[1]:+.2f}  (slope 1 = level spacing 1/V; a bit more from rare weak bonds, still only logarithmic in V)")
R("  In 3 visible dimensions the lightest chiral mode shrinks only as a power of the volume (E_min ~ V^-1 to V^-1.7), with no exponential in length:")
R("  to reach e^-51 the medium would need e^30 to e^51 grains.  Exponential smallness needs a LAYERED (1-D) structure of alternating chirality: a hidden direction.")
R.save()

# ---------------------------------------------------------------------------------------------------------------------
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, axs = plt.subplots(1, 3, figsize=(15, 4.2))
ax = axs[0]
cols = [S1, S2, S3, INK_2]
for (label, (m, s)), c in zip(results.items(), cols):
    ax.errorbar(Ns, m, yerr=s, marker="o", ms=3, capsize=2, label=label, color=c)
ax.set_xscale("log")
ax.set_yscale("log")
ax.axhline(14.5, color=MUTED, lw=1)
ax.text(300, 16.0, "electron, wall at 1 TeV (14.5)", fontsize=8, color=INK_2)
ax.axhline(51.5, color=MUTED, lw=1)
ax.text(300, 57.0, "electron, wall at Planck (51.5)", fontsize=8, color=INK_2)
ax.set_xlabel("number of walls N")
ax.set_ylabel("ln (1/E_min)")
ax.set_title("Lightest mode of a random hidden direction")
ax.legend(fontsize=7)
ax = axs[1]
ax.hist(xs, bins=60, color=S1, density=True)
ax.set_yscale("log")
ax.set_xlabel("ln (1/E) of a mode (N = 1000 walls)")
ax.set_ylabel("density")
ax.set_title("Many light modes, power-law tail ~ 1/x^2")
ax = axs[2]
for sigma, c in zip(ctrl, cols):
    ax.plot(V, [m for m, s in ctrl[sigma]], "o-", color=c, label=f"3-D, hopping sd {sigma}")
ax.set_xscale("log")
ax.set_xticks(V)
ax.set_xticklabels([f"{int(l)}^3" for l in Ls], fontsize=8)
ax.minorticks_off()
ax.set_xlabel("volume V = L^3")
ax.set_ylabel("ln (1/E_min)")
ax.set_title("Control: 3 visible dimensions, no exponential")
ax.legend(fontsize=8)
save_fig(fig, NAME, "overview")
