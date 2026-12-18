"""
r85 - Why does everything share one speed of light?  (standalone note: research/E80_one_light_cone.md; agenda Q8)

THEORY_CURRENT.md, open problem 1: gravitational waves (E60, xi = 1), trapped-wave matter (E61: E = mc^2) and every particle
species must share ONE light cone.  Measured limits on speed differences are 1e-15 (gravity vs light) to 1e-23 (protons vs
light).  Two kinds of substrate are compared:

  P1  A substrate WITH a rest frame (a spatial medium ticking in absolute time; E55's 'Galilean' medium; any spatial lattice or
      spatial random graph, E57).  Without a symmetry, do speeds converge on their own (r52's one-loop flow)?  How much
      tuning is needed?
  P2  The best-known rescue: scale separation (Pospelov & Shang 2010): matter is Lorentz invariant, and only gravity feels
      the substrate, so the leak into matter is Delta c ~ Lambda^2 / (pi^2 M_Pl^2).  How low must the substrate scale be,
      and is this compatible with 'matter = trapped waves of the same substrate' (E61)?
  P3  A substrate WITHOUT a rest frame: points scattered at random in SPACETIME (a causal set; Bombelli, Henson & Sorkin
      2009).  Is its statistics the same in every moving frame, unlike a lattice?  Then all signals share the cone of the
      causal order by construction.

Units c = 1.  Runs in about 30 s; needs numpy, scipy, matplotlib.
"""
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import cKDTree
from scipy.stats import chisquare

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
import r52_gauge_speed_flow as r52  # noqa: E402

NAME = "r85_one_light_cone"
rep = Report(NAME)
T0 = time.time()
M_PL_GEV = 1.22e19

rep.section("P0. Measured limits on speed differences between species (all relative to light)")
BOUNDS = [
    ("protons vs light (vacuum Cherenkov, 1e20 eV cosmic rays)", 1e-23, "Coleman & Glashow 1999"),
    ("matter vs light, any preferred frame (atomic spectroscopy)", 6e-22, "Coleman & Glashow 1999, quoting Lamoreaux et al."),
    ("gravitational waves vs light (GW170817 + GRB 170817A)", 1e-15, "LIGO/Virgo/Fermi 2017"),
]
for name, b, ref in BOUNDS:
    rep(f"    {name:62s} |delta c / c| < {b:.0e}   [{ref}]")

# --------------------------------------------------------------------------------------------------------------------------
rep.section("P1. Substrate with a rest frame, no symmetry: do two species' speeds converge by themselves?")
rep("    r52's exact one-loop flow (a fermion of speed v and a gauge field of speed c_g, ratio x = c_g/v), from the substrate scale")
rep("    down 65 e-folds (Planck -> 1 eV).  Leftover fraction R = (x_final - 1)/(x_0 - 1) for a small starting mismatch:")
rows = []
for a0 in (1 / 137.036, 0.1, 1.0):
    for x0 in (1 + 1e-3, 2.0):
        sol = r52.evolve(x0, a0, 1, 65.0)
        xf = math.exp(sol.y[0, -1])
        af = math.exp(sol.y[1, -1])
        R = (xf - 1) / (x0 - 1)
        rows.append((a0, x0, xf, af, R))
        rep(f"    alpha_0 = {a0:7.4f}  x_0 = {x0:6.3f}  ->  x_final = {xf:.6f}  (alpha_final = {af:.4f}),  leftover fraction R = {R:.3f}")
R_qed = [r for r in rows if abs(r[0] - 1 / 137.036) < 1e-6 and r[1] < 1.01][0][4]
rep(f"    With QED-size coupling {R_qed * 100:.0f} % of any mismatch survives.  To meet the proton bound the substrate must start")
rep(f"    with |x_0 - 1| < {1e-23 / R_qed:.1e}: a tuning of about 1 part in 10^{-math.log10(1e-23 / R_qed):.0f}.  Strong coupling flows")
rep("    the coupling itself to small values (infrared freedom), so it does not help for long (E49).")
rep("    RESULT: a substrate with a rest frame and no protecting symmetry needs its species speeds tuned equal to ~1e-23.")

