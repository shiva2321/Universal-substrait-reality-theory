"""
r180 / E175 -- How special are the lepton mass relations, and what does each mass mechanism cost?

Parts
  A. Koide's relation Q = 2/3: probability that three random masses satisfy it to the measured
     precision (Monte Carlo, several null models). Brannen's phase delta = 2/9: same question.
  B. Integer-ladder (Froggatt-Nielsen-style) fits m_i = M eps^{n_i}: how often does ONE eps and
     small integers reproduce two ratios at the lepton accuracy, for random mass triples?
  C. Scorecard of every quantum-medium mass mechanism tried (E170-E175).

Run: python3 research/r180_how_special_are_lepton_relations.py   (about 1 min)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import m_e_MeV, m_mu_MeV, m_tau_MeV  # noqa: E402

NAME = "r180_how_special_are_lepton_relations"
LEP = np.array([m_e_MeV[0], m_mu_MeV[0], m_tau_MeV[0]])


def koide(m):
    return m.sum(axis=-1) / np.sqrt(m).sum(axis=-1) ** 2


def delta_of(m):
    q = np.sqrt(m)
    a = q.mean(axis=-1, keepdims=True)
    b = np.sqrt(((q - a) ** 2).sum(axis=-1, keepdims=True) / 6)
    return np.arccos(np.clip((q.max(axis=-1, keepdims=True) - a) / (2 * b), -1, 1))[:, 0]


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r180 / E175 -- how special are the lepton relations; mass-mechanism scorecard")
    rng = np.random.default_rng(11)

    R.section("A. Koide's Q = 2/3: chance probability for random mass triples")
    Q0 = koide(LEP)
    sig = np.hypot(abs(koide(LEP + [0, 0, m_tau_MeV[1]]) - Q0), abs(koide(LEP + [0, m_mu_MeV[1], 0]) - Q0))
    R(f"  measured Q = {Q0:.7f} +- {sig:.1e}  -> |Q - 2/3| = {abs(Q0 - 2 / 3):.1e} = {abs(Q0 - 2 / 3) / sig:.1f} sigma")
    R("  null models: ln m_i drawn independently and uniformly over a width W (in ln units).")
    R("  Quantity: P(|Q - 2/3| < 5e-6)  [the measured precision; 5e-6 is one sigma]")
    n = 20_000_000
    res = []
    for W in (8.2, 12.0, 20.0, 46.0):
        m = np.exp(rng.uniform(0, W, size=(n, 3)))
        p = np.mean(np.abs(koide(m) - 2 / 3) < 5e-6)
        res.append((W, p))
        R(f"     W = {W:5.1f} (mass-ratio range e^W = {np.exp(W):.1e}): P = {p:.2e}  (1 in {1 / p:,.0f})")
    R("     W = 8.2 matches the lepton spread ln(m_tau/m_e) = 8.15; W = 46 is the e..Planck range.")
    R("  Conditioned on the leptons' own spread, a random triple lands on Koide's value to this precision")
    R("  about once in 1e5. The community has tried many relations (look-elsewhere factor of order 10-100,")
    R("  not counted here), which leaves a chance probability of 1e-3..1e-4: unlikely to be a pure")
    R("  coincidence, but not a discovery;")
    R("  and no mechanism in the quantum ring produces it (E173).")
    d = delta_of(np.exp(rng.uniform(0, 8.2, size=(4_000_000, 3))))
    dl = delta_of(LEP[None, :])[0]
    R(f"  Brannen phase from data: delta = {dl:.6f} (2/9 = {2 / 9:.6f}); P(|delta - 2/9| < 6e-6 | random triple, W=8.2) = "
      f"{np.mean(np.abs(d - 2 / 9) < 6e-6):.1e}")
    R("  [delta and Q are not independent: Q = 2/3 is the condition under which Brannen's form applies]")

    R.section("B. Integer ladders m_i = M eps^{n_i}: how often do they work?")
    R("  sorted masses, r1 = ln(m_mu/m_e), r2 = ln(m_tau/m_mu); ladder (a, b) integers <= 6 with r1 = a x,")
    R("  r2 = b x for one x = -ln eps. Score = worst relative error of the two ratios.")
    lad = [(a, b) for a in range(1, 7) for b in range(1, 7)]
    A_ = np.array([l[0] for l in lad], float)
    B_ = np.array([l[1] for l in lad], float)

    def best_ladder(r1, r2):
        x1, x2 = r1 / A_, r2 / B_
        x = 2 * x1 * x2 / (x1 + x2)
        err = np.maximum(np.abs(A_ * x - r1) / r1, np.abs(B_ * x - r2) / r2)
        i = int(np.argmin(err))
        return err[i], (int(A_[i]), int(B_[i]), x[i])
    r1 = np.log(LEP[1] / LEP[0])
    r2 = np.log(LEP[2] / LEP[1])
    e0, (a0, b0, x0) = best_ladder(r1, r2)
    R(f"  leptons: ln(mu/e) = {r1:.4f}, ln(tau/mu) = {r2:.4f}, ratio {r1 / r2:.3f}")
    R(f"  best ladder: (n_e - n_mu, n_mu - n_tau) = ({a0}, {b0}), eps = e^-{x0:.3f} = {np.exp(-x0):.4f};"
      f" worst relative error {e0 * 100:.1f}%")
    errs = []
    for _ in range(4000):
        lm = np.sort(rng.uniform(0, 8.15, 3))
        errs.append(best_ladder(lm[1] - lm[0], lm[2] - lm[1])[0])
    errs = np.array(errs)
    R(f"  random triples (same spread): fraction with an equally good ladder: {np.mean(errs <= e0):.2f};"
      f" median best error {np.median(errs) * 100:.1f}%")
    R("  => ladders with integers up to 6 describe a random mass triple about as well as the leptons: no evidence.")

    R.section("C. Scorecard: quantum-medium mass mechanisms tried (E170-E175)")
    rows = [
        ("Critical Ising ring (E8), E170", "0", "m2/m1, m3/m1", "1.6188(9), 1.978(10): as E8", "ratios O(1); leptons need 207, 3477"),
        ("Small mass needs |h-J| ~ 1e-23, E170", "1", "scale only", "tuning (hierarchy problem)", "not natural"),
        ("Casimir energy fixes loop size, E171", "0 (given fields)", "M l", "M l <= 12.2; electron needs 103", "ruled out (1e40 fields)"),
        ("Running coupling (transmutation), E171", "1 coupling ~0.1", "a scale 1e-22", "works (QCD proton)", "gives a scale, not 3 ratios"),
        ("Even ring of 6 folds, E172", "2 (t, flux)", "sum rule m3 = m1 + m2", "tau off by 18,564 sigma", "ruled out"),
        ("Any Z3-symmetric nearest-hop ring, E173", "3 (t_a, t_b, flux)", "m_max^2/sum m^2 <= 2/3", "leptons 0.9965", "ruled out (proved)"),
        ("Uneven ring, 6 gaps + flux, E172", "7", "none (2 ratios from 7 inputs)", "fits with gaps up to 3.8/M", "possible, no prediction"),
        ("Ring chooses its own flux/spacing, E174", "2 (m/M, g)", "(1,1,2)t or (0,1,1)t", "no hierarchy; window m/M ~ 1.06", "ruled out"),
        ("Integer ladder (Froggatt-Nielsen), E175", "1 + 3 integers", "none", "fits any triple equally", "no evidence"),
        ("Koide Q = 2/3, E173/E175", "0 (fixed form)", "Q to 5e-6", "holds (-0.4 sigma); p ~ 1e-5 before look-elsewhere", "no mechanism found"),
    ]
    R("  mechanism | free inputs | what it predicts | result | verdict")
    for r in rows:
        R("  " + " | ".join(r))
    R("  No mechanism turns fewer than 3 numbers into the three lepton masses AND matches them.")

    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    a_ = ax[0]
    a_.semilogy([r[0] for r in res], [r[1] for r in res], "o-", color=S1)
    a_.set_xlabel("width of the random log-mass range W (ln units)")
    a_.set_ylabel("P(|Q - 2/3| < 5e-6)")
    a_.set_title("A. Koide's Q: chance of landing on 2/3")
    a_.annotate("leptons' own spread", (res[0][0], res[0][1]), xytext=(14, 3e-6), color=INK_2, fontsize=9,
                arrowprops=dict(arrowstyle="->", color=MUTED))
    a_.set_ylim(2e-6, 3e-5)
    a_ = ax[1]
    a_.hist(errs, bins=40, color=S1, alpha=0.85)
    a_.axvline(e0, color=S2, lw=2, label=f"leptons: {e0 * 100:.1f}%")
    a_.set_xlabel("best integer-ladder error (worst ratio)")
    a_.set_ylabel("random mass triples (of 4000)")
    a_.set_title("B. Integer ladders fit any triple")
    a_.legend(loc="upper right")
    a_ = ax[2]
    a_.axis("off")
    cell = [["Critical E8 ring", "0", "1.618, 1.989 (O(1))", "no leptons"],
            ["Casimir loop size", "0", "M l<=12 (need 103)", "ruled out"],
            ["Even ring", "2", "tau 18564 sigma off", "ruled out"],
            ["Any Z3 ring", "3", "f<=2/3; leptons 0.9965", "ruled out"],
            ["Self-chosen ring", "2", "(1,1,2) or (0,1,1)", "ruled out"],
            ["Uneven ring", "7", "fits, predicts nothing", "possible"]]
    tb = a_.table(cellText=cell, colLabels=["mechanism", "inputs", "result", "verdict"], loc="center", cellLoc="left",
                   colWidths=[0.30, 0.10, 0.42, 0.18])
    tb.auto_set_font_size(False)
    tb.set_fontsize(7.5)
    tb.scale(1.25, 1.9)
    a_.set_title("C. Mass mechanisms: none predicts the leptons")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    R.save()


if __name__ == "__main__":
    main()
