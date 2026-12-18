"""
r274 / E269 -- Exponential ratios from tunnelling / overlap integrals, and the combined score of Shivam's lepton picture.

Shivam's point 5: ratios like 207 and 3477 'typically come from tunnelling barriers or overlap integrals between a defect and the
surrounding grains', not from simple harmonics.  Test it concretely.

Parts
  A  the three exponents x_k = ln(M_ref / m_k) for several reference scales, how sharply each has to be known
     (an exponential amplifies: relative error in the geometry x 50 = relative error in the mass)
  B  law/site census: exponent = kappa f(n) with f = n (linear), n^2 (Gaussian overlap), sqrt n (WKB), integer sites 0..7.
     M and kappa are free, so ONE ratio is tested: R = ln(m_mu/m_e) / ln(m_tau/m_mu) = 1.889.  How well does the best
     pattern fit, and how often does a random triple fit as well?
  C  do the exponents follow a Brannen/strain triple with a nice amplitude or phase?
  D  scorecard of the whole picture (cloud defect + strain triple + exponent), inputs versus outputs.

Run: OMP_NUM_THREADS=1 python3 research/r274_exponential_ratios_and_combined_census.py    (~10 s)
"""
import itertools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import m_e_MeV, m_mu_MeV, m_tau_MeV  # noqa: E402

NAME = "r274_exponential_ratios_and_combined_census"
R = Report(NAME)
rng = np.random.default_rng(274)
M = np.array([m_e_MeV[0], m_mu_MeV[0], m_tau_MeV[0]])          # MeV
SIG = np.array([m_e_MeV[1], m_mu_MeV[1], m_tau_MeV[1]])
REL = SIG / M
L = np.log(M)

# =============================================================================================================
R.section("A. The three exponents and how well each must be known")
refs = (("Planck mass 1.2209e22 MeV", 1.2209e22), ("GUT 1e16 GeV", 1e19), ("Higgs vev 246.22 GeV", 2.4622e5), ("m_tau", M[2]))
for name, mref in refs:
    x = np.log(mref / M)
    R(f"  M_ref = {name:26s}  x_e, x_mu, x_tau = {x[0]:8.4f} {x[1]:8.4f} {x[2]:8.4f}")
R(f"  differences (independent of M_ref): ln(m_mu/m_e) = {L[1] - L[0]:.6f} +- {math.hypot(REL[0], REL[1]):.1e},"
  f"  ln(m_tau/m_mu) = {L[2] - L[1]:.6f} +- {math.hypot(REL[1], REL[2]):.1e}")
R(f"  ratio R = {(L[1] - L[0]) / (L[2] - L[1]):.5f}")
x_pl = np.log(1.2209e22 / M)
R("  Amplification: m = M exp(-x) -> d m / m = dx.  With x ~ 50 (Planck), a geometric parameter must be known to")
R(f"     {REL[0] / x_pl[0]:.0e} (e), {REL[1] / x_pl[1]:.0e} (mu), {REL[2] / x_pl[2]:.0e} (tau) of itself to reproduce the measured masses;")
R("     with an exponent quadratic in a distance (Gaussian overlap) twice as sharply.  Any 'natural' symmetric geometry gives")
d16 = 16 / 3 - (L[1] - L[0])
R(f"     simple numbers; the measured differences 5.33160 and 2.82243 are not simple (16/3 = 5.33333 is {d16:.1e} off = "
  f"{d16 / math.hypot(REL[0], REL[1]):.0e} sigma).")

# =============================================================================================================
R.section("B. Law and site-pattern census: one ratio R is all that the exponent picture can test")
Rl = (L[1] - L[0]) / (L[2] - L[1])
laws = {"linear n": lambda n: n, "Gaussian n^2": lambda n: n ** 2, "WKB sqrt(n)": lambda n: np.sqrt(n)}
pats = [t for t in itertools.combinations(range(8), 3)]            # n_tau < n_mu < n_e
menu = []
for lname, f in laws.items():
    for (nt, nm, ne) in pats:
        d1 = f(ne) - f(nm)
        d2 = f(nm) - f(nt)
        menu.append((lname, (ne, nm, nt), d1 / d2))
Rm = np.array([m[2] for m in menu])
R(f"  menu: {len(menu)} (law, sites) combinations; leptons R = {Rl:.4f}")
miss = np.abs(Rm / Rl - 1)
order = np.argsort(miss)
R("  best matches (law, sites n_e,n_mu,n_tau, predicted R, miss):")
for i in order[:8]:
    R(f"    {menu[i][0]:13s} sites {menu[i][1]}  R = {Rm[i]:.4f}  miss {100 * miss[i]:.2f}%")
best_l = miss.min()
sigR = math.hypot(math.hypot(REL[0], REL[1]) / (L[1] - L[0]), math.hypot(REL[1], REL[2]) / (L[2] - L[1]))
R(f"  -> best miss {100 * best_l:.2f}% while the masses fix R to {sigR:.0e}: a fit this loose says nothing")

