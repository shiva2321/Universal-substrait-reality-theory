"""
lam_bench.py - shared helpers for the E250-E259 block (version B dark-energy dynamics, scripts r255-r259).

Same model and units as r146/r187 (E140/E182): c = 1, H_ref = 67.4 km/s/Mpc = 1, Omega_m = 0.315, Omega_r = 9.1e-5 (Planck 2018),
Lambda = alpha S / V with S a Wiener process in V (V = 4-volume of the causal past, the moment formula of r187), closed by the first
Friedmann equation H^2 = Omega_r/a^4 + Omega_m/a^3 + lambda/3.

What this module adds to r187
  * the standard (lambda = 0) background on a fine ln a grid, with V(a)                         -> std_background()
  * the exact amplitude profile sigma(a): Lambda/(3 H_std^2) = sigma(a) N(u), N a unit Ornstein-Uhlenbeck process in u = ln V,
    rate 1/2 (proved in E182)                                                                   -> sigma_profile()
  * real early-universe limits (typed from the literature, each with its source in the comment) -> LIMITS
  * numba kernels: exact OU early path with the BBN / CMB observables, and the late full-feedback simulation from a_s = 0.01.
Everything is standalone: numpy, scipy, numba, matplotlib.
"""
import math

import numpy as np
from numba import njit, prange

OM, OR = 0.315, 9.1e-5
A_REC = 9.1e-4                      # recombination (z = 1100)
A_START = 5e-11                     # start of all runs (T ~ 3 MeV)
# BBN window: weak freeze-out T = 0.8 MeV and deuterium bottleneck T = 0.07 MeV.  a = (T0/T)(g_s0/g_s)^(1/3), T0 = 2.348e-4 eV,
# g_s = 10.75 at 0.8 MeV and 3.91 at 0.07 MeV (e+- gone).
A_FO = 2.348e-4 * (3.91 / 10.75) ** (1 / 3) / 0.8e6
A_DN = 2.348e-4 / 0.07e6

# ---- real limits (typed from the literature; see E250 for sources) ------------------------------------------------------------
LIMITS = dict(
    # BBN: N_eff = 2.99 +- 0.17 (Planck, quoted in arXiv:2407.03508), BBN-only fits give N_eff ~ 2.9 +- 0.15 [typed].  One neutrino species
    # is 0.163 of the radiation at 1 MeV, so |Delta N_eff| < 0.3 (2 sigma) is |delta rho / rho_r| < 0.05, i.e. |S - 1| < 0.025 with S = H/H_std.
    bbn_dS=0.025,
    bbn_om=0.05,
    # CMB: constant-fraction early dark energy Omega_e < 0.0087 (Planck 2015 TT+lowP+lensing+WL, Table 3 of arXiv:1502.01590),
    # < 0.0036 for TT,TE,EE+lowP+BSH (same table).  Early dark energy active only at z < 50: below ~2 % (same paper).
    cmb_loose=0.0087, cmb_tight=0.0036, late_early_de=0.02,
)


def std_background(n_per_efold=108, lna0=math.log(A_START)):
    """Deterministic lambda = 0 background on a uniform ln a grid (same integrator as r187, finer step).
    Returns dict of arrays: lna, a, t, H2, V."""
    n = int(round(-lna0 * n_per_efold))
    lnas = np.linspace(lna0, 0.0, n + 1)
    dln = lnas[1] - lnas[0]
    a0 = math.exp(lna0)
    H0r = math.sqrt(OR) / a0 ** 2
    t = 1 / (2 * H0r)
    chi = 2 * t / a0
    t1 = 1 / (2 * math.sqrt(OR))
    M = [2 ** k * t1 ** ((k - 3) / 2) * t ** ((5 + k) / 2) / ((5 + k) / 2) for k in range(4)]
    V = (4 * math.pi / 3) * (chi ** 3 * M[0] - 3 * chi ** 2 * M[1] + 3 * chi * M[2] - M[3])
    out = dict(lna=lnas, t=np.zeros(n + 1), chi=np.zeros(n + 1), V=np.zeros(n + 1), H2=np.zeros(n + 1), M=np.zeros((4, n + 1)))
    for i, lna in enumerate(lnas):
        a = math.exp(lna)
        H2 = OR / a ** 4 + OM / a ** 3
        out["t"][i], out["chi"][i], out["V"][i], out["H2"][i] = t, chi, V, H2
        out["M"][:, i] = M
        if i == n:
            break
        dt = dln / math.sqrt(H2)
        t += dt
        chi_new = chi + dt / a
        a3dt = a ** 3 * dt
        cm = 0.5 * (chi + chi_new)
        for k in range(4):
            M[k] += a3dt * cm ** k
        chi = chi_new
        V = (4 * math.pi / 3) * (chi ** 3 * M[0] - 3 * chi ** 2 * M[1] + 3 * chi * M[2] - M[3])
    out["a"] = np.exp(lnas)
    out["dln"] = dln
    return out


