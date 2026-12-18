"""
r335 / E330 -- The three measured gauge couplings, run up to the grain scale.

Question: if the medium has one grain scale (taken as the Planck scale), what do the three
couplings of the Standard Model look like THERE, and do they meet?  This is the cleanest
"derive rather than fit" test for the strengths of the forces: a derivation of one grain
coupling alpha_G would fix all three low-energy couplings (and sin^2 theta_W) if they started equal.

Method: Standard Model gauge couplings at two loops (Machacek-Vaughn) with the top Yukawa
(one-loop running of y_t), GUT-normalised hypercharge g1^2 = (5/3) g'^2, started at mu = M_Z from
PDG-style inputs.  Monte Carlo over the input errors.  Top and Higgs thresholds are neglected
(checked below to move alpha^-1 at the grain by less than 0.1).

Run:  python3 research/r335_couplings_at_the_grain.py      (about 1 minute)
"""
import os
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r335_couplings_at_the_grain"

MZ = 91.1876
MPL = 1.220890e19           # GeV, Planck mass (not reduced)
MPL_RED = 2.435e18

# inputs (PDG 2022/2024, MS-bar at M_Z); errors are one sigma
INP = dict(ainv=(127.951, 0.009), s2w=(0.23122, 0.00004), als=(0.1180, 0.0009), yt=(0.95, 0.02))

b1 = np.array([41 / 10, -19 / 6, -7.0])
B2 = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12.0], [11 / 10, 9 / 2, -26.0]])
C2 = np.array([17 / 10, 3 / 2, 2.0])
FOURPI = 4 * np.pi


def init(ainv, s2w, als, yt):
    """alpha_i^-1 at M_Z in GUT normalisation (i = 1, 2, 3) and y_t."""
    a1 = 0.6 * ainv * (1 - s2w)
    a2 = ainv * s2w
    a3 = 1.0 / als
    return np.array([a1, a2, a3]), yt


def rhs(t, y, loops=2, top=True):
    ai = y[:3]                     # alpha_i^-1
    yt = y[3]
    g2 = FOURPI / ai               # g_i^2
    k = 1.0 / (16 * np.pi ** 2)
    dg2 = np.zeros(3)
    # d g_i / dt = g_i^3 k [b_i + k (sum B_ij g_j^2 - C_i yt^2)]  ->  d alpha_i^-1/dt = -(2/(4 pi)) * ... use g^2
    for i in range(3):
        two = (B2[i] @ g2 - (C2[i] * yt ** 2 if top else 0.0)) * k if loops == 2 else 0.0
        dg2[i] = 2 * g2[i] ** 2 * k * (b1[i] + two)          # d g_i^2 / dt
    dai = -FOURPI * dg2 / g2 ** 2                            # d alpha^-1 / dt  = -4 pi (d g^2/dt) / g^4
    if loops == 2 and top:
        dyt = yt * k * (4.5 * yt ** 2 - 8 * g2[2] - 2.25 * g2[1] - 0.85 * g2[0])
    else:
        dyt = 0.0
    return np.concatenate([dai, [dyt]])


def run(ai0, yt0, mu_max=MPL, loops=2, top=True, dense=False):
    t0, t1 = np.log(MZ), np.log(mu_max)
    return solve_ivp(rhs, (t0, t1), np.concatenate([ai0, [yt0]]), args=(loops, top), rtol=1e-10, atol=1e-10,
                     dense_output=dense)


def at(sol, mu):
    return sol.sol(np.log(mu))[:3]


