"""
r148 - Sharpening the ultra-high-energy photon test of the rest-frame substrate  (note: research/E141_sharpening_uhe_photon_test.md)

Inputs: r147 (light on the grain: beta_photon = 0.034, 0.80 x the scalar beta), r145 (threshold physics, attenuation length), Auger photon limits.

  U1  Allowed grain size with the simulated light dispersion, for several electron/photon dispersion ratios r = eta_e / eta_gamma.
      Auger varied only the photon coefficient; the pair-production threshold shift is (eta_e/4 - eta_g) E^4/E_P^2, so the same data bound
      |eta_g| (1 - r/4) < |eta_Auger|.
  U2  How much brighter would GZK photons be if the universe turned transparent?  Boost B(E) = Phi_gamma(substrate) / Phi_gamma(GR) from a
      uniform distribution of sources, photons born where protons interact: B = (1/l_loss + 1/l_GR) / (1/l_loss + 1/l_A).
      [toy: order of magnitude; l_loss = proton energy-loss length, typed below; photons taken at E_p / 10]
  U3  Reach of future detectors: for a given baseline photon fraction f_GR (Einstein's prediction) and improved limits (x1, x3, x10),
      down to which spacing a would the rest-frame substrate be excluded?

Inputs typed by hand are marked [typed].  Everything about the cosmic-ray composition above 10^19.5 eV is exactly the unknown that
decides this test.
"""
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from r145_prediction_beyond_einstein import (AUGER_DGAMMA2, E_P, KT_CMB, attenuation_length)  # noqa: E402

NAME = "r148_sharpening_uhe_photon_test"
BETA_GAMMA = 0.0340         # [r147] Maxwell on the Poisson Voronoi-Delaunay complex, 1 - omega/ck = beta (ka)^2
BETA_SCALAR = 0.0426        # [r147] same samples, scalar wave
ETA1 = 0.0247               # [E59] area coefficient per scalar species, stealthy substrate (Poisson 0.0260)
A_JAC = 3.15                # [E59] spacing in lP from Jacobson's G, N_s = 100 (stealthy)
# Auger SD 1500 m integral photon-fraction limits, 95 % CL (arXiv:2210.12959 Table 1)   [typed]
LIM = {1e19: 0.016, 2e19: 0.012, 4e19: 0.032}
# proton energy-loss length on the CMB, Mpc   [typed; standard GZK-horizon values, uncertain by ~2x]
LOSS_TAB = [(3e19, 3000.0), (4e19, 1500.0), (6e19, 400.0), (1e20, 130.0), (2e20, 45.0), (3e20, 28.0), (1e21, 12.0)]


def l_loss(Ep, scale=1.0):
    lx = np.log10([x for x, _ in LOSS_TAB])
    ly = np.log10([y for _, y in LOSS_TAB])
    return scale * 10 ** np.interp(np.log10(Ep), lx, ly)


def boost(E, eta, scale=1.0):
    lgr = attenuation_length(E, 0.0, 0.0) / 3.0857e22        # Mpc (CMB only: radio background would shorten it => B larger)
    la = attenuation_length(E, eta, eta) / 3.0857e22
    ll = l_loss(10 * E, scale)
    return (1 / ll + 1 / lgr) / (1 / ll + (0.0 if not np.isfinite(la) else 1 / la))


