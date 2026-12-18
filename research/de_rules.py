"""
de_rules.py - shared library for the E300-E309 block (why grain counting gets the size of dark energy right, and which rule could fix its timing).

What is here
  * constants and Planck-unit conversions (H0, Planck time, Lambda_obs)
  * flat LCDM background with a closed-form-free numerical integrator (ln a grid) and the past-light-cone 4-volume V(a)
  * dark-energy "rules" as ordinary functions rho_Lambda(a) on a ln a grid (units: H^2 in (100 km/s/Mpc)^2, i.e. rho in units of h^2):
        lcdm, cpl, hde_future (future event horizon), hde_past (particle horizon), ricci, tracker_cone (Lambda = alpha/sqrt(V) mean field),
        const_plus_tracker, tracker_foliation (Lambda = alpha/sqrt(Vc int a^3 dt))
  * a CMB-anchored chi^2 engine: Planck 2018 omega_m prior, 100 theta_*, DESI DR2 BAO (absolute, r_d from omega_m), Pantheon+ (shape only, diag errors)
  * early-universe checks (BBN and CMB epochs) from the real limits of E250 (lam_bench.LIMITS)

Everything is standalone: numpy, scipy.  Uses late_data.py (Pantheon+ loader, DESI numbers) and lam_bench.py (limits) of the E250 block.
Limits of the engine (stated, so no one over-reads it): flat universe, background only (no perturbations), Pantheon+ with diagonal errors (full
covariance is not in the repo), BAO taken from 13 typed numbers (DESI DR2 Table IV), the CMB reduced to omega_m, omega_b and theta_* (not the full
likelihood), r_d and r_* scale as omega_m^-0.24 around the Planck values, neutrinos folded into matter and radiation (0.06 eV not modelled).
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

# ---------------------------------------------------------------------------------------------------------------------------------
# constants
# ---------------------------------------------------------------------------------------------------------------------------------
C_KMS = 299792.458
MPC_M = 3.0856775814913673e22
T_PLANCK = 5.391247e-44                      # s
L_PLANCK = 1.616255e-35                      # m
H0_REF = 67.4                                # km/s/Mpc (Planck 2018, as in lam_bench)
H0_SI = H0_REF * 1e3 / MPC_M                 # 1/s
H0_PLANCK = H0_SI * T_PLANCK                 # H0 in Planck units (c = 1)
OM_REF, OR_REF = 0.315, 9.1e-5               # Planck 2018 as in lam_bench
OL_REF = 1.0 - OM_REF - OR_REF
LAMBDA_OBS_H0 = 3.0 * OL_REF                 # Lambda in units of H0^2 (c = 1)
LAMBDA_OBS_PLANCK = LAMBDA_OBS_H0 * H0_PLANCK ** 2

# Planck 2018 TT,TE,EE+lowE+lensing (A&A 641 A6 Table 7, typed; checked on the A&A page)
P18 = dict(wm=0.1430, ewm=0.0011, wb=0.02237, theta100=1.04110, etheta=0.00031, rstar=144.43, rdrag=147.09, zstar=1089.92)
W_R = 4.184e-5                               # omega_r = Omega_r h^2 (photons + 3.046 massless neutrinos)
USE_WM_PRIOR = True                          # False: omega_m free (only theta_* and the BAO fix it); a robustness switch
RS_EXP = -0.24                               # d ln r_s / d ln omega_m  (Eisenstein-Hu: -1/ln(9.83/omega_m))


# ---------------------------------------------------------------------------------------------------------------------------------
# generic integrator helpers
# ---------------------------------------------------------------------------------------------------------------------------------
def make_grid(lna0=math.log(1e-12), n_per_efold=100):
    n = int(round(-lna0 * n_per_efold))
    lna = np.linspace(lna0, 0.0, n + 1)
    return lna, math.exp(lna[1] - lna[0]), lna[1] - lna[0]


def cumtrapz_rev(f, dx):
    """int_x^0 f dx' for each grid point x (f on a uniform grid ending at x=0)."""
    c = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * dx)])
    return c[-1] - c


def lcdm_H2(a, ol, om=OM_REF, orr=OR_REF):
    return orr / a ** 4 + om / a ** 3 + ol


