"""
r145 - Is there ONE measurable prediction where the substrate differs from Einstein?  (note: research/E140_prediction_beyond_einstein.md)

Question (Shivam, 2026-12-13, step 1 of the four next steps): find a concrete, quantitative prediction where the medium picture
(evenly spread random substrate, grain a ~ 2-3 Planck lengths, drain flow, inner texture, density cap) and GR / QFT disagree,
estimate its size and check it against current or near-future measurements.  Say so honestly if every candidate is unmeasurably small.

Two substrate options survive in THEORY_CURRENT.md, and they predict DIFFERENT things, so every candidate is evaluated for both:
  (A) a SPATIAL random substrate with a rest frame (E57, E59): waves disperse, omega = c k [1 - beta (k a)^2], beta = 0.0407 (r62);
  (B) a SPACETIME random substrate (causal set, E80): no rest frame, no dispersion; instead an everpresent fluctuating Lambda
      (Sorkin) and momentum 'swerves'.  Lambda is computed in r146.

  P1  Map the substrate's dispersion onto the standard LIV parameter eta_2 (E^2 = p^2 + eta_2 p^4 / E_P^2) and list the bounds.
  P2  THRESHOLD test (the sharp one): ultra-high-energy (UHE) photons pair-produce on the CMB, gamma + gamma_CMB -> e+ e-.
      A subluminal eta_2 ~ -1 raises the threshold as E^3 and makes the universe transparent to photons above ~1e18 eV.
      Compute the attenuation length with and without the substrate, and compare with the Pierre Auger photon bound.
  P3  Size of every other candidate (time of flight, GW dispersion, interferometer noise from moving through frozen disorder,
      isotropy noise, black-hole bounce corrections, echoes, preferred frame) against the best current sensitivity.

SI units, energies in eV unless stated.  Inputs typed by hand are marked [typed] with their source.
"""
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, c, hbar, planck_length, save_fig, style  # noqa: E402

NAME = "r145_prediction_beyond_einstein"
C0 = float(c)
LP = planck_length()
E_P = 1.220890e28          # Planck energy, eV (sqrt(hbar c^5/G))
M_E = 0.51099895e6         # eV
SIGMA_T = 6.6524587e-29    # m^2
KT_CMB = 8.617333e-5 * 2.7255   # eV
HBARC = 1.97326980e-7      # eV m
MPC = 3.0857e22            # m

BETA = 0.0407              # [r62/E57] 3D CFL Poisson substrate, 1 - omega/(ck) = beta (ka)^2 (scalar waves)
BETA_RANGE = (0.03, 0.07)  # [r62] spread over the substrates measured (2D and 3D samples, 0.0365-0.0658)
A_JACOBSON = 3.2           # [E59/r64] spacing in lP from Jacobson's G with N_s = 100 field species (3.15-3.25)

# ---- measured bounds [typed] -------------------------------------------------------------------------------------------
AUGER_DGAMMA2 = 1e-58      # Auger JCAP 01 (2022) 023, arXiv:2112.06773: delta_gamma,2 > -1e-58 eV^-2 (5 sigma), ONLY in the
                           # scenario with a sub-dominant proton component above 1e19 eV; no photon bound in the reference scenario
AUGER_DHAD2 = 1e-57        # same paper: delta_had,2 < 1e-57 eV^-2 (superluminal hadrons only)
LHAASO_TOF2 = 6.9e11 * 1e9 # LHAASO GRB 221009A, PRL 133, 071501 (2024): E_QG,2 > 6.9e11 GeV (subluminal, 95 %)
LHAASO_CHER2 = 2e16 * 1e9  # LHAASO Crab, arXiv:2204.02956: superluminal electrons E_LV,e2 > 2e16 GeV (vacuum Cherenkov)
LHAASO_DECAY2 = 1.23e15 * 1e9  # same paper: superluminal photon decay E_LV,gamma2 > 1.23e15 GeV


def eta_from_substrate(a_lp, beta=BETA):
    """omega = c k (1 - beta (ka)^2)  =>  E^2 = p^2 c^2 (1 - 2 beta (pa/hbar)^2)  =>  eta_2 = -2 beta (a/lP)^2 (E_P = hbar c / lP)."""
    return -2.0 * beta * a_lp ** 2