def sigma_profile(bg, alpha):
    """sigma(a) such that Lambda_tilde = lambda / (3 H_std^2) = sigma(a) N(u), N a unit OU process in u = ln V (rate 1/2)."""
    return alpha / (3.0 * bg["H2"] * np.sqrt(bg["V"]))


def cmb_weights(bg, ia0, ia1):
    """Weights of ln a in the sound-horizon integral: dr_s = c_s dln a / (a H_std), c_s = 1/sqrt(3 (1 + R)), R = 705 a (omega_b = 0.02237)."""
    a = bg["a"][ia0:ia1 + 1]
    H = np.sqrt(bg["H2"][ia0:ia1 + 1])
    R = 705.0 * a
    return 1.0 / (np.sqrt(3.0 * (1.0 + R)) * a * H)


# ----------------------------------------------------------------------------------------------------------------------------
# Exact OU segment kernel (a window of the radiation / matter era in which the closure feedback is negligible)
# ----------------------------------------------------------------------------------------------------------------------------
@njit(parallel=True, cache=True)
def ou_segment(ntask, per_task, seed, sig, rho, sdn, w, mode, ifo, idn, ythr, sthr, othr):
    """One window of the exact OU process: L[k] = sig[k] N[k] (N unit stationary OU, one-step correlation rho[k]).
    mode 0 (BBN)  : y = |mean_k S - 1|  with S = sqrt(1 + L)               (uniform weights w)
    mode 1 (CMB)  : y = |sum_k w_k (1/S - 1)| / sum_k w_k
    sup = max_k |Omega_k|, Omega = L/(1 + L);  a sample with L <= -0.99 anywhere is dead (counts as a fail).
    Returns cy[iy, is] = #{y < ythr[iy] and sup < sthr[is]},  cy_any[iy] = #{y < ythr[iy]}, co[io] = #{max(|Om(ifo)|, |Om(idn)|) < othr[io]}."""
    ng = sig.shape[0]
    ny, ns, no = ythr.shape[0], sthr.shape[0], othr.shape[0]
    cy = np.zeros((ntask, ny, ns), dtype=np.int64)
    cany = np.zeros((ntask, ny), dtype=np.int64)
    co = np.zeros((ntask, no), dtype=np.int64)
    wsum = 0.0
    for k in range(ng):
        wsum += w[k]
    for task in prange(ntask):
        np.random.seed(seed + task)
        for s in range(per_task):
            nn = np.random.normal()
            dead = False
            acc = 0.0
            sup = 0.0
            om_a = 0.0
            om_b = 0.0
            for k in range(ng):
                if k > 0:
                    nn = rho[k - 1] * nn + sdn[k - 1] * np.random.normal()
                L = sig[k] * nn
                if L <= -0.99:
                    dead = True
                    break
                S = math.sqrt(1.0 + L)
                Om = L / (1.0 + L)
                if mode == 0:
                    acc += w[k] * (S - 1.0)
                else:
                    acc += w[k] * (1.0 / S - 1.0)
                if abs(Om) > sup:
                    sup = abs(Om)
                if k == ifo:
                    om_a = abs(Om)
                if k == idn:
                    om_b = abs(Om)
            if dead:
                continue
            y = abs(acc / wsum)
            for iy in range(ny):
                if y < ythr[iy]:
                    cany[task, iy] += 1
                    for is_ in range(ns):
                        if sup < sthr[is_]:
                            cy[task, iy, is_] += 1
            m = max(om_a, om_b)
            for io in range(no):
                if m < othr[io]:
                    co[task, io] += 1
    return cy.sum(axis=0), cany.sum(axis=0), co.sum(axis=0)


