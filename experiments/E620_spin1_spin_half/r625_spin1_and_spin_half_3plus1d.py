"""
E620 / r625: Spin-1 Gauge Field (Photon/Maxwell) & Spin-1/2 Dirac Fermion on a 3+1D Causal Set (CUDA GPU).

Tests over 20 independent Poisson sprinklings (T=6.0, R0=13.5, rho=1, V~31,472 pts):
  Part A (Controls):
    1. Continuum d_mu J^mu = 0 and Lorenz gauge d_mu A_ref^mu ~ 0 check via 3D retarded quadrature.
    2. m = 0 Weyl/Dirac exactness (s^2 < 1e-12, helicity drift = 0).
    3. Ensemble-mean unbiasedness of A_cs^mu vs A_ref^mu.
    4. Exact 1st-order dipole kernel S_R^(0) mean check (E[sum W_1(n) dt] = t) for bare n<=1 and eps=0.25.
  Part B (Spin-1 Photon / Maxwell Field):
    - Conserved 4-current J^mu = d_nu P^{nu mu} (P^{03} = M_z).
    - Measures s^2(A^mu), Lorenz gauge violation L_gauge = |k . A|^2 / (|k|^2 |A|^2) in radiation zone,
      derivative-coupled physical field error s^2(E, B) vs probe scale L_probe in {1.0, 1.5, 2.5, 3.5},
      and photon pulse light-cone arrival speed.
  Part C (Spin-1/2 Dirac Fermion):
    - Route 1 (2nd-order positive-weight propagator): 4-component positive-helicity 3D Dirac packet
      (m in {0, 0.05, 0.10, 0.20}), measuring s^2(psi), m-exponent, helicity fidelity, and v_f/c.
    - Route 2 (1st-order delta'(s^2) causal-set Dirac propagator): tests bare (n<=1) and smeared (eps=0.25, 0.10)
      dipole kernel W_1(n) for E82-like alternating-sign instability / UV noise blow-up.
"""
import json
import math
import os
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
EXP_ROOT = os.path.dirname(HERE)
ROOT = os.path.dirname(EXP_ROOT)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "research"))
sys.path.insert(0, os.path.join(EXP_ROOT, "E610_causal_set_3plus1d"))
from lab import INK, INK_2, MUTED, S1, S2, S3, style  # noqa: E402
from r615_causal_set_3plus1d import (  # noqa: E402
    A_N,
    DEVICE,
    build_slab_propagators,
    sprinkle_frustum,
)


def build_layered_edges_fp16(t_np, x_np, max_ns=40, chunk=2048):
    """Exact fp16 Tensor-Core interval counting (integers exact up to 2048 >> max_ns)."""
    N = len(t_np)
    t_g = torch.from_numpy(t_np).to(DEVICE)
    x_g = torch.from_numpy(x_np).to(DEVICE)
    C = torch.zeros((N, N), dtype=torch.float16, device=DEVICE)
    for i0 in range(0, N, chunk):
        i1 = min(i0 + chunk, N)
        dt = t_g[i0:i1, None] - t_g[None, :]
        dx = x_g[i0:i1, None, :] - x_g[None, :, :]
        dist2 = (dx * dx).sum(dim=-1)
        C[i0:i1] = ((dt > 0.0) & ((dt * dt) > dist2)).to(torch.float16)

    rows_list, cols_list, nls_list = [], [], []
    for i0 in range(0, N, chunk):
        i1 = min(i0 + chunk, N)
        C_sub = C[i0:i1]
        I_sub = C_sub @ C
        mask = (C_sub > 0.5) & (I_sub <= float(max_ns) + 0.1)
        r_idx, c_idx = torch.nonzero(mask, as_tuple=True)
        rows_list.append((r_idx + i0).to(torch.int32))
        cols_list.append(c_idx.to(torch.int32))
        nls_list.append(torch.round(I_sub[r_idx, c_idx]).to(torch.int16))
    del C
    torch.cuda.empty_cache()
    return t_g, x_g, torch.cat(rows_list), torch.cat(cols_list), torch.cat(nls_list)


def evolve_causal_batch(phi0_mat, K_csr, slab_bounds, m2, n_picard=5):
    """Batched slab-by-slab solve for (B, N) spinor components simultaneously on GPU."""
    B, N = phi0_mat.shape
    phi = phi0_mat.clone()
    rhs = torch.zeros_like(phi0_mat)
    crow = K_csr.crow_indices()
    ccol = K_csr.col_indices()
    cval = K_csr.values()
    crows = crow.cpu().numpy()

    for lo, hi in slab_bounds:
        if lo == hi:
            continue
        es, ee = int(crows[lo]), int(crows[hi])
        if es == ee:
            rhs[:, lo:hi] = m2 * phi[:, lo:hi]
            continue
        rl = crow[lo + 1 : hi + 1] - crow[lo:hi]
        r_loc = torch.repeat_interleave(torch.arange(hi - lo, device=DEVICE), rl)
        c_loc = ccol[es:ee]
        v_loc = cval[es:ee]
        ip = c_loc < lo
        base = phi0_mat[:, lo:hi].clone()
        if torch.any(ip):
            # (B, E_past)
            contrib = rhs[:, c_loc[ip]] * v_loc[ip][None, :]
            base.index_add_(1, r_loc[ip], -contrib)
        if not torch.any(~ip):
            phi[:, lo:hi] = base
            rhs[:, lo:hi] = m2 * base
        else:
            ri = r_loc[~ip]
            ci = c_loc[~ip] - lo
            vi = v_loc[~ip][None, :]
            p_s = base.clone()
            for _ in range(n_picard):
                rhs_s = m2 * p_s
                delta = torch.zeros_like(base)
                delta.index_add_(1, ri, rhs_s[:, ci] * vi)
                p_s = base - delta
            phi[:, lo:hi] = p_s
            rhs[:, lo:hi] = m2 * p_s
    return phi


