"""
E600 / r605: Multi-background UHECR + Bethe-Heitler + EM-cascade cosmological transport
for Candidate A (subluminal dispersion eta_gamma = -0.67) with hadronic LIV share kappa.

Upgrades E581 (r585, CMB-only toy) by adding:
  1. Full photon backgrounds: CMB + EBL (COB+CIB, Dominguez/Franceschini scale, +2x bracket)
     + URB (Protheroe-Biermann scale + minimal bracket), evolving over z in [0, 2].
  2. Multi-channel photo-pion (Delta(1232) + N(1520) + N(1680) + plateau) producing pi0 -> 2 gamma
     and pi+- -> e+- + 3 nu, with exact 60-digit mpmath LIV threshold shift.
  3. Bethe-Heitler pair production (p + gamma -> p + e+e-) via Chodorowski-Zdziarski-Sikora (1992)
     with exact 60-digit mpmath LIV threshold shift, injecting e+e- pairs into the EM cascade.
  4. Coupled 1D cosmological EM cascade (Breit-Wheeler gamma+gamma->e+e-, Klein-Nishina ICS
     with exact subluminal LIV kinematic cutoff, and IGMF synchrotron cooling) + adiabatic
     redshift losses.

Baselines & null controls run first (Part A) before headline Candidate A sweeps (Part B).
"""
import json
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np

mp.mp.dps = 60

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "research"))
from lab import INK, INK_2, MUTED, S1, S2, S3, style  # noqa: E402

# --------------------------------------------------------------------------------------
# Physical constants (eV, cm, Mpc, s)
# --------------------------------------------------------------------------------------
EP = 1.220890e28          # Planck energy (eV)
M_P = 938.272088e6        # proton mass (eV)
M_PI = 134.9768e6         # pi0 mass (eV)
M_E = 0.51099895e6        # electron mass (eV)
ALPHA_EM = 7.2973525643e-3
SIGMA_T = 6.6524587e-25   # Thomson cross section (cm^2)
R_E = 2.81794032e-13      # classical electron radius (cm)
HBARC = 1.97326980e-5     # eV cm
C_CMS = 2.99792458e10     # cm/s
MPC_CM = 3.08567758e24    # cm per Mpc
KT_CMB0 = 8.61733326e-5 * 2.7255  # 2.34866e-4 eV

# Cosmology (Planck 2018 flat LCDM)
H0_KM_S_MPC = 67.4
OM_M = 0.315
OM_L = 0.685
DH_MPC = (C_CMS / 1e5) / H0_KM_S_MPC  # 4447.9 Mpc

ETA_GAMMA_A = -0.67       # Candidate A photon LIV at a = 3.15 l_P (E141)
AUGER_LIM = {1e19: 0.016, 2e19: 0.012, 4e19: 0.032}

# Transport energy grid: 10^14 to 10^21 eV, 12 bins/decade = 84 bins
N_BINS = 84
LOGE_EDGES = np.linspace(14.0, 21.0, N_BINS + 1)
LOGE_C = 0.5 * (LOGE_EDGES[:-1] + LOGE_EDGES[1:])
E_GRID = 10.0 ** LOGE_C
DLOGE = LOGE_EDGES[1] - LOGE_EDGES[0]

# Target background photon energy grid (1e-10 eV radio to 20 eV UV)
EPS_GRID = np.logspace(-10.0, 1.3, 420)
DEPS_LOG = np.gradient(np.log(EPS_GRID))


# --------------------------------------------------------------------------------------
# 1. Photon Backgrounds n(eps, z) in [cm^-3 eV^-1]
# --------------------------------------------------------------------------------------
def n_cmb(eps, z=0.0):
    kT = KT_CMB0 * (1.0 + z)
    x = eps / kT
    out = np.zeros_like(eps, dtype=float)
    m = (x > 1e-12) & (x < 700.0)
    out[m] = (eps[m] ** 2 / (math.pi ** 2 * HBARC ** 3)) / np.expm1(x[m])
    return out


def ebl_nuInu_z0(eps, scale=1.0):
    """Smooth parametric 2-peak EBL SED (nW m^-2 sr^-1) anchored to Dominguez+11 / FRV08."""
    lam = 1.23984 / np.maximum(eps, 1e-12)  # microns
    cob = 13.0 * np.exp(-0.5 * (np.log(lam / 1.35) / 0.85) ** 2)
    mid = 1.8 * np.exp(-0.5 * (np.log(lam / 15.0) / 0.75) ** 2)
    cib = 20.0 * np.exp(-0.5 * (np.log(lam / 140.0) / 0.70) ** 2)
    uv_cut = 1.0 / (1.0 + np.exp((eps - 12.0) / 0.6))
    fir_cut = 1.0 / (1.0 + (lam / 1200.0) ** 3)
    return scale * (cob + mid + cib) * uv_cut * fir_cut


def n_ebl(eps, z=0.0, scale=1.0):
    if scale <= 0:
        return np.zeros_like(eps, dtype=float)
    nuInu = ebl_nuInu_z0(eps / (1.0 + z), scale=scale)
    conv = 4.0 * math.pi * 6.241509e5 / C_CMS
    n0 = conv * nuInu / np.maximum(eps / (1.0 + z), 1e-30) ** 2
    evol = (min(1.0 + z, 2.2)) ** 1.0 if z > 0 else 1.0
    if z > 1.5:
        evol *= math.exp(-0.5 * (z - 1.5))
    return ((1.0 + z) ** 2) * evol * n0


def urb_nuInu_z0(eps, mode="standard"):
    """Extragalactic URB (Protheroe & Biermann 1996 scale) in nW m^-2 sr^-1."""
    if mode == "none":
        return np.zeros_like(eps)
    scale = 1.0 if mode == "standard" else 0.1
    nu = eps / 4.1356677e-15  # Hz
    nu0 = 178e6
    val = 5.0e-5 * (nu / nu0) ** 0.25
    val = val / (1.0 + (1.5e6 / np.maximum(nu, 1.0)) ** 2.5)
    val = val / (1.0 + (nu / 30e9) ** 2.0)
    return scale * val


def n_urb(eps, z=0.0, mode="standard"):
    if mode == "none":
        return np.zeros_like(eps)
    nuInu = urb_nuInu_z0(eps / (1.0 + z), mode=mode)
    conv = 4.0 * math.pi * 6.241509e5 / C_CMS
    n0 = conv * nuInu / np.maximum(eps / (1.0 + z), 1e-30) ** 2
    evol = (min(1.0 + z, 2.0)) ** 1.0 if z > 0 else 1.0
    return ((1.0 + z) ** 2) * evol * n0


