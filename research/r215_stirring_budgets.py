"""
r215 - Can the accumulated disturbances of cosmic history 'stir' the medium enough?  Energy, momentum and GW budgets.
(note: research/E210_cosmic_history_stirring_the_medium.md, part 1 of 3: r215 budgets, r216 redshift, r217 CMB + flows)

Question (Shivam, 2026-12-14): "Since the birth of the universe many events happened; their effects disturb the medium and make it
move, and exert effects on things in the medium.  That could explain the restlessness of the medium, the CMB, the movement of things,
and also the redshift of light."

This script asks the three BUDGET questions that need no model of the medium at all, only conservation of energy and momentum:

  B1  Energy: how much energy have all the events of cosmic history put out, compared with the energy in the CMB?
  B2  Momentum: how fast could all the supernovae / black-hole winds in a 100 Mpc sphere push the matter in it?
  B3  Waves: how restless is the texture (gravitational waves) allowed to be, and how much could it shift light?
      Also: what if the medium itself were a thermal gas of texture waves at the CMB temperature?

Inputs typed by hand are marked [typed] with their source.  Everything else is computed here.  SI units unless stated.
"""
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import G0, INK_2, MUTED, S1, S2, S3, Report, c, hbar, save_fig, style  # noqa: E402

NAME = "r215_stirring_budgets"
C0 = float(c)
HB = float(hbar)
KB = 1.380649e-23
EV = 1.602176634e-19
MSUN = 1.98892e30
MPC = 3.0856776e22
YR = 3.15576e7
MEV = 1e6 * EV
M_U = 1.66053907e-27

# --- [typed] cosmology (Planck 2018 TT,TE,EE+lowE+lensing; audit/common.py has the same baryon density) ------------------
H0_KMS = 67.36
H0 = H0_KMS * 1e3 / MPC                      # 1/s
OM, OL = 0.3153, 0.6847
OB_H2 = 0.02237
T0 = 2.72548                                 # K [typed] Fixsen 2009
RHO_C = 3 * H0 ** 2 / (8 * math.pi * G0)     # kg/m^3
UC = RHO_C * C0 ** 2                         # J/m^3 critical energy density


def cmb():
    a_rad = math.pi ** 2 * KB ** 4 / (15 * HB ** 3 * C0 ** 3)
    u = a_rad * T0 ** 4
    n_gam = 2 * 1.2020569 / math.pi ** 2 * (KB * T0 / (HB * C0)) ** 3
    h = H0_KMS / 100
    rho_b = OB_H2 / h ** 2 * RHO_C
    n_b = rho_b / (M_U * 1.00794)             # baryons per m^3 (approx. proton mass)
    return dict(u=u, n_gam=n_gam, n_b=n_b, eta=n_b / n_gam, e_per_b=u / n_b / MEV, om_gam=u / UC, rho_b=rho_b)


def hz(z):
    return H0 * math.sqrt(OM * (1 + z) ** 3 + OL)


