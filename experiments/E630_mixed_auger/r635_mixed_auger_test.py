"""
E630 / r635: Mixed-Composition UHECR + Cosmogenic Neutrino + Photon Test for Candidate A.

Reuses photon backgrounds (CMB + EBL + URB), 60-digit mpmath LIV thresholds,
Bethe-Heitler rates, photo-pion cross sections, EM cascade matrix, and redshift
advection from E600/r605_uhecr_transport.py, and extends transport to an
8-group nuclear photodisintegration chain:
    Fe(56,26) -> Ca(42,20) -> Si(28,14) -> Ne(20,10) -> N(14,7) -> Be(9,4) -> He(4,2) -> p(1,1)

Normalizes surviving CR flux at 10 EeV to Pierre Auger Observatory Phys. Rev. D 102, 062005
(J_0 = 1.315e-18 km^-2 sr^-1 yr^-1 eV^-1 at 10^18.5 eV) and evaluates:
  1. High-energy spectrum suppression E_{1/2} and S_spec(60 EeV) vs Auger PRL 125, 121106
  2. <ln A>(E) at 10^18.5, 10^19.0, 10^19.5 eV vs Auger Xmax composition trend
  3. Integral photon fractions phi_A(>10, 20, 40 EeV) vs Auger 95% CL limits (1.6%, 1.2%, 3.2%)
  4. All-flavor cosmogenic neutrino flux E^2 Phi_nu(1 EeV) vs IceCube 12.6-yr 90% CL (~1e-8)

Controls (Part A) run BEFORE Candidate A headline sweeps (Part B).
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
EXP_ROOT = os.path.dirname(HERE)
ROOT = os.path.dirname(EXP_ROOT)
sys.path.insert(0, os.path.join(EXP_ROOT, "E600_uhecr_multibg"))
sys.path.insert(0, os.path.join(ROOT, "research"))

import r605_uhecr_transport as e600  # noqa: E402
from lab import INK, INK_2, MUTED, S1, S2, S3, style  # noqa: E402

# Grid and physical constants imported from E600
N_BINS = e600.N_BINS
LOGE_C = e600.LOGE_C
E_GRID = e600.E_GRID
DLOGE = e600.DLOGE
EPS_GRID = e600.EPS_GRID
DEPS_LOG = e600.DEPS_LOG

EP = e600.EP
M_P = e600.M_P
M_E = e600.M_E
MPC_CM = e600.MPC_CM
DH_MPC = e600.DH_MPC
OM_M = e600.OM_M
OM_L = e600.OM_L
ETA_GAMMA_A = e600.ETA_GAMMA_A
AUGER_LIM = e600.AUGER_LIM

# 8 nuclear mass groups (heavy -> light), injected on canonical 5 Auger species {1,4,14,28,56}
# (A, Z, name, eps_th_MeV)
NUC_GROUPS = [
    (56, 26, "Fe", 10.18),
    (42, 20, "Ca", 10.27),
    (28, 14, "Si", 11.58),
    (20, 10, "Ne", 12.84),
    (14, 7, "N", 7.55),
    (9, 4, "Be", 1.67),
    (4, 2, "He", 19.81),
    (1, 1, "p", 0.0),
]
N_NUC = len(NUC_GROUPS)
A_LIST = np.array([g[0] for g in NUC_GROUPS], dtype=float)
Z_LIST = np.array([g[1] for g in NUC_GROUPS], dtype=float)
IDX_BY_A = {g[0]: idx for idx, g in enumerate(NUC_GROUPS)}

# Published Pierre Auger Observatory spectrum fit (Phys. Rev. D 102, 062005, Table III)
# J_0 = 1.315e-18 km^-2 sr^-1 yr^-1 eV^-1 at E_0 = 10^18.5 eV
KM2_YR_TO_CM2_S = 1.0 / (1.0e10 * 3.15576e7)  # 3.16880878e-18
AUGER_J0_CM2 = 1.315e-18 * KM2_YR_TO_CM2_S
AUGER_E0 = 10.0 ** 18.5
AUGER_GAMMA = (3.29, 2.51, 3.05, 5.10)
AUGER_EBREAK = (5.0e18, 13.0e18, 46.0e18)
AUGER_W = (0.05, 0.05, 0.05)

ICECUBE_LIM_1EEV = 1.0e-8  # GeV cm^-2 s^-1 sr^-1 all-flavor 90% CL (arXiv:2502.01963)


def auger_J_cm2(E):
    """Smooth 4-power-law Pierre Auger spectrum in [cm^-2 s^-1 sr^-1 eV^-1]."""
    val = AUGER_J0_CM2 * (E / AUGER_E0) ** (-AUGER_GAMMA[0])
    # Smoothly divide out reference normalization factor at E0
    norm0 = 1.0
    for i in range(3):
        val = val * (1.0 + (E / AUGER_EBREAK[i]) ** (1.0 / AUGER_W[i])) ** (
            AUGER_W[i] * (AUGER_GAMMA[i] - AUGER_GAMMA[i + 1])
        )
        norm0 = norm0 * (1.0 + (AUGER_E0 / AUGER_EBREAK[i]) ** (1.0 / AUGER_W[i])) ** (
            AUGER_W[i] * (AUGER_GAMMA[i] - AUGER_GAMMA[i + 1])
        )
    return val / norm0


AUGER_E3J_10 = float((1e19 ** 3) * auger_J_cm2(1e19))  # eV^2 cm^-2 s^-1 sr^-1
AUGER_SSPEC_60 = float(((6e19 ** 3) * auger_J_cm2(6e19)) / AUGER_E3J_10)


# --------------------------------------------------------------------------------------
# 1. Control 1: 60-digit mpmath Photodisintegration LIV Check
# --------------------------------------------------------------------------------------
def check_photodisintegration_liv_mpmath(A, E_eV, kappa, eta_g=ETA_GAMMA_A):
    """Compare exact initial vs final fragment energies for A + gamma -> (A-1) + N.

    Under additive-nucleon dispersion (delta_A = delta_N / A^2), the quartic p^4
    LIV terms match identically across equal-velocity fragments. Nuclear binding
    defect B_A ~ 8 MeV/nucleon enters only via M_A = A m_N - B_A in the m^2/(2p) term.
    """
    mN = mp.mpf(M_P)
    BA_per_N = mp.mpf("8.0e6") if A > 4 else mp.mpf("7.07e6")
    M_A = A * (mN - BA_per_N)
    B_prev = mp.mpf("8.0e6") if (A - 1) > 4 else mp.mpf("2.83e6")
    M_prev = (A - 1) * (mN - B_prev)
    p = mp.mpf(E_eV)
    delta_N = mp.mpf(kappa) * mp.mpf(eta_g) / (mp.mpf(EP) ** 2)

    # Mass-only GR rest-frame energy deficit
    def delta_E_gap(dN):
        dA = dN / (mp.mpf(A) ** 2)
        d_prev = dN / (mp.mpf(A - 1) ** 2) if A > 2 else dN
        Ei = mp.sqrt(M_A ** 2 + p ** 2 + dA * p ** 4)
        p_prev = p * mp.mpf(A - 1) / mp.mpf(A)
        p_n = p / mp.mpf(A)
        Ef = mp.sqrt(M_prev ** 2 + p_prev ** 2 + d_prev * p_prev ** 4) + mp.sqrt(
            mN ** 2 + p_n ** 2 + dN * p_n ** 4
        )
        return Ef - Ei  # energy deficit 2*eps_th

    gap_gr = delta_E_gap(mp.mpf(0))
    gap_liv = delta_E_gap(delta_N)
    rel_shift = float((gap_liv - gap_gr) / gap_gr)
    return float(gap_gr / 2), float(gap_liv / 2), rel_shift


# --------------------------------------------------------------------------------------
# 2. Nuclear Photodisintegration Cross Section & Effective Mass-Loss Rate
# --------------------------------------------------------------------------------------
EPS_PRIME_GRID = np.geomspace(1.0e6, 200.0e6, 600)  # 1 MeV to 200 MeV (eV)


def precompute_dis_integral(A, eps_th_MeV):
    """Precompute I_sigma(eps_max) = int_{0}^{eps_max} eps' * (dA * sigma)(eps') deps' [eV^2 cm^2]."""
    ep_MeV = EPS_PRIME_GRID / 1.0e6
    sig_eff_mb = np.zeros_like(ep_MeV)
    above = ep_MeV >= eps_th_MeV

    if A > 4:
        # PSB 1976 / Stecker-Salamon 1999 GDR + Quasi-Deuteron
        eps0 = 42.65 * (A ** (-0.21))
        sigma0 = 1.45 * A  # mb
        width = 3.5       # MeV Gaussian width
        k_gdr = 1.25      # average nucleons lost per GDR absorption (1N + 2N mix)
        m_gdr = above & (ep_MeV <= 30.0)
        sig_eff_mb[m_gdr] = k_gdr * sigma0 * np.exp(-0.5 * ((ep_MeV[m_gdr] - eps0) / width) ** 2)
        # Quasi-deuteron plateau 30 - 140 MeV (PSB sigma_QD = A/8 mb, mean multiplicity ~ 4)
        m_qd = above & (ep_MeV > 30.0) & (ep_MeV <= 140.0)
        sig_eff_mb[m_qd] = 4.0 * (A / 8.0)
    elif A == 4:
        # 4He: Stecker & Salamon 1999 (peak ~ 3.2 mb total at 26.5 MeV + QD plateau)
        m_gdr = above & (ep_MeV <= 35.0)
        sig_eff_mb[m_gdr] = 1.2 * 3.2 * np.exp(-0.5 * ((ep_MeV[m_gdr] - 26.5) / 4.5) ** 2)
        m_qd = above & (ep_MeV > 35.0) & (ep_MeV <= 140.0)
        sig_eff_mb[m_qd] = 2.0 * (4.0 / 8.0)

    sig_eff_cm2 = sig_eff_mb * 1.0e-27
    integrand = EPS_PRIME_GRID * sig_eff_cm2  # eV * cm^2
    I_cum = np.zeros_like(EPS_PRIME_GRID)
    for k in range(1, len(EPS_PRIME_GRID)):
        I_cum[k] = I_cum[k - 1] + 0.5 * (integrand[k] + integrand[k - 1]) * (
            EPS_PRIME_GRID[k] - EPS_PRIME_GRID[k - 1]
        )
    return I_cum


