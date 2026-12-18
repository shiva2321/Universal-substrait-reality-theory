"""
r205 / E200 -- Can the medium itself cancel the vacuum energy, and what dark energy is left?

The problem (Shivam's list: "the cosmological constant / dark energy"): a substrate with a
Planck-scale cutoff has a vacuum energy near the Planck density, 122 orders above what is seen.

The medium-style answer (Volovik's "q-theory", Klinkhamer & Volovik 2008): the vacuum is a
self-sustained liquid. Its energy density is eps(q) - mu q (q = a conserved 'vacuum charge',
a four-form field F; mu = its chemical potential). In equilibrium at zero external pressure
(Gibbs-Duhem: P = -rho_vac = 0) the vacuum energy that GRAVITATES is exactly zero, whatever
constant is added to eps. A universe that is disturbed from equilibrium then relaxes.

This script
  A. measures the size of the problem (naive vacuum energy vs observed).
  B. checks that the equations of Klinkhamer & Volovik (arXiv:0806.2805) are self-consistent
     (Friedmann, acceleration and vacuum equations agree) with sympy,
  C. integrates them from a Planck-size disturbance and measures how the vacuum energy relaxes,
     its average equation of state (via the deceleration parameter), and its share of the total,
  D. adds a huge bare constant Delta to eps (with the self-sustained mu) and checks nothing changes,
  E. compares with the measured deceleration parameter.

Inputs typed in by hand: the quartic eps(F) of the paper, the 'variable gravitational coupling'
G^-1 = s|F| (that is what makes the vacuum relax), and the initial disturbance (y0 = 0.3).
Nothing is tuned to a target.

Run:  python3 research/r205_self_tuning_vacuum.py        (about 1 min)
"""
import os
import sys

import numpy as np
import sympy as smp
from scipy.integrate import solve_ivp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import G0, MUTED, S1, S2, S3, Report, c, hbar, save_fig, style  # noqa: E402

NAME = "r205_self_tuning_vacuum"


# ---------------------------------------------------------------- B. symbolic consistency check
def check_equations(rep):
    t = smp.symbols("t")
    H = smp.Function("H")(t)
    Gi = smp.Function("Gi")(t)            # 1/G(t)
    rV = smp.Function("rV")(t)
    rM = smp.Function("rM")(t)
    PM = smp.Symbol("PM")
    # paper's equations, c = hbar = 1:
    friedmann = smp.Eq(Gi * H ** 2 + H * Gi.diff(t), smp.Rational(8, 3) * smp.pi * (rV + rM))
    vac = smp.Eq(rV.diff(t), smp.Rational(3, 8) / smp.pi * Gi.diff(t) * (H.diff(t) + 2 * H ** 2))
    mat = smp.Eq(rM.diff(t), -3 * H * (rM + PM))
    # d/dt Friedmann, using the vacuum and matter equations
    d = friedmann.lhs.diff(t) - friedmann.rhs.diff(t)
    d = d.subs({rV.diff(t): vac.rhs, rM.diff(t): mat.rhs})
    # acceleration equation of the paper, multiplied by Gi:  2 Gi Hdot + 3 Gi H^2 = -8 pi Ptot - 2 H Gidot - Gidotdot
    # with Ptot = PM - rV and Gi H^2 from Friedmann
    acc = (2 * Gi * H.diff(t) + 3 * Gi * H ** 2 + 8 * smp.pi * (PM - rV) + 2 * H * Gi.diff(t) + Gi.diff(t, 2))
    GiH2 = smp.Rational(8, 3) * smp.pi * (rV + rM) - H * Gi.diff(t)
    acc = acc.subs(Gi * H ** 2, GiH2)
    acc = smp.simplify(acc)
    d = smp.simplify(d)
    # the two should be proportional with factor -H  (d = H * acc  up to sign)
    ratio = smp.simplify(d / acc) if acc != 0 else None
    rep("B. symbolic check of the paper's equations:")
    rep("   d/dt(Friedmann) after using vacuum+matter equations  =", d)
    rep("   acceleration equation residual                       =", acc)
    rep("   their ratio simplifies to                            =", ratio)
    ok = (ratio is not None) and smp.simplify(ratio - H) == 0 or (ratio is not None and smp.simplify(ratio + H) == 0)
    rep("   => the three equations are mutually consistent (ratio = +-H): %s" % ("YES" if ok else "NO"))
    # scalar equation of the vacuum variable from the action:  d eps/dF - mu = (3 s / 8 pi) R/6 * ...
    return ok


