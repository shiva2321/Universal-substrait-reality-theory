"""
r275 / E271 -- One wall behind five kills: "the lepton's mass is its own confined energy" cannot be point-like.

Several ruled-out ideas for the lepton masses look different (pressure bag E191, knotted soliton E220, closed string
E245, point-defect cloud E267, energy levels E267) but they all say the same thing: the mass IS the energy of a
relativistic field confined in a region of size R.  Then the uncertainty principle gives  M c^2 * R >= kappa * hbar c,
with kappa about 2 for real solitons and bags (E191: 1.99 minimum; E220: >= 2; the proton bag has 4.0).
The electron is point-like to R < 2.8e-19 m (LEP Bhabha, as used in E191), so kappa <= m c R/hbar ~ 7e-7.

This script (a) puts all of them on one line, (b) lists real objects that DO beat the wall and what protects them
(the pion: kappa = 0.47), so the exits are known, (c) re-checks two more roles of the killed ideas (a pressure bag as
the neutrino, a restored rest-frame matter with an emergent-Lorentz renormalisation-group flow).

[typed] = numbers written from memory/literature, not re-derived here.  Sizes used for mu and tau are the electron's
limit (assumed, as in E191).  Run: python3 research/r275_compton_wall_and_exits.py  (instant)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r275_compton_wall_and_exits"
R = Report(NAME)
HBARC = 197.3269804          # MeV fm
FM = 1e-15

m = {"electron": 0.51099895, "muon": 105.6583755, "tau": 1776.93}   # MeV
R_LIM = 2.8e-19 / FM         # fm, point-like limit for the electron (LEP Bhabha, as in E191); assumed for mu, tau
KAPPA_MIN = 1.99             # E191 minimum of M R_rms / (hbar c) for a trapped relativistic wave

R.section("A. The wall: kappa = M c^2 R / (hbar c) must be >= about 2 for a confined relativistic field")
for n, mm in m.items():
    kappa_max = mm * R_LIM / HBARC
    R(f"  {n:9s}: kappa allowed by point-likeness (R < {R_LIM * FM:.1e} m) = {kappa_max:.2e};  wall needs >= {KAPPA_MIN}:"
      f"  too big by x{KAPPA_MIN / kappa_max:.2e}   (E191 bag: 2.7e6, 1.3e4, 7.9e2)")
    m[n] = (mm, kappa_max, KAPPA_MIN / kappa_max)

R("")
R("  The same wall in the other kills (numbers from the entries, not recomputed):")
R("    pressure bag         E191: 2.7e6 / 1.3e4 / 7.9e2   (e / mu / tau)")
R("    closed string loop   E245: 8.7e6 / 4.2e4 / 2.5e3")
R("    knotted soliton      E220: kappa >= 2 for every real soliton, against <= 7e-7 needed for the electron")
R("    point-defect cloud   E267: M >= sqrt(4 pi K hbar c): 1e23 electron masses with gravity's stiffness")
R("    vibration levels     E267: not a size problem; photon decay needs 1e-17 to 1e-28 suppression")
R("  => one theorem, not five failures: 'mass = confined field energy' is dead for point-like leptons.")

R.section("B. Real objects that beat the wall (the exits), with kappa = m c R_rms / (hbar c)")
objs = [("proton", 938.272, 0.841), ("neutron", 939.565, 0.80), ("pion (charged)", 139.570, 0.659),
        ("kaon (charged)", 493.677, 0.56), ("deuteron", 1875.61, 2.13), ("alpha particle", 3727.38, 1.68)]
for n, mm, rr in objs:
    k = mm * rr / HBARC
    R(f"  {n:16s} M = {mm:9.3f} MeV, R_rms = {rr:5.3f} fm [typed]: kappa = {k:5.2f}   " + ("BEATS the wall (kappa < 2)" if k < KAPPA_MIN else "obeys the wall"))
R("  The pion and kaon beat it: they are pseudo-Goldstone bosons of an approximate chiral symmetry, and m^2 ~ m_quark.")
R(f"  A composite electron at the point-like limit would need kappa = {m['electron'][1]:.1e}, i.e. {0.4660 / m['electron'][1]:.1e} times")
R("  smaller than the pion's.  So the only exits are: (1) a symmetry-protected zero mode with a small breaking parameter")
R("  (the E70/E71 overlap route), (2) a very soft stiffness (E267: 1e-46), (3) dimensional transmutation (E171).  All three")
R("  turn the question into 'what sets one small number', and the wall then says how small: epsilon = m R / hbar c.")
R("  epsilon needed (R at the limit): " + ", ".join(f"{n} {m[n][1]:.1e}" for n in m))
R("  (ratios 207 and 3477 reappear as 1 : 207 : 3477 in epsilon, i.e. the hierarchy is unchanged by this argument.)")

R.section("C. Pressure bag in a new role: as the neutrino (no charged-lepton size bound)")
for mnu_ev in (0.0095, 0.05):
    r_bag = 2 * 1.97327e-7 / mnu_ev          # m: R >= 2 hbar c / (m c^2) with hbar c = 1.97327e-7 eV m
    R(f"  neutrino of {mnu_ev * 1000:.1f} meV: R >= {r_bag * 1e6:.1f} micrometres for a trapped wave")
R("  The dark-energy bag of E191 (B = rho_Lambda) gives 9.6 meV in 56 micrometres: a neutrino-like mass, but ~1e13 times")
R("  bigger than the neutrino's weak-interaction size (charge-radius and nu-e scattering bounds ~ 1e-18 m, [typed]).")
R("  VERDICT: killed again; the coincidence with the neutrino mass scale is numerology (E191 ~ 6 %).")

R.section("D. Rest-frame matter in a new role: Lorentz invariance emerging from a renormalisation-group flow")
L_UV, MU_IR = 1.22e19, 1.0                 # GeV
S_needed = 1e23                            # speed differences must be below ~1e-23 (E80)
gamma_needed = math.log(S_needed) / math.log(L_UV / MU_IR)
R(f"  If speed differences flow as dc ~ (mu/Lambda)^gamma from an O(1) start at the Planck scale, reaching 1e-23 at 1 GeV")
R(f"  needs gamma >= ln(1e23)/ln({L_UV:.2e}/1) = {gamma_needed:.2f}.")
for lab, g2 in (("one-loop QED-size coupling alpha=1/137", 1 / 137), ("SM weak coupling alpha_2 = 0.034", 0.034),
                ("top Yukawa y^2/4pi = 0.08", 0.08), ("strong coupling alpha_s = 0.1 at 100 GeV", 0.1)):
    gam = g2 / math.pi            # generous: gamma ~ alpha/pi times O(1)
    R(f"  {lab:44s}: gamma ~ alpha/pi = {gam:.3f}  -> reaches {math.exp(-gam * math.log(L_UV / MU_IR)):.1e} (needs 1e-23)")
R(f"  A perturbative flow shrinks the difference by only a factor 1.1 to 4 (not 1e23); the needed gamma is {gamma_needed:.1f} (order 1: a strongly coupled fixed point).")
R("  [guess] emergent-Lorentz exponents at known critical points are well below 1 (typed from memory).  So the 'tuning 1e-23'")
R("  cost of A is not removed by running; it would need a strongly coupled fixed point with gamma >~ 1.2.  Kill stands.")

R.section("E. Texture waves as a thermal gas (E210's 4.4): a bound instead of a kill")
coef = (8.0 / 7.0) * (11.0 / 4.0) ** (4.0 / 3.0)            # delta N_eff for 2 bosonic dof at T = T_gamma
R(f"  two transverse texture modes at the CMB temperature give delta N_eff = {coef:.2f}  (E210: 4.4)")
for lim, name in ((0.3, "Planck+BAO 95 % (N_eff = 2.99 +- 0.17) [typed]"), (0.5, "a looser 0.5")):
    ratio = (lim / coef) ** 0.25
    R(f"  delta N_eff < {lim}: texture-wave gas must be colder than {ratio:.2f} x T_CMB  ({name})")
R("  so a thermal texture background is allowed only if it never shared the photon bath: that is a bound on the heating of")
R("  the texture, and on any early-universe process that dumps energy into it, not a kill of the texture itself.")
R.save()

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, ax = plt.subplots(figsize=(7, 4.2))
names = ["electron", "muon", "tau"]
ks = [m[n][1] for n in names]
ax.axhline(KAPPA_MIN, color=INK_2, lw=1)
ax.text(0.02, KAPPA_MIN * 1.25, "wall: kappa >= 2 for any confined field", color=INK_2, fontsize=9)
ax.bar(range(3), ks, color=[S1, S2, S3], width=0.5)
ax.scatter([3.4, 4.0, 4.6], [mm * rr / HBARC for _, mm, rr in objs[:3]], color=INK_2, zorder=3)
for x, (n, mm, rr) in zip([3.4, 4.0, 4.6], objs[:3]):
    ax.text(x, mm * rr / HBARC * 1.3, n.split()[0], ha="center", fontsize=8, color=INK_2)
ax.set_yscale("log")
ax.set_xticks(list(range(3)) + [3.4, 4.0, 4.6])
ax.set_xticklabels(["e (limit)", "mu (limit)", "tau (limit)", "p", "n", "pi"])
ax.set_ylabel("kappa = M c^2 R / (hbar c)")
ax.set_title("Point-like leptons sit 3 to 6 decades under the confined-energy wall")
save_fig(fig, NAME, "overview")