# ----------------------------------------------------------------------------------------------------------------------
def p1_mapping(p):
    p.section("P1. The substrate's dispersion in the standard language of Lorentz-violation tests")
    p("Substrate (A): 1 - omega/(ck) = beta (ka)^2 with beta = 0.0407 (r62, 3D, the same in every direction to 0.5 %).")
    p("Squaring: E^2 = p^2 c^2 [1 - 2 beta (p a / hbar)^2] = p^2 c^2 + eta_2 p^4 c^4 / E_P^2 with  eta_2 = -2 beta (a / lP)^2.")
    p("Auger's convention (arXiv:2112.06773 eq. 2.2): E^2 - p^2 = m^2 + delta_n E^(2+n)  =>  delta_2 = eta_2 / E_P^2.")
    p("Sign: NEGATIVE (subluminal, slower than c at high energy) for every substrate measured in r62: a grain can only slow waves.")
    p("Odd powers (eta_1, birefringence) vanish for a parity-symmetric random substrate (r62), so the leading effect is quadratic.")
    p("")
    p(f"  {'spacing a / lP':>16} {'eta_2 (beta=0.0407)':>22} {'range beta 0.03-0.07':>26}")
    for a in (0.5, 1.0, 2.0, A_JACOBSON, 5.0, 10.0):
        e0 = eta_from_substrate(a)
        lo, hi = eta_from_substrate(a, BETA_RANGE[0]), eta_from_substrate(a, BETA_RANGE[1])
        p(f"  {a:>16.2f} {e0:>22.3f} {lo:>12.3f} .. {hi:<10.3f}")
    eJ = eta_from_substrate(A_JACOBSON)
    p(f"  => at Jacobson's spacing (a = {A_JACOBSON} lP, E59) the substrate predicts eta_2 = {eJ:.2f}: an O(1) Planck-scale coefficient,")
    p("     i.e. NOT tuned small.  Substrate (B) (spacetime-random, causal set) predicts eta_2 = 0 exactly (no frame to disperse in).")
    p("")
    p("Caveats:  [1] beta is measured for SCALAR waves; the photon is a vector wave on the cell complex (Maxwell via discrete exterior")
    p("calculus is open, THEORY_CURRENT 8.3), so beta_photon is assumed equal to O(1) accuracy [guess].  [2] Dimension-4 Lorentz")
    p("violation induced by loops (Collins et al. 2004) is E80's separate tuning problem; this test assumes it is somehow absent.")
    return eJ


# ----------------------------------------------------------------------------------------------------------------------
def bw_sigma(s):
    """Breit-Wheeler cross-section (m^2) for gamma gamma -> e+ e- at invariant s (eV^2)."""
    out = np.zeros_like(s)
    ok = s > 4 * M_E ** 2
    b = np.sqrt(1 - 4 * M_E ** 2 / s[ok])
    out[ok] = 3 * SIGMA_T / 16 * (1 - b ** 2) * (2 * b * (b ** 2 - 2) + (3 - b ** 4) * np.log((1 + b) / (1 - b)))
    return out


def attenuation_length(E, eta_g, eta_e):
    """Mean free path (m) of a photon of energy E (eV) on the CMB, with LIV.
    Threshold kinematics (head-on, collinear e+e- each E/2, derived in P2): 4 eps E = 4 m^2 + (eta_e/4 - eta_g) E^4 / E_P^2.
    Following Galaverni & Sigl (PRL 100, 021102, 2008) the cross-section is evaluated at s_eff = s - Delta,
    Delta = (eta_e/4 - eta_g) E^4 / E_P^2.
    1/lambda = int d eps n(eps) / (8 E^2 eps^2) int_{4m^2+Delta}^{4 E eps} ds s sigma(s - Delta)."""
    Delta = (eta_e / 4 - eta_g) * E ** 4 / E_P ** 2
    eps = np.logspace(math.log10(KT_CMB) - 4, math.log10(KT_CMB) + 2.0, 700)
    n = eps ** 2 / (math.pi ** 2 * HBARC ** 3) / np.expm1(eps / KT_CMB)   # photons per m^3 per eV
    inner = np.zeros_like(eps)
    smin = 4 * M_E ** 2 + max(Delta, 0.0) if Delta > 0 else 4 * M_E ** 2 + Delta
    smin = max(smin, 4 * M_E ** 2 * 1.0000001 + Delta)
    for i, ep in enumerate(eps):
        smax = 4 * E * ep
        if smax <= smin:
            continue
        s = np.logspace(math.log10(smin), math.log10(smax), 400)
        f = s * bw_sigma(s - Delta)
        inner[i] = np.trapezoid(f, s)
    integrand = n * inner / (8 * E ** 2 * eps ** 2)
    rate = np.trapezoid(integrand, eps)
    return np.inf if rate <= 0 else 1.0 / rate