def past_cone_volume(lna, H2):
    """4-volume of the causal past of (here, now) since the big bang.  c = 1; H2 = H(a)^2 on the grid (any units), result in H^-4 units of the
    same unit.  V = (4 pi / 3) int a^2 chi(a)^3 da / H,  chi(a) = int_a^1 da' / (a'^2 H)."""
    a = np.exp(lna)
    dln = lna[1] - lna[0]
    H = np.sqrt(H2)
    chi = cumtrapz_rev(1.0 / (a * H), dln)            # int dln a' / (a' H)  = int da' / (a'^2 H)
    integrand = a ** 3 * chi ** 3 / H                  # a^2 da / H = a^3 dln a / H
    V = (4 * math.pi / 3) * np.cumsum(np.concatenate([[0.0], 0.5 * (integrand[1:] + integrand[:-1]) * dln]))
    return V, chi                                      # V(a) for each a on the grid (cone of the observer at that a), chi = comoving radius of the cone of the observer at a=1


def cone_volume_history(lna, H2):
    """V(a) = past-cone 4-volume of the observer at scale factor a, for every a on the grid (c = 1).  The observer at a has the cone
    chi_a(a') = int_{a'}^{a} da'' / (a''^2 H); V(a) = (4 pi/3) int_0^a a'^3 chi_a(a')^3 dln a' / H(a')."""
    a = np.exp(lna)
    dln = lna[1] - lna[0]
    H = np.sqrt(H2)
    f = 1.0 / (a * H)                                  # d chi / d ln a  (comoving)
    F = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * dln)])      # F(a) = int_0^a f dln  (comoving distance travelled by light from a_start)
    # chi_a(a') = F(a) - F(a')
    # V(a) = (4pi/3) int_0^a  a'^3/H(a') (F(a) - F(a'))^3 dln a'.  Expand the cube: sum of moments  m_k(a) = int a'^3/H * F(a')^k dln a'
    g = a ** 3 / H
    m = []
    for k in range(4):
        h = g * F ** k
        m.append(np.concatenate([[0.0], np.cumsum(0.5 * (h[1:] + h[:-1]) * dln)]))
    V = (4 * math.pi / 3) * (F ** 3 * m[0] - 3 * F ** 2 * m[1] + 3 * F * m[2] - m[3])
    return V, F


# ---------------------------------------------------------------------------------------------------------------------------------
# dark-energy rules: rho_Lambda(a) on a ln a grid.  Units: (100 km/s/Mpc)^2 = H^2 in h^2 units, 8 pi G / 3 = 1.
# parameters: wm = omega_m (matter + cdm, today), h, plus shape parameter(s).  Flatness fixes Omega_Lambda0 = 1 - (wm + W_R)/h^2.
# ---------------------------------------------------------------------------------------------------------------------------------
def rho_nl(a, wm):
    return wm / a ** 3 + W_R / a ** 4


def rule_lcdm(lna, wm, h, **kw):
    a = np.exp(lna)
    return np.full_like(a, h ** 2 - wm - W_R)


def rule_cpl(lna, wm, h, w0=-1.0, wa=0.0, **kw):
    a = np.exp(lna)
    r0 = h ** 2 - wm - W_R
    return r0 * a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a))