def total_bg(eps, z=0.0, ebl_scale=1.0, urb_mode="standard", use_cmb=True):
    n = np.zeros_like(eps, dtype=float)
    if use_cmb:
        n += n_cmb(eps, z)
    if ebl_scale > 0:
        n += n_ebl(eps, z, scale=ebl_scale)
    if urb_mode != "none":
        n += n_urb(eps, z, mode=urb_mode)
    return n


# --------------------------------------------------------------------------------------
# 2. Exact 60-digit mpmath LIV Thresholds
# --------------------------------------------------------------------------------------
def eps_th_photopion(E, delta_p, delta_pi):
    if delta_p == 0.0 and delta_pi == 0.0:
        return ((M_P + M_PI) ** 2 - M_P ** 2) / (4.0 * E)
    dp = mp.mpf(delta_p)
    dpi = mp.mpf(delta_pi)
    p = mp.mpf(E)
    Ei = mp.sqrt(mp.mpf(M_P) ** 2 + p ** 2 + dp * p ** 4)

    def Ef(x):
        qp = x * p
        qpi = (1 - x) * p
        return mp.sqrt(mp.mpf(M_P) ** 2 + qp ** 2 + dp * qp ** 4) + mp.sqrt(mp.mpf(M_PI) ** 2 + qpi ** 2 + dpi * qpi ** 4)

    xs = [mp.mpf("0.70") + mp.mpf(i) / mp.mpf(150) * mp.mpf("0.2999") for i in range(151)]
    vals = [Ef(x) for x in xs]
    i = min(range(len(xs)), key=lambda k: vals[k])
    lo, hi = xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]
    g = (mp.sqrt(5) - 1) / 2
    for _ in range(60):
        a = hi - g * (hi - lo)
        b = lo + g * (hi - lo)
        if Ef(a) < Ef(b):
            hi = b
        else:
            lo = a
    D0 = Ei - Ef(0.5 * (lo + hi))
    return max(float(-D0 / 2), 0.0)


def eps_th_bethe_heitler(E, delta_p, delta_e):
    if delta_p == 0.0 and delta_e == 0.0:
        return M_E * (M_P + M_E) / E
    dp = mp.mpf(delta_p)
    de = mp.mpf(delta_e)
    p = mp.mpf(E)
    Ei = mp.sqrt(mp.mpf(M_P) ** 2 + p ** 2 + dp * p ** 4)

    def Ef(xp):
        qp = xp * p
        qe = 0.5 * (1 - xp) * p
        return mp.sqrt(mp.mpf(M_P) ** 2 + qp ** 2 + dp * qp ** 4) + 2 * mp.sqrt(mp.mpf(M_E) ** 2 + qe ** 2 + de * qe ** 4)

    xs = [mp.mpf("0.985") + mp.mpf(i) / mp.mpf(150) * mp.mpf("0.01499999") for i in range(151)]
    vals = [Ef(x) for x in xs]
    i = min(range(len(xs)), key=lambda k: vals[k])
    lo, hi = xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]
    g = (mp.sqrt(5) - 1) / 2
    for _ in range(60):
        a = hi - g * (hi - lo)
        b = lo + g * (hi - lo)
        if Ef(a) < Ef(b):
            hi = b
        else:
            lo = a
    D0 = Ei - Ef(0.5 * (lo + hi))
    return max(float(-D0 / 2), 0.0)


def precompute_proton_thresholds(E_arr, kappa, eta_g, r_e, pi_liv=True):
    """Precompute Ds_pi and D_eps_BH on E_arr (only needed for E >= 1e16 eV)."""
    dp = kappa * eta_g / EP ** 2
    dpi = dp if pi_liv else 0.0
    de = r_e * eta_g / EP ** 2
    Ds_pi = np.zeros_like(E_arr)
    Deps_bh = np.zeros_like(E_arr)
    for i, E in enumerate(E_arr):
        if E < 1e16 or (kappa == 0.0 and r_e == 0.0):
            continue
        e_pi = eps_th_photopion(E, dp, dpi)
        e_pi0 = eps_th_photopion(E, 0.0, 0.0)
        Ds_pi[i] = max(4.0 * E * (e_pi - e_pi0), 0.0)
        e_bh = eps_th_bethe_heitler(E, dp, de)
        e_bh0 = eps_th_bethe_heitler(E, 0.0, 0.0)
        Deps_bh[i] = max(e_bh - e_bh0, 0.0)
    return Ds_pi, Deps_bh


# --------------------------------------------------------------------------------------
# 3. Interaction Rates & Differential Cross Sections
# --------------------------------------------------------------------------------------
def sigma_photopion_cm2(s):
    W = np.sqrt(np.maximum(s, 0.0)) / 1e9
    Wth = (M_P + M_PI) / 1e9
    out = np.zeros_like(W, dtype=float)
    m = W > Wth
    Wm = W[m]
    turn = 1.0 - np.exp(-(Wm - Wth) / 0.025)
    bw1 = 0.50 * (0.060 ** 2) / ((Wm - 1.232) ** 2 + 0.060 ** 2) * (Wm < 1.55)
    bw2 = 0.14 * (0.055 ** 2) / ((Wm - 1.515) ** 2 + 0.055 ** 2)
    bw3 = 0.11 * (0.065 ** 2) / ((Wm - 1.680) ** 2 + 0.065 ** 2)
    plat = 0.075 * turn / (1.0 + np.exp(np.clip((Wm - 1.6) / 0.25, -50.0, 50.0))) + 0.12 * (1.0 - np.exp(-np.maximum(Wm - 1.35, 0.0) / 0.22))
    out[m] = np.maximum(bw1 + bw2 + bw3 + plat, 0.0) * turn * 1e-27
    return out