def stats_arr(arr):
    a = np.asarray(arr, dtype=float)
    n = len(a)
    m = float(np.mean(a))
    sd = float(np.std(a, ddof=1)) if n > 1 else 0.0
    ci = 1.96 * sd / math.sqrt(n) if n > 1 else 0.0
    return dict(mean=m, sd=sd, ci95=ci, min=float(np.min(a)), max=float(np.max(a)), n=n)


# --------------------------------------------------------------------------------------
# 1. Spin-1: Conserved 4-Current & Exact Continuum Retarded Reference
# --------------------------------------------------------------------------------------
def current_J_np(t, x, t_c=1.6, sig_J=0.8, sig_t=0.55, om=2.0):
    """Conserved 4-current J^mu = d_nu P^{nu mu} with d_mu J^mu = 0 identically."""
    r2 = x[:, 0] ** 2 + x[:, 1] ** 2 + x[:, 2] ** 2
    dt = t - t_c
    env = np.exp(-0.5 * (dt / sig_t) ** 2 - 0.5 * r2 / (sig_J ** 2))
    active = (t > 0.05) & (r2 <= (3.8 * sig_J) ** 2)
    s_om = np.sin(om * dt)
    c_om = np.cos(om * dt)
    Mz = env * s_om
    J0 = np.where(active, (x[:, 2] / (sig_J ** 2)) * Mz, 0.0)
    J3 = np.where(active, env * (-(dt / (sig_t ** 2)) * s_om + om * c_om), 0.0)
    return J0.astype(np.float32), J3.astype(np.float32)


def exact_retarded_A_gpu(t_eval_g, x_eval_g, t_c=1.6, sig_J=0.8, sig_t=0.55, om=2.0):
    """Exact 3D quadrature for A_ref^0, A_ref^3 and E_ref, B_ref on GPU."""
    h = sig_J / 6.0
    g1d = np.arange(-3.8 * sig_J, 3.8 * sig_J + 0.5 * h, h)
    Gx, Gy, Gz = np.meshgrid(g1d, g1d, g1d, indexing="ij")
    gx = torch.tensor(Gx.ravel(), dtype=torch.float32, device=DEVICE)
    gy = torch.tensor(Gy.ravel(), dtype=torch.float32, device=DEVICE)
    gz = torch.tensor(Gz.ravel(), dtype=torch.float32, device=DEVICE)
    gr2 = gx * gx + gy * gy + gz * gz
    keep = gr2 <= (3.8 * sig_J) ** 2
    gx, gy, gz, gr2 = gx[keep], gy[keep], gz[keep], gr2[keep]
    dV_4pi = (h ** 3) / (4.0 * math.pi)

    def eval_A_at(te, xe):
        M = len(te)
        A0 = torch.zeros(M, dtype=torch.float32, device=DEVICE)
        A3 = torch.zeros(M, dtype=torch.float32, device=DEVICE)
        ch = 256
        for i0 in range(0, M, ch):
            i1 = min(i0 + ch, M)
            dx = xe[i0:i1, 0:1] - gx[None, :]
            dy = xe[i0:i1, 1:2] - gy[None, :]
            dz = xe[i0:i1, 2:3] - gz[None, :]
            R = torch.sqrt(torch.clamp(dx * dx + dy * dy + dz * dz, min=1e-6))
            tret = te[i0:i1, None] - R
            dt = tret - t_c
            act = tret > 0.05
            env = torch.exp(-0.5 * (dt / sig_t) ** 2 - 0.5 * gr2[None, :] / (sig_J ** 2))
            s_om = torch.sin(om * dt)
            c_om = torch.cos(om * dt)
            j0 = torch.where(act, (gz[None, :] / (sig_J ** 2)) * env * s_om, 0.0)
            j3 = torch.where(act, env * (-(dt / (sig_t ** 2)) * s_om + om * c_om), 0.0)
            invR = dV_4pi / R
            A0[i0:i1] = (j0 * invR).sum(dim=1)
            A3[i0:i1] = (j3 * invR).sum(dim=1)
        return A0, A3

    A0, A3 = eval_A_at(t_eval_g, x_eval_g)
    # Central finite differences (delta = 0.01) for exact continuum E_ref, B_ref, and Lorenz div A_ref
    eps = 0.01
    dA0_dt = (eval_A_at(t_eval_g + eps, x_eval_g)[0] - eval_A_at(t_eval_g - eps, x_eval_g)[0]) / (2 * eps)
    dA3_dt = (eval_A_at(t_eval_g + eps, x_eval_g)[1] - eval_A_at(t_eval_g - eps, x_eval_g)[1]) / (2 * eps)

    grad_A0 = torch.zeros((len(t_eval_g), 3), dtype=torch.float32, device=DEVICE)
    grad_A3 = torch.zeros((len(t_eval_g), 3), dtype=torch.float32, device=DEVICE)
    for ax in range(3):
        xp = x_eval_g.clone()
        xm = x_eval_g.clone()
        xp[:, ax] += eps
        xm[:, ax] -= eps
        a0p, a3p = eval_A_at(t_eval_g, xp)
        a0m, a3m = eval_A_at(t_eval_g, xm)
        grad_A0[:, ax] = (a0p - a0m) / (2 * eps)
        grad_A3[:, ax] = (a3p - a3m) / (2 * eps)

    # Lorenz gauge: d_t A^0 + d_z A^3 (since A^1 = A^2 = 0)
    div_A_ref = dA0_dt + grad_A3[:, 2]
    # Physical fields: E = -grad(A^0) - d_t A (A = (0,0,A3)), B = curl(A) = (d_y A3, -d_x A3, 0)
    E_ref = -grad_A0.clone()
    E_ref[:, 2] -= dA3_dt
    B_ref = torch.stack([grad_A3[:, 1], -grad_A3[:, 0], torch.zeros_like(A0)], dim=1)
    return A0, A3, E_ref, B_ref, div_A_ref