DIS_TABLES = {g[0]: precompute_dis_integral(g[0], g[3]) for g in NUC_GROUPS if g[0] > 1}


def nuclear_dis_rate(A, E_nuc, n_bg):
    """Effective fractional mass-loss rate R_eff = |(1/A) dA/dl| [Mpc^-1]."""
    if A <= 1:
        return 0.0
    gamma = E_nuc / (A * M_P)
    if gamma <= 1.0:
        return 0.0
    ep_max = 2.0 * gamma * EPS_GRID  # eV
    I_vals = np.interp(ep_max, EPS_PRIME_GRID, DIS_TABLES[A], left=0.0, right=DIS_TABLES[A][-1])
    integral = float(np.sum((n_bg / EPS_GRID) * I_vals * DEPS_LOG))
    return (MPC_CM / (2.0 * (gamma ** 2) * A)) * integral


# --------------------------------------------------------------------------------------
# 3. Injection Models (Auger Combined-Fit S1 & High-Rigidity Proton Alternative S2)
# --------------------------------------------------------------------------------------
def build_source_spectra(scenario="S1", f_p_he=0.0, E_max_p=10.0 ** 20.5):
    """Return normalized injection matrix Q[g, i] summed over all nuclei, integral E*Q = 1."""
    Q = np.zeros((N_NUC, N_BINS), dtype=float)
    E_ref = 1.0e18

    # S1 / S2 core HE rigidity-limited mixed composition (arXiv:2211.02857 inspired, frozen in PREREG)
    R_cut_he = 10.0 ** 18.2
    gamma_he = 1.0
    w_he = {1: 0.05, 4: 0.35, 14: 0.45, 28: 0.12, 56: 0.03}

    Q_he_only = np.zeros((N_NUC, N_BINS), dtype=float)
    for A, w in w_he.items():
        g = IDX_BY_A[A]
        Z = Z_LIST[g]
        qA = w * ((E_GRID / E_ref) ** (-gamma_he)) * np.exp(-E_GRID / (Z * R_cut_he))
        qA[E_GRID < 1.0e17] = 0.0
        Q_he_only[g] = qA

    # S1 / S2 LE component (gamma_LE = 3.2, R_cut_LE = 10^18.5 V, 70% H + 30% He)
    # Anchored to match total HE differential flux at E_0 = 10^18.5 eV = 3.16e18 eV
    R_cut_le = 10.0 ** 18.5
    gamma_le = 3.2
    w_le = {1: 0.70, 4: 0.30}
    Q_le = np.zeros((N_NUC, N_BINS), dtype=float)
    for A, w in w_le.items():
        g = IDX_BY_A[A]
        Z = Z_LIST[g]
        qA = w * ((E_GRID / E_ref) ** (-gamma_le)) * np.exp(-E_GRID / (Z * R_cut_le))
        qA[E_GRID < 1.0e16] = 0.0
        Q_le[g] = qA

    idx_316 = int(np.argmin(np.abs(E_GRID - 10.0 ** 18.5)))
    scale_le = float(np.sum(Q_he_only[:, idx_316])) / max(float(np.sum(Q_le[:, idx_316])), 1e-300)
    Q += Q_he_only + scale_le * Q_le

    if scenario == "S2" and f_p_he > 0.0:
        # High-rigidity proton component (arXiv:2112.06773), defined by energy-flux share
        # above 1e18 eV relative to HE component
        m_above = E_GRID >= 1.0e18
        E_he_tot = float(np.sum(Q_he_only[:, m_above] * E_GRID[None, m_above]))
        q_p_raw = ((E_GRID / E_ref) ** (-2.2)) * np.exp(-E_GRID / E_max_p)
        q_p_raw[E_GRID < 1.0e17] = 0.0
        E_p_raw = float(np.sum(q_p_raw[m_above] * E_GRID[m_above]))
        norm_p = (f_p_he / (1.0 - f_p_he)) * (E_he_tot / max(E_p_raw, 1e-300))
        Q[IDX_BY_A[1]] += norm_p * q_p_raw
    elif scenario == "PURE_P":
        Q[:] = 0.0
        q_p = ((E_GRID / E_ref) ** (-2.2)) * np.exp(-E_GRID / E_max_p)
        q_p[E_GRID < 1.0e16] = 0.0
        Q[IDX_BY_A[1]] = q_p

    tot_E = float(np.sum(Q * E_GRID[None, :]))
    return Q / max(tot_E, 1e-300)