def photopion_rate_and_loss(E, eps_grid, n_bg, Ds_pi):
    sth = (M_P + M_PI) ** 2
    eps_min = (sth + Ds_pi - M_P ** 2) / (4.0 * E)
    mask = eps_grid > eps_min * 1.0001
    if not np.any(mask):
        return 0.0, 0.0, 0.2
    eg = eps_grid[mask]
    ng = n_bg[mask]
    dl = DEPS_LOG[mask]
    smax = M_P ** 2 + 4.0 * E * eg - Ds_pi
    u = np.linspace(0.0, 1.0, 56)
    s_eff = sth + (smax[:, None] - sth) * (u[None, :] ** 2)
    ds_du = 2.0 * (smax[:, None] - sth) * u[None, :]
    sig = sigma_photopion_cm2(s_eff)
    Kin = 0.5 * (1.0 - (M_P ** 2 - M_PI ** 2) / s_eff)
    kern_rate = sig * (s_eff + Ds_pi - M_P ** 2) * ds_du
    kern_loss = kern_rate * Kin
    int_rate = np.trapezoid(kern_rate, u, axis=1) / (8.0 * E ** 2 * eg ** 2)
    int_loss = np.trapezoid(kern_loss, u, axis=1) / (8.0 * E ** 2 * eg ** 2)
    R = float(np.sum(ng * eg * dl * int_rate) * MPC_CM)
    b = float(np.sum(ng * eg * dl * int_loss) * MPC_CM)
    K_eff = b / R if R > 0 else 0.2
    return R, b, K_eff


def bh_phi_chodorowski(k):
    """Chodorowski, Zdziarski & Sikora (1992) phi(k) energy-loss integral."""
    out = np.zeros_like(k, dtype=float)
    m1 = (k > 2.0) & (k <= 25.0)
    if np.any(m1):
        u = k[m1] - 2.0
        out[m1] = (math.pi / 12.0) * u ** 4 / (
            1.0 + 0.8048 * u + 0.1459 * u ** 2 + 1.137e-3 * u ** 3 - 3.879e-6 * u ** 4
        )
    m2 = k > 25.0
    if np.any(m2):
        km = k[m2]
        L = np.log(km)
        num = -86.07 + 50.95 * L - 14.45 * L ** 2 + (8.0 / 3.0) * L ** 3
        den = 1.0 - (2.910 / km + 78.35 / km ** 2 + 1837.0 / km ** 3)
        out[m2] = km * num / np.maximum(den, 0.1)
    return np.maximum(out, 0.0)


def bh_loss_rate(E, eps_grid, n_bg, Deps_bh):
    """Bethe-Heitler continuous energy-loss rate b_BH = (1/E)|dE/dl| [Mpc^-1]."""
    gp = E / M_P
    eps_min = Deps_bh + M_E / gp
    mask = eps_grid > eps_min * 1.0001
    if not np.any(mask):
        return 0.0
    eg = eps_grid[mask]
    ng = n_bg[mask]
    dl = DEPS_LOG[mask]
    kmax = 2.0 * gp * (eg - Deps_bh) / M_E
    phi = bh_phi_chodorowski(kmax)
    eps_eff = eg - Deps_bh
    pref = 0.5 * ALPHA_EM * (R_E ** 2) * (M_E / M_P) * (M_E / gp) ** 2
    val = np.sum(ng * eg * dl * phi / (eps_eff ** 2))
    return float(pref * val * MPC_CM)


def bw_sigma_cm2(s_eff):
    out = np.zeros_like(s_eff, dtype=float)
    m = s_eff > 4.0 * M_E ** 2
    if np.any(m):
        sm = s_eff[m]
        b = np.sqrt(1.0 - 4.0 * M_E ** 2 / sm)
        out[m] = (3.0 * SIGMA_T / 16.0) * (1.0 - b ** 2) * (2.0 * b * (b ** 2 - 2.0) + (3.0 - b ** 4) * np.log((1.0 + b) / (1.0 - b)))
    return out


def bw_rate_and_spectrum(Eg, eps_grid, n_bg, eta_g, r_e, E_bins):
    """
    Breit-Wheeler interaction rate R_BW(Eg) [Mpc^-1] and normalized secondary electron spectrum
    (sums to 2.0, energy sums to Eg).
    """
    Delta = (r_e / 4.0 - 1.0) * eta_g * (Eg ** 4) / (EP ** 2)
    s_th = 4.0 * M_E ** 2 + max(Delta, 0.0)
    eps_min = s_th / (4.0 * Eg)
    mask = eps_grid > eps_min * 1.0001
    if not np.any(mask):
        return 0.0, np.zeros_like(E_bins)
    eg = eps_grid[mask]
    ng = n_bg[mask]
    dl = DEPS_LOG[mask]
    smax = 4.0 * Eg * eg
    u = np.linspace(1e-5, 1.0, 40)
    s_phys = s_th + (smax[:, None] - s_th) * (u[None, :] ** 2)
    ds_du = 2.0 * (smax[:, None] - s_th) * u[None, :]
    s_eff = s_phys - Delta
    sig = bw_sigma_cm2(s_eff)
    int_s = np.trapezoid(sig * s_phys * ds_du, u, axis=1) / (8.0 * Eg ** 2 * eg ** 2)
    R = float(np.sum(ng * eg * dl * int_s) * MPC_CM)
    if R <= 0.0:
        return 0.0, np.zeros_like(E_bins)

    w_eps = ng * eg * dl * int_s
    denom = np.maximum(np.trapezoid(sig * s_phys * ds_du, u, axis=1), 1e-300)
    s_eff_avg = float(np.sum(w_eps * np.trapezoid(sig * s_phys * s_eff * ds_du, u, axis=1) / denom) / np.sum(w_eps))
    b_bar = math.sqrt(max(1.0 - 4.0 * M_E ** 2 / max(s_eff_avg, 4.0001 * M_E ** 2), 1e-6))

    spec = np.zeros_like(E_bins)
    x_bins = E_bins / Eg
    lo_x = 0.5 * (1.0 - b_bar)
    hi_x = 0.5 * (1.0 + b_bar)
    valid = (x_bins > max(lo_x, 1e-6)) & (x_bins < min(hi_x, 1.0 - 1e-6))
    if np.any(valid):
        xv = x_bins[valid]
        omx = 1.0 - xv
        om_b2 = 1.0 - b_bar ** 2
        val = (xv / omx + omx / xv + om_b2 / (xv * omx) - 0.25 * om_b2 ** 2 / (xv ** 2 * omx ** 2))
        dE = E_bins[valid] * math.log(10.0) * DLOGE
        w = np.maximum(val, 0.0) * dE
        if np.sum(w) > 0:
            w = 2.0 * w / np.sum(w)
            e_sum = float(np.sum(w * E_bins[valid]))
            if e_sum > 0:
                w *= Eg / e_sum
            spec[valid] = w
            return R, spec
    idx = int(np.argmin(np.abs(E_bins - 0.5 * Eg)))
    spec[idx] = 2.0 * (0.5 * Eg) / E_bins[idx]
    return R, spec


