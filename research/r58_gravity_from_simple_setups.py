"""
r58 - Gravity from the simplest setups in an empty medium  (standalone note: research/E53_gravity_from_simple_setups.md)

Question (Shivam, 2026-12-13): take Schwarzschild's route.  Put the simplest things into an empty substrate (one mass, a mass that
appears or explodes, two masses), simulate, observe, calculate, and build up from there.  Second idea: nothing is static; motion
is driven by the HISTORY of disturbances of the substrate (a supernova that came before the Sun, the galactic black hole, then the
Sun itself), i.e. a causally propagating, time-dependent flow rather than a static field.

Starting point (earlier work, not redone here):
  r34  an inward flow at the escape speed v = sqrt(2GM/r) reproduces Schwarzschild light bending (kinematics works);
  r53  nothing in the fluid's own equations (continuity + Euler) drives that flow;
  COMPARISON_*.md  GR's Hamiltonian constraint in river (Painleve-Gullstrand) form is (1/r^2) d(r v^2)/dr = 8 pi G rho, a Gauss law
       for v^2.  This script TAKES THAT CONSTRAINT AS THE MEDIUM'S FIELD LAW (a guess, labelled as such) and asks what follows.

Setups
  S1  One mass at rest.  (a) Does a flow that obeys the constraint push particles with Newton's law, inside and outside a star?
      (b) Orbits in the flow's acoustic metric: perihelion precession against exact Schwarzschild and the 3 pi r_s/(a(1-e^2)) formula.
  S2  A mass that explodes (spherical shell) and a mass that "appears".  What does the constraint say travels outward, and how fast?
      What does an orbiting planet keep as a record of the explosion?
  S3  Two masses.  Do two single-mass rivers add?  Vector sum versus the zero-energy Hamilton-Jacobi (eikonal) flow of the pair.
  S4  The "history" idea as a delayed pull.  A binary where each body is pulled toward where the other WAS (pure retardation)
      against one pulled toward where the other IS NOW (extrapolated, which is what GR and Lienard-Wiechert give to leading order).
      Scaled to the Hulse-Taylor pulsar.  Then the nested-flow picture (galaxy -> Sun -> Earth) in numbers: which parts of an outer
      flow can be felt locally (tides) and which cannot (uniform drift, equivalence principle).

Units: G = c = 1 with r_s = 2GM/c^2 = 1 in S1, G = M = 1 in S2-S4 unless stated.  Inputs typed by hand are marked [typed].
"""
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad, solve_ivp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import G0, INK_2, MUTED, S1, S2, S3, Report, c, save_fig, style  # noqa: E402

NAME = "r58_gravity_from_simple_setups"
C0 = c if isinstance(c, float) else c[0] if isinstance(c, tuple) else float(c)
M_SUN = 1.98892e30     # kg [typed]
AU = 1.495978707e11    # m
YR = 3.15576e7         # s
KPC = 3.0857e19        # m


# ======================================================================================================================
# S1  one mass
# ======================================================================================================================
def s1_constraint_flow(p):
    p.section("S1a. One mass at rest: flow from the constraint law, and the push it gives a particle carried by it")
    p("Field law (GUESS taken from GR's Hamiltonian constraint in river form):  (1/r^2) d(r v^2)/dr = 8 pi G rho  =>  r v^2 = 2 G m(r),")
    p("m(r) = mass inside r.  Uniform star of radius R = 5 (G = M = 1).  A particle that drifts with a steady flow accelerates by")
    p("a = (v . grad) v = d(v^2/2)/dr (radial).  Compare with Newton  g = G m(r)/r^2.")
    R = 5.0
    r = np.linspace(0.05, 40, 4000)
    m = np.where(r < R, (r / R) ** 3, 1.0)
    v2 = 2 * m / r
    a_flow = np.gradient(v2 / 2, r)            # d(v^2/2)/dr  (negative = inward pull)
    g_newton = -m / r ** 2
    outside = r > R + 0.05
    inside = (r < R - 0.05) & (r > 0.2)
    err_out = np.max(np.abs(a_flow[outside] - g_newton[outside]) / np.abs(g_newton[outside]))
    ratio_in = np.median(a_flow[inside] / g_newton[inside])
    p(f"    OUTSIDE the star: max |a_flow - g_Newton| / g_Newton = {err_out:.2e}  (finite differences only): Newton's 1/r^2 law, exactly.")
    p(f"    INSIDE the star:  a_flow / g_Newton = {ratio_in:+.3f}  (v^2/2 = r^2/R^3 grows outward, so the drift push points OUTWARD, twice")
    p("                      Newton's size).  The constraint-law river FAILS inside a static star.  [observation, not expected going in]")
    # Newtonian river: v^2/2 = -Phi with the interior potential
    Phi = np.where(r < R, -(3 * R ** 2 - r ** 2) / (2 * R ** 3), -1 / r)
    a_newt_river = np.gradient(-Phi, r)
    err_nr = np.max(np.abs(a_newt_river[inside | outside] - g_newton[inside | outside]) / np.abs(g_newton[inside | outside]))
    p(f"    Control: a river with v^2/2 = -Phi_Newton (the velocity of a test body falling from rest at infinity through a")
    p(f"    transparent star) gives max error {err_nr:.2e} inside and outside.  So the 'raindrop' river is right, the constraint law is not,")
    p("    inside matter that is held up by pressure.")
    p("    Why (checked by hand in GR's 3+1 form, flat slices, lapse alpha = 1): the momentum constraint D_j(K^ij - g^ij K) = 8 pi G j^i")
    p("    is IDENTICALLY zero for any radial river, so it allows only j = 0: matter must fall WITH the flow (dust collapse, Oppenheimer-")
    p("    Snyder, where r v^2 = 2Gm is exact).  A star that stands still against the flow has j != 0 in the river frame, and needs a")
    p("    second field: the lapse alpha (local clock rate) != 1 inside.  In medium language: the substrate needs a 'clock-rate' or")
    p("    pressure-like field as well as a velocity wherever matter resists the flow.  Outside matter one field (v) is enough.")
    p("    Universality of free fall is automatic: the particle's own mass never enters, every particle rides the same flow.")
    return r, v2, a_flow, g_newton, R


