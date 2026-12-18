"""
r59 - Inside a star: the substrate's local wave speed as the missing clock-rate field  (standalone note: research/E54_wave_speed_inside_matter.md)

Question (Shivam, 2026-12-13, chosen after r58): r58 found that a flow obeying r v^2 = 2 G m(r) pushes particles the WRONG way
(-2 x Newton) inside a star held up by pressure, and that a second field, a local clock rate (GR's lapse), is needed wherever
matter resists the flow.  A medium has a natural candidate: in the acoustic metric of a flowing medium (Unruh 1981, Visser 1998)

        ds^2  ~  -c_s^2 dt^2 + (dx - v dt)^2 ,

the local wave speed c_s plays the lapse and the flow v plays the shift.  So: let the substrate's wave speed vary.

  P1  Take the exact GR interior of a uniform-density star (Schwarzschild 1916) and rewrite it with flat space slices in the
      two-field form  c_s(r), v(r).  Is c_s = c exactly outside?  How deep is the dip inside?  Does the Mach number u = v / c_s obey
      r u^2 = 2 G m exactly?  Do BOTH GR constraints (energy and momentum) now hold?  (r58: the momentum one failed with c_s = c.)
  P2  What law must c_s obey?  Test the stationarity (lapse) equation of GR's 3+1 form as a 'wave-speed equation' for the medium,
         lap c_s = c_s [ K_ij K^ij + 4 pi G (E + S) ] + v . grad K ,
      term by term on the exact solution: how much comes from mass density, how much from pressure, how much from the flow's shear.
  P3  The pressure term, toggled.  If the medium's clock rate responded only to mass density (not to pressure), what is the most
      compact star possible?  GR (with pressure): 2GM/(R c^2) <= 8/9 (Buchdahl 1959).  Read in medium language: the central wave
      speed reaching zero.
  P4  Numbers: the wave-speed dip at the centre of the Earth, the Sun (n = 3 polytrope), a white dwarf and a neutron star.

Units G = c = 1 unless stated.  The field equations are GR's, rewritten; nothing here is derived from the substrate (labelled).
"""
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import G0, INK_2, MUTED, S1, S2, S3, Report, c, save_fig, style  # noqa: E402

NAME = "r59_wave_speed_inside_matter"
C0 = float(c)
M_SUN, R_SUN = 1.98892e30, 6.957e8


def uniform_star(C, R=1.0, n=40001, rmax=3.0):
    """Exact Schwarzschild interior (uniform density), compactness C = 2M/R.  Returns r, rho, p, m, alpha (= c_s), beta (= v), u."""
    M = C * R / 2
    rho0 = 3 * M / (4 * math.pi * R ** 3)
    r = np.linspace(1e-4, rmax * R, n)
    inside = r < R
    m = np.where(inside, M * (r / R) ** 3, M)
    rho = np.where(inside, rho0, 0.0)
    a = np.sqrt(1 - C)
    b = np.sqrt(1 - 2 * m / r)
    eP = np.where(inside, 1.5 * a - 0.5 * b, b)                            # e^Phi, static time
    p = np.where(inside, rho0 * (b - a) / (3 * a - b), 0.0)
    alpha = eP / b                                                         # flat-slice lapse = local wave speed c_s
    u = np.sqrt(2 * m / r)                                                 # Mach number v / c_s
    beta = alpha * u                                                       # flow speed v
    return dict(r=r, rho=rho, p=p, m=m, alpha=alpha, beta=beta, u=u, M=M, R=R, eP=eP)


def d1(f, r):
    return np.gradient(f, r, edge_order=2)


