"""
r70 - Can the lattice cap that makes black holes bounce be the same in every direction?
      (standalone note: research/E65_direction_free_bounce.md; follows E64/r69, agenda Q9b)

E64: a lattice medium whose compression momentum lives on a circle (Brillouin zone) caps the compression rate and makes
collapse bounce: H^2 = (8 pi G/3) rho (1 - rho/rho_c).  But a lattice has directions, and E52/E57/E59 showed the substrate
must look the same in every direction.  Shivam chose this test (2026-12-13).

  P1  A cubic lattice caps the compression rate along its three axes.  A black-hole interior collapses unevenly (Kasner
      exponents -1/3, 2/3, 2/3).  How much does the onset of the cap depend on how the collapse is oriented?
  P2  Can GR's 'flow energy' K_ij K^ij - K^2 be built from links pointing in random directions?  (exact identity)
  P3  A random substrate: average the capped link terms over N random link directions.  Orientation dependence vs N.
  P4  Uneven collapse with a cap on the VOLUME rate only (rotation-free by construction): does it still bounce, and does
      the shear stay finite?  (Bianchi I; shear energy acts as stiff matter)
  P5  The spacing the bounce needs vs the spacings allowed by PeV photons (E59) and by Jacobson's G (E59).
Planck units unless stated.  Runs in about 20 s; needs sympy, numpy, scipy, matplotlib.
"""
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r70_direction_free_bounce"
rep = Report(NAME)
T0 = time.time()
style(plt)
rng = np.random.default_rng(20261213)
GAMMA_BI = 0.2375

KASNER_BH = np.array([-1 / 3, 2 / 3, 2 / 3])   # Schwarzschild interior near r = 0 (and generic BKL-type collapse locally)
ROTS = Rotation.random(20000, random_state=12345).as_matrix()

# ==========================================================================================================================
rep.section("P1  A cubic lattice caps the compression rate along its axes: uneven collapse")
rep("Collapse rates K_ij = diag(p1, p2, p3)/t in the collapse's own axes, rotated by R relative to the lattice.  A cap on")
rep("each lattice axis acts on the diagonal entries K_xx, K_yy, K_zz.  The cap is first reached when max_n |K_nn| hits 1/lambda.")
rep("Measure D = max_n |K_nn| in units of the mean rate |K|/3 (K = trace).")
for name, p in [("isotropic collapse (1/3,1/3,1/3)", np.array([1 / 3] * 3)), ("black-hole interior (-1/3,2/3,2/3)", KASNER_BH)]:
    Ds = np.array([np.max(np.abs(np.diag(R @ np.diag(p) @ R.T))) for R in ROTS]) / (abs(p.sum()) / 3)
    rep(f"  {name:36s}: D from {Ds.min():.4f} to {Ds.max():.4f} over 20000 orientations")
    if p[0] < 0:
        D_bh = Ds
rep("  Exact range (Schur-Horn: the diagonal of a symmetric matrix can be anything majorised by its eigenvalues):")
rep("    min D = 1 (all three diagonal entries equal the mean),  max D = 2 (aligned with a lattice axis).")
rep("  -> On a cubic lattice the bounce sets in at a compression rate that differs by a factor 2, and at a curvature")
rep("     (~ rate^2) that differs by a factor 4, depending on how the black hole happens to be oriented to the lattice.")
rep("     Isotropic collapse is unaffected; the black-hole interior is not.  A cubic cap is direction-dependent. [computed]")

# ==========================================================================================================================
rep.section("P2  GR's flow energy from randomly oriented links (exact)")
k = sp.symbols("k11 k12 k13 k22 k23 k33", real=True)
Km = sp.Matrix([[k[0], k[1], k[2]], [k[1], k[3], k[4]], [k[2], k[4], k[5]]])
d = sp.eye(3)
# isotropic average <n_i n_j n_k n_l> = (d_ij d_kl + d_ik d_jl + d_il d_jk)/15
A = sum(Km[i, j] * Km[kk, l] * (d[i, j] * d[kk, l] + d[i, kk] * d[j, l] + d[i, l] * d[j, kk]) / 15
        for i in range(3) for j in range(3) for kk in range(3) for l in range(3))