# --------------------------------------------------------------------------------------
# 4. Coupled Mixed-Composition + EM-Cascade + Neutrino Transport Solver
# --------------------------------------------------------------------------------------
_PROTON_RATES_CACHE = {}


def get_proton_rates(kappa, eta_g, r_e, ebl_scale, urb_mode, z_nodes):
    key = (kappa, eta_g, r_e, ebl_scale, urb_mode, len(z_nodes), float(z_nodes[-1]))
    if key in _PROTON_RATES_CACHE:
        return _PROTON_RATES_CACHE[key]

    Ds_pi, Deps_bh = e600.precompute_proton_thresholds(E_GRID, kappa, eta_g, r_e, pi_liv=True)
    R_pi_nodes = np.zeros((len(z_nodes), N_BINS))
    K_pi_nodes = np.full((len(z_nodes), N_BINS), 0.2)
    b_bh_nodes = np.zeros((len(z_nodes), N_BINS))
    R_dis_nodes = np.zeros((len(z_nodes), N_NUC, N_BINS))

    for iz, zn in enumerate(z_nodes):
        n_bg = e600.total_bg(EPS_GRID, z=zn, ebl_scale=ebl_scale, urb_mode=urb_mode, use_cmb=True)
        for i in range(N_BINS):
            if E_GRID[i] >= 1.0e16:
                rp, _, kp = e600.photopion_rate_and_loss(E_GRID[i], EPS_GRID, n_bg, Ds_pi[i])
                R_pi_nodes[iz, i] = rp
                K_pi_nodes[iz, i] = kp
                b_bh_nodes[iz, i] = e600.bh_loss_rate(E_GRID[i], EPS_GRID, n_bg, Deps_bh[i])
        for g_idx, (A, _, _, _) in enumerate(NUC_GROUPS):
            if A <= 1:
                continue
            for i in range(N_BINS):
                if E_GRID[i] >= 1.0e17:
                    R_dis_nodes[iz, g_idx, i] = nuclear_dis_rate(A, E_GRID[i], n_bg)

    res = (R_pi_nodes, K_pi_nodes, b_bh_nodes, R_dis_nodes)
    _PROTON_RATES_CACHE[key] = res
    return res


