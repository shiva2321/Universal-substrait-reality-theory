"""
r216 - Could the redshift come from the medium's motion?  Four ways a medium can shift light, tested against data.
(note: research/E210_cosmic_history_stirring_the_medium.md, part 2 of 3)

Question (Shivam, 2026-12-14): "...that could also be related to the redshifts of light because of the medium and its movements."

Four readings are tested.
  R1  Coherent stretching of the medium (= cosmic expansion, in medium words: a flow v = H r).  Identity checks + the time-dilation mechanism.
  R2  Random restless motion of the medium (Doppler shifts of zero mean).  Monte Carlo of a photon crossing random cells.
  R3  Tired light: photons lose energy to the medium by scattering or drag.  Momentum conservation fixes the image blur (computed).
  R4  Data: time dilation (literature + Pantheon+ light-curve shapes computed here), T(z) of the CMB (literature), the supernova Hubble
      diagram (Pantheon+, computed here), distance duality and Tolman surface brightness (literature).

Pantheon+ catalogue: github.com/PantheonPlusSH0ES/DataRelease (Scolnic+ 2022, Brout+ 2022), file Pantheon+SH0ES.dat, copied to data/ if missing.
Caveat that applies to every Pantheon+ number here: SALT2 standardisation and the bias corrections were built assuming standard (1+z) time
dilation and flat-LCDM-like simulations, so these are consistency checks, not independent proofs.  The independent time-dilation
measurements are the literature ones (Blondin+ 2008 spectra; Lewis & Brewer 2023 quasars).  Inputs typed by hand are marked [typed].
"""
import math
import os
import subprocess
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, c, save_fig, style  # noqa: E402

NAME = "r216_redshift_from_the_medium"
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
PANTHEON = os.path.join(DATA, "Pantheon+SH0ES.dat")
C0 = float(c)
EV = 1.602176634e-19
MPC = 3.0856776e22
YR = 3.15576e7
H0 = 67.36e3 / MPC
OM = 0.3153


def ensure_pantheon():
    if os.path.exists(PANTHEON):
        return
    os.makedirs(DATA, exist_ok=True)
    url = "https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/main/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/Pantheon%2BSH0ES.dat"
    subprocess.run(["curl", "-sS", "-m", "90", "-o", PANTHEON, url], check=True)


def E(z, om=OM):
    return math.sqrt(om * (1 + z) ** 3 + 1 - om)