def local_derivatives_causal_set(t_all, x_all, F_all, eval_idx, L_probe):
    """
    Estimate 4-gradient (d_t F, d_x F, d_y F, d_z F) at eval_idx points on the causal set
    using local Gaussian-weighted least squares linear fit over neighbors within 4D Euclidean radius L_probe.
    """
    t_ev = t_all[eval_idx]
    x_ev = x_all[eval_idx]
    # Pairwise 4D Euclidean distance to all points (eval ~ 2,000 pts x 31,470 pts in chunks)
    M = len(eval_idx)
    K_feat = F_all.shape[1]
    grads = torch.zeros((M, 4, K_feat), dtype=torch.float32, device=DEVICE)
    ch = 256
    inv_2L2 = 0.5 / (L_probe ** 2)
    cut2 = (2.5 * L_probe) ** 2

    for i0 in range(0, M, ch):
        i1 = min(i0 + ch, M)
        dt = t_all[None, :] - t_ev[i0:i1, None]      # (ch, N)
        dx = x_all[None, :, 0] - x_ev[i0:i1, 0:1]
        dy = x_all[None, :, 1] - x_ev[i0:i1, 1:2]
        dz = x_all[None, :, 2] - x_ev[i0:i1, 2:3]
        r4_2 = dt * dt + dx * dx + dy * dy + dz * dz
        w = torch.where(r4_2 <= cut2, torch.exp(-r4_2 * inv_2L2), 0.0)  # (ch, N)
        # Design matrix columns [1, dt, dx, dy, dz] -> shape (ch, N, 5)
        # Normal equations X^T W X beta = X^T W F: compute 5x5 matrices directly!
        X = torch.stack([torch.ones_like(dt), dt, dx, dy, dz], dim=-1)  # (ch, N, 5)
        Xw = X * w[:, :, None]
        XTX = torch.bmm(Xw.transpose(1, 2), X) + 1e-6 * torch.eye(5, device=DEVICE)[None, :, :]
        XTF = torch.bmm(Xw.transpose(1, 2), F_all[None, :, :].expand(i1 - i0, -1, -1))  # (ch, 5, K)
        beta = torch.linalg.solve(XTX, XTF)  # (ch, 5, K)
        grads[i0:i1] = beta[:, 1:5, :]
    return grads


def lorenz_and_transverse_leak(x_eval, A0_cs, A3_cs):
    """Non-uniform 3D Fourier check of |k_z A_3(k)|^2 / (|k|^2 |A_3(k)|^2) in radiation zone."""
    # Note: in radiation zone (t > 4, r > 2.5), for transverse wave A_perp = A - khat (khat.A),
    # longitudinal fraction = sum |k.A|^2 / sum (|k|^2 |A|^2) over shell |k| ~ omega = 2.0.
    k1d = torch.linspace(-2.5, 2.5, 13, device=DEVICE)
    Kx, Ky, Kz = torch.meshgrid(k1d, k1d, k1d, indexing="ij")
    kx, ky, kz = Kx.ravel(), Ky.ravel(), Kz.ravel()
    k2 = kx * kx + ky * ky + kz * kz
    km = k2 > 0.25
    kx, ky, kz, k2 = kx[km], ky[km], kz[km], k2[km]
    ph = x_eval @ torch.stack([kx, ky, kz], dim=0)
    cp, sp = torch.cos(ph), torch.sin(ph)
    # 3-vector A = (0, 0, A3) => k.A = kz * A3
    F3_re = A3_cs @ cp
    F3_im = -A3_cs @ sp
    P3 = F3_re * F3_re + F3_im * F3_im
    num = float((kz * kz * P3).sum())
    den = float((k2 * P3).sum())
    return num / max(den, 1e-30)


