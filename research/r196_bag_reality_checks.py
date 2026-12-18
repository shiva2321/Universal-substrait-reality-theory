"""
r196 / E191 -- Does "mass = trapped wave energy under the medium's pressure" work for real particles?

Parts
  A. Protons (hadrons): the rigid spin-1/2 bag with the proton mass as the only input.  Predicts the
     size, the central pressure and where the pressure changes sign.  Compared with the measured
     charge radius and the Burkert-Elouadrhiri-Girod (Nature 2018) pressure map.  Mass budget of
     ordinary matter.
  B. Leptons: the size theorem M R = (4/3) N x for a trapped massless wave, against measured point-like
     limits.  How large a cancellation would a small point-like lepton need?
  C. Mass ratios inside the bag family: what the 207 and 3477 would require.
  D. Scale coincidences: B = dark-energy density gives a bag of about 10 meV.  How surprising is that?

Everything here is analytic or textbook-level numerics; the numbers are in the printout.
Run: python3 research/r196_bag_reality_checks.py   (seconds)
"""
import os
import sys

import numpy as np
from scipy.integrate import quad
from scipy.special import spherical_jn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import G, c, eV, hbar, m_e_MeV, m_mu_MeV, m_tau_MeV, omega_c_h2  # noqa: E402

NAME = "r196_bag_reality_checks"
HBARC = 197.3269804          # MeV fm
X1S = 2.0427869427           # MIT bag, massless spin-1/2, 1s1/2
MPROTON = 938.272            # MeV
MEV_FM3_TO_PA = 1.602176634e-13 / 1e-45