def pg_rhs(lam, y, L, pt):
    """Geodesics of ds^2 = -dt^2 + (dr + beta dt)^2 + r^2 dphi^2, beta = sqrt(r_s/r), r_s = 1 (Painleve-Gullstrand = acoustic metric of the flow)."""
    t, r, ph, pr = y
    b = r ** -0.5
    db = -0.5 * r ** -1.5
    dt = -pt + b * pr
    dr = b * pt + (1 - b * b) * pr
    dph = L / r ** 2
    dpr = -(db * pt * pr - b * db * pr * pr - L * L / r ** 3)
    return [dt, dr, dph, dpr]


def s1_precession(p):
    p.section("S1b. Orbits in the flow's acoustic metric: perihelion precession")
    p("Sound (or any wave of the medium) in a flow v sees the metric ds^2 = -c^2 dt^2 + (dr + v dt)^2 + r^2 dOmega^2 (Unruh 1981).")
    p("With v = c sqrt(r_s/r) this IS Schwarzschild in Painleve-Gullstrand coordinates.  Integrate a timelike geodesic numerically in")
    p("the flow coordinates and measure the perihelion advance; compare with exact Schwarzschild quadrature and the weak-field formula.")
    rows = []
    for r1, r2 in ((30.0, 60.0), (100.0, 200.0), (8.0, 20.0)):
        # Schwarzschild constants E, L from the two turning points:  E^2 = (1 - 1/r)(1 + L^2/r^2) at r1 and r2
        f1, f2 = 1 - 1 / r1, 1 - 1 / r2
        L2 = (f2 - f1) / (f1 / r1 ** 2 - f2 / r2 ** 2)
        L = math.sqrt(L2)
        E = math.sqrt(f1 * (1 + L2 / r1 ** 2))
        pt = -E
        b = r2 ** -0.5
        pr0 = b * E / (1 - b * b)             # turning point in flow coordinates: dr/dlam = 0
        y0 = [0.0, r2, 0.0, pr0]
        # integrate ~6 radial periods
        T_guess = 2 * math.pi * ((r1 + r2) / 2) ** 1.5 * 2 ** 0.5 * 6.5
        sol = solve_ivp(pg_rhs, (0, T_guess), y0, args=(L, pt), rtol=1e-11, atol=1e-11, dense_output=True, max_step=T_guess / 20000)
        lam = np.linspace(0, T_guess, 400000)
        Y = sol.sol(lam)
        rr, ph = Y[1], Y[2]
        idx = np.where((rr[1:-1] < rr[:-2]) & (rr[1:-1] < rr[2:]))[0] + 1      # periapsis passages
        # refine by parabola
        phis = []
        for i in idx:
            y_a, y_b, y_c = rr[i - 1], rr[i], rr[i + 1]
            den = y_a - 2 * y_b + y_c
            s = 0.5 * (y_a - y_c) / den if den != 0 else 0
            phis.append(ph[i] + s * (ph[i + 1] - ph[i - 1]) / 2)
        dphi_num = np.mean(np.diff(phis)) - 2 * math.pi
        # exact Schwarzschild: 2 * integral r1..r2 of (L/r^2) / sqrt(E^2 - (1-1/r)(1+L^2/r^2)) dr  (substitution to remove end singularities)
        def integrand(th):
            rr_ = (r1 + r2) / 2 + (r2 - r1) / 2 * math.cos(th)
            drdth = (r2 - r1) / 2 * math.sin(th)
            val = E * E - (1 - 1 / rr_) * (1 + L2 / rr_ ** 2)
            return (L / rr_ ** 2) / math.sqrt(max(val, 1e-300)) * drdth
        I, _ = quad(integrand, 1e-12, math.pi - 1e-12, limit=400)
        dphi_exact = 2 * I - 2 * math.pi
        a = (r1 + r2) / 2
        e = (r2 - r1) / (r2 + r1)
        dphi_weak = 3 * math.pi / (a * (1 - e * e))          # 6 pi GM / (c^2 a (1-e^2)) with r_s = 1
        rows.append((r1, r2, dphi_num, dphi_exact, dphi_weak, len(phis)))
        p(f"    r_peri = {r1:5.0f}, r_apo = {r2:5.0f} r_s:  flow-metric orbit {dphi_num:.6e} rad/orbit,  exact Schwarzschild {dphi_exact:.6e},"
          f"  ratio {dphi_num / dphi_exact:.6f};  weak-field 3 pi r_s/(a(1-e^2)) = {dphi_weak:.4e}  ({len(phis)} periapses)")
    mercury = 6 * math.pi * G0 * M_SUN / (C0 ** 2 * 5.7909e10 * (1 - 0.2056 ** 2))
    p(f"    Mercury (a = 5.7909e10 m, e = 0.2056 [typed]): {mercury:.4e} rad/orbit = {mercury * 206264.8 * 415.2 :.2f} arcsec/century "
      f"(observed GR part 42.98 +/- 0.04; the same number because the flow metric is Schwarzschild).")
    p("    So for ONE static mass the flow with the escape-speed profile gives all of GR's classic tests (bending: r34; precession: here).")
    p("    This is a check of the kinematics, not a derivation: the profile came from the constraint law, which was taken from GR.")
    return rows