def constraints(s):
    """Residuals of GR's Hamiltonian and momentum constraints and of the stationarity (lapse) equation, flat slices, metric
    ds^2 = -alpha^2 dt^2 + (dr + beta dt)^2 + r^2 dOmega^2.  Extrinsic curvature (MTW sign) K_ij = -(1/2 alpha)(d_t g_ij - D_i beta_j - D_j beta_i)
    = +(1/2 alpha)(D_i beta_j + D_j beta_i) for a stationary flat slice."""
    r, al, be, rho, p, u = s["r"], s["alpha"], s["beta"], s["rho"], s["p"], s["u"]
    Kr = d1(be, r) / al
    Kt = be / (r * al)
    K = Kr + 2 * Kt
    KK = Kr ** 2 + 2 * Kt ** 2
    g2 = 1 / (1 - u ** 2)
    E = (rho + p) * g2 - p                                  # energy density seen by the river (Eulerian) observers
    j = (rho + p) * g2 * u                                  # momentum density they see (matter streams outward past them)
    Ssum = (rho + p) * g2 * u ** 2 + 3 * p                  # trace of the stress they see
    ham_l = K ** 2 - KK
    ham_r = 16 * math.pi * E
    # momentum constraint, radial: d_r(K^r_r - K) + (2/r)(K^r_r - K^th_th) = 8 pi j_r
    mom_l = d1(Kr - K, r) + 2 / r * (Kr - Kt)
    mom_r = 8 * math.pi * j
    lap = d1(d1(al, r), r) + 2 / r * d1(al, r)
    adv = be * d1(K, r)
    rhs_plus = al * (KK + 4 * math.pi * (E + Ssum)) + adv
    rhs_minus = al * (KK + 4 * math.pi * (E + Ssum)) - adv
    return dict(ham=(ham_l, ham_r), mom=(mom_l, mom_r), lap=lap, rhs_plus=rhs_plus, rhs_minus=rhs_minus,
                parts=dict(shear=al * KK, mass=al * 4 * math.pi * rho, pressure=al * 4 * math.pi * (E + Ssum - rho), advection=adv),
)


def rel_resid(lhs, rhs, mask):
    scale = np.max(np.abs(rhs[mask])) + np.max(np.abs(lhs[mask]))
    return np.max(np.abs(lhs[mask] - rhs[mask])) / scale


def p1_p2(p):
    p.section("P1. Exact uniform-density star rewritten as a flow v(r) plus a local wave speed c_s(r) (flat space slices)")
    p("Static interior (Schwarzschild 1916): ds^2 = -e^{2 Phi} dT^2 + dr^2/(1 - 2m/r) + r^2 dOmega^2.  New time t = T + f(r) with")
    p("f' = sqrt((B-1)/A) makes space flat; the result is ds^2 = -c_s^2 dt^2 + (dr + v dt)^2 + r^2 dOmega^2 with")
    p("    c_s = e^Phi / sqrt(1 - 2m/r),   v = c_s sqrt(2m/r),   so the Mach number u = v/c_s obeys  r u^2 = 2 G m(r)  EXACTLY.")
    p("Outside: e^Phi = sqrt(1 - 2M/r), so c_s = 1 = c exactly (no change of wave speed outside matter; all of the exterior gravity,")
    p("light bending and precession included, sits in the flow).  Inside: c_s < c.")
    p(f"    {'2GM/Rc^2':>9s} {'c_s(0)/c':>10s} {'c_s(R)/c':>10s} {'u(R)':>7s} {'p_c/rho':>9s}  {'ham. resid':>11s} {'mom. resid':>11s} {'lapse eq. (+adv)':>17s} {'(-adv)':>9s}")
    out = {}
    for C in (0.01, 0.3, 0.6, 0.85):
        s = uniform_star(C)
        cs = constraints(s)
        r = s["r"]
        mask = (r > 0.02) & (np.abs(r - 1) > 0.01) & (r < 2.9)
        hres = rel_resid(*cs["ham"], mask)
        mres = rel_resid(*cs["mom"], mask)
        lres_p = rel_resid(cs["lap"], cs["rhs_plus"], mask)
        lres_m = rel_resid(cs["lap"], cs["rhs_minus"], mask)
        i_R = np.searchsorted(r, 1.0) - 1
        p(f"    {C:9.2f} {s['alpha'][0]:10.5f} {s['alpha'][i_R]:10.5f} {s['u'][i_R]:7.4f} {s['p'][0] / s['rho'][0]:9.4f}  {hres:11.1e} {mres:11.1e} {lres_p:17.1e} {lres_m:9.1e}")
        out[C] = (s, cs)
    p("    Both constraints hold to finite-difference accuracy.  The momentum constraint, identically violated in r58 with c_s = c, is")
    p("    now satisfied: its left side is -(2 v / r) c_s' / c_s^2 (it vanished identically when c_s' = 0), so the GRADIENT OF THE WAVE SPEED is exactly what balances the momentum")
    p("    of matter streaming past the river observers.  In words: matter that refuses to fall with the flow lowers the local wave speed.")
    p("    The stationarity (lapse) equation holds with the '+ v.grad K' sign and fails with the other: its form below is confirmed.")

    p.section("P2. The law the wave speed obeys (GR's lapse equation, read as a medium law) - which terms do the work?")
    p("    lap c_s = c_s [ K_ij K^ij  +  4 pi G (E + S)/c^4 ] + v . grad K")
    p("      K_ij = flow shear (strain rate of the flow / c_s);  E + S -> rho + 3p/c^2 for slow matter;  v.grad K = advection of the flow's")
    p("      expansion rate.  So the wave speed is a potential-like field sourced by (mass + 3 x pressure) AND by the flow's own shear.")
    p("    Term sizes at r = R/2, in units of 4 pi G rho c_s (i.e. the mass term = 1):")
    p(f"    {'2GM/Rc^2':>9s} {'mass':>7s} {'pressure':>9s} {'flow shear':>11s} {'advection':>10s} {'sum':>7s} {'lap c_s':>8s}")
    for C, (s, cs) in out.items():
        r = s["r"]
        i = np.searchsorted(r, 0.5)
        unit = cs["parts"]["mass"][i]
        pr = {k: v[i] / unit for k, v in cs["parts"].items()}
        tot = sum(pr.values())
        p(f"    {C:9.2f} {pr['mass']:7.3f} {pr['pressure']:9.3f} {pr['shear']:11.3f} {pr['advection']:10.3f} {tot:7.3f} {cs['lap'][i] / unit:8.3f}")
    p("    Weak field (2GM/Rc^2 = 0.01): lap c_s = 3 x 4 pi G rho: one part from the mass, TWO parts from the flow's shear.  Outside the")
    p("    star the shear and advection terms cancel exactly, so c_s = c there.  Newtonian limit of the solution:")
    p("    c_s/c - 1 = Phi_N/c^2 + v^2/(2c^2) = -(3/2)(GM/Rc^2)(1 - r^2/R^2) for a uniform star: the dip is the Newtonian potential")
    p("    minus the potential the flow already accounts for (v^2/2 = Gm/r).")
    p("    Check of r58's failure: a particle carried by the flow now feels  a = grad(u^2 c^2/2) - c^2 grad(c_s/c)  =  2 G M r/R^3 - 3 G M r/R^3")
    p("    = -G M r/R^3 = Newton's interior pull (inward).  The outward push of r58 is cancelled by the wave-speed gradient.")
    return out