def make_segment(bg, a0, a1, per_efold=16):
    """Grid on [a0, a1] with per_efold points per e-fold; returns sig(alpha=1), rho, sdn, lna, and the grid index of every a."""
    lna = np.linspace(math.log(a0), math.log(a1), int(round(per_efold * math.log(a1 / a0))) + 1)
    lnV = np.interp(lna, bg["lna"], np.log(bg["V"]))
    H2 = np.exp(np.interp(lna, bg["lna"], np.log(bg["H2"])))
    sig1 = 1.0 / (3.0 * H2 * np.exp(0.5 * lnV))
    du = np.diff(lnV)
    rho = np.exp(-du / 2)
    return dict(lna=lna, a=np.exp(lna), sig1=sig1, rho=rho, sdn=np.sqrt(1 - rho ** 2), dlna=lna[1] - lna[0], H2=H2)


# ----------------------------------------------------------------------------------------------------------------------------
# Full-feedback simulation kernel (r187 model, one history per loop, any start point)
# ----------------------------------------------------------------------------------------------------------------------------
NCOL = 16


@njit(parallel=True, cache=True)
def full_run(ntask, per_task, seed, alpha, lna_start, dln, nsteps, st0,
             i_today, iz, ib0, ib1, ifo, idn, ic0, ic1, wc, im0, im1, out):
    """Full-feedback histories from the standard state st0 = (t, chi, M0, M1, M2, M3, V) at ln a = lna_start, nsteps steps of dln.
    out[h, :] =
      0 alive, 1 Omega_today, 2..6 rho_Lambda/3 at the z index list iz (5 entries), 7 BBN mean S, 8 BBN sup|Om|, 9 |Om(a_fo)|, 10 |Om(a_dn)|,
      11 CMB sum w(1/S-1)/sum w, 12 CMB sup|Om|, 13 matter-era mean Om, 14 matter-era sup|Om|, 15 spare."""
    for task in prange(ntask):
        np.random.seed(seed + task)
        for s in range(per_task):
            h = task * per_task + s
            t = st0[0]
            chi = st0[1]
            M0 = st0[2]
            M1 = st0[3]
            M2 = st0[4]
            M3 = st0[5]
            V = st0[6]
            S = math.sqrt(V) * np.random.normal()
            lam = alpha * S / V
            alive = True
            sb = 0.0
            nb = 0
            supb = 0.0
            sc = 0.0
            wcs = 0.0
            supc = 0.0
            sm = 0.0
            nm = 0
            supm = 0.0
            for i in range(nsteps + 1):
                lna = lna_start + i * dln
                a = math.exp(lna)
                H2 = OR / a ** 4 + OM / a ** 3 + lam / 3.0
                if H2 <= 0:
                    alive = False
                    break
                Om = (lam / 3.0) / H2
                if i >= ib0 and i <= ib1:
                    sb += math.sqrt(H2 / (OR / a ** 4 + OM / a ** 3))
                    nb += 1
                    if abs(Om) > supb:
                        supb = abs(Om)
                if i == ifo:
                    out[h, 9] = abs(Om)
                if i == idn:
                    out[h, 10] = abs(Om)
                if i >= ic0 and i <= ic1:
                    S_ = math.sqrt(H2 / (OR / a ** 4 + OM / a ** 3))
                    sc += wc[i - ic0] * (1.0 / S_ - 1.0)
                    wcs += wc[i - ic0]
                    if abs(Om) > supc:
                        supc = abs(Om)
                if i >= im0 and i <= im1:
                    sm += Om
                    nm += 1
                    if abs(Om) > supm:
                        supm = abs(Om)
                for j in range(5):
                    if i == iz[j]:
                        out[h, 2 + j] = lam / 3.0
                if i == i_today:
                    out[h, 1] = Om
                    break
                H = math.sqrt(H2)
                dt = dln / H
                t += dt
                chi_new = chi + dt / a
                a3dt = a ** 3 * dt
                cm = 0.5 * (chi + chi_new)
                M0 += a3dt
                M1 += a3dt * cm
                M2 += a3dt * cm * cm
                M3 += a3dt * cm * cm * cm
                chi = chi_new
                Vn = (4 * math.pi / 3) * (chi ** 3 * M0 - 3 * chi ** 2 * M1 + 3 * chi * M2 - M3)
                dV = Vn - V
                if dV < 0:
                    dV = 0.0
                S += math.sqrt(dV) * np.random.normal()
                V = Vn if Vn > 1e-300 else 1e-300
                lam = alpha * S / V
            out[h, 0] = 1.0 if alive else 0.0
            if nb > 0:
                out[h, 7] = sb / nb
                out[h, 8] = supb
            if wcs > 0:
                out[h, 11] = sc / wcs
                out[h, 12] = supc
            if nm > 0:
                out[h, 13] = sm / nm
                out[h, 14] = supm