# ======================================================================================================================
# S2  explosion / appearance
# ======================================================================================================================
def s2_explosion(p):
    p.section("S2a. A star that explodes: what moves outward, and how fast")
    p("Constraint law r v^2 = 2 G m(r,t).  A star of mass 1 throws off a thin spherical shell of mass f at speed u_shell.  Then")
    p("m(r,t) = 1 - f for r < R_shell(t) and 1 for r > R_shell(t).  The flow outside the shell is unchanged (Birkhoff's theorem);")
    p("inside, it drops at once.  So in the spherical case the 'news' of the explosion travels WITH THE EJECTA, not as a wave at c.")
    p("A mass that 'appears from nothing' is forbidden: GR's momentum constraint ties dm/dt at radius r to the energy flux through r")
    p("(conservation).  In a medium picture: the substrate cannot create a sink without matter flowing in from somewhere.")
    p("Non-spherical changes (a lopsided explosion, an orbiting pair) DO send waves at c: gravitational waves (GW170817: |c_gw/c - 1| < ~1e-15).")

    p.section("S2b. What an orbiting planet keeps as a record of the explosion (the 'history' lives in the motion)")
    p("Planet on a circular orbit a = 1 around a star of mass 1 (G = 1).  The star loses a fraction f, either suddenly (shell passes the")
    p("planet in << 1 orbit) or slowly (steady wind over 200 orbits).  Integrate the orbit with g = G m_enclosed(t) / r^2.")
    out = {}
    T = 2 * math.pi
    for f in (0.3, 0.6):
        for mode in ("sudden", "slow"):
            if mode == "sudden":
                def M_of_t(t):
                    return 1.0 if t < 2 * T else 1.0 - f
                t_end = 12 * T
            else:
                tau = 200 * T
                def M_of_t(t, tau=tau):
                    return 1.0 - f * min(max(t / tau, 0.0), 1.0)
                t_end = 210 * T

            def rhs(t, y):
                x, yy, vx, vy = y
                rr3 = (x * x + yy * yy) ** 1.5
                M = M_of_t(t)
                return [vx, vy, -M * x / rr3, -M * yy / rr3]
            sol = solve_ivp(rhs, (0, t_end), [1.0, 0.0, 0.0, 1.0], rtol=1e-10, atol=1e-12, max_step=T / 200, dense_output=True)
            tt = np.linspace(0, t_end, 20000)
            Y = sol.sol(tt)
            x, yy, vx, vy = Y
            Mf = 1 - f
            Ef = 0.5 * (vx[-1] ** 2 + vy[-1] ** 2) - Mf / math.hypot(x[-1], yy[-1])
            h = x[-1] * vy[-1] - yy[-1] * vx[-1]
            if Ef < 0:
                a_f = -Mf / (2 * Ef)
                e_f = math.sqrt(max(0.0, 1 + 2 * Ef * h * h / Mf ** 2))
                verdict = f"bound: a = {a_f:.4f}, e = {e_f:.4f}"
            else:
                verdict = f"UNBOUND (E = {Ef:+.4f}): the planet leaves"
            if mode == "sudden":
                pred = (f"theory e = f/(1-f) = {f / (1 - f):.4f}, a = (1-f)/(1-2f) = {(1 - f) / (1 - 2 * f):.4f}" if f < 0.5
                        else "theory: unbound for f >= 1/2")
            else:
                pred = f"adiabatic theory: a = 1/(1-f) = {1 / (1 - f):.4f}, e ~ 0"
            p(f"    f = {f:.1f}, {mode:6s}: {verdict:38s} ({pred})")
            out[(f, mode)] = (tt, np.hypot(x, yy))
    p("    The final field (1 - f) is the same in every case; what differs is the ORBIT.  Same final field, different history -> different")
    p("    motion forever.  This is the honest version of 'motion follows the history of disturbances': in GR the field itself keeps no")
    p("    memory of a spherical explosion (only the tiny gravitational-wave memory of the non-spherical part), but the bodies do.")
    p("    Real cases: binaries unbound by supernova mass loss (Blaauw 1961 kick), runaway OB stars, wide-orbit planets around white dwarfs.")
    return out


