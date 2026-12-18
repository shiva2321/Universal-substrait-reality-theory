"""
r272 / E267 -- Is the electron a different KIND of trap?  A point (orientation) defect whose mass is the stressed-grain
cloud around it, the three leptons as one defect at different vibration levels, and a hard cutoff after three modes.

Shivam's proposal (2026-12-14): the proton is a bulk pressure pocket (E190-E193 work for it), the electron is a point
flaw (disclination / mismatched grain) with no cavity, its mass is the drag cloud of stressed grains; e, mu, tau are
the same flaw 'vibrating' at different levels; the ladder stops after three because a fourth mode would not fit.

Parts
  A  cloud-mass budget for a point orientation defect (hedgehog-type, energy density K/r^2 up to a cut-off radius):
     E = 4 pi K l_s, and a quantum state of size l_s has E >= hbar c / l_s  ->  mass floor sqrt(4 pi K hbar c).
     What stiffness K does the electron need, versus the stiffness gravity needs (c^4/G)?
  B  how much of that mass sits inside the measured size limit (point-like?), versus a bag;
     which orientation fields even allow a stable point defect or a spin-1/2 line (textbook homotopy, listed).
  C  'vibration levels': how many levels a vibrating cloud has below the muon (dense spectrum), and the radiative
     decay suppression a level would need (mu -> e gamma, tau -> mu gamma).  Evenly spaced ladders.
  D  'exactly three modes': bound-state counting in three standard potentials, and the best fit of the lepton
     mass ratios from the three levels.

Run: OMP_NUM_THREADS=1 python3 research/r272_point_defect_cloud_and_levels.py    (a few seconds)
"""
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.special import spherical_jn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from lab import G0, c, hbar, eV  # noqa: E402
from common import m_e_MeV, m_mu_MeV, m_tau_MeV  # noqa: E402

NAME = "r272_point_defect_cloud_and_levels"
R = Report(NAME)

HC = hbar * c / eV                      # eV m
ME, MMU, MTAU = (x[0] * 1e6 for x in (m_e_MeV, m_mu_MeV, m_tau_MeV))   # eV
LAMC = HC / ME                          # reduced Compton wavelength of the electron, m
LP = math.sqrt(hbar * G0 / c ** 3)      # Planck length
EP = HC / LP                            # Planck energy hbar c / l_P in eV
KP = EP / LP                            # c^4/G in eV/m  (gravity's natural stiffness: energy per length)
R_LIMIT = 2.8e-19                       # m, electron size limit used in E190 (LEP Bhabha)
A_GRAIN = 3.2 * LP                      # grain spacing used for the Jacobson fit (E90/E140)

# =============================================================================================================
R.section("A. Cloud mass of a point orientation defect: what stiffness does the electron need?")
R("Model: orientation (director-type) field, hedgehog n = r_hat.  Energy density = K/r^2 (one-constant, K = energy/length),")
R("so the energy inside radius r is 4 pi K r.  The cloud has to stop at a screening length l_s, so E = 4 pi K l_s.")
R("A quantum state that is only l_s wide has at least E >= hbar c / l_s  (uncertainty, factor 1/2 ignored).")
R("Together:  E^2 >= 4 pi K hbar c  ->  mass floor  M_floor c^2 = sqrt(4 pi K hbar c).  (Classical size l_s = E/(4 pi K).)")
R("")
R(f"  hbar c                         = {HC:.4e} eV m")
R(f"  electron reduced Compton length = {LAMC:.3e} m")
R(f"  Planck length                   = {LP:.3e} m")
R(f"  gravity's stiffness c^4/G       = {KP:.3e} eV/m  = {KP * eV:.3e} J/m  (= hbar c / l_P^2)")
R("")
floor_P = math.sqrt(4 * math.pi * KP * HC)
R(f"  mass floor for K = c^4/G        = {floor_P:.3e} eV = {floor_P / EP * 1.0:.2f} Planck energies "
  f"= {floor_P / ME:.2e} electron masses")
K_need = ME ** 2 / (4 * math.pi * HC)
R(f"  K for which the floor equals m_e = {K_need:.3e} eV/m = {K_need * eV:.3e} J/m")
R(f"  ratio to gravity's stiffness     = {K_need / KP:.2e}   ({math.log10(K_need / KP):.1f} orders)")
R(f"  decay constant f = sqrt(K hbar c)= {math.sqrt(K_need * HC) / 1e6:.3f} MeV  (an orientation sector at the electron mass)")
R(f"  the same sector's own 'Planck length' hbar c/f = {HC / math.sqrt(K_need * HC):.2e} m  ({HC / math.sqrt(K_need * HC) / LAMC:.1f} Compton lengths)")
R("")
E_grain = 4 * math.pi * KP * A_GRAIN
R(f"  with gravity-scale stiffness and the smallest allowed cloud (a = 3.2 l_P): E = 4 pi K a = {E_grain:.2e} eV "
  f"= {E_grain / ME:.1e} m_e  ({E_grain / EP:.0f} Planck energies)")
