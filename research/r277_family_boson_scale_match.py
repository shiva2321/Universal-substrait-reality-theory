"""
r277 / E273 -- "QED dressing of Koide" was ruled out (E261: +1.15e-3 shift, 226 sigma).  Is it revivable with a
Sumino-type family-gauge sector, and what does the cancellation really cost?

E261 said the cancelling family-boson term must equal the QED one to f = 1 +- 0.44 % and called that a coupling tuned
to 0.4 %.  But the published condition (Sumino 2009, arXiv:0812.2103) is a statement about RUNNING couplings:

        alpha(m_tau)  =  alpha_F(g_F v_3) / 4          (alpha_F = g_F^2/4pi, evaluated at the family-boson scale)

and a coupling that runs only logarithmically turns a 0.44 % window in alpha_F into a window in SCALE.  This script
computes (1) what alpha(m_tau) and the target alpha_F are, (2) where the SM SU(2) coupling alone reaches that value
(the paper unifies U(3)_F with SU(2)_L at 1e2..1e3 TeV), (3) the width of the 0.44 % window in the scale, (4) what
that costs in bits for several priors, and (5) a consistency check of the coupling used in the repository's
koide_anomaly/rg_flow/sumino_mechanism.py.

What it does NOT do: a real one-loop family-boson self-energy (flavour-off-diagonal loops).  The cancellation
condition is taken from the paper, not re-derived.  Running of alpha_F uses the SM SU(2) beta function as a stand-in
(extra U(3) fields would change it).  All of this is [guess]-level for the cost; [computed] for the arithmetic.

Run: python3 research/r277_family_boson_scale_match.py   (instant; needs numpy, matplotlib)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from r266_pole_vs_bare_masses import M as LEPTON_M, SQ, alpha_run, koide, sigma_Q  # noqa: E402

NAME = "r277_family_boson_scale_match"
R = Report(NAME)

# ---- inputs -------------------------------------------------------------------------------------------------------
MZ = 91.1876                     # GeV
ALPHA2_INV_MZ = 29.58            # MS-bar, typed (g2 = 0.652)
B2 = -19.0 / 6.0                 # SM SU(2) one-loop coefficient: d(1/alpha)/d ln mu = -b/(2 pi)
MTAU = 1.77693                   # GeV

Q0 = koide(LEPTON_M)
SQ0 = sigma_Q(LEPTON_M, SQ)
shift = 1.15e-3                  # E261 (r266) first-order QED shift of Q
tol = SQ0 / shift                # f must equal 1 within this (E261: 0.44 %)

R.section("A. The target coupling")
a_tau = alpha_run(MTAU * 1000.0)
R(f"  alpha(m_tau) = 1/{1 / a_tau:.2f}  (one-loop running with e, mu, tau and quarks, as in r266)")
aF = 4.0 * a_tau
R(f"  condition  alpha_F(g_F v_3) = 4 alpha(m_tau) = {aF:.5f}  = 1/{1 / aF:.2f};  g_F^2 = {4 * math.pi * aF:.4f}, g_F = {math.sqrt(4 * math.pi * aF):.4f}")
R(f"  measured Q = {Q0:.7f} +- {SQ0:.1e};  E261 shift {shift:.2e};  f must be 1 within {tol * 100:.2f} %")

R.section("B. Where does the SM SU(2) coupling reach alpha_F, and how wide is the 0.44 % window in scale?")


def inv_alpha2(mu):
    return ALPHA2_INV_MZ - B2 / (2 * math.pi) * math.log(mu / MZ)


ln_mu = (1.0 / aF - ALPHA2_INV_MZ) / (-B2 / (2 * math.pi))
mu_star = MZ * math.exp(ln_mu)
R(f"  d(1/alpha_2)/d ln mu = {-B2 / (2 * math.pi):.4f};  alpha_2 = alpha_F at mu* = {mu_star:.3e} GeV = {mu_star / 1e3:.0f} TeV")
dln = tol * (1.0 / aF) / (-B2 / (2 * math.pi))
R(f"  a {tol * 100:.2f} % window in alpha_F is a window of +-{dln:.3f} in ln mu, i.e. mu* x/ {math.exp(dln):.2f} "
  f"({mu_star * math.exp(-dln) / 1e3:.0f} to {mu_star * math.exp(dln) / 1e3:.0f} TeV)")
R("  The paper puts the U(3)/SU(2)_L unification at 1e2 to 1e3 TeV and says it must be tuned by a factor 3:  mu* is inside it.")

R.section("C. What that costs (log-uniform prior on the scale; bits = -log2 of the probability of landing in the window)")
width = 2 * dln
for lab, lo, hi in (("1e2 .. 1e3 TeV (the paper's range)", 1e5, 1e6),
                    ("1 .. 1e4 TeV", 1e3, 1e7),
                    ("1 TeV .. Planck (1.2e19 GeV)", 1e3, 1.22e19)):
    p = min(1.0, width / math.log(hi / lo))
    R(f"  prior {lab:36s}: probability {p * 100:5.1f} %  = {-math.log2(p):.1f} bits")
R(f"  compare: a bare coupling tuned to {tol * 100:.2f} % on a linear prior of order 1 would be ~{-math.log2(2 * tol / 1.0):.1f} bits;")
R("  the running turns it into a few bits.  E261's reading ('an exact group-theory ratio is needed') was too pessimistic;")
R("  the cost is one scale matched to +-34 %, plus whatever fixes the group factor 4 and the Koide tree relation itself.")
R("  This does NOT remove the main cost: the tree-level relation (u^2 = 2, 16 bits, E266) is still an input here.")

R.section("D. Consistency check against the repository's own Sumino script")
g2_repo = 6 * math.pi * a_tau
aF_repo = g2_repo / (4 * math.pi)
R(f"  koide_anomaly/rg_flow/sumino_mechanism.py sets g_F^2 = 6 pi alpha  ->  alpha_F = 1.5 alpha = {aF_repo:.5f}")
R(f"  published condition                                    alpha_F = 4 alpha   = {aF:.5f};  ratio {aF / aF_repo:.2f}")
R("  The repository's value is 'by construction' (E261 said so).  The two may differ by a generator-normalisation")
R("  convention, but that has to be checked before any FCNC bound from the script is quoted.  FLAG, not resolved.")
G_F = 1.1663787e-5
for lab, g2 in (("repo (alpha_F = 1.5 alpha)", g2_repo), ("paper (alpha_F = 4 alpha)", 4 * math.pi * aF)):
    for br, name in ((1e-12, "SINDRUM mu->3e 1e-12"), (1e-16, "Mu3e goal 1e-16")):
        mA = math.sqrt(g2 / (4 * G_F * math.sqrt(br)))
        R(f"  crude tree-level scale  M >= sqrt(g^2/(4 G_F sqrt(BR))): {lab:30s} {name:22s}: {mA / 1e3:6.0f} TeV   [crude; ignores mixing]")

R.section("E. Plain reading")
R("  1. The 'QED dressing of Koide' kill stands for a plain grain-scale Yukawa pattern (226 sigma).")
R("  2. A Sumino-type family sector revives it at a modest extra price: one scale matched to a factor 1.3, i.e. 2 to 6 bits,")
R("     and the matching scale (about 210 TeV for SU(2) alone) falls in the range the paper quotes.  It also needs the")
R("     family bosons to exist: tree-level flavour physics (mu -> e) sets their mass at tens to hundreds of TeV or more.")
R("  3. Nothing here derives the 4 in alpha = alpha_F/4 or the tree-level u^2 = 2.  It moves one coincidence (Koide at the")
R("     pole) into one matching condition (+ the tree relation), and the real one-loop check is still open.")
R.save()

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, ax = plt.subplots(figsize=(6.4, 4.2))
mus = np.logspace(2, 8, 200)
ax.plot(mus, [1.0 / inv_alpha2(m) for m in mus], color=S1, label="SM alpha_2 (one loop)")
ax.axhline(aF, color=S2, label="4 alpha(m_tau) = 0.0300")
ax.axhspan(aF * (1 - tol), aF * (1 + tol), color=S2, alpha=0.25)
ax.axvspan(1e5, 1e6, color=S3, alpha=0.12, label="paper's unification range")
ax.set_xscale("log")
ax.set_xlabel("scale mu (GeV)")
ax.set_ylabel("coupling")
ax.set_ylim(0.026, 0.036)
ax.set_title("Family coupling match: a 0.44 % window is a x/1.3 window in scale")
ax.legend(fontsize=8)
save_fig(fig, NAME, "overview")