def b1_energy(p):
    p.section("B1. ENERGY: how much energy have all cosmic events produced, against the energy sitting in the CMB?")
    cm = cmb()
    u_cmb = cm["u"]
    p(f"CMB:  T0 = {T0} K [typed],  energy density u = {u_cmb:.3e} J/m^3  (Omega_gamma = {cm['om_gam']:.2e}),  n_gamma = {cm['n_gam']:.3e} /m^3")
    p(f"      baryons n_b = {cm['n_b']:.3f} /m^3  ->  {1/cm['eta']:.2e} photons per baryon;   CMB energy per baryon = {cm['e_per_b']:.2f} MeV")
    p("")
    rows = []

    # 1. EBL: starlight + dust, everything galaxies and AGN have ever radiated and that reaches us
    i_ebl, di = 50.0e-9, math.hypot(4, 5) * 1e-9        # W m^-2 sr^-1  [typed] Driver+2016: COB 24+-4, CIB 26+-5 nW/m2/sr
    u_ebl = 4 * math.pi * i_ebl / C0
    rows.append(("starlight + dust (EBL, measured)", u_ebl, 4 * math.pi * di / C0))
    p(f"EBL [typed, Driver+2016 ApJ 827,108]: COB 24+-4 + CIB 26+-5 = {i_ebl*1e9:.0f}+-{di*1e9:.1f} nW/m2/sr  ->  u = 4 pi I / c = {u_ebl:.3e} J/m^3 = {100*u_ebl/u_cmb:.1f}% of CMB")

    # 2. supernova neutrinos from the cosmic star-formation history
    def psi(z):   # Madau & Dickinson 2014, Salpeter IMF, Msun/yr/Mpc^3 comoving [typed]
        return 0.015 * (1 + z) ** 2.7 / (1 + ((1 + z) / 2.9) ** 5.6)
    # psi is per year; dt = dz/((1+z) H) is in seconds, so divide by YR
    rho_formed = quad(lambda z: psi(z) * (1 / ((1 + z) * hz(z))) / YR, 0, 12, limit=200)[0]   # Msun/Mpc^3
    sn_per_msun = ((8 ** -1.35 - 100 ** -1.35) / 1.35) / ((0.1 ** -0.35 - 100 ** -0.35) / 0.35)   # Salpeter, CCSN = 8-100 Msun
    e_nu = 3e46                                                      # J per core collapse [typed] (3e53 erg)
    rho_nu = quad(lambda z: psi(z) * (1 / ((1 + z) * hz(z))) / YR * sn_per_msun * e_nu / (1 + z), 0, 12, limit=200)[0]   # J per Mpc^3
    n_sn = rho_formed * sn_per_msun                                   # SNe per Mpc^3, all history
    u_nu = rho_nu / MPC ** 3
    rows.append(("supernova neutrinos (all history, redshifted)", u_nu, 0.5 * u_nu))
    p(f"Stars formed over all time [Madau-Dickinson 2014, typed]: {rho_formed:.2e} Msun/Mpc^3;  core-collapse SNe per Msun (Salpeter, 8-100 Msun) = {sn_per_msun:.4f}")
    p(f"  -> {n_sn:.2e} SNe per Mpc^3;  neutrino energy 3e46 J each [typed]  ->  u today = {u_nu:.3e} J/m^3 = {100*u_nu/u_cmb:.1f}% of CMB")

    # 3. kinetic energy of all supernova ejecta (not redshifted, it is matter motion)
    e_kin = 1e44                                                     # J [typed] 1e51 erg
    u_kin = n_sn / MPC ** 3 * e_kin
    rows.append(("kinetic energy of all SN ejecta", u_kin, 0.5 * u_kin))
    p(f"SN ejecta kinetic energy 1e44 J each [typed]  ->  {u_kin:.3e} J/m^3 = {100*u_kin/u_cmb:.2f}% of CMB (it ends up as heat in gas, not as photons)")

    # 4. AGN: light from all black-hole growth
    rho_bh, eta = 4.2e5, 0.1                                         # Msun/Mpc^3 [typed, Shankar+2009 ~ x2], radiative efficiency [typed]
    zbar = 1.0                                                       # mean (1+z) ~ 2 of the accretion history [typed, rough]
    u_agn = eta / (1 - eta) * rho_bh * MSUN / MPC ** 3 * C0 ** 2 / (1 + zbar)
    rows.append(("light from all black-hole growth (AGN)", u_agn, u_agn))
    p(f"AGN: rho_BH = {rho_bh:.1e} Msun/Mpc^3, eta = {eta} [typed]  ->  u = {u_agn:.3e} J/m^3 = {100*u_agn/u_cmb:.2f}% of CMB (already partly inside the EBL)")

    # 5. helium made in stars (the classical argument)
    dY, ddY = 0.025, 0.008      # [typed] protosolar Y 0.270 (Asplund+2009) minus primordial 0.245 (PDG) -> stellar helium
    e_he = 26.73 / 4 * MEV      # J per baryon turned into He-4
    u_he = dY * e_he * cm["n_b"]
    rows.append(("nuclear fusion that made the extra helium", u_he, ddY * e_he * cm["n_b"]))
    p(f"Extra helium made by stars: dY = {dY}+-{ddY} [typed] x 6.68 MeV per baryon  ->  {u_he/cm['n_b']/MEV:.3f} MeV/baryon = {100*u_he/u_cmb:.0f}% of CMB energy (upper bound: not redshifted)")
    p(f"   To power the CMB by H -> He you would need dY = {cm['e_per_b']/(26.73/4):.2f}, i.e. helium mass fraction {0.245+cm['e_per_b']/(26.73/4):.2f} against 0.27 observed.")

    # 6. gravitational waves
    f_yr = 1 / YR
    hc, hc_lo, hc_hi = 2.4e-15, 0.6e-15, 0.7e-15                     # [typed] NANOGrav 15-yr, h_c(1/yr) = 2.4 +0.7 -0.6 e-15
    om_pta = 2 * math.pi ** 2 * f_yr ** 2 * hc ** 2 / (3 * H0 ** 2)
    rows.append(("gravitational waves, PTA band (per log f)", om_pta * UC, om_pta * UC * 0.6))
    p(f"GW background, PTA band: h_c(1/yr) = 2.4e-15 [typed NANOGrav15]  ->  Omega_gw = 2 pi^2 f^2 h_c^2 / (3 H0^2) = {om_pta:.2e}   u = {om_pta*UC:.2e} J/m^3 = {100*om_pta*UC/u_cmb:.3f}% of CMB")
    om_ligo = 1e-9                                                   # [typed] expected astrophysical background at 25 Hz; O3 limit 5.8e-9
    rows.append(("gravitational waves, LIGO band (expected)", om_ligo * UC, om_ligo * UC))

    p("")
    # a generous total: EBL (already includes AGN and stars) + neutrinos + kinetic + GW bands
    total_generous = u_ebl + u_nu + u_kin + om_pta * UC + om_ligo * UC
    p(f"Generous total (EBL + SN neutrinos + SN ejecta + both GW bands; AGN and fusion are already inside the EBL) = {total_generous:.3e} J/m^3 = {100*total_generous/u_cmb:.1f}% of CMB")
    p(f"==> The CMB holds {u_cmb/total_generous:.1f} times more energy than everything the events of cosmic history have put out (stars and black holes included).")
    p(f"    Per baryon: CMB {cm['e_per_b']:.2f} MeV vs events {total_generous/cm['n_b']/MEV:.2f} MeV.")
    t3 = total_generous + 2 * u_ebl
    p(f"    If the EBL were 3x larger (some direct measurements sit above the galaxy-count value; disputed): total = {100*t3/u_cmb:.0f}% of the CMB, still {u_cmb/t3:.1f}x short.")
    p("    Thermalisation (literature, not recomputed): a blackbody this clean (|mu| < 9e-5, rms < 50 ppm of the peak, FIRAS, Fixsen+ 1996) can only be made by photon-number-changing")
    p("    processes that work at z >~ 1e6 (Sunyaev & Zeldovich 1970; Hu & Silk 1993), when the universe was a million times denser; no event after nucleosynthesis can do it.")
    return rows, u_cmb, total_generous, cm