R(f"  -> the electron is {ME / E_grain:.1e} of that.  (m_e/m_Planck is {ME / EP:.1e}; the defect picture does not remove the hierarchy.)")
R("")
R("Reading: a point defect whose mass is a stressed cloud is Planck-heavy if the orientation stiffness is the one gravity needs.")
R("For the electron the orientation sector must have its own stiffness ~46 orders lower, i.e. a separate sector with decay")
R("constant ~0.14 MeV.  That is the hierarchy m_e/m_P moved into K, not explained.  (Same number as E71: e^(-ML) with ML = 51.)")

# =============================================================================================================
R.section("B. Where does the mass sit, and which orientation fields allow the object at all?")
l_s = LAMC
f_core = R_LIMIT / l_s
R(f"  hedgehog with l_s = Compton length: mass inside the size limit {R_LIMIT:.1e} m = {f_core:.1e} of the total")
R("  -> point-like at the probes' resolution; nearly all the energy is in the far cloud (a plus for 'different kind of trap').")
R(f"  bag (E190): all the mass inside R, needs M R >= 2 hbar c -> R >= {2 * LAMC:.2e} m, "
  f"{2 * LAMC / R_LIMIT:.1e} x the limit  (the E190/E193 result).")
R("")
R("  Which order-parameter spaces carry which defects (standard homotopy facts, not computed here):")
R("     vector/director n in S^2     pi_2 = Z      point hedgehog (integer charge, no spin 1/2 by itself)")
R("     nematic RP^2                 pi_2 = Z, pi_1 = Z2")
R("     full frame SO(3) (grain axes) pi_1 = Z2    disclination LINE (Z2), pi_2 = 0: no stable point defect")
R("     SU(2) = S^3                  pi_3 = Z      point texture (skyrmion, needs a gradient-stabilising term)")
R("  So 'a point disclination of the grain frame' does not exist as a stable point: the Z2 object with spin-1/2 flavour is a")
R("  line, and a closed loop of it is the E240-E248 lepton loop (1e3-1e7 too big).  The point-like option is the hedgehog of a")
R("  vector field, for which spin 1/2 has to be added by hand (Finkelstein-Rubinstein-type constraint; not derived here).")

# =============================================================================================================
R.section("C. 'One defect vibrating at different levels'")
R("C1. How many levels sit below the muon if the cloud vibrates?  Weyl count for a scalar wave in a sphere whose lowest")
R("    level is the electron (x = omega R / c = pi, N(x) ~ 2 x^3 / (9 pi) - leading term), and for a 1-D string-like cloud.")
for name, m in (("muon", MMU), ("tau", MTAU)):
    x = math.pi * m / ME
    n3 = 2 * x ** 3 / (9 * math.pi)
    n1 = x / math.pi
    R(f"    {name:4s}: x = {x:9.1f}   levels below it: 3-D cavity ~ {n3:.2e}   1-D string ~ {n1:.0f}   observed: 1 (e) + 0 other")
R("")
R("    first few exact modes of the 3-D spherical cavity (zeros of j_l), relative to the lowest:")
zeros = []
for l in range(0, 4):
    xs = np.linspace(0.5, 12, 24000)
    f = spherical_jn(l, xs)
    idx = np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0]
    for i in idx[:3]:
        z = brentq(lambda x: spherical_jn(l, x), xs[i], xs[i + 1])
        zeros.append((z, l))