def deposit_linear(arr, E_val, amount):
    """Deposit `amount` particles at energy `E_val` onto E_GRID conserving total energy."""
    if amount <= 0.0:
        return
    if E_val <= E_GRID[0]:
        arr[0] += amount * (E_val / E_GRID[0])
        return
    if E_val >= E_GRID[-1]:
        arr[-1] += amount * (E_val / E_GRID[-1])
        return
    k = int((math.log10(E_val) - LOGE_C[0]) / DLOGE)
    k = max(0, min(N_BINS - 2, k))
    if E_val <= E_GRID[k]:
        arr[k] += amount * (E_val / E_GRID[k])
    elif E_val >= E_GRID[k + 1]:
        arr[k + 1] += amount * (E_val / E_GRID[k + 1])
    else:
        w2 = (E_val - E_GRID[k]) / (E_GRID[k + 1] - E_GRID[k])
        arr[k] += amount * (1.0 - w2)
        arr[k + 1] += amount * w2


def run_mixed_transport(
    scenario="S1",
    f_p_he=0.0,
    kappa=0.0,
    eta_g=ETA_GAMMA_A,
    r_e=1.0,
    ebl_scale=1.0,
    urb_mode="standard",
    B_nG=0.0,
    m_evol=0.0,
    z_max=2.0,
    n_z=200,
):
    z_nodes = np.linspace(0.0, z_max, 6)
    em_key = (ebl_scale, urb_mode, eta_g, r_e, B_nG, True, True, z_max)
    if em_key in e600._EM_CACHE:
        M_nodes = e600._EM_CACHE[em_key]
    else:
        M_nodes = [e600.build_em_matrix(zn, ebl_scale, urb_mode, eta_g, r_e, B_nG=B_nG) for zn in z_nodes]
        e600._EM_CACHE[em_key] = M_nodes

    R_pi_nodes, K_pi_nodes, b_bh_nodes, R_dis_nodes = get_proton_rates(
        kappa, eta_g, r_e, ebl_scale, urb_mode, z_nodes
    )

    Q_mat = build_source_spectra(scenario=scenario, f_p_he=f_p_he)
    N_nuc = np.zeros((N_NUC, N_BINS), dtype=float)
    Y_em = np.zeros(2 * N_BINS, dtype=float)
    N_nu = np.zeros(N_BINS, dtype=float)

    z_edges = np.linspace(z_max, 0.0, n_z + 1)
    I_em = np.eye(2 * N_BINS)
    idx_p = IDX_BY_A[1]

    for step in range(n_z):
        z_hi, z_lo = z_edges[step], z_edges[step + 1]
        z_mid = 0.5 * (z_hi + z_lo)
        dz = z_hi - z_lo
        Hz_factor = math.sqrt(OM_M * (1.0 + z_mid) ** 3 + OM_L)
        dl = DH_MPC * dz / ((1.0 + z_mid) * Hz_factor)

        evol_w = (1.0 + z_mid) ** m_evol
        N_nuc += Q_mat * evol_w * dl

        idx_z = min(len(z_nodes) - 2, int(z_mid / (z_max / 5.0)))
        fz = (z_mid - z_nodes[idx_z]) / (z_nodes[idx_z + 1] - z_nodes[idx_z])
        R_pi_z = (1.0 - fz) * R_pi_nodes[idx_z] + fz * R_pi_nodes[idx_z + 1]
        K_pi_z = (1.0 - fz) * K_pi_nodes[idx_z] + fz * K_pi_nodes[idx_z + 1]
        b_bh_z = (1.0 - fz) * b_bh_nodes[idx_z] + fz * b_bh_nodes[idx_z + 1]
        R_dis_z = (1.0 - fz) * R_dis_nodes[idx_z] + fz * R_dis_nodes[idx_z + 1]

        S_em = np.zeros(2 * N_BINS, dtype=float)

        # Process heavy -> light so fragments from heavy disintegration don't double-step wildly
        for g_idx, (A, Z, _, _) in enumerate(NUC_GROUPS):
            for i in range(N_BINS):
                n_here = N_nuc[g_idx, i]
                if n_here <= 0.0 or E_GRID[i] < 1.0e16:
                    continue
                E_val = E_GRID[i]
                E_per_N = E_val / A

                # Map E_per_N to proton bin index for photo-pion & BH rates at fixed gamma
                if E_per_N <= E_GRID[0]:
                    R_pi_n, K_eff, b_bh_p = 0.0, 0.2, 0.0
                else:
                    kp_f = (math.log10(E_per_N) - LOGE_C[0]) / DLOGE
                    kp0 = max(0, min(N_BINS - 2, int(kp_f)))
                    wk = max(0.0, min(1.0, kp_f - kp0))
                    R_pi_n = (1.0 - wk) * R_pi_z[kp0] + wk * R_pi_z[kp0 + 1]
                    K_eff = (1.0 - wk) * K_pi_z[kp0] + wk * K_pi_z[kp0 + 1]
                    b_bh_p = (1.0 - wk) * b_bh_z[kp0] + wk * b_bh_z[kp0 + 1]

                # 1. Nuclear photodisintegration (A -> A_{next} + dA * p at same gamma)
                if A > 1:
                    R_eff = float(R_dis_z[g_idx, i])
                    if R_eff > 0.0:
                        A_next = A_LIST[g_idx + 1]
                        dA = A - A_next
                        Gamma_step = (A / dA) * R_eff
                        p_dis = 1.0 - math.exp(-Gamma_step * dl)
                        dN = N_nuc[g_idx, i] * p_dis
                        if dN > 0.0:
                            N_nuc[g_idx, i] -= dN
                            if A_next > 1:
                                deposit_linear(N_nuc[g_idx + 1], E_per_N * A_next, dN)
                                deposit_linear(N_nuc[idx_p], E_per_N, dN * dA)
                            else:
                                # He(4) -> 4 p
                                deposit_linear(N_nuc[idx_p], E_per_N, dN * A)

                # 2. Nucleon photo-pion (exact LIV threshold on Ds_pi at gamma = E_per_N/m_p)
                if N_nuc[g_idx, i] > 0.0 and R_pi_n > 0.0:
                    R_pi_A = (A ** 0.85) * R_pi_n if A > 1 else R_pi_n
                    p_pi = 1.0 - math.exp(-R_pi_A * dl)
                    dNpi = N_nuc[g_idx, i] * p_pi
                    if dNpi > 0.0:
                        N_nuc[g_idx, i] -= dNpi
                        E_pi = K_eff * E_per_N
                        if A == 1:
                            deposit_linear(N_nuc[idx_p], E_val - E_pi, dNpi)
                        else:
                            # Knock out one nucleon; remainder proceeds as next lighter group + protons
                            A_next = A_LIST[g_idx + 1]
                            dA = A - A_next
                            E_rem = E_val - E_pi
                            if A_next > 1:
                                deposit_linear(N_nuc[g_idx + 1], E_rem * (A_next / A), dNpi)
                                if dA > 1:
                                    deposit_linear(N_nuc[idx_p], E_rem / A, dNpi * (dA - 1))
                            else:
                                deposit_linear(N_nuc[idx_p], E_rem / A, dNpi * (A - 1))

                        # Secondary pi0 -> 2 gamma, pi+- -> e + 3 nu (same branching as E600)
                        Eg_sec = 0.5 * E_pi
                        kg = max(0, min(N_BINS - 1, int(round((math.log10(max(Eg_sec, E_GRID[0])) - LOGE_C[0]) / DLOGE))))
                        S_em[kg] += dNpi * (0.5 * E_pi / E_GRID[kg])
                        Ee_sec = 0.25 * E_pi
                        ke = max(0, min(N_BINS - 1, int(round((math.log10(max(Ee_sec, E_GRID[0])) - LOGE_C[0]) / DLOGE))))
                        S_em[N_BINS + ke] += dNpi * (0.5 * 0.25 * E_pi / E_GRID[ke])
                        N_nu[ke] += dNpi * (0.5 * 0.75 * E_pi / E_GRID[ke])

                # 3. Nuclear Bethe-Heitler continuous energy loss: b_BH,A = (Z^2 / A) * b_BH,p(gamma)
                if b_bh_p > 0.0 and N_nuc[g_idx, i] > 0.0:
                    b_bh_A = ((Z ** 2) / A) * b_bh_p
                    dE_frac = min(b_bh_A * dl, 0.5)
                    if i > 0:
                        flux_down = N_nuc[g_idx, i] * dE_frac * E_val / (E_val - E_GRID[i - 1])
                        flux_down = min(flux_down, N_nuc[g_idx, i])
                        N_nuc[g_idx, i] -= flux_down
                        N_nuc[g_idx, i - 1] += flux_down
                        dE_bh = flux_down * (E_val - E_GRID[i - 1])
                    else:
                        dE_bh = N_nuc[g_idx, i] * dE_frac * E_val
                    Ee_bh = max(2.0 * (M_E / M_P) * E_per_N, E_GRID[0])
                    kbh = max(0, min(N_BINS - 1, int(round((math.log10(Ee_bh) - LOGE_C[0]) / DLOGE))))
                    S_em[N_BINS + kbh] += dE_bh / E_GRID[kbh]

        # Implicit EM cascade substeps
        M_z = (1.0 - fz) * M_nodes[idx_z] + fz * M_nodes[idx_z + 1]
        n_sub = 4
        dl_sub = dl / n_sub
        A_sub = I_em - dl_sub * M_z
        src_sub = dl_sub * (S_em / dl)
        for _ in range(n_sub):
            Y_em = np.linalg.solve(A_sub, Y_em + src_sub)
        Y_em = np.maximum(Y_em, 0.0)

        # Adiabatic redshift advection
        dlnz = dz / (1.0 + z_mid)
        for g_idx in range(N_NUC):
            N_nuc[g_idx] = e600.advect_redshift(N_nuc[g_idx], dlnz)
        Y_em[:N_BINS] = e600.advect_redshift(Y_em[:N_BINS], dlnz)
        Y_em[N_BINS:] = e600.advect_redshift(Y_em[N_BINS:], dlnz)
        N_nu = e600.advect_redshift(N_nu, dlnz)

    N_tot = np.sum(N_nuc, axis=0)
    N_g = Y_em[:N_BINS]
    N_e = Y_em[N_BINS:]

    # Mean <ln A>(E)
    lnA_grid = np.log(A_LIST)[:, None]
    mean_lnA = np.sum(N_nuc * lnA_grid, axis=0) / np.maximum(N_tot, 1e-300)

    # Normalize linearly to Auger differential flux at E = 10 EeV = 10^19 eV
    # dN/dE = N[i] / (E[i] * ln(10) * DLOGE)
    i19 = int(np.argmin(np.abs(E_GRID - 1.0e19)))
    i60 = int(np.argmin(np.abs(E_GRID - 6.0e19)))
    J_sim_10 = N_tot[i19] / (E_GRID[i19] * math.log(10.0) * DLOGE)
    norm_to_auger = float(auger_J_cm2(1.0e19) / max(J_sim_10, 1e-300))

    # Physical differential fluxes [cm^-2 s^-1 sr^-1 eV^-1]
    J_tot_phys = norm_to_auger * N_tot / (E_GRID * math.log(10.0) * DLOGE)
    J_nu_phys = norm_to_auger * N_nu / (E_GRID * math.log(10.0) * DLOGE)
    # E^2 Phi_nu in GeV cm^-2 s^-1 sr^-1
    E2_Phi_nu_GeV = 1.0e-9 * (E_GRID ** 2) * J_nu_phys
    i18 = int(np.argmin(np.abs(E_GRID - 1.0e18)))
    nu_peak_GeV = float(np.max(E2_Phi_nu_GeV[(E_GRID >= 1e17) & (E_GRID <= 1e20)]))
    nu_1EeV_GeV = float(E2_Phi_nu_GeV[i18])

    # E^3 J_tot normalized at 10 EeV and E_{1/2}
    E3J = (E_GRID ** 3) * J_tot_phys
    E3J_10 = float(E3J[i19])
    S_spec_60 = float(E3J[i60] / max(E3J_10, 1e-300))

    # Find E_{1/2} above 10 EeV where E^3 J drops below 0.5 * E3J(10 EeV)
    E_half = float("nan")
    for k in range(i19 + 1, N_BINS):
        if E3J[k] <= 0.5 * E3J_10:
            # log-log linear interpolation
            f0, f1 = E3J[k - 1] / E3J_10, E3J[k] / E3J_10
            if f0 > 0.5 and f1 <= 0.5:
                t = (0.5 - f0) / (f1 - f0)
                E_half = 10.0 ** (LOGE_C[k - 1] + t * DLOGE)
            else:
                E_half = float(E_GRID[k])
            break

    def integ(arr, Eth):
        return float(np.sum(arr[E_GRID >= Eth]))

    def lnA_at(E_val):
        k = int(np.argmin(np.abs(E_GRID - E_val)))
        return float(mean_lnA[k])

    return {
        "E_grid": E_GRID,
        "N_nuc": N_nuc,
        "N_tot": N_tot,
        "N_g": N_g,
        "N_nu": N_nu,
        "E3J": E3J,
        "E2_Phi_nu_GeV": E2_Phi_nu_GeV,
        "mean_lnA": mean_lnA,
        "lnA_3e18": lnA_at(10.0 ** 18.5),
        "lnA_1e19": lnA_at(1.0e19),
        "lnA_3e19": lnA_at(10.0 ** 19.5),
        "phi_10": integ(N_g, 1e19) / max(integ(N_tot, 1e19), 1e-300),
        "phi_20": integ(N_g, 2e19) / max(integ(N_tot, 2e19), 1e-300),
        "phi_40": integ(N_g, 4e19) / max(integ(N_tot, 4e19), 1e-300),
        "S_spec_60": S_spec_60,
        "E_half": E_half,
        "nu_1EeV": nu_1EeV_GeV,
        "nu_peak": nu_peak_GeV,
        "f_p_10": float(N_nuc[idx_p, i19] / max(N_tot[i19], 1e-300)),
        "f_p_40": float(integ(N_nuc[idx_p], 4e19) / max(integ(N_tot, 4e19), 1e-300)),
    }