def b2_momentum(p):
    p.section("B2. MOMENTUM: how fast could all supernovae and black-hole winds push the matter in a 100 Mpc sphere?")
    R = 100 * MPC
    V = 4 / 3 * math.pi * R ** 3
    m_matter = OM * RHO_C * V
    # supernovae
    def psi(z):
        return 0.015 * (1 + z) ** 2.7 / (1 + ((1 + z) / 2.9) ** 5.6)
    rho_formed = quad(lambda z: psi(z) * (1 / ((1 + z) * hz(z))) / YR, 0, 12, limit=200)[0]
    sn_per_msun = ((8 ** -1.35 - 100 ** -1.35) / 1.35) / ((0.1 ** -0.35 - 100 ** -0.35) / 0.35)
    n_sn = rho_formed * sn_per_msun * (V / MPC ** 3)
    p_t = 3e5 * MSUN * 1e3                       # kg m/s  [typed] terminal momentum 3e5 Msun km/s (Kim & Ostriker 2015)
    v_coh = n_sn * p_t / m_matter
    v_rand = math.sqrt(n_sn) * p_t / m_matter
    p(f"Sphere R = 100 Mpc: volume {V/MPC**3:.2e} Mpc^3, matter {m_matter:.2e} kg ({m_matter/MSUN:.1e} Msun)")
    p(f"  Supernovae in it, all history: N = {n_sn:.2e};  terminal momentum each 3e5 Msun km/s [typed] = {p_t:.2e} kg m/s")
    p(f"  (a) ALL pushing the same way (impossible: a spherical explosion has zero net momentum): v = N p / M = {v_coh/1e3:.1f} km/s")
    p(f"  (b) random directions:                                                          v = sqrt(N) p / M = {v_rand/1e3:.2e} km/s")
    # black holes
    rho_bh, eta = 4.2e5, 0.1
    e_rad = eta / (1 - eta) * rho_bh * (V / MPC ** 3) * MSUN * C0 ** 2
    boost = 20.0                                  # [typed] momentum boost of energy-driven winds over L/c, upper end (Fabian 2012; King & Pounds 2015)
    p_agn = boost * e_rad / C0
    v_agn = p_agn / m_matter
    p(f"  Black-hole growth: radiated energy {e_rad:.2e} J; push p = {boost:.0f} E/c (generous wind boost [typed]) -> ALL one way: v = {v_agn/1e3:.1f} km/s")
    # observations
    dip = 3.3621e-3 / T0 * C0 / 1e3
    p(f"Observed: CMB dipole 3.3621 mK [typed, Planck 2018] -> Sun moves at {dip:.1f} km/s relative to the CMB; Watkins+2023 bulk flow 387+-28 km/s (150 Mpc/h) [typed]")
    p(f"  Fully coherent supernovae reach {100*v_coh/1e3/dip:.0f}% of the dipole speed, black-hole winds {100*v_agn/1e3/dip:.0f}%, a realistic random sum {v_rand/1e3/dip:.1e} of it.")
    ke = 0.5 * OM * RHO_C * (dip * 1e3) ** 2
    p(f"Kinetic energy in that motion: {ke:.2e} J/m^3 = {100*ke/cmb()['u']:.2f}% of the CMB energy")
    return dict(v_coh=v_coh / 1e3, v_rand=v_rand / 1e3, v_agn=v_agn / 1e3, dip=dip)


