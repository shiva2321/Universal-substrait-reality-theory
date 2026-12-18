"""
r341 / E336 -- Look-elsewhere census for closed-form 'derivations' of coupling constants.

Anyone (including this project, see audit/a02_numerology.py) can write a formula with a few small integers and powers of pi that
matches a measured number to 1e-3 or 1e-4.  This script measures how often that happens by chance, so that a claimed derivation
of 1/alpha, sin^2 theta_W or m_p/m_e can be priced in bits BEFORE it is believed.

Family F: x = pi^(a/4) * e^(b/2) * 2^(c2/4) * 3^(c3/4) * 5^(c5/4) * 7^(c7/4),
          a in -16..16, b in {-2, 0, 2}, c2 in -20..20, c3 in -12..12, c5 in -8..8, c7 in -4..4   (15.5 million values).
(This contains Wyler's 1969 formula for alpha, (9/(8 pi^4)) (pi^5/(2^4 5!))^(1/4), and every p/q with prime factors 2,3,5,7.)

For each target: how many members of F lie within the measurement error and within wider windows, and how many a RANDOM target of
the same size gets; price a match in bits as -log2 of the expected number of chance hits.

Run:  python3 research/r341_coupling_numerology_census.py     (seconds)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r341_coupling_numerology_census"

TARGETS = {
    "1/alpha  (CODATA 2022)": (137.035999177, 0.000000021),
    "m_p/m_e  (CODATA 2022)": (1836.152673426, 0.000000032),
    "sin^2 theta_W (MS-bar, M_Z)": (0.23122, 0.00004),
    "alpha_s(M_Z)": (0.1180, 0.0009),
    "1/alpha_G at the grain (r335 near-fit)": (52.9, 1.0),
}


LN = {"pi": math.log(math.pi), "e": 1.0, "2": math.log(2), "3": math.log(3), "5": math.log(5), "7": math.log(7)}


def family():
    """sorted array of ln(x) for every member, plus the exponent tuples to decode a member"""
    A = np.arange(-16, 17)[:, None, None, None, None, None] * LN["pi"] / 4
    B = np.array([-2, 0, 2])[None, :, None, None, None, None] * 0.5
    C2 = np.arange(-20, 21)[None, None, :, None, None, None] * LN["2"] / 4
    C3 = np.arange(-12, 13)[None, None, None, :, None, None] * LN["3"] / 4
    C5 = np.arange(-8, 9)[None, None, None, None, :, None] * LN["5"] / 4
    C7 = np.arange(-4, 5)[None, None, None, None, None, :] * LN["7"] / 4
    lnx = (A + B + C2 + C3 + C5 + C7).ravel()
    shape = (33, 3, 41, 25, 17, 9)
    order = np.argsort(lnx)
    return lnx[order], order, shape


def decode(idx, shape):
    a, b, c2, c3, c5, c7 = np.unravel_index(idx, shape)
    return dict(pi=(a - 16) / 4, e=(b - 1), two=(c2 - 20) / 4, three=(c3 - 12) / 4, five=(c5 - 8) / 4, seven=(c7 - 4) / 4)


def count_within(lnv, x, tol_rel):
    lx = math.log(x)
    t = math.log1p(tol_rel)
    return np.searchsorted(lnv, lx + t) - np.searchsorted(lnv, lx - t)


def main():
    import matplotlib.pyplot as plt
    style(plt)
    rep = Report(NAME)
    rep.section("r341 / E336  Look-elsewhere census for 'derived' coupling constants")
    lnv, order, shape = family()
    Nf = len(lnv)
    rep("family F: x = pi^(a/4) e^(b/2) 2^(c2/4) 3^(c3/4) 5^(c5/4) 7^(c7/4):  %d members (log2 = %.1f bits); values span %.1e .. %.1e" %
        (Nf, np.log2(Nf), math.exp(lnv[0]), math.exp(lnv[-1])))
    rng = np.random.default_rng(341)
    out = []
    rep("")
    rep("target                                   value           error (rel)   family members within: 1 error | 1e-3 | 1e-5 | 1e-7     random target (same size) mean: 1e-3, 1e-5, 1e-7     chance hits at the error level")
    for name, (x, ex) in TARGETS.items():
        rel = ex / x
        rt = x * np.exp(rng.uniform(-np.log(3), np.log(3), 4000))
        m3 = np.mean([count_within(lnv, r, 1e-3) for r in rt])
        m5 = np.mean([count_within(lnv, r, 1e-5) for r in rt])
        m7 = np.mean([count_within(lnv, r, 1e-7) for r in rt])
        n1 = count_within(lnv, x, rel)
        n3 = count_within(lnv, x, 1e-3)
        n5 = count_within(lnv, x, 1e-5)
        n7 = count_within(lnv, x, 1e-7)
        dens = count_within(lnv, x, 0.05) / 0.10            # members per unit ln x near the target
        lam = dens * 2 * rel                                # expected chance hits within +- 1 error
        out.append((name, x, rel, n1, n3, n5, n7, m3, m5, m7, lam))
        rep("%-40s %-14.9g %.1e       %7d | %7d | %5d | %3d        %.1f, %.3f, %.5f            %.2e" % (name, x, rel, n1, n3, n5, n7, m3, m5, m7, lam))
    rep("")
    rep("Reading: 1/alpha has %d family members within 1e-5 and %d within 1e-3; a random target of the same size has %.3f and %.0f.  Matches at 1e-3 are routine," %
        (out[0][5], out[0][4], out[0][8], out[0][7]))
    rep("and nothing in this 15.5-million-member family reaches the measurement error of 1/alpha (1.5e-10).")
    rep("")
    x, ex = TARGETS["1/alpha  (CODATA 2022)"]
    lx = math.log(x)
    j0 = np.searchsorted(lnv, lx)
    cand = np.arange(max(j0 - 6, 0), min(j0 + 6, Nf))
    cand = cand[np.argsort(np.abs(lnv[cand] - lx))][:8]
    rep("closest family members to 1/alpha (relative miss, sigmas, exponents of pi, e, 2, 3, 5, 7):")
    for i in cand:
        v = math.exp(lnv[i])
        d = decode(order[i], shape)
        rep("   %.9f   miss %+.2e = %8.0f sigma   pi^%.2f e^%d 2^%.2f 3^%.2f 5^%.2f 7^%.2f" % (v, v / x - 1, (v - x) / ex, d["pi"], d["e"], d["two"], d["three"], d["five"], d["seven"]))
    wy = (9 / (8 * math.pi ** 4)) * (math.pi ** 5 / (2 ** 4 * math.factorial(5))) ** 0.25
    rep("Wyler (1969): alpha = (9/8pi^4)(pi^5/(2^4 5!))^(1/4) = 1/%.6f, miss %+.1e relative = %.0f sigma of CODATA 2022 (a member of F)" %
        (1 / wy, 1 / wy / x - 1, (1 / wy - x) / ex))
    rep("   (within the 1969 uncertainty of about 1e-6 it looked like a hit; a later measurement removed it.  A formula that survives a 100-fold better")
    rep("    measurement is worth a look; one that does not was luck.)")
    rep("")
    rep("What it costs to believe a formula (rule this project uses from now on):")
    rep("  expected chance hits  lambda = (family members per unit ln x near the target) x 2 x (relative error of the match)")
    rep("  evidence (bits)       = -log2(lambda) if a member matches at the error level; worth a look above ~ 10 bits, claimed above ~ 25 bits")
    rep("  and every OTHER family one could have tried, and every choice made after seeing the number, must be added to the family size.")
    for name, x_, rel, n1, n3, n5, n7, m3, m5, m7, lam in out:
        ev = -np.log2(lam)
        rep("  %-40s lambda = %.1e -> a hit at the measurement error would be %5.1f bits of evidence%s" %
            (name, lam, ev, "" if ev > 10 else "  (below 10 bits: noise)"))
    rep("")
    rep("Applied to this thread's own findings:")
    rep("  * the grain couplings (1/alpha about 33-53, g^2 about 0.24) are known to 2-4 percent only: 4-5 bits at best; any p/q fits: no evidence (r335 F).")
    rep("  * 'one coupling at the grain with k = 1 gives alpha_em and alpha_s to 1 percent': 4.6 bits of surprise for one parameter, before counting the")
    rep("    normalisation and scale choices (r335 H).  A note, not a claim.")
    rep("  * 3/8 for sin^2 theta_W is group theory, exact at a scale where the couplings are equal in GUT normalisation; it is not the value at M_Z, and")
    rep("    running it down gives 0.18 (grain) or 0.38 (induced), not 0.231 (r335 E2, r337 B).")
    rep("  * Only 1/alpha and m_p/m_e are measured precisely enough to carry evidence, and nothing in F reaches them.")
    rep.save()

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.3))
    a = ax[0]
    xs = np.logspace(-10, -2, 33)
    xa, _ = TARGETS["1/alpha  (CODATA 2022)"]
    rt = xa * np.exp(rng.uniform(-np.log(3), np.log(3), 300))
    m = np.array([np.mean([count_within(lnv, r, t) for r in rt]) for t in xs])
    a.loglog(xs, np.maximum(m, 1e-7), color=S1, label="random target (same size as 1/$\\alpha$)")
    a.loglog(xs, [max(count_within(lnv, xa, t), 1e-7) for t in xs], color=S2, label="1/$\\alpha$ itself")
    a.axvline(21e-9 / 137.036, color=MUTED, ls="--"); a.text(21e-9 / 137.036 * 1.3, 1e-5, "CODATA error", color=MUTED, rotation=90, fontsize=8)
    a.axhline(1, color=MUTED, lw=0.8)
    a.set_xlabel("relative window around the target"); a.set_ylabel("family members inside the window")
    a.set_title("A 15-million-member family hits at 1e-3, never at the error")
    a.legend(fontsize=8)
    a = ax[1]
    names = [o[0].split("(")[0].strip() for o in out]
    ev = [-np.log2(o[10]) for o in out]
    a.barh(range(len(names)), ev, color=S1)
    a.axvline(10, color=S2, ls="--"); a.text(10.3, -0.4, "worth a look", color=S2, fontsize=8)
    a.axvline(25, color=S3, ls="--"); a.text(25.3, -0.4, "claimable", color=S3, fontsize=8)
    a.set_yticks(range(len(names))); a.set_yticklabels(names, fontsize=8)
    a.set_xlabel("bits of evidence a hit at the measurement error would give")
    a.set_title("Only precisely measured targets could carry evidence")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