# --------------------------------------------------------------------------------------------------------------------------
rep.section("P2. Rescue by scale separation: only gravity sees the substrate (Pospelov & Shang 2010)")
rep("    Leak into the matter sector: Delta c ~ Lambda^2 / (pi^2 M_Pl^2), with Lambda the substrate (Horava) scale.")
lam_max = {}
for name, b, _ in BOUNDS:
    L = math.pi * math.sqrt(b) * M_PL_GEV
    lam_max[name] = L
    rep(f"    {name:62s} -> Lambda < {L:.1e} GeV  (length > {1.97e-16 / L:.1e} m)")
rep("    So the substrate's own graininess would sit at <= 1e8 GeV, far below the Planck scale.")
rep("    Gravity-sector checks: GW dispersion appears only at Lambda (LIGO frequencies are ~1e-13 eV, no constraint); matter")
rep("    dispersion is then suppressed by k^2/M_Pl^2, below the LHAASO limit E_QG,2 > 6e-8 E_P (E57).  Consistent.")
rep("    BUT the rescue needs matter that is Lorentz invariant on its own, i.e. matter NOT made of the substrate's waves.")
rep("    E61/E70 make matter out of trapped substrate waves; then matter sees the substrate directly and the (Lambda/M_Pl)^2")
rep("    protection is lost.  RESULT: scale separation and 'matter = substrate waves' are incompatible.")

# --------------------------------------------------------------------------------------------------------------------------
rep.section("P3. A substrate without a rest frame: random points in spacetime (1+1 D) versus a lattice in space and time")
rng = np.random.default_rng(7)
DENS = 10.0
BOX = 70.0              # half-size of the region in t and x
CORE = 25.0             # base points are taken from |t|, |x| < CORE
TAU1, TAU2 = 1.0, 1.25  # proper-time window of the pairs
ETA_MAX = 2.5


def pair_rapidities(pts):
    tree = cKDTree(pts)
    base = np.where((np.abs(pts[:, 0]) < CORE) & (np.abs(pts[:, 1]) < CORE))[0]
    rmax = TAU2 * math.sqrt(math.cosh(2 * ETA_MAX)) + 1e-9   # Euclidean reach of the hyperbola
    etas = []
    for i in base:
        nb = tree.query_ball_point(pts[i], rmax)
        d = pts[nb] - pts[i]
        dt, dx = d[:, 0], d[:, 1]
        tau2 = dt ** 2 - dx ** 2
        sel = (dt > 0) & (tau2 >= TAU1 ** 2) & (tau2 < TAU2 ** 2)
        e = np.arctanh(dx[sel] / dt[sel])
        etas.append(e[np.abs(e) < ETA_MAX])
    return np.concatenate(etas), len(base)