# ======================================================================================================================
# S3  two masses
# ======================================================================================================================
def s3_two_masses(p):
    p.section("S3. Two masses: do single-mass rivers add?")
    p("Masses 1 and 1 at (-1, 0) and (+1, 0) (G = 1).  Newtonian potential Phi = -sum 1/|x - x_i| on the plane z = 0 (3D potential).")
    p("Candidate A: vector sum of the two single-mass rivers  v = v_1 + v_2,  v_i = -sqrt(2/|x-x_i|) (x - x_i)/|x - x_i|.")
    p("Candidate B: the zero-energy Hamilton-Jacobi flow  v = -grad S, |grad S|^2 = -2 Phi  (eikonal; solved by fast marching inward from")
    p("a circle of radius 30, where S = 0).  This is 'the velocity of the observer who fell from rest far away' for the pair.")
    p("Test: does a particle drifting with the flow accelerate with Newton's g = -grad Phi?  a = (v . grad) v on a grid.")
    import skfmm
    n = 1201
    Lbox = 30.0
    xs = np.linspace(-Lbox, Lbox, n)
    hgrid = xs[1] - xs[0]
    X, Y = np.meshgrid(xs, xs, indexing="xy")
    soft = 0.5 * hgrid
    d1 = np.sqrt((X + 1) ** 2 + Y ** 2 + soft ** 2)
    d2 = np.sqrt((X - 1) ** 2 + Y ** 2 + soft ** 2)
    Phi = -(1 / d1 + 1 / d2)
    gx = -((X + 1) / d1 ** 3 + (X - 1) / d2 ** 3)
    gy = -(Y / d1 ** 3 + Y / d2 ** 3)
    # A: vector sum
    v1 = np.sqrt(2 / d1)
    v2 = np.sqrt(2 / d2)
    vAx = -v1 * (X + 1) / d1 - v2 * (X - 1) / d2
    vAy = -v1 * Y / d1 - v2 * Y / d2
    # B: eikonal, fronts start on the circle r = 29 and move inward; slowness = sqrt(-2 Phi)
    R = np.hypot(X, Y)
    phi0 = 29.0 - R                            # zero level set at r = 29; positive inside
    speed = 1.0 / np.sqrt(-2 * Phi)
    S = skfmm.travel_time(phi0, speed, dx=[float(hgrid), float(hgrid)], order=2)
    S = np.ma.filled(S, 0.0)
    Sy, Sx = np.gradient(S, hgrid)
    vBx, vBy = -Sx, -Sy

    def accel(vx, vy):
        dvx_dy, dvx_dx = np.gradient(vx, hgrid)
        dvy_dy, dvy_dx = np.gradient(vy, hgrid)
        return vx * dvx_dx + vy * dvx_dy, vx * dvy_dx + vy * dvy_dy

    aAx, aAy = accel(vAx, vAy)
    aBx, aBy = accel(vBx, vBy)
    gmag = np.hypot(gx, gy)
    errA = np.hypot(aAx - gx, aAy - gy) / gmag
    errB = np.hypot(aBx - gx, aBy - gy) / gmag
    ring = (R < 12) & (d1 > 0.4) & (d2 > 0.4)
    seam = ring & (np.abs(Y) < 1.5 * hgrid) & (np.abs(X) < 0.6)      # segment between the masses, where rays from above and below meet
    off = ring & (np.abs(Y) > 0.3)
    p(f"    grid {n} x {n}, spacing {hgrid:.3f}; statistics over |x| < 12 excluding 0.4 around each mass")
    p(f"    A (vector sum):  median error {np.median(errA[off]):.3f},  90th percentile {np.percentile(errA[off], 90):.3f}")
    p(f"    B (eikonal)   :  median error {np.median(errB[off]):.3f},  90th percentile {np.percentile(errB[off], 90):.3f}  (away from the seam y = 0, |x| < 1)")
    p(f"    B on the seam (y = 0, |x| < 0.6): median error {np.median(errB[seam]):.2f}  (the eikonal flow has a kink there)")
    # flow B on the seam: vertical component flips sign across y = 0 -> the medium converges from both sides
    j0 = np.argmin(np.abs(xs))
    col = np.abs(xs) < 0.6
    vy_above = np.median(vBy[j0 + 4, :][col])
    vy_below = np.median(vBy[j0 - 4, :][col])
    divB = np.gradient(vBx, hgrid, axis=1) + np.gradient(vBy, hgrid, axis=0)
    p(f"    vertical flow just above / below the seam: {vy_above:+.3f} / {vy_below:+.3f}  (opposite signs: flow converges onto the seam)")
    p(f"    div v_B on the seam: median {np.median(divB[seam]):+.1f}  vs  {np.median(divB[ring & (np.abs(Y) > 0.5) & (np.abs(X) < 0.6)]):+.2f} away from it")
    sq_err = np.abs(0.5 * (vAx ** 2 + vAy ** 2) + Phi) / np.abs(Phi)
    p(f"    Why A fails: each single river is curl-free, so the sum is too (a = grad(|v|^2/2)), but |v1 + v2|^2/2 = -Phi + v1.v2:")
    p(f"    the cross term v1.v2 is a median {np.median(sq_err[off]):.2f} of |Phi| -> wrong forces.  Rivers add in v^2 only along a line.")
    p("    Reading:  (i) two rivers do NOT add as vectors; the cross term v1.v2 gives O(1) wrong forces between and beside the masses.")
    p("    (ii) A single potential flow with v^2/2 = -Phi does give Newton's law exactly wherever it is smooth, because (v.grad)v = grad(v^2/2)")
    p("    for a curl-free flow.  But the flow coming down onto the pair from above and from below meets on the sheet between the masses (a")
    p("    shock line of the eikonal: Hamilton-Jacobi characteristics cross there); there the flow converges")
    p("    from both sides: a fluid would pile up there, or the sheet must be a sink.  The 'law' the medium obeys is non-linear in v")
    p("    (linear in v^2 only for spherical symmetry).  In full GR, two bodies have no flat river slicing at all: the river picture")
    p("    needs a non-flat spatial metric plus a shift (numerical relativity's lapse/shift), or extra 'twist' (Hamilton & Lisle 2008 for spin).")
    return dict(X=X, Y=Y, errA=errA, errB=errB, vAx=vAx, vAy=vAy, vBx=vBx, vBy=vBy, S=S)