Ktr = Km.trace()
S = sum(Km[i, j] ** 2 for i in range(3) for j in range(3))
rep("<(n.K.n)^2> over directions  -  (K^2 + 2 K_ij K^ij)/15 =", sp.simplify(A - (Ktr**2 + 2 * S) / 15))
rep("GR flow energy  K_ij K^ij - K^2  -  [ (15/2) <(n.K.n)^2> - (3/2) K^2 ] =",
    sp.simplify(S - Ktr**2 - (sp.Rational(15, 2) * A - sp.Rational(3, 2) * Ktr**2)))
# numerical check of the angular average
nv = rng.normal(size=(400000, 3)); nv /= np.linalg.norm(nv, axis=1)[:, None]
Kt = rng.normal(size=(3, 3)); Kt = (Kt + Kt.T) / 2
mc = np.mean(np.einsum("ni,ij,nj->n", nv, Kt, nv) ** 2)
ex = (np.trace(Kt) ** 2 + 2 * np.sum(Kt**2)) / 15
rep(f"  Monte-Carlo check (4e5 random links): {mc:.5f} vs exact {ex:.5f}")
rep("  The link sum <(n.K.n)^2> is positive for every K: for pure volume change (K_ij = k delta_ij) it is +k^2, while GR's")
rep("  flow energy is -6 k^2.  So links alone have the wrong sign for the volume mode (DeWitt's indefinite metric): the")
rep("  substrate needs a separate VOLUME term with the opposite sign.  GR = (15/2) <links> - (3/2) (volume rate)^2.")
rep("  The bounce of E64 came from capping exactly that volume term (sin^2 of the volume rate).  The volume rate is a")
rep("  scalar, so a cap on it is direction-free by construction.  [exact]")

# ==========================================================================================================================
rep.section("P3  A random substrate: how direction-free is a cap on the links?")
rep("F_N(R) = (1/N) sum_links sin^2(lambda n.R K R^T.n), at the bounce scale (lambda * largest rate = pi/2), K = black-hole")
rep("Kasner.  Orientation spread = std/mean of F_N over 2000 orientations R.")
Kb = np.diag(KASNER_BH) * (math.pi / 2) / (2 / 3)
ROT_S = ROTS[:2000]


def spread(links):
    vals = np.array([np.mean(np.sin(np.einsum("ni,ij,nj->n", links, R @ Kb @ R.T, links)) ** 2) for R in ROT_S])
    return vals.std() / vals.mean()


cub3 = np.eye(3)
cub13 = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [1, -1, 0], [1, 0, 1], [1, 0, -1], [0, 1, 1], [0, 1, -1],
                  [1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1]], float)
cub13 /= np.linalg.norm(cub13, axis=1)[:, None]
sp_c3, sp_c13 = spread(cub3), spread(cub13)
rep(f"  cubic lattice, 3 axis links:                 spread = {sp_c3:.4f}")
rep(f"  cubic lattice, 13 directions (axes+diagonals): spread = {sp_c13:.4f}")
Ns = [3, 10, 30, 100, 300, 1000, 3000, 10000]
rand_sp = []
for N in Ns:
    vals = []
    for _ in range(6):
        L = rng.normal(size=(N, 3)); L /= np.linalg.norm(L, axis=1)[:, None]
        vals.append(spread(L))
    rand_sp.append(np.mean(vals))
    rep(f"  random links, N = {N:6d}: spread = {np.mean(vals):.5f}   (x sqrt(N) = {np.mean(vals)*math.sqrt(N):.3f})")
coef = np.mean([s * math.sqrt(n) for s, n in zip(rand_sp[2:], Ns[2:])])
rep(f"  -> spread = {coef:.3f} / sqrt(N) for random links: the cap becomes direction-free as links are averaged.")
a_sub = 2.27
links_per_cell = 15.5   # mean Delaunay neighbours of a 3D Poisson point (Voronoi faces per cell)
for name, rb in [("smallest hole (~2 l_P)", 2.0), ("1e23 kg", 2.245e-25 / 1.616e-35), ("1 Msun", 6.08e-23 / 1.616e-35)]:
    Neff = max(links_per_cell * (rb / a_sub) ** 3, 1.0)
    rep(f"  {name:22s}: bounce radius {rb:.3g} l_P -> ~{Neff:.3g} links -> direction dependence ~ {coef/math.sqrt(Neff):.2g}")