def ics_rates_grid(Ee, eps_grid, n_bg, eta_g, r_e, E_bins):
    """
    Klein-Nishina Inverse Compton scattering rate R_IC(Ee) [Mpc^-1] and secondary photon spectrum
    into E_bins, enforcing exact subluminal LIV threshold suppression.
    """
    de = r_e * eta_g / EP ** 2
    dg = eta_g / EP ** 2
    mask_j = E_bins < Ee * 0.9999
    if not np.any(mask_j):
        return 0.0, np.zeros_like(E_bins)
    Ej = E_bins[mask_j]
    x = Ej / Ee
    dE_j = Ej * math.log(10.0) * DLOGE

    liv_shift = 0.25 * (Ee ** 3) * (de * ((1.0 - x) ** 3 - 1.0) + dg * (x ** 3))
    eps_min_x = 0.25 * (M_E ** 2) * x / (Ee * (1.0 - x)) + liv_shift
    eps_min_x = np.maximum(eps_min_x, 0.0)

    gp = Ee / M_E
    Gamma_e = 4.0 * eps_grid[None, :] * Ee / (M_E ** 2)
    q = x[:, None] / (np.maximum(Gamma_e, 1e-30) * (1.0 - x[:, None]))
    valid = (eps_grid[None, :] >= eps_min_x[:, None]) & (q <= 1.0) & (q >= 1.0 / (4.0 * gp ** 2))
    if not np.any(valid):
        return 0.0, np.zeros_like(E_bins)

    q_v = np.where(valid, q, 0.5)
    g_v = np.where(valid, Gamma_e, 1.0)
    term = 2.0 * q_v * np.log(np.maximum(q_v, 1e-30)) + (1.0 + 2.0 * q_v) * (1.0 - q_v) + \
           0.5 * ((g_v * q_v) ** 2 / (1.0 + g_v * q_v)) * (1.0 - q_v)
    F_KN = np.where(valid, np.maximum(term, 0.0), 0.0)

    pref = (3.0 * SIGMA_T / (4.0 * gp ** 2 * Ee)) * MPC_CM
    dR_dEg = pref * np.sum(F_KN * (n_bg[None, :] * DEPS_LOG[None, :]), axis=1)
    dR_bin = dR_dEg * dE_j
    spec_g = np.zeros_like(E_bins)
    spec_g[mask_j] = dR_bin
    R_tot = float(np.sum(dR_bin))
    return R_tot, spec_g


def build_em_matrix(z, ebl_scale, urb_mode, eta_g, r_e, B_nG=0.0):
    """Build 2*N_BINS x 2*N_BINS EM-cascade transfer matrix M_EM [Mpc^-1] at redshift z."""
    n_bg = total_bg(EPS_GRID, z=z, ebl_scale=ebl_scale, urb_mode=urb_mode)
    M = np.zeros((2 * N_BINS, 2 * N_BINS), dtype=float)

    for i in range(N_BINS):
        Eg = E_GRID[i]
        R_bw, spec_e = bw_rate_and_spectrum(Eg, EPS_GRID, n_bg, eta_g, r_e, E_GRID)
        if R_bw > 0:
            M[i, i] -= R_bw
            M[N_BINS:, i] += R_bw * spec_e

    for i in range(N_BINS):
        Ee = E_GRID[i]
        R_ic, rate_g = ics_rates_grid(Ee, EPS_GRID, n_bg, eta_g, r_e, E_GRID)
        if R_ic > 0:
            M[N_BINS + i, N_BINS + i] -= R_ic
            M[:N_BINS, N_BINS + i] += rate_g
            for j in range(i):
                rg = rate_g[j]
                if rg <= 0:
                    continue
                E_rec = Ee - E_GRID[j]
                if E_rec <= E_GRID[0]:
                    M[N_BINS, N_BINS + i] += rg * (E_rec / E_GRID[0])
                else:
                    k = int((math.log10(E_rec) - LOGE_C[0]) / DLOGE)
                    k = max(0, min(N_BINS - 2, k))
                    if E_rec <= E_GRID[k]:
                        M[N_BINS + k, N_BINS + i] += rg * (E_rec / E_GRID[k])
                    elif E_rec >= E_GRID[k + 1]:
                        M[N_BINS + k + 1, N_BINS + i] += rg * (E_rec / E_GRID[k + 1])
                    else:
                        w2 = (E_rec - E_GRID[k]) / (E_GRID[k + 1] - E_GRID[k])
                        M[N_BINS + k, N_BINS + i] += rg * (1.0 - w2)
                        M[N_BINS + k + 1, N_BINS + i] += rg * w2

        if B_nG > 0 and i > 0:
            B_G = B_nG * 1e-9
            u_B_eV_cm3 = (B_G ** 2 / (8.0 * math.pi)) * 6.241509e11
            b_sync = (4.0 / 3.0) * SIGMA_T * u_B_eV_cm3 * (Ee / (M_E ** 2)) * MPC_CM
            rate_step = b_sync * Ee / (Ee - E_GRID[i - 1])
            M[N_BINS + i, N_BINS + i] -= rate_step
            M[N_BINS + i - 1, N_BINS + i] += rate_step
    return M


def advect_redshift(N_arr, dz_step):
    frac = dz_step / (math.log(10.0) * DLOGE)
    out = np.zeros_like(N_arr)
    out[:-1] = (1.0 - frac) * N_arr[:-1] + frac * N_arr[1:]
    out[-1] = (1.0 - frac) * N_arr[-1]
    return np.maximum(out, 0.0)


# --------------------------------------------------------------------------------------
# 4. Full Cosmological Transport Solver
# --------------------------------------------------------------------------------------
_EM_CACHE = {}