zeros.sort()
x0 = zeros[0][0]
R("    " + "  ".join(f"{z / x0:.2f}(l={l})" for z, l in zeros[:8]))
R("    -> the first excitation is at ~1.4 m_e, the next at ~1.8, 2.0, 2.3, ...: a forest, not 207 and 3477 with nothing between.")
R("    (E70/E71 found the same: partner at 3 m_e for a gapped trap; generations as overtones ruled out.)")
R("")
R("C2. An excited lepton decays by photon emission.  Naive electromagnetic width Gamma ~ alpha * Delta E (E1/M1, size ~ 1/E):")
alpha = 1 / 137.035999
hbar_MeV_s = 6.582119569e-22
for name, dE, tau_s, br in (("mu -> e gamma", (MMU - ME) / 1e6, 2.1969811e-6, 4.2e-13),
                            ("tau -> mu gamma", (MTAU - MMU) / 1e6, 2.903e-13, 4.2e-8)):
    gam_w = hbar_MeV_s / tau_s
    gam_g = alpha * dE
    need = br * gam_w
    R(f"    {name:16s} DeltaE = {dE:7.1f} MeV   Gamma_total(weak) = {gam_w:.2e} MeV   naive Gamma_gamma = {gam_g:.2e} MeV"
      f"   limit BR < {br:.1e} -> Gamma_gamma < {need:.1e} MeV  -> suppression {need / gam_g:.1e}")
R("    (BR limits MEG / B-factories typed from memory.)  So a vibration level would need a 1e-17..1e-28 suppression of its")
R("    decay to the lower level: that is an exact conserved flavour label, not a vibration.")
R("C3. 'Giving the electron energy' (photons, beams, pressure, magnetic fields): the energy goes into motion, E^2 = p^2c^2 + m^2c^4,")
R("    rest mass unchanged (LEP electrons at 104 GeV are still electrons).  An internal excitation would be a resonance e*; searches")
R("    for e* -> e gamma find none (limits in the TeV range, from memory).  If the medium's local state changed the rest mass,")
R("    E262 applies: |k_e - k_nucleon| < 2e-10 (MICROSCOPE), clocks < 2.5e-5.")
R("")
R("C4. Evenly spaced ladder m_n = n m_1 (harmonic oscillator, n integer):")
r_mu, r_tau = MMU / ME, MTAU / ME
sig_mu = r_mu * math.hypot(m_mu_MeV[1] / m_mu_MeV[0], m_e_MeV[1] / m_e_MeV[0])
sig_tau = r_tau * math.hypot(m_tau_MeV[1] / m_tau_MeV[0], m_e_MeV[1] / m_e_MeV[0])
R(f"    m_mu/m_e  = {r_mu:.4f} +- {sig_mu:.4f}  nearest integer {round(r_mu)}  miss {abs(r_mu - round(r_mu)):.3f} = "
  f"{abs(r_mu - round(r_mu)) / sig_mu:.1e} sigma")
R(f"    m_tau/m_e = {r_tau:.2f} +- {sig_tau:.2f}   nearest integer {round(r_tau)}  miss {abs(r_tau - round(r_tau)):.2f} = "
  f"{abs(r_tau - round(r_tau)) / sig_tau:.1f} sigma  (a random number is at least this close to an integer "
  f"{100 * min(1.0, 2 * abs(r_tau - round(r_tau))):.0f}% of the time at this precision: no information)")
R("    -> a plain ladder misses the muon by 5e4 sigma, and still needs 3474 unseen rungs.")

# =============================================================================================================
R.section("D. 'A hard cutoff after mode three': bound-state counting and the best lepton fit")
T1 = math.log(MMU / MTAU)       # ln(m_mu/m_tau)
T2 = math.log(ME / MTAU)        # ln(m_e/m_tau)
R(f"  targets (e-folds): ln(m_mu/m_tau) = {T1:.4f}, ln(m_e/m_tau) = {T2:.4f}")


def well3d(xi, nmax=8):
    out = []
    for n in range(1, nmax + 1):
        lo = (n - 0.5) * math.pi + 1e-9
        hi = min(n * math.pi - 1e-9, xi - 1e-9)
        if lo >= hi:
            break
        g = lambda x: x / math.tan(x) + math.sqrt(max(xi * xi - x * x, 0))   # noqa: E731
        try:
            out.append(brentq(g, lo, hi))
        except ValueError:
            break
    return [xi ** 2 - x ** 2 for x in out], [x ** 2 for x in out]


def well1d(xi, nmax=8):
    out = []
    for j in range(nmax):
        lo = j * math.pi / 2 + 1e-9
        hi = min((j + 1) * math.pi / 2 - 1e-9, xi - 1e-9)
        if lo >= hi:
            break
        if j % 2 == 0:
            g = lambda x: x * math.tan(x) - math.sqrt(max(xi * xi - x * x, 0))   # noqa: E731
        else:
            g = lambda x: -x / math.tan(x) - math.sqrt(max(xi * xi - x * x, 0))  # noqa: E731
        try:
            out.append(brentq(g, lo, hi))
        except ValueError:
            break
    return [xi ** 2 - x ** 2 for x in out], [x ** 2 for x in out]