# ----------------------------------------------------------------------------------------------------------------------------
# Early path kernel: exact OU from A_START to a_s with survival (H^2 > 0) by Brownian-bridge crossing correction
# ----------------------------------------------------------------------------------------------------------------------------
@njit(parallel=True, cache=True)
def early_path(ntask, per_task, seed, alpha, sig1, rho, sdn, du, ib0, ib1, ifo, idn, ic0, ic1, wc, early_exit):
    """One exact OU path per sample on a coarse grid; L[k] = alpha sig1[k] N[k]; dead when L <= -1 (H^2 <= 0), detected on the grid and between
    grid points with the Brownian-bridge crossing probability exp(-2 d_k d_{k+1} / du_k) (d = N + 1/(alpha sig1)).
    Returns counts[mask] with bits: 1 BBN strict (|Om|<0.05 at a_fo and a_dn), 2 BBN avg (|<S>-1|<0.025), 4 BBN sup (|Om|<0.05 on the window),
    8 CMB loose (|y|<0.00435), 16 CMB tight (|y|<0.0018), 32 CMB sup (|Om|<0.05), 64 alive to the end of the path."""
    ng = sig1.shape[0]
    counts = np.zeros((ntask, 128), dtype=np.int64)
    wsum = 0.0
    for k in range(ic1 - ic0 + 1):
        wsum += wc[k]
    nbb = ib1 - ib0 + 1
    for task in prange(ntask):
        np.random.seed(seed + task)
        for s in range(per_task):
            nn = np.random.normal()
            xc_prev = 1.0 / (alpha * sig1[0])
            dead = nn <= -xc_prev
            sb = 0.0
            supb = 0.0
            om_fo = 0.0
            om_dn = 0.0
            yc = 0.0
            supc = 0.0
            mask = 0
            if not dead:
                for k in range(ng):
                    xc = 1.0 / (alpha * sig1[k])
                    if k > 0:
                        n_prev = nn
                        nn = rho[k - 1] * nn + sdn[k - 1] * np.random.normal()
                        if nn <= -xc:
                            dead = True
                            break
                        dprev = n_prev + xc_prev
                        dnow = nn + xc
                        if np.random.random() < math.exp(-2.0 * dprev * dnow / du[k - 1]):
                            dead = True
                            break
                    xc_prev = xc
                    L = alpha * sig1[k] * nn
                    if k >= ib0 and k <= ib1:
                        Om = L / (1.0 + L)
                        sb += math.sqrt(1.0 + L)
                        if abs(Om) > supb:
                            supb = abs(Om)
                        if k == ifo:
                            om_fo = abs(Om)
                        if k == idn:
                            om_dn = abs(Om)
                        if k == ib1:
                            m = 0
                            if om_fo < 0.05 and om_dn < 0.05:
                                m |= 1
                            if abs(sb / nbb - 1.0) < 0.025:
                                m |= 2
                            if supb < 0.05:
                                m |= 4
                            mask |= m
                            if early_exit and m == 0:
                                dead = True
                                break
                    if k >= ic0 and k <= ic1:
                        Om = L / (1.0 + L)
                        yc += wc[k - ic0] * (1.0 / math.sqrt(1.0 + L) - 1.0)
                        if abs(Om) > supc:
                            supc = abs(Om)
                        if k == ic1:
                            y = abs(yc / wsum)
                            m = 0
                            if y < 0.00435:
                                m |= 8
                            if y < 0.0018:
                                m |= 16
                            if supc < 0.05:
                                m |= 32
                            mask |= m
                            if early_exit and m == 0:
                                dead = True
                                break
            if not dead:
                mask |= 64
            counts[task, mask] += 1
    return counts.sum(axis=0)


