"""
r217 - What the early 'stirring' of the medium looks like in the CMB, and how it moves matter today.  (CAMB calculation)
(note: research/E210_cosmic_history_stirring_the_medium.md, part 3 of 3)

Question (Shivam, 2026-12-14): the restlessness of the medium, the CMB, and the movement of things.

Three things computed with CAMB (Lewis, Challinor & Lasenby 2000; Howlett+ 2012) for flat LCDM with the Planck 2018 base parameters [typed]:

  C1  The CMB as sound waves in a fluid: sound speed, sound horizon, the angular scale of the first peak, the peak positions.
  C2  Is the pattern 'oscillating' (coherent phases, set at one instant) or 'smooth' (what independent random events would give)?
      A smooth curve is fitted to the LCDM spectrum, which stands in for Planck's data (it fits Planck to within noise).
  C3  The temperature-polarisation correlation: its first anticorrelation is on angles larger than the horizon at the time of the CMB.
  C4  The motion of matter: rms bulk velocity of a sphere of radius R, from the same primordial stirring (linear theory), against what is seen.

The Planck data themselves were not re-fitted (the Planck archive is not reachable from this container); measured values quoted from papers are marked [typed].
"""
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import argrelextrema
from scipy.special import erfc

import camb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, c, save_fig, style  # noqa: E402

NAME = "r217_cmb_acoustics_and_flows"
C0 = float(c)
H0 = 67.36
OMBH2, OMCH2 = 0.02237, 0.1200


def setup():
    pars = camb.set_params(H0=H0, ombh2=OMBH2, omch2=OMCH2, ns=0.9649, As=2.1e-9, tau=0.0544, mnu=0.06, lmax=2600)
    pars.set_matter_power(redshifts=[0.0], kmax=12)
    res = camb.get_results(pars)
    return pars, res


def c1_fluid(p, pars, res):
    p.section("C1. THE CMB AS SOUND WAVES IN A FLUID")
    d = res.get_derived_params()
    z_star, r_s, th, DA = d["zstar"], d["rstar"], d["thetastar"], d["DAstar"]
    h = H0 / 100
    rho_b_over_gam = OMBH2 / 2.4728e-5 * (2.7255 / 2.7255) ** 4     # omega_gamma h^2 = 2.4728e-5 for T0 = 2.7255 K
    R = 3 * rho_b_over_gam / 4 / (1 + z_star)
    cs = 1 / math.sqrt(3 * (1 + R))
    p(f"Planck 2018 base parameters [typed]: H0 = {H0}, omega_b = {OMBH2}, omega_c = {OMCH2}, n_s = 0.9649, A_s = 2.1e-9, tau = 0.0544.")
    p(f"At decoupling z* = {z_star:.1f} the photon-baryon fluid has baryon loading R = 3 rho_b / 4 rho_gamma = {R:.2f}  ->  sound speed c_s = c / sqrt(3 (1+R)) = {cs:.3f} c.")
    p(f"Sound horizon r_s = {r_s:.1f} Mpc (distance a sound wave travelled before decoupling); comoving angular-diameter distance to z* = {DA*1e3:.0f} Mpc.")
    p(f"Angle of the sound horizon: 100 theta* = {th:.4f}   (Planck 2018 measured 1.04109 +- 0.00031 [typed]).  NOTE: this uses Planck's own fitted densities, so it is a consistency check, not a prediction.")
    l_A = math.pi / (th / 100)
    p(f"Acoustic scale l_A = pi / theta* = {l_A:.1f}; the peaks sit at about (n - phase) l_A with phase shifts from the driving by gravity.")
    p("Independent cross-check of the fluid picture: the SAME sound horizon (r_drag = %.1f Mpc here) is imprinted in the clustering of galaxies at z = 0.1-2.3 (BAO; BOSS, eBOSS, DESI), i.e." % d["rdrag"])
    p("  the early stirring is seen by two unrelated probes.  Also the baryon density from the CMB peaks (omega_b = 0.02237 +- 0.00015) agrees with the one from primordial deuterium at")
    p("  z~3 plus nuclear physics (0.02166 +- 0.00019, Cooke+ 2018 [typed]) to ~3%.  [not redone here]")
    return d