def b3_waves(p):
    p.section("B3. WAVES: how restless is the texture, how much could it shift light, and what if the medium were a thermal gas at 2.7 K?")
    f_yr = 1 / YR
    A = 2.4e-15
    # strain in the PTA band, h_c = A (f/f_yr)^(-2/3), 2 nHz to 100 nHz
    f1, f2 = 2e-9, 1e-7
    h_rms = A * math.sqrt(quad(lambda lf: (math.exp(lf) / f_yr) ** (-4 / 3), math.log(f1), math.log(f2))[0])
    p(f"Measured restlessness (NANOGrav 15-yr, h_c = 2.4e-15 at 1/yr, f^-2/3 [typed]): rms strain in 2-100 nHz = {h_rms:.1e}")
    p(f"  A wave of strain h shifts the frequency of light by about h (that is how pulsar timing sees it): shift ~ {h_rms:.0e}.  Needed for z = 0.5: 0.5.")
    p(f"  Shortfall: {0.5/h_rms:.0e} x.")
    # upper limit allowed by BBN / CMB: Omega_gw h^2 < 5.6e-6 dN_eff (Maggiore 2000), Planck+BBN dN_eff < 0.3 [typed]
    h = H0_KMS / 100
    dneff = 0.3
    om_max = 5.6e-6 * dneff / h ** 2
    p(f"Largest background allowed for all gravitational waves present at BBN/CMB: Omega_gw < 5.6e-6 x {dneff} / h^2 = {om_max:.1e}  ({100*om_max*UC/cmb()['u']:.0f}% of the CMB energy)")
    f_h = H0 / (2 * math.pi)
    hc_max = math.sqrt(3 * om_max / 2) * H0 / (math.pi * f_h)
    p(f"  At the Hubble frequency {f_h:.1e} Hz that allows strain h_c <= {hc_max:.1e} (the CMB temperature fluctuations themselves are only ~1e-5).")
    p(f"  Even the maximum allowed stirring shifts light by at most ~{hc_max:.0e}, far below the O(1) of the redshift.")
    # thermal gas of texture waves at the CMB temperature
    rho_nu1 = 7 / 8 * (4 / 11) ** (4 / 3)       # energy of one neutrino species per photon energy density
    dn_th = 1 / rho_nu1
    neff, sneff = 2.99, 0.17                    # [typed] Planck 2018 TT,TE,EE+lowE+lensing+BAO
    p(f"If the medium's two texture polarisations were a thermal gas at the CMB temperature: Delta N_eff = 1/{rho_nu1:.4f} = {dn_th:.2f}")
    p(f"  Measured N_eff = {neff} +- {sneff} [typed] vs standard 3.044 -> excluded at {dn_th/sneff:.0f} sigma.  The medium's waves can be at most {(0.3/dn_th)**0.25:.2f} of the CMB temperature.")
    return dict(h_rms=h_rms, om_pta=2 * math.pi ** 2 * f_yr ** 2 * A ** 2 / (3 * H0 ** 2), om_max=om_max, dn_th=dn_th, hc_max=hc_max)