# ======================================================================================================================
# S4  history: retarded pull vs extrapolated pull
# ======================================================================================================================
def run_binary(c_sig, mode, n_orb=25, dt=2e-3):
    """Equal masses 0.5 + 0.5 (G = 1), circular separation 1.  Force on each body toward the other's position at the retarded time
    ('retarded'), toward that retarded position extrapolated with the retarded velocity ('extrapolated'), or instantaneous."""
    m = 0.5
    x = np.array([[0.5, 0.0], [-0.5, 0.0]])
    v = np.array([[0.0, 0.5], [0.0, -0.5]])
    T = 2 * math.pi
    nsteps = int(n_orb * T / dt)
    hist_len = int(5.0 / c_sig / dt) + 50
    H_t = np.zeros(hist_len)
    H_x = np.zeros((hist_len, 2, 2))
    H_v = np.zeros((hist_len, 2, 2))
    # pre-fill history with the exact circular orbit in the past
    for k in range(hist_len):
        tk = -(hist_len - 1 - k) * dt
        ang = tk  # angular speed 1
        H_t[k] = tk
        H_x[k, 0] = [0.5 * math.cos(ang), 0.5 * math.sin(ang)]
        H_x[k, 1] = -H_x[k, 0]
        H_v[k, 0] = [-0.5 * math.sin(ang), 0.5 * math.cos(ang)]
        H_v[k, 1] = -H_v[k, 0]
    ptr = hist_len - 1

    def source_point(i, j, t):
        if mode == "instant":
            return H_x[ptr, j]
        # solve |x_i(t) - x_j(t_r)| = c (t - t_r) by fixed point on the stored history (linear interpolation)
        tr = t - np.linalg.norm(H_x[ptr, i] - H_x[ptr, j]) / c_sig
        for _ in range(4):
            k = ptr - (t - tr) / dt
            k0 = int(math.floor(k))
            w = k - k0
            xr = (1 - w) * H_x[k0, j] + w * H_x[k0 + 1, j]
            tr = t - np.linalg.norm(H_x[ptr, i] - xr) / c_sig
        k = ptr - (t - tr) / dt
        k0 = int(math.floor(k))
        w = k - k0
        xr = (1 - w) * H_x[k0, j] + w * H_x[k0 + 1, j]
        if mode == "retarded":
            return xr
        vr = (1 - w) * H_v[k0, j] + w * H_v[k0 + 1, j]
        return xr + vr * (t - tr)

    def forces(t):
        F = np.zeros((2, 2))
        for i, j in ((0, 1), (1, 0)):
            d = source_point(i, j, t) - H_x[ptr, i]
            F[i] = m * d / np.linalg.norm(d) ** 3
        return F

    t = 0.0
    E_list, t_list = [], []
    a_acc = forces(t)
    for s in range(nsteps):
        v = v + 0.5 * dt * a_acc
        x = x + dt * v
        t += dt
        # push history (ring buffer as roll is slow -> shift by copying when full)
        if ptr == hist_len - 1:
            H_t[:-1] = H_t[1:]
            H_x[:-1] = H_x[1:]
            H_v[:-1] = H_v[1:]
        else:
            ptr += 1
        H_t[ptr] = t
        H_x[ptr] = x
        H_v[ptr] = v  # (half-step velocity; error O(dt))
        a_acc = forces(t)
        v = v + 0.5 * dt * a_acc
        H_v[ptr] = v
        if s % 50 == 0:
            r = np.linalg.norm(x[0] - x[1])
            E = 0.5 * m * (v[0] @ v[0] + v[1] @ v[1]) - m * m / r
            E_list.append(E)
            t_list.append(t)
    tt = np.array(t_list)
    EE = np.array(E_list)
    a_sem = -m * m / (2 * EE)
    return tt, a_sem


