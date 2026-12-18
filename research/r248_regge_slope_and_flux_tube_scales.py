"""
r248 / E243 -- Does a flux-tube string in the medium match what real strings do? Regge slope, tube width, bag link.

Shivam's idea: strings are a kind of wave/line in the medium. The one place nature shows a string for sure is the
QCD flux tube between quarks. Four checks, all with numbers:

 A. Nambu-Goto rotating string: J = alpha' M^2 with alpha' = 1/(2 pi sigma) (open string, massless ends).
    Verified here by direct quadrature of the energy and angular momentum of a rod whose ends move at c.
 B. Real hadrons: the leading rho-a Regge trajectory (J = 1..6), PDG masses as printed in Table I of
    Brisudova-Burakovsky-Goldman-type compilations (arXiv:1807.11003, values copied from there, checked 2026-12-14):
    rho(770) 775.26 +- 0.25, a2(1320) 1318.3 (+0.5 -0.6), rho3(1690) 1688.8 +- 2.1, a4(2040) 1995 (+10 -8),
    rho5(2350) 2330 +- 35, a6(2450) 2450 +- 130.  Weighted straight-line fit J = alpha_0 + alpha' M^2, chi^2, and the
    string tension sigma = 1/(2 pi alpha') it implies, against lattice values (sqrt(sigma) from r0 = 0.46-0.52 fm,
    sigma r0^2 = 1.65 - pi/12 = 1.388, Sommer 1994 / Luscher-Weisz 2002; r0 range typed in).
 C. Quantum correction to the length: Nambu-Goto (Arvis) ground state E(R) = sigma R sqrt(1 - pi (D-2)/(12 sigma R^2)):
    the Luscher term, tabulated for D = 3, 4 and the string's critical-radius breakdown R_c = sqrt(pi (D-2)/(12 sigma)).
 D. Link to the bag (E190-E193): a flux tube is a thin bag. Minimising energy per length B pi rho^2 + Phi^2/(2 pi rho^2)
    gives sigma = Phi sqrt(2B) and rho^4 = Phi^2/(2 pi^2 B). With B^(1/4) from E191 (96, 125, 145 MeV) and the sigma from B,
    what flux and what tube radius would a bag-tube need, and is that the radius lattice QCD sees (about 0.3-0.5 fm,
    typed in from memory of lattice flux-tube profile papers; flagged)?

Inputs typed in: the meson masses (above), r0 range, bag constants (from E191), flux quantum 2 pi. Nothing is fitted
except the straight line of part B (2 parameters, 6 points).

Run:  python3 research/r248_regge_slope_and_flux_tube_scales.py        (1 s)
"""
import os
import sys

import numpy as np
from scipy.integrate import quad

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r248_regge_slope_and_flux_tube_scales"
HBARC = 0.1973269804  # GeV fm
rep = Report(NAME)


