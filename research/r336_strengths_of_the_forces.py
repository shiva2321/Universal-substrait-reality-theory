"""
r336 / E331 -- Why the four forces have the strengths they have: the table, and what a grain coupling would explain.

Part A  The four strengths between two protons, as pure numbers.
Part B  Dimensional transmutation: the proton is 1e-19 of the Planck mass because the strong coupling at the grain is about
        1/53, not because of any small number.  Gravity between protons is (m_p/M_Pl)^2.  How precisely must the grain coupling
        be right?  (cost in bits)
Part C  The same grain coupling gives very different low-energy strengths for different gauge groups (SU(2), SU(3), SU(N), U(1)).
Part D  Electromagnetism's 1/137 as 'the sum of two inverse couplings plus running'.
Part E  What is NOT explained: the weak scale and the electron mass.

Run:  python3 research/r336_strengths_of_the_forces.py       (seconds)
"""
import os
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import G0, MUTED, S1, S2, S3, Report, hbar, c, save_fig, style, planck_mass  # noqa: E402

NAME = "r336_strengths_of_the_forces"

MZ, MPL = 91.1876, 1.220890e19
MT, MB, MC = 172.5, 4.18, 1.27
MP_GEV = 0.9382720813
GF = 1.1663788e-5          # GeV^-2
VEV = 246.22               # GeV
ME_GEV = 0.51099895069e-3
ALPHA = 1 / 137.035999177
ALS_MZ = 0.1180


def b0(nf):
    return 11 - 2 * nf / 3


def b1_(nf):
    return 102 - 38 * nf / 3


def rhs_a(t, y, nf):
    a = y[0] / (4 * np.pi)                      # y = alpha_s ; a = alpha_s/(4 pi)
    return [-2 * (b0(nf) * a ** 2 + b1_(nf) * a ** 3) * 4 * np.pi]


def run_alpha(a_start, mu_from, mu_to, nf):
    """two-loop alpha_s from mu_from to mu_to with fixed nf (continuous matching at thresholds)"""
    s = solve_ivp(rhs_a, (np.log(mu_from), np.log(mu_to)), [a_start], args=(nf,), rtol=1e-11, atol=1e-13)
    return s.y[0, -1]


def run_chain(a_start, mu_from, mu_to):
    """alpha_s from mu_from down to mu_to through the flavour thresholds; returns alpha_s(mu_to)"""
    a = a_start
    mu = mu_from
    for thr, nf in ((MT, 6), (MB, 5), (MC, 4), (0.0, 3)):
        # segment with nf active between mu and max(thr, mu_to)
        lo = max(thr, mu_to)
        if mu > lo and not (mu < thr and nf > 3 and False):
            if mu <= thr and thr > 0:
                continue
            a = run_alpha(a, mu, lo, nf)
            mu = lo
        if mu <= mu_to:
            break
    return a


def alpha_s_from_grain(inv_ag, mu_to):
    """start with 1/alpha_3 = inv_ag at M_Pl (6 flavours), run down (QCD only, two loops)"""
    a = 1.0 / inv_ag
    mu = MPL
    nfs = ((MT, 6), (MB, 5), (MC, 4), (0.0, 3))
    for thr, nf in nfs:
        lo = max(thr, mu_to)
        if lo >= mu:
            continue
        # integrate with event for blow-up
        def ev(t, y, nf):
            return 1.0 / max(y[0], 1e-12) - 0.01
        ev.terminal = True
        s = solve_ivp(rhs_a, (np.log(mu), np.log(lo)), [a], args=(nf,), rtol=1e-11, atol=1e-13, events=ev)
        if s.status == 1:
            return np.inf
        a = s.y[0, -1]
        mu = lo
        if mu <= mu_to:
            break
    return a


def mu_alpha_one(inv_ag):
    """scale (GeV) where alpha_s = 1 (three flavours, two loops), starting from 1/alpha_s = inv_ag at M_Pl"""
    a = 1.0 / inv_ag
    mu = MPL
    for thr, nf in ((MT, 6), (MB, 5), (MC, 4), (0.0, 3)):
        lo = thr if thr > 0 else 1e-3

        def ev(t, y, nf):
            return y[0] - 1.0
        ev.terminal = True
        ev.direction = 1
        s = solve_ivp(rhs_a, (np.log(mu), np.log(max(lo, 1e-3))), [a], args=(nf,), rtol=1e-11, atol=1e-13, events=ev)
        if s.status == 1:
            return float(np.exp(s.t[-1]))
        a = s.y[0, -1]
        mu = max(lo, 1e-3)
    return np.nan