def main():
    t0 = time.time()
    lines = []

    def log(msg=""):
        print(msg, flush=True)
        lines.append(msg)

    log("=" * 82)
    log("E630 / r635: Candidate A Mixed-Composition UHECR + Cosmogenic Neutrino Test")
    log(f"Auger PRD 2020 J_0={AUGER_J0_CM2:.3e} cm^-2 s^-1 sr^-1 eV^-1, E^3J(10 EeV)={AUGER_E3J_10:.3e} eV^2 cm^-2 s^-1 sr^-1")
    log(f"Auger observed S_spec(60 EeV)={AUGER_SSPEC_60:.3f}, Auger photon 95% CL=(1.6%, 1.2%, 3.2%), IceCube 90% CL(1 EeV)<{ICECUBE_LIM_1EEV:.1e}")
    log("=" * 82)

    # ------------------------------------------------------------------
    # PART A: CONTROLS & BASELINES (Run First!)
    # ------------------------------------------------------------------
    log("\n--- PART A1. Control 1: 60-digit mpmath Nuclear Photodisintegration LIV Check (kappa=0.3) ---")
    for A in (4, 14, 56):
        for E_eV in (1.0e20, 1.0e21):
            t_gr, t_liv, rel = check_photodisintegration_liv_mpmath(A, E_eV, kappa=0.3)
            log(f"A={A:2d} E={E_eV:.0e} eV: eps_th(GR)={t_gr:.4e} eV  eps_th(kappa=0.3)={t_liv:.4e} eV  rel_shift={rel:+.3e}")

    log("\n--- PART A2. Control 2: Nuclear Photodisintegration Mass-Loss Length L_dis(E) [Mpc] at z=0 (CMB+EBL) ---")
    n_bg_0 = e600.total_bg(EPS_GRID, z=0.0, ebl_scale=1.0, urb_mode="standard", use_cmb=True)
    hdr = "E [eV]    " + "  ".join(f"L_{name:2s} [Mpc]" for _, _, name, _ in NUC_GROUPS if name != "p")
    log(hdr)
    for lgE in (18.5, 19.0, 19.5, 19.8, 20.0, 20.3, 20.5):
        Ev = 10.0 ** lgE
        vals = []
        for A, _, _, _ in NUC_GROUPS:
            if A <= 1:
                continue
            r = nuclear_dis_rate(A, Ev, n_bg_0)
            L_mpc = (1.0 / r) if r > 1e-10 else 1e9
            vals.append(f"{L_mpc:11.2f}")
        log(f"10^{lgE:<4.1f}  " + "  ".join(vals))

    log("\n--- PART A3. Control 3: Recover E600 Pure-Proton Baseline (alpha=2.2, Emax=10^20.5, m=0) ---")
    for kap, eg in ((0.0, 0.0), (0.1, ETA_GAMMA_A)):
        r_ctrl = run_mixed_transport(scenario="PURE_P", kappa=kap, eta_g=eg, m_evol=0.0)
        log(
            f"PURE_P kappa={kap:5.2f}: phi(>10,20,40)=({r_ctrl['phi_10']:.2e}, {r_ctrl['phi_20']:.2e}, {r_ctrl['phi_40']:.2e}) "
            f"S_60={r_ctrl['S_spec_60']:.2f}  nu_1EeV={r_ctrl['nu_1EeV']:.2e} GeV/cm2/s/sr"
        )

    log("\n--- PART A4. Control 4: GR (kappa=0) Auger Mixed Baseline (S1) ---")
    gr_s1_m0 = run_mixed_transport(scenario="S1", kappa=0.0, eta_g=0.0, m_evol=0.0)
    gr_s1_m3 = run_mixed_transport(scenario="S1", kappa=0.0, eta_g=0.0, m_evol=3.0)
    for tag, r in (("GR S1 m=0", gr_s1_m0), ("GR S1 m=3", gr_s1_m3)):
        log(
            f"{tag:10s}: E_1/2={r['E_half']:.2e} eV  S_60={r['S_spec_60']:.3f}  "
            f"<ln A>(18.5,19.0,19.5)=({r['lnA_3e18']:.2f},{r['lnA_1e19']:.2f},{r['lnA_3e19']:.2f}) "
            f"phi(>10)={r['phi_10']:.2e}  nu(1EeV)={r['nu_1EeV']:.2e}"
        )

    # ------------------------------------------------------------------
    # PART B: CANDIDATE A HEADLINE SWEEPS
    # ------------------------------------------------------------------
    kappas = (0.0, 1e-4, 0.01, 0.03, 0.1, 0.3)

    log("\n--- PART B1. Scenario S1 (Auger Combined-Fit Mixed Composition, R_cut=10^18.2 V) under Candidate A ---")
    log("evol   kappa     E_1/2[eV]  S_60   <lnA>(18.5/19.0/19.5)   phi(>10)   phi(>20)   phi(>40)   nu(1EeV)   nu_peak   f_p(>40)")
    res_s1 = {}
    for m_ev in (0.0, 3.0):
        res_s1[m_ev] = {}
        for kap in kappas:
            r = run_mixed_transport(scenario="S1", kappa=kap, eta_g=ETA_GAMMA_A, m_evol=m_ev)
            res_s1[m_ev][kap] = r
            log(
                f"m={m_ev:.0f}  {kap:7.4f}  {r['E_half']:9.2e}  {r['S_spec_60']:5.3f}   "
                f"({r['lnA_3e18']:4.2f}, {r['lnA_1e19']:4.2f}, {r['lnA_3e19']:4.2f})   "
                f"{r['phi_10']:8.2e}  {r['phi_20']:8.2e}  {r['phi_40']:8.2e}  "
                f"{r['nu_1EeV']:8.2e}  {r['nu_peak']:8.2e}  {r['f_p_40']:6.3f}"
            )

    log("\n--- PART B2. Scenario S2 (Auger High-Rigidity Proton Alternative, arXiv:2112.06773) ---")
    log("f_p_inj  evol   kappa    E_1/2[eV]  S_60   f_p(10) f_p(>40)  phi(>10)   phi(>40)   nu(1EeV)   nu_peak   Verdict(Spec/Gam/Nu)")
    res_s2 = {}
    for m_ev in (0.0, 3.0):
        res_s2[m_ev] = {}
        for f_p_inj in (0.05, 0.10, 0.20, 0.31):
            res_s2[m_ev][f_p_inj] = {}
            for kap in (0.0, 0.03, 0.1, 0.3):
                r = run_mixed_transport(scenario="S2", f_p_he=f_p_inj, kappa=kap, eta_g=ETA_GAMMA_A, m_evol=m_ev)
                res_s2[m_ev][f_p_inj][kap] = r
                v_spec = "FAIL_S60" if r["S_spec_60"] > 0.45 else "PASS"
                v_gam = "FAIL_GAM" if (r["phi_10"] > AUGER_LIM[1e19] or r["phi_20"] > AUGER_LIM[2e19] or r["phi_40"] > AUGER_LIM[4e19]) else "PASS"
                v_nu = "FAIL_NU" if r["nu_1EeV"] > ICECUBE_LIM_1EEV else "PASS"
                log(
                    f"{f_p_inj:6.2f}   m={m_ev:.0f}  {kap:6.2f}  {r['E_half']:9.2e}  {r['S_spec_60']:5.3f}   "
                    f"{r['f_p_10']:5.3f}   {r['f_p_40']:5.3f}   {r['phi_10']:8.2e}  {r['phi_40']:8.2e}  "
                    f"{r['nu_1EeV']:8.2e}  {r['nu_peak']:8.2e}  {v_spec}/{v_gam}/{v_nu}"
                )

    log("\n--- PART B3. Pure Proton (f_p=1.0) Neutrino & Spectrum Check (m=0, m=3) ---")
    for m_ev in (0.0, 3.0):
        for kap in (0.0, 0.03, 0.1, 0.3):
            r = run_mixed_transport(scenario="PURE_P", kappa=kap, eta_g=ETA_GAMMA_A, m_evol=m_ev)
            log(
                f"PURE_P m={m_ev:.0f} kappa={kap:5.2f}: S_60={r['S_spec_60']:5.3f}  phi(>10)={r['phi_10']:8.2e}  "
                f"phi(>40)={r['phi_40']:8.2e}  nu(1EeV)={r['nu_1EeV']:8.2e}  nu_peak={r['nu_peak']:8.2e}"
            )

    log("\n--- PART B4. Sensitivity Checks (B_IGMF=0.1 nG, EBL x2, kappa=0.1) ---")
    for tag, f_p_val, b_ng, ebl_s in (
        ("S1 B=0.1nG", 0.0, 0.1, 1.0),
        ("S1 EBLx2", 0.0, 0.0, 2.0),
        ("S2(f=0.2) B=0.1nG", 0.20, 0.1, 1.0),
    ):
        sc = "S1" if f_p_val == 0.0 else "S2"
        r = run_mixed_transport(scenario=sc, f_p_he=f_p_val, kappa=0.1, eta_g=ETA_GAMMA_A, B_nG=b_ng, ebl_scale=ebl_s, m_evol=3.0)
        log(
            f"{tag:18s} m=3 k=0.1: S_60={r['S_spec_60']:5.3f}  phi(>10)={r['phi_10']:8.2e}  "
            f"phi(>40)={r['phi_40']:8.2e}  nu(1EeV)={r['nu_1EeV']:8.2e}"
        )

    out_txt = os.path.join(HERE, "r635_output.txt")
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    # ------------------------------------------------------------------
    # Save Summary JSON & 3-Panel Publication Figure (<= 3 series/panel)
    # ------------------------------------------------------------------
    summary = {
        "auger_E3J_10": AUGER_E3J_10,
        "auger_S_spec_60": AUGER_SSPEC_60,
        "gr_s1_m0": {k: v for k, v in gr_s1_m0.items() if isinstance(v, (float, int))},
        "s1_m3_k01": {k: v for k, v in res_s1[3.0][0.1].items() if isinstance(v, (float, int))},
        "s2_m3_fp20_k01": {k: v for k, v in res_s2[3.0][0.20][0.1].items() if isinstance(v, (float, int))},
    }
    with open(os.path.join(HERE, "r635_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    style(plt)
    fig, axs = plt.subplots(1, 3, figsize=(15.5, 4.6))

    # Panel 1: Scaled Spectrum E^3 J(E) normalized to Auger at 10 EeV
    ax = axs[0]
    m_sp = (E_GRID >= 1.5e18) & (E_GRID <= 2.0e20)
    Es = E_GRID[m_sp]
    E3J_auger = (Es ** 3) * auger_J_cm2(Es) / AUGER_E3J_10
    ax.loglog(Es, E3J_auger, color=INK, lw=2.2, ls="--", label="Auger PRD 2020 fit")
    ax.loglog(Es, res_s1[0.0][0.1]["E3J"][m_sp] / AUGER_E3J_10, color=S1, lw=2.0, label="Cand. A Mixed S1 ($\\kappa=0.1$)")
    ax.loglog(Es, res_s2[0.0][0.20][0.1]["E3J"][m_sp] / AUGER_E3J_10, color=S2, lw=2.0, label="Cand. A + 20% H ($\\kappa=0.1$)")
    ax.set_ylim(1e-2, 4.0)
    ax.set_xlabel("Cosmic-ray energy $E$ (eV)")
    ax.set_ylabel("$E^3 J(E) / [E^3 J(10\\,\\mathrm{EeV})]$")
    ax.set_title("Spectrum suppression vs Auger")
    ax.legend(loc="lower left", fontsize=8)

    # Panel 2: Mean <ln A>(E)
    ax = axs[1]
    m_comp = (E_GRID >= 2.0e18) & (E_GRID <= 7.0e19)
    Ec = E_GRID[m_comp]
    ax.semilogx(Ec, gr_s1_m0["mean_lnA"][m_comp], color=MUTED, lw=2.0, ls="--", label="GR Mixed S1 ($\\kappa=0$)")
    ax.semilogx(Ec, res_s1[0.0][0.1]["mean_lnA"][m_comp], color=S1, lw=2.0, label="Cand. A Mixed S1 ($\\kappa=0.1$)")
    ax.semilogx(Ec, res_s2[0.0][0.20][0.1]["mean_lnA"][m_comp], color=S2, lw=2.0, label="Cand. A + 20% H ($\\kappa=0.1$)")
    ax.set_ylim(-0.1, 4.2)
    ax.set_xlabel("Cosmic-ray energy $E$ (eV)")
    ax.set_ylabel("$\\langle \\ln A \\rangle$")
    ax.set_title("Mass composition $\\langle \\ln A \\rangle(E)$")
    ax.legend(loc="upper left", fontsize=8)

    # Panel 3: All-flavor Cosmogenic Neutrino Flux E^2 Phi_nu vs IceCube 12.6-yr
    ax = axs[2]
    m_nu = (E_GRID >= 1.0e16) & (E_GRID <= 1.0e20)
    En = E_GRID[m_nu]
    ax.loglog(En, res_s1[3.0][0.1]["E2_Phi_nu_GeV"][m_nu], color=S1, lw=2.0, label="Cand. A Mixed S1 (SFR $m=3$)")
    ax.loglog(En, res_s2[3.0][0.20][0.1]["E2_Phi_nu_GeV"][m_nu], color=S2, lw=2.0, label="Cand. A + 20% H (SFR $m=3$)")
    ax.axhline(ICECUBE_LIM_1EEV, color=INK, lw=1.6, ls=":", label="IceCube 12.6-yr 90% CL (1 EeV)")
    ax.set_ylim(1e-13, 1e-6)
    ax.set_xlabel("Neutrino energy $E_\\nu$ (eV)")
    ax.set_ylabel("$E_\\nu^2 \\Phi_\\nu$ (GeV cm$^{-2}$ s$^{-1}$ sr$^{-1}$)")
    ax.set_title("Cosmogenic neutrinos vs IceCube")
    ax.legend(loc="lower left", fontsize=8)

    fig_path = os.path.join(HERE, "r635_mixed_auger_neutrinos.png")
    fig.savefig(fig_path, dpi=150, bbox_inches="tight")
    log(f"\n[done in {time.time() - t0:.1f}s] saved {out_txt} and {fig_path}")


if __name__ == "__main__":
    main()