# ----------------------------------------------------------------------------------------------------------------------
def r1_stretching(p):
    p.section("R1. COHERENT STRETCHING: the medium's own flow v = H r, and what it does to light")
    p("(a) Identity: in 'river' (Painleve-Gullstrand) form the flat expanding universe is  ds^2 = -c^2 dt^2 + (dr - H r dt)^2 + r^2 dOmega^2.")
    p("    The medium flows outward at v = H r.  A light pulse is shifted by the Doppler shift between each neighbouring pair of cells it passes, and the shifts add:")
    p("    ln(1+z) = integral of H dt along the ray.  Checked numerically against the scale factor a_emit / a_obs for flat LCDM (Omega_m = 0.3153):")
    p("      z       chain of Doppler steps     1/a - 1      difference")
    for z in (0.1, 0.5, 1.0, 2.0, 5.0, 1089.0):
        # photon passes from cell to cell; in a step it picks up the Doppler factor (1 + H dt).  Steps are uniform in x = ln(1+z): dt = dx / H(z)
        n = 400000
        xs = np.linspace(0, math.log(1 + z), n + 1)
        zs = np.exp(xs) - 1
        Hz = H0 * np.sqrt(OM * (1 + zs) ** 3 + 1 - OM)
        dt = np.diff(xs) / Hz[1:]
        fac = np.prod(1 + Hz[1:] * dt)
        p(f"    {z:7.1f}    {fac - 1:20.6f}   {z:10.6f}    {abs(fac - 1 - z) / z:.1e}")
    p("    So 'redshift from the medium's motion' is exactly right in this sense: cosmological redshift IS the sum of Doppler shifts of the medium's own coherent flow.  [identity]")

    p("")
    p("(b) Time dilation comes from the same flow.  Two pulses are sent a time dt_e apart from a source at z_e; the medium stretches while the second pulse is on its way,")
    p("    so the second pulse has further to go.  Comoving distance chi = c int dt / a is the same for both pulses -> dt_obs = dt_e (1+z).  Solved numerically:")
    # a(t) for flat LCDM: t(a)
    def t_of_a(a):
        return quad(lambda x: 1 / (x * H0 * math.sqrt(OM / x ** 3 + 1 - OM)), 0, a, limit=200)[0]
    def a_of_t(t):
        return brentq(lambda a: t_of_a(a) - t, 1e-6, 5.0)
    t0 = t_of_a(1.0)
    for z in (0.5, 1.0, 2.0):
        ae = 1 / (1 + z)
        te = t_of_a(ae)
        dte = 1e6 * YR                                       # 1 Myr between pulses (small compared with the Hubble time)
        chi = quad(lambda t: 1 / a_of_t(t), te, t0, limit=200)[0]   # int dt/a from emission 1 to today (time units)
        # second pulse: find arrival t2 such that int_{te+dte}^{t2} dt/a = chi
        f = lambda t2: quad(lambda t: 1 / a_of_t(t), te + dte, t2, limit=200)[0] - chi
        t2 = brentq(f, t0, t0 + 3 * dte * (1 + z))
        p(f"    z = {z}: pulses {dte/(1e6*YR):.0f} Myr apart in the source frame arrive {(t2 - t0) / dte:.4f} x apart  (1+z = {1+z})")
    p("    In a medium that does NOT stretch (static + energy loss) the pulses arrive exactly as far apart as they left: dilation 1.  [computed here, standard result]")
    p("    A random, zero-mean motion changes the path length by +-sigma_v/c x dt, i.e. by ~1e-3 of dt, in both directions: no net dilation.")


# ----------------------------------------------------------------------------------------------------------------------
def r2_random(p):
    p.section("R2. RANDOM RESTLESS MOTION: Doppler shifts of zero mean")
    rng = np.random.default_rng(215)
    sigma1 = 300e3 / math.sqrt(3) * 1.0                      # 1D rms of a 520 km/s 3D flow? use 3D 370 km/s -> 214 km/s per axis
    sigma1 = 370e3 / math.sqrt(3)
    p(f"Each cell moves at a random velocity (1D rms {sigma1/1e3:.0f} km/s, i.e. 370 km/s in 3D, the CMB-dipole speed).  A photon crosses N cells; in the most")
    p("favourable case (cells change completely while it crosses) each crossing shifts it by -(v_out - v_in)/c.  For a steady flow only the two ends count (N-independent).")
    p("      N cells    mean shift +- std. error      rms shift     fraction of photons BLUE-shifted")
    for N in (10, 1000, 100000):
        tr = 4000
        v = rng.normal(0, sigma1, size=(tr, N, 2))
        dz = -(v[:, :, 1] - v[:, :, 0]).sum(axis=1) / C0
        p(f"    {N:8d}    {dz.mean():+.1e} +- {dz.std()/math.sqrt(tr):.0e}         {dz.std():.2e}         {100*(dz < 0).mean():.0f}%")
    N5 = (0.1 / (math.sqrt(2) * sigma1 / C0)) ** 2
    p(f"To reach an rms shift of 0.1 the photon must cross {N5:.0f} fully independent cells; the MEAN stays zero and half of all sources are blue-shifted.")
    p("Observed: all distant sources are red-shifted (apart from the Local Group's neighbours, a few % at <20 Mpc), and the shift grows steadily with distance.")
    p("==> Random motion cannot make redshift.  It can only make scatter, and the scatter we see is ~1e-3 (peculiar velocities).  [computed]")