def tov_family(C, with_pressure=True, n=20001):
    """Uniform density, compactness C.  Phi' = (m + s 4 pi r^3 p)/(r(r-2m)) with s = 1 (GR) or 0 ('clock rate ignores pressure');
    hydrostatic p' = -(rho + p) Phi' in both.  Integrate inward from the surface.  Returns p_c/rho (inf if it diverges) and c_s(0)."""
    R = 1.0
    M = C / 2
    rho = 3 * M / (4 * math.pi)
    s = 1.0 if with_pressure else 0.0

    def rhs(r, y):
        P, Phi = y
        m = M * r ** 3
        dPhi = (m + s * 4 * math.pi * r ** 3 * P) / (r * (r - 2 * m))
        return [-(rho + P) * dPhi, dPhi]

    def blow(r, y):
        return y[0] / rho - 1e8
    blow.terminal = True
    sol = solve_ivp(rhs, (R, 1e-6), [0.0, 0.5 * math.log(1 - C)], rtol=1e-11, atol=1e-14, events=blow, dense_output=True)
    if sol.status == 1:
        return math.inf, 0.0, sol.t_events[0][0]
    Pc, Phic = sol.y[0, -1], sol.y[1, -1]
    return Pc / rho, math.exp(Phic), 0.0


def p3_pressure(p):
    p.section("P3. Does pressure feed the wave-speed field?  The most compact star with and without it")
    p("Same uniform star, same hydrostatic balance dp/dr = -(rho + p) dPhi/dr.  Two versions of the clock-rate law:")
    p("  GR:          Phi' = (m + 4 pi r^3 p) / (r (r - 2m))   (pressure gravitates: source rho + 3p)")
    p("  rho only:    Phi' = m / (r (r - 2m))                   (the medium's clock rate ignores pressure)")
    Cs = np.linspace(0.02, 0.995, 400)
    rows = {}
    for wp in (True, False):
        pc, a0 = [], []
        for C in Cs:
            x, al, _ = tov_family(C, wp)
            pc.append(x)
            a0.append(al)
        rows[wp] = (np.array(pc), np.array(a0))

    def crit(wp):
        f = lambda C: (1e7 - tov_family(C, wp)[0]) if math.isfinite(tov_family(C, wp)[0]) else -1.0
        try:
            return brentq(f, 0.5, 0.99999, xtol=1e-7)
        except ValueError:
            return float("nan")
    c_gr = crit(True)
    c_ro = crit(False)
    p(f"    GR (with pressure):   central pressure -> infinity and central wave speed -> 0 at 2GM/Rc^2 = {c_gr:.5f}  (Buchdahl: 8/9 = {8 / 9:.5f})")
    if math.isnan(c_ro):
        x_, a_, _ = tov_family(0.99999, False)
        p(f"    rho-only clock rate:  no divergence below the horizon; at 2GM/Rc^2 = 0.99999 still p_c/rho = {x_:.1f}, c_s(0)/c = {a_:.4f}")
    else:
        p(f"    rho-only clock rate:  central pressure diverges at 2GM/Rc^2 = {c_ro:.5f}")
    for C in (0.3, 0.6, 0.85):
        x1, a1, _ = tov_family(C, True)
        x2, a2, _ = tov_family(C, False)
        p(f"    2GM/Rc^2 = {C:.2f}:  p_c/rho = {x1:.4f} (GR) vs {x2:.4f} (rho only);  c_s(0)/c = {a1:.4f} vs {a2:.4f}")
    p("    Medium reading: as a star is squeezed, its pressure lowers the central wave speed, which deepens the well, which needs more")
    p("    pressure; at 2GM/Rc^2 = 8/9 the central wave speed reaches ZERO, no signal (no pressure wave) can cross the centre, and nothing")
    p("    can hold the star up.  If the medium ignored pressure there would be no such runaway before the horizon.")
    p("    Data that see the pressure term (established, cited): neutron-star maxima near 2.0-2.3 M_sun (PSR J0740+6620: 2.08 +/- 0.07 M_sun,")
    p("    Fonseca 2021) and the existence of black holes from collapse depend on GR's pressure term; ρ-only theories are not standard.")
    p("    This toy (uniform density) does not compute a maximum MASS, only the compactness limit.")
    return Cs, rows, c_gr, c_ro