def main():
    rep.section("A. Rotating Nambu-Goto string: J versus M^2 (open string, massless ends, tension sigma = 1)")
    sigma = 1.0
    for R in (0.5, 1.0, 3.0):
        om = 1.0 / R
        E = quad(lambda r: 2 * sigma / np.sqrt(1 - (om * r) ** 2), 0, R)[0]            # both halves
        J = quad(lambda r: 2 * sigma * om * r * r / np.sqrt(1 - (om * r) ** 2), 0, R)[0]
        rep(f"  R = {R}: E = {E:.6f} (pi sigma R = {np.pi * R:.6f}),  J = {J:.6f} (pi sigma R^2/2 = {np.pi * R * R / 2:.6f}),"
            f"  J/E^2 = {J / E**2:.6f}   1/(2 pi sigma) = {1 / (2 * np.pi):.6f}")
    rep("  So J = alpha' M^2 with alpha' = 1/(2 pi sigma) for any length: all rotation speeds fall on one straight line.")

    rep.section("B. The real rho-a trajectory")
    st = ["rho(770)", "a2(1320)", "rho3(1690)", "a4(2040)", "rho5(2350)", "a6(2450)"]
    J = np.arange(1, 7)
    m = np.array([775.26, 1318.3, 1688.8, 1995.0, 2330.0, 2450.0]) / 1000
    me = np.array([0.25, 0.55, 2.1, 9.0, 35.0, 130.0]) / 1000
    M2 = m**2
    M2e_pdg = 2 * m * me
    # Resonances are broad (widths 100-400 MeV), so a second fit floors every mass error at 30 MeV.
    M2e = M2e_pdg
    def wfit(M2e):
        s_ = 0.9
        for _ in range(30):
            w_ = 1.0 / (s_ * M2e) ** 2
            Am = np.vstack([np.ones_like(M2), M2]).T
            cov_ = np.linalg.inv(Am.T @ (Am * w_[:, None]))
            a0_, s_ = cov_ @ (Am.T @ (w_ * J))
        chi_ = np.sum(w_ * (J - a0_ - s_ * M2) ** 2)
        return a0_, s_, cov_, chi_

    a0p, sp_, covp, chip = wfit(M2e_pdg)
    rep(f"  Fit with the PDG mass errors only:   alpha' = {sp_:.4f} +- {np.sqrt(covp[1, 1]):.4f} GeV^-2, alpha_0 = {a0p:.3f}, chi^2 = {chip:.1f} / 4 dof"
        f"  (errors tiny for rho and a2, so chi^2 is large)")
    M2e = 2 * m * np.maximum(me, 0.030)
    a0, s, cov, chi2 = wfit(M2e)
    rep(f"  Fit with every mass error floored at 30 MeV (resonance widths): alpha' = {s:.4f} +- {np.sqrt(cov[1, 1]):.4f} GeV^-2, "
        f"alpha_0 = {a0:.3f} +- {np.sqrt(cov[0, 0]):.3f}, chi^2 = {chi2:.2f} / 4 dof")
    pair = [1 / (M2[i + 1] - M2[i]) for i in range(5)]
    rep("  Slopes between neighbouring states (GeV^-2): " + ", ".join(f"{p:.3f}" for p in pair)
        + "   (the last two pairs involve states known to 1.5-5 %, so they scatter)")
    rep(f"  Residuals J - fit = {np.round(J - a0 - s * M2, 3)}")
    sig_data = 1 / (2 * np.pi * s)
    sig_err = sig_data * np.sqrt(cov[1, 1]) / s
    rep(f"  Implied string tension sigma = 1/(2 pi alpha') = {sig_data:.4f} +- {sig_err:.4f} GeV^2,  sqrt(sigma) = {np.sqrt(sig_data):.4f} GeV;"
        f" energy per length {sig_data / HBARC:.2f} GeV/fm")
    rep("  Lattice (pure gauge, from the Sommer scale; sigma r0^2 = 1.65 - pi/12 = 1.388):")
    for r0 in (0.46, 0.50, 0.52):
        sq = np.sqrt(1.65 - np.pi / 12) / r0 * HBARC
        rep(f"    r0 = {r0:.2f} fm -> sqrt(sigma) = {sq:.4f} GeV   (data/lattice = {np.sqrt(sig_data) / sq:.3f})")
    rep("  Reading: the slope that hadrons show is the slope a tube of tension sigma has, to within the 5-16 % spread of how")
    rep("  lattice people set their length scale (the r0 range is typed in, not computed). This agreement is not new physics: it is why strings entered hadron physics.")
    rep("  The intercept (about 0.5) is not the open-string value (1 minus zero-point shifts for massless ends); real quarks are not massless ends.")

    rep.section("C. Quantum correction to a string between two sources (Luscher term / Arvis)")
    rep("  E0(R) = sigma R sqrt(1 - pi (D-2)/(12 sigma R^2));  expansion sigma R - pi (D-2)/(24 R).  Breaks down (E0 imaginary) below R_c.")
    for D in (3, 4, 26):
        Rc = np.sqrt(np.pi * (D - 2) / (12 * sig_data))
        rep(f"  D = {D:2d}: Luscher coefficient pi(D-2)/24 = {np.pi * (D - 2) / 24:.4f};  R_c = {Rc:.3f} GeV^-1 = {Rc * HBARC:.2f} fm (sigma from part B)")
    rep("  For D = 4: R_c = %.2f fm; lattice data at R > 0.5 fm agree with the Luscher term (Luscher-Weisz 2002; Athenodorou-Teper;" % (np.sqrt(np.pi * 2 / (12 * sig_data)) * HBARC))
    rep("  arXiv:2411.03435 reports the closed-string ground state agrees 'excellently' with the universal effective-string prediction).")
    rep("  Extra state found on lattice flux tubes (arXiv:2411.03435, from the page): a massive pseudoscalar, the 'worldsheet axion',")
    rep("  m = 1.85 (+0.02 -0.03) sqrt(sigma) = %.3f GeV, coupling Q = 0.38 +- 0.04 (integrable-model value sqrt(7/16 pi) = 0.373)." % (1.85 * np.sqrt(sig_data)))

    rep.section("D. Is the flux tube just a thin version of the proton bag (E190-E193)?")
    rep("  Thin tube of radius rho carrying flux Phi inside a region of energy density B above the vacuum:")
    rep("  E/L = B pi rho^2 + Phi^2 / (2 pi rho^2).  Minimum: sigma = Phi sqrt(2B), rho^4 = Phi^2/(2 pi^2 B).")
    rep("  (a) What flux does the measured sigma need?   Phi = sigma / sqrt(2B).  Quantum of flux in units e = 1: 2 pi = 6.283")
    rep("  B^(1/4) [MeV]   B [GeV^4]    Phi needed    tube radius rho for Phi = 2 pi    energy density inside tube / B")
    for b14 in (96, 125, 145):
        B = (b14 / 1000) ** 4
        Phi = sig_data / np.sqrt(2 * B)
        rho = (Phi**2 / (2 * np.pi**2 * B)) ** 0.25 * HBARC
        rho2 = (( (2 * np.pi) ** 2) / (2 * np.pi**2 * B)) ** 0.25 * HBARC
        rep(f"  {b14:6d}        {B:.3e}    {Phi:8.2f}       {rho2:.2f} fm                  1 (by construction)")
    rho_lat = 0.35
    eps_tube = sig_data / (np.pi * (rho_lat / HBARC) ** 2)
    rep(f"  (b) Lattice tube radius about {rho_lat} fm (typed in, from memory): energy density needed inside = sigma/(pi rho^2) = {eps_tube:.4f} GeV^4"
        f" = ({eps_tube ** 0.25 * 1000:.0f} MeV)^4, which is {eps_tube / (0.145) ** 4:.0f} times the proton-bag B for B^(1/4) = 145 MeV")
    rep("  Reading: a flux of about 2 pi is what the measured sigma needs for B^(1/4) = 145 MeV (6.0 against 6.28), but the bag-tube would then be")
    rep("  about 1.6 fm wide, four times what lattice QCD sees. The tube core is a much denser state than the proton bag's interior.")
    rep("  So in this medium the string tension and the bag constant are NOT one number: do not use the proton bag to set the string.")
    rep("  (In the BPS tube of r245 the relation sigma = Phi sqrt(2B) holds exactly with B = lambda eta^4/4, but its rms radius is 1.73/(e eta) =")
    rep("  %.2f fm for e = 1, sigma from part B, also several times too wide: the QCD vacuum is not a BPS medium.)" % (1.73 / np.sqrt(sig_data / (2 * np.pi)) * HBARC))

    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.4))
    ax[0].errorbar(M2, J, xerr=M2e, fmt="o", color=S1, label="PDG states")
    xx = np.linspace(0, 6.5, 50)
    ax[0].plot(xx, a0 + s * xx, color=S1, ls="--", label=f"fit: slope {s:.3f} GeV$^{{-2}}$")
    lat = np.sqrt(1.65 - np.pi / 12) / 0.50 * HBARC
    ax[0].plot(xx, 1 + xx / (2 * np.pi * lat**2) - (1 - a0), color=S2, ls=":", label="Nambu-Goto slope from lattice (r0=0.50 fm)")
    for x_, y_, t_ in zip(M2, J, st):
        ax[0].annotate(t_, (x_, y_), textcoords="offset points", xytext=(6, -12), fontsize=8, color=MUTED)
    ax[0].set_xlabel("M$^2$ (GeV$^2$)")
    ax[0].set_ylabel("spin J")
    ax[0].set_title("Hadron spin against mass squared is a straight line")
    ax[0].legend(loc="upper left")
    ax[1].bar([0, 1, 2], [1, np.sqrt(sig_data) / (np.sqrt(1.65 - np.pi / 12) / 0.52 * HBARC), np.sqrt(sig_data) / (np.sqrt(1.65 - np.pi / 12) / 0.46 * HBARC)],
              color=[MUTED, S1, S1])
    ax[1].set_xticks([0, 1, 2])
    ax[1].set_xticklabels(["equal", "Regge slope / lattice\n(r0 = 0.52 fm)", "Regge slope / lattice\n(r0 = 0.46 fm)"], fontsize=8)
    ax[1].set_ylabel("sqrt(sigma) from slope / sqrt(sigma) lattice")
    ax[1].set_title("Slope-derived tension against lattice: 5 to 16 % low")
    save_fig(fig, NAME, "overview")
    rep.save()


if __name__ == "__main__":
    main()