def run_cosmological_transport(
    kappa=0.0,
    eta_g=0.0,
    r_e=1.0,
    pi_liv=True,
    ebl_scale=1.0,
    urb_mode="standard",
    use_cmb=True,
    use_bh=True,
    use_cascade=True,
    B_nG=0.0,
    alpha=2.2,
    E_max=10 ** 20.5,
    m_evol=0.0,
    z_max=2.0,
    n_z=200,
):
    Ds_pi, Deps_bh = precompute_proton_thresholds(E_GRID, kappa, eta_g, r_e, pi_liv=pi_liv)

    z_nodes = np.linspace(0.0, z_max, 6)
    em_key = (ebl_scale, urb_mode, eta_g, r_e, B_nG, use_cmb, use_cascade, z_max)
    if em_key in _EM_CACHE:
        M_nodes = _EM_CACHE[em_key]
    else:
        if use_cascade:
            M_nodes = [build_em_matrix(zn, ebl_scale, urb_mode, eta_g, r_e, B_nG=B_nG) for zn in z_nodes]
        else:
            M_nodes = []
            for zn in z_nodes:
                n_bg = total_bg(EPS_GRID, z=zn, ebl_scale=ebl_scale, urb_mode=urb_mode, use_cmb=use_cmb)
                Mz = np.zeros((2 * N_BINS, 2 * N_BINS), dtype=float)
                for i in range(N_BINS):
                    R_bw, _ = bw_rate_and_spectrum(E_GRID[i], EPS_GRID, n_bg, eta_g, r_e, E_GRID)
                    Mz[i, i] -= R_bw
                M_nodes.append(Mz)
        _EM_CACHE[em_key] = M_nodes

    # Precompute proton photo-pion and Bethe-Heitler rates on z_nodes for fast interpolation
    R_pi_nodes = np.zeros((len(z_nodes), N_BINS))
    K_pi_nodes = np.full((len(z_nodes), N_BINS), 0.2)
    b_bh_nodes = np.zeros((len(z_nodes), N_BINS))
    for iz, zn in enumerate(z_nodes):
        n_bg_z = total_bg(EPS_GRID, z=zn, ebl_scale=ebl_scale, urb_mode=urb_mode, use_cmb=use_cmb)
        for i in range(N_BINS):
            if E_GRID[i] < 1e16:
                continue
            rp, _, kp = photopion_rate_and_loss(E_GRID[i], EPS_GRID, n_bg_z, Ds_pi[i])
            R_pi_nodes[iz, i] = rp
            K_pi_nodes[iz, i] = kp
            if use_bh:
                b_bh_nodes[iz, i] = bh_loss_rate(E_GRID[i], EPS_GRID, n_bg_z, Deps_bh[i])

    Q_raw = (E_GRID / 1e18) ** (-alpha) * np.exp(-E_GRID / E_max)
    Q_raw[E_GRID < 1e16] = 0.0
    Q_p = Q_raw / np.sum(Q_raw * E_GRID)

    N_p = np.zeros(N_BINS)
    Y_em = np.zeros(2 * N_BINS)
    N_nu = np.zeros(N_BINS)
    E_inj_total = 0.0

    z_edges = np.linspace(z_max, 0.0, n_z + 1)
    I_em = np.eye(2 * N_BINS)

    for step in range(n_z):
        z_hi, z_lo = z_edges[step], z_edges[step + 1]
        z_mid = 0.5 * (z_hi + z_lo)
        dz = z_hi - z_lo
        Hz_factor = math.sqrt(OM_M * (1.0 + z_mid) ** 3 + OM_L)
        dl = DH_MPC * dz / ((1.0 + z_mid) * Hz_factor)

        evol_w = (1.0 + z_mid) ** m_evol
        inj = Q_p * evol_w * dl
        N_p += inj
        E_inj_total += float(np.sum(inj * E_GRID))

        idx_z = min(len(z_nodes) - 2, int(z_mid / (z_max / 5.0)))
        fz = (z_mid - z_nodes[idx_z]) / (z_nodes[idx_z + 1] - z_nodes[idx_z])
        R_pi_z = (1.0 - fz) * R_pi_nodes[idx_z] + fz * R_pi_nodes[idx_z + 1]
        K_pi_z = (1.0 - fz) * K_pi_nodes[idx_z] + fz * K_pi_nodes[idx_z + 1]
        b_bh_z = (1.0 - fz) * b_bh_nodes[idx_z] + fz * b_bh_nodes[idx_z + 1]
        S_em = np.zeros(2 * N_BINS)

        for i in range(N_BINS):
            if N_p[i] <= 0.0 or E_GRID[i] < 1e16:
                continue
            Ep = E_GRID[i]
            R_pi = float(R_pi_z[i])
            K_eff = float(K_pi_z[i])
            b_bh = float(b_bh_z[i])

            if R_pi > 0.0:
                p_int = 1.0 - math.exp(-R_pi * dl)
                dNp = N_p[i] * p_int
                N_p[i] -= dNp
                E_rec = (1.0 - K_eff) * Ep
                kr = int((math.log10(max(E_rec, E_GRID[0])) - LOGE_C[0]) / DLOGE)
                kr = max(0, min(N_BINS - 2, kr))
                if E_rec <= E_GRID[kr]:
                    N_p[kr] += dNp * (E_rec / E_GRID[kr])
                elif E_rec >= E_GRID[kr + 1]:
                    N_p[kr + 1] += dNp * (E_rec / E_GRID[kr + 1])
                else:
                    w2 = (E_rec - E_GRID[kr]) / (E_GRID[kr + 1] - E_GRID[kr])
                    N_p[kr] += dNp * (1.0 - w2)
                    N_p[kr + 1] += dNp * w2

                E_pi = K_eff * Ep
                Eg_sec = 0.5 * E_pi
                kg = max(0, min(N_BINS - 1, int(round((math.log10(max(Eg_sec, E_GRID[0])) - LOGE_C[0]) / DLOGE))))
                S_em[kg] += dNp * (0.5 * E_pi / E_GRID[kg])
                Ee_sec = 0.25 * E_pi
                ke = max(0, min(N_BINS - 1, int(round((math.log10(max(Ee_sec, E_GRID[0])) - LOGE_C[0]) / DLOGE))))
                S_em[N_BINS + ke] += dNp * (0.5 * 0.25 * E_pi / E_GRID[ke])
                N_nu[ke] += dNp * (0.5 * 0.75 * E_pi / E_GRID[ke])

            if b_bh > 0.0 and N_p[i] > 0.0:
                dE_frac = min(b_bh * dl, 0.5)
                if i > 0:
                    flux_down = N_p[i] * dE_frac * Ep / (Ep - E_GRID[i - 1])
                    flux_down = min(flux_down, N_p[i])
                    N_p[i] -= flux_down
                    N_p[i - 1] += flux_down
                    dE_bh = flux_down * (Ep - E_GRID[i - 1])
                else:
                    dE_bh = N_p[i] * dE_frac * Ep
                Ee_bh = max(2.0 * (M_E / M_P) * Ep, E_GRID[0])
                kbh = max(0, min(N_BINS - 1, int(round((math.log10(Ee_bh) - LOGE_C[0]) / DLOGE))))
                S_em[N_BINS + kbh] += dE_bh / E_GRID[kbh]

        idx_z = min(len(z_nodes) - 2, int(z_mid / (z_max / 5.0)))
        fz = (z_mid - z_nodes[idx_z]) / (z_nodes[idx_z + 1] - z_nodes[idx_z])
        M_z = (1.0 - fz) * M_nodes[idx_z] + fz * M_nodes[idx_z + 1]
        n_sub = 4
        dl_sub = dl / n_sub
        A_sub = I_em - dl_sub * M_z
        src_sub = dl_sub * (S_em / dl)
        for _ in range(n_sub):
            Y_em = np.linalg.solve(A_sub, Y_em + src_sub)
        Y_em = np.maximum(Y_em, 0.0)

        dlnz = dz / (1.0 + z_mid)
        N_p = advect_redshift(N_p, dlnz)
        Y_em[:N_BINS] = advect_redshift(Y_em[:N_BINS], dlnz)
        Y_em[N_BINS:] = advect_redshift(Y_em[N_BINS:], dlnz)
        N_nu = advect_redshift(N_nu, dlnz)

    N_g = Y_em[:N_BINS]
    N_e = Y_em[N_BINS:]

    def integ(arr, Eth):
        return float(np.sum(arr[E_GRID >= Eth]))

    return {
        "E_grid": E_GRID,
        "N_p": N_p,
        "N_g": N_g,
        "N_e": N_e,
        "N_nu": N_nu,
        "E_inj": E_inj_total,
        "I_p_10": integ(N_p, 1e19),
        "I_p_20": integ(N_p, 2e19),
        "I_p_40": integ(N_p, 4e19),
        "I_g_10": integ(N_g, 1e19),
        "I_g_20": integ(N_g, 2e19),
        "I_g_40": integ(N_g, 4e19),
        "phi_10": integ(N_g, 1e19) / max(integ(N_p, 1e19), 1e-300),
        "phi_20": integ(N_g, 2e19) / max(integ(N_p, 2e19), 1e-300),
        "phi_40": integ(N_g, 4e19) / max(integ(N_p, 4e19), 1e-300),
        "J_p_60": float(N_p[np.argmin(np.abs(E_GRID - 6e19))]),
    }