def early_grid(bg, a_end=0.01, per_efold=16):
    """Coarse grid from A_START to a_end and the index sets for the BBN and CMB windows."""
    seg = make_segment(bg, A_START, a_end, per_efold)
    lna = seg["lna"]
    idx = lambda a: int(np.argmin(np.abs(lna - math.log(a))))
    lnV = np.interp(lna, bg["lna"], np.log(bg["V"]))
    seg.update(du=np.diff(lnV), ib0=idx(A_FO), ib1=idx(A_DN), ifo=idx(A_FO), idn=idx(A_DN), ic0=idx(1e-5), ic1=idx(A_REC))
    seg["wc"] = cmb_weights({"a": seg["a"], "H2": seg["H2"]}, seg["ic0"], seg["ic1"])
    return seg


# ----------------------------------------------------------------------------------------------------------------------------
# Two-stage exact pipeline (full feedback): stage 1 = early universe with early exit, stage 2 = late universe from the stored states
# ----------------------------------------------------------------------------------------------------------------------------
@njit(parallel=True, cache=True)
def stage1_run(ntask, per_task, seed, alpha, lna_start, dln, nsteps, st0, ib0, ib1, ifo, idn, ic0, ic1, wc, mask_out, state_out, use_exit,
               gain, lam0, nfac):
    """Full-feedback early universe from lna_start for nsteps steps (to a_s).  mask bits as early_path (1,2,4 BBN; 8,16,32 CMB; 64 alive to a_s).
    Exits as soon as no BBN bit (at the end of the BBN window) or no CMB bit (end of CMB window) is set.  state_out[h] = t, chi, M0..M3, V, S.
    Variants: gain[i] multiplies the noise increment at step i (1 = the model); lam0 is a constant Lambda added to alpha S / V; nfac[i] multiplies the
    Lambda seen by the CMB-window tests only (Das et al.'s recombination 'notch': 1 - exp(-((z - 1100)/dz)^2 / 2))."""
    nbb = ib1 - ib0 + 1
    wsum = 0.0
    for k in range(ic1 - ic0 + 1):
        wsum += wc[k]
    for task in prange(ntask):
        np.random.seed(seed + task)
        for s in range(per_task):
            h = task * per_task + s
            t = st0[0]
            chi = st0[1]
            M0 = st0[2]
            M1 = st0[3]
            M2 = st0[4]
            M3 = st0[5]
            V = st0[6]
            S = math.sqrt(V) * np.random.normal()
            lam = alpha * abs(S) / V + lam0
            sb = 0.0
            supb = 0.0
            om_fo = 0.0
            om_dn = 0.0
            yc = 0.0
            supc = 0.0
            mask = 0
            dead = False
            for i in range(nsteps + 1):
                lna = lna_start + i * dln
                a = math.exp(lna)
                Hs2 = OR / a ** 4 + OM / a ** 3
                H2 = Hs2 + lam / 3.0
                if H2 <= 0:
                    dead = True
                    break
                Om = (lam / 3.0) / H2
                if i >= ib0 and i <= ib1:
                    sb += math.sqrt(H2 / Hs2)
                    if abs(Om) > supb:
                        supb = abs(Om)
                    if i == ifo:
                        om_fo = abs(Om)
                    if i == idn:
                        om_dn = abs(Om)
                    if i == ib1:
                        m = 0
                        if om_fo < 0.05 and om_dn < 0.05:
                            m |= 1
                        if abs(sb / nbb - 1.0) < 0.025:
                            m |= 2
                        if supb < 0.05:
                            m |= 4
                        if m == 0 and use_exit:
                            dead = True
                            break
                        mask |= m
                if i >= ic0 and i <= ic1:
                    Ln = nfac[i] * lam / (3.0 * Hs2)
                    if Ln <= -0.99:
                        dead = True
                        break
                    yc += wc[i - ic0] * (1.0 / math.sqrt(1.0 + Ln) - 1.0)
                    Omn = Ln / (1.0 + Ln)
                    if abs(Omn) > supc:
                        supc = abs(Omn)
                    if i == ic1:
                        y = abs(yc / wsum)
                        m = 0
                        if y < 0.00435:
                            m |= 8
                        if y < 0.0018:
                            m |= 16
                        if supc < 0.05:
                            m |= 32
                        if m == 0 and use_exit:
                            dead = True
                            break
                        mask |= m
                if i == nsteps:
                    break
                H = math.sqrt(H2)
                dt = dln / H
                t += dt
                chi_new = chi + dt / a
                a3dt = a ** 3 * dt
                cm = 0.5 * (chi + chi_new)
                M0 += a3dt
                M1 += a3dt * cm
                M2 += a3dt * cm * cm
                M3 += a3dt * cm * cm * cm
                chi = chi_new
                Vn = (4 * math.pi / 3) * (chi ** 3 * M0 - 3 * chi ** 2 * M1 + 3 * chi * M2 - M3)
                dV = Vn - V
                if dV < 0:
                    dV = 0.0
                S += gain[i] * math.sqrt(dV) * np.random.normal()
                V = Vn if Vn > 1e-300 else 1e-300
                lam = alpha * abs(S) / V + lam0
            if dead:
                mask_out[h] = 0
            else:
                mask_out[h] = mask | 64
                state_out[h, 0] = t
                state_out[h, 1] = chi
                state_out[h, 2] = M0
                state_out[h, 3] = M1
                state_out[h, 4] = M2
                state_out[h, 5] = M3
                state_out[h, 6] = V
                state_out[h, 7] = S