# --------------------------------------------------------------------------------------
# 2. Spin-1/2: 4-Component Relativistic Dirac Wave Packet & 1st-Order Dipole Kernel
# --------------------------------------------------------------------------------------
def build_dirac_packet_gpu(t_g, x_g, m, sig=1.2, k0=0.8, z0=-2.0):
    """
    Exact 4-component Dirac wave packet in standard representation:
      gamma^0 = diag(1, 1, -1, -1), gamma^j = [[0, sigma_j], [-sigma_j, 0]]
    Positive-energy, positive-helicity eigenspinor u_+(k) for each Fourier mode k:
      u_+(k) = sqrt((E+m)/(2E)) * [chi_+(k), (|k|/(E+m)) chi_+(k)]
    where sigma.khat chi_+ = +chi_+.
    Also constructs massless Box psi_0 = 0 with identical Cauchy data (psi(0), d_t psi(0))
    for the exact 2nd-order causal-set evolution psi = psi_0 - m^2 K_N psi.
    """
    dk = 2.0 * math.pi / 24.0
    n_half = 8  # 17^3 = 4913 modes
    k1d = np.arange(-n_half, n_half + 1) * dk
    Kx, Ky, Kz = np.meshgrid(k1d, k1d, k1d + k0, indexing="ij")
    kx = torch.tensor(Kx.ravel(), dtype=torch.float32, device=DEVICE)
    ky = torch.tensor(Ky.ravel(), dtype=torch.float32, device=DEVICE)
    kz = torch.tensor(Kz.ravel(), dtype=torch.float32, device=DEVICE)
    k2 = kx * kx + ky * ky + kz * kz
    kmag = torch.sqrt(torch.clamp(k2, min=1e-12))
    om = torch.sqrt(k2 + m * m)

    # Positive-helicity 2-spinor chi_+(khat):
    # For khat = (nx, ny, nz), chi_+ = [sqrt((1+nz)/2), (nx + i ny)/sqrt(2*(1+nz))] (smooth for nz > -1)
    nx, ny, nz = kx / kmag, ky / kmag, kz / kmag
    safe = nz > -0.999
    denom = torch.sqrt(torch.clamp(2.0 * (1.0 + nz), min=1e-6))
    c0_re = torch.where(safe, torch.sqrt(torch.clamp(0.5 * (1.0 + nz), min=0.0)), torch.zeros_like(nz))
    c0_im = torch.zeros_like(nz)
    c1_re = torch.where(safe, nx / denom, torch.ones_like(nz))
    c1_im = torch.where(safe, ny / denom, torch.zeros_like(nz))

    # 4-spinor u_+(k) normalized to u^dagger u = 1:
    # top 2: alpha * chi_+, bottom 2: beta * chi_+
    alpha = torch.sqrt(0.5 * (om + m) / torch.clamp(om, min=1e-12))
    beta = torch.where(om + m > 1e-9, kmag / torch.clamp(om + m, min=1e-9), torch.ones_like(om)) * alpha

    dk_2pi = dk / (2.0 * math.pi)
    pref = (dk_2pi * sig * math.sqrt(2.0 * math.pi)) ** 3
    w = pref * torch.exp(-0.5 * (sig ** 2) * (kx * kx + ky * ky + (kz - k0) ** 2))

    # Mode weights for the 4 complex spinor components (shape (4, M))
    u_re = torch.stack([alpha * c0_re, alpha * c1_re, beta * c0_re, beta * c1_re], dim=0) * w[None, :]
    u_im = torch.stack([alpha * c0_im, alpha * c1_im, beta * c0_im, beta * c1_im], dim=0) * w[None, :]

    x_shift = x_g.clone()
    x_shift[:, 2] -= z0

    N = len(t_g)
    ref_re = torch.zeros((4, N), dtype=torch.float32, device=DEVICE)
    ref_im = torch.zeros((4, N), dtype=torch.float32, device=DEVICE)
    f0_re = torch.zeros((4, N), dtype=torch.float32, device=DEVICE)
    f0_im = torch.zeros((4, N), dtype=torch.float32, device=DEVICE)

    ch = 2048
    k_mat = torch.stack([kx, ky, kz], dim=0)
    for i0 in range(0, N, ch):
        i1 = min(i0 + ch, N)
        ph = x_shift[i0:i1] @ k_mat  # (ch, M)
        cp, sp = torch.cos(ph), torch.sin(ph)
        tt = t_g[i0:i1, None]

        ph_m = ph - om[None, :] * tt
        cm, sm = torch.cos(ph_m), torch.sin(ph_m)
        # Re(u * e^{i ph_m}) = u_re*cm - u_im*sm ; Im = u_re*sm + u_im*cm
        ref_re[:, i0:i1] = u_re @ cm.T - u_im @ sm.T
        ref_im[:, i0:i1] = u_re @ sm.T + u_im @ cm.T

        kt = kmag[None, :] * tt
        ck = torch.cos(kt)
        sk_r = torch.where(kmag[None, :] > 1e-6, torch.sin(kt) / torch.clamp(kmag[None, :], min=1e-6), tt)
        # g(t) = cos(|k|t) - i (om/|k|) sin(|k|t); e^{i ph} * g(t) = (cp*ck + sp*om*sk_r) + i*(sp*ck - cp*om*sk_r)
        er = cp * ck + sp * (om[None, :] * sk_r)
        ei = sp * ck - cp * (om[None, :] * sk_r)
        f0_re[:, i0:i1] = u_re @ er.T - u_im @ ei.T
        f0_im[:, i0:i1] = u_re @ ei.T + u_im @ er.T

    return ref_re, ref_im, f0_re, f0_im


def dirac_spin_helicity_and_speed(t_g, x_g, psi_re, psi_im, ref_re, ref_im, T_B=6.0, k0=0.8):
    """
    At final slab t in [T_B-1.0, T_B], measure:
      - relative spinor error s^2(psi)
      - spin polarization along z (<Sigma_z> = <|psi_0|^2 - |psi_1|^2 + |psi_2|^2 - |psi_3|^2> / <|psi|^2>)
      - probability density centroid <z>(t) vs exact <z_ref>(t) to get group speed v_f.
    """
    lm = (t_g >= T_B - 1.0) & (t_g <= T_B)
    p_ref = ((ref_re[:, lm] ** 2 + ref_im[:, lm] ** 2).sum(dim=0)).mean()
    err2 = (((psi_re[:, lm] - ref_re[:, lm]) ** 2 + (psi_im[:, lm] - ref_im[:, lm]) ** 2).sum(dim=0)).mean()
    s2 = float(err2 / p_ref)

    def sz_expect(re, im):
        p0 = re[0, lm] ** 2 + im[0, lm] ** 2 + re[2, lm] ** 2 + im[2, lm] ** 2
        p1 = re[1, lm] ** 2 + im[1, lm] ** 2 + re[3, lm] ** 2 + im[3, lm] ** 2
        return float((p0 - p1).sum() / torch.clamp((p0 + p1).sum(), min=1e-30))

    sz_cs = sz_expect(psi_re, psi_im)
    sz_ref = sz_expect(ref_re, ref_im)

    # Centroid <z> at early slab [0.5, 1.5] vs late slab [4.5, 5.5]
    e_m = (t_g >= 0.5) & (t_g <= 1.5)
    l_m = (t_g >= 4.5) & (t_g <= 5.5)

    def centroid(re, im, msk):
        dens = (re[:, msk] ** 2 + im[:, msk] ** 2).sum(dim=0)
        z = x_g[msk, 2]
        t = t_g[msk]
        w = torch.clamp(dens.sum(), min=1e-30)
        return float((dens * z).sum() / w), float((dens * t).sum() / w)

    z1_cs, t1_cs = centroid(psi_re, psi_im, e_m)
    z2_cs, t2_cs = centroid(psi_re, psi_im, l_m)
    z1_rf, t1_rf = centroid(ref_re, ref_im, e_m)
    z2_rf, t2_rf = centroid(ref_re, ref_im, l_m)
    vf_cs = (z2_cs - z1_cs) / max(t2_cs - t1_cs, 1e-6)
    vf_ref = (z2_rf - z1_rf) / max(t2_rf - t1_rf, 1e-6)
    return s2, sz_cs - sz_ref, vf_cs, vf_ref