def lane_emden(n_poly=3.0):
    def rhs(x, y):
        th, dth = y
        return [dth, -max(th, 0) ** n_poly - 2 * dth / x]
    x0 = 1e-6
    ev = lambda x, y: y[0]
    ev.terminal = True
    sol = solve_ivp(rhs, (x0, 20), [1 - x0 ** 2 / 6, -x0 / 3], events=ev, rtol=1e-11, atol=1e-13, dense_output=True, max_step=0.01)
    x1 = sol.t_events[0][0]
    xs = np.linspace(x0, x1, 20001)
    th, dth = sol.sol(xs)
    return xs, np.clip(th, 0, None), dth, x1


def p4_numbers(p):
    p.section("P4. How deep is the wave-speed dip in real bodies? (weak field: c_s/c - 1 = [Phi_N + G m(r)/r] / c^2)")
    # Sun: n = 3 polytrope (Eddington standard model) [model choice typed]
    xs, th, dth, x1 = lane_emden(3.0)
    mfrac = -xs ** 2 * dth / (-x1 ** 2 * dth[-1])          # m(r)/M
    rfrac = xs / x1
    GM = G0 * M_SUN
    R = R_SUN
    # Phi_N(r) = -GM/R - int_r^R G m(r')/r'^2 dr'
    integrand = mfrac / np.maximum(rfrac, 1e-12) ** 2
    cum = np.concatenate([[0], np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(rfrac))])
    Phi = -(GM / R) * (1 + (cum[-1] - cum))
    dip = (Phi + GM * mfrac / (R * np.maximum(rfrac, 1e-12))) / C0 ** 2
    p(f"    Sun (n = 3 polytrope): c_s/c - 1 at the centre = {dip[0]:.3e};  at r = R/2: {np.interp(0.5, rfrac, dip):.3e};  outside: 0 exactly")
    p(f"         (compare the surface escape-speed^2/c^2 = 2GM/Rc^2 = {2 * GM / (R * C0 ** 2):.3e})")
    bodies = [("Earth (uniform approx.)", 5.972e24, 6.371e6), ("white dwarf Sirius B (uniform approx.)", 1.018 * M_SUN, 0.0084 * R_SUN),
              ("neutron star 1.4 M_sun, 12 km (uniform, exact GR)", 1.4 * M_SUN, 12e3)]
    res = dict(sun=(rfrac, dip))
    for name, M, Rb in bodies:
        C = 2 * G0 * M / (Rb * C0 ** 2)
        if C < 1e-3:
            d0 = -1.5 * G0 * M / (Rb * C0 ** 2)
            p(f"    {name}: 2GM/Rc^2 = {C:.2e},  c_s(0)/c - 1 = {d0:.3e}")
        else:
            s = uniform_star(C)
            p(f"    {name}: 2GM/Rc^2 = {C:.3f},  c_s(0)/c = {s['alpha'][0]:.4f}  (wave speed at the centre {100 * (1 - s['alpha'][0]):.0f}% below c)")
    p("    Is the dip observable as something new?  No: it IS the gravitational time dilation of GR inside matter (e.g. the redshift of")
    p("    light from the solar core, Shapiro delay of neutrinos through the Earth).  It is a new READING, not a new prediction.  A test")
    p("    would come only if the substrate's law differed from GR's lapse equation (e.g. P3's rho-only variant, or lattice anisotropy).")
    return res