# ---------------------------------------------------------------- C. dimensionless dynamics
def rV_of_y(y):
    return 0.5 * y ** 2 + (2.0 / 3.0) * y ** 3 + y ** 4 / 6.0


def drV_dy(y):
    return y + 2.0 * y ** 2 + (2.0 / 3.0) * y ** 3


def rhs(tau, s, w):
    y, h, rM, lna = s
    hd = drV_dy(y) - 2 * h * h
    yd = (rV_of_y(y) + rM - (1 + y) * h * h) / h
    rMd = -3 * h * (1 + w) * rM
    return [yd, hd, rMd, h]


def run_model(w, y0=0.3, h0=1.0, tau_end=3000.0, rM0=None):
    """Initial data with yd = 0 (Friedmann at t0): r_M0 = (1+y0) h0^2 - r_V(y0),
    so the only disturbance is y0 itself."""
    if rM0 is None:
        rM0 = (1 + y0) * h0 ** 2 - rV_of_y(y0)
    sol = solve_ivp(rhs, (0.0, tau_end), [y0, h0, rM0, 0.0], args=(w,), method="DOP853",
                    rtol=1e-12, atol=1e-15, dense_output=True)
    return sol


def window_average(tau, q, lo, hi):
    m = (tau >= lo) & (tau < hi)
    return np.trapezoid(q[m], tau[m]) / (tau[m][-1] - tau[m][0])


# ---------------------------------------------------------------- D. shift by a bare constant
def run_shifted(Delta, tau_end=300.0, w=0.0):
    """General (dimensionful) q-theory, units s = 8 pi/3, chi = F0 = 1:
       H' = eps'(F) - mu - 2 H^2 ;  F' = (rho_tot)/H - F H^2 ; rho_M' = -3H(1+w) rho_M."""
    Feq2 = (1 + np.sqrt(1 + 8 * Delta)) / 2.0
    Feq = np.sqrt(Feq2)
    mu = -Feq + (2.0 / 3.0) * Feq ** 3
    eps = lambda F: 0.5 * (-F ** 2 + F ** 4 / 3.0) + Delta
    epsp = lambda F: -F + (2.0 / 3.0) * F ** 3
    rho_V = lambda F: eps(F) - mu * F

    def f(tau, s):
        F, H, rM, lna = s
        Hd = epsp(F) - mu - 2 * H * H
        Fd = (rho_V(F) + rM) / H - F * H * H
        return [Fd, Hd, -3 * H * (1 + w) * rM, H]
    F0 = 1.3 * Feq
    sol = solve_ivp(f, (0, tau_end), [F0, 1.0, 0.5, 0.0], method="DOP853", rtol=1e-11, atol=1e-13, dense_output=True)
    tau = np.linspace(2, tau_end, 60000)
    S = sol.sol(tau)
    rv = rho_V(S[0])
    return Feq, mu, rho_V(F0), tau, rv, S[0], S[1], sol.success