def run_first_order_dirac_dipole(t_g, rows, cols, nls, T_B, m, eps_smear=None):
    """
    Test TRUE 1st-order causal-set Dirac propagator on homogeneous rest-frame spinor:
      psi(t) = exp(-i m t) u_0,  psi_W(t) = u_0  (gamma^0 u_0 = +u_0).
      Integral equation: psi = psi_W - i m * gamma^mu * S_mu[psi]
      where S_0[f](x) = sum_{y<x} W_1(n) * (t_x - t_y) * f(y) has E[S_0[1]] = +t.
      (Wait: sign check! For psi = u_0 * f(t), (i d_t) psi = m psi => f(t) = 1 - i m int_0^t f(t') dt' = exp(-i m t)!)
    Here W_1(n) = +1/12 (n=0), -1/6 (n=1) if eps_smear is None;
    or W_1(n) = (1-eps)^n * (eps/12 - n*eps^2/(6*(1-eps))) for eps_smear in (0, 1).
    """
    N = len(t_g)
    if eps_smear is None:
        mask = nls <= 1
        r_e = rows[mask].long()
        c_e = cols[mask].long()
        w_e = torch.where(nls[mask] == 0, 1.0 / 12.0, -1.0 / 6.0)
    else:
        mask = nls <= 40
        r_e = rows[mask].long()
        c_e = cols[mask].long()
        nl_f = nls[mask].to(torch.float32)
        q = 1.0 - eps_smear
        w_e = (q ** nl_f) * (eps_smear / 12.0 - nl_f * (eps_smear ** 2) / (6.0 * q))

    dt_e = t_g[r_e] - t_g[c_e]
    vals = w_e * dt_e
    S_csr = torch.sparse_coo_tensor(torch.stack([r_e, c_e]), vals, size=(N, N)).coalesce().to_sparse_csr()

    # Slab-by-slab solve for complex scalar f(t): f = 1 - i m * S_csr @ f
    dt_slab = 0.25
    t_cpu = t_g.cpu().numpy()
    n_slabs = int(math.ceil(T_B / dt_slab))
    sb = []
    for s in range(n_slabs):
        lo = int(np.searchsorted(t_cpu, s * dt_slab, side="left"))
        hi = int(np.searchsorted(t_cpu, (s + 1) * dt_slab, side="left")) if s < n_slabs - 1 else N
        sb.append((lo, hi))

    f_re = torch.ones(N, dtype=torch.float32, device=DEVICE)
    f_im = torch.zeros(N, dtype=torch.float32, device=DEVICE)
    crow, ccol, cval = S_csr.crow_indices(), S_csr.col_indices(), S_csr.values()

    for lo, hi in sb:
        if lo == hi:
            continue
        es, ee = int(crow[lo].item()), int(crow[hi].item())
        if es == ee:
            continue
        rl = crow[lo + 1 : hi + 1] - crow[lo:hi]
        r_loc = torch.repeat_interleave(torch.arange(hi - lo, device=DEVICE), rl)
        c_loc = ccol[es:ee]
        v_loc = cval[es:ee]
        ip = c_loc < lo
        bre = torch.ones(hi - lo, dtype=torch.float32, device=DEVICE)
        bim = torch.zeros(hi - lo, dtype=torch.float32, device=DEVICE)
        if torch.any(ip):
            # -i m (f_re + i f_im) = +m f_im - i m f_re
            bre.index_add_(0, r_loc[ip], m * v_loc[ip] * f_im[c_loc[ip]])
            bim.index_add_(0, r_loc[ip], -m * v_loc[ip] * f_re[c_loc[ip]])
        if not torch.any(~ip):
            f_re[lo:hi], f_im[lo:hi] = bre, bim
        else:
            ri, ci, vi = r_loc[~ip], c_loc[~ip] - lo, v_loc[~ip]
            pre, pim = bre.clone(), bim.clone()
            for _ in range(5):
                dre = torch.zeros_like(bre)
                dim = torch.zeros_like(bim)
                dre.index_add_(0, ri, m * vi * pim[ci])
                dim.index_add_(0, ri, -m * vi * pre[ci])
                pre, pim = bre + dre, bim + dim
            f_re[lo:hi], f_im[lo:hi] = pre, pim

    return f_re, f_im