def main():
    t0 = time.time()
    lines = []

    def log(s=""):
        print(s, flush=True)
        lines.append(s)

    log("E600 / r605: Multi-background UHECR + Bethe-Heitler + EM-Cascade Transport")
    log("==========================================================================")

    log("\n--- PART A: BASELINES & NULL CONTROLS ---")
    c0 = run_cosmological_transport(
        kappa=0.0, eta_g=0.0, ebl_scale=0.0, urb_mode="none", use_cmb=False, use_bh=False, use_cascade=False
    )
    log(f"[Control 1] Zero-background adiabatic only: I_p(>10 EeV)={c0['I_p_10']:.4e}, I_g(>10 EeV)={c0['I_g_10']:.2e}")
    assert c0["I_g_10"] == 0.0

    n_z0_cmb = total_bg(EPS_GRID, z=0.0, ebl_scale=0.0, urb_mode="none")
    n_z0_all = total_bg(EPS_GRID, z=0.0, ebl_scale=1.0, urb_mode="standard")
    lam_2p2PeV, _ = bw_rate_and_spectrum(2.2e15, EPS_GRID, n_z0_cmb, 0.0, 0.0, E_GRID)
    lam_2p2PeV_kpc = (1.0 / lam_2p2PeV) * 1000.0 if lam_2p2PeV > 0 else np.inf
    log(f"[Control 2a] GR photon attenuation at 2.2 PeV (CMB): {lam_2p2PeV_kpc:.2f} kpc (benchmark: ~8-10 kpc)")
    for Eg_chk in [1e19, 2e19, 5e19]:
        r_cmb, _ = bw_rate_and_spectrum(Eg_chk, EPS_GRID, n_z0_cmb, 0.0, 0.0, E_GRID)
        r_all, _ = bw_rate_and_spectrum(Eg_chk, EPS_GRID, n_z0_all, 0.0, 0.0, E_GRID)
        log(f"  GR lambda_gamma({Eg_chk:.0e} eV): CMB-only={1/r_cmb:.2f} Mpc, CMB+EBL+URB={1/r_all:.2f} Mpc")

    for Ep_chk in [3e18, 1e19, 2e19, 5e19, 1e20, 2e20]:
        _, b_pi, _ = photopion_rate_and_loss(Ep_chk, EPS_GRID, n_z0_all, 0.0)
        b_bh = bh_loss_rate(Ep_chk, EPS_GRID, n_z0_all, 0.0)
        L_pi = 1.0 / b_pi if b_pi > 0 else np.inf
        L_bh = 1.0 / b_bh if b_bh > 0 else np.inf
        L_tot = 1.0 / (b_pi + b_bh) if (b_pi + b_bh) > 0 else np.inf
        log(f"  GR proton Ep={Ep_chk:.0e} eV: L_BH={L_bh:.0f} Mpc, L_pi={L_pi:.1f} Mpc, L_tot={L_tot:.1f} Mpc")

    gr_base = run_cosmological_transport(kappa=0.0, eta_g=0.0, r_e=0.0, ebl_scale=1.0, urb_mode="standard")
    gr_min = run_cosmological_transport(kappa=0.0, eta_g=0.0, r_e=0.0, ebl_scale=1.0, urb_mode="minimal")
    gr_sfr = run_cosmological_transport(kappa=0.0, eta_g=0.0, r_e=0.0, ebl_scale=1.0, urb_mode="standard", m_evol=3.0)
    log(f"[Control 2b] GR pure-proton phi_1(>10 EeV): baseline(std URB)={gr_base['phi_10']:.4e}, "
        f"min URB={gr_min['phi_10']:.4e}, SFR(1+z)^3={gr_sfr['phi_10']:.4e} "
        f"(Gelmini+07 benchmark: 1e-4 .. few e-2)")

    a_cmb_only_k0 = run_cosmological_transport(
        kappa=0.0, eta_g=ETA_GAMMA_A, r_e=1.0, ebl_scale=0.0, urb_mode="none", use_bh=False, use_cascade=False
    )
    gr_cmb_only = run_cosmological_transport(
        kappa=0.0, eta_g=0.0, r_e=0.0, ebl_scale=0.0, urb_mode="none", use_bh=False, use_cascade=False
    )
    a_full_k0 = run_cosmological_transport(
        kappa=0.0, eta_g=ETA_GAMMA_A, r_e=1.0, ebl_scale=1.0, urb_mode="standard"
    )
    log(f"[Control 3] Photon-only LIV (kappa=0): CMB-only B(10 EeV) = {a_cmb_only_k0['I_g_10']/gr_cmb_only['I_g_10']:.1f}, "
        f"Full(CMB+EBL+URB+BH+cascade) B_full(10 EeV) = {a_full_k0['I_g_10']/gr_base['I_g_10']:.1f}, "
        f"phi_A(>10 EeV) = {a_full_k0['phi_10']:.4f}")

    log("\n--- PART B: CANDIDATE A HEADLINE SWEEP OVER HADRONIC SHARE kappa ---")
    kappas = [0.0, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 0.03, 0.1, 0.3]

    res_full = {}
    res_cmb_nocasc = {}
    log(f"\n{'kappa':>9s} | {'B_cmb_only':>10s} | {'B_full(10)':>10s} {'phi_A(10)':>10s} {'phi_A(20)':>10s} {'phi_A(40)':>10s} | {'S_GZK(60)':>9s}")
    log("-" * 82)
    for k in kappas:
        rc = run_cosmological_transport(
            kappa=k, eta_g=ETA_GAMMA_A, r_e=1.0, ebl_scale=0.0, urb_mode="none", use_bh=False, use_cascade=False
        )
        rf = run_cosmological_transport(
            kappa=k, eta_g=ETA_GAMMA_A, r_e=1.0, ebl_scale=1.0, urb_mode="standard", use_bh=True, use_cascade=True
        )
        res_cmb_nocasc[k] = rc
        res_full[k] = rf
        B_c = rc["I_g_10"] / gr_cmb_only["I_g_10"]
        B_f = rf["I_g_10"] / gr_base["I_g_10"]
        S_gzk = rf["J_p_60"] / max(gr_base["J_p_60"], 1e-300)
        log(f"{k:9.1e} | {B_c:10.3e} | {B_f:10.3e} {rf['phi_10']:10.3e} {rf['phi_20']:10.3e} {rf['phi_40']:10.3e} | {S_gzk:9.2f}")

    log("\n--- CHANNEL ISOLATION AT NATURAL kappa (0.03, 0.10) ---")
    for k in [0.03, 0.10]:
        r_no_bh = run_cosmological_transport(
            kappa=k, eta_g=ETA_GAMMA_A, r_e=1.0, ebl_scale=1.0, urb_mode="standard", use_bh=False, use_cascade=True
        )
        r_no_ebl = run_cosmological_transport(
            kappa=k, eta_g=ETA_GAMMA_A, r_e=1.0, ebl_scale=0.0, urb_mode="standard", use_bh=True, use_cascade=True
        )
        r_both = res_full[k]
        log(f"kappa={k:.2f}: Full B={r_both['I_g_10']/gr_base['I_g_10']:.3e} (phi_10={r_both['phi_10']:.3e}) | "
            f"no-BH (EBL pi only) B={r_no_bh['I_g_10']/gr_base['I_g_10']:.3e} | "
            f"no-EBL (BH+CMB only) B={r_no_ebl['I_g_10']/gr_base['I_g_10']:.3e}")

    log("\n--- SENSITIVITY BRACKETS (B_full(10 EeV) and phi_A(>10 EeV)) ---")
    brackets = [
        ("Baseline (EBL 1x, std URB, r=1, B=0, m=0, a=2.2)", dict(ebl_scale=1.0, urb_mode="standard", r_e=1.0, B_nG=0.0, m_evol=0.0, alpha=2.2)),
        ("High EBL (2x)", dict(ebl_scale=2.0, urb_mode="standard", r_e=1.0, B_nG=0.0, m_evol=0.0, alpha=2.2)),
        ("Minimal URB (0.1x)", dict(ebl_scale=1.0, urb_mode="minimal", r_e=1.0, B_nG=0.0, m_evol=0.0, alpha=2.2)),
        ("Electron r_e=0 (no e LIV)", dict(ebl_scale=1.0, urb_mode="standard", r_e=0.0, B_nG=0.0, m_evol=0.0, alpha=2.2)),
        ("Electron r_e=2", dict(ebl_scale=1.0, urb_mode="standard", r_e=2.0, B_nG=0.0, m_evol=0.0, alpha=2.2)),
        ("IGMF B=1.0 nG (synch cool)", dict(ebl_scale=1.0, urb_mode="standard", r_e=1.0, B_nG=1.0, m_evol=0.0, alpha=2.2)),
        ("SFR evolution m=3.0", dict(ebl_scale=1.0, urb_mode="standard", r_e=1.0, B_nG=0.0, m_evol=3.0, alpha=2.2)),
        ("Steep alpha=2.5, Emax=1e20", dict(ebl_scale=1.0, urb_mode="standard", r_e=1.0, B_nG=0.0, m_evol=0.0, alpha=2.5, E_max=1e20)),
    ]
    sens_table = {}
    for label, kw in brackets:
        gr_b = run_cosmological_transport(kappa=0.0, eta_g=0.0, **kw)
        row_str = []
        vals = {}
        for k in [0.0, 1e-5, 1e-4, 1e-2, 0.03, 0.1]:
            ra = run_cosmological_transport(kappa=k, eta_g=ETA_GAMMA_A, **kw)
            B_v = ra["I_g_10"] / max(gr_b["I_g_10"], 1e-300)
            vals[k] = (B_v, ra["phi_10"])
            row_str.append(f"k={k:.0e}: B={B_v:.2e} (phi={ra['phi_10']:.2e})")
        sens_table[label] = vals
        log(f"  {label}:")
        log("    " + " | ".join(row_str))

    ks_arr = np.array(kappas[1:])
    Bs_arr = np.array([res_full[k]["I_g_10"] / gr_base["I_g_10"] for k in ks_arr])
    phis_arr = np.array([res_full[k]["phi_10"] for k in ks_arr])

    def find_cross(xs, ys, target):
        for j in range(len(xs) - 1):
            if (ys[j] >= target and ys[j + 1] <= target) or (ys[j] <= target and ys[j + 1] >= target):
                if ys[j] > 0 and ys[j + 1] > 0:
                    lx = np.interp(math.log10(target), [math.log10(ys[j + 1]), math.log10(ys[j])],
                                   [math.log10(xs[j + 1]), math.log10(xs[j])])
                    return 10 ** lx
                return xs[j]
        return None

    k_B1 = find_cross(ks_arr, Bs_arr, 1.0)
    k_fp31 = find_cross(ks_arr, 0.31 * phis_arr, AUGER_LIM[1e19])
    k_fp10 = find_cross(ks_arr, 0.10 * phis_arr, AUGER_LIM[1e19])
    log("\n--- CRITICAL THRESHOLDS ---")
    log(f"  kappa where B_full(10 EeV) = 1.0:        {k_B1:.3e}" if k_B1 else "  B_full never crosses 1.0")
    log(f"  kappa where 0.31 * phi_A(10) = 1.6%:     {k_fp31:.3e}" if k_fp31 else "  0.31*phi_A < 1.6% everywhere")
    log(f"  kappa where 0.10 * phi_A(10) = 1.6%:     {k_fp10:.3e}" if k_fp10 else "  0.10*phi_A < 1.6% everywhere")

    out_txt = os.path.join(HERE, "r605_output.txt")
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    summary = {
        "gr_phi_10_baseline": gr_base["phi_10"],
        "gr_phi_10_min_urb": gr_min["phi_10"],
        "gr_phi_10_sfr": gr_sfr["phi_10"],
        "kappa_B1": k_B1,
        "kappa_fp31": k_fp31,
        "kappa_fp10": k_fp10,
        "sweep_full": {
            str(k): {
                "B_10": res_full[k]["I_g_10"] / gr_base["I_g_10"],
                "B_cmb": res_cmb_nocasc[k]["I_g_10"] / gr_cmb_only["I_g_10"],
                "phi_10": res_full[k]["phi_10"],
                "phi_20": res_full[k]["phi_20"],
                "phi_40": res_full[k]["phi_40"],
                "S_GZK_60": res_full[k]["J_p_60"] / gr_base["J_p_60"],
            }
            for k in kappas
        },
        "elapsed_s": time.time() - t0,
    }
    with open(os.path.join(HERE, "r605_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    style(plt)
    fig, axs = plt.subplots(1, 3, figsize=(16.5, 5.0), layout="constrained")

    ax = axs[0]
    k_plot = np.array(kappas[1:])
    B_cmb_arr = np.array([max(res_cmb_nocasc[k]["I_g_10"] / gr_cmb_only["I_g_10"], 1e-18) for k in k_plot])
    B_full_arr = np.array([max(res_full[k]["I_g_10"] / gr_base["I_g_10"], 1e-18) for k in k_plot])
    ax.loglog(k_plot, B_cmb_arr, color=MUTED, ls="--", marker="o", ms=4, label="CMB-only toy (E581)")
    ax.loglog(k_plot, B_full_arr, color=S1, marker="o", ms=5, label="Full: CMB+EBL+URB+BH+cascade")
    ax.axhline(1.0, color=INK_2, ls=":", lw=1.2)
    ax.axvspan(0.03, 0.3, color=S2, alpha=0.14, lw=0)
    ax.text(0.033, 1e-11, "natural\nparton $\\kappa$", color=S2, fontsize=8.5)
    ax.set_ylim(1e-13, 1e3)
    ax.set_xlabel("Hadronic LIV share $\\kappa = \\delta_p / \\delta_\\gamma$")
    ax.set_ylabel("Photon brightness boost $B(>10\\,\\mathrm{EeV})$ vs GR")
    ax.set_title("EBL + Bethe-Heitler vs CMB-only toy")
    ax.legend(loc="lower left", fontsize=8)

    ax = axs[1]
    phi_arr = np.array([max(res_full[k]["phi_10"], 1e-16) for k in k_plot])
    ax.loglog(k_plot, phi_arr, color=S1, marker="o", ms=5, label="$\\phi_A(>10\\,\\mathrm{EeV})$, 100% protons")
    ax.loglog(k_plot, 0.31 * phi_arr, color=S2, ls="-", label="$0.31\\,\\phi_A$ (Auger alt. $f_p$)")
    ax.axhline(AUGER_LIM[1e19], color=INK, ls="--", lw=1.3, label="Auger 95% limit (1.6%)")
    ax.axhline(gr_base["phi_10"], color=S3, ls=":", lw=1.3, label="GR pure-proton baseline")
    ax.axvspan(0.03, 0.3, color=S2, alpha=0.14, lw=0)
    ax.set_ylim(1e-10, 1.0)
    ax.set_xlabel("Hadronic LIV share $\\kappa$")
    ax.set_ylabel("Integral photon fraction $>10\\,\\mathrm{EeV}$")
    ax.set_title("Cosmogenic photon fraction vs Auger limit")
    ax.legend(loc="lower left", fontsize=8)

    ax = axs[2]
    m_p = E_GRID >= 1e18
    Ep = E_GRID[m_p]
    i19 = int(np.argmin(np.abs(Ep - 1e19)))
    norm = (Ep[i19] ** 3) * gr_base["N_p"][m_p][i19]
    ax.loglog(Ep, (Ep ** 3) * gr_base["N_p"][m_p] / norm, color=MUTED, ls="--", label="GR ($\\kappa=0$, GZK cutoff)")
    ax.loglog(Ep, (Ep ** 3) * res_full[0.03]["N_p"][m_p] / norm, color=S1, label="Cand. A ($\\kappa=0.03$)")
    ax.loglog(Ep, (Ep ** 3) * res_full[0.1]["N_p"][m_p] / norm, color=S3, label="Cand. A ($\\kappa=0.10$)")
    ax.set_ylim(1e-3, 10.0)
    ax.set_xlabel("Proton energy $E$ (eV)")
    ax.set_ylabel("$E^3 J_p(E)$ (normalized at $10^{19}$ eV)")
    ax.set_title("Proton spectrum: GZK suppression turns off")
    ax.legend(loc="lower left", fontsize=8)

    fig_path = os.path.join(HERE, "r605_uhecr_transport.png")
    fig.savefig(fig_path, dpi=150, bbox_inches="tight")
    log(f"\n[done in {time.time() - t0:.1f}s] saved {out_txt} and {fig_path}")


if __name__ == "__main__":
    main()