def s4_history(p):
    p.section("S4a. The 'history' idea as a delayed pull: each body pulled toward where the other WAS")
    p("Equal-mass circular binary, G = 1, masses 0.5 each, separation 1, each moving at v = 0.5.  Signal speed c_sig (the medium's c).")
    p("  retarded    : pull toward the other's position at the retarded time t_r (the plain 'history' rule)")
    p("  extrapolated: pull toward the retarded position + retarded velocity x (t - t_r)  (what Lienard-Wiechert / linearised GR give: the")
    p("                velocity-dependent terms of the field make the pull point at the CURRENT position to this order; Carlip 2000)")
    p("  instant     : control")
    res = {}
    for csig in (50.0, 100.0, 200.0):
        for mode in ("retarded", "extrapolated", "instant"):
            t0 = time.time()
            tt, a = run_binary(csig, mode, n_orb=12)
            k = (tt > 1.0) & (tt < 4 * math.pi)          # initial rate, first two orbits (the orbit is still close to a = 1)
            rate = np.polyfit(tt[k], np.log(a[k]), 1)[0]
            res[(csig, mode)] = (tt, a, rate)
            p(f"    c_sig = {csig:5.0f} (v/c = {0.5 / csig:.3f}), {mode:12s}: d ln a / dt = {rate:+.3e} per unit time "
              f"(e-folding time {('%.3g orbits' % (1 / rate / (2 * math.pi))) if rate > 1e-9 else 'none: no secular growth'}; a after 12 orbits = {a[-1]:.4f})"
              f"   [{time.time() - t0:.0f}s]")
    # analytic estimate: lag angle of the source = v/c per body; tangential force F v/c on each body along its velocity;
    # dE/dt = 2 F v (v/c); E = -m^2/(2a); d ln a/dt = (dE/dt)/|E| = 2 F v^2/c / (m^2/(2a)), F = m^2/a^2, a = 1, v = 0.5
    for csig in (50.0, 100.0, 200.0):
        est = 2 * 0.25 * (0.5 ** 2) / csig / (0.25 / 2)
        p(f"    first-order estimate for c_sig = {csig:.0f}: d ln a/dt = 4 v^2/(c a) . Omega-units = {est:.3e}   (simulation {res[(csig, 'retarded')][2]:.3e})")
    p("    The initial rates scale as 1/c and agree with the first-order estimate to ~20% (the estimate ignores that the orbit widens).")
    p("    Pure retardation pumps energy into the orbit at first order in v/c: orbits spiral OUT.  Laplace (1805) used this to bound")
    p("    the speed of gravity; it is why a naive 'history' field is excluded.  The extrapolated rule cancels the first-order term;")
    p("    its small leftover growth scales as (v/c)^3 here and is an artefact of this toy rule (GR's own leftover is a SHRINKING orbit at")
    p("    order (v/c)^5, gravitational radiation, see S4b).")

    p.section("S4b. Scaled to the Hulse-Taylor binary pulsar PSR B1913+16 (circular approximation, eccentricity ignored for this rule)")
    m1, m2 = 1.4398, 1.3886          # M_sun [typed, Weisberg & Huang 2016]
    Pb = 0.322997448918 * 86400       # s
    e = 0.6171340
    Mt = (m1 + m2) * M_SUN
    a = (G0 * Mt * (Pb / (2 * math.pi)) ** 2) ** (1 / 3)
    vrel = 2 * math.pi * a / Pb
    v1, v2 = vrel * m2 / (m1 + m2), vrel * m1 / (m1 + m2)
    F = G0 * m1 * m2 * M_SUN ** 2 / a ** 2
    Eb = G0 * m1 * m2 * M_SUN ** 2 / (2 * a)
    dEdt = F * (v1 * v2 / C0) * 2          # each body: pull tilted by the other's v/c, power F * v_self * v_other / c
    dlna = dEdt / Eb
    Pdot_ret = 1.5 * dlna * Pb
    # Peters-Mathews GR quadrupole prediction
    mu = m1 * m2 / (m1 + m2)
    fe = (1 + 73 / 24 * e ** 2 + 37 / 96 * e ** 4) / (1 - e ** 2) ** 3.5
    Pdot_gr = -192 * math.pi / 5 * (G0 * M_SUN / C0 ** 3) ** (5 / 3) * (Pb / (2 * math.pi)) ** (-5 / 3) * fe * m1 * m2 * (m1 + m2) ** (-1 / 3)
    Pdot_obs = -2.398e-12   # intrinsic, after galactic correction (Weisberg & Huang 2016: -2.398 +/- 0.004 e-12) [typed]
    p(f"    a = {a:.4e} m, v_rel = {vrel / 1e3:.0f} km/s, v/c ~ {vrel / C0:.1e}")
    p(f"    retarded-pull rule:  dP/dt = {Pdot_ret:+.2e}  (period GROWS; orbit doubles in ~{math.log(2) / dlna / 86400:.0f} days)")
    p(f"    GR quadrupole (Peters-Mathews, e = 0.617): dP/dt = {Pdot_gr:+.4e}")
    p(f"    observed (intrinsic): dP/dt = {Pdot_obs:+.3e} +/- 0.004e-12")
    p(f"    retarded rule / observed = {Pdot_ret / Pdot_obs:+.1e} (wrong sign, ~{abs(Pdot_ret / Pdot_obs):.0e} too big).  GR / observed = {Pdot_gr / Pdot_obs:.4f}")
    p("    So: changes DO propagate at c (GW170817), but the pull of a moving body is not 'from where it was'.  The medium must carry the")
    p("    source's momentum (a velocity-dependent field, like the magnetic part of electromagnetism: 'gravitomagnetism') so that the")
    p("    lag cancels; what is left over is the tiny radiation-reaction term at order (v/c)^5, which GR gets right to 0.2%.")
    return res, dict(Pdot_ret=Pdot_ret, Pdot_gr=Pdot_gr, Pdot_obs=Pdot_obs)