# ----------------------------------------------------------------------------------------------------------------------
def r3_blur(p):
    p.section("R3. TIRED LIGHT: energy lost to the medium by scattering must blur images (momentum conservation)")
    p("A photon of energy E hits a target of mass M at rest and loses a small fraction d = dE/E.  Small-angle kinematics (Compton):")
    p("    d = (E / 2 M c^2) theta^2   ->   theta^2 = 2 d (M c^2 / E).")
    p("Adding up the losses to reach 1+z (sum of d = ln(1+z)) while the deflections add in quadrature (random directions):")
    p("    theta_total^2 = 2 (M c^2 / E) ln(1+z)      independent of how many scatterings it takes.   [derived here]")
    p("")
    p("Largest scatterer mass that keeps a source sharper than the best images we have:")
    obs = [("HST/JWST point source 0.03 arcsec, z = 1, E = 1 eV", 0.03, 1.0, 1.0),
           ("VLBI 3C 279 at 230 GHz, EHT 20 microarcsec, z = 0.536", 20e-6, 0.536, 230e9 * 6.62607015e-34 / EV)]
    mcmax = []
    for name, arcsec, z, E_eV in obs:
        th = arcsec * math.pi / 180 / 3600
        mc2 = th ** 2 * E_eV / (2 * math.log(1 + z))
        mcmax.append((name, th, E_eV, mc2))
        p(f"  {name}:  theta = {th:.2e} rad  ->  M c^2 < {mc2:.1e} eV")
    p("Compare: electron 5.1e5 eV, proton 9.4e8 eV, lightest neutrino > 0.05 eV, a 0.1 micron-radius dust grain ~ 5e9 GeV, the Planck mass 1.2e28 eV.")
    p("Blur of z = 1 light scattered by real particles:")
    for nm, mc2 in (("electron", 0.511e6), ("proton", 938.3e6), ("0.1 micron-radius dust grain", 4.7e18), ("Planck-mass cell", 1.22e28)):
        th2 = 2 * mc2 / 1.0 * math.log(2)
        p(f"    {nm:22s} theta_total = sqrt({th2:.1e}) = {math.sqrt(th2):.1e} rad   (> 1 means the picture is scrambled, no image at all)")
    p("==> Tired light by scattering off anything with mass is excluded by orders of magnitude; the medium's 'quanta' would have to be lighter than ~1e-14 eV (optical) or ~1e-23 eV (EHT).")
    p("    The only energy loss with no blur is a uniform, direction-free change of the medium in time: it conserves the photon's wave-number and changes its frequency.  That is R1.")
    p("    [Not covered: a hypothetical massless, collinear energy sink.  In a Lorentz-invariant setting it cannot take energy without also splitting the photon's spectrum.]")
    return mcmax