def poschl(lam, nmax=8):
    ks = [lam - n for n in range(nmax) if lam - n > 0]
    return [k * k for k in ks], [(lam ** 2 - k * k) for k in ks]


def miss_binding(eb):
    """binding energies sorted large->small = tau, mu, e; return max |miss| in e-folds"""
    eb = sorted(eb, reverse=True)
    if len(eb) < 3 or eb[2] <= 0:
        return None
    y1 = math.log(eb[1] / eb[0])
    y2 = math.log(eb[2] / eb[0])
    return max(abs(y1 - T1), abs(y2 - T2)), (y1, y2)


results = {}
for label, fn, xs in (("3-D spherical well (s-waves)", well3d, np.geomspace(0.6, 40, 60000)),
                      ("1-D finite well", well1d, np.geomspace(0.3, 40, 60000)),
                      ("Poschl-Teller (levels kappa_n = lambda-n)", poschl, np.geomspace(0.5, 40, 60000))):
    best = None
    best3 = None
    wins3 = 0
    tot = 0
    for xi in xs:
        eb, ek = fn(xi)
        n_b = len(eb)
        tot += 1
        if n_b == 3:
            wins3 += 1
        if n_b >= 3:
            top = sorted(eb, reverse=True)[:3]
            m = miss_binding(top)
            if m is not None and (best is None or m[0] < best[0]):
                best = (m[0], xi, m[1], n_b)
        if n_b == 3:
            m = miss_binding(eb)
            if m is not None and (best3 is None or m[0] < best3[0]):
                best3 = (m[0], xi, m[1])
    results[label] = (best, best3, wins3 / tot)
    R(f"  {label}")
    R(f"      exactly 3 bound states for {100 * wins3 / tot:.1f}% of a log-flat prior on the strength (0.3..40) = {-math.log2(wins3 / tot):.1f} bits")
    if best3:
        R(f"      exactly-3 case, masses = binding energies: best max miss = {best3[0]:.2f} e-folds (factor {math.exp(best3[0]):.1f}) "
          f"at strength {best3[1]:.3f}; achieved ln(mu/tau), ln(e/tau) = {best3[2][0]:.2f}, {best3[2][1]:.2f}")
    if best:
        R(f"      any number of levels (top three): best max miss = {best[0]:.2f} e-folds at strength {best[1]:.2f} (N_bound = {best[3]})")

R("")
R("  Reading: with m proportional to binding energy, one level can be made light by sitting at threshold, but the other two are")
R("  then O(1) apart (E_b2/E_b1 ~ 0.4-0.7, not 0.06), so one strength parameter cannot give both 207 and 17.  With m proportional to")
R("  level energy above the bottom the ratios are 1 : 4 : 9 -like.  'Exactly three' is a window in the well strength worth the")
R("  bits printed above unless the strength itself is predicted; it does not fix the masses.")

# ---- figure -----------------------------------------------------------------------------------------------
style_ok = True
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
style(plt)
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
a = ax[0]
Ks = np.logspace(-48, 0, 100)
a.loglog(Ks, np.sqrt(4 * math.pi * Ks * KP * HC) / ME, color=S1)
a.axhline(1, color=S2, ls="--")
a.axvline(K_need / KP, color=S2, ls=":")
a.axvline(1, color=MUTED, ls=":")
a.set_xlabel("orientation stiffness K / (c^4/G)")
a.set_ylabel("lightest defect mass / m_e")
a.set_title("Cloud-mass floor sqrt(4 pi K hbar c)")
a.text(K_need / KP * 3, 3e3, "needs K ~ 1e-46 of gravity's", color=S2, fontsize=9, rotation=90, va="bottom")
b = ax[1]
xi = np.linspace(2.0, 12, 1500)
for label, fn, col in (("3-D well", well3d, S1), ("1-D well", well1d, S2), ("Poschl-Teller", poschl, S3)):
    ys = []
    for x in xi:
        eb, _ = fn(x)
        m = miss_binding(sorted(eb, reverse=True)[:3]) if len(eb) >= 3 else None
        ys.append(np.nan if m is None else m[0])
    b.plot(xi, ys, label=label, color=col)
b.set_ylim(0, 8)
b.set_xlabel("well strength (xi or lambda)")
b.set_ylabel("worst miss of (mu/tau, e/tau), e-folds")
b.set_title("Three-level ladders vs the lepton ratios")
b.legend()
save_fig(fig, NAME, "cloud_floor_and_ladders")
R.save()