def main():
    p = Report(NAME)
    p(__doc__.strip().splitlines()[1])

    p.section("U1. Allowed grain size with the simulated light dispersion")
    eta_auger = AUGER_DGAMMA2 * E_P ** 2
    p(f"  Auger (arXiv:2112.06773, alternative scenario with protons above 1e19 eV): delta_gamma,2 > -1e-58 eV^-2  ->  |eta_gamma| < {eta_auger:.4f} (photon only).")
    p(f"  Light on the random grain (r147): beta_photon = {BETA_GAMMA} (scalar {BETA_SCALAR}).  eta_gamma = -2 beta (a/lP)^2.")
    p(f"  At Jacobson's spacing a = {A_JAC} lP: eta_gamma = {-2*BETA_GAMMA*A_JAC**2:.2f}  (r145 assumed {-2*0.0407*3.2**2:.2f}); ratio to the bound: "
      f"{2*BETA_GAMMA*A_JAC**2/eta_auger:.0f}.")
    p("")
    p(f"  {'r = eta_e/eta_g':>16} {'|eta_g| bound':>14} {'a_max (lP)':>11} {'N_s max (Jacobson)':>19} {'excluded at a = 3.15?':>22}")
    rows = []
    for r in (0.0, 0.5, 1.0, 2.0, 3.0, 3.5):
        lim = eta_auger / (1 - r / 4)
        amax = math.sqrt(lim / (2 * BETA_GAMMA))
        Ns = amax ** 2 / (4 * ETA1)
        rows.append((r, lim, amax, Ns))
        p(f"  {r:>16.1f} {lim:>14.4f} {amax:>11.2f} {Ns:>19.1f} {('YES' if 2*BETA_GAMMA*A_JAC**2 > lim else 'no'):>22}")
    p("  r = 1 means the electron's coefficient equals the photon's (same cell geometry; electrons on the grain not yet simulated [guess]).")
    p("  r >= 4: the threshold shifts cancel and the test loses all power; that needs an electron three times more sluggish than the photon.")
    p("  For r in 0-2 the bound is a < 0.5-0.6 lP, i.e. at most ~2-3 field species in Jacobson's G (the Standard Model has ~100).")

    p.section("U2. Photon-flux boost if the universe becomes transparent (toy)")
    p("  l_gamma(GR) from r145 (CMB only).  l_loss(E_p = 10 E_gamma) typed: " + ", ".join(f"{int(math.log10(x))}e{int(round(math.log10(x)))-int(math.log10(x))}" if False else f"{x:.0e}:{y:g}" for x, y in LOSS_TAB))
    Es = np.array([6e18, 1e19, 2e19, 4e19, 8e19])
    p(f"  {'E_gamma (eV)':>12} {'l_GR (Mpc)':>11} {'l_loss(10E) (Mpc)':>18} " + " ".join(f"{'B, a='+str(a)+' lP':>14}" for a in (0.3, 0.5, 1.0, A_JAC)))
    Bgrid = {}
    for E in Es:
        lgr = attenuation_length(E, 0.0, 0.0) / 3.0857e22
        row = []
        for a in (0.3, 0.5, 1.0, A_JAC):
            eta = -2 * BETA_GAMMA * a ** 2
            b = boost(E, eta)
            Bgrid[(E, a)] = b
            row.append(b)
        p(f"  {E:>12.1e} {lgr:>11.2f} {float(l_loss(10*E)):>18.0f} " + " ".join(f"{b:>14.1f}" for b in row))
    Bmax = {E: Bgrid[(E, A_JAC)] for E in Es}
    p("")
    p("  B is the factor by which cosmogenic photons are brighter than in Einstein's picture; it saturates once l_gamma >> l_loss.")
    p("  Consistency check with Auger: the reference scenario (13 % H, no protons above ~1e19.5) shows NO photon bound even for")
    p("  delta -> -infinity, i.e. B_max x f_GR < limit.  With f_GR ~ limit/10-30 ('1-1.5 orders below the sensitivity', arXiv:2210.12959)")
    p(f"  that needs B_max <~ 10-30.  Toy: B(1e19) = {Bmax[1e19]:.0f}, B(2e19) = {Bmax[2e19]:.0f}, B(4e19) = {Bmax[4e19]:.0f}: right order, at the high edge")
    p("  at 10 EeV (l_loss uncertain by 2x: with l_loss x0.5 the 10 EeV boost is ~%.0f)." % boost(1e19, -2 * BETA_GAMMA * A_JAC ** 2, 0.5))

    p.section("U3. The test is a threshold in photon flux, not in spacing: what decides it")
    p("  Transparency onset: the CMB stops absorbing photons of energy E once the pair threshold (3 |eta| E^3 / (16 E_P^2), r = 1) exceeds")
    p("  ~10 kT_CMB.  The smallest |eta| that makes the universe transparent at E:")
    p(f"  {'E (eV)':>10} {'|eta| for transparency':>24} {'spacing a (lP), beta=0.034':>28} {'substrate at 3.15 lP':>22} {'x above onset':>14}")
    eta_pred = 2 * BETA_GAMMA * A_JAC ** 2
    for E in (6e18, 1e19, 2e19, 4e19):
        eo = 16 * 10 * KT_CMB * E_P ** 2 / (3 * E ** 3) if False else 16 * (10 * KT_CMB) * E_P ** 2 / (3 * E ** 3)
        p(f"  {E:>10.0e} {eo:>24.2e} {math.sqrt(eo/(2*BETA_GAMMA)):>28.2f} {eta_pred:>22.2f} {eta_pred/eo:>14.0f}")
    p("  => at 10 EeV every grain larger than ~0.2 lP already makes the universe transparent; the substrate (3.15 lP) overshoots by a factor ~300.")
    p("  The CMB tail makes the switch-on sharp (E^3 threshold against an exponential), so the result does NOT depend on beta, on r (unless")
    p("  r -> 4) or on the exact spacing: the test is binary.  The only thing that matters is whether photons then exceed the limits.")
    p("")
    p("  Exclusion rule: f_GR(E) x B(E) > limit(E) / X, f_GR = Einstein's predicted photon fraction above E, X = improvement of the limit.")
    need = {E: LIM[E] / Bmax[E] for E in (1e19, 2e19, 4e19)}
    p("  Baseline photon fraction that Einstein must predict for the substrate to be excluded today (X = 1):")
    for E in (1e19, 2e19, 4e19):
        lo = LIM[E] / boost(E, -eta_pred, 0.5)
        hi = LIM[E] / boost(E, -eta_pred, 2.0)
        p(f"    E > {E:.0e} eV: limit {LIM[E]*100:.1f} %, boost {Bmax[E]:.0f}  ->  f_GR > {need[E]:.1e}  (l_loss x2 / x0.5: {hi:.1e} .. {lo:.1e})")
    p("  Most sensitive: >10 EeV, f_GR* = %.1e with a factor-2 band from the proton energy-loss length." % need[1e19])
    p("  Composition link: f_GR = f_p x phi_1, f_p = proton fraction above ~1e19.5 eV, phi_1 = photon fraction for a pure-proton population")
    p("  (Gelmini et al. 2007: 1e-4 to a few % above 10 EeV depending on source spectrum, E_max, radio background).")
    p("")
    p(f"  {'f_p':>6} {'phi_1':>8} {'f_GR':>9} " + " ".join(f"{'X='+str(X):>8}" for X in (1, 3, 10)))
    for fp in (0.05, 0.13, 0.31, 1.0):
        for ph in (1e-4, 1e-3, 1e-2):
            fg = fp * ph
            p(f"  {fp:>6.2f} {ph:>8.0e} {fg:>9.1e} " + " ".join(f"{('EXCLUDED' if fg * Bmax[1e19] > LIM[1e19] / X else 'allowed'):>8}" for X in (1, 3, 10)))
    p("  Reading: with an Auger-like proton fraction (13-31 %) and a mid-range phi_1 ~ 1e-3 the substrate sits right at today's limit; a 3x better")
    p("  limit (AugerPrime lifetime, if the background stays at zero) excludes it unless phi_1 < ~3e-4 or protons are below ~10 %.")
    p("  The decisive measurement is therefore the proton fraction at 1e19.5-1e20 eV, which AugerPrime's muon-resolving upgrade measures directly.")
    p("  Caveat: Auger's own scan reports its bound at delta = -1e-58 (eta = -0.015); my kinematic onset for >10 EeV is ~2e-3.  The scan grid")
    p("  is coarse (decades) and its photon spectra include cascades; I cannot tell which is the actual edge.  It does not change the verdict")
    p("  at the Jacobson spacing (a = 3.15 lP) where |eta| = %.2f is 45x above even Auger's number." % eta_pred)

    # ------------------------------- figures -------------------------------
    style(plt)
    fig, axs = plt.subplots(1, 3, figsize=(19, 5.6), layout="constrained")
    ax = axs[0]
    for a, col in ((A_JAC, S3),):
        Ev = np.array([6e18, 8e18, 1e19, 1.5e19, 2e19, 3e19, 4e19, 6e19, 8e19])
        Bv = np.array([boost(E, -2 * BETA_GAMMA * a ** 2) for E in Ev])
        Blo = np.array([boost(E, -2 * BETA_GAMMA * a ** 2, 2.0) for E in Ev])
        Bhi = np.array([boost(E, -2 * BETA_GAMMA * a ** 2, 0.5) for E in Ev])
        ax.fill_between(Ev, Blo, Bhi, color=col, alpha=0.15, lw=0)
        ax.loglog(Ev, Bv, color=col, label="any grain larger than ~0.3 lP (identical curves)")
    ax.axhline(1, color=MUTED, ls="--", lw=1)
    ax.axhspan(10, 30, color=INK_2, alpha=0.08, lw=0)
    ax.text(6.3e18, 12.5, "largest boost Auger's\nreference scenario tolerates", fontsize=8, color=INK_2)
    ax.set_xlabel("photon energy (eV)")
    ax.set_ylabel("photon flux, substrate / Einstein")
    ax.set_title("Photons would be many times brighter if space is grainy")
    ax.legend(loc="upper right", fontsize=8)
    ax = axs[1]
    pg = np.logspace(-4.5, -1.3, 200)
    fp = np.logspace(-2, 0, 200)
    PG, FP = np.meshgrid(pg, fp)
    for X, col, ls in ((1, S2, "-"), (3, S1, "--"), (10, S3, ":")):
        ax.contour(PG, FP, PG * FP * Bmax[1e19] / (LIM[1e19] / X), levels=[1.0], colors=[col], linestyles=[ls], linewidths=2)
        ax.plot([], [], color=col, ls=ls, lw=2, label=f"photon limit x{X}{' (today)' if X == 1 else ''}: excluded above/right of line")
    ax.axhspan(0.13, 0.31, color=INK_2, alpha=0.10, lw=0)
    ax.text(1.4e-4, 0.2, "Auger scenarios: 13-31 % protons", fontsize=8, color=INK_2, va="center")
    ax.axvspan(1e-4, 3e-2, color=MUTED, alpha=0.08, lw=0)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("photon fraction Einstein predicts for a pure-proton population (phi_1)")
    ax.set_ylabel("proton fraction above 10^19.5 eV")
    ax.set_title("What decides the test: composition, not the grain size")
    ax.legend(loc="lower left", fontsize=8)
    ax = axs[2]
    Ev = np.logspace(18.3, 19.8, 60)
    eo = 16 * (10 * KT_CMB) * E_P ** 2 / (3 * Ev ** 3)
    ax.loglog(Ev, eo, color=S1, label="smallest |eta| that makes the universe transparent")
    ax.axhline(2 * BETA_GAMMA * A_JAC ** 2, color=S3, lw=2, label="substrate at Jacobson's spacing (3.15 lP)")
    ax.axhline(eta_auger, color=S2, lw=1.5, label="Auger bound (if protons present)")
    ax.fill_between(Ev, 1e-6, eo, color=S1, alpha=0.10, lw=0)
    ax.text(2.2e18, 3e-6, "universe still opaque", fontsize=8, color=INK_2)
    ax.text(2.2e18, 3e-2, "transparent: photons reach us", fontsize=8, color=INK_2, va="bottom")
    ax.set_ylim(1e-6, 3)
    ax.set_xlabel("photon energy (eV)")
    ax.set_ylabel("|eta| (quadratic Lorentz-violation coefficient)")
    ax.set_title("The grain overshoots the transparency threshold by ~300x")
    ax.legend(loc="upper right", fontsize=8)
    save_fig(fig, NAME, "overview")
    p.save()


if __name__ == "__main__":
    main()