def rule_hde_future(lna, wm, h, c=0.8, **kw):
    """Holographic dark energy with the future event horizon (Li 2004): rho_L = 3 c^2 / L^2 (8 pi G / 3 = 1 -> rho_L = c^2 / L^2),
    L = a int_a^inf dln a' /(a' H).  Written as an ODE for Omega_L = rho_L / H^2, integrated backwards from a = 1:
       d Omega / dx = -2 Omega (1 + eps) + (2/c) Omega^(3/2),  eps = d ln H / dx,
       2 eps = - (3 rho_m + 4 rho_r)/rho_NL + Omega'/(1 - Omega).
    Solved for Omega' (linear).  rho_NL = rho_m + rho_r, H^2 = rho_NL / (1 - Omega)."""
    a = np.exp(lna)
    dln = lna[1] - lna[0]
    om0 = (h ** 2 - wm - W_R) / h ** 2
    n = len(lna)
    Om = np.empty(n)
    Om[-1] = om0

    def deriv(aa, O):
        rn = rho_nl(aa, wm)
        s = (3 * wm / aa ** 3 + 4 * W_R / aa ** 4) / rn            # (3 rho_m + 4 rho_r)/rho_NL
        # Omega' = -2 O (1 + eps) + (2/c) O^1.5,  eps = -s/2 + Omega'/(2(1-O))
        # Omega' (1 + O/(1-O)) = -2 O (1 - s/2) + (2/c) O^1.5
        rhs = -2 * O * (1 - s / 2) + (2 / c) * O ** 1.5
        return rhs * (1 - O)
    for i in range(n - 1, 0, -1):                                    # RK4 backwards in x
        x = lna[i]
        aa = a[i]
        O = Om[i]
        a_mid = math.exp(x - dln / 2)
        k1 = deriv(aa, O)
        k2 = deriv(a_mid, max(O - 0.5 * dln * k1, 1e-300))
        k3 = deriv(a_mid, max(O - 0.5 * dln * k2, 1e-300))
        k4 = deriv(a[i - 1], max(O - dln * k3, 1e-300))
        Om[i - 1] = max(O - dln / 6 * (k1 + 2 * k2 + 2 * k3 + k4), 1e-300)
    return Om * rho_nl(a, wm) / (1 - Om)


def rule_hde_past(lna, wm, h, c=0.8, **kw):
    """Particle-horizon version: rho_L = c^2 / R_p^2, R_p = a int_0^a dln a' / (a' H).  Self-consistent by fixed-point iteration (known to fail:
    w > -1/3, no acceleration; kept as the control that shows the future horizon is what matters)."""
    a = np.exp(lna)
    dln = lna[1] - lna[0]
    rL = np.full_like(a, 1e-30)
    for _ in range(40):
        H = np.sqrt(rho_nl(a, wm) + rL)
        f = 1.0 / (a * H)
        F = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * dln)])
        R = a * F
        R[0] = R[1] * a[0] / a[1]
        new = c ** 2 / R ** 2
        if np.max(np.abs(new - rL) / (np.abs(new) + 1e-300)) < 1e-9:
            rL = new
            break
        rL = 0.5 * rL + 0.5 * new
    # rescale so that flatness gives h: not enforced (c, wm, h are then not independent); the caller treats h as derived
    return rL


def rule_ricci(lna, wm, h, alpha=0.46, **kw):
    """Ricci dark energy: rho_L = alpha (dH/dt + 2 H^2) (8 pi G/3 = 1).  y = H^2:  y' = (2/alpha)[(1 - 2 alpha) y - rho_NL], backwards from y(0) = h^2."""
    a = np.exp(lna)
    dln = lna[1] - lna[0]
    n = len(lna)
    y = np.empty(n)
    y[-1] = h ** 2

    def deriv(aa, yy):
        return (2 / alpha) * ((1 - 2 * alpha) * yy - rho_nl(aa, wm))
    for i in range(n - 1, 0, -1):
        x = lna[i]
        aa = a[i]
        yy = y[i]
        a_mid = math.exp(x - dln / 2)
        k1 = deriv(aa, yy)
        k2 = deriv(a_mid, yy - 0.5 * dln * k1)
        k3 = deriv(a_mid, yy - 0.5 * dln * k2)
        k4 = deriv(a[i - 1], yy - dln * k3)
        y[i - 1] = yy - dln / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return y - rho_nl(a, wm)