def main():
    import matplotlib.pyplot as plt
    style(plt)
    rep = Report(NAME)
    rep.section("r336 / E331  Why the four forces have the strengths they have")

    # ------------------------------------------------------------------ A
    mP = planck_mass()[0]
    mp_kg = 1.67262192595e-27
    grav = G0 * mp_kg ** 2 / (hbar * c)
    weak = GF * MP_GEV ** 2
    # strong coupling near the proton scale from the measured alpha_s(M_Z) (two-loop QCD, thresholds)
    a = ALS_MZ
    mu = MZ
    for thr, nf in ((MB, 5), (MC, 4), (0.0, 3)):
        lo = max(thr, 1.0)
        if mu > lo:
            a = run_alpha(a, mu, lo, nf)
            mu = lo
    a_1gev = a
    a2 = ALS_MZ
    mu = MZ
    for thr, nf in ((MB, 5), (MC, 4), (0.0, 3)):
        lo = max(thr, 2.0)
        if mu > lo:
            a2 = run_alpha(a2, mu, lo, nf)
            mu = lo
    rep("A. the four strengths between two protons (dimensionless, same units for all)")
    rep("   strong : alpha_s at 1 GeV (two-loop run from M_Z; not trustworthy this low) = %.2f; at 2 GeV = %.3f  -> of order 1" % (a_1gev, a2))
    rep("   EM     : alpha = 1/137.036 = %.4e" % ALPHA)
    rep("   weak   : G_F m_p^2 = %.3e   (= pi alpha_W/(sqrt2) (m_p/M_W)^2 ~ (m_p/v)^2 up to a number of order 1; (m_p/v)^2 = %.2e)" %
        (weak, (MP_GEV / VEV) ** 2))
    rep("   gravity: G m_p^2/(hbar c) = %.3e  = (m_p/M_Pl)^2 = %.3e" % (grav, (MP_GEV / MPL) ** 2))
    rep("   ratios to EM:  strong/EM = %.0f, weak/EM = %.1e, gravity/EM = %.1e" % (a_1gev / ALPHA, weak / ALPHA, grav / ALPHA))
    rep("   Two of the four numbers are not couplings at all: the weak force is weak at the proton scale because the Higgs value v is 262")
    rep("   times the proton mass (alpha_W itself is 1/30, bigger than alpha), and gravity is weak because the proton is 1e-19 of the Planck mass.")

    # ------------------------------------------------------------------ B
    rep("")
    rep("B. dimensional transmutation: how a grain coupling sets the proton mass and with it gravity's strength")
    # calibrate: QCD-only two-loop run from the grain reproduces alpha_s(M_Z) = 0.1180?
    def f(inv):
        return alpha_s_from_grain(inv, MZ) - ALS_MZ
    inv_cal = brentq(f, 45, 60)
    rep("   QCD-only two-loop run: 1/alpha_3 at M_Pl that gives alpha_s(M_Z) = %.4f is %.2f   (r335 with the full two-loop SM gave 52.90)" %
        (ALS_MZ, inv_cal))
    mu1_ref = mu_alpha_one(inv_cal)
    rep("   scale where alpha_s reaches 1 (nf = 3, two loops): mu_1 = %.3f GeV for that start; m_p/mu_1 = %.2f (I assume this ratio stays fixed)" %
        (mu1_ref, MP_GEV / mu1_ref))
    rep("   mu_1/M_Pl = %.2e ;  ln(M_Pl/mu_1) = %.1f ;  one-loop estimate (2 pi/b0) (1/alpha_3(M_Pl) - 1) with b0 = 7: %.1f" %
        (mu1_ref / MPL, np.log(MPL / mu1_ref), 2 * np.pi / 7 * (inv_cal - 1)))
    invs = np.linspace(40, 75, 141)
    mu1 = np.array([mu_alpha_one(v) for v in invs])
    mp_pred = MP_GEV * mu1 / mu1_ref
    g_pred = (mp_pred / MPL) ** 2
    rep("   proton mass and gravity's strength as the grain coupling changes (m_p = %.4f GeV x mu_1/mu_1(ref)):" % MP_GEV)
    rep("     1/alpha_3(M_Pl)    m_p (GeV)         G m_p^2/(hbar c)")
    for v in (45, 48, 50, 52, inv_cal, 54, 56, 58, 60):
        vv = mu_alpha_one(v)
        mpv = MP_GEV * vv / mu1_ref
        rep("     %6.2f            %10.3e        %10.3e" % (v, mpv, (mpv / MPL) ** 2))
    dln = np.gradient(np.log(mu1), invs)
    k0 = np.argmin(abs(invs - inv_cal))
    rep("   sensitivity: d ln(m_p)/d(1/alpha_3) = %.3f per unit, i.e. 1 %% in 1/alpha_3 moves m_p by a factor %.2f and gravity's strength by %.2f" %
        (dln[k0], np.exp(-dln[k0] * inv_cal * 0.01), np.exp(-2 * dln[k0] * inv_cal * 0.01)))
    rep("   how precisely must the grain coupling be right to land gravity's strength within a given number of orders of magnitude?")
    rep("   (prior: 1/alpha_G log-uniform over 20..100, a factor 5 wide)")
    rep("     tolerance on G m_p^2/(hbar c)    allowed range of 1/alpha_3    fraction of the prior    bits")
    for orders in (0.5, 1, 2, 3):
        # need |log10(g/g_ref)| <= orders
        glog = np.log10(g_pred / (MP_GEV / MPL) ** 2)
        ok = np.abs(glog) <= orders
        lo = invs[ok].min() if ok.any() else np.nan
        hi = invs[ok].max() if ok.any() else np.nan
        # extend by interpolation beyond the scanned range if all points ok
        width = np.log(hi / lo)
        frac = width / np.log(5)
        rep("     within %4.1f orders             %6.1f ... %6.1f              %6.3f               %4.1f" %
            (orders, lo, hi, frac, -np.log2(min(frac, 1.0))))
    rep("   -> gravity's 38-order smallness costs the grain coupling being right to about 3 percent (about 5 bits), because the")
    rep("      exponent is 2 pi/(7 alpha_G): a weak but unremarkable coupling at the grain gives a huge hierarchy.")

    # ------------------------------------------------------------------ C
    rep("")
    rep("C. the same grain coupling, different groups: where does each confine (alpha -> 1)?   (one loop: the exponent is good to about +-2, i.e. Lambda to a factor 8)")
    inv_g = inv_cal
    rep("   take the same 1/alpha = %.1f at M_Pl for every group" % inv_g)
    rows = [("SU(3), 6 flavours (b=7)", 7.0), ("SU(2) with SM matter and Higgs (b=19/6)", 19 / 6), ("pure SU(2) (b=22/3)", 22 / 3),
            ("SU(4), 6 flavours (b=(44-12)/3)", (44 - 12) / 3), ("SU(5), 6 flavours (b=(55-12)/3)", (55 - 12) / 3),
            ("SU(6), 6 flavours (b=(66-12)/3)", (66 - 12) / 3)]
    rep("     group                                        ln(M_Pl/Lambda)   Lambda (GeV)      length hbar c/Lambda")
    for lab, bb in rows:
        ln = 2 * np.pi / bb * (inv_g - 1)
        lam = MPL * np.exp(-ln)
        length = 1.97327e-16 / lam      # metres, hbar c = 1.97e-16 GeV m
        rep("     %-44s %8.1f        %10.2e     %10.2e m" % (lab, ln, lam, length))
    rep("   U(1)_Y with the SM matter (b = -41/6 going up): 1/alpha_Y = %.1f at M_Pl falls to 0 (Landau pole) at ln(mu/M_Pl) = %.1f, i.e. %.1e GeV" %
        (52.8, 2 * np.pi / (41 / 6) * 52.8, MPL * np.exp(2 * np.pi / (41 / 6) * 52.8)))
    rep("   -> with one grain coupling, the group with the largest b confines highest: SU(3) lands at the proton scale, a would-be SU(4) at")
    rep("      hundreds of TeV, SU(2) so low (1e-20 GeV scale) that its confinement never happens, U(1) never. So the ORDER strong > weak > EM at")
    rep("      low energy follows from group theory (b = 7, 19/6, 41/6 with opposite sign); the chosen group, SU(3), is not derived:")
    rep("      for each SU(N) a different grain coupling would also land at 0.2 GeV:")
    for N in (2, 3, 4, 5, 6):
        bb = (11 * N - 12) / 3
        inv_needed = bb / (2 * np.pi) * np.log(MPL / 0.2) + 1
        rep("        SU(%d): needs 1/alpha = %.1f at the grain  (b = %.2f)" % (N, inv_needed, bb))

    # ------------------------------------------------------------------ D
    rep("")
    rep("D. electromagnetism's 1/137 as a sum of two inverse couplings plus running  (two-loop SM numbers from r335)")
    aY, a2 = 55.08, 49.15           # 1/alpha_Y and 1/alpha_2 at M_Pl (r335, standard normalisation)
    rep("   e^2 = g^2 g'^2/(g^2 + g'^2)  =>  1/alpha_em = 1/alpha_2 + 1/alpha_Y  (exact, tree level)")
    rep("   at M_Pl: 1/alpha_em = %.2f + %.2f = %.2f" % (a2, aY, a2 + aY))
    rep("   at M_Z : 1/alpha_em = 29.59 + 98.4 = 127.95 (measured), i.e. running from the grain to M_Z adds %.1f" % (127.95 - (a2 + aY)))
    rep("   at 0   : 137.036, running from M_Z (light fermion loops) adds %.1f" % (137.036 - 127.95))
    rep("   share of 1/alpha_em(0) that is already there at the grain: %.0f %%" % (100 * (a2 + aY) / 137.036))
    rep("   So 1/137 = (about 2 x 1/53) + %.0f of running.  EM is weaker than each of its two 'parents' by a factor of 2 because it is the" % (137.036 - (a2 + aY)))
    rep("   combination g g'/sqrt(g^2+g'^2); 'why 1/137' becomes 'why are the two parents about 1/53'.")

    # ------------------------------------------------------------------ E
    rep("")
    rep("E. what this does NOT explain (numbers)")
    rep("   ln(M_Pl/m_p) = %.1f (explained in B by 1/alpha_3 = %.0f), ln(M_Pl/v) = %.1f (not explained), ln(M_Pl/m_e) = %.1f, ln(1/y_e) = %.1f (y_e = sqrt2 m_e/v)" %
        (np.log(MPL / MP_GEV), inv_cal, np.log(MPL / VEV), np.log(MPL / ME_GEV), -np.log(np.sqrt(2) * ME_GEV / VEV)))
    rep("   weak-force weakness at the proton scale = (m_p/v)^2 needs v/M_Pl = %.1e; if v came from a transmutation with the same grain coupling it would need" % (VEV / MPL))
    rep("   a b = 2 pi (1/alpha)/ln(M_Pl/v) = %.1f.  Group-theory values b = (11 N - 2 n_f)/3 are spaced by 2/3 (SU(3): 7, 7.67, 8.33, 9, ...), so any target is" %
        (2 * np.pi * inv_cal / np.log(MPL / VEV)))
    rep("   within 0.33 of one of them: SU(3) with 4 flavours (8.33) would 'fit' to 4 percent and mean nothing. No test is possible here.")
    rep("   Gravity between electrons: G m_e^2/(hbar c) = %.2e = (m_e/M_Pl)^2; it needs the electron's small y_e on top (E260-E275: not explained)." %
        ((ME_GEV / MPL) ** 2))
    rep.save()

    # ------------------------------------------------------------------ figure
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.5))
    a_ = ax[0]
    names = ["strong\n(1 GeV)", "EM", "weak\n($G_F m_p^2$)", "gravity\n($G m_p^2$)"]
    vals = [a_1gev, ALPHA, weak, grav]
    a_.bar(range(4), np.log10(vals), color=[S1, S2, S3, MUTED], bottom=0)
    a_.set_xticks(range(4)); a_.set_xticklabels(names)
    a_.set_ylabel("log$_{10}$ of the strength between two protons")
    for i, v in enumerate(vals):
        a_.text(i, np.log10(v) - 1.5, "%.1e" % v, ha="center", va="top", color=INK_TEXT, fontsize=9)
    a_.set_ylim(-46, 1.5)
    a_.set_title("Four strengths between two protons")
    a_ = ax[1]
    a_.plot(invs, np.log10(g_pred), color=S1)
    a_.axhline(np.log10((MP_GEV / MPL) ** 2), color=MUTED, ls="--")
    a_.axvline(inv_cal, color=MUTED, ls=":")
    a_.set_xlabel("1/$\\alpha_3$ at the grain"); a_.set_ylabel("log$_{10}$ gravity strength between protons")
    a_.set_title("38 orders of gravity's weakness ride on a 3 percent coupling")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


INK_TEXT = "#0b0b0b"

if __name__ == "__main__":
    main()