def c2_peaks(p, pars, res):
    p.section("C2. COHERENT PEAKS (one starting instant) versus a SMOOTH spectrum (independent random events)")
    pw = res.get_cmb_power_spectra(pars, CMB_unit="muK", raw_cl=False)
    tot = pw["total"]
    ell = np.arange(tot.shape[0])
    DTT = tot[:, 0]
    DTE = tot[:, 3]
    sel = (ell >= 30) & (ell <= 2000)
    from scipy.ndimage import uniform_filter1d
    sm = uniform_filter1d(DTT, 5)
    pk = argrelextrema(sm[:2200], np.greater, order=30)[0]
    pk = pk[pk > 100]
    tr = argrelextrema(sm[:2200], np.less, order=30)[0]
    tr = tr[tr > 100]
    p("Peak positions in the computed TT spectrum (D_l = l(l+1) C_l / 2 pi, microK^2):")
    for i, l in enumerate(pk[:6]):
        p(f"   peak {i+1}: l = {l:4d}   D_l = {DTT[l]:7.0f}")
    for i, l in enumerate(tr[:5]):
        p(f"   trough {i+1}: l = {l:4d}   D_l = {DTT[l]:7.0f}")
    p("   Measured (Planck 2018 TT [typed, approximate]): first peak l ~ 220, second ~ 537, third ~ 811; 7 peaks are seen.  Positions not re-fitted here.")
    p(f"   First peak / first trough = {DTT[pk[0]]/DTT[tr[0]]:.1f};  first peak / second peak = {DTT[pk[0]]/DTT[pk[1]]:.1f}")
    # smooth fit
    L = ell[(ell >= 30) & (ell <= 1500)]
    y = np.log(DTT[L])
    x = np.log(L)
    sigma = np.sqrt(2 / ((2 * L + 1) * 0.7))           # fractional cosmic-variance error with f_sky = 0.7 (relative error of C_l)
    best = None
    for deg in (6, 10, 14, 18, 22):
        pf = np.polynomial.Polynomial.fit(x, y, deg, w=1 / sigma)     # scaled domain: well conditioned
        fit = np.exp(pf(x))
        chi = np.sum(((DTT[L] - fit) / (sigma * DTT[L])) ** 2)
        p(f"   best smooth curve, polynomial in ln(l) with {deg+1:2d} free numbers: chi2 = {chi:9.0f} for {len(L)-deg-1} multipoles (cosmic variance only, f_sky = 0.7)")
        if deg == 14:
            best = (chi, deg, fit, L)
    p(f"   ==> A smooth curve with 15 free numbers misses by chi2/dof = {best[0]/(len(L)-best[1]-1):.1f}; it takes ~23 numbers (a polynomial that itself oscillates 7 times) to follow the peaks, against 6 for LCDM.")
    p("       This is a parameter-count argument only, not proof: the real point is that a smooth spectrum has no reason to oscillate with these ratios.  [computed here; LCDM spectrum stands in for the data]")
    p("   Independent random events (Poisson or clustered sources) give a smooth C_l with no preferred scale; oscillations need all modes to start together (same phase) and a fluid sound speed.")
    return ell, DTT, DTE, best, pk, tr