def make_fig(out, p3, p4):
    Cs, rows, c_gr, c_ro = p3
    fig, ax = plt.subplots(2, 2, figsize=(12, 9))
    a = ax[0, 0]
    cols = {0.3: S1, 0.6: S2, 0.85: S3}
    for C, col in cols.items():
        s = out[C][0]
        a.plot(s["r"], s["alpha"], color=col, label=f"wave speed c_s/c, 2GM/Rc² = {C}")
        a.plot(s["r"], s["u"], color=col, ls="--", lw=1.3)
    a.axvline(1, color=MUTED, ls=":", lw=1)
    a.set_xlim(0, 3)
    a.set_xlabel("r / R")
    a.set_title("P1: wave speed (solid) and Mach number u = v/c_s (dashed)")
    a.legend(fontsize=8, loc="lower right")

    a = ax[0, 1]
    s, cs = out[0.3]
    r = s["r"]
    m = (r > 0.03) & (r < 2.9) & (np.abs(r - 1) > 0.015)
    unit = 4 * math.pi * s["rho"].max()
    a.plot(r[m], cs["parts"]["mass"][m] / unit, color=S1, label="mass term 4πGρ c_s")
    a.plot(r[m], (cs["parts"]["shear"][m] + cs["parts"]["advection"][m]) / unit, color=S2, label="flow shear + advection")
    a.plot(r[m], cs["parts"]["pressure"][m] / unit, color=S3, label="pressure (+ motion) term")
    a.plot(r[m], cs["lap"][m] / unit, color=INK_2, ls=":", lw=1.6, label="∇² c_s (measured)")
    a.axvline(1, color=MUTED, ls=":", lw=1)
    a.set_xlabel("r / R   (2GM/Rc² = 0.3)")
    a.set_ylabel("in units of 4πGρ")
    a.set_title("P2: what sources the wave-speed field")
    a.legend(fontsize=8)

    a = ax[1, 0]
    gr = np.where(np.isfinite(rows[True][0]), rows[True][1], np.nan)
    a.plot(Cs, gr, color=S1, label="pressure counted (GR)")
    a.plot(Cs, rows[False][1], color=S2, label="clock rate ignores pressure")
    a.axvline(8 / 9, color=MUTED, ls="--", lw=1)
    a.text(8 / 9 - 0.01, 0.85, "8/9", ha="right", color=INK_2, fontsize=9)
    a.set_xlabel("compactness 2GM/Rc²")
    a.set_ylabel("central wave speed c_s(0)/c")
    a.set_title("P3: the centre's wave speed reaches zero at 8/9")
    a.legend(fontsize=8, loc="lower left")
    a.set_ylim(0, 1.02)

    a = ax[1, 1]
    rf, dip = p4["sun"]
    a.plot(rf, dip * 1e6, color=S1, label="Sun (n = 3 polytrope)")
    a.plot([1, 2], [0, 0], color=S1)
    a.set_xlabel("r / R_sun")
    a.set_ylabel("(c_s/c − 1) × 10⁶")
    a.set_title("P4: wave-speed dip inside the Sun; zero outside")
    a.legend(fontsize=8, loc="lower right")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    plt.close(fig)


def main():
    t0 = time.time()
    p = Report(NAME)
    style(plt)
    out = p1_p2(p)
    p3 = p3_pressure(p)
    p4 = p4_numbers(p)
    make_fig(out, p3, p4)
    p.section("Summary")
    p("  With a second field, the local wave speed c_s, the river picture is exact INSIDE matter too: c_s = c outside, c_s < c inside,")
    p("  the Mach number obeys r u^2 = 2Gm, both GR constraints hold, and r58's outward push is cancelled (Newton's interior pull restored).")
    p("  The wave speed obeys a Poisson-type law sourced by (rho + 3p) and by the flow's shear; the pressure part is what makes the central")
    p("  wave speed hit zero at 2GM/Rc^2 = 8/9 (Buchdahl).  All of this is GR rewritten; the substrate reason for this law is still open.")
    p(f"\n(run time {time.time() - t0:.0f} s)")
    p.save()


if __name__ == "__main__":
    main()