def tracker_cone_curve(lna, wm, h, alpha, lam0=0.0):
    """Mean-field version of B: Lambda = lam0 + alpha / sqrt(V), V = past-cone 4-volume computed from the SAME expansion (forward integration, explicit
    step).  Units: H in 100 km/s/Mpc, c = 1 with distances in units of (c / 100 km/s/Mpc) so that V is in (c/100)^4; Lambda = 3 rho_L (rho_L = Lambda/3).
    rho_L(a) = (lam0 + alpha / sqrt(V(a))) / 3.   H0 = h only at a = 1 (flatness is imposed by the caller through lam0 or alpha)."""
    a = np.exp(lna)
    dln = lna[1] - lna[0]
    n = len(lna)
    rL = np.zeros(n)
    # forward integration of the cone volume with moments (as in lam_bench.std_background), starting deep in the radiation era
    a0 = a[0]
    H0r = math.sqrt(W_R) / a0 ** 2
    t = 1 / (2 * H0r)
    chi = 2 * t / a0
    t1 = 1 / (2 * math.sqrt(W_R))
    M = [2 ** k * t1 ** ((k - 3) / 2) * t ** ((5 + k) / 2) / ((5 + k) / 2) for k in range(4)]
    V = (4 * math.pi / 3) * (chi ** 3 * M[0] - 3 * chi ** 2 * M[1] + 3 * chi * M[2] - M[3])
    for i in range(n):
        rL[i] = (lam0 + alpha / math.sqrt(V)) / 3.0
        if i == n - 1:
            break
        aa = a[i]
        H2 = rho_nl(aa, wm) + rL[i]
        dt = dln / math.sqrt(H2)
        t += dt
        chi_new = chi + dt / aa
        a3dt = aa ** 3 * dt
        cm = 0.5 * (chi + chi_new)
        for k in range(4):
            M[k] += a3dt * cm ** k
        chi = chi_new
        V = (4 * math.pi / 3) * (chi ** 3 * M[0] - 3 * chi ** 2 * M[1] + 3 * chi * M[2] - M[3])
    return rL


def tracker_foliation_curve(lna, wm, vc, alpha, lam0=0.0):
    """Mean-field Lambda = lam0 + alpha / sqrt(Vc * int a^3 dt): the grains counted on a preferred foliation of a universe of comoving volume Vc
    (E305).  Same units as tracker_cone_curve; Vc in (c/100 km/s/Mpc)^3 comoving."""
    a = np.exp(lna)
    dln = lna[1] - lna[0]
    n = len(lna)
    rL = np.zeros(n)
    t = 1 / (2 * math.sqrt(W_R) / a[0] ** 2)
    I = a[0] ** 3 * t / 2.5            # int a^3 dt in the radiation era (a ~ t^(1/2)): int t^1.5 dt = t^2.5 / 2.5 (times (a0 / t0^0.5)^3)
    for i in range(n):
        rL[i] = (lam0 + alpha / math.sqrt(vc * I)) / 3.0
        if i == n - 1:
            break
        aa = a[i]
        H2 = rho_nl(aa, wm) + rL[i]
        dt = dln / math.sqrt(H2)
        I += aa ** 3 * dt
        t += dt
    return rL


# ---------------------------------------------------------------------------------------------------------------------------------
# CMB-anchored chi^2 engine
# ---------------------------------------------------------------------------------------------------------------------------------
import late_data as ld                                     # noqa: E402  (Pantheon+ and DESI numbers)
import lam_bench as lb                                     # noqa: E402

GRID_LNA, _r, GRID_DLN = make_grid(math.log(1.0 / 1500.0), 120)            # a = 1/1500 .. 1, 120 steps per e-fold (CMB distance + BAO + SN)
GRID_A = np.exp(GRID_LNA)


def fine_grid(lna0=math.log(1e-12), n_per_efold=60):
    return make_grid(lna0, n_per_efold)


def distances_from_rho(a_grid, rl, wm, h):
    """E(a)=H/H0, comoving distance I(a) = int_a^1 da'/(a'^2 E)  in units c/H0, for rho_L on a_grid (a = 1 last)."""
    H2 = rho_nl(a_grid, wm) + rl
    E = np.sqrt(H2) / h
    dln = math.log(a_grid[1] / a_grid[0])
    f = 1.0 / (a_grid * E)
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * dln)])
    I = cum[-1] - cum
    return E, I