def make_figure(rows, u_cmb, total, mom):
    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.8))
    a = ax[0]
    labs = [r[0] for r in rows]
    vals = [max(r[1], 1e-30) / u_cmb for r in rows]
    order = np.argsort(vals)
    y = np.arange(len(rows))
    a.barh(y, [vals[i] for i in order], color=S2, height=0.6)
    a.set_yticks(y)
    a.set_yticklabels([labs[i] for i in order], fontsize=8.5)
    a.set_xscale("log")
    a.axvline(1, color=S1, lw=2.2)
    a.text(1.15, y[0] + 0.0, "the CMB\n(= 1)", color=S1, fontsize=9, va="bottom")
    a.axvline(total / u_cmb, color=MUTED, ls="--", lw=1.4)
    a.text(total / u_cmb * 0.85, y[0], f"all events together = {total/u_cmb:.2f}", color=INK_2, fontsize=8.5, ha="right", va="center")
    a.set_xlim(1e-6, 4)
    a.set_xlabel("energy today, as a fraction of the CMB's energy")
    a.set_title("A. All of cosmic history's output, against the CMB")
    b = ax[1]
    names = ["supernovae,\nrandom", "black-hole\nwinds, one way", "supernovae,\none way*", "observed:\nCMB dipole", "observed:\nbulk flow"]
    vv = [mom["v_rand"], mom["v_agn"], mom["v_coh"], mom["dip"], 387.0]
    cols = [S2, S2, S2, S1, S1]
    b.bar(range(5), vv, color=cols, width=0.62)
    b.set_yscale("log")
    b.set_ylim(1e-8, 3e3)
    b.set_xticks(range(5))
    b.set_xticklabels(names, fontsize=8.5)
    for i, v in enumerate(vv):
        b.text(i, v * 1.4, f"{v:.1e}" if v < 0.1 else f"{v:.0f}", ha="center", fontsize=8.5, color=INK_2)
    b.set_ylabel("speed given to the matter of a 100 Mpc sphere (km/s)")
    b.set_title("B. Push from explosions, against the motion we see")
    b.text(0.0, -0.2, "* impossible: a spherical explosion gives no net push.  Bulk flow: 150 Mpc/h.", transform=b.transAxes, fontsize=8, color=INK_2)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    plt.close(fig)


def main():
    p = Report(NAME)
    p("r215 - budgets for 'cosmic events stirring the medium'.  Inputs typed by hand are marked [typed].")
    rows, u_cmb, total, cm = b1_energy(p)
    mom = b2_momentum(p)
    b3_waves(p)
    p.section("SUMMARY")
    p(f"B1 energy:   everything events produced = {100*total/u_cmb:.0f}% of the CMB.  The CMB cannot be made by events (factor {u_cmb/total:.0f} short, before asking for a blackbody).")
    p(f"B2 momentum: random explosions give {mom['v_rand']:.0e} km/s, even a fully one-way push gives <= {max(mom['v_coh'], mom['v_agn']):.0f} km/s, against the 370-390 km/s seen.")
    p("B3 waves:  the texture is restless, but at strain ~1e-14 (measured) and at most ~5e-3 (BBN bound).  A thermal medium at 2.7 K is excluded (Delta N_eff = 4.4).")
    make_figure(rows, u_cmb, total, mom)
    p.save()


if __name__ == "__main__":
    main()
