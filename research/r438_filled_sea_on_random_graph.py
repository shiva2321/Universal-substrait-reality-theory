"""
r438 / E434 -- Filled-sea gap on a random (disordered) graph: does an exponentially small gap survive?

Model: honeycomb tight-binding lattice (bipartite, Dirac cones) with sublattice mass Delta (the gap), on an
L x L torus, with two kinds of disorder:
  * chiral-SAFE disorder: random bond strengths t_ij = 1 + d*u, u in [-1,1] (keeps the sublattice symmetry);
  * chiral-BREAKING disorder: random next-nearest-neighbour hops eps*u (same sublattice, breaks chiral symmetry),
    and random on-site energies eps*u.
Measure the gap (smallest |E|) for Delta = 0 and Delta = 0.1 as a function of disorder.  Key question: if the
electron's gap is Delta/W = 4e-23, how small must chiral-breaking disorder be so it is not swamped?
Run: python3 research/r438_filled_sea_on_random_graph.py (about 1 min; numpy)
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report
R = Report("r438_filled_sea_on_random_graph")


def honeycomb(L):
    # sites: (x, y, s) with s in {0 (A), 1 (B)}; A at cell (x,y), B neighbours: same cell, x-1, y-1 cells
    idx = lambda x, y, s: ((x % L) * L + (y % L)) * 2 + s
    bonds = []
    nnn = []
    for x in range(L):
        for y in range(L):
            a = idx(x, y, 0)
            for (dx, dy) in [(0, 0), (-1, 0), (0, -1)]:
                bonds.append((a, idx(x + dx, y + dy, 1)))
            for s in (0, 1):
                i = idx(x, y, s)
                for (dx, dy) in [(1, 0), (0, 1), (1, -1)]:
                    nnn.append((i, idx(x + dx, y + dy, s)))
    return 2 * L * L, bonds, nnn


def gap(L, Delta, d, eps, rng):
    N, bonds, nnn = honeycomb(L)
    H = np.zeros((N, N))
    for (i, j) in bonds:
        t = 1.0 + d * rng.uniform(-1, 1)
        H[i, j] = H[j, i] = -t
    for (i, j) in nnn:
        t = eps * rng.uniform(-1, 1)
        H[i, j] += t; H[j, i] += t
    for i in range(N):
        H[i, i] = (Delta if i % 2 == 0 else -Delta) + eps * rng.uniform(-1, 1)
    ev = np.linalg.eigvalsh(H)
    return np.min(np.abs(ev))


L = 24
rng = np.random.default_rng(11)
R.section("1. Chiral-safe disorder (random bond strengths), L = %d: the gap is Delta, not shifted" % L)
for Delta in (0.1,):
    for d in (0.0, 0.1, 0.3, 0.5):
        g = [gap(L, Delta, d, 0.0, rng) for _ in range(3)]
        R(f"Delta={Delta}, bond disorder d={d}:  min|E| = {np.mean(g):.4f}  (clean {Delta}; k-grid limit for the clean case at this L)")
R("(clean lattice: the Dirac point sits on a k-grid so min|E| is limited by L; compare with disorder only qualitatively.)")

R.section("2. Chiral-BREAKING disorder: the Dirac-point level moves LINEARLY with the disorder, with a size-dependent prefactor")
rows = []
for eps in (1e-4, 1e-3, 1e-2, 3e-2, 1e-1):
    g = [gap(L, 0.0, 0.0, eps, rng) for _ in range(6)]
    rows.append((eps, np.mean(g)))
    R(f"eps={eps:7.0e}, Delta = 0:  mean min|E| = {np.mean(g):.3e}   ratio to eps = {np.mean(g)/eps:.3f}")
e = np.array([r[0] for r in rows]); y = np.array([r[1] for r in rows])
slope = np.polyfit(np.log(e[:4]), np.log(y[:4]), 1)[0]
R(f"log-log slope of the shift vs eps (small eps): {slope:.2f}  (1 = linear; finite size L={L} sets a floor ~ v/L)")
R("")
R("Reading: the shift is linear in eps with prefactor 0.02-0.04 = about 1/sqrt(N) (N=1152 sites: 0.029), the first-order average of the random term over an extended zero-energy state.")
R("So the shift is eps/sqrt(N_sites): in a big medium the average over many sites helps, but an electron localised on n sites feels eps/sqrt(n).")
R("For the electron's Delta/W = 4.2e-23, chiral-breaking terms must be below ~4e-23*sqrt(n) of the hopping (n = sites the mode spreads over), or the gap is that shift, not Delta.")
R("Chiral-safe disorder (bond strengths) does not move the gap in the bipartite model: the protection is an exact symmetry, not a statistical average.")
R("Verdict for a random graph (version B): the small gap survives only if the graph stays bipartite (exact sublattice symmetry) in the medium's growth rule.")
R("A random causal set / random geometric graph is NOT bipartite in general: odd cycles exist (triangles), so the protection has to be put in by hand.")
# triangle check on a random geometric graph
npts = 400
pts = rng.uniform(0, 1, (npts, 2))
rad = 1.5 / math.sqrt(npts)
D = np.linalg.norm(pts[:, None] - pts[None], axis=-1)
Aadj = ((D < rad) & (D > 0)).astype(int)
tri = int(np.trace(Aadj @ Aadj @ Aadj) / 6)
R(f"random geometric graph, N={npts}, mean degree {Aadj.sum()/npts:.1f}: triangles = {tri} (a bipartite graph has none)")
R.save()