# ----------------------------------------------------------------------------------------------------------------------
def r4_data(p):
    p.section("R4. DATA")
    ensure_pantheon()
    df = pd.read_csv(PANTHEON, sep=r"\s+")
    p(f"Pantheon+ read: {len(df)} rows, {df['CID'].nunique()} distinct supernovae (some SNe appear in more than one survey; rows are treated as independent here).")

    # ---------------------------------------------------------------- (a) time dilation, literature
    p("")
    p("(a) TIME DILATION of supernova and quasar light curves.  Observed width ~ (1+z)^b: expansion b = 1, tired light / no stretching b = 0.")
    meas = [("SN Ia spectra (13 SNe, 0.28<z<0.62), Blondin+ 2008", 0.97, 0.10), ("quasar light curves (190 quasars), Lewis & Brewer 2023", 1.28, 0.29)]
    w = np.array([1 / s ** 2 for _, _, s in meas])
    bv = np.array([b for _, b, _ in meas])
    bm = (w * bv).sum() / w.sum()
    sb = w.sum() ** -0.5
    for nm, b, s in meas:
        p(f"    {nm}:  b = {b:.2f} +- {s:.2f} [typed]   b=0 excluded at {b/s:.1f} sigma;  b=1 at {abs(b-1)/s:.1f} sigma")
    p(f"    weighted mean b = {bm:.2f} +- {sb:.2f}  ->  b = 0 excluded at {bm/sb:.1f} sigma, b = 1 consistent ({abs(bm-1)/sb:.1f} sigma)")

    # ---------------------------------------------------------------- (a2) Pantheon+ shapes
    d = df[(df["zHD"] > 0.023) & (df["IS_CALIBRATOR"] == 0)].copy()
    def stretch(x1):
        return 0.98 + 0.091 * x1 + 0.003 * x1 ** 2 - 0.00075 * x1 ** 3     # [typed] Guy+2007 SALT stretch vs x1, indicative
    d["lns"] = np.log(stretch(d["x1"]))
    d["lz"] = np.log(1 + d["zHD"])
    edges = [0.023, 0.05, 0.1, 0.2, 0.4, 0.7, 1.0, 2.4]
    p("")
    p("    Light-curve shapes in Pantheon+ (SALT2 fits assume b = 1).  If b were really 0 the fit would find every curve too NARROW by 1/(1+z).")
    p(f"      z-bin           N     mean x1 +- err    mean stretch   stretch expected if b=0 (allowed range {stretch(-3.0):.2f}-{stretch(3.0):.2f})")
    lz_b, lns_b, err_b = [], [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        s = d[(d.zHD >= lo) & (d.zHD < hi)]
        if len(s) < 3:
            continue
        zc = np.exp(s.lz.mean()) - 1
        s_need = 0.98 / (1 + zc)                       # stretch the fit would return if b = 0 (low-z mean stretch ~0.98)
        lo_s, hi_s = stretch(-3.0), stretch(3.0)
        verdict = "inside the allowed range" if lo_s <= s_need <= hi_s else "OUTSIDE the allowed range (x1 in -3..3)"
        p(f"      {lo:5.3f}-{hi:5.3f}   {len(s):5d}   {s.x1.mean():+.2f} +- {s.x1.std()/math.sqrt(len(s)):.2f}      {np.exp(s.lns).mean():.3f}         stretch {s_need:.2f}: {verdict}")
        lz_b.append(s.lz.mean())
        lns_b.append(s.lns.mean())
        err_b.append(s.lns.std() / math.sqrt(len(s)))
    lz_b, lns_b, err_b = map(np.array, (lz_b, lns_b, err_b))
    Wt = 1 / err_b ** 2
    A = np.vstack([np.ones_like(lz_b), lz_b]).T
    cov = np.linalg.inv(A.T @ (A * Wt[:, None]))
    beta = cov @ (A.T @ (Wt * lns_b))
    slope, dslope = beta[1], math.sqrt(cov[1, 1])
    p(f"    d <ln stretch> / d ln(1+z) = {slope:+.3f} +- {dslope:.3f}.  If SALT2's assumed dilation were wrong this slope would be b - 1 (b=0 would give -1.0).")
    p(f"    => in this sample b = {1+slope:.3f} +- {dslope:.3f} (statistical only), IF supernovae do not themselves change shape with redshift; known evolution of the stretch")
    p("       distribution (Nicolas+ 2021: younger progenitors at higher z) is of the same size as this slope, so read it as |b-1| <~ 0.1-0.2.  [computed here, indirect]")

    # ---------------------------------------------------------------- (b) Hubble diagram
    z = d["zHD"].values
    m = d["m_b_corr"].values
    e = d["m_b_corr_err_DIAG"].values
    e = np.sqrt(e ** 2 + 0.0 ** 2)
    def dl_lcdm(zz, om):
        return (1 + zz) * np.array([quad(lambda x: 1 / E(x, om), 0, zi)[0] for zi in zz])
    def chi_fixed(mu_shape):
        M = np.sum((m - mu_shape) / e ** 2) / np.sum(1 / e ** 2)
        return np.sum(((m - mu_shape - M) / e) ** 2), M
    # LCDM, Omega_m grid
    zg = np.linspace(0, 2.4, 241)
    best = None
    for om in np.linspace(0.05, 0.7, 66):
        dlg = (1 + zg) * np.concatenate([[0], np.cumsum(0.5 * (1 / np.array([E(x, om) for x in zg[1:]]) + 1 / np.array([E(x, om) for x in zg[:-1]])) * np.diff(zg))])
        dl = np.interp(z, zg, dlg)
        ch, M = chi_fixed(5 * np.log10(dl))
        if best is None or ch < best[0]:
            best = (ch, om, M, dl)
    ch_l, om_l, _, dl_l = best
    n = len(z)
    p("")
    p(f"(b) SUPERNOVA HUBBLE DIAGRAM (Pantheon+, {n} SNe with z>0.023, diagonal errors only, one free brightness offset per model).")
    p(f"    flat LCDM, best Omega_m = {om_l:.2f}:      chi2 = {ch_l:.1f}  (chi2/dof = {ch_l/(n-2):.2f}: the catalogue's errors are generous, so the Delta chi2 below are if anything too small)")
    res = {}
    def model_chi(shape_fn):
        return chi_fixed(5 * np.log10(shape_fn(z)))
    ch_m, _ = model_chi(lambda x: (1 + x) * np.log(1 + x))
    ch_t1, _ = model_chi(lambda x: np.log(1 + x) * (1 + x) ** 0.5)
    r = minimize_scalar(lambda k: model_chi(lambda x: np.log(1 + x) * (1 + x) ** (k / 2))[0], bounds=(0, 5), method="bounded")
    kb, ch_tk = r.x, r.fun
    p(f"    Milne (empty, coasting) D_L = (1+z) ln(1+z):        chi2 = {ch_m:.1f}   Delta chi2 = {ch_m-ch_l:+.1f}")
    p(f"    static tired light, flux ~ (1+z)^-1 (energy loss only; D_L = ln(1+z) (1+z)^(1/2)):  chi2 = {ch_t1:.1f}   Delta chi2 = {ch_t1-ch_l:+.1f}")
    p(f"    static, flux ~ (1+z)^-k with k free: best k = {kb:.2f}, chi2 = {ch_tk:.1f}  (Delta chi2 = {ch_tk-ch_l:+.1f}).  Tired light supplies k = 1; expansion supplies k = 2 (energy + rate).")
    p("    So the Hubble diagram by itself is matched only if the dimming has the extra factors expansion supplies; one fitted number (k) can mimic LCDM's shape, which is why the")
    p("    tests that matter are the ones above and below (time dilation, T(z), blur), not the Hubble diagram alone.  [computed here; Pantheon+ caveat applies]")

    # binned residuals for the figure
    zb = [0.023, 0.05, 0.1, 0.2, 0.4, 0.7, 1.0, 2.4]
    M_l = np.sum((m - 5 * np.log10(dl_l)) / e ** 2) / np.sum(1 / e ** 2)
    out = []
    for lo, hi in zip(zb[:-1], zb[1:]):
        s = (z >= lo) & (z < hi)
        w_ = 1 / e[s] ** 2
        resid = (m[s] - 5 * np.log10(dl_l[s]) - M_l)
        out.append((z[s].mean(), (w_ * resid).sum() / w_.sum(), w_.sum() ** -0.5))
    out = np.array(out)

    def shape_resid(fn):
        ch, M = chi_fixed(5 * np.log10(fn(z)))
        return M, ch

    zc = np.linspace(0.023, 2.3, 200)
    curves = {}
    for nm, fn in (("static tired light, flux (1+z)^-1", lambda x: np.log(1 + x) * (1 + x) ** 0.5), ("Milne (empty)", lambda x: (1 + x) * np.log(1 + x))):
        M, _ = shape_resid(fn)
        dlg = (1 + zc) * np.array([quad(lambda x: 1 / E(x, om_l), 0, zi)[0] for zi in zc])
        curves[nm] = 5 * np.log10(fn(zc)) + M - (5 * np.log10(dlg) + M_l)

    # ---------------------------------------------------------------- (c) T(z), duality, Tolman
    p("")
    p("(c) CMB TEMPERATURE AT HIGH REDSHIFT, T(z) = T0 (1+z)^(1-beta).  Expansion: beta = 0.  A static medium that keeps the radiation at a fixed temperature: beta = 1.")
    p("    Avgoustidis, Genova-Santos, Luzzi & Martins 2016 [typed, arXiv:1511.04335]: all data beta = 0.0076 +- 0.0080;  direct data only (SZ clusters to z~1, quasar-absorber")
    p("    molecules to z = 3.0) beta = 0.005 +- 0.022.")
    p(f"    beta = 1 is excluded at {(1-0.0076)/0.0080:.0f} sigma (all data), {(1-0.005)/0.022:.0f} sigma (direct only).  At z = 2.34 the CMB is measured as hotter by a factor 3.3, not 1.")
    p("")
    p("(d) DISTANCE DUALITY D_L = (1+z)^2 D_A and TOLMAN surface brightness ~ (1+z)^-n.")
    p("    Expansion: duality exact, n = 4.  Static tired light (flux (1+z)^-1): D_L/(D_A (1+z)^2) = (1+z)^-1.5 = 0.35 at z=1; n = 1.")
    p("    Duality: BAO (SDSS, DESI) + Pantheon+/DES-SN5YR show no violation (arXiv:2507.13811; with one SN-brightness prior a 2 sigma deviation) [literature, not redone].")
    p("    Tolman: Lerner+ 2014 (UV surface brightness, arXiv:1405.0275) find surface brightness constant with z and call it consistent with a static universe; the expanding picture")
    p("    explains it with galaxies that were smaller and brighter early on.  Galaxy evolution makes this the one test that is NOT decisive either way.  [literature, contested]")
    return out, curves, zc, dict(bm=bm, sb=sb, slope=slope, dslope=dslope, kb=kb, dchi_t1=ch_t1 - ch_l, dchi_m=ch_m - ch_l, dchi_tk=ch_tk - ch_l)


# ----------------------------------------------------------------------------------------------------------------------
def make_figure(res, mcmax, hub):
    out, curves, zc, dd = hub
    style(plt)
    fig, ax = plt.subplots(2, 2, figsize=(12.5, 9.2))
    # A: time dilation
    a = ax[0, 0]
    labels = ["SN Ia spectra\nBlondin+ 2008", "quasars\nLewis & Brewer 2023", "weighted\nmean"]
    vals = [0.97, 1.28, dd["bm"]]
    errs = [0.10, 0.29, dd["sb"]]
    a.axhline(1, color=S1, lw=2)
    a.axhline(0, color=S2, lw=2)
    a.text(1.5, 1.13, "expansion: b = 1", color=S1, ha="center", fontsize=9)
    a.text(-0.45, 0.04, "tired light / random jiggling: b = 0", color=S2, ha="left", fontsize=9)
    a.errorbar(range(3), vals, yerr=errs, fmt="o", color=INK_2, capsize=5, ms=8)
    a.set_xticks(range(3))
    a.set_xticklabels(labels, fontsize=8.5)
    a.set_xlim(-0.5, 2.5)
    a.set_ylim(-0.3, 1.8)
    a.set_ylabel("time-dilation exponent b  (observed width ~ (1+z)^b)")
    a.set_title("A. Do distant explosions run slow?")
    # B: blur
    b = ax[0, 1]
    E_ = np.logspace(-4, 1, 100)
    for (nm, th, Ee, mc2), col, lab in zip(mcmax, (S1, S3), ("sharpest images: HST/JWST 0.03 arcsec", "VLBI 20 microarcsec (EHT)")):
        mcm = th ** 2 * E_ / (2 * math.log(2))
        b.plot(E_, mcm, color=col, label=lab)
    b.set_xscale("log")
    b.set_yscale("log")
    b.axhline(0.05, color=MUTED, ls="--", lw=1.2)
    b.text(1.2e-4, 0.07, "lightest neutrino > 0.05 eV", color=INK_2, fontsize=8.5)
    b.axhline(0.511e6, color=MUTED, ls="--", lw=1.2)
    b.text(1.2e-4, 0.8e6, "electron", color=INK_2, fontsize=8.5)
    b.set_xlabel("photon energy (eV)")
    b.set_ylabel("largest allowed mass of a scatterer (eV)")
    b.set_ylim(1e-30, 1e9)
    b.legend(loc="lower right", fontsize=8.5)
    b.set_title("B. Tired light by scattering: scatterer must be this light")
    # C: Hubble diagram residuals
    c_ = ax[1, 0]
    c_.errorbar(out[:, 0], out[:, 1], yerr=out[:, 2], fmt="o", color=S1, capsize=3, ms=5, label="Pantheon+ binned, vs best LCDM")
    cols = (S2, S3)
    for (nm, cv), col in zip(curves.items(), cols):
        c_.plot(zc, cv, color=col, label=nm)
    c_.axhline(0, color=MUTED, ls="--", lw=1.2)
    c_.set_xscale("log")
    c_.set_ylim(-1.0, 1.0)
    c_.set_xlabel("redshift z")
    c_.set_ylabel("brightness relative to best flat LCDM (mag)")
    c_.legend(loc="lower left", fontsize=8.5)
    c_.set_title("C. Supernova Hubble diagram (diagonal errors)")
    # D: T(z)
    d_ = ax[1, 1]
    zz = np.linspace(0, 3.2, 100)
    d_.plot(zz, 2.7255 * (1 + zz), color=S1, label="expansion, beta = 0")
    d_.plot(zz, 2.7255 * np.ones_like(zz), color=S2, label="medium kept at 2.7255 K, beta = 1")
    d_.fill_between(zz, 2.7255 * (1 + zz) ** (1 - 0.0076 - 0.0080), 2.7255 * (1 + zz) ** (1 - 0.0076 + 0.0080), color=S3, alpha=0.35, label="measured, beta = 0.008 +- 0.008 (1 sigma)")
    d_.set_xlabel("redshift z")
    d_.set_ylabel("CMB temperature then (K)")
    d_.legend(loc="upper left", fontsize=8.5)
    d_.set_title("D. The CMB was hotter in the past")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    plt.close(fig)


def main():
    p = Report(NAME)
    p("r216 - could the redshift of light come from the medium's motion?  Inputs typed by hand are marked [typed].")
    r1_stretching(p)
    r2_random(p)
    mcmax = r3_blur(p)
    hub = r4_data(p)
    p.section("SUMMARY")
    p("Coherent stretching of the medium: reproduces redshift, time dilation (1+z), T(z) = T0 (1+z), duality, no blur.  It IS cosmic expansion.")
    p("Random jiggling: zero-mean Doppler, half the sources blue-shifted, scatter ~1e-3.  Cannot make redshift.")
    p("Tired light (energy lost to the medium): blur excluded by 1e-14 eV (optical) / 1e-23 eV (EHT) on the scatterer's mass; also b=0 (excluded ~10 sigma) and T(z) flat (excluded >40 sigma).")
    make_figure(None, mcmax, hub)
    p.save()


if __name__ == "__main__":
    main()