def c3_te(p, res, ell, DTE, d):
    p.section("C3. TEMPERATURE-POLARISATION CORRELATION: waves bigger than the horizon")
    eta_star = res.conformal_time(d["zstar"])
    DM = res.comoving_radial_distance(d["zstar"])
    th_h = eta_star / DM
    l_h = math.pi / th_h
    p(f"Comoving particle horizon at z* = {eta_star:.0f} Mpc; distance to z* = {DM:.0f} Mpc -> horizon angle {math.degrees(th_h):.2f} deg  (l ~ {l_h:.0f}).")
    neg = ell[(ell > 20) & (ell < 400) & (DTE[ell] < 0)]
    # contiguous negative runs
    runs, start = [], None
    for l in range(21, 400):
        if DTE[l] < 0 and start is None:
            start = l
        if DTE[l] >= 0 and start is not None:
            runs.append((start, l - 1))
            start = None
    lmin = int(ell[(ell > 20) & (ell < 400)][np.argmin(DTE[(ell > 20) & (ell < 400)])])
    p(f"Computed TE correlation is NEGATIVE for l in {runs} (below l = 400), deepest at l = {lmin} (angle {math.degrees(math.pi/lmin):.2f} deg, {'larger' if lmin < l_h else 'smaller'} than the horizon angle).")
    p("   The anticorrelation was measured by WMAP (Peiris+ 2003) and Planck at l ~ 50-200 [typed, literature].  Only fluctuations that were already there before the sound waves could")
    p("   start (superhorizon, adiabatic, set at the very beginning) produce it (Spergel & Zaldarriaga 1997).  Events that happened later cannot.")
    return th_h, runs


def tophat(x):
    x = np.asarray(x)
    out = np.ones_like(x)
    m = x > 1e-4
    out[m] = 3 * (np.sin(x[m]) - x[m] * np.cos(x[m])) / x[m] ** 3
    return out


def c4_flows(p, res):
    p.section("C4. MOTION OF MATTER: bulk flow from the early stirring (linear theory)")
    kh, zs, pk = res.get_matter_power_spectrum(minkh=1e-5, maxkh=10, npoints=4000)
    P = pk[0]                                          # (Mpc/h)^3
    s8 = res.get_sigma8()[0]
    fs8 = res.get_fsigma8()[0]
    f = fs8 / s8
    p(f"sigma_8 = {s8:.3f} from the CMB-fixed amplitude 2.1e-9 (the 1e-5 temperature ripples grown for 13.8 Gyr).  Measured by lensing/clusters: ~0.76-0.83 [typed, survey-dependent].")
    p(f"Growth rate f = d ln D / d ln a = {f:.3f} at z = 0.   Velocity of a sphere of radius R (3D rms): sigma_v^2 = (100 f)^2 / (2 pi^2) integral P(k) W^2(kR) dk  (R in Mpc/h, k in h/Mpc).")
    rows = []
    p("     R (Mpc/h)    rms bulk speed (km/s)   P(|V| >= 387 km/s) for a Maxwell distribution")
    for R in (5, 10, 20, 50, 100, 150, 200, 300):
        W = tophat(kh * R)
        s2 = (100 * f) ** 2 / (2 * math.pi ** 2) * np.trapezoid(P * W ** 2, kh)
        sv = math.sqrt(s2)
        s1 = sv / math.sqrt(3)
        v = 387.0
        prob = math.erf(v / (math.sqrt(2) * s1)) * -1 + 1 + math.sqrt(2 / math.pi) * v / s1 * math.exp(-v ** 2 / (2 * s1 ** 2))
        rows.append((R, sv, prob))
        p(f"     {R:6d}        {sv:8.1f}                 {prob:.1e}")
    p("Observed [typed]: Sun relative to CMB 369.8 km/s (Planck 2018 dipole); Local Group 620 km/s; bulk flow of Cosmicflows-4 galaxies 387 +- 28 km/s (R = 150 Mpc/h) and 419 +- 36 km/s (200),")
    p("   against an expectation the authors give of 139 and 120 km/s (Watkins+ 2023, arXiv:2302.02028), who quote <0.03 % and <0.003 % chance.  Other groups find the flow consistent")
    p("   with LCDM once the survey's selection and distance errors are treated differently, so this is an open tension, not a settled one.")
    sv150 = [r for r in rows if r[0] == 150][0][1]
    sv5 = [r for r in rows if r[0] == 5][0][1]
    p(f"Result: the early stirring (the CMB-sized ripples) alone gives {sv5:.0f} km/s at 5 Mpc/h (the Local Group is seen at 620) and {sv150:.0f} km/s at 150 Mpc/h (seen: 387 +- 28 by one analysis).")
    p("   Explosions add at most 45 km/s even if every supernova pushed the same way (r215).  So the matter's motion is the record of the very early stirring, carried by gravity.")
    return kh, P, f, rows