def p2_threshold(p, eJ):
    p.section("P2. The sharp test: ultra-high-energy photons and the CMB (pair-production threshold)")
    p("Derivation (head-on, at threshold the e+ e- share E equally):  energy  E + eps = 2 E_e,  momentum  p - eps = 2 p_e.")
    p("  (E+eps)^2 - (p-eps)^2 = 4 (E_e^2 - p_e^2)  ->  eta_g p^4/E_P^2 + 4 eps E = 4 m_e^2 + 4 eta_e (p/2)^4 / E_P^2")
    p("  ->  eps_th(E) = m_e^2 / E + (eta_e/4 - eta_g) E^3 / (4 E_P^2).")
    p("  GR: eps_th falls as 1/E (higher-energy photons need softer partners).  Substrate (eta_e = eta_g = eta < 0): the second")
    p("  term (3/4)|eta| E^3 / (4 E_P^2) RISES as E^3 and wins above E_x = (16 m_e^2 E_P^2 / (3|eta|))^(1/4).")
    for eta in (-0.07, eJ, -7.0):
        Ex = (16 * M_E ** 2 * E_P ** 2 / (3 * abs(eta))) ** 0.25
        # energy at which eps_th crosses the CMB peak energy 2.7 kT (photons become effectively free of the CMB)
        Es = np.logspace(16, 22, 4000)
        eth = M_E ** 2 / Es + 0.75 * abs(eta) * Es ** 3 / (4 * E_P ** 2)
        cross = Es[np.argmax((eth > 10 * KT_CMB) & (Es > Ex))]
        p(f"  eta = {eta:7.2f}:  E_x = {Ex:.2e} eV;  threshold back above 10 kT_CMB (CMB effectively transparent) at E = {cross:.2e} eV")
    p("")
    p("Attenuation length on the CMB (Breit-Wheeler, s_eff = s - Delta; radio background not included -> GR lengths above 1e19 eV")
    p("are upper limits; the LIV shift acts on the radio background even more strongly since its photons are softer):")
    Es = np.logspace(17, 21, 25)
    cases = [("GR / substrate (B)", 0.0), ("substrate (A), a = 1 lP", eta_from_substrate(1.0)),
             (f"substrate (A), a = {A_JACOBSON} lP", eJ)]
    table = {}
    for lab, eta in cases:
        lam = np.array([attenuation_length(E, eta, eta) for E in Es]) / MPC
        table[lab] = lam
    p(f"  {'E (eV)':>10} " + " ".join(f"{lab:>30}" for lab, _ in cases))
    for i, E in enumerate(Es):
        if i % 3 == 0:
            p(f"  {E:>10.2e} " + " ".join(f"{(table[lab][i] if np.isfinite(table[lab][i]) else 1e9):>28.3g} Mpc"
                                       for lab, _ in cases))
    # check GR against literature: CMB-only attenuation minimum ~ 8 kpc at ~2e15 eV (Gould & Schreder); at 1e19 ~ few Mpc
    lam15 = attenuation_length(2.2e15, 0.0, 0.0) / (MPC / 1000)
    p(f"  Sanity check (GR): at 2.2e15 eV the CMB attenuation length is {lam15:.1f} kpc (literature: ~8-10 kpc, the Galactic PeV horizon).")
    p("")
    # Auger: delta_gamma,2 > -1e-58 eV^-2  ->  |eta_g| < 1e-58 E_P^2
    eta_auger = AUGER_DGAMMA2 * E_P ** 2
    # Auger varies the PHOTON coefficient only (electrons Lorentz invariant): threshold shift |eta_g| E^4/E_P^2.
    # In the substrate electrons share eta, so the shift is (3/4)|eta| E^4/E_P^2: the same data bound |eta| < eta_auger / 0.75.
    eta_lim = eta_auger / 0.75
    a_max = math.sqrt(eta_lim / (2 * BETA))
    p(f"Auger photon bound (conditional on a sub-dominant proton component above 1e19 eV, 5 sigma):  |eta_gamma,2| < {eta_auger:.4f}")
    p(f"  (photon-only LIV).  With electrons sharing the substrate's eta the threshold shift is 3/4 as large -> |eta| < {eta_lim:.4f}.")
    p(f"  substrate (A) prediction at Jacobson's spacing: |eta| = {abs(eJ):.2f}  ->  {abs(eJ)/eta_lim:.0f}x above the bound.")
    p(f"  allowed spacing: a < {a_max:.2f} lP (beta = 0.0407);  {math.sqrt(eta_lim/(2*BETA_RANGE[1])):.2f}-"
      f"{math.sqrt(eta_lim/(2*BETA_RANGE[0])):.2f} lP over beta 0.03-0.07.")
    p(f"  Jacobson's G needs a = lP sqrt(4 N_s eta_1) (E59): a < {a_max:.2f} lP means N_s < {(a_max/A_JACOBSON)**2*100:.0f} species,")
    p("  but the Standard Model alone has ~100.  => IF the highest-energy cosmic rays contain some protons, substrate (A) with photons")
    p("  dispersing like its scalar waves is RULED OUT.  If they are all heavy nuclei (as Auger's composition trend suggests), the")
    p("  bound disappears and the test moves to the next generation (AugerPrime composition, GRAND, IceCube-Gen2 radio).")
    p("Substrate (B) predicts GR's attenuation exactly: a UHE photon flux far above GR's cosmogenic expectation would rule out (B);")
    p("a flux consistent with GR, together with a proven proton fraction, rules out (A).  The test DISCRIMINATES between the two.")
    # time of flight and other bounds
    p("")
    p("Other bounds on the same coefficient (both much weaker than the threshold test):")
    eqg2 = E_P / math.sqrt(abs(eJ) * 1.5)   # group velocity 1 - (3/2)|eta|(E/E_P)^2  <->  1 - (3/2)... LHAASO uses 1-(n+1)/2 (E/E_QG)^n
    p(f"  time of flight, LHAASO GRB 221009A: E_QG,2 > {LHAASO_TOF2/1e9:.1e} GeV;  substrate: E_QG,2 = {eqg2/1e9:.1e} GeV ->"
      f" factor {eqg2/LHAASO_TOF2:.1e} too small to see (E57 found the same).")
    p(f"  photon decay / vacuum Cherenkov (LHAASO Crab): need SUPERluminal photons / electrons -> not triggered by a subluminal")
    p(f"  substrate.  If electrons and photons have different beta, electrons are superluminal RELATIVE to light; the Crab bound")
    p(f"  E_LV,e2 > 2e16 GeV allows |eta_e - eta_gamma| up to {(E_P/LHAASO_CHER2)**2:.1e}: no constraint at O(1).")
    p(f"  Auger hadrons: bound only superluminal hadrons (|eta| < {AUGER_DHAD2*E_P**2:.2f}); a subluminal substrate is untested there.")
    return Es, table, eta_lim, a_max