def main():
    import matplotlib.pyplot as plt
    style(plt)
    rep = Report(NAME)
    rep.section("r335 / E330  The three couplings of the Standard Model at the grain scale")

    ai0, yt0 = init(*[INP[k][0] for k in ("ainv", "s2w", "als", "yt")])
    rep("inputs at M_Z = %.4f GeV: 1/alpha = %.3f, sin^2 theta_W = %.5f, alpha_s = %.4f, y_t = %.2f" %
        (MZ, INP["ainv"][0], INP["s2w"][0], INP["als"][0], INP["yt"][0]))
    rep("  GUT-normalised 1/alpha_i(M_Z): 1/alpha_1 = %.3f, 1/alpha_2 = %.3f, 1/alpha_3 = %.3f" % tuple(ai0))

    # ---- A: values at the grain
    sol = run(ai0, yt0, dense=True)
    s1 = run(ai0, yt0, loops=1, dense=True)
    rep("")
    rep("A. values at the Planck mass M_Pl = %.3e GeV (ln(M_Pl/M_Z) = %.2f)" % (MPL, np.log(MPL / MZ)))
    rep("   1/alpha_i at M_Pl, one loop : %.2f  %.2f  %.2f" % tuple(s1.y[:3, -1]))
    rep("   1/alpha_i at M_Pl, two loops: %.2f  %.2f  %.2f   (y_t at M_Pl = %.3f)" % (*sol.y[:3, -1], sol.y[3, -1]))
    sol_nt = run(ai0, yt0, top=False)
    rep("   two loops without the top Yukawa: %.2f  %.2f  %.2f   (so the top term moves 1/alpha by %.2f, %.2f, %.2f)" %
        (*sol_nt.y[:3, -1], *(sol.y[:3, -1] - sol_nt.y[:3, -1])))

    rng = np.random.default_rng(335)
    N = 1500
    out = np.zeros((N, 3))
    out_mid = np.zeros((N, 3))
    for k in range(N):
        v = [rng.normal(*INP[n]) for n in ("ainv", "s2w", "als", "yt")]
        a0, y0 = init(*v)
        r = run(a0, y0, dense=False)
        out[k] = r.y[:3, -1]
    mu_c = out.mean(axis=0)
    sd = out.std(axis=0)
    rep("   Monte Carlo over input errors (%d draws): 1/alpha_i(M_Pl) = %.2f +- %.2f, %.2f +- %.2f, %.2f +- %.2f" %
        (N, mu_c[0], sd[0], mu_c[1], sd[1], mu_c[2], sd[2]))
    rep("   (alpha_3 dominates the error: alpha_s(M_Z) is known to 0.8 percent)")
    g2pl = FOURPI / sol.y[:3, -1]
    rep("   g_i^2 at M_Pl (g_1 GUT-normalised): %.3f  %.3f  %.3f ;  with the standard g'^2 = (3/5) g_1^2: g'^2 = %.3f" %
        (*g2pl, 0.6 * g2pl[0]))
    rep("   Threshold check: moving the start to mu = m_t and ignoring top/Higgs matching changes 1/alpha_i(M_Pl) by about")
    dtop = (2 / 3) / (2 * np.pi) * np.log(172.5 / MZ)
    rep("   %.2f for SU(3) (one Dirac flavour: (2/3)/(2 pi) ln(m_t/M_Z)); smaller for the others. Negligible next to what follows." % dtop)

    # ---- B: crossings
    rep("")
    rep("B. where do pairs of couplings cross? (two loops, central inputs)")
    ts = np.linspace(np.log(MZ), np.log(MPL * 100), 4000)
    sol_big = run(ai0, yt0, mu_max=MPL * 100, dense=True)

    def f(t, i, j):
        y = sol_big.sol(t)
        return y[i] - y[j]

    cross = {}
    for (i, j) in ((0, 1), (1, 2), (0, 2)):
        try:
            t = brentq(f, np.log(MZ), np.log(MPL * 100), args=(i, j))
            y = sol_big.sol(t)[:3]
            cross[(i, j)] = (np.exp(t), y[i])
            rep("   1/alpha_%d = 1/alpha_%d at mu = %.2e GeV, where 1/alpha = %.2f" % (i + 1, j + 1, np.exp(t), y[i]))
        except ValueError:
            rep("   1/alpha_%d and 1/alpha_%d do not cross below 100 M_Pl" % (i + 1, j + 1))
    rep("   the three crossing scales spread over %.1f e-folds (they would coincide for a single unified point)" %
        (np.log(max(v[0] for v in cross.values()) / min(v[0] for v in cross.values()))))

    # ---- C: best single common scale
    rep("")
    rep("C. best single scale at which the three couplings are closest (GUT-normalised Y, SU(5) factor 5/3)")
    mus = np.exp(np.linspace(np.log(MZ), np.log(MPL * 100), 2000))
    Y = np.array([sol_big.sol(np.log(m))[:3] for m in mus])
    spread = Y.max(axis=1) - Y.min(axis=1)
    kbest = spread.argmin()
    rep("   smallest spread (max - min of 1/alpha_i) = %.2f at mu = %.2e GeV; couplings there: %.2f  %.2f  %.2f" %
        (spread[kbest], mus[kbest], *Y[kbest]))
    # chi2 using the MC covariance at that scale
    out_b = np.zeros((600, 3))
    tb = np.log(mus[kbest])
    for k in range(600):
        v = [rng.normal(*INP[n]) for n in ("ainv", "s2w", "als", "yt")]
        a0, y0 = init(*v)
        r = solve_ivp(rhs, (np.log(MZ), tb), np.concatenate([a0, [y0]]), rtol=1e-9, atol=1e-9)
        out_b[k] = r.y[:3, -1]
    cov = np.cov(out_b.T)
    mean = Y[kbest]
    # chi2 of "all three equal to a common value" with that value free
    ones = np.ones(3)
    W = np.linalg.inv(cov)
    amin = (ones @ W @ mean) / (ones @ W @ ones)
    chi2 = (mean - amin * ones) @ W @ (mean - amin * ones)
    rep("   experimental errors on 1/alpha_i there: %.3f  %.3f  %.3f" % tuple(np.sqrt(np.diag(cov))))
    rep("   chi^2 for 'all three equal' at that scale, common value free: %.0f for 2 degrees of freedom" % chi2)
    rep("   the three must be moved by %.2f, %.2f, %.2f in 1/alpha to meet (threshold corrections of this size would be needed)" %
        tuple(amin - mean))
    rep("   at the Planck mass itself (GUT-normalised): spread %.1f in 1/alpha (about %.0f %% of the value)" %
        (np.ptp(sol.y[:3, -1]), 100 * np.ptp(sol.y[:3, -1]) / sol.y[:3, -1].mean()))

    # ---- D: hypercharge normalisation
    rep("")
    rep("D. the hypercharge normalisation is a convention; how close are the three at M_Pl for each choice?")
    a1pl, a2pl, a3pl = sol.y[:3, -1]
    rep("   1/alpha_2 = %.2f, 1/alpha_3 = %.2f at M_Pl (these are not conventional)" % (a2pl, a3pl))
    rep("   normalisation k with 1/alpha_Y' = (1/k)(1/alpha_Y):  k = 1 means Q = T3 + Y with Y(L) = -1/2 (the standard g')")
    # 1/alpha_Y(standard) = 1/alpha_1(GUT) * (3/5)*(5/3)?  g1^2 = (5/3) g'^2  ->  alpha_1 = (5/3) alpha_Y  ->  1/alpha_Y = (5/3) (1/alpha_1)
    aYstd = (5 / 3) * a1pl
    rep("   standard 1/alpha_Y(M_Pl) = (5/3)(1/alpha_1) = %.2f" % aYstd)
    for lab, kk in (("k = 1  (standard g', Y(L) = -1/2)", 1.0), ("k = 5/3 (SU(5) embedding)", 5 / 3),
                    ("k = 4  (Y -> 2Y)", 4.0), ("k = 1/4", 0.25), ("k = 36 (Y -> 6Y)", 36.0)):
        aY = aYstd / kk
        vals = np.array([aY, a2pl, a3pl])
        rep("   %-36s 1/alpha: %7.2f %7.2f %7.2f   spread %5.1f %% of mean" % (lab, *vals, 100 * np.ptp(vals) / vals.mean()))
    rep("   -> only the standard normalisation (k = 1) and the SU(5) one (k = 5/3) are 'natural'; k = 1 puts the three within about 11 % (max-min),")
    rep("      but that is a coincidence of a convention (Y -> 2Y would put one at 4 times the others). It is not evidence.")

    # ---- E: sin^2 theta_W and alpha_s predicted from unification of 1 and 2
    rep("")
    rep("E1. the textbook unification test: take alpha_1 = alpha_2 at some scale, run down, predict alpha_s(M_Z)")
    mu12, a12 = cross[(0, 1)]
    # fit: alpha_1, alpha_2 at M_Z are inputs; unification of 1,2 fixes the scale; the prediction is alpha_3 at M_Z needed to meet there
    sol12 = run(ai0, yt0, mu_max=mu12 * 1.0001, dense=False)
    a3_needed = a12                        # 1/alpha_3 at mu12 would have to be this to meet
    # run alpha_3 down from mu12 with its own beta (two loops with the same others)
    a_start = np.array([a12, a12, a3_needed])
    # backward integration from mu12 to M_Z with the unified start
    sb = solve_ivp(rhs, (np.log(mu12), np.log(MZ)), np.concatenate([a_start, [sol12.y[3, -1]]]), rtol=1e-10, atol=1e-10)
    a3_pred_inv = sb.y[2, -1]
    rep("   alpha_1 = alpha_2 at %.2e GeV (1/alpha = %.2f). Starting alpha_3 equal there and running down predicts" % (mu12, a12))
    rep("   1/alpha_3(M_Z) = %.2f, i.e. alpha_s(M_Z) = %.4f  against measured %.4f +- %.4f  (%.0f sigma off)" %
        (a3_pred_inv, 1 / a3_pred_inv, INP["als"][0], INP["als"][1], abs(1 / a3_pred_inv - INP["als"][0]) / INP["als"][1]))
    # sin^2 theta_W from "3/8 at Lambda" for Lambda = M_Pl, with alpha_em(M_Z) as input
    rep("   (this is the standard result: the Standard Model alone does not unify; with the 3/8 start at a common scale the")
    rep("    alpha_s it implies is too small)")

    # all three equal at M_Pl: scan the common value, run down (backward) with y_t(M_Pl) from the forward run
    ytpl = sol.y[3, -1]

    def down(aG, k):
        """all three equal (1/alpha = aG) at M_Pl, hypercharge in normalisation k (1/alpha_Y' = (1/k)(1/alpha_Y), so
        1/alpha_Y = k aG and 1/alpha_1(GUT) = (3/5) k aG); run to M_Z.  Returns 1/alpha_i(M_Z), or None and the scale
        at which some coupling diverges."""
        a1 = 0.6 * k * aG

        def ev(t, y):
            return min(y[0], y[1], y[2]) - 0.5
        ev.terminal = True
        sb = solve_ivp(rhs, (np.log(MPL), np.log(MZ)), np.array([a1, aG, aG, ytpl]), rtol=1e-9, atol=1e-9, events=ev)
        if sb.status == 1:
            return None, np.exp(sb.t[-1])
        return sb.y[:3, -1], None

    rep("")
    rep("E2. all three EQUAL at the Planck mass, run DOWN: what do they give at M_Z?  (two loops)")
    rep("   obs: 1/alpha_em = %.3f, sin^2 theta_W = %.5f, alpha_s = %.4f" % (INP["ainv"][0], INP["s2w"][0], INP["als"][0]))
    for lab, kk in (("k = 5/3 (SU(5): 'three equal in GUT normalisation')", 5 / 3), ("k = 1  (standard g' as the third coupling)", 1.0)):
        best = None
        for aG in np.linspace(35, 80, 451):
            r, bad = down(aG, kk)
            if r is None:
                continue
            ainv = r[1] + (5 / 3) * r[0]
            s2 = r[1] / ainv
            als = 1 / r[2]
            # relative misfit of the three observables
            m = ((ainv - INP["ainv"][0]) / INP["ainv"][0]) ** 2 + ((s2 - INP["s2w"][0]) / INP["s2w"][0]) ** 2 + ((als - INP["als"][0]) / INP["als"][0]) ** 2
            if best is None or m < best[0]:
                best = (m, aG, ainv, s2, als)
        if best is None:
            rep("   %s: no common value gives a sane M_Z" % lab)
            continue
        m, aG, ainv, s2, als = best
        rep("   %s" % lab)
        rep("     best common 1/alpha_G = %.2f:  1/alpha_em(M_Z) = %.1f (%.0f %% off),  sin^2 theta_W = %.4f (%.0f %% off),  alpha_s = %.4f (%.0f %% off)" %
            (aG, ainv, 100 * (ainv / INP["ainv"][0] - 1), s2, 100 * (s2 / INP["s2w"][0] - 1), als, 100 * (als / INP["als"][0] - 1)))
        rep("     (one number at the grain, three numbers out; the usual 2-loop and threshold effects are ~1 in 1/alpha_G)")
        if lab.startswith("k = 1"):
            best_k1 = (aG, ainv, s2, als)
        else:
            best_k53 = (aG, ainv, s2, als)
    rep("   (for k = 5/3 the three would have to be equal in GUT normalisation, but alpha_1 and alpha_2 really meet at 1e13 GeV, not at the")
    rep("    Planck mass, so the 5/3 version gives the wrong sin^2 theta_W and a strong coupling that blows up above M_Z)")

    # ---- F: log-sum look-elsewhere on 'g^2 = 1/4 at the grain'
    rep("")
    rep("F. look-elsewhere on the remark 'g^2 is about 1/4 at the Planck mass' (4 pi / 52 = 0.24)")
    g2 = FOURPI / np.array([aYstd, a2pl, a3pl])
    rep("   g'^2, g_2^2, g_3^2 at M_Pl = %.3f  %.3f  %.3f ; mean %.3f ; 1/4 is %.1f %% from the mean" %
        (*g2, g2.mean(), 100 * abs(g2.mean() - 0.25) / 0.25))
    # chance that a random target in (0.1, 0.5) lies within 4 % of some fraction p/q with q <= 6 or a 'nice' constant
    nice = sorted({p / q for q in range(1, 9) for p in range(1, q) if 0.1 < p / q < 0.5})
    ntry = 200000
    r = rng.uniform(0.1, 0.5, ntry)
    hit = np.zeros(ntry, bool)
    for v in nice:
        hit |= np.abs(r - v) < 0.04 * v
    rep("   a random number in (0.1, 0.5) lies within 4 %% of some p/q with q <= 8 in %.0f %% of cases (%d fractions)" % (100 * hit.mean(), len(nice)))
    rep("   -> a match to 1/4 at this accuracy is what chance gives about every second try; it is not a derivation.")
    rep("      (and 1/alpha at the grain is uncertain by the unmodelled threshold corrections, about +-1 to +-3 in 1/alpha.)")

    # ---- H: how surprising is near-equality at the grain? (null: random weak couplings of the same order)
    rep("")
    rep("H. look-elsewhere: how often do RANDOM couplings of the observed size come out this equal at some natural scale?")
    rng2 = np.random.default_rng(3351)
    lnmu = np.linspace(0, np.log(MPL / MZ), 400)          # scales from M_Z to M_Pl
    b_one = b1

    def best_spread(x, ks=(1.0, 5 / 3), scales="any"):
        """x = (N,3) of 1/alpha_1(GUT), 1/alpha_2, 1/alpha_3 at M_Z; one-loop run; best relative spread over scales and k."""
        best = np.full(len(x), np.inf)
        for k in ks:
            xx = x.copy()
            xx[:, 0] = xx[:, 0] * (5 / 3) / k          # 1/alpha_Y' = (1/k)(1/alpha_Y), 1/alpha_Y = (5/3)(1/alpha_1)
            ts = lnmu if scales == "any" else lnmu[-1:]
            for t in ts:
                run_x = xx.copy()
                run_x[:, 0] -= (b_one[0] * 3 / 5 * k * 0 + b_one[0] * (5 / 3) / k) / (2 * np.pi) * t * (3 / 5) * (5 / 3) * 0
                # one-loop: 1/alpha_i(mu) = 1/alpha_i(M_Z) - b_i/(2 pi) t (GUT-norm); transform the first entry afterwards
                g = x.copy()
                g[:, 0] = x[:, 0] - b_one[0] / (2 * np.pi) * t
                g[:, 1] = x[:, 1] - b_one[1] / (2 * np.pi) * t
                g[:, 2] = x[:, 2] - b_one[2] / (2 * np.pi) * t
                g[:, 0] = g[:, 0] * (5 / 3) / k
                ok = (g > 0).all(axis=1)
                sp = (g.max(axis=1) - g.min(axis=1)) / g.mean(axis=1)
                sp[~ok] = np.inf
                best = np.minimum(best, sp)
        return best

    obs = ai0[None, :]
    for scales in ("any", "planck"):
        b_obs = best_spread(obs, scales=scales)[0]
        # null: each 1/alpha_i(M_Z) log-uniform within a factor 2 of its observed value
        Nn = 40000
        x = ai0[None, :] * np.exp(rng2.uniform(-np.log(2), np.log(2), (Nn, 3)))
        bn = best_spread(x, scales=scales)
        p = (bn <= b_obs).mean()
        rep("   scales %-6s: observed best relative spread (max-min)/mean = %.3f ; chance that random couplings do as well: %.3f (%.1f bits)" %
            (scales, b_obs, p, -np.log2(max(p, 1 / Nn))))
    rep("   (null = each 1/alpha_i(M_Z) drawn log-uniform within a factor 2 of its measured value; one loop; k in {1, 5/3};")
    rep("    'any' = best of all scales from M_Z to M_Pl, 'planck' = the grain scale only.  The null is my choice, so read the bits as a rough guide.)")
    rep("   -> near-equality at some scale between M_Z and the Planck mass is not rare; near-equality AT the Planck mass is rarer but")
    rep("      depends on the k = 1 convention, and costs a few bits once normalisation and scale choices are counted.")

    # ---- summary
    rep("")
    rep("SUMMARY (computed here)")
    rep("   * The three couplings at the grain are all weak (1/alpha about 33 to 53, i.e. g^2 about 0.24 to 0.38) and within a")
    rep("     factor 1.6 of each other; with the standard hypercharge normalisation (k = 1) within 11 % (max-min).")
    rep("   * They do not meet at one point (best scale 1.7e14 GeV, closest approach 1.5 units of 1/alpha; formal chi^2 ~ 1e5 because")
    rep("     alpha_em and sin^2 theta_W are known so well). alpha_1 = alpha_2 at 1e13 GeV, alpha_2 = alpha_3 at 3e16 GeV.")
    rep("   * Equal couplings at the Planck mass, with the standard hypercharge normalisation, give 1/alpha_em(M_Z) and alpha_s to about 1 %")
    rep("     but sin^2 theta_W 11 % too high (0.257 vs 0.231): a one-parameter near-fit, 4 % chance for random couplings (4.6 bits) once the")
    rep("     normalisation choice is counted, and the normalisation (k = 1) is a convention. Treat it as a hint, not a derivation.")
    rep("   * With the SU(5) normalisation (3/8 at the grain) the match fails (1/alpha_em 28 % off, sin^2 theta_W 13 % off).")
    rep.save()

    # ---- figure
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.5))
    a = ax[0]
    mu_grid = np.exp(np.linspace(np.log(MZ), np.log(MPL * 100), 400))
    Yg = np.array([sol_big.sol(np.log(m))[:3] for m in mu_grid])
    for i, (c, lab) in enumerate(zip((S1, S2, S3), ("$1/\\alpha_1$ (hypercharge, GUT norm.)", "$1/\\alpha_2$ (weak)", "$1/\\alpha_3$ (strong)"))):
        a.plot(np.log10(mu_grid), Yg[:, i], color=c, label=lab)
    a.axvline(np.log10(MPL), color=MUTED, ls="--"); a.text(np.log10(MPL) + 0.2, 5, "Planck mass", color=MUTED, rotation=90, fontsize=8)
    a.set_xlabel("energy scale, log$_{10}$ GeV"); a.set_ylabel("1/coupling")
    a.set_title("Standard Model couplings run to the grain")
    a.legend(fontsize=8)
    a = ax[1]
    a.plot(np.log10(mus), spread, color=S1)
    a.set_yscale("log")
    a.set_xlabel("energy scale, log$_{10}$ GeV"); a.set_ylabel("spread of the three 1/$\\alpha$ (max - min)")
    a.set_title("They never meet exactly (min spread %.1f)" % spread.min())
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