@njit(parallel=True, cache=True)
def late_run(nst, reps, seed, alpha, lna_start, dln, nsteps, states, iz, im0, im1, out, gain, lam0):
    """Late universe from stored states (t, chi, M0..M3, V, S) at lna_start.  out[j*reps + r, :] =
    0 alive, 1 Omega_today, 2..6 rho_Lambda/3 at the 5 indices iz, 7 matter-era mean Omega, 8 matter-era sup |Omega|.
    gain[i] scales the increment of S at step i (1 = the model); lam0 is a constant Lambda added to alpha S / V."""
    for j in prange(nst):
        np.random.seed(seed + j)
        for r in range(reps):
            h = j * reps + r
            t = states[j, 0]
            chi = states[j, 1]
            M0 = states[j, 2]
            M1 = states[j, 3]
            M2 = states[j, 4]
            M3 = states[j, 5]
            V = states[j, 6]
            S = states[j, 7]
            lam = alpha * abs(S) / V + lam0
            alive = True
            sm = 0.0
            nm = 0
            supm = 0.0
            for i in range(nsteps + 1):
                lna = lna_start + i * dln
                a = math.exp(lna)
                H2 = OR / a ** 4 + OM / a ** 3 + lam / 3.0
                if H2 <= 0:
                    alive = False
                    break
                Om = (lam / 3.0) / H2
                if i >= im0 and i <= im1:
                    sm += Om
                    nm += 1
                    if abs(Om) > supm:
                        supm = abs(Om)
                for q in range(5):
                    if i == iz[q]:
                        out[h, 2 + q] = lam / 3.0
                if i == nsteps:
                    out[h, 1] = Om
                    out[h, 9] = lam / 3.0
                    break
                H = math.sqrt(H2)
                dt = dln / H
                t += dt
                chi_new = chi + dt / a
                a3dt = a ** 3 * dt
                cm = 0.5 * (chi + chi_new)
                M0 += a3dt
                M1 += a3dt * cm
                M2 += a3dt * cm * cm
                M3 += a3dt * cm * cm * cm
                chi = chi_new
                Vn = (4 * math.pi / 3) * (chi ** 3 * M0 - 3 * chi ** 2 * M1 + 3 * chi * M2 - M3)
                dV = Vn - V
                if dV < 0:
                    dV = 0.0
                S += gain[i] * math.sqrt(dV) * np.random.normal()
                V = Vn if Vn > 1e-300 else 1e-300
                lam = alpha * abs(S) / V + lam0
            out[h, 0] = 1.0 if alive else 0.0
            if nm > 0:
                out[h, 7] = sm / nm
                out[h, 8] = supm