# ----------------------------------------------------------------------------------------------------------------------
def p3_other_candidates(p, eJ):
    p.section("P3. Every other candidate: predicted size vs best current sensitivity (log10 of the ratio; >= 0 means testable now)")
    a = A_JACOBSON * LP
    rows = []
    # 1 threshold (computed above)
    rows.append(("UHE photon threshold (Auger, if protons present)", "A", math.log10(abs(eJ) / (AUGER_DGAMMA2 * E_P ** 2 / 0.75))))
    # 2 time of flight
    rows.append(("Photon time of flight, quadratic (LHAASO GRB)", "A",
                 math.log10(LHAASO_TOF2 ** 2 / (E_P ** 2 / (1.5 * abs(eJ))))))
    # 3 lab light-speed anisotropy (CFL long-wave speed exactly isotropic; sample noise 3e-49 at 1 cm, r62)
    rows.append(("Light-speed anisotropy, lab cavities (1e-18)", "A", math.log10(3e-49 / 1e-18)))
    # 4 direction dependence of G (r62: 2e-35 vs 1.6e-9)
    rows.append(("Direction-dependent G, pulsars (1.6e-9)", "A", math.log10(2e-35 / 1.6e-9)))
    # 5 GW dispersion at LIGO: fractional speed shift beta (ka)^2 at 100 Hz vs |c_gw/c - 1| < 1e-15
    k = 2 * math.pi * 100 / C0
    rows.append(("GW dispersion at 100 Hz (GW170817, 1e-15)", "A", math.log10(BETA * (k * a) ** 2 / 1e-15)))
    # 6 interferometer noise from sweeping through frozen disorder at v = 370 km/s (CMB dipole)
    v, L, w = 3.7e5, 4e3, 0.06
    asd = math.sqrt(2 * a ** 3 * L / (w * v))   # m/sqrt(Hz), per-cell index variance set to 1 (upper bound)
    rows.append(("LIGO noise from moving through frozen grain", "A", math.log10(asd / 4e-20)))
    p(f"  interferometer: arm L = 4 km, beam w = 6 cm, speed through the substrate v = 370 km/s (CMB frame):")
    p(f"    path-length noise ASD = sqrt(2 a^3 L / (w v)) = {asd:.1e} m/sqrt(Hz) (per-cell index variance 1, an upper bound)")
    p(f"    vs LIGO ~4e-20 m/sqrt(Hz) at 100 Hz;  Holometer (Hogan-type noise) is less sensitive in this form.")
    # 7 BH exterior correction from the density cap: f = 1 - 2M/r + beta M^2/r^4 ; relative at photon sphere ~ (lP/r_g)^2
    rg = 1.477e3 * 6.5e9    # M87* gravitational radius, m
    rows.append(("Bounce-cap correction to M87* shadow (EHT ~10 %)", "A+B", math.log10((LP / rg) ** 2 / 0.1)))
    rg10 = 1.477e3 * 10
    rows.append(("Bounce-cap correction to 10 Msun ringdown (LIGO ~10 %)", "A+B", math.log10((LP / rg10) ** 2 / 0.1)))
    # 8 preferred-frame alpha_1 (substrate's own couplings c14; free parameter) -> not a prediction; mark separately
    # 9 Everpresent Lambda: O(1) relative to critical density -> computed in r146; placeholder value filled there
    import json
    sj = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "r146_everpresent_lambda_summary.json")
    lr = json.load(open(sj))["log10_ratio"] if os.path.exists(sj) else float("nan")
    p(f"  everpresent Lambda (r146): typical change of dark energy since z = 1 vs DESI's ~25 % precision -> log10 ratio {lr:+.1f}")
    rows.append(("Everpresent Lambda: dark energy wanders (DESI, r146)", "B", lr))
    p("")
    p(f"  {'candidate':<56} {'substrate':>9} {'log10(prediction / sensitivity)':>34}")
    for name, sub, lr in rows:
        p(f"  {name:<56} {sub:>9} {lr:>34.1f}")
    p("")
    p("  Not predictions (free parameters, or no signal):")
    p("   * Preferred-frame couplings c13, c14, c2 (alpha_1, alpha_2): bounded (E60) but not fixed by the substrate.")
    p("   * Black-hole echoes: the river horizon is smooth (E62), the cap acts only near the centre -> NO echoes; agrees with LIGO's")
    p("     null searches but GR says the same, so it does not discriminate.")
    p("   * Bounce of primordial black holes of ~1e23 kg today (E62): signal depends on whether such black holes exist; no bound.")
    p("   * Causal-set 'swerves' (momentum diffusion): its rate is a free parameter in the literature; only bounded.")
    p("   * Minimum black-hole mass 0.83 m_P (E64): remnants are not directly observable.")
    return rows