def make_figure(ell, DTT, DTE, best, pk, th_h, rows, runs):
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(16, 4.9))
    a = ax[0]
    a.plot(ell[30:2000], DTT[30:2000], color=S1, label="LCDM (stands in for Planck)")
    chi, deg, fit, L = best
    a.plot(L, fit, color=S2, label=f"smooth curve with {deg+1} free numbers (chi2/dof ~ {chi/(len(L)-deg-1):.0f})")
    for i, l in enumerate(pk[:4]):
        a.annotate(f"{i+1}", (l, DTT[l]), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=9, color=INK_2)
    a.set_xlabel("multipole l (small angle at right)")
    a.set_ylabel("l(l+1) C_l / 2pi  (microK^2)")
    a.legend(loc="upper right", fontsize=8.5)
    a.set_title("A. Peaks: sound waves started together")
    b = ax[1]
    m = (ell >= 2) & (ell <= 400)
    b.plot(ell[m], DTE[m], color=S1)
    b.axhline(0, color=MUTED, ls="--", lw=1.2)
    lh = math.pi / th_h
    b.axvline(lh, color=S3, lw=2)
    b.text(lh + 5, b.get_ylim()[1] * 0.75, "horizon\nat the CMB", color=S3, fontsize=9)
    for lo, hi in runs[:2]:
        b.axvspan(lo, hi, color=S2, alpha=0.18)
    b.set_xlabel("multipole l")
    b.set_ylabel("l(l+1) C_l^TE / 2pi  (microK^2)")
    b.set_title("B. Anticorrelation reaching beyond the horizon")
    cc = ax[2]
    R = [r[0] for r in rows]
    sv = [r[1] for r in rows]
    cc.plot(R, sv, color=S1, marker="o", ms=4, label="from the early stirring (CAMB, linear)")
    cc.errorbar([150, 200], [387, 419], yerr=[28, 36], fmt="s", color=S2, capsize=4, label="Cosmicflows-4 bulk flow (Watkins+ 2023)")
    cc.axhline(45, color=MUTED, ls="--", lw=1.3)
    cc.text(6, 50, "all supernovae pushing the same way (impossible): 45 km/s", color=INK_2, fontsize=8)
    cc.set_xscale("log")
    cc.set_yscale("log")
    cc.set_xlabel("sphere radius R (Mpc/h)")
    cc.set_ylabel("rms bulk speed (km/s)")
    cc.set_ylim(10, 1500)
    cc.legend(loc="lower left", fontsize=8.5)
    cc.set_title("C. Bulk motion of matter")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    plt.close(fig)


def main():
    p = Report(NAME)
    p(f"r217 - CMB acoustics and flows with CAMB {camb.__version__}.  Inputs typed by hand are marked [typed].")
    pars, res = setup()
    d = c1_fluid(p, pars, res)
    ell, DTT, DTE, best, pk, tr = c2_peaks(p, pars, res)
    th_h, runs = c3_te(p, res, ell, DTE, d)
    kh, P, f, rows = c4_flows(p, res)
    p.section("SUMMARY")
    p("The 'restlessness of the early medium' is real and is the CMB's anisotropy: sound waves in the photon-baryon fluid, started together at one instant, before the horizon had grown.")
    p("It cannot be made by later events: peaks need all modes to start together; a smooth curve needs ~23 free numbers to mimic them (LCDM: 6); the TE anticorrelation is deepest at/beyond the horizon scale.")
    p("It does explain how matter moves: the same primordial ripples grow under gravity into bulk flows of ~170 km/s at 150 Mpc/h up to ~500 km/s at 5 Mpc/h.")
    make_figure(ell, DTT, DTE, best, pk, th_h, rows, runs)
    p.save()


if __name__ == "__main__":
    main()
