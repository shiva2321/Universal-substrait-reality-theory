"""
r337 / E332 -- Can the grain's own matter loops BE the gauge couplings?  (Sakharov / Zeldovich / Adler "induced gauge fields")

If the gauge fields are not fundamental but are induced by integrating out the charged fields of the medium down from the grain
scale Lambda, the coupling at the grain is infinite (1/alpha(Lambda) = 0, the "compositeness condition") and
    1/alpha_i(mu) = (b_i^matter / 2 pi) ln(Lambda/mu),
so each low-energy coupling would be set by the species content and the cutoff alone: nothing to fit.  The project's own
r21/r22 use exactly this idea for gravity and Lambda (N_eff ~ 160-370 species, cells 4-6 Planck lengths).

Part A  What each measured 1/alpha_i(M_Z) is made of (one loop): grain value + matter running + self-interaction running.
Part B  The induced hypothesis: required cutoff for each group; predicted 1/alpha_i(M_Z) for the project's cutoff; sin^2 theta_W.
Part C  Induced QED alone: 1/alpha(0) from the charged fermions of the Standard Model and a Planck-scale cutoff.
Part D  How many species would be needed.

Run:  python3 research/r337_induced_couplings.py        (seconds)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r337_induced_couplings"
MZ, MPL, MW = 91.1876, 1.220890e19, 80.37
LN = np.log(MPL / MZ)

# full one-loop coefficients (GUT normalised) and their pieces, per the Standard Model with 3 generations and one Higgs doublet
B_FULL = np.array([41 / 10, -19 / 6, -7.0])
B_MATTER = np.array([4 + 1 / 10, 4 + 1 / 6, 4.0])           # fermions + Higgs (U(1), SU(2)); SU(3) has no coloured scalar
B_SELF = B_FULL - B_MATTER                                   # gauge self-interaction: 0, -22/3, -11
OBS = np.array([59.020, 29.585, 8.475])                      # 1/alpha_i(M_Z), GUT normalised, from r335 inputs
GRAIN_1LOOP = np.array([33.29, 49.46, 52.41])                # r335, one loop, M_Pl


def main():
    import matplotlib.pyplot as plt
    style(plt)
    rep = Report(NAME)
    rep.section("r337 / E332  Induced (compositeness) couplings: can the grain's matter loops be the forces?")

    # ------------------------------------------------------------------ A
    rep("A. what each measured 1/alpha_i(M_Z) is made of  (one loop, grain = Planck mass, ln(M_Pl/M_Z) = %.2f)" % LN)
    rep("   1/alpha_i(M_Z) = 1/alpha_i(M_Pl) + (b_matter/2 pi) ln + (b_self/2 pi) ln         [GUT normalisation for hypercharge]")
    rep("   group        grain value   matter running   self-interaction running   total     measured")
    names = ["U(1)_Y (5/3)", "SU(2) weak ", "SU(3) strong"]
    comps = []
    for i in range(3):
        mat = B_MATTER[i] / (2 * np.pi) * LN
        slf = B_SELF[i] / (2 * np.pi) * LN
        # note: d(1/alpha)/d ln mu = -b/(2pi): going DOWN from the grain, 1/alpha changes by -(b/2pi)*(-ln)... see sign below
        # 1/alpha(M_Z) = 1/alpha(Pl) + (b/2pi) ln(M_Pl/M_Z)
        tot = GRAIN_1LOOP[i] + mat + slf
        comps.append((GRAIN_1LOOP[i], mat, slf))
        rep("   %-12s %8.1f      %+8.1f          %+8.1f                 %8.1f   %8.1f" % (names[i], GRAIN_1LOOP[i], mat, slf, tot, OBS[i]))
    rep("   (one-loop sum differs from the measured by up to 1 unit; two-loop terms and thresholds)")
    rep("   -> the strong force is strong because its own gluons eat %.0f of its %.0f units of inverse coupling; the weak force loses %.0f; U(1) loses none." %
        (-comps[2][2], comps[2][0] + comps[2][1], -comps[1][2]))
    rep("   -> matter always adds (screens): +%.0f, +%.0f, +%.0f.  Only the self-interaction of a non-abelian group can make a force stronger as one goes down." %
        tuple(c[1] for c in comps))

    # ------------------------------------------------------------------ B
    rep("")
    rep("B. the induced hypothesis: 1/alpha_i(Lambda) = 0, matter loops only")
    rep("   cutoff Lambda_i needed for each group to give its measured 1/alpha_i(M_Z) = (b_matter/2 pi) ln(Lambda_i/M_Z):")
    for i in range(3):
        lnL = OBS[i] * 2 * np.pi / B_MATTER[i]
        rep("     %-12s b_matter = %5.2f  -> ln(Lambda/M_Z) = %6.1f,  Lambda = %.1e GeV  (%.1e M_Pl)" %
            (names[i], B_MATTER[i], lnL, MZ * np.exp(lnL), MZ * np.exp(lnL) / MPL))
    rep("   three groups, three different cutoffs spread over 33 orders of magnitude: no single grain scale works.")
    rep("")
    rep("   with the project's cell size (r21: 4-6 Planck lengths, Lambda = M_Pl/5):")
    LNg = np.log(MPL / 5 / MZ)
    pred = B_MATTER / (2 * np.pi) * LNg
    for i in range(3):
        rep("     %-12s induced 1/alpha(M_Z) = %6.1f   measured %6.1f   (ratio %.2f)" % (names[i], pred[i], OBS[i], pred[i] / OBS[i]))
    rep("   (the SU(2) number lands within 15 %% by accident; U(1) is %.1f times too strong, SU(3) is %.1f times too weak)" % (OBS[0] / pred[0], pred[2] / OBS[2]))
    s2_ind_f = 4.0 / (4.0 + (5 / 3) * 4.0)
    s2_ind = B_MATTER[1] / (B_MATTER[1] + (5 / 3) * B_MATTER[0])
    rep("   induced weak mixing angle: sin^2 theta_W = b2/(b2 + (5/3) b1) = 3/8 = %.3f for fermions alone (complete SU(5) multiplets), %.3f with the Higgs;" %
        (s2_ind_f, s2_ind))
    rep("   it does not run, since both induced couplings share the same logarithm.  Measured: 0.2312.  Off by %.2f." % (s2_ind - 0.2312))
    rep("   -> verdict: the induced hypothesis fails for all three groups.  Non-abelian groups cannot be induced from matter at all (gluon and W")
    rep("      self-interaction enters with the opposite sign: b_self = %.1f, %.1f), and the abelian group would need Lambda_1 above the Landau pole." %
        (B_SELF[1], B_SELF[2]))

    # ------------------------------------------------------------------ C
    rep("")
    rep("C. induced QED alone: 1/alpha(0) from the charged fermions and W of the Standard Model")
    masses = {"e": (0.51099895e-3, 1, 1), "mu": (0.1056583755, 1, 1), "tau": (1.77693, 1, 1),
              "u": (0.30, 3, 2 / 3), "c": (1.27, 3, 2 / 3), "t": (172.5, 3, 2 / 3),
              "d": (0.30, 3, -1 / 3), "s": (0.45, 3, -1 / 3), "b": (4.18, 3, -1 / 3)}
    for Lam, lab in ((MPL, "M_Pl"), (MPL / 5, "M_Pl/5"), (MPL / 50, "M_Pl/50")):
        f = sum((2 / (3 * np.pi)) * nc * q ** 2 * np.log(Lam / m) for (m, nc, q) in masses.values())
        w = -(7 / (2 * np.pi)) * np.log(Lam / MW)
        rep("   Lambda = %-7s: fermions %6.1f,  W + charged Higgs %+6.1f,  total 1/alpha(0) = %6.1f   (measured 137.0)" % (lab, f, w, f + w))
    rep("   (light quarks enter at 0.3-0.45 GeV: +-2 in 1/alpha.  Higher-order terms are +-2.)")
    rep("   -> the Standard Model's own charged content, with a Planck-scale cutoff, makes electromagnetism about 4 times too strong")
    rep("      (1/30 with the W loops, 1/75 for the fermions alone, against 1/137): 'EM is weak because there are many charged species'")
    rep("      is the right kind of statement, not a derivation.")

    # ------------------------------------------------------------------ D
    rep("")
    rep("D. how many species would be needed?")
    Lam = MPL / 5
    f = sum((2 / (3 * np.pi)) * nc * q ** 2 * np.log(Lam / m) for (m, nc, q) in masses.values())
    w = -(7 / (2 * np.pi)) * np.log(Lam / MW)
    need = (137.036 - w) / f
    rep("   scaling the charged fermions by a factor x (extra generations or dark-sector charged fields) so that f x + w = 137:  x = %.2f at Lambda = M_Pl/5" % need)
    rep("   i.e. %.1f generations of Standard-Model-like charged fermions instead of 3, no extra W." % (3 * need))
    rep("   The project's gravity side (r21/r22: 118 Standard-Model degrees of freedom against 180-370 needed) also asks for about 2-3 times more")
    rep("   species than the Standard Model has.  Both gaps point the same way (more species than we see), by factors of 2-4 - a common 'dark")
    rep("   sector' of about as many charged and neutral fields as the visible one would close both.  That is a suggestion (two sums that agree")
    rep("   within a factor of 2), not a test; the two factors depend on different things (gravity: all fields count; EM: only charge-squared).")

    rep("")
    rep("SUMMARY (computed here)")
    rep("   * The strengths are NOT induced: a single cutoff cannot give all three (required cutoffs differ by 33 orders), sin^2 theta_W comes out 3/8 not 0.23.")
    rep("   * The right reading is: the couplings at the grain are weak and finite (about 1/50, r335), and the low-energy pattern is built by")
    rep("     running: matter adds 25-43 units of inverse coupling, gluon/W self-interaction removes 0, 46 or 69.")
    rep("   * Induced QED with SM charges lands at 1/30 (with W loops) to 1/75 (fermions only): right order, wrong number; it would need about 2.5 times the charged content.")
    rep.save()

    # ------------------------------------------------------------------ figure
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.6))
    a = ax[0]
    xs = np.arange(3)
    g = np.array([c[0] for c in comps]); m = np.array([c[1] for c in comps]); s_ = np.array([c[2] for c in comps])
    a.bar(xs, g, color=S1, label="grain value")
    a.bar(xs, m, bottom=g, color=S2, label="matter running (adds)")
    a.bar(xs, s_, bottom=g + m, color=S3, label="self-interaction (removes)")
    a.scatter(xs, OBS, color="k", zorder=5, label="measured at $M_Z$")
    a.set_xticks(xs); a.set_xticklabels(["hypercharge\n(GUT norm.)", "weak\nSU(2)", "strong\nSU(3)"])
    a.set_ylabel("1/coupling"); a.set_title("What each 1/$\\alpha$ at $M_Z$ is made of")
    a.legend(fontsize=8)
    a = ax[1]
    lamg = np.exp(np.linspace(np.log(1e3), np.log(1e42), 300))
    for i, (c, n) in enumerate(zip((S1, S2, S3), ("hypercharge", "weak", "strong"))):
        a.plot(np.log10(lamg), B_MATTER[i] / (2 * np.pi) * np.log(lamg / MZ), color=c, label=n)
        a.scatter([np.log10(MZ * np.exp(OBS[i] * 2 * np.pi / B_MATTER[i]))], [OBS[i]], color=c, zorder=5)
    a.axvline(np.log10(MPL), color=MUTED, ls="--")
    a.set_ylim(0, 110)
    a.set_xlabel("induced cutoff $\\Lambda$, log$_{10}$ GeV"); a.set_ylabel("induced 1/$\\alpha(M_Z)$")
    a.set_title("Each group needs its own cutoff to be induced")
    a.legend(fontsize=8)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