Z_SHAPE = np.array([0.25, 0.5, 1.0, 1.5, 2.0])
LEVELS = {            # name: (BBN bits, CMB bits)
    "L1 lenient (BBN averaged, CMB loose)": (2, 8),
    "L1b (BBN averaged, CMB tight)": (2, 16),
    "L2 medium (BBN two epochs, CMB tight)": (1, 16),
    "L3 strict (|Omega|<0.05 at every epoch of both windows)": (4, 32),
}


def late_flags(out):
    """Pass flags from late_run output rows: dict of boolean arrays."""
    alive = out[:, 0] > 0
    om = out[:, 1]
    rho0 = out[:, 9]
    today = alive & (om > 0.65) & (om < 0.72)
    with np.errstate(divide="ignore", invalid="ignore"):
        ratio = out[:, 2:7] / rho0[:, None]
    sh30 = np.all(np.abs(ratio[:, :4] - 1) < 0.3, axis=1)
    sh50 = np.all(np.abs(ratio[:, :4] - 1) < 0.5, axis=1)
    ede3 = np.abs(out[:, 7]) < LIMITS["late_early_de"]
    return dict(alive=alive, today=today, sh30=sh30, sh50=sh50, ede3=ede3, ratio=ratio)


def late_index_sets(bg, a_s):
    lna = bg["lna"]
    idx = lambda a: int(np.argmin(np.abs(lna - math.log(a))))
    k_s = idx(a_s)
    iz = np.array([idx(1.0 / (1.0 + z)) - k_s for z in Z_SHAPE])
    return dict(k_s=k_s, nsteps=len(lna) - 1 - k_s, iz=iz, im0=idx(0.02) - k_s, im1=idx(0.1) - k_s)


@njit(parallel=True, cache=True)
def late_curve_run(nst, reps, seed, alpha, lna_start, dln, nsteps, states, ncur, curve, today, alive_out, gain, lam0, im0, im1, med):
    """As late_run, but records rho_L = lambda/3 at each of the last ncur steps (the last one is a = 1) into curve[h, :] (float32),
    Omega_L today into today[h], the alive flag into alive_out[h], and the mean and sup of |Omega_L| over steps im0..im1 into med[h, 0:2]."""
    c0 = nsteps - ncur + 1
    for j in prange(nst):
        np.random.seed(seed + j)
        for r in range(reps):
            h = j * reps + r
            t = states[j, 0]
            chi = states[j, 1]
            M0 = states[j, 2]
            M1 = states[j, 3]
            M2 = states[j, 4]
            M3 = states[j, 5]
            V = states[j, 6]
            S = states[j, 7]
            lam = alpha * abs(S) / V + lam0
            alive = True
            sm = 0.0
            nm = 0
            supm = 0.0
            for i in range(nsteps + 1):
                lna = lna_start + i * dln
                a = math.exp(lna)
                H2 = OR / a ** 4 + OM / a ** 3 + lam / 3.0
                if H2 <= 0:
                    alive = False
                    break
                if i >= im0 and i <= im1:
                    Om_ = (lam / 3.0) / H2
                    sm += Om_
                    nm += 1
                    if abs(Om_) > supm:
                        supm = abs(Om_)
                if i >= c0:
                    curve[h, i - c0] = lam / 3.0
                if i == nsteps:
                    today[h] = (lam / 3.0) / H2
                    break
                H = math.sqrt(H2)
                dt = dln / H
                t += dt
                chi_new = chi + dt / a
                a3dt = a ** 3 * dt
                cm = 0.5 * (chi + chi_new)
                M0 += a3dt
                M1 += a3dt * cm
                M2 += a3dt * cm * cm
                M3 += a3dt * cm * cm * cm
                chi = chi_new
                Vn = (4 * math.pi / 3) * (chi ** 3 * M0 - 3 * chi ** 2 * M1 + 3 * chi * M2 - M3)
                dV = Vn - V
                if dV < 0:
                    dV = 0.0
                S += gain[i] * math.sqrt(dV) * np.random.normal()
                V = Vn if Vn > 1e-300 else 1e-300
                lam = alpha * abs(S) / V + lam0
            alive_out[h] = 1.0 if alive else 0.0
            if nm > 0:
                med[h, 0] = sm / nm
                med[h, 1] = supm