def s4_nested(p):
    p.section("S4c. Nested flows (galaxy -> Sun -> Earth) in numbers: what of an outer flow can be felt locally?")
    GM = G0 * M_SUN
    M_sgr = 4.297e6       # M_sun, Sgr A* (GRAVITY 2023) [typed]
    R0 = 8.277 * KPC      # Sun - Galactic centre (GRAVITY 2022) [typed]
    Vc = 233e3            # m/s circular speed at the Sun [typed, ~ Eilers 2019: 229 +/- 0.2 (stat) +/- 7 (syst)]
    v_esc_mw = 550e3      # m/s local Galactic escape speed [typed, Piffl 2014: 533 (+54 -41)]
    g_earth = GM / AU ** 2
    g_sgr = G0 * M_sgr * M_SUN / R0 ** 2
    g_gal = Vc ** 2 / R0
    Omega = Vc / R0
    tide_1au = Omega ** 2 * AU * 4      # order of magnitude of the Galactic tide (4 Omega^2 r scale, flat rotation curve, in-plane)
    p(f"    Sun's pull at the Earth:                        {g_earth:.3e} m/s^2")
    p(f"    Sgr A* (black hole) pull at the Sun:             {g_sgr:.3e} m/s^2   river speed sqrt(2GM/R0) = {math.sqrt(2 * G0 * M_sgr * M_SUN / R0) / 1e3:.1f} km/s")
    p(f"    whole Galaxy's pull at the Sun (Vc^2/R0):        {g_gal:.3e} m/s^2   ({g_gal / g_sgr:.0f} x the black hole's); 'galactic river' ~ v_esc ~ {v_esc_mw / 1e3:.0f} km/s")
    p(f"    Galactic TIDE across 1 AU (~4 Omega^2 r):        {tide_1au:.3e} m/s^2   = {tide_1au / g_earth:.1e} of the Sun's pull")
    r_eq = (GM / (4 * Omega ** 2)) ** (1 / 3)
    p(f"    distance where tide ~ Sun's pull:                {r_eq / AU:.2e} AU  ({r_eq / 206265 / AU:.2f} pc)  -> outer Oort cloud; the Galactic tide is")
    p("                                                     what sends Oort-cloud comets inward (Heisler & Tremaine 1986).")
    p("    Equivalence principle: the Sun, Earth and the space around them all ride the galactic flow together, so its uniform part")
    p("    (hundreds of km/s, ~1e-10 m/s^2) has NO local effect; only its gradient (the tide) does.  So the nested picture is right as")
    p("    bookkeeping of where motions came from, but each outer layer only reaches inner motion through tides and through the initial")
    p("    conditions it left behind (S2b).  The supernova before the Sun is in the second category: by Birkhoff its field is gone, but the")
    p("    gas motion it drove (and its 26Al / 60Fe in meteorites, the evidence for a nearby massive star) is still with us.")
    return dict(g_earth=g_earth, g_sgr=g_sgr, g_gal=g_gal, tide=tide_1au, r_eq=r_eq)