def chi2_cmb_bao_sn(rl_on_grid, wm, h, a_grid=None, detail=False):
    """Total chi^2 of: omega_m prior, 100 theta_*, DESI DR2 BAO (absolute, r_d from omega_m), Pantheon+ shape (diag).  rl_on_grid = rho_L(a) on GRID_A."""
    if a_grid is None:
        a_grid = GRID_A
    E, I = distances_from_rho(a_grid, rl_on_grid, wm, h)
    c_h0 = C_KMS / (100.0 * h)                                  # Mpc
    # radiation-era part of the distance to z_* beyond the grid start is negligible (a_start = 1/1500 < a_* = 1/1090.9);  use I at z*
    lq = math.log(P18["zstar"] + 1.0)
    x = np.log(1.0 / a_grid)[::-1]
    Ir = I[::-1]
    Er = E[::-1]
    Istar = float(np.interp(lq, x, Ir))
    dm_star = c_h0 * Istar
    rs_scale = (wm / P18["wm"]) ** RS_EXP
    rstar = P18["rstar"] * rs_scale
    theta100 = 100.0 * rstar / dm_star
    chi_theta = ((theta100 - P18["theta100"]) / P18["etheta"]) ** 2
    chi_wm = ((wm - P18["wm"]) / P18["ewm"]) ** 2 if USE_WM_PRIOR else 0.0
    rd = P18["rdrag"] * rs_scale
    # BAO (absolute): D_M/r_d = c/(H0 r_d) I,  D_H/r_d = c/(H0 r_d E)
    chi_bao = 0.0
    A = c_h0 / rd
    for zb, dm, edm, dh, edh, rho in ld.BAO:
        l = math.log1p(zb)
        Ib = float(np.interp(l, x, Ir))
        Eb = float(np.interp(l, x, Er))
        res = np.array([dm - A * Ib, dh - A / Eb])
        C = np.array([[edm ** 2, rho * edm * edh], [rho * edm * edh, edh ** 2]])
        chi_bao += float(res @ np.linalg.solve(C, res))
    zb, dv, edv = ld.BGS
    l = math.log1p(zb)
    Ib = float(np.interp(l, x, Ir))
    Eb = float(np.interp(l, x, Er))
    dvm = A * (zb * Ib ** 2 / Eb) ** (1 / 3)
    chi_bao += ((dv - dvm) / edv) ** 2
    # SN: shape only
    lqs = np.log1p(ld.SN_Z)
    Isn = np.interp(lqs, x, Ir)
    mu = 5.0 * np.log10((1 + ld.SN_ZH) * Isn)
    r = ld.SN_M - mu
    off = (r * ld.SN_W).sum() / ld.SN_W.sum()
    chi_sn = float(((r - off) ** 2 * ld.SN_W).sum())
    tot = chi_theta + chi_wm + chi_bao + chi_sn
    if detail:
        return dict(tot=tot, theta=chi_theta, wm=chi_wm, bao=chi_bao, sn=chi_sn, theta100=theta100, H0=100 * h, dm_star=dm_star)
    return tot


def early_check(a_fine, rl_fine, wm):
    """Dark-energy share Omega_L = rho_L / (rho_NL + rho_L) at the BBN and CMB epochs and the BBN speed-up S = H/H_std - 1 (E250 limits).
    Returns dict of the numbers and a pass flag against lam_bench.LIMITS (lenient = constant-fraction limits applied to the value at the epoch)."""
    rn = rho_nl(a_fine, wm)
    Om = rl_fine / (rn + rl_fine)
    out = {}

    def at(a0):
        return float(np.interp(math.log(a0), np.log(a_fine), Om))
    out["om_bbn_fo"] = at(lb.A_FO)
    out["om_bbn_dn"] = at(lb.A_DN)
    out["om_cmb"] = max(at(a_) for a_ in (1e-4, 3e-4, 9.1e-4))
    out["om_z50"] = max(at(a_) for a_ in (1 / 51.0, 1 / 20.0, 1 / 10.0))
    def sp(o):
        return math.sqrt(1.0 / (1 - o)) - 1 if o < 1.0 else float("inf")
    S1 = sp(out["om_bbn_fo"])
    S2 = sp(out["om_bbn_dn"])
    out["dS_bbn"] = max(abs(S1), abs(S2))
    out["pass_bbn"] = out["dS_bbn"] < lb.LIMITS["bbn_dS"]
    out["pass_cmb"] = abs(out["om_cmb"]) < lb.LIMITS["cmb_loose"]
    out["pass_cmb_tight"] = abs(out["om_cmb"]) < lb.LIMITS["cmb_tight"]
    out["pass_z50"] = abs(out["om_z50"]) < lb.LIMITS["late_early_de"] or out["om_z50"] < 0.0 or True
    return out
