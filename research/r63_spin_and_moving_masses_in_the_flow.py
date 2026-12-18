"""
r63 - Two masses and spin in the substrate flow  (standalone note: research/E58_spin_and_moving_masses_in_the_flow.md)

Agenda question Q3 (research/RESEARCH_AGENDA_v1.md).  Shivam's framing (2026-12-13): "the dynamics of gravity are the dynamics of the
fluid ... gravity is the outcome of those interactions ... space itself is like a fluid."

Prior steps: E53 (r58) river r v^2 = 2Gm is exact outside one still mass; rivers do not add; retarded pull ruled out.
E54 (r59) adds the wave-speed (clock-rate, lapse) field.  E55 (r60) the medium must be Galilean and must vanish (sink).
E56 (r61) a density+velocity medium has no tensor (+,x) gravitational-wave polarisations.

Here everything that moves feels the flow metric  ds^2 = -alpha^2 c^2 dt^2 + |dx - s dt|^2   (flat space, flow s, clock rate alpha).

  P1  ONE SPINNING MASS. Inflow + swirl s_phi = (2GJ/c^2 r^2) sin(theta)  (PG form of Lense-Thirring; Baines, Berry, Simpson & Visser
      2021).  Exact Ricci check: vacuum to first order in J?  What is left at order J^2?
  P2  GYROSCOPES. Integrate geodesic + parallel transport of a spin in that flow (polar orbit), compare the geodetic and
      frame-dragging rates with the analytic GR values, then with Gravity Probe B.  Three swirl models: none / GR / no-slip drag.
  P3  ONE MOVING MASS. What does GR demand of the medium when the mass moves at W through it?  Lorentz-boost the river, put it on
      the medium's own flat time slices (exact symbolic, first order in W), read off the flow and the clock rate.
  P4  THE "UNDRAGGED" MEDIUM (mass slides through the medium, its river simply translated, clocks unchanged).  Exact force law,
      size against Newton for the Moon and the Earth in every possible medium rest frame, orbit simulation.  Kill or keep.
  P5  DO THE DRAGS OF MOVING PIECES ADD UP TO FRAME DRAGGING?  Superpose the P3 drag flow over a spinning ball.
  P6  CAN A BERNOULLI MEDIUM PRODUCE THE P3 CLOCK DIPOLE?  (conditional algebraic test)

Units G = c = 1 unless stated.  Runs in about 3-4 minutes on 4 CPU cores; needs sympy, numpy, scipy, matplotlib.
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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import G0, INK_2, MUTED, S1, S2, S3, Report, c, save_fig, style  # noqa: E402

NAME = "r63_spin_and_moving_masses_in_the_flow"
C0 = float(c)
rep = Report(NAME)
T0 = time.time()
YEAR = 365.25 * 86400.0
MAS = math.pi / (180 * 3600 * 1000)

# Measurements (looked up 2026-12-13)
GPB_GEO, GPB_GEO_S, GPB_GEO_GR = 6601.8, 18.3, 6606.1      # mas/yr, Everitt et al. 2011 PRL 106, 221101
GPB_FD, GPB_FD_S, GPB_FD_GR = 37.2, 7.2, 39.2              # mas/yr, same paper
LAGEOS_FD_REL_S = 0.10   # conservative 10 % (Ciufolini & Pavlis 2004); LARES+LAGEOS 2019 claims ~2 % (Ciufolini et al. 2019, EPJC 79, 872; disputed by Iorio)
GM_E, R_E, I_E, OM_E = 3.986004418e14, 6.371e6, 8.034e37, 7.2921150e-5   # m^3/s^2, m, kg m^2, rad/s
M_E = GM_E / G0
J_E = I_E * OM_E
GM_S, AU, R_MOON = 1.32712440018e20, 1.495978707e11, 3.844e8
V_EARTH = 29.78e3

# =============================================================================================================================
rep.section("P1  One spinning mass: inflow + swirl.  Is it vacuum?  (exact sympy, spherical coordinates)")
t, r, th, ph, M, a = sp.symbols("t r theta phi M a", positive=True)
XS = [t, r, th, ph]


def ricci(g, X):
    gi = sp.simplify(g.inv())
    n = 4
    Gam = [[[sp.simplify(sum(gi[i, l] * (sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k], X[l]))
                             for l in range(n)) / 2) for k in range(n)] for j in range(n)] for i in range(n)]
    R = sp.zeros(4)
    for j in range(n):
        for k in range(n):
            R[j, k] = sp.simplify(sum(sp.diff(Gam[i][j][k], X[i]) for i in range(n))
                                  - sum(sp.diff(Gam[i][j][i], X[k]) for i in range(n))
                                  + sum(Gam[i][i][l] * Gam[l][j][k] - Gam[i][k][l] * Gam[l][j][i] for i in range(n) for l in range(n)))
    return R


vin = -sp.sqrt(2 * M / r)          # inflow
om = 2 * M * a / r**3              # swirl angular velocity, J = M a
g = sp.zeros(4)
g[0, 0] = -1 + vin**2 + r**2 * sp.sin(th)**2 * om**2
g[0, 1] = g[1, 0] = -vin
g[1, 1] = 1
g[2, 2] = r**2
g[3, 3] = r**2 * sp.sin(th)**2
g[0, 3] = g[3, 0] = -r**2 * sp.sin(th)**2 * om
rep("metric: ds^2 = -dt^2 + (dr + sqrt(2M/r) dt)^2 + r^2 dtheta^2 + r^2 sin^2(theta) (dphi - (2J/r^3) dt)^2   (space exactly flat)")
Rs = ricci(g, XS)
lin_ok = all(sp.simplify(sp.series(Rs[i, j], a, 0, 2).removeO()) == 0 for i in range(4) for j in range(4))
rep(f"Ricci = 0 to first order in J (exact symbolic): {lin_ok}")
rep("non-zero Ricci components (all start at order J^2 = M^2 a^2):")
for i in range(4):
    for j in range(i, 4):
        e = sp.simplify(Rs[i, j])
        if e != 0:
            rep(f"   R_{XS[i]}{XS[j]} = {e}")
rep("=> the swirling river is EXACT GR to first order in spin, for any M (horizon included).  At order J^2 the swirl's own")
rep("   shear acts like a source (R_rr = 18 M^2 a^2 sin^2/r^6): something beyond flow (strain of space or a changed clock) must")
rep("   cancel it.  Literature: Kerr has no slicing with flat space, with or without unit lapse, and not even a conformally flat")
rep("   one (Valiente Kroon 2004 PRL 92 041101; Garat & Price 2000 PRD 61 124011; summary in Visser & Liberati 2022, arXiv:2210.11057).")
rep("   So an exactly rotating black hole cannot be 'flat space + flow + clock field'; the medium needs a strain (tensor) part,")
rep("   the same conclusion E56 reached from gravitational-wave polarisations.")
# size of the J^2 residue for Earth relative to the J term
eps_E = (G0 * J_E / (C0**2 * R_E**2)) / math.sqrt(2 * GM_E / R_E) / C0 * C0   # swirl speed / inflow speed at surface
swirl_E = 2 * G0 * J_E / (C0**2 * R_E**2)
rep(f"Earth: swirl speed at the equator 2GJ/(c^2 R^2) = {swirl_E:.3e} m/s  (inflow sqrt(2GM/R) = {math.sqrt(2*GM_E/R_E):.0f} m/s);")
rep(f"       the order-J^2 terms are ~{(swirl_E/C0)**2:.1e} of c^2-scale -> irrelevant for every Solar-System test.")

# =============================================================================================================================
rep.section("P2  Gyroscopes in the swirling flow (geodesic + parallel transport, Cartesian, numerical)")
T, x, y, z = sp.symbols("t x y z", real=True)
Mq, Jq = sp.symbols("M J", real=True)
XC = [T, x, y, z]
Rc = sp.sqrt(x**2 + y**2 + z**2)
bq = sp.sqrt(2 * Mq / Rc)
wq = 2 * Jq / Rc**3
sflow = sp.Matrix([-bq * x / Rc - wq * y, -bq * y / Rc + wq * x, -bq * z / Rc])
gc = sp.zeros(4)
gc[0, 0] = -1 + (sflow.T * sflow)[0]
gic = sp.zeros(4)
gic[0, 0] = -1
for i in range(3):
    gc[0, i + 1] = gc[i + 1, 0] = -sflow[i]
    gc[i + 1, i + 1] = 1
    gic[0, i + 1] = gic[i + 1, 0] = -sflow[i]
    for j in range(3):
        gic[i + 1, j + 1] = (1 if i == j else 0) - sflow[i] * sflow[j]
dgl = [[[sp.diff(gc[p, q], XC[k + 1]) for k in range(3)] for q in range(4)] for p in range(4)]
f_dg = sp.lambdify((x, y, z, Mq, Jq), dgl, "numpy")
f_gi = sp.lambdify((x, y, z, Mq, Jq), gic.tolist(), "numpy")
f_s = sp.lambdify((x, y, z, Mq, Jq), list(sflow), "numpy")
f_g = sp.lambdify((x, y, z, Mq, Jq), gc.tolist(), "numpy")


def christoffel(px, py, pz, Mv, Jv):
    d = np.zeros((4, 4, 4))
    d[:, :, 1:] = np.array(f_dg(px, py, pz, Mv, Jv), dtype=float)
    low = 0.5 * (d + d.transpose(0, 2, 1) - np.einsum("bcd->dbc", d))
    return np.einsum("ad,dbc->abc", np.array(f_gi(px, py, pz, Mv, Jv), dtype=float), low)


def gyro(Mv, Jv, r0, norb, nper=40):
    """Polar circular orbit in the x-z plane, body spin along z, gyroscope spin starts along x (in the orbit plane).
    Returns secular rates of the in-plane angle (geodetic) and of the out-of-plane angle (frame dragging)."""
    Om = math.sqrt(Mv / r0**3)
    ut = 1 / math.sqrt(1 - 3 * Mv / r0)
    pos = np.array([r0, 0, 0.0])
    u = np.array([ut, 0, 0, ut * Om * r0])
    G = np.array(f_g(*pos, Mv, Jv), dtype=float)
    S = np.array([0, 1.0, 0, 0])
    S[0] = -(G[0, 1:] @ S[1:] * u[0] + (G[1:, 1:] @ S[1:]) @ u[1:]) / (G[0, 0] * u[0] + G[0, 1:] @ u[1:])

    def rhs(tau, Y):
        Gm = christoffel(*Y[1:4], Mv, Jv)
        U, Sv = Y[4:8], Y[8:12]
        return np.concatenate([[U[0]], U[1:], -np.einsum("abc,b,c->a", Gm, U, U), -np.einsum("abc,b,c->a", Gm, Sv, U)])

    P = 2 * math.pi / Om / ut
    sol = solve_ivp(rhs, (0, norb * P), np.concatenate([[0], pos, u, S]), method="DOP853", rtol=1e-12, atol=1e-14,
                    dense_output=True)
    ts = np.linspace(0, norb * P, nper * norb + 1)
    Y = sol.sol(ts)
    srest = []
    for k in range(len(ts)):
        p, U, Sv = Y[1:4, k], Y[4:8, k], Y[8:12, k]
        sv = np.array(f_s(*p, Mv, Jv), dtype=float)
        sobs = Sv[1:] - sv * Sv[0]                    # spin seen by the free-falling 'medium' observer (orthonormal frame)
        vrel = U[1:] / U[0] - sv
        gam = 1 / math.sqrt(1 - vrel @ vrel)
        srest.append(sobs - (gam / (gam + 1)) * Sv[0] * vrel)   # boost into the gyroscope's rest frame
    srest = np.array(srest)
    geo = np.unwrap(np.arctan2(srest[:, 2], srest[:, 0]))
    fd = np.unwrap(np.arctan2(srest[:, 1], srest[:, 0]))
    idx = np.arange(0, len(ts), nper)
    return np.polyfit(Y[0][idx], geo[idx], 1)[0], np.polyfit(Y[0][idx], fd[idx], 1)[0]


gyro_rows = []
for r0 in (1000.0, 2000.0, 4000.0, 10000.0):
    g1, f1 = gyro(1.0, 1.0, r0, 4)
    g2, f2 = gyro(1.0, -1.0, r0, 4)
    geo, fd = 0.5 * (g1 + g2), 0.5 * (f1 - f2)        # J-even part = geodetic, J-odd part = frame dragging
    geo_an, fd_an = 1.5 / r0**2.5, 1.0 / (2 * r0**3)
    gyro_rows.append((1 / r0, geo / geo_an, fd / fd_an))
    rep(f"M/r = {1/r0:.1e}: geodetic rate / (3/2)M^1.5 r^-2.5 = {geo/geo_an:.5f};   frame-dragging rate / (J/2r^3) = {fd/fd_an:.5f}")
rep("Both ratios approach 1 as M/r -> 0 (residuals scale like M/r, i.e. next-order GR terms).  Earth orbit: M/r ~ 1e-9.")

r_gpb = R_E + 642e3
geo_rate = 1.5 * GM_E**1.5 / (C0**2 * r_gpb**2.5) / MAS * YEAR
fd_rate = G0 * J_E / (2 * C0**2 * r_gpb**3) / MAS * YEAR
rep(f"Idealised GP-B (circular polar orbit, r = R_E + 642 km, no J2): geodetic {geo_rate:.1f} mas/yr, frame dragging {fd_rate:.1f} mas/yr")
rep(f"GP-B team's full GR prediction (real orbit, J2, guide-star geometry): {GPB_GEO_GR} and {GPB_FD_GR} mas/yr; we use those below,")
rep("because the flow metric IS the GR metric at this order (P1), so its prediction is theirs.")
rep("")
rep("Swirl models vs Gravity Probe B (Everitt et al. 2011): measured geodetic 6601.8 +- 18.3, frame dragging 37.2 +- 7.2 mas/yr")
k_noslip = 1 / (2 * G0 * I_E / (C0**2 * R_E**3))       # no-slip swirl Omega R at the surface vs GR swirl 2GJ/(c^2 R^2)
models = [("no swirl (medium not dragged by rotation)", 0.0), ("GR swirl 2GJ sin(th)/(c^2 r^2)", 1.0),
          ("no-slip viscous drag (Stokes rotlet, Omega R^3 sin/r^2)", k_noslip)]
sig_rows = []
for name, k in models:
    pred = k * GPB_FD_GR
    s_gpb = (pred - GPB_FD) / GPB_FD_S
    s_lag = (k - 1) / LAGEOS_FD_REL_S
    sig_rows.append((name, k, s_gpb))
    rep(f"  {name:58s} amplitude x{k:.3g}: predicts {pred:.4g} mas/yr -> {s_gpb:+.2g} sigma (GP-B); {s_lag:+.2g} sigma (LAGEOS 10 %)")
rep(f"  geodetic (from inflow, same in all three): {GPB_GEO_GR} vs {GPB_GEO} -> {(GPB_GEO_GR-GPB_GEO)/GPB_GEO_S:+.2f} sigma")
rep("Note: the no-slip rotlet has exactly the GR SHAPE (sin(theta)/r^2, both solve the vector Laplace equation), but an amplitude")
rep(f"{k_noslip:.2e} times too large.  The medium must be dragged by rotation, but only by ~GM/(c^2 R) ~ 1e-9 of full sticking.")

# =============================================================================================================================
rep.section("P3  One moving mass: what GR demands of the medium (exact symbolic, first order in the speed W)")
W = sp.Symbol("W", real=True)
Mp = sp.Symbol("M", positive=True)


def beta3(X, Y, Z):
    R = sp.sqrt(X**2 + Y**2 + Z**2)
    return [-sp.sqrt(2 * Mp / R) * X / R, -sp.sqrt(2 * Mp / R) * Y / R, -sp.sqrt(2 * Mp / R) * Z / R]


def phi3(X, Y, Z):            # flow potential: grad(phi) = beta
    return -2 * sp.sqrt(2 * Mp * sp.sqrt(X**2 + Y**2 + Z**2))


def moving_metric(kgauge):
    """Medium coords (t,x,y,z); source moves at +W along z.  Source frame: river (PG) metric.  Lorentz map to O(W) plus a
    spatial relabelling Z -> Z + k W phi."""
    Ts = t - W * z
    Zs = z - W * t + W * kgauge * phi3(x, y, z)
    S = [Ts, x, y, Zs]
    b = beta3(x, y, Zs)
    gS = sp.zeros(4)
    gS[0, 0] = -1 + sum(bi**2 for bi in b)
    for i in range(3):
        gS[0, i + 1] = gS[i + 1, 0] = -b[i]
        gS[i + 1, i + 1] = 1
    Jm = sp.Matrix(4, 4, lambda m, n: sp.diff(S[m], [t, x, y, z][n]))
    return (Jm.T * gS * Jm).applyfunc(lambda e: sp.series(e, W, 0, 2).removeO())


x, y, z = sp.symbols("x y z", real=True)
ksym = sp.Symbol("k")
gm = moving_metric(ksym)
pt = {t: 0, x: sp.Rational(3, 10), y: sp.Rational(-7, 10), z: sp.Rational(11, 10), Mp: 1}
hcoef = [sp.factor(sp.simplify(gm[1 + i, 1 + j].subs(pt).coeff(W))) for i in range(3) for j in range(i, 3)]
rep(f"O(W) part of the medium-frame space metric at a test point, as a function of the relabelling k: {hcoef}")
rep("=> k = -1 makes the medium's own time slices exactly flat at O(W) (the boost's tilt of the slice is a pure relabelling).")
gm = moving_metric(-1)
sflow_m = [-gm[0, i] for i in range(1, 4)]
alpha2 = sum(si**2 for si in sflow_m) - gm[0, 0]
b0 = beta3(x, y, z)
Rr = sp.Symbol("r", positive=True)


def at_t0(e):
    e = sp.series(e.subs(t, 0), W, 0, 2).removeO().coeff(W)
    return sp.simplify(sp.simplify(e.subs(z, sp.sqrt(Rr**2 - x**2 - y**2))))


ds_res = [at_t0(sflow_m[i] - b0[i]) for i in range(3)]
da2 = at_t0(alpha2)
for lab_, e in zip("xyz", ds_res):
    rep(f"   delta s_{lab_} / W = {e}")
rep(f"   delta(alpha^2) / W = {da2}")
# check closed forms: delta s = (2M/r)(2 (W.rhat) rhat - W),  alpha^2 = 1 - 2 beta.W
zz = sp.sqrt(Rr**2 - x**2 - y**2)
target = [2 * Mp / Rr * (2 * zz * x / Rr**2), 2 * Mp / Rr * (2 * zz * y / Rr**2), 2 * Mp / Rr * (2 * zz**2 / Rr**2 - 1)]
ok_ds = all(sp.simplify(ds_res[i] - target[i]) == 0 for i in range(3))
ok_a = sp.simplify(da2 - (2 * sp.sqrt(2 * Mp / Rr) * zz / Rr)) == 0
rep(f"closed forms verified: delta s = (2GM/c^2 r)[2(W.rhat)rhat - W]: {ok_ds};   alpha^2 = 1 - 2 beta.W/c^2: {ok_a}")
rep("RESULT (GR rewritten, not yet a substrate derivation).  When a mass moves at W through the medium, on the medium's flat")
rep("slices GR requires, besides the translated river beta(x - W t):")
rep("  (i)  a CLOCK DIPOLE: alpha = 1 - beta.W/c^2 = 1 + sqrt(2GM/r)(rhat.W)/c^2  -> the medium's wave speed is higher in front of")
rep("       the mass than behind it, at order sqrt(GM/r) W / c^2;")
rep("  (ii) a DRAG FLOW: delta s = (2GM/(c^2 r)) [2 (W.rhat) rhat - W], order GM W/(c^2 r): the medium is partly carried.")

# =============================================================================================================================
rep.section("P4  The undragged medium (river slides along with the mass, clocks unchanged): exact force law and kill")
rep("Slow test particle in ds^2 = -alpha^2 dt^2 + |dx - s dt|^2: L ~ -alpha + |xdot - s|^2/2  =>")
rep("   xddot = d_t s + grad(|s|^2/2) - grad(alpha) - xdot x curl(s)          (exact for alpha = 1 at this order)")
rep("Undragged: s = beta(x - W t), alpha = 1, curl beta = 0  =>  xddot = grad(beta^2/2) - grad(beta.W)")
rep("   = Newton + an extra dipole force F = -grad(beta.W), with |F|/F_Newton ~ 2 W / |beta| = 2 W / sqrt(2GM/r).")
rep("With the P3 clock dipole, -grad(alpha) = +grad(beta.W) cancels it exactly.  So the undragged medium fails at the first order")
rep("that involves motion, not at some subtle post-Newtonian level.")
b_moon = math.sqrt(2 * GM_E / R_MOON)
b_earth = math.sqrt(2 * GM_S / AU)
rep(f"Earth's inflow at the Moon: {b_moon:.0f} m/s;  Sun's inflow at the Earth: {b_earth:.0f} m/s;  Earth-Sun relative speed {V_EARTH:.0f} m/s")
# medium rest frame unknown: Earth moves at W_E, Sun at W_S, |W_E - W_S| >= 29.78 km/s (for any frame, along the orbit direction)
wE = np.linspace(0, V_EARTH, 3001)
wS = V_EARTH - wE
ratio_moon = 2 * wE / b_moon
ratio_earth = 2 * wS / b_earth
worst = np.maximum(ratio_moon, ratio_earth)
i0 = int(np.argmin(worst))
rep(f"Best case over ALL choices of the medium's rest frame: Earth at {wE[i0]:.0f} m/s, Sun at {wS[i0]:.0f} m/s relative to it;")
rep(f"   extra force / Newton = {worst[i0]:.2f} on the Moon's orbit AND on the Earth's orbit.  (Galactic motion makes it worse.)")
rep("   Lunar laser ranging fits the Moon's orbit to centimetres with Newton + GR; an extra force of ~1x Newton is excluded")
rep("   by more than 10 orders of magnitude.  VERDICT: the undragged medium is RULED OUT.  (This also covers binary pulsars,")
rep("   where the two stars move at ~300 km/s relative to each other: ratio >> 1.)")


def moon_orbit(Wvec, days=90, with_clock=False):
    """Newtonian-limit orbit in the flow: xddot = grad(|beta - W|^2/2) [ - grad(alpha) ].  Earth frame, medium streams at -W."""
    def acc(p):
        r_ = np.linalg.norm(p)
        n = p / r_
        bmag = math.sqrt(2 * GM_E / r_)
        a_newt = -GM_E / r_**2 * n
        bW = -bmag * (n @ Wvec)                              # beta.W with beta = -bmag n
        grad_bW = -(bmag / r_) * (Wvec - (n @ Wvec) * n) + 0.5 * (bmag / r_) * (n @ Wvec) * n
        a = a_newt - grad_bW
        if with_clock:
            a = a + grad_bW
        return a

    v0 = math.sqrt(GM_E / R_MOON)
    y0 = np.array([R_MOON, 0, 0, 0, v0, 0])
    sol = solve_ivp(lambda tt, Y: np.concatenate([Y[3:], acc(Y[:3])]), (0, days * 86400), y0, rtol=1e-10, atol=1.0,
                    max_step=3600, dense_output=True)
    tt = np.linspace(0, days * 86400, 3000)
    return sol.sol(tt)


Wbest = np.array([wE[i0], 0, 0])
orb_T = moon_orbit(Wbest)
orb_G = moon_orbit(Wbest, with_clock=True)
rmin_T = np.min(np.linalg.norm(orb_T[:3], axis=0))
rmax_T = np.max(np.linalg.norm(orb_T[:3], axis=0))
dev_G = np.max(np.abs(np.linalg.norm(orb_G[:3], axis=0) - R_MOON)) / R_MOON
rep(f"Simulation (90 days, Earth at {wE[i0]:.0f} m/s through the medium): undragged -> Moon's distance ranges {rmin_T/1e3:.0f}-{rmax_T/1e3:.0f} km")
rep(f"   (start 384,400 km circular);  with the P3 clock dipole -> relative change {dev_G:.1e} (numerical noise; circular orbit kept).")

# =============================================================================================================================
rep.section("P5  Do the drag flows of moving pieces add up to frame dragging?  (superpose P3's delta s over a spinning ball)")
n = 120
gg = (np.arange(n) + 0.5) / n * 2 - 1
Xg, Yg, Zg = np.meshgrid(gg, gg, gg, indexing="ij")
inside = (Xg**2 + Yg**2 + Zg**2) < 1
pp = np.stack([Xg[inside], Yg[inside], Zg[inside]], 1)
dm = 1.0 / len(pp)
Wv = np.stack([-pp[:, 1], pp[:, 0], 0 * pp[:, 0]], 1)       # rigid rotation, Omega = 1 about z, M = 1, radius 1
Jball = (dm * (pp[:, 0]**2 + pp[:, 1]**2)).sum()
rep(f"uniform ball, M = 1, R = 1, Omega = 1: J = {Jball:.5f} (exact 0.4)")
sup_rows = []
for rr, tht in [(3, math.pi / 2), (10, math.pi / 2), (20, math.pi / 4), (20, math.pi / 2)]:
    Xp = np.array([rr * math.sin(tht), 0, rr * math.cos(tht)])
    d = Xp - pp
    D = np.linalg.norm(d, axis=1)
    nn = d / D[:, None]
    f = ((2 * dm / D)[:, None] * (2 * (Wv * nn).sum(1)[:, None] * nn - Wv)).sum(0)
    lt = 2 * Jball * math.sin(tht) / rr**2
    sup_rows.append((rr, tht, f[1] / lt))
    rep(f"   r = {rr:>2}, theta = {tht:.2f}: summed drag swirl / Lense-Thirring swirl = {f[1]/lt:.5f}")
rep("(The phi-component is used because an axisymmetric gradient - a relabelling of time - cannot change it.)")
rep("Analytic check: curl(delta s) = 2GM W x r / (c^2 r^3), half of the 4GM W x r/(c^2 r^3) of linearised GR.")
rep("RESULT [computed here]: simply adding the drag of every moving piece gives EXACTLY HALF of the measured frame dragging")
rep(f"   (19.6 mas/yr for GP-B: {(0.5*GPB_FD_GR-GPB_FD)/GPB_FD_S:+.1f} sigma; LAGEOS/LARES at 10 %: -5 sigma).  The other half has to come")
rep("   from the way the pieces' inflows combine (the non-additivity found in E53).  [interpretation = guess: the flat-slice")
rep("   bookkeeping of each piece differs at order sqrt(m) and the cross terms are what restore the factor 2]")

# =============================================================================================================================
rep.section("P6  Could a Bernoulli medium produce the clock dipole by itself?  (conditional algebra)")
rep("Assume (as in E54/E55) the clock rate alpha is the local wave speed c_s, and c_s depends only on the local density, which a")
rep("Bernoulli medium sets from the local flow speed in the frame where the flow is steady (the mass's frame): v = beta - W.")
rep("Then alpha = F(|beta - W|^2 - W^2) = F(beta^2 - 2 beta.W) for one function F, with F(0) = 1.  Expand: alpha ~ 1 + F'(0)(beta^2 - 2 beta.W).")
rep("   still mass, outside (E53/E54, PG slicing): alpha = 1 for every beta  ->  F'(0) = 0")
rep("   moving mass (P3): alpha = 1 - beta.W                                 ->  F'(0) = 1/2")
rep("CONTRADICTION.  So if the medium's clocks are set locally by its own flow speed, the P3 dipole cannot appear.")
rep("STATUS: conditional kill.  It assumes PG slicing outside the mass; E55's one-parameter family uses a different slicing with")
rep("c_s != c outside, so the same test must be repeated there (open).  Loophole: the clock rate must 'know' the source's velocity,")
rep("i.e. the source coupling must transform like a Lorentz boost while the medium underneath is Galilean.")

# =============================================================================================================================
rep.section("Summary")
rep("1. Spin: inflow + swirl = exact GR to first order in J; gyroscopes give GP-B's numbers (geodetic +0.23 sigma, frame")
rep("   dragging +0.28 sigma, prediction minus measurement). No swirl: -5.2 sigma. No-slip drag: off by 2e9. Exact Kerr needs strain of space, not just flow.")
rep("2. A mass sliding through an undragged medium: extra force >= 1.4x Newton on the Moon or the Earth in ANY rest frame: ruled out.")
rep("3. GR's moving mass = translated river + clock dipole (alpha = 1 - beta.W/c^2) + drag flow (2GM/c^2 r)[2(W.r)r - W].")
rep("4. Adding up the drags of moving pieces gives exactly 1/2 of frame dragging; the rest must come from how flows combine.")
rep("5. A Bernoulli medium whose clocks follow its local flow speed cannot make the dipole (conditional; E55 slicing open).")
rep("Two-body 1PN (EIH) and the pulsar periastron advance therefore hinge on the combination law (Q1); not testable yet.")

# =============================================================================================================================
style(plt)
fig, ax = plt.subplots(2, 2, figsize=(12, 9))
# (a) frame dragging models vs GP-B
a0 = ax[0, 0]
labels = ["no swirl", "summed drags\n(P5)", "GR swirl\n(flow, P1)"]
vals = [0.0, 0.5 * GPB_FD_GR, GPB_FD_GR]
cols = [MUTED, S2, S1]
a0.bar(labels, vals, color=cols, width=0.55)
a0.axhspan(GPB_FD - GPB_FD_S, GPB_FD + GPB_FD_S, color=S3, alpha=0.18, lw=0)
a0.axhline(GPB_FD, color=S3, lw=1.5)
a0.text(2.33, GPB_FD + GPB_FD_S + 0.8, "GP-B measured\n37.2 ± 7.2", color=S3, fontsize=9, ha="center", va="bottom")
a0.set_ylabel("frame-dragging drift (mas/yr)")
a0.set_ylim(0, 58)
a0.set_title("Frame dragging at GP-B: three flow models vs measurement")
a0.text(0.0, 2, "−5.2σ", ha="center", color=INK_2)
a0.text(1.0, vals[1] + 1.2, "−2.4σ", ha="center", color=INK_2)
a0.text(2.0, 1.5, "+0.3σ", ha="center", color="white")
a0.text(0.98, 0.98, f"no-slip drag: {k_noslip:.1e}× GR (off scale)", transform=a0.transAxes, ha="right", va="top",
        color=INK_2, fontsize=8.5)
# (b) undragged medium: extra force / Newton vs medium frame
a1 = ax[0, 1]
a1.plot(wE / 1e3, ratio_moon, color=S1, label="on the Moon (Earth's river)")
a1.plot(wE / 1e3, ratio_earth, color=S2, label="on the Earth (Sun's river)")
a1.axhline(worst[i0], color=MUTED, ls="--", lw=1)
a1.set_yscale("log")
a1.set_xlabel("Earth's speed through the medium (km/s); the Sun moves at 29.8 − this")
a1.set_ylabel("extra force / Newtonian force")
a1.set_title("Undragged medium: extra force in every choice of rest frame")
a1.text(12, worst[i0] * 1.35, f"best possible case: {worst[i0]:.2f} × Newton on both", color=INK_2, fontsize=9)
a1.legend(loc="lower right", fontsize=9)
# (c) moon orbit
a2 = ax[1, 0]
a2.plot(orb_G[0] / 1e6, orb_G[1] / 1e6, color=S1, lw=1.5, label="with clock dipole (GR, P3)")
a2.plot(orb_T[0] / 1e6, orb_T[1] / 1e6, color=S2, lw=1.0, label="undragged medium")
a2.plot([0], [0], "o", color=INK_2, ms=5)
a2.set_aspect("equal", adjustable="datalim")
a2.set_xlabel("x (1000 km)")
a2.set_ylabel("y (1000 km)")
a2.set_title(f"Moon, 90 days, Earth at {wE[i0]/1e3:.1f} km/s through the medium")
a2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2, fontsize=8.5)
# (d) gyroscope numerical check
a3 = ax[1, 1]
mr = [g_[0] for g_ in gyro_rows]
a3.plot(mr, [g_[1] - 1 for g_ in gyro_rows], "o-", color=S1, label="geodetic")
a3.plot(mr, [abs(g_[2] - 1) for g_ in gyro_rows], "s-", color=S2, label="frame dragging (|ratio − 1|)")
a3.set_xscale("log")
a3.set_yscale("log")
a3.set_xlabel("field strength GM/(c² r)")
a3.set_ylabel("|numerical / analytic GR rate − 1|")
a3.set_title("Gyroscope in the swirling flow: departure from GR rates")
a3.axvline(GM_E / (C0**2 * r_gpb), color=MUTED, ls="--", lw=1)
a3.text(GM_E / (C0**2 * r_gpb) * 1.6, 2e-4, "GP-B orbit", color=INK_2, fontsize=9, rotation=90, va="bottom")
a3.set_xlim(3e-10, 1e-3)
a3.legend(loc="upper center", fontsize=9)
fig.tight_layout()
save_fig(fig, NAME, "overview")
rep(f"\nruntime {time.time()-T0:.0f} s")
rep.save()