# ======================================================================================================================
def make_figures(s1, prec, s2, s3, s4):
    r, v2, a_flow, g_newton, R = s1
    fig, ax = plt.subplots(2, 2, figsize=(12, 9))
    a0 = ax[0, 0]
    a0.plot(r, np.sqrt(v2), color=S1, label="flow speed v = sqrt(2Gm(r)/r)")
    a0.plot(r, -a_flow, color=S2, label="push on a drifting particle (v.grad)v")
    a0.plot(r, -g_newton, color=INK_2, ls=":", lw=1.4, label="Newton G m(r)/r^2")
    a0.axvline(R, color=MUTED, ls="--", lw=1)
    a0.set_xlim(0, 25)
    a0.set_xlabel("r  (star radius 5, G = M = 1)")
    a0.set_ylabel("speed, or push (positive = toward the centre)")
    a0.set_title("S1: one mass, flow from the constraint law")
    a0.legend(fontsize=8)

    a1 = ax[0, 1]
    for (f, mode), (tt, rr) in s2.items():
        if f != 0.3:
            continue
        col = S1 if mode == "sudden" else S2
        a1.plot(tt / (2 * math.pi), rr, color=col, lw=1.0, label=f"star loses 30%, {mode}")
    a1.set_xscale("log")
    a1.set_xlim(0.5, 220)
    a1.set_xlabel("time (initial orbits, log scale; mass loss starts at 2 (sudden) or 0 (slow))")
    a1.set_ylabel("planet distance")
    a1.set_title("S2: same final star mass, different history, different orbit")
    a1.legend(fontsize=8, loc="upper left")

    a2 = ax[1, 0]
    X, Y = s3["X"], s3["Y"]
    sl = (np.abs(X[0]) <= 4)
    xs = X[0][sl]
    sub = np.ix_(sl, sl)
    im = a2.pcolormesh(xs, xs, np.log10(np.clip(s3["errA"][sub], 1e-3, 10)), cmap="Blues", vmin=-3, vmax=1, shading="auto")
    eB = np.nan_to_num(np.log10(np.clip(s3["errB"][sub], 1e-3, 10)), nan=1.0)
    a2.contour(xs, xs, eB, levels=[-1], colors=[S2], linewidths=1.2)
    a2.plot([-1, 1], [0, 0], "o", color=INK_2, ms=5)
    a2.set_aspect("equal")
    a2.set_title("S3: two masses, force error of the vector-sum river\n(orange: where the eikonal river is >10% off)")
    fig.colorbar(im, ax=a2, label="log10 |a - g| / g  (vector sum)")

    a3 = ax[1, 1]
    for (csig, mode), (tt, aa, rate) in s4[0].items():
        if csig != 50.0:
            continue
        col = {"retarded": S2, "extrapolated": S1, "instant": S3}[mode]
        ls = "--" if mode == "extrapolated" else "-"
        a3.plot(tt / (2 * math.pi), aa, color=col, ls=ls, zorder=3 if mode == "extrapolated" else 2,
                label={"retarded": "pulled toward where the other WAS", "extrapolated": "toward where it IS (extrapolated)", "instant": "instantaneous (control)"}[mode])
    a3.set_xlabel("time (orbits)")
    a3.set_ylabel("semi-major axis")
    a3.set_title("S4: binary pulled toward the other's past (v/c = 0.01)")
    a3.legend(fontsize=8)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    plt.close(fig)


def main():
    t0 = time.time()
    p = Report(NAME)
    style(plt)
    s1 = s1_constraint_flow(p)
    prec = s1_precession(p)
    s2 = s2_explosion(p)
    s3 = s3_two_masses(p)
    s4 = s4_history(p)
    nest = s4_nested(p)
    make_figures(s1, prec, s2, s3, s4)
    p.section("Summary")
    p("  S1 one mass: outside matter the constraint-law flow gives Newton exactly and, as an acoustic metric, Schwarzschild exactly")
    p("     (precession matches to 1e-6, Mercury 42.99\"/cy).  INSIDE a pressure-supported star it pushes the wrong way (-2 x Newton):")
    p("     a velocity field alone is not enough; a second, clock-rate (lapse) field is needed where matter resists the flow.")
    p("  S2 explosion: the constraint makes the field follow the matter (Birkhoff); 'appearing from nothing' is forbidden; the record of")
    p("     the explosion survives in the orbits, not in the field.")
    p("  S3 two masses: rivers do not add as vectors; a single eikonal river gives Newton where smooth but has a seam where flows collide.")
    p("  S4 history: a pull from the other body's past position is ruled out (Hulse-Taylor: wrong sign, ~1e10 too large);")
    p("     the medium must carry momentum (gravitomagnetic part) so the pull points at the present position.")
    p("  Open: a field law for the flow that is not copied from GR, and that handles S3's seam and S4's momentum part.")
    p(f"\n(run time {time.time() - t0:.0f} s)")
    p.save()


if __name__ == "__main__":
    main()