# ----------------------------------------------------------------------------------------------------------------------
def figures(Es, table, eJ, eta_lim, a_max, rows):
    style(plt)
    fig, axs = plt.subplots(1, 3, figsize=(20, 5.8), gridspec_kw={"width_ratios": [1, 1, 1.25]}, layout="constrained")
    # (a) attenuation length
    ax = axs[0]
    cols = [MUTED, S1, S2]
    for (lab, lam), col in zip(table.items(), cols):
        lam = np.where(np.isfinite(lam), lam, 1e6)
        ax.loglog(Es, np.minimum(lam, 1e6), color=col, label=lab, ls="--" if col == MUTED else "-")
    ax.axhline(4.3e3, color=MUTED, lw=0.8, ls=":")
    ax.text(2.5e19, 2.2e3, "Hubble radius", color=INK_2, fontsize=8)
    ax.text(3e19, 1.6e5, "no absorption at all", color=INK_2, fontsize=8)
    ax.set_ylim(1e-1, 1e6)
    ax.set_xlabel("photon energy (eV)")
    ax.set_ylabel("distance a photon survives on the CMB (Mpc)")
    ax.set_title("Grainy rest-frame substrate makes the universe\ntransparent to the highest-energy photons")
    ax.legend(loc="upper left", fontsize=8)
    # (b) eta vs spacing with bounds
    ax = axs[1]
    a_arr = np.logspace(-1, 1.3, 200)
    ax.fill_between(a_arr, 2 * BETA_RANGE[0] * a_arr ** 2, 2 * BETA_RANGE[1] * a_arr ** 2, color=S1, alpha=0.18, lw=0)
    ax.loglog(a_arr, 2 * BETA * a_arr ** 2, color=S1, label="substrate (A): |eta_2| = 2 beta (a/lP)^2")
    ax.axhline(eta_lim, color=S2, lw=1.6, label="Auger UHE photons (if protons present), 5 sigma")
    tof = E_P ** 2 / (1.5 * LHAASO_TOF2 ** 2)
    ax.axhline(tof, color=MUTED, ls="--", lw=1.2, label="LHAASO time of flight (GRB 221009A)")
    ax.axvspan(3.15, 3.25, color=S3, alpha=0.5, lw=0)
    ax.text(3.6, 3e-4, "spacing needed for\nJacobson's G (E59)", color=S3, fontsize=8)
    ax.set_ylim(1e-4, 1e16)
    ax.set_xlabel("substrate spacing a (Planck lengths)")
    ax.set_ylabel("|eta_2| (quadratic Lorentz-violation coefficient)")
    ax.set_title("Predicted coefficient vs the two bounds")
    ax.legend(loc="center right", fontsize=8)
    # (c) gap to measurability
    ax = axs[2]
    names = [r[0] for r in rows]
    vals = [r[1 + 1] for r in rows]
    subs = [r[1] for r in rows]
    colmap = {"A": S1, "B": S2, "A+B": S3}
    y = np.arange(len(rows))[::-1]
    ax.barh(y, vals, color=[colmap[s] for s in subs], height=0.6)
    ax.axvline(0, color=INK_2, lw=1)
    for yi, v in zip(y, vals):
        ax.text(v + 1.2 if v >= 0 else 1.2, yi, f"{v:+.1f}" if abs(v) < 5 else f"{v:.0f}", va="center", ha="left", fontsize=8, color=INK_2)
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8)
    ax.set_xlim(-100, 14)
    ax.set_xlabel("log10(predicted size / current sensitivity)  (0 = measurable now)")
    ax.set_title("How far each candidate is from being measured")
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=S1, label="rest-frame substrate (A)"), Patch(color=S2, label="spacetime-random (B), r146"),
                       Patch(color=S3, label="both")], loc="upper left", fontsize=8)
    save_fig(fig, NAME, "overview")


def main():
    p = Report(NAME)
    p(__doc__.strip().splitlines()[1])
    eJ = p1_mapping(p)
    Es, table, eta_lim, a_max = p2_threshold(p, eJ)
    rows = p3_other_candidates(p, eJ)
    figures(Es, table, eJ, eta_lim, a_max, rows)
    p.save()


if __name__ == "__main__":
    main()
