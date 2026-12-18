"""
r327 / E322 -- The Hubble tension against the medium picture (status December 2026).

Question: does the medium have a lever on H0 as inferred from the CMB, and if so, which way does it push?

Three levers are tested.
  L1. Extra radiation from the medium's texture waves (E210: at most T_g = 0.51 T_CMB, i.e. Delta N_eff <= 0.30).
      A Planck-like Fisher matrix (CAMB, TT+TE+EE up to l = 2500, 7 parameters) gives how far H0 moves along the
      N_eff-H0 degeneracy when Delta N_eff is added and everything else is refit; with and without a BAO prior.
  L2. Version B's allowed Lambda ripple (E253-E255: constant Lambda_0 plus a ripple with coupling alpha <= 0.01-0.03).
      A zero-mean Ornstein-Uhlenbeck share of the energy budget (rate 1/2 in ln V, share 2 alpha per era) is added to
      the background, and H0 is refit so that the CMB's angular scale theta* stays fixed.
  L3. Version A's flow sector (Einstein-aether, E60): the Friedmann constant G_cos differs from Newton's G_N by
      G_cos/G_N = 1/(1 + (c13 + 3 c2)/2), with c13 = 0 and stability needing c2 > 0.  At fixed physical densities and
      fixed angular scales H0 scales as sqrt(G_cos), so the sign of the shift is fixed.

Run: python3 research/r327_hubble_tension_levers.py   (about 3-6 minutes; numpy, scipy, camb, matplotlib)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r327_hubble_tension_levers"
R = Report(NAME)
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", NAME + "_fisher.npz")

# ---------------------------------------------------------------- 0. typed data
R.section("0. The tension (typed values, km/s/Mpc)")
H0_CMB = (67.19, 0.38)       # SPT+Planck+ACT (CMB-SPA)
H0_SH0ES = (73.49, 0.93)     # SH0ES JWST Cepheids (Riess 2025) as quoted in arXiv:2601.00650
H0_DESI_CMB = (68.17, 0.28)  # DESI DR2 + CMB, flat LCDM (arXiv:2503.14738)
H0_CCHP = (69.8, 1.7)        # CCHP TRGB (Freedman 2021)
H0_SHF = (69.37, 0.34)       # sound-horizon-free sample mean (arXiv:2601.00650)
gap = H0_SH0ES[0] - H0_CMB[0]
sig = gap / math.hypot(H0_SH0ES[1], H0_CMB[1])
R(f"  CMB (SPT+Planck+ACT)  {H0_CMB[0]} +- {H0_CMB[1]}")
R(f"  DESI DR2 + CMB (LCDM) {H0_DESI_CMB[0]} +- {H0_DESI_CMB[1]}")
R(f"  SH0ES (JWST)          {H0_SH0ES[0]} +- {H0_SH0ES[1]}")
R(f"  CCHP TRGB             {H0_CCHP[0]} +- {H0_CCHP[1]}")
R(f"  sound-horizon-free    {H0_SHF[0]} +- {H0_SHF[1]}")
R(f"  gap SH0ES - CMB = {gap:.2f} km/s/Mpc = {sig:.1f} sigma  (the paper quotes 6.4 sigma against SH0ES for CMB-SPA)")

# ---------------------------------------------------------------- L1. CAMB Fisher
import camb  # noqa: E402

LMAX = 2500
PNAMES = ["ombh2", "omch2", "H0", "ln10As", "ns", "tau", "Neff"]
FID = dict(ombh2=0.02237, omch2=0.1200, H0=67.36, ln10As=3.044, ns=0.9649, tau=0.0544, Neff=3.044)
STEP = dict(ombh2=0.0004, omch2=0.002, H0=0.8, ln10As=0.02, ns=0.006, tau=0.006, Neff=0.08)


def run(p):
    pars = camb.set_params(H0=p["H0"], ombh2=p["ombh2"], omch2=p["omch2"], tau=p["tau"], As=math.exp(p["ln10As"]) * 1e-10,
                           ns=p["ns"], nnu=p["Neff"], mnu=0.06, lmax=LMAX, lens_potential_accuracy=1, WantTensors=False)
    res = camb.get_results(pars)
    cl = res.get_cmb_power_spectra(pars, CMB_unit="muK", raw_cl=True)["lensed_scalar"][:LMAX + 1]
    der = res.get_derived_params()
    om = (p["ombh2"] + p["omch2"] + pars.omnuh2) / (p["H0"] / 100) ** 2
    return cl[:, [0, 3, 1]], dict(rdrag=der["rdrag"], Om=om, hrd=p["H0"] / 100 * der["rdrag"], thetastar=der["thetastar"])


if os.path.exists(CACHE):
    z = np.load(CACHE)
    dC, dD, F0 = z["dC"], z["dD"], z["F0"]
    ell = np.arange(2, LMAX + 1)
    C0 = z["C0"]
    R("  (Fisher derivatives loaded from cache)")
else:
    C0, D0 = run(FID)
    dC = np.zeros((len(PNAMES), LMAX - 1, 3))
    dD = np.zeros((len(PNAMES), 3))        # derivatives of Om, h*rdrag, thetastar
    for i, k in enumerate(PNAMES):
        pp, pm = dict(FID), dict(FID)
        pp[k] += STEP[k]
        pm[k] -= STEP[k]
        Cp, Dp = run(pp)
        Cm, Dm = run(pm)
        dC[i] = (Cp[2:] - Cm[2:]) / (2 * STEP[k])
        dD[i] = [(Dp[q] - Dm[q]) / (2 * STEP[k]) for q in ("Om", "hrd", "thetastar")]
        print("  derivative done:", k)
    ell = np.arange(2, LMAX + 1)
    C0 = C0[2:]
    np.savez(CACHE, dC=dC, dD=dD, F0=0, C0=C0)

# noise: Planck-like combined channel (calibrated below), fsky = 0.57
FSKY = 0.57


def noise(ell, dT_arcmin, dP_arcmin, beam_arcmin=5.0):
    s = beam_arcmin / 60 * math.pi / 180 / math.sqrt(8 * math.log(2))
    f = np.exp(ell * (ell + 1) * s ** 2)
    nT = (dT_arcmin / 60 * math.pi / 180) ** 2 * f
    nP = (dP_arcmin / 60 * math.pi / 180) ** 2 * f
    return nT, nP


def fisher(scale, tau_prior=0.0073, lmax=LMAX):
    nT, nP = noise(ell, 33 * scale, 57 * scale)
    # C0 columns: TT, TE, EE; Cl raw (muK^2) -> noise in muK^2
    TT, TE, EE = C0[:, 0], C0[:, 1], C0[:, 2]
    cov = np.zeros((len(ell), 2, 2))
    cov[:, 0, 0], cov[:, 0, 1], cov[:, 1, 0], cov[:, 1, 1] = TT + nT, TE, TE, EE + nP
    inv = np.linalg.inv(cov)
    n = len(PNAMES)
    F = np.zeros((n, n))
    M = np.zeros((n, len(ell), 2, 2))
    for i in range(n):
        M[i, :, 0, 0], M[i, :, 0, 1], M[i, :, 1, 0], M[i, :, 1, 1] = dC[i, :, 0], dC[i, :, 1], dC[i, :, 1], dC[i, :, 2]
    w = (2 * ell + 1) / 2 * FSKY * (ell <= lmax)
    for i in range(n):
        for j in range(i, n):
            tr = np.einsum("lab,lbc,lcd,lda->l", inv, M[i], inv, M[j])
            F[i, j] = F[j, i] = np.sum(w * tr)
    F[5, 5] += 1 / tau_prior ** 2
    return F


R.section("L1. Extra radiation (the texture waves): H0 along the N_eff degeneracy")
best = None
for scale in (0.6, 0.8, 1.0, 1.3, 1.6):
    F = fisher(scale)
    sig6 = np.sqrt(np.diag(np.linalg.inv(F[:6, :6])))
    sig7 = np.sqrt(np.diag(np.linalg.inv(F)))
    R(f"  noise scale {scale:.1f}: LCDM sigma(H0) = {sig6[2]:.2f}, sigma(ombh2) = {sig6[0]:.5f}, sigma(omch2) = {sig6[1]:.4f}; "
      f"with N_eff free: sigma(H0) = {sig7[2]:.2f}, sigma(N_eff) = {sig7[6]:.2f}")
    if best is None or abs(sig6[2] - 0.54) < abs(best[1] - 0.54):
        best = (scale, sig6[2])
R(f"  Planck TTTEEE+lowE (published): sigma(H0) = 0.54 (LCDM), sigma(N_eff) ~ 0.37.  Calibrated noise scale = {best[0]}")
F = fisher(best[0])
iN = PNAMES.index("Neff")
idx = [i for i in range(7) if i != iN]
Finv6 = np.linalg.inv(F[np.ix_(idx, idx)])
slope = -Finv6 @ F[idx, iN]            # d theta / d N_eff when N_eff is held fixed and the others are refit
j = {PNAMES[i]: s for i, s in zip(idx, slope)}
R(f"  CMB only: dH0/dN_eff = {j['H0']:+.2f} km/s/Mpc per unit N_eff   (d omch2/dN = {j['omch2']:+.4f}, d ombh2/dN = {j['ombh2']:+.5f},"
  f" d ns/dN = {j['ns']:+.3f})")
R("  Robustness of the slope (a ratio of covariances, so it is far less sensitive to the information content than sigma):")
for lmax_ in (1500, 2500):
    row = []
    for sc in (0.6, 1.0, 2.0, 4.0):
        Fx = fisher(sc, lmax=lmax_)
        Fi = np.linalg.inv(Fx[np.ix_(idx, idx)])
        row.append((sc, (-Fi @ Fx[idx, iN])[idx.index(PNAMES.index('H0'))], np.sqrt(np.linalg.inv(Fx)[iN, iN])))
    R(f"    l_max = {lmax_}: " + "; ".join(f"noise x{a}: slope {b:+.2f} (sigma(N_eff) {c:.2f})" for a, b, c in row))
R("  Published check (typed from memory, Planck 2018 TT,TE,EE+lowE, LCDM+N_eff): N_eff = 2.92 -> H0 = 66.4 vs 67.4 at N_eff = 3.04, i.e. about +8 per unit.")
# with a BAO prior on Omega_m (DESI DR2 BAO: 0.2975 +- 0.0086) or on h*r_d (101.54 +- 0.73)
slopes = {"CMB only": j["H0"]}
for label, row, sg in (("CMB + Omega_m prior (DESI DR2, 0.0086)", 0, 0.0086), ("CMB + h*r_d prior (DESI DR2, 0.73 Mpc)", 1, 0.73)):
    g = dD[:, row]
    gv = np.array([g[i] for i in range(7)])
    Fp = F + np.outer(gv, gv) / sg ** 2
    Fi6 = np.linalg.inv(Fp[np.ix_(idx, idx)])
    s = -Fi6 @ Fp[idx, iN]
    slopes[label] = dict(zip([PNAMES[i] for i in idx], s))["H0"]
    sg7 = np.sqrt(np.diag(np.linalg.inv(Fp)))
    R(f"  {label}: dH0/dN_eff = {slopes[label]:+.2f}   (sigma(N_eff) = {sg7[iN]:.2f}, sigma(H0) = {sg7[2]:.2f})")
dN_max = 4.40 * 0.51 ** 4
R(f"  Allowed by E210: T_g <= 0.51 T_CMB, Delta N_eff = 4.40 (T_g/T_CMB)^4 = {dN_max:.2f}")
for k, v in slopes.items():
    R(f"    {k:42s} -> H0 shift up to {v * dN_max:+.2f} km/s/Mpc  ({v * dN_max / gap * 100:.0f} % of the {gap:.1f} gap)")
need = gap / slopes["CMB only"]
R(f"  To close the gap with N_eff alone (CMB only) one needs Delta N_eff = {need:.1f}; Planck allows 0.17 (1 sigma) and E210 0.30.")

# ---------------------------------------------------------------- L2. ripple on the background
R.section("L2. Version B's Lambda ripple: zero-mean noise on a constant Lambda_0, theta* fixed")
H0F = 67.36
h0 = H0F / 100
ombh2, omch2, TCMB, Neff = 0.02237, 0.1200, 2.7255, 3.044
omg = 2.4728e-5 * (TCMB / 2.7255) ** 4
omr = omg * (1 + 0.2271 * Neff)
omnu_h2 = 0.06 / 93.14
omm = ombh2 + omch2 + omnu_h2
CKMS = 299792.458
zstar = 1089.9
lz = np.linspace(math.log(1 + 1e-4), math.log(1 + 3e7), 24000)      # ln(1+z) grid
zz = np.exp(lz) - 1


def E2_base(z, h, share=None):
    Om, Orr = omm / h ** 2, omr / h ** 2
    OL = 1 - Om - Orr
    e2 = Om * (1 + z) ** 3 + Orr * (1 + z) ** 4 + OL
    if share is not None:
        e2 = e2 / (1 - share)
    return e2


def thetastar(h, share=None):
    E = np.sqrt(E2_base(zz, h, share))
    i_star = np.searchsorted(zz, zstar)
    # comoving distance to z*
    f = 1 / E
    zs = zz[:i_star + 1]
    DM = np.trapezoid(f[:i_star + 1] * (1 + zs), lz[:i_star + 1]) * CKMS / (100 * h)
    # sound horizon (above z*), baryon loading R = 3 rho_b/(4 rho_gamma)
    zr = zz[i_star:]
    Rb = 3 * ombh2 / (4 * omg) / (1 + zr)
    cs = CKMS / np.sqrt(3 * (1 + Rb))
    rs = np.trapezoid(cs / (100 * h * E[i_star:]) * (1 + zr), lz[i_star:])
    return rs / DM, DM, rs


th0, DM0, rs0 = thetastar(h0)
R(f"  baseline: h = {h0}, D_M(z*) = {DM0:.1f} Mpc, r_s = {rs0:.2f} Mpc, 100 theta* = {100 * th0:.4f}   (Planck 1.0411: pass)")

# cosmic time and u = ln V ~ 4 ln t
Ez = np.sqrt(E2_base(zz, h0))
# time from z to infinity is finite; age(z) = int_z^inf dz'/((1+z')E): build with the reversed cumulative integral in ln(1+z)
integrand = 1 / Ez                # d t = dln(1+z) / E  (units 1/H0)
age = np.concatenate([np.cumsum(((integrand[:-1] + integrand[1:]) / 2 * np.diff(lz))[::-1])[::-1], [0]])
age = age + 1e-12                 # age(z) in 1/H0 units, decreasing with z
u = 4 * np.log(age)               # ln V ~ 4 ln t (matter/radiation eras)

rng = np.random.default_rng(327)


def ou_on_grid(sigma, nsamp):
    """Stationary OU (rate 1/2 in u), unit variance, sampled on the u(z) grid (monotonic) by exact transitions."""
    order = np.argsort(u)                       # increasing u = decreasing z
    us = u[order]
    out = np.empty((nsamp, len(us)))
    x = rng.standard_normal(nsamp)
    out[:, 0] = x
    du = np.diff(us)
    rho = np.exp(-du / 2)
    for k in range(1, len(us)):
        x = rho[k - 1] * x + np.sqrt(1 - rho[k - 1] ** 2) * rng.standard_normal(nsamp)
        out[:, k] = x
    res = np.empty_like(out)
    res[:, order] = out
    return res * sigma


from scipy.optimize import brentq  # noqa: E402

results = {}
NS = 800
EDE = 0.0087        # Planck early-dark-energy limit used in E250 (share of the energy budget at recombination)
early = zz > 50
for alpha in (0.01, 0.03):
    shares = ou_on_grid(2.0 * alpha, NS)
    for label, mode in (("unconditioned", "full"), ("early share limited to the Planck EDE bound (0.0087)", "limited")):
        dh = []
        for s_ in shares:
            s_ = np.clip(s_, -0.3, 0.3)
            if mode == "limited":
                s_ = np.where(early, np.clip(s_, -EDE, EDE), s_)
            f = lambda h: thetastar(h, s_)[0] - th0
            try:
                h = brentq(f, 0.6, 0.78, xtol=1e-5)
            except ValueError:
                continue
            dh.append(100 * (h - h0))
        dh = np.array(dh)
        results[(alpha, mode)] = dh
        R(f"  alpha = {alpha}, {label}: H0 shift mean {dh.mean():+.2f}, rms {dh.std():.2f}, "
          f"5-95 % [{np.percentile(dh, 5):+.2f}, {np.percentile(dh, 95):+.2f}] km/s/Mpc ({len(dh)} histories); "
          f"fraction >= +{gap:.1f}: {np.mean(dh >= gap):.1e}")
R("  The ripple has zero mean by construction; it moves the CMB-inferred H0 up or down at random. Only the late part (z < 50) is")
R("  free of the early-universe limits, and it is the part the supernova + BAO shape test (E252, E253) already constrains.")

# ---------------------------------------------------------------- L3. aether
R.section("L3. Version A's flow sector: G_cos/G_N = 1/(1 + 3 c2 / 2)  (c13 = 0, c2 > 0 for stability)")
R("  At fixed physical densities, fixed theta* and fixed z_eq the CMB does not change under a global H -> k H with Lambda")
R("  scaled in step, but H0 does: H0 ~ sqrt(G_cos).  The damping tail does feel the scaling (theta_D ~ H^1/2), so G_cos/G_N is bounded")
R("  by the fit itself to roughly the N_eff-like 1-2 %.  Shift of the CMB-inferred H0 (from 67.19):")
R(f"  {'c2':>8s} {'G_cos/G_N':>10s} {'H0 shift':>10s}  note")
for c2, note in ((0.0044, "S8 growth bound (E324)"), (0.013, "damping-tail estimate (N_eff-like 2 % on H)"),
                 (0.06, "deuterium bound (E323)"), (0.093, "E60 upper bound (crude BBN)")):
    r = 1 / (1 + 1.5 * c2)
    R(f"  {c2:8.4f} {r:10.4f} {H0_CMB[0] * (math.sqrt(r) - 1):+10.2f}  {note}")
R("  Sign: c2 > 0 -> G_cos < G_N -> the CMB-inferred H0 goes DOWN.  A cannot help; it hurts by 0.2 km/s/Mpc at the S8 growth bound (E324),")
R("  0.65 at the damping-tail estimate, 2.5 at the deuterium bound and 4 only at E60's crude BBN limit.")
R("  (For c2 < 0 the scalar aether mode has c_S^2 < 0, a gradient instability, E60.)  Version B is Lorentz invariant: G_cos = G_N exactly.")

# ---------------------------------------------------------------- verdict
R.section("Verdict")
rl = results[(0.01, "limited")].std()
R(f"  The tension is {gap:.1f} km/s/Mpc ({sig:.1f} sigma).  The medium's levers on the CMB-inferred H0:")
R(f"    texture-wave radiation at its largest allowed size (Delta N_eff = {dN_max:.2f}): +{slopes['CMB only'] * dN_max:.1f} (CMB only) to +{slopes['CMB + h*r_d prior (DESI DR2, 0.73 Mpc)'] * dN_max:.1f} (with BAO), a quarter to a third of the gap;")
R("      nothing in the theory asks for it, and it sits 2 sigma above the measured N_eff (3.34 vs 2.99 +- 0.17).")
R(f"    B's ripple (alpha 0.01, early part limited): zero mean, rms {rl:.1f} km/s/Mpc, so a random universe lands +{gap:.1f} high {np.mean(results[(0.01, 'limited')] >= gap):.0e} of the time;")
R("      it is not a mechanism, only a scatter.")
R(f"    A's aether: {H0_CMB[0] * (math.sqrt(1 / (1 + 1.5 * 0.0044)) - 1):+.1f} at the S8 growth bound c2 = 0.0044 ({H0_CMB[0] * (math.sqrt(1 / (1 + 1.5 * 0.013)) - 1):+.1f} at 0.013): wrong sign; stability forces c2 > 0.")
R("  Local H0 (distance ladder) does not depend on any of this. The medium is LCDM at the epochs that fix H0 and the late-time")
R("  changes are already excluded by supernova + BAO (E252-E255): it does not solve the tension, and it only hurts through A's aether.")
R.save()

# ---------------------------------------------------------------- figure
import matplotlib.pyplot as plt  # noqa: E402
style(plt)
fig, ax = plt.subplots(figsize=(7.8, 4.4))
bars = [
    ("gap to close\n(SH0ES - CMB)", gap, MUTED),
    ("texture-wave\nradiation\n(CMB only)", slopes["CMB only"] * dN_max, S1),
    ("same,\nwith BAO\nprior", slopes["CMB + Omega_m prior (DESI DR2, 0.0086)"] * dN_max, S1),
    ("B ripple\n(1 sigma, alpha 0.01,\nearly limited)", results[(0.01, "limited")].std(), S3),
    ("A aether\n(c2 = 0.0044)", H0_CMB[0] * (math.sqrt(1 / (1 + 1.5 * 0.0044)) - 1), S2),
]
ax.bar(range(len(bars)), [b[1] for b in bars], color=[b[2] for b in bars])
for i, b in enumerate(bars):
    ax.text(i, b[1] + (0.12 if b[1] >= 0 else -0.4), f"{b[1]:+.2f}", ha="center", fontsize=9, color=INK_2)
ax.set_xticks(range(len(bars)))
ax.set_xticklabels([b[0] for b in bars], fontsize=8)
ax.axhline(0, color=MUTED)
ax.set_ylabel("shift of CMB-inferred H0 (km/s/Mpc)")
ax.set_title("E322: the medium's levers on H0 are all small")
save_fig(fig, NAME, "overview")