n_pts = rng.poisson(DENS * (2 * BOX) ** 2)
spr = rng.uniform(-BOX, BOX, size=(n_pts, 2))
a = 1 / math.sqrt(DENS)
g = np.arange(-BOX, BOX, a)
TT, XX = np.meshgrid(g, g, indexing="ij")
lat = np.column_stack([TT.ravel(), XX.ravel()]) + 1e-7
eta_s, nb_s = pair_rapidities(spr)
eta_l, nb_l = pair_rapidities(lat)
bins = np.linspace(-ETA_MAX, ETA_MAX, 26)
hs, _ = np.histogram(eta_s, bins)
hl, _ = np.histogram(eta_l, bins)
exp_s = np.full_like(hs, hs.sum() / len(hs), dtype=float)
exp_l = np.full_like(hl, hl.sum() / len(hl), dtype=float)
cs = chisquare(hs, exp_s)
cl = chisquare(hl, exp_l)
pred = DENS * (TAU2 ** 2 - TAU1 ** 2) / 2 * (2 * ETA_MAX)
rep(f"    Spacetime sprinkle: {n_pts} points, density {DENS:g}; base points {nb_s}; pairs with proper time {TAU1}-{TAU2}: {len(eta_s)}")
rep(f"      pairs per base point {len(eta_s) / nb_s:.2f} (exact Lorentz-invariant expectation rho * area = {pred:.2f})")
rep(f"      rapidity histogram flat?  chi^2 = {cs.statistic:.1f} for {len(hs) - 1} dof, p = {cs.pvalue:.2f}")
rep(f"    Space-time lattice (same density): pairs {len(eta_l)};  chi^2 = {cl.statistic:.3g} for {len(hl) - 1} dof, p = {cl.pvalue:.1e}")
rep("    A boost by rapidity b shifts every pair's rapidity by b.  A flat histogram is unchanged by that shift (no frame can be")
rep("    singled out); the lattice's spikes move, so its rest frame is visible.")
rep("    In a causal set the cone is the causal ORDER itself, which every field living on it uses to propagate: one light")
rep("    cone for all species by construction, with no tuning.  The mean wave operator is exactly Lorentz invariant (E25, r19).")
rep("    Known costs (not computed here): the wave operator must be non-local over a scale l_k >> l_P (Sorkin 2007), and")
rep("    particles 'swerve' (Lorentz-invariant momentum diffusion; Dowker, Henson & Sorkin 2004), bounded by observations.")
rep("    The E57 Crab-photon scattering kill was for a SPATIAL random substrate; the spacetime version is not yet tested.")

# --------------------------------------------------------------------------------------------------------------------------
rep.section("P4. What this means for the 'medium' picture")
rep("    E55 P2 said a medium whose flow tilts cones must have a rest frame.  E60 showed the flow is GR's shift, a constraint")
rep("    field and a choice of description, not a physical stream.  So the substrate does NOT need a rest frame, and P1-P2 show")
rep("    a rest frame is very costly.  The cheapest consistent version: a substrate with no rest frame (spacetime-random), with")
rep("    the 'flow' and 'clock rate' as the medium description of its geometry.")

# --------------------------------------------------------------------------------------------------------------------------
style(plt)
fig, ax = plt.subplots(1, 2, figsize=(12, 4.3))
Ls = np.logspace(4, 19, 300)
ax[0].loglog(Ls, Ls ** 2 / (math.pi ** 2 * M_PL_GEV ** 2), color=S1, label="leak into matter, Lambda^2/(pi^2 M_Pl^2)")
for (name, b, _), col, lab in zip(BOUNDS, [S2, S3, INK_2], ["protons vs light 1e-23", "atomic 6e-22", "GW vs light 1e-15"]):
    ax[0].axhline(b, color=col, ls="--", lw=1.2, label=lab)
ax[0].axhline(R_qed, color=MUTED, ls=":", lw=1.2, label=f"no scale separation: {R_qed:.2f} of O(1) survives")
ax[0].set(xlabel="substrate scale Lambda (GeV)", ylabel="speed difference |delta c / c|", ylim=(1e-30, 3),
          title="Rest-frame substrate: tuning or scale separation")
ax[0].legend(fontsize=7, loc="upper left")
cent = 0.5 * (bins[1:] + bins[:-1])
ax[1].step(cent, hs / hs.mean(), where="mid", color=S1, label=f"random points in spacetime (p = {cs.pvalue:.2f})")
ax[1].step(cent, hl / hl.mean(), where="mid", color=S2, label="lattice in space and time")
ax[1].axhline(1, color=MUTED, lw=0.8, ls="--")
ax[1].set(xlabel="rapidity of pairs at fixed proper time", ylabel="pairs per bin / mean",
          title="Does the substrate pick out a frame?")
ax[1].legend(fontsize=8)
save_fig(fig, NAME, "overview")
rep(f"\nRuntime {time.time() - T0:.1f} s")
rep.save()