NR = 200000
g = np.sort(rng.uniform(0, 1, size=(NR, 3)), axis=1)
Rr = (g[:, 1] - g[:, 0]) / (g[:, 2] - g[:, 1])
bm = np.abs(Rm[None, :] / Rr[:, None] - 1).min(axis=1)
pct = (bm <= best_l).mean()
R(f"  random log-uniform mass triples ({NR:,}): {100 * pct:.1f}% fit the menu at least as well as the leptons do (leptons are typical)")
for tol in (0.01, 0.001, 1e-4):
    R(f"    fraction fitted within {100 * tol:g}%: {100 * (bm <= tol).mean():.2f}%   (menu of {len(menu)}: look-elsewhere factor ~{(bm <= tol).mean() / (2 * tol):.0f}x single-pattern)")
R("  (E222: x = kappa Q^p with integers Q <= 300 gave 0.4-1.8% -- same conclusion with a bigger menu here.)")

# =============================================================================================================
R.section("C. Do the exponents themselves form a strain/Brannen triple with a nice amplitude or phase?")


def lode(y):
    p = y.sum()
    d = y - p / 3
    q = (d ** 2).sum()
    rho = math.sqrt(2 * q / 3)
    c3 = max(-1, min(1, 4 * d[0] * d[1] * d[2] / rho ** 3))
    return 6 * q / p ** 2, math.acos(c3) / 3


R("  exponent x_k = c (1 + u cos(phi + 2 pi k/3))^pw ;  y = x^(1/pw) is Brannen with amplitude u and phase phi")
R("  pw = 1 (linear), 2 (Gaussian-type: y = sqrt x), 1/2 (y = x^2), 3:")
tab = []
for name, mref in refs[:3]:
    x = np.log(mref / M)
    for pw in (0.5, 1, 2, 3):
        u2, ph = lode(x ** (1 / pw))
        tab.append((name, pw, u2, ph))
        R(f"    M_ref = {name:26s} pw = {pw:>3}:  u^2 = {u2:9.5f}   phi = {ph / math.pi:.5f} pi  (cos 3phi = {math.cos(3 * ph):+.4f})")
ph1 = lode(np.log(refs[0][1] / M))[1]
R(f"  -> u^2 runs from 0.001 to 1.1 depending on the reference scale and law; none sits at 1/2, 1 or 2.  For pw = 1 the phase does not")
R(f"     depend on M_ref (a shift of all x leaves the deviator unchanged): phi = {ph1 / math.pi:.5f} pi, which is {100 * abs(ph1 / (math.pi / 9) - 1):.2f}% from")
R("     pi/9, against a measurement error of ~1e-5: no match.  The exponent triple has no Koide-type structure of its own")
R("     (Koide is a property of sqrt m, not of ln m).")

# =============================================================================================================
R.section("D. Scorecard: Shivam's whole picture (r272-r274) versus what it explains")
rows = [
    ("1  electron = point defect, mass = stressed cloud", "needs orientation stiffness 1e-46 of gravity's, i.e. hierarchy moved into K; spin 1/2 point defect not available (pi_2(SO(3)) = 0)", "no number predicted"),
    ("2  e, mu, tau = one defect at different vibration levels", "dense forest of levels (2e7 below the muon in 3-D); needs radiative suppression 1e-17..1e-28; equal rungs miss muon by 5e4 sigma", "ruled out as vibration, label only"),
    ("3  3x3 strain triple, 45 degrees", "Brannen form is an identity for any strain matrix; isotropic energy up to degree 5 gives only 1 or 2 distinct values; 45 degrees is a 5e-6 window (6e-5 given the hierarchy), no lock", "no lock; Koide stays an input"),
    ("4  hard cutoff after mode three", "exactly 3 bound states = 3.4-3.6 bits of tuning; the 3 levels do not give 207 and 17 (best miss 1.5-2.3 e-folds)", "3 is an integer input"),
    ("5  ratios from tunnelling / overlap", "any exponent law fits the one testable ratio R only to ~5%, which ~80% of random triples also do; exponents have no Koide structure", "no better than random triples"),
]
for a, b, c_ in rows:
    R(f"  {a}")
    R(f"      {b}")
    R(f"      -> {c_}")
R("")
R("  Inputs of the combined picture: scale, u^2 (or the 45-degree lock), Lode angle, stiffness K (46 orders), cutoff 3.")
R("  Outputs: m_e, m_mu, m_tau and Koide.  Net: three masses from three numbers plus one tuned hierarchy; no new prediction.")

# ---- figure -----------------------------------------------------------------------------------------------
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
style(plt)
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
a = ax[0]
w = 0.25
for j, (name, mref) in enumerate(refs[:3]):
    a.bar(np.arange(3) + (j - 1) * w, np.log(mref / M), w, color=(S1, S2, S3)[j], label=name.split(" ")[0] if j else "Planck")
a.set_xticks(range(3))
a.set_xticklabels(["e", "mu", "tau"])
a.set_ylabel("x = ln(M_ref / m)")
a.set_title("The three e-fold exponents")
a.legend()
b = ax[1]
b.hist(np.log10(np.maximum(bm, 1e-6)), bins=60, color=S3, alpha=0.8)
b.axvline(math.log10(best_l), color=S2, lw=2)
b.set_xlabel("log10 best miss of the menu on R (random triples)")
b.set_ylabel("count")
b.set_title("Leptons (orange) among random triples")
save_fig(fig, NAME, "exponents_and_census")
R.save()
