"""
late_data.py - late-universe data test for a Lambda history: Pantheon+ supernovae (diagonal errors, shape only) + DESI DR2 BAO (Table IV of
arXiv:2503.14738, typed), with H0, r_d and the supernova offset marginalised analytically.  The score is Delta chi^2 against the best flat LCDM
fitted to the same data (Omega_m free).  No CMB here: the CMB is handled by the early windows (E250) and the low-redshift Hubble-diagram shape is
what the late data constrain.
Limits: Pantheon+ with the diagonal errors only (the full covariance is not in the repo; E210 did the same), duplicates between surveys are not
removed, the BAO values are typed from the paper's table, flat universe, dark energy enters only through H(z).
"""
import math
import os

import numpy as np

import lam_bench as lb

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get("PANTHEON_DAT", "/mnt/project-files/Reality_theory/research/data/Pantheon+SH0ES.dat")

# DESI DR2 BAO (Table IV): z_eff, D_M/r_d, err, D_H/r_d, err, r
BAO = np.array([
    [0.510, 13.588, 0.167, 21.863, 0.425, -0.459],
    [0.706, 17.351, 0.177, 19.455, 0.330, -0.404],
    [0.934, 21.576, 0.152, 17.641, 0.193, -0.416],
    [1.321, 27.601, 0.318, 14.176, 0.221, -0.434],
    [1.484, 30.512, 0.760, 12.817, 0.516, -0.500],
    [2.330, 38.988, 0.531, 8.632, 0.101, -0.431],
])
BGS = (0.295, 7.942, 0.075)          # z_eff, D_V/r_d, err


def load_sn():
    rows = []
    with open(DATA) as f:
        head = f.readline().split()
        iz, ih, im, ie = head.index("zHD"), head.index("zHEL"), head.index("m_b_corr"), head.index("m_b_corr_err_DIAG")
        ic = head.index("IS_CALIBRATOR")
        for line in f:
            p = line.split()
            z = float(p[iz])
            if z < 0.01 or int(p[ic]) == 1:
                continue
            rows.append((z, float(p[ih]), float(p[im]), float(p[ie])))
    a = np.array(rows)
    return a[:, 0], a[:, 1], a[:, 2], a[:, 3]


SN_Z, SN_ZH, SN_M, SN_E = load_sn()
SN_W = 1.0 / SN_E ** 2


def curve_to_E_I(rho_curve, a_grid):
    """rho_curve (n, K) = lambda/3 at a_grid (K points, uniform in ln a, last = 1).  Returns E(a) (normalised to 1 at a = 1) and
    I(a) = int_a^1 dln a' / (a' E(a')) (the comoving distance in units c/H0), both (n, K)."""
    E2 = (lb.OR / a_grid ** 4 + lb.OM / a_grid ** 3)[None, :] + rho_curve
    E2 = E2 / E2[:, -1:]
    E = np.sqrt(np.maximum(E2, 1e-12))
    dln = np.log(a_grid[1] / a_grid[0])
    f = 1.0 / (a_grid[None, :] * E)
    cum = np.concatenate([np.zeros((f.shape[0], 1)), np.cumsum(0.5 * (f[:, 1:] + f[:, :-1]) * dln, axis=1)], axis=1)
    I = cum[:, -1:] - cum
    return E, I


