"""
r61 - The law for where the substrate vanishes, and whether ANY density-and-flow medium can carry gravitational waves
      (standalone note: research/E56_vanishing_law_and_gravitational_waves.md; agenda Q1, part 2)

r60 (E55): a conserved fluid cannot make the gravity of a mass, but a Galilean fluid whose substance vanishes at a rate Gamma
reproduces Schwarzschild exactly (a one-parameter family, constant kappa > 0).  Shivam chose (2026-12-13) to look for the LAW
that fixes Gamma.

  P1  Simple local candidate laws, tested on the exact family: Gamma = rho div v,  rho N K (normal observers' volume shrink),
      rho K,  rho div v / c_s,  rho div v * c_s.  Does any hold exactly for some kappa?  Can a static, spherical mass select a law?
  P2  Beyond one still mass: can the acoustic metric of a medium described by density + velocity (any equation of state, any
      Gamma law, vorticity allowed) carry the two gravitational-wave polarisations seen by LIGO/Virgo?  Linearised Riemann tensor.
  P3  A medium with one preferred direction (a uniaxial texture, like superfluid helium-3 A; Volovik): which polarisations?
  P4  An elastic solid whose metric is built from its displacement field u_i (strain u_ij): which polarisations?
  P5  The measurements these must meet.

Units c = 1.  Runs in a few seconds; needs sympy, numpy, matplotlib.
"""
import importlib.util
import contextlib
import io
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r61_vanishing_law_and_gravitational_waves"
rep = Report(NAME)
T0 = time.time()

# --------------------------------------------------------------------------------------------------------------------------
rep.section("P1. Candidate local laws for the loss rate Gamma, on r60's exact family (ratio Gamma_required / candidate)")
spec = importlib.util.spec_from_file_location("r60", os.path.join(HERE, "r60_can_a_fluid_make_gravity.py"))
r60 = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(r60)          # re-runs r60 quietly (also regenerates its own outputs identically)
rep("    N = lapse = sqrt(Om) c_s;  N K = (1/Om^1.5) div(Om^1.5 v) is the rate at which a small volume carried by observers at")
rep("    rest in the slices shrinks.  A law is 'exact' if the ratio is 1 at every radius (2.2 M < R < 1e5 M).")
rep("    kappa     div v              N K               K                 div v / c_s        div v * c_s")
KAP = [1e-3, 1e-2, 0.1, 1.0, 10.0, 100.0]
spread = {}
for k in KAP:
    d = r60.family(k, R0=1e6)
    r, rho, v, cs = d["r"], d["rho"], d["v"], d["cs"]
    Om = d["R"] ** 2 / r ** 2
    G = np.gradient(r ** 2 * rho * v, r) / r ** 2 / rho
    divv = np.gradient(r ** 2 * v, r) / r ** 2
    NK = np.gradient(r ** 2 * Om ** 1.5 * v, r) / r ** 2 / Om ** 1.5
    N = np.sqrt(Om) * cs
    sel = (d["R"] < 1e5) & (d["R"] > 2.2)
    row = []
    for name, cand in [("divv", divv), ("NK", NK), ("K", NK / N), ("divv/cs", divv / cs), ("divv*cs", divv * cs)]:
        rat = (G / cand)[sel]
        row.append(f"{rat.min():.3f}-{rat.max():.3f}")
        spread.setdefault(name, []).append(rat.max() - rat.min())
    rep(f"    {k:7.3f}   " + "   ".join(f"{x:15s}" for x in row))
rep("    No candidate is exact for any kappa (every row spans more than 1 %).  The best, Gamma = rho div v, is exact only in weak")
rep("    fields.  More important: Bernoulli makes  Gamma/rho = div v - v.grad(v^2/2)/c_s^2  an IDENTITY on every member, and")
rep("    every kappa > 0 is an exact Schwarzschild.  So a static, spherical mass cannot tell vanishing laws apart: any law that")
rep("    picks a kappa passes.  The law can only be tested where the geometry is NOT spherical: moving masses and waves (P2-P4).")

# --------------------------------------------------------------------------------------------------------------------------
rep.section("P2. Gravitational waves from a density-and-flow medium: linearised curvature")
t, x, y, z = sp.symbols("t x y z", real=True)
Xs = [t, x, y, z]
w, gam = sp.Function("omega")(t, x, y, z), sp.Function("gamma")(t, x, y, z)       # Om = 1 + omega, c_s = 1 + gamma
vx, vy, vz = [sp.Function(n)(t, x, y, z) for n in ("v_x", "v_y", "v_z")]