def mit_density(x):
    """normalised quark density rho_n(s) (s = r/R), integral 4 pi s^2 rho ds = 1 (in units of 1/R^3)."""
    g = lambda s: spherical_jn(0, x * s) ** 2 + spherical_jn(1, x * s) ** 2
    norm = quad(lambda s: 4 * np.pi * s ** 2 * g(s), 0, 1)[0]
    return (lambda s: g(s) / norm), norm


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r196 / E191 -- reality checks for 'mass = trapped energy under the medium's pressure'")

    # ================================================================= A. protons
    R.section("A. Protons: the rigid bag with M_p as the only input (3 massless quarks in 1s1/2)")
    rho_n, _ = mit_density(X1S)
    rms_over_R = np.sqrt(quad(lambda s: 4 * np.pi * s ** 4 * rho_n(s), 0, 1)[0])
    R(f"  quark density of the 1s1/2 mode: rms radius = {rms_over_R:.4f} R")
    rows = []
    for Z0 in (0.0, 1.84):
        Nx = 3 * X1S - Z0
        # M = (4/3) Nx / R,  R^4 = Nx/(4 pi B)
        Rb = 4 * Nx / (3 * MPROTON) * HBARC                    # fm
        B = Nx / (4 * np.pi * (Rb / HBARC) ** 4)               # MeV^4 (hbar c = 1 units, R in 1/MeV)
        B_fm = B / HBARC ** 3                                  # MeV / fm^3
        B14 = B ** 0.25
        # mean pressure p(r) = eps_q/3 - B ; eps_q = 3 omega rho_n
        omega = X1S / (Rb / HBARC)                             # MeV
        eps_q0 = 3 * omega * rho_n(0.0) / (Rb / HBARC) ** 3 / HBARC ** 3      # MeV/fm^3
        p0 = eps_q0 / 3 - B_fm
        # sign change
        s_grid = np.linspace(0, 1, 4001)
        pfun = 3 * omega * np.array([rho_n(s) for s in s_grid]) / (Rb / HBARC) ** 3 / HBARC ** 3 / 3 - B_fm
        s0 = s_grid[np.argmax(pfun < 0)]
        rows.append((Z0, Rb, B14, B_fm, p0, s0))
        R(f"  Z0 = {Z0:4.2f}: R = {Rb:.3f} fm, rms quark radius = {rms_over_R * Rb:.3f} fm, "
          f"B^(1/4) = {B14:.1f} MeV, B = {B_fm:.1f} MeV/fm^3 = {B_fm * MEV_FM3_TO_PA:.2e} Pa")
        R(f"            central mean pressure = {p0:.0f} MeV/fm^3 = {p0 * MEV_FM3_TO_PA:.2e} Pa;  "
          f"pressure turns negative at r = {s0 * Rb:.3f} fm ({s0:.2f} R)")
    R("  Measured / extracted: proton charge radius 0.84 fm (rms; PDG-level);  Burkert, Elouadrhiri & Girod (Nature 557, 396, 2018):")
    R("  central pressure about 1e35 Pa, repulsive out to about 0.6 fm, binding beyond; derived from deeply virtual Compton")
    R("  scattering with model assumptions, later criticised, so treat the profile as indicative.")
    R("  Verdict: with one input the bag gets the physics and the size right (rms 0.88 fm against 0.84 fm if the zero-point term")
    R("  Z0 = 1.84 is used; 1.25 fm without it, so the size depends on a fitted constant) and the same sign pattern (push outward")
    R("  in the core, pull inward at the edge, total exactly zero).  Quantitatively it is 1-2 orders off in the pressure map: the")
    R("  central pressure is 7.5e33 Pa against ~1e35 Pa extracted (13x low), and the rigid bag turns the pressure negative only at")
    R("  its wall (1.2 fm) against 0.6 fm extracted.  Real QCD has gluon fields that spread the confinement; the bag has none.")
    m_u, m_d = 2.16, 4.70
    quark_sum = 2 * m_u + m_d
    R(f"  Mass budget: u,u,d quark masses add to {quark_sum:.1f} MeV = {100 * quark_sum / MPROTON:.1f} % of the proton mass;")
    R(f"  the other {100 - 100 * quark_sum / MPROTON:.0f} % is trapped energy plus the vacuum's bag energy (E = 3/4 wave + 1/4 medium in the bag).")
    R(f"  Electrons add only m_e/m_p = {m_e_MeV[0] / MPROTON * 100:.3f} % per proton, so ~99.9 % of everyday mass is a pressure-balanced trap.")

    # ================================================================= B. leptons
    R.section("B. Leptons: the size theorem against point-like limits")
    R("  Theorem (any trapped massless wave, any B):  M R = (4/3) N x >= (4/3)(2.043) = 2.72 hbar c  (E190, part A/C);")
    R(f"  in terms of the rms radius of the wave's density (the quantity form-factor limits constrain): M R_rms >= {0.729 * 4 / 3 * X1S:.2f} hbar c.")
    r_max = 2.8e-19                    # m, electron radius limit, LEP Bhabha scattering (arXiv:2506.02450, 95 % CL)
    R("  Limit used: electron radius < 2.8e-19 m (95 % CL, LEP Bhabha, from arXiv:2506.02450 as retrieved);")
    R("  contact-interaction scale Lambda > 21 TeV for the same data (same source).  For mu and tau the same size is assumed")
    R("  (similar limits exist from LEP2 e+e- -> mu mu, tau tau; not independently checked here).")
    lept = [("electron", m_e_MeV[0]), ("muon", m_mu_MeV[0]), ("tau", m_tau_MeV[0])]
    rows_l = []
    for name, m in lept:
        R_bag = rms_over_R * 4 * X1S / (3 * m) * HBARC * 1e-15          # m (rms radius of the wave)
        cancel = R_bag / r_max
        confine = rms_over_R * 4 * X1S / 3 * HBARC / (r_max * 1e15) / 1e6   # TeV : bag mass if it had the limit size
        rows_l.append((name, m, R_bag, cancel, confine))
        R(f"  {name:8s} M = {m:9.3f} MeV: bag rms radius = 0.729 (4/3) x hbar c / M = {R_bag:.2e} m;  limit {r_max:.1e} m  "
          f"-> too big by {cancel:.1e};  a bag of limit size would weigh {confine:.2f} TeV")
    R(f"  So 'the electron is a bag whose energy is its mass' is excluded by a factor {rows_l[0][3]:.1e} in size (6-7 orders),")
    R(f"  the muon by {rows_l[1][3]:.1e}, the tau by {rows_l[2][3]:.1e} (if the same size limit holds for them).")
    R(f"  To keep a point-like particle light, the confinement energy (>= {rows_l[0][4]:.2f} TeV for the limit size) must be cancelled by")
    R(f"  negative terms to 1 part in {rows_l[0][3]:.1e} (e), {rows_l[1][3]:.1e} (mu), {rows_l[2][3]:.1e} (tau): either a")
    R("  tuned cancellation or a mass that is not trapped kinetic energy at all (for example a protected zero mode whose")
    R("  small mass comes from an exponentially small overlap, as in E70/E71, with the energy of the wall carried elsewhere).")
    R("  Hadrons have M R of order 4-8 hbar c: sizes of about a femtometre: they pass.")
    R(f"  proton: M R_rms = {MPROTON * 0.84 / HBARC:.2f} hbar c with the measured rms radius 0.84 fm (bag: {rms_over_R * 4 * (3 * X1S - 1.84) / 3:.1f} with Z0 = 1.84, {rms_over_R * 4 * 3 * X1S / 3:.1f} without).")

    # ================================================================= C. mass ratios
    R.section("C. Mass ratios inside the bag family")
    R("  Same medium (same B):  M = (4/3)(N x)^(3/4) (4 pi B)^(1/4).  A ratio of masses needs a ratio of N x:")
    for name, ratio in (("muon/electron", m_mu_MeV[0] / m_e_MeV[0]), ("tau/electron", m_tau_MeV[0] / m_e_MeV[0]),
                        ("tau/muon", m_tau_MeV[0] / m_mu_MeV[0])):
        R(f"     {name:14s} mass ratio {ratio:9.2f}  ->  needs (N x) ratio {ratio ** (4 / 3):10.0f}   "
          f"[self-consistent solution of E190 has local slope ~0.70, i.e. ratio^(1/0.70) = {ratio ** (1 / 0.70):9.0f}]")
    R("  Excited modes give 1.4-2.1 (E190, A).  Different N means a different conserved number of quanta, so a muon would be a")
    R("  1230-quantum state of the electron's bag: it could not decay into one electron and neutrinos without a rule that")
    R("  converts the number, and it would carry 1230 units of whatever number N counts.  Not a generation structure.")
    R("  Three different B (three media pressures): B^(1/4) ratios of")
    R(f"     {m_mu_MeV[0] / m_e_MeV[0]:.1f} and {m_tau_MeV[0] / m_e_MeV[0]:.0f} : three inputs for three masses, no prediction.")
    R("  Scorecard line for E175:  pressure-balanced bag, 3 inputs (one B each), 0 predictions, excluded by size anyway.")

    # ================================================================= D. coincidences
    R.section("D. Scale coincidence: a bag whose B is the dark-energy density")
    H0 = 67.4 * 1e3 / 3.0857e22
    rho_c = 3 * H0 ** 2 / (8 * np.pi * G[0])
    rho_L = 0.685 * rho_c * c ** 2                       # J/m^3
    rho_eV4 = rho_L / eV * (hbar * c / eV) ** 3          # eV^4 (hbar = c = 1)
    B14 = rho_eV4 ** 0.25
    M_bag = 4 / 3 * X1S ** 0.75 * (4 * np.pi) ** 0.25 * B14
    R_bag = 4 * X1S / (3 * M_bag) * (hbar * c / eV)      # m
    R(f"  rho_Lambda = {rho_L:.3e} J/m^3 = ({B14 * 1e3:.2f} meV)^4  (Planck 2018: H0 = 67.4, Omega_L = 0.685)")
    R(f"  one spin-1/2 quantum in a bag with B = rho_Lambda: M = {M_bag * 1e3:.2f} meV, R = {R_bag * 1e6:.0f} micrometres")
    R("  Neutrino scales: sqrt(dm2_sol) = 8.7 meV, sqrt(dm2_atm) = 50 meV (oscillation data, from memory); cosmic sum < ~0.07-0.12 eV.")
    R(f"  M_bag / 8.7 meV = {M_bag * 1e3 / 8.7:.2f}.  Looks like a hit.  How surprising?")
    rng = np.random.default_rng(3)
    for lo, hi, lab_ in ((1e-3, 1.0, "1 meV - 1 eV"), (1e-3, 1e12, "1 meV - 1 TeV")):
        x = rng.uniform(np.log(lo), np.log(hi), 2_000_000)
        hit = np.exp(x)
        ok = (np.abs(hit / 8.7e-3 - 1) < 0.1) | (np.abs(hit / 50e-3 - 1) < 0.1)
        R(f"  chance that a random scale drawn log-uniformly over {lab_} lands within 10 % of 8.7 or 50 meV: {ok.mean():.3f}")
    R(f"  Also: a particle of {R_bag * 1e6:.0f} micrometres is {R_bag / r_max:.0e} times the 2.8e-19 m size limit (assuming that limit applies to neutrinos, not verified): not point-like.")
    R("  And B is the difference of vacuum energies of two states of the medium, not the measured dark-energy density, so")
    R("  nothing ties the two.  It is the known dimensional coincidence rho_Lambda^(1/4) ~ m_nu, not a prediction.")
    R("  It does not extend: electron/neutrino = 5e7 would need B^(1/4) ratio 5e7, and so on for every species.")

    # ------------------------------------------------------------------ figure
    style(plt)
    fig, axs = plt.subplots(1, 3, figsize=(16, 4.9))
    ax = axs[0]
    Z0, Rb, B14p, Bfm, p0, s0 = rows[1]
    s = np.linspace(0, 1, 400)
    omega = X1S / (Rb / HBARC)
    pq = np.array([3 * omega * rho_n(si) for si in s]) / (Rb / HBARC) ** 3 / HBARC ** 3 / 3
    ax.plot(s * Rb, pq * MEV_FM3_TO_PA / 1e35, color=S2, label="quark gas pushes out")
    ax.plot(s * Rb, -Bfm * np.ones_like(s) * MEV_FM3_TO_PA / 1e35, color=S3, label="vacuum bag pulls in")
    ax.plot(s * Rb, (pq - Bfm) * MEV_FM3_TO_PA / 1e35, color=S1, lw=2.6, label="net")
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.axvline(0.6, color=INK_2, ls=":")
    ax.set_ylim(-0.085, 0.17)
    ax.text(0.62, -0.075, "0.6 fm: where the extracted\npressure changes sign", color=INK_2, fontsize=9)
    ax.set_xlabel("radius (fm)")
    ax.set_ylabel("mean pressure (10^35 Pa)")
    ax.set_title("A. Proton: bag with M_p as the only input")
    ax.legend(loc="upper right", fontsize=9)
    ax = axs[1]
    names = ["electron", "muon", "tau", "proton"]
    MRs = [rms_over_R * 4 * X1S / 3] * 3 + [rms_over_R * 4 * (3 * X1S - 1.84) / 3]
    allowed = [r_max * m / (HBARC * 1e-15) for _, m in lept] + [0.84 * MPROTON / HBARC]  # M R/(hbar c)
    xs = np.arange(4)
    ax.bar(xs - 0.2, MRs, 0.4, color=S1, label="bag theorem: M R_rms is at least")
    ax.bar(xs + 0.2, allowed, 0.4, color=S2, label="measured: upper limit (e, mu, tau) or value (p)")
    ax.set_yscale("log")
    ax.set_xticks(xs)
    ax.set_xticklabels(names)
    ax.set_ylabel("M R / (hbar c)")
    ax.set_title("B. Leptons are far smaller than a bag allows")
    ax.set_ylim(3e-7, 4e3)
    ax.legend(loc="upper center", fontsize=8.5, ncol=1)
    ax = axs[2]
    ax.axis("off")
    ax.set_title("C/D. What the bag can and cannot give")
    lines = ["can give:", "  mass = E/c^2, weight = inertia", "  hadron masses, sizes, pressures",
             "  a scale ~ B^(1/4) from one number", "", "cannot give:", "  point-like leptons (size)",
             f"  207 and 3477 (needs (N x) ratio {(m_mu_MeV[0] / m_e_MeV[0]) ** (4 / 3):.0f} and "
             f"{(m_tau_MeV[0] / m_e_MeV[0]) ** (4 / 3):.0f})",
             "  a link between B and dark energy", "", f"dark-energy bag: M = {M_bag * 1e3:.1f} meV, R = {R_bag * 1e6:.0f} um"]
    ax.text(0.02, 0.97, "\n".join(lines), va="top", family="monospace", fontsize=10)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    R.save()


if __name__ == "__main__":
    main()