def chi2_from_E_I(E, I, a_grid):
    """Delta-free chi^2 of the SN + BAO data for each row (H0, r_d, M marginalised)."""
    n = E.shape[0]
    lz = np.log(1.0 / a_grid)                                  # ln(1+z), decreasing along the grid -> reverse for interp
    x = lz[::-1]
    Ir = I[:, ::-1]
    Er = E[:, ::-1]
    lq = np.log1p(SN_Z)
    # interpolate I at the SN redshifts (linear in ln(1+z); the grid is fine enough: dln = 0.0093)
    idx = np.clip(np.searchsorted(x, lq) - 1, 0, len(x) - 2)
    w = (lq - x[idx]) / (x[idx + 1] - x[idx])
    Isn = Ir[:, idx] * (1 - w) + Ir[:, idx + 1] * w
    mu = 5.0 * np.log10(np.maximum((1 + SN_ZH)[None, :] * Isn, 1e-30))
    r = SN_M[None, :] - mu
    off = (r * SN_W).sum(axis=1) / SN_W.sum()
    chi_sn = ((r - off[:, None]) ** 2 * SN_W).sum(axis=1)
    # BAO: amplitude A = c/(H0 r_d) free; observables linear in A
    num = np.zeros(n)
    den = np.zeros(n)
    z0 = 0.0
    obs_terms = []
    for zb, dm, edm, dh, edh, rho in BAO:
        lqb = math.log1p(zb)
        ib = min(max(int(np.searchsorted(x, lqb)) - 1, 0), len(x) - 2)
        wb = (lqb - x[ib]) / (x[ib + 1] - x[ib])
        Ib = Ir[:, ib] * (1 - wb) + Ir[:, ib + 1] * wb
        Eb = Er[:, ib] * (1 - wb) + Er[:, ib + 1] * wb
        C = np.array([[edm ** 2, rho * edm * edh], [rho * edm * edh, edh ** 2]])
        Ci = np.linalg.inv(C)
        d = np.array([dm, dh])
        m = np.stack([Ib, 1.0 / Eb], axis=1)                    # (n, 2) per unit A
        num += np.einsum("nj,jk,k->n", m, Ci, d)
        den += np.einsum("nj,jk,nk->n", m, Ci, m)
        obs_terms.append((d, Ci, m))
    zb, dv, edv = BGS
    lqb = math.log1p(zb)
    ib = min(max(int(np.searchsorted(x, lqb)) - 1, 0), len(x) - 2)
    wb = (lqb - x[ib]) / (x[ib + 1] - x[ib])
    Ib = Ir[:, ib] * (1 - wb) + Ir[:, ib + 1] * wb
    Eb = Er[:, ib] * (1 - wb) + Er[:, ib + 1] * wb
    mv = np.cbrt(zb * Ib ** 2 / Eb)
    num += mv * dv / edv ** 2
    den += mv ** 2 / edv ** 2
    A = num / den
    chi_bao = np.zeros(n)
    for d, Ci, m in obs_terms:
        res = d[None, :] - A[:, None] * m
        chi_bao += np.einsum("nj,jk,nk->n", res, Ci, res)
    chi_bao += (dv - A * mv) ** 2 / edv ** 2
    return chi_sn, chi_bao


def lcdm_curves(a_grid, om_list):
    rho = []
    for om in om_list:
        # flat LCDM with matter fraction om at a = 1: rho_L (in units H_ref^2 / 3 * ...) constant; use E^2 = om a^-3 + (1-om) normalised
        # lam/3 = (1 - om) * (OM + OR) / om  so that Omega_m = om after normalisation
        lam3 = (1.0 - om) * (lb.OM + lb.OR) / om
        rho.append(np.full(len(a_grid), lam3))
    return np.array(rho)


def lcdm_reference(a_grid):
    om = np.linspace(0.22, 0.40, 181)
    E, I = curve_to_E_I(lcdm_curves(a_grid, om), a_grid)
    csn, cbao = chi2_from_E_I(E, I, a_grid)
    tot = csn + cbao
    k = int(np.argmin(tot))
    return dict(om=om[k], chi=tot[k], chi_sn=csn[k], chi_bao=cbao[k], om_grid=om, tot=tot)


def score_curves(rc, a_grid, ref_chi, batch=4000):
    """Delta chi^2 (SN + BAO shape) against the best flat LCDM for each row of rc = lambda/3 on a_grid."""
    out = []
    for s in range(0, len(rc), batch):
        E, I = curve_to_E_I(np.asarray(rc[s:s + batch], dtype=np.float64), a_grid)
        csn, cb = chi2_from_E_I(E, I, a_grid)
        out.append(csn + cb - ref_chi)
    return np.concatenate(out) if out else np.array([])
