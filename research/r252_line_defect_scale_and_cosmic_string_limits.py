"""
r252 / E247 -- If the medium has line defects ("strings"), how heavy may they be? (cosmic-string limits)

Shivam: "the strings are just a type of waves ... test and explore". If the medium's strings are real line defects, a network of
them may have been made in the early stirring (E210) and can be looked for. This script only converts scales; it does not
simulate a network.

Facts used (all labelled):
  * BPS Abelian-Higgs string: tension mu = 2 pi eta^2 (computed in r245, eps(beta=1) = 1 to 1e-6), |phi| = eta far away.
  * Gravity of a straight string: no Newtonian pull, cone with deficit angle 8 pi G mu (r250, exact virial result).
  * Limits on G mu are TYPED IN from the literature, not recomputed:
      - CMB (Planck): G mu < about 1e-7 (from memory; Planck 2013 and 2015 papers give a few 1e-7 depending on string model).
      - Pulsar timing (NANOGrav 15-year, arXiv:2404.02705, fetched 2026-12-14): Nambu-Goto loop network that explains the signal
        has log10 G mu in [-11.99, -9.90] (68%), string-only fit [-10.34, -10.04]; this is a FIT to the signal, not a detection.
  * G = 6.70883e-39 GeV^-2, hbar c = 0.1973269804 GeV fm, 1 GeV = 1.78266192e-27 kg.

Nothing fitted. Run:  python3 research/r252_line_defect_scale_and_cosmic_string_limits.py   (a second)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r252_line_defect_scale_and_cosmic_string_limits"
rep = Report(NAME)

G = 6.70883e-39        # GeV^-2
HBARC = 0.1973269804   # GeV fm
GEV_KG = 1.78266192e-27
GEV_J = 1.602176634e-10  # 1 GeV in joule
FM_M = 1e-15
MP = 1 / np.sqrt(G)    # Planck mass in GeV (G = 1/MP^2), 1.2209e19


def main():
    rep.section("A. Tension, G mu and deficit angle for a BPS string of scale eta")
    rep(f"  Planck mass (G = 1/MP^2): MP = {MP:.4e} GeV.  mu = 2 pi eta^2,  G mu = 2 pi (eta/MP)^2,  deficit angle = 8 pi G mu.")
    rep("  scale                     eta [GeV]   mu [GeV^2]    mu [kg/m]     G mu        deficit angle [arcsec]")
    scales = [
        ("hadronic flux tube (sigma)", None),
        ("electroweak (v/sqrt2)", 246.22 / np.sqrt(2)),
        ("1e9 GeV", 1e9),
        ("1e12 GeV", 1e12),
        ("1e14 GeV", 1e14),
        ("1e15 GeV", 1e15),
        ("GUT 2e16 GeV", 2e16),
        ("Planck", MP),
    ]
    rows = []
    for name, eta in scales:
        if eta is None:
            mu = 0.1843  # GeV^2, from the Regge fit (r248)
            eta_eff = np.sqrt(mu / (2 * np.pi))
        else:
            eta_eff = eta
            mu = 2 * np.pi * eta**2
        gmu = G * mu
        # mass per length: mu [GeV^2] = mu [GeV per GeV^-1] and 1 GeV^-1 = HBARC fm, so mu/HBARC GeV per fm
        mu_gev_per_fm = mu / HBARC
        mu_kg_per_m = mu_gev_per_fm * GEV_KG / FM_M
        deficit = 8 * np.pi * gmu * (180 / np.pi) * 3600
        rows.append((name, eta_eff, mu, mu_kg_per_m, gmu, deficit))
        rep(f"  {name:26s}{eta_eff:10.3e}  {mu:11.3e}  {mu_kg_per_m:11.3e}  {gmu:10.3e}  {deficit:12.3e}")
    rep("  (For the hadronic line eta is the BPS-equivalent scale sqrt(sigma / 2 pi); the hadronic tube is not a BPS Higgs string, see E243.)")

    rep.section("B. How big may eta be?")
    for lab_, gmu in [("CMB Planck, G mu < 1e-7 (from memory)", 1e-7),
                      ("pulsar timing, G mu = 1e-10 (NANOGrav 15-yr Nambu-Goto fit centre-ish)", 1e-10),
                      ("pulsar timing 68% range, low end 10^-11.99", 10**-11.99),
                      ("pulsar timing 68% range, high end 10^-9.90", 10**-9.90)]:
        eta = np.sqrt(gmu / (2 * np.pi)) * MP
        rep(f"  {lab_:72s} eta = {eta:.3e} GeV  (mu^(1/2) = {np.sqrt(2 * np.pi) * eta:.2e} GeV)")
    rep(f"  G mu = 1: eta = MP/sqrt(2 pi) = {MP / np.sqrt(2 * np.pi):.3e} GeV. A string of PLANCK-scale tension has G mu = {2 * np.pi:.2f} and a deficit")
    rep("  angle 8 pi G mu = 158 rad (25 full turns): not a small gravitating defect at all (the weak-field cone formula is meaningless there).")

    rep.section("C. What this says about 'strings are just waves in the medium' (reading, no new computation)")
    rep("  1. A line defect of Planck-scale tension cannot be an ordinary cosmological string: it is excluded by a factor 6e7 in G mu (about 8e3 in eta).")
    rep("     So if the medium's elementary line were string-theory-like (tension ~ MP^2) it could not exist freely in space today.")
    rep("  2. The tension that IS allowed (eta <~ 1.5e15 GeV from the CMB, ~5e13 GeV from the pulsar-timing fit) is 4 to 5.5 orders below Planck.")
    rep("     Our own line-like objects, hadronic flux tubes, sit about 30 orders lower again (G mu ~ 1e-39).")
    rep("  3. Where such a network would come from: a phase transition early in the medium's history (the 'first stirring' of E210).")
    rep("     Field-theory (vortex) strings reconnect almost always (probability ~1) and radiate; fundamental strings may reconnect")
    rep("     with probability 1e-3..1 and can form junctions (Jackson, Jones, Polchinski 2005, from memory). So 'medium vortex line' and")
    rep("     'string-theory string' differ in a measurable way, but the difference only shows if a network exists.")
    rep("  4. The pulsar-timing fit lands in the allowed band but the signal is also explained by supermassive black-hole binaries;")
    rep("     no detection of a string network is claimed. NOT evidence for or against Shivam's idea.")

    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    eta = np.logspace(-0.5, 19.2, 400)
    gmu = 2 * np.pi * (eta / MP) ** 2
    ax[0].loglog(eta, gmu, color=S1)
    ax[0].axhspan(1e-7, 1e3, color=S2, alpha=0.18, label="excluded by CMB (G mu > 1e-7)")
    ax[0].axhspan(10**-11.99, 10**-9.90, color=S3, alpha=0.3, label="pulsar-timing fit range (not a detection)")
    for name, e, mu, mkg, gm, d in rows:
        ax[0].plot([e], [gm], "o", color=MUTED)
        ax[0].annotate(name.split(" (")[0].replace("hadronic flux tube", "hadronic"), (e, gm), fontsize=7, xytext=(3, 4), textcoords="offset points")
    ax[0].set_xlabel("string scale eta (GeV)")
    ax[0].set_ylabel("G mu")
    ax[0].set_ylim(1e-42, 1e2)
    ax[0].set_title("Gravity strength of a BPS line of scale eta")
    ax[0].legend(loc="upper left", fontsize=7)
    ang = np.logspace(-45, 1, 400)
    ax[1].loglog(ang, 8 * np.pi * ang, color=S1)
    ax[1].set_xlabel("G mu")
    ax[1].set_ylabel("deficit angle 8 pi G mu (rad)")
    ax[1].axvline(1e-7, color=S2, ls="--")
    ax[1].text(1.3e-7, 1e-30, "CMB limit", color=S2, fontsize=8)
    ax[1].set_title("Cone around a straight string")
    save_fig(fig, NAME, "overview")
    rep.save()


if __name__ == "__main__":
    main()