def main():
    import matplotlib.pyplot as plt
    style(plt)
    rep = Report(NAME)
    rep.section("r205 / E200  Self-tuning vacuum (q-theory): what the medium can do about Lambda")

    # --- A. size of the problem
    H0 = 67.36e3 / 3.0856775814913673e22          # s^-1 (Planck 2018)
    OL = 0.6847
    rho_crit = 3 * H0 ** 2 / (8 * np.pi * G0)                  # kg/m^3
    rho_L = OL * rho_crit * c ** 2                              # J/m^3
    rho_P = c ** 7 / (hbar * G0 ** 2)                           # J/m^3 (Planck energy density)
    lP = np.sqrt(hbar * G0 / c ** 3)
    t_P = lP / c
    t_now = 13.797e9 * 3.15576e7
    rep("A. the size of the problem")
    rep("   observed dark-energy density (Planck 2018, H0=67.36, OmegaL=0.6847): %.3e J/m^3" % rho_L)
    rep("   Planck energy density c^7/(hbar G^2):                               %.3e J/m^3" % rho_P)
    rep("   ratio: 10^%.1f" % np.log10(rho_P / rho_L))
    for a_over_lP, nf in ((3.15, 1), (3.15, 100)):
        r = nf * hbar * c / (a_over_lP * lP) ** 4 / rho_L
        rep("   one cell-size cutoff a = %.2f lP, %3d fields (hbar c / a^4 each): 10^%.1f above observed" % (a_over_lP, nf, np.log10(r)))
    est = rho_P * (t_P / t_now) ** 2
    rep("   'age' estimate used in the paper: rho_P (t_P/t_now)^2 = %.2e J/m^3  = %.2f x observed" % (est, est / rho_L))
    rep("   (and rho_crit c^2 = %.2e J/m^3; the estimate is just the critical density up to a number of order one)" % (rho_crit * c ** 2))

    # --- B
    rep("")
    ok = check_equations(rep)

    # --- C
    rep("")
    rep("C. relaxation of the vacuum energy after a disturbance y0 (dimensionless units, tau = 1 is about one Planck time)")
    rep("   initial data have y_dot = 0, so y0 is the only disturbance (y0 = 0.3 is a Planck-size one).")
    out = {}
    for w, lab in ((0.0, "dust"), (1.0 / 3.0, "radiation")):
        sol = run_model(w, y0=0.3)
        tau = np.linspace(20, sol.t[-1], 200001)
        y, h, rM, lna = sol.sol(tau)
        rv = rV_of_y(y)
        crit = (1 + y) * h ** 2                        # critical density in the same units
        rep("   matter type: %s   (y0 = 0.3)" % lab)
        fr = []
        for lo, hi in [(100, 300), (300, 900), (900, 2700)]:
            avr = window_average(tau, rv, lo, hi)
            avh = window_average(tau, h, lo, hi)
            avc = window_average(tau, crit, lo, hi)
            rmt = window_average(tau, rM, lo, hi)
            tm = 0.5 * (lo + hi)
            fr.append((tm, rmt / avc))
            rep("     tau in [%4d,%4d): <r_V> tau^2 = %.4f  <h> tau = %.4f  <r_V>/<crit> = %.3f  <r_M>/<crit> = %.2e" % (
                lo, hi, avr * tm ** 2, avh * tm, avr / avc, rmt / avc))
        m = (tau >= 500) & (tau <= 2900)
        p = np.polyfit(np.log(tau[m]), lna[m], 1)[0]
        rep("     ln a vs ln tau slope = %.4f  ->  q = 1/p - 1 = %.3f   (matter: +0.5, radiation: +1, de Sitter: -1)" % (p, 1 / p - 1))
        out[lab] = (tau, rv, y, h, rM, lna, p, fr)
    fr = out["radiation"][7]
    sl = np.log(fr[2][1] / fr[0][1]) / np.log(fr[2][0] / fr[0][0])
    rep("   radiation share of the total fades as tau^%.2f (expect -2/3 once the vacuum has taken over)." % sl)
    tau_bbn = 1.0 / (5.391e-44)            # 1 s in Planck times
    rep("   radiation share fell from %.2f to %.2f over tau = 200..1800 and is still falling (it keeps falling at least this fast)." % (fr[0][1], fr[2][1]))
    rep("   [extrapolation of that exponent to BBN, t = 1 s] radiation would be <= %.0e of the critical density there: no radiation era, no standard BBN." % (
        fr[2][1] * (tau_bbn / fr[2][0]) ** sl))

    rep("")
    rep("   How big must the disturbance be? Radiation era, scan of y0 (ratio R = <r_V>/<r_M> at tau in [900,2700)):")
    rep("     y0        R(tau~1600)      R/y0^2     R(tau 900-2700)/R(tau 100-300)  (expect (1600/200)^0.5 = 2.83)")
    Rs, y0s = [], [0.3, 0.1, 0.03, 0.01, 0.003, 0.001]
    for y0 in y0s:
        sol = run_model(1.0 / 3.0, y0=y0, tau_end=2700.0)
        tau = np.linspace(20, 2700, 300001)
        y, h, rM, lna = sol.sol(tau)
        rv = rV_of_y(y)
        R1 = window_average(tau, rv, 900, 2700) / window_average(tau, rM, 900, 2700)
        R0 = window_average(tau, rv, 100, 300) / window_average(tau, rM, 100, 300)
        Rs.append(R1)
        rep("     %-8g  %.4e      %.4f        %.3f" % (y0, R1, R1 / y0 ** 2, R1 / R0))
    Rs = np.array(Rs)
    ps = np.polyfit(np.log(y0s[2:]), np.log(Rs[2:]), 1)[0]
    K = np.mean(Rs[2:] / np.array(y0s[2:]) ** 2) / np.sqrt(1600.0)
    rep("   small-y0 scaling: R ~ y0^%.2f  (linear theory: y0^2);  R = K y0^2 tau^(1/2),  K = %.3e" % (ps, K))
    # a / a_P ~ T_P / T ; equality T_eq ~ 0.80 eV
    T_P = 1.416784e32
    T_eq = 0.80 * 11604.5
    a_eq = T_P / T_eq
    tau_eq = a_eq ** 2
    y0_need = 1.0 / np.sqrt(K * np.sqrt(tau_eq))
    rep("   [extrapolation using R grows like a ~ tau^(1/2) in the radiation era] for the vacuum to be comparable with matter")
    rep("   at equality (a_eq/a_Planck = %.1e) the initial disturbance must be y0 ~ %.1e; i.e. its energy ~ y0^2/2 = %.0e of the Planck value." % (
        a_eq, y0_need, 0.5 * y0_need ** 2))
    rep("   => the 10^-122 tuning is replaced by an initial amplitude y0 ~ %.0e (energy %.0e of Planck) AND the result is dust, not dark energy." % (y0_need, 0.5 * y0_need ** 2))

    # --- D
    rep("")
    rep("D. add a big bare constant Delta to eps(F) (units: depth of the vacuum potential), self-sustained mu each time:")
    rep("     Delta   F_eq    mu      initial rho_V   late <rho_V>/<rho_crit> (tau 100-300)")
    Dres = {}
    for Delta in (0.0, 1.0, 10.0, 100.0, 1000.0):
        Feq, mu, rv0, tau, rv, Fs, Hs, okk = run_shifted(Delta)
        m = (tau >= 100) & (tau <= 300)
        frac = window_average(tau, rv, 100, 300) / window_average(tau, Fs * Hs ** 2, 100, 300)
        rep("   %7.0f  %6.3f  %7.2f  %12.4g    %.4f   (ok=%s)" % (Delta, Feq, mu, rv0, frac, okk))
        Dres[Delta] = (tau, rv, Fs, Hs)
    rep("   => the bare constant is absorbed by mu and by where the vacuum sits; after relaxation the vacuum is a fixed")
    rep("      fraction of the critical density that settles (0.0048 for Delta >= 100): a big bare constant does not matter.")
    rep("   BUT: 'self-sustained mu' (P = 0 at zero external pressure) is an ASSUMPTION about the medium,")
    rep("   not something this model derives. For any other mu the vacuum sits at rho_V != 0 and gives de Sitter.")

    # --- E. compare with measurements
    rep("")
    rep("E. against measurements")
    Om = (0.3027, 0.0036)          # DESI DR2 + CMB, flat LCDM (arXiv:2503.14738 Table V)
    q0 = Om[0] / 2 - (1 - Om[0])
    rep("   measured deceleration (flat LCDM, DESI DR2 + CMB, Omega_m = 0.3027 +- 0.0036): q0 = %.3f (conservative error 0.05)" % q0)
    qm = 1.0 / out["dust"][6] - 1
    rep("   q-theory with variable G, oscillation-averaged: q = %.3f  -> acceleration is not produced (%.0f sigma at +-0.1)." % (qm, abs(qm - q0) / 0.1))
    rep("   Verdict: the self-tuning vacuum removes the 10^122 problem (given a self-sustained mu), and any leftover")
    rep("   vacuum energy decays as 1/t^2. But it behaves like DUST on average, so it is NOT dark energy. A Planck-size")
    rep("   disturbance also swamps the radiation era; avoiding that needs an initial amplitude y0 ~ %.0e (extrapolated)." % y0_need)
    rep("   Observed acceleration is untouched and unexplained.")
    rep.save()

    # --- figure
    fig, ax = plt.subplots(1, 3, figsize=(14.5, 4.4))
    a = ax[0]
    v1 = np.log10(hbar * c / (3.15 * lP) ** 4 / rho_L)
    v2 = np.log10(100 * hbar * c / (3.15 * lP) ** 4 / rho_L)
    a.bar([0, 1], [v1, v2], color=S2, width=0.6)
    a.bar([2], [0.2], color=S1, width=0.6)
    a.bar([3], [0.2], color=S3, width=0.6)
    a.set_xticks(range(4))
    a.set_xticklabels(["naive vacuum\n1 field, 3.15 lP", "naive vacuum\n100 fields", "measured\ndark energy", "q-theory at\nequilibrium (P=0)"], fontsize=7.5)
    a.text(0, v1 - 12, "10$^{%.0f}$" % v1, ha="center", fontsize=10, color="white")
    a.text(1, v2 - 12, "10$^{%.0f}$" % v2, ha="center", fontsize=10, color="white")
    a.text(2, 6, "1", ha="center", fontsize=9, color=S1)
    a.text(3, 6, "0 if P = 0\nis assumed", ha="center", fontsize=8, color=S3)
    a.set_ylim(0, 135)
    a.set_ylabel("log10( vacuum energy / measured dark energy )")
    a.set_title("The 122-order problem")
    a = ax[1]
    tau, rv, y, h, rM, lna, p, fr = out["dust"]
    xs = np.logspace(np.log10(30), np.log10(2800), 40)
    avg = np.array([window_average(tau, rv, x * 0.85, x * 1.15) for x in xs])
    mm = tau < 2900
    a.loglog(tau[mm][::40], np.maximum(rv[mm][::40], 1e-12), color=MUTED, lw=0.5, alpha=0.6, label="instantaneous")
    a.loglog(xs, avg, color=S1, lw=2.2, label="average over a few oscillations")
    a.loglog(xs, avg[0] * (xs[0] / xs) ** 2, color=S2, ls="--", lw=1.4, label="1/time$^2$ (slope -2)")
    a.set_ylim(1e-8, 1e-1)
    a.set_xlabel("time (Planck units)"); a.set_ylabel("vacuum energy density (Planck units)")
    a.set_title("After a disturbance the vacuum energy falls as 1/t$^2$")
    a.legend(fontsize=8, loc="lower left")
    a = ax[2]
    for Delta, col in ((0.0, S1), (10.0, S2), (1000.0, S3)):
        tau_, rv_, F_, H_ = Dres[Delta]
        xs2 = np.linspace(30, 280, 40)
        fr_ = np.array([window_average(tau_, rv_, x - 12, x + 12) / window_average(tau_, F_ * H_ ** 2, x - 12, x + 12) for x in xs2])
        a.plot(xs2, fr_, color=col, lw=2, label="bare constant $\\Delta$ = %g" % Delta)
    a.set_xlabel("time (Planck units)"); a.set_ylabel("vacuum energy / critical density")
    a.set_title("Big bare constants approach the same share")
    a.legend(fontsize=8, loc="upper right")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