rep("  Astrophysical bounces are direction-free to ~1e-19; only Planck-size remnants would be measurably lopsided. [computed")
rep("  for the averaging; the substrate spacing a = 2.27 l_P is an assumption, P5]")

# ==========================================================================================================================
rep.section("P4  Uneven collapse with a cap on the volume rate only (Bianchi I)")
rep("Bianchi I: shear momentum is conserved and its energy scales as V^-2, exactly like stiff matter (w = 1, Misner 1968).")
rep("With the cap on the volume rate only:  H^2 = (8 pi G/3)(rho_m + rho_s)(1 - (rho_m + rho_s)/rho_c), rho_s ~ V^-2.")
rep("Units: G = 1, rho_c = 1; start with dust rho_m = 1e-3 and shear energy rho_s = 1e-3 (shear already comparable).")


def bianchi(capped, tau_end=60.0):
    def rhos(lnV):
        V = math.exp(lnV)
        return 1e-3 / V, 1e-3 / V**2

    def f(t, y):
        lnV, sgn = y
        rm, rs = rhos(lnV)
        tot = rm + rs
        h2 = 8 * math.pi / 3 * tot * ((1 - tot) if capped else 1.0)
        return [sgn * 3 * math.sqrt(max(h2, 0.0)), 0.0]

    def ev(t, y):
        rm, rs = rhos(y[0])
        return (rm + rs) - (1 - 1e-10) if capped else (rm + rs) - 1e8
    ev.terminal = True
    s1 = solve_ivp(f, [0, tau_end], [0.0, -1.0], events=ev, max_step=2e-3, rtol=1e-10)
    tb = s1.t[-1]
    if not capped:
        return s1.t - tb, s1.y[0]
    s2 = solve_ivp(f, [tb, 2 * tb], [s1.y[0][-1] + 1e-10, 1.0], max_step=2e-3, rtol=1e-10)
    return np.concatenate([s1.t, s2.t]) - tb, np.concatenate([s1.y[0], s2.y[0]])


tb_c, lv_c = bianchi(True)
tb_g, lv_g = bianchi(False)
rs_c = 1e-3 / np.exp(lv_c) ** 2
rep(f"  capped: volume bounces at V_min = {np.exp(lv_c).min():.4e}; shear energy peaks at {rs_c.max():.4f} rho_c (finite)")
rep(f"  GR:     volume -> 0, shear energy -> {1e-3/np.exp(lv_g[-1])**2:.3g} rho_c and still growing (singular)")
rep("  -> A direction-free cap on the volume rate alone bounces uneven (black-hole-interior-like) collapse too, and the")
rep("     shear stays below rho_c.  [exact within this effective model; full LQC Bianchi I agrees qualitatively:")
rep("     Ashtekar & Wilson-Ewing 2009 find bounded expansion and shear]")

# ==========================================================================================================================
rep.section("P5  The spacing the bounce needs vs the spacings allowed elsewhere")
lam_b = math.sqrt(4 * math.sqrt(3) * math.pi * GAMMA_BI)
rep(f"  Bounce (LQC area gap, gamma = {GAMMA_BI}): lambda = sqrt(4 sqrt(3) pi gamma) l_P = {lam_b:.2f} l_P  (rho_c = 0.41 rho_P)")
rep("  Jacobson's G with ~100 field species on a random substrate (E59): a = 3.2 l_P")
rep("  Crab PeV photons, worst case (E59): Poisson CFL a < 6.3 l_P; stealthy evenly spread a < 43 l_P")
rep("  -> The spacing that makes black holes bounce (2.3 l_P) is the same order as the one that gives Newton's G (3.2 l_P),")
rep("     and both are inside the photon-transparency limits.  Consistent; the near-equality is a coincidence until derived.")
rep("     [computed comparison; identifying lambda with the substrate spacing is a guess]")