# --------------------------------------------------------------------------------------
# 3. Main Execution
# --------------------------------------------------------------------------------------
def main():
    t0 = time.time()
    lines = []

    def log(s=""):
        print(s, flush=True)
        lines.append(s)

    log(f"E620 / r625: Spin-1 Gauge Field & Spin-1/2 Dirac Fermion in 3+1D ({DEVICE})")
    log("=======================================================================")

    T_B, R0_B = 6.0, 13.5
    N_SEEDS = 20
    N_S_LIST = [0, 3, 15]
    L_PROBES = [1.0, 1.5, 2.5, 3.5]

    # Pre-sprinkle 20 frustums (same geometry for Controls, Spin-1, and Spin-1/2)
    frustums = []
    for si in range(N_SEEDS):
        rng = np.random.default_rng(620000 + si)
        frustums.append(sprinkle_frustum(rng, T_B, R0_B, rho=1.0))

    # ---- PART A: Controls ----
    log("\n--- PART A: CONTROLS & BASELINES ---")
    # Control 1: Continuum Lorenz gauge on radiation-zone sample
    t_s0, x_s0 = frustums[0]
    r_s0 = np.linalg.norm(x_s0, axis=1)
    rad_mask0 = (t_s0 >= 4.0) & (t_s0 <= 5.8) & (r_s0 >= 2.2) & (r_s0 <= 5.2)
    t_ev0 = torch.tensor(t_s0[rad_mask0], dtype=torch.float32, device=DEVICE)
    x_ev0 = torch.tensor(x_s0[rad_mask0], dtype=torch.float32, device=DEVICE)
    A0_ref0, A3_ref0, E_ref0, B_ref0, divA_ref0 = exact_retarded_A_gpu(t_ev0, x_ev0)
    lorenz_rel_ref = float(torch.sqrt(torch.mean(divA_ref0 ** 2)) / torch.sqrt(torch.mean(E_ref0 ** 2 + B_ref0 ** 2)))
    log(f"[Control 1] Continuum retarded Lorenz gauge |d_mu A^mu| / |F|: {lorenz_rel_ref:.4e}")

    # Storage for 20-seed results (Planck-scale dipole + mesoscopic dipole)
    EM_SOURCES = [
        ("Planck (sig=0.8, om=2.0)", dict(t_c=1.6, sig_J=0.8, sig_t=0.55, om=2.0)),
        ("Mesoscopic (sig=1.8, om=0.5)", dict(t_c=2.2, sig_J=1.8, sig_t=1.20, om=0.5)),
    ]
    em_s2_A = {(sn, Ns): [] for sn, _ in EM_SOURCES for Ns in N_S_LIST}
    em_bias_A = {(sn, Ns): [] for sn, _ in EM_SOURCES for Ns in N_S_LIST}
    em_leak = {(sn, Ns): [] for sn, _ in EM_SOURCES for Ns in N_S_LIST}
    em_s2_EB = {(sn, Ns, Lp): [] for sn, _ in EM_SOURCES for Ns in N_S_LIST for Lp in L_PROBES}
    em_v_phot = {(sn, Ns): [] for sn, _ in EM_SOURCES for Ns in N_S_LIST}

    DIRAC_MASSES = [0.0, 0.05, 0.10, 0.20]
    dirac_s2 = {(m, Ns): [] for m in DIRAC_MASSES for Ns in N_S_LIST}
    dirac_dh = {(m, Ns): [] for m in DIRAC_MASSES for Ns in N_S_LIST}
    dirac_vf = {(m, Ns): [] for m in DIRAC_MASSES for Ns in N_S_LIST}
    dirac_vf_ref = {(m, Ns): [] for m in DIRAC_MASSES for Ns in N_S_LIST}

    dipole_mean_75 = {"bare": [], "eps0.25": []}
    fo_dirac_s2 = {(mode, m): [] for mode in ["bare", "eps0.25", "eps0.10"] for m in [0.05, 0.10]}

    t_loop = time.time()
    for si, (t_np, x_np) in enumerate(frustums):
        t_g, x_g, rows, cols, nls = build_layered_edges_fp16(t_np, x_np, max_ns=40)
        props, sb = build_slab_propagators(t_g, rows, cols, nls, T_B, N_S_LIST, rho=1.0, dt_slab=0.25)

        # ---- Spin-1 EM computation (Planck + Mesoscopic conserved 4-currents) ----
        r_np = np.linalg.norm(x_np, axis=1)
        rad_mask = (t_np >= 4.0) & (t_np <= 5.8) & (r_np >= 2.2) & (r_np <= 5.2)
        eval_idx = torch.tensor(np.where(rad_mask)[0], dtype=torch.int64, device=DEVICE)
        t_ev = t_g[eval_idx]
        x_ev = x_g[eval_idx]
        shell_m = (r_np >= 3.2) & (r_np <= 4.2) & (t_np >= 4.2) & (t_np <= 6.0)
        t_sh = t_g[shell_m]

        for sn, skw in EM_SOURCES:
            A0_ref, A3_ref, E_ref, B_ref, _ = exact_retarded_A_gpu(t_ev, x_ev, **skw)
            A_pow_ref = float((A0_ref ** 2 + A3_ref ** 2).mean())
            EB_pow_ref = float(((E_ref ** 2).sum(dim=1) + (B_ref ** 2).sum(dim=1)).mean())

            J0_np, J3_np = current_J_np(t_np, x_np, **skw)
            J0_g = torch.from_numpy(J0_np).to(DEVICE)
            J3_g = torch.from_numpy(J3_np).to(DEVICE)

            _, A3_sh_r, _, _, _ = exact_retarded_A_gpu(t_sh, x_g[shell_m], **skw)
            e_sh_r = A3_sh_r ** 2
            t_pk_r = float((t_sh * e_sh_r).sum() / torch.clamp(e_sh_r.sum(), min=1e-30))

            A_stack_cols = []
            for Ns in N_S_LIST:
                A0_cs = props[Ns] @ J0_g
                A3_cs = props[Ns] @ J3_g
                A_stack_cols.extend([A0_cs, A3_cs])
                errA = ((A0_cs[eval_idx] - A0_ref) ** 2 + (A3_cs[eval_idx] - A3_ref) ** 2).mean()
                em_s2_A[(sn, Ns)].append(float(errA / A_pow_ref))
                em_bias_A[(sn, Ns)].append(float((A3_cs[eval_idx] - A3_ref).mean() / torch.sqrt(torch.tensor(A_pow_ref))))
                em_leak[(sn, Ns)].append(lorenz_and_transverse_leak(x_ev, A0_cs[eval_idx], A3_cs[eval_idx]))

                e_sh = A3_cs[shell_m] ** 2
                t_pk = float((t_sh * e_sh).sum() / torch.clamp(e_sh.sum(), min=1e-30))
                em_v_phot[(sn, Ns)].append(1.0 + (t_pk_r - t_pk) / 3.7)

            F_all = torch.stack(A_stack_cols, dim=1)
            for Lp in L_PROBES:
                grads = local_derivatives_causal_set(t_g, x_g, F_all, eval_idx, Lp)
                for idx_ns, Ns in enumerate(N_S_LIST):
                    c0, c3 = 2 * idx_ns, 2 * idx_ns + 1
                    E_cs = -grads[:, 1:4, c0].clone()
                    E_cs[:, 2] -= grads[:, 0, c3]
                    B_cs = torch.stack([grads[:, 2, c3], -grads[:, 1, c3], torch.zeros_like(A0_ref)], dim=1)
                    eb_err = (((E_cs - E_ref) ** 2).sum(dim=1) + ((B_cs - B_ref) ** 2).sum(dim=1)).mean()
                    em_s2_EB[(sn, Ns, Lp)].append(float(eb_err / EB_pow_ref))

        # ---- Spin-1/2 Dirac 2nd-order packet (batched 8-component solve) ----
        for m in DIRAC_MASSES:
            ref_re, ref_im, f0_re, f0_im = build_dirac_packet_gpu(t_g, x_g, m)
            f0_cat = torch.cat([f0_re, f0_im], dim=0)
            for Ns in N_S_LIST:
                if m == 0.0:
                    cs_re, cs_im = f0_re, f0_im
                else:
                    cs_cat = evolve_causal_batch(f0_cat, props[Ns], sb, m * m)
                    cs_re, cs_im = cs_cat[:4], cs_cat[4:]
                s2_d, dh_d, vf_cs, vf_rf = dirac_spin_helicity_and_speed(t_g, x_g, cs_re, cs_im, ref_re, ref_im, T_B=T_B)
                dirac_s2[(m, Ns)].append(s2_d)
                dirac_dh[(m, Ns)].append(dh_d)
                dirac_vf[(m, Ns)].append(vf_cs)
                dirac_vf_ref[(m, Ns)].append(vf_rf)

        # ---- Control 4 & 1st-order Dirac dipole propagator ----
        for mode, eps_s in [("bare", None), ("eps0.25", 0.25), ("eps0.10", 0.10)]:
            if mode in dipole_mean_75:
                if eps_s is None:
                    mk = nls <= 1
                    w_e = torch.where(nls[mk] == 0, 1.0 / 12.0, -1.0 / 6.0)
                else:
                    mk = nls <= 40
                    nl_f = nls[mk].to(torch.float32)
                    q = 1.0 - eps_s
                    w_e = (q ** nl_f) * (eps_s / 12.0 - nl_f * (eps_s ** 2) / (6.0 * q))
                dt_e = t_g[rows[mk].long()] - t_g[cols[mk].long()]
                out = torch.zeros_like(t_g)
                out.index_add_(0, rows[mk].long(), w_e * dt_e)
                t56 = (t_np >= 5.0) & (t_np <= 6.0)
                dipole_mean_75[mode].append(float(out.cpu().numpy()[t56].mean()))

            for m_fo in [0.05, 0.10]:
                fre, fim = run_first_order_dirac_dipole(t_g, rows, cols, nls, T_B, m_fo, eps_smear=eps_s)
                t56 = (t_np >= 5.0) & (t_np <= 6.0)
                ref_c = np.cos(m_fo * t_np[t56])
                ref_s = -np.sin(m_fo * t_np[t56])
                e2 = (fre.cpu().numpy()[t56] - ref_c) ** 2 + (fim.cpu().numpy()[t56] - ref_s) ** 2
                fo_dirac_s2[(mode, m_fo)].append(float(np.mean(e2)))

        if (si + 1) % 5 == 0:
            log(f"  seed {si + 1}/{N_SEEDS} ({time.time() - t_loop:.1f}s)")
        del t_g, x_g, rows, cols, nls, props
        torch.cuda.empty_cache()

    log(f"  [20-seed GPU suite finished in {time.time() - t_loop:.1f}s]")

    # Report Controls 2-4
    for Ns in N_S_LIST:
        st0 = stats_arr(dirac_s2[(0.0, Ns)])
        log(f"[Control 2] Dirac m=0, N_s={Ns:2d}: s^2={st0['mean']:.2e}, max={st0['max']:.2e}")
        assert st0["max"] < 1e-10
    for sn, _ in EM_SOURCES:
        for Ns in N_S_LIST:
            sb = stats_arr(em_bias_A[(sn, Ns)])
            se = sb["sd"] / math.sqrt(N_SEEDS)
            log(f"[Control 3] {sn} A^3 unbiasedness N_s={Ns:2d}: mean bias={sb['mean']:+.4f} +/- {se:.4f}")
    for mode in ["bare", "eps0.25"]:
        sm = stats_arr(dipole_mean_75[mode])
        log(f"[Control 4] 1st-order dipole E[S_0[1]] at t~5.5 ({mode}): {sm['mean']:.3f} +/- {sm['ci95']:.3f} (expected 5.50)")

    # ---- PART B: Spin-1 Photon Results ----
    log("\n--- PART B: SPIN-1 EM GAUGE FIELD ON 3+1D CAUSAL SET (20 seeds) ---")
    for sn, _ in EM_SOURCES:
        log(f"\n  Source: {sn}")
        log(f"  {'Ns':>3s} | {'s^2(A^mu) mean':>15s} {'95% CI':>10s} | {'L_gauge (long/tot)':>18s} | {'v_photon / c':>14s}")
        for Ns in N_S_LIST:
            sa = stats_arr(em_s2_A[(sn, Ns)])
            sl = stats_arr(em_leak[(sn, Ns)])
            sv = stats_arr(em_v_phot[(sn, Ns)])
            log(f"  {Ns:3d} | {sa['mean']:15.4e} {sa['ci95']:10.2e} | {sl['mean']:18.4f} | {sv['mean']:8.4f} +/- {sv['ci95']:.4f}")

        log("  Derivative-coupled physical field s^2(E, B) vs probe scale L_probe (Planck units):")
        log("  Ns  | " + "  ".join(f"L_probe={Lp:.1f}" for Lp in L_PROBES))
        for Ns in N_S_LIST:
            row_eb = [f"{stats_arr(em_s2_EB[(sn, Ns, Lp)])['mean']:11.4e}" for Lp in L_PROBES]
            log(f"  {Ns:3d} | " + "  ".join(row_eb))

    # ---- PART C: Spin-1/2 Dirac Results ----
    log("\n--- PART C1: SPIN-1/2 DIRAC PACKET (2nd-order propagator, 20 seeds) ---")
    log(f"  {'m':>5s} {'Ns':>3s} | {'s^2(psi) mean':>14s} {'95% CI':>9s} | {'d<Sigma_z>':>12s} | {'v_f (cs / ref)':>18s}")
    for Ns in N_S_LIST:
        for m in DIRAC_MASSES:
            sd = stats_arr(dirac_s2[(m, Ns)])
            sh = stats_arr(dirac_dh[(m, Ns)])
            sv = stats_arr(dirac_vf[(m, Ns)])
            svr = stats_arr(dirac_vf_ref[(m, Ns)])
            log(f"  {m:5.2f} {Ns:3d} | {sd['mean']:14.4e} {sd['ci95']:9.2e} | {sh['mean']:+12.4e} | {sv['mean']:.4f} / {svr['mean']:.4f}")

    log("\n  Dirac mass-scaling fits s^2(psi) = C * m^p_m (m in [0.05, 0.10, 0.20]):")
    ms_d = np.array([0.05, 0.10, 0.20])
    for Ns in N_S_LIST:
        ys = np.array([stats_arr(dirac_s2[(m, Ns)])["mean"] for m in ms_d])
        pm = float(np.polyfit(np.log(ms_d), np.log(ys), 1)[0])
        log(f"    N_s={Ns:2d}: p_m = {pm:.3f}  (s^2 = {[round(float(y), 7) for y in ys]})")

    log("\n--- PART C2: 1st-ORDER DELTA'(s^2) DIRAC DIPOLE PROPAGATOR (m=0.05, 0.10, 20 seeds) ---")
    for mode in ["bare", "eps0.25", "eps0.10"]:
        s05 = stats_arr(fo_dirac_s2[(mode, 0.05)])
        s10 = stats_arr(fo_dirac_s2[(mode, 0.10)])
        ratio = s10["mean"] / max(s05["mean"], 1e-30)
        log(f"  {mode:8s}: s^2(m=0.05)={s05['mean']:.3e} (max {s05['max']:.2e}), "
            f"s^2(m=0.10)={s10['mean']:.3e} (max {s10['max']:.2e}), m-exp p_m={math.log2(ratio):.2f}")

    out_txt = os.path.join(HERE, "r625_output.txt")
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    # ---- Figure (CLAUDE.md 3-panel palette) ----
    style(plt)
    fig, axs = plt.subplots(1, 3, figsize=(16.5, 5.0), layout="constrained")

    # Panel 1: Derivative-coupled (E, B) error vs L_probe across N_s (Mesoscopic source)
    ax = axs[0]
    cols = {0: S2, 3: S1, 15: S3}
    meso_sn = EM_SOURCES[1][0]
    for Ns in N_S_LIST:
        ym = [stats_arr(em_s2_EB[(meso_sn, Ns, Lp)])["mean"] for Lp in L_PROBES]
        yc = [stats_arr(em_s2_EB[(meso_sn, Ns, Lp)])["ci95"] for Lp in L_PROBES]
        ax.errorbar(L_PROBES, ym, yerr=yc, fmt="o-", color=cols[Ns], capsize=3, label=f"$N_s={Ns}$")
    ax.axhline(stats_arr(em_s2_A[(meso_sn, 0)])["mean"], color=S2, ls="--", lw=1.0, label="$s^2(A^\\mu), N_s=0$")
    ax.set_yscale("log")
    ax.set_xlabel("Probe averaging radius $L_{\\mathrm{probe}}$ ($\\ell_P$)")
    ax.set_ylabel("Physical field error $s^2(\\mathbf{E}, \\mathbf{B})$")
    ax.set_title("Spin-1 (E, B) vs probe scale (mesoscopic)")
    ax.legend(loc="upper right", fontsize=8)

    # Panel 2: Spin-1/2 Dirac 2nd-order m^4 scaling & comparison to photon
    ax = axs[1]
    for Ns in N_S_LIST:
        ym = [stats_arr(dirac_s2[(m, Ns)])["mean"] for m in ms_d]
        yc = [stats_arr(dirac_s2[(m, Ns)])["ci95"] for m in ms_d]
        ax.errorbar(ms_d, ym, yerr=yc, fmt="o-", color=cols[Ns], capsize=3, label=f"Dirac $N_s={Ns}$")
    ax.loglog(ms_d, stats_arr(dirac_s2[(0.10, 0)])["mean"] * (ms_d / 0.10) ** 4, color=MUTED, ls="--", label="$\\propto m^4$")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Dirac mass $m$ (Planck units)")
    ax.set_ylabel("Dirac spinor error $s^2(\\psi)$")
    ax.set_title("Spin-1/2 Dirac packet (2nd-order): $s^2 \\propto m^4$")
    ax.legend(loc="upper left", fontsize=8)

    # Panel 3: 1st-order delta'(s^2) Dirac propagator instability vs 2nd-order
    ax = axs[2]
    modes = ["bare", "eps0.25", "eps0.10"]
    x_pos = np.arange(len(modes))
    y05 = [stats_arr(fo_dirac_s2[(md, 0.05)])["mean"] for md in modes]
    y10 = [stats_arr(fo_dirac_s2[(md, 0.10)])["mean"] for md in modes]
    w_bar = 0.35
    ax.bar(x_pos - w_bar / 2, y05, width=w_bar, color=S1, label="1st-order $m=0.05$")
    ax.bar(x_pos + w_bar / 2, y10, width=w_bar, color=S2, label="1st-order $m=0.10$")
    ax.axhline(1.0, color=INK_2, ls="--", lw=1.0, label="Order-1 failure threshold")
    ax.set_yscale("log")
    ax.set_xticks(x_pos)
    ax.set_xticklabels(["bare\n($n <= 1$)", "smeared\n$\\varepsilon=0.25$", "smeared\n$\\varepsilon=0.10$"])
    ax.set_ylabel("1st-order Dirac error $s^2(T=5.5)$")
    ax.set_title("1st-order $\\delta'(s^2)$ Dirac propagator noise")
    ax.legend(loc="upper right", fontsize=8)

    fig_path = os.path.join(HERE, "r625_spin1_spin_half.png")
    fig.savefig(fig_path, dpi=150, bbox_inches="tight")
    log(f"\n[done in {time.time() - t0:.1f}s] saved {out_txt} and {fig_path}")


if __name__ == "__main__":
    main()