def lin_riemann(h):
    """Linearised Riemann R_abcd = 1/2 (h_ad,bc + h_bc,ad - h_ac,bd - h_bd,ac) on a flat background."""
    def Rm(a, b, c_, d):
        D = sp.diff
        return sp.Rational(1, 2) * (D(h[a, d], Xs[b], Xs[c_]) + D(h[b, c_], Xs[a], Xs[d]) - D(h[a, c_], Xs[b], Xs[d]) - D(h[b, d], Xs[a], Xs[c_]))
    return Rm


h_ac = sp.zeros(4)
h_ac[0, 0] = -(w + 2 * gam)                       # -(Om c_s^2 - v^2) to first order
for i, vi in zip(range(1, 4), (vx, vy, vz)):
    h_ac[0, i] = h_ac[i, 0] = -vi
    h_ac[i, i] = w
Rac = lin_riemann(h_ac)
rep("    Acoustic metric to first order: h_00 = -(omega + 2 gamma), h_0i = -v_i, h_ij = omega delta_ij, all general functions of")
rep("    (t, x, y, z): any equation of state, any vorticity, any loss law Gamma.  For a wave along z the two GR polarisations are")
rep("    read from the tidal (electric) curvature E_ij = R_0i0j:  plus = (E_xx - E_yy)/2,  cross = E_xy.  General case below:")
plus = sp.simplify((Rac(0, 1, 0, 1) - Rac(0, 2, 0, 2)) / 2)
cross = sp.simplify(Rac(0, 1, 0, 2))
rep("      plus  =", plus)
rep("      cross =", cross)
# restrict to a plane wave along z: every field depends on (t, z) only
f = lambda F: F.func(t, x, y, z)  # noqa: E731
sub_tz = {}
for F_ in (w, gam, vx, vy, vz):
    G_ = sp.Function(str(F_.func) + "_w")(t, z)
    sub_tz[F_] = G_
plus_w = sp.simplify(plus.subs(sub_tz).doit())
cross_w = sp.simplify(cross.subs(sub_tz).doit())
rep("    For a wave travelling along z (fields depend on t and z only):  plus =", plus_w, ",  cross =", cross_w)
rep("    So the medium's curvature has NO tensor polarisation, for any wave direction (the ansatz is rotation-covariant).")
rep("    What it can carry: breathing (scalar) E_xx + E_yy, and E_xz, E_yz (vector) components.  Check them on the same wave:")
br = sp.simplify(((Rac(0, 1, 0, 1) + Rac(0, 2, 0, 2)) / 2).subs(sub_tz).doit())
vec = sp.simplify(Rac(0, 1, 0, 3).subs(sub_tz).doit())
rep("      breathing =", br, ";  vector E_xz =", vec)
h_gw = sp.zeros(4)
A = sp.Function("A")(t - z)
h_gw[1, 1], h_gw[2, 2] = A, -A
Rg = lin_riemann(h_gw)
rep("    Control: a GR wave h_xx = -h_yy = A(t - z) gives plus =", sp.simplify((Rg(0, 1, 0, 1) - Rg(0, 2, 0, 2)) / 2),
    "(nonzero), so the test can see a real wave.")
rep("    General reason (computed above, and standard scalar-vector-tensor bookkeeping): the transverse-traceless part of h_ij is")
rep("    unchanged by any coordinate change, and omega delta_ij has none.  No vanishing law Gamma can add it.")

# --------------------------------------------------------------------------------------------------------------------------
rep.section("P3. A medium with one preferred direction l (uniaxial texture, helium-3 A-like): g_ij = c_par^2 l l + c_perp^2 (1 - l l)")


def tt_rank(pert_list, k):
    k = k / np.linalg.norm(k)
    P = np.eye(3) - np.outer(k, k)
    vecs = []
    for h in pert_list:
        htt = P @ h @ P - 0.5 * P * np.trace(P @ h)
        vecs.append(htt.ravel())
    M_ = np.array(vecs)
    sv = np.linalg.svd(M_, compute_uv=False)
    return int(np.sum(sv > 1e-9 * max(1.0, sv.max()))), sv


lz = np.array([0.0, 0, 1])
pert_uni = [np.outer(lz, lz), np.eye(3),
            np.outer(lz, [1, 0, 0]) + np.outer([1, 0, 0], lz), np.outer(lz, [0, 1, 0]) + np.outer([0, 1, 0], lz)]