# ==========================================================================================================================
fig, ax = plt.subplots(2, 2, figsize=(12, 10.5))
fig.subplots_adjust(hspace=0.33, wspace=0.38)
a1 = ax[0, 0]
a1.hist(D_bh, bins=60, color=S1, alpha=0.85)
a1.axvline(1, color=MUTED, ls="--", lw=1); a1.axvline(2, color=MUTED, ls="--", lw=1)
a1.text(1.02, a1.get_ylim()[1] * 0.9, "all axes equal", fontsize=8, color=INK_2)
a1.text(1.98, a1.get_ylim()[1] * 0.9, "aligned with\na lattice axis", fontsize=8, color=INK_2, ha="right")
a1.set_xlabel("largest axis compression rate / mean rate")
a1.set_ylabel("number of orientations (of 20000)")
a1.set_title("Cubic lattice: when the cap bites depends on the\nblack hole's orientation (factor 2 in rate, 4 in curvature)")

a2 = ax[0, 1]
a2.loglog(Ns, rand_sp, "o-", color=S1, label="random link directions")
a2.loglog(Ns, coef / np.sqrt(Ns), color=MUTED, ls="--", lw=1, label=f"{coef:.2f} / √N")
a2.loglog([3], [sp_c3], "s", color=S2, label="cubic lattice, 3 axes")
a2.loglog([13], [sp_c13], "D", color=S3, label="cubic lattice, 13 directions")
a2.set_xlabel("number of links averaged, N"); a2.set_ylabel("direction dependence of the capped term (std/mean)")
a2.legend(fontsize=8, loc="lower left")
a2.text(25, 0.2, "a crystal has the same orientation in every\ncell, so its lopsidedness never averages out", fontsize=8, color=INK_2)
a2.set_title("Random substrate: the cap becomes direction-free\nas 1/√N; a crystal stays lopsided")

a3 = ax[1, 0]
a3.plot(tb_c, np.exp(lv_c), color=S1, label="volume, cap on volume rate")
m = tb_g > -60
a3.plot(tb_g[m], np.exp(lv_g[m]), color=INK_2, ls="--", lw=1.4, label="volume, GR (crushes to zero)")
a3.set_yscale("log"); a3.set_xlim(-3, 3)
a3.set_xlabel("time [1/√(Gρ_c)]  (0 = bounce)"); a3.set_ylabel("volume (start = 1)")
a3b = a3.twinx(); a3b.grid(False)
a3b.plot(tb_c, rs_c, color=S2, label="shear energy / ρ_c (capped)")
a3b.set_ylabel("shear energy / ρ_c"); a3b.set_ylim(0, 1.2)
h1, l1 = a3.get_legend_handles_labels(); h2, l2 = a3b.get_legend_handles_labels()
a3.legend(h1 + h2, l1 + l2, fontsize=8, loc="upper right")
a3.set_title("Uneven (black-hole-like) collapse with a direction-free\ncap on the volume rate: bounces, shear stays finite")

a4 = ax[1, 1]
names = ["bounce\n(area gap)", "Newton's G\n(Jacobson, E59)", "Crab limit\nPoisson CFL", "Crab limit\nevenly spread"]
vals = [lam_b, 3.2, 6.3, 43]
cols = [S1, S1, S2, S2]
a4.bar(range(4), vals, color=cols, alpha=0.85)
for i, vv in enumerate(vals):
    a4.text(i, vv * 1.15, f"{vv:.1f} ℓP", ha="center", fontsize=9)
a4.set_yscale("log"); a4.set_ylim(1, 150)
a4.set_xticks(range(4)); a4.set_xticklabels(names, fontsize=8)
a4.set_ylabel("substrate spacing [Planck lengths]")
a4.text(1.5, 100, "orange: upper limits (worst case)", ha="center", fontsize=8, color=INK_2)
a4.set_title("Spacing needed for the bounce and for G sits\ninside the photon-transparency limits")
save_fig(fig, NAME, "overview")
plt.close(fig)

rep(f"\n[runtime] {time.time() - T0:.1f} s")
rep.save()