rep("    Perturbations: the two speeds (l l and identity) and a tilt of l (l dl + dl l, dl perpendicular to l).")
rep("    angle between wave and l     polarisations available    strengths (singular values)")
angles = np.linspace(0, 90, 91)
uni_strength = []
for ang in angles:
    kk = np.array([math.sin(math.radians(ang)), 0, math.cos(math.radians(ang))])
    rk, sv = tt_rank(pert_uni, kk)
    uni_strength.append(sorted(sv)[-2:])
    if ang in (0, 15, 45, 90):
        rep(f"    {ang:5.0f} deg                       {rk}                          {', '.join(f'{s:.3f}' for s in sorted(sv)[-2:])}")
rep("    Two polarisations except along l, where there are none; both vanish along l and grow with the angle to it.")
rep("    A uniaxial substrate would show direction-dependent gravitational waves; a single texture direction is excluded by")
rep("    waves arriving from many sky directions with tensor polarisation (P5) [the size of the bound is not computed here].")

# --------------------------------------------------------------------------------------------------------------------------
rep.section("P4. An elastic solid whose metric comes from its displacement: h_ij = 2 u_ij = d_i u_j + d_j u_i")
rng = np.random.default_rng(1)
worst = 0.0
for _ in range(2000):
    kk = rng.normal(size=3)
    a_ = rng.normal(size=3)
    h = np.outer(kk, a_) + np.outer(a_, kk)            # plane wave: d_i u_j -> k_i a_j
    rk, sv = tt_rank([h], kk)
    worst = max(worst, sv.max())
rep(f"    2000 random plane waves (any direction, longitudinal or shear): largest TT component = {worst:.1e} (zero to rounding).")
rep("    Shear waves of a solid are transverse but not transverse-TRACELESS-in-the-metric sense: strain from a displacement is")
rep("    'compatible' (Saint-Venant), its curvature has scalar or vector-type tides at most, never the + and x polarisations.")
rep("    Curvature of a crystal needs INCOMPATIBLE strain, i.e. a density of defects (Kroener 1981; Kleinert's world crystal, E20).")

# --------------------------------------------------------------------------------------------------------------------------
rep.section("P5. What has been measured")
rep("    LIGO-Virgo polarisation tests, ln Bayes factor for pure tensor over pure scalar / pure vector:")
rep("      GW170814: 3.00 / 2.30 (original);  GW170817: 23.09 / 20.81 (original), 44.5 / 21.1 (reanalysis with host location)")
rep("      [Takeda et al., PRD 103, 064037 (2021), quoting LIGO-Virgo].  ln B = 23 means odds of about 10^10 to 1.")
rep("    Hulse-Taylor pulsar: orbital decay / GR quadrupole (tensor) prediction = 0.998 +- 0.002 (Weisberg & Huang 2016).")
rep("    GW170817: wave speed = light speed to 1e-15.")
rep("    VERDICT: a substrate described only by density and velocity (P2), or by one direction field (P3), or by elastic")
rep("    displacements (P4) cannot produce the observed waves.  No vanishing law fixes this.  The substrate needs an independent")
rep("    symmetric-tensor degree of freedom with two transverse polarisations moving at c.")

# --------------------------------------------------------------------------------------------------------------------------
style(plt)
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
names = ["divv", "NK", "K"]
labels = ["div v (other two candidates in the results file)", "N K", "K"]
cols = [S1, S2, S3]
for nm, lb, cl in zip(names, labels, cols):
    ax[0].semilogx(KAP, np.array(spread[nm]) + 1e-6, "o-", color=cl, label=lb, ms=4)
ax[0].set_yscale("log")
ax[0].set(xlabel="family constant kappa", ylabel="max - min of (required loss rate / candidate)",
          title="Candidate loss laws on the exact family")
ax[0].legend(fontsize=8)
us = np.array(uni_strength)
ax[1].plot(angles, us[:, 1], color=S1, label="stronger polarisation")
ax[1].plot(angles, us[:, 0], color=S2, label="weaker polarisation")
ax[1].axhline(0, color=MUTED, lw=0.8, ls="--")
ax[1].set(xlabel="angle between wave direction and texture axis l (deg)", ylabel="coupling to tensor polarisations",
          title="Uniaxial medium: tensor-wave coupling by direction")
ax[1].legend(fontsize=8)
save_fig(fig, NAME, "overview")
rep(f"\nRuntime {time.time() - T0:.1f} s")
rep.save()
