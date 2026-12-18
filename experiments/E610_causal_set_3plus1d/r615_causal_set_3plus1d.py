"""
E610 / r615: Candidate B 3+1D Stress Test on CUDA GPU.
Tests Johnston/layered retarded propagator in 3+1D Minkowski causal frustums (20 seeds/setting):
  Part A (Controls):
    1. Massless exactness (m = 0 => s^2 < 1e-12).
    2. Ensemble-mean unbiasedness (Campbell/Palm check against exact continuum cos(m*t)).
    3. Continuum density convergence (rho = 1 vs rho = 2 at matched physical m*T).
    4. RK45 baseline energy conservation for nonlinear ODE d_t^2 phi + m^2 phi + lam phi^3 = 0.
  Part B (Test A — Exact Homogeneous Mode phi_ref = cos(m*t), T=10, R0=12, V~21,700 pts):
    - Measures 3+1D scaling exponents of s^2(t) = C * m^(p_m) * t^(p_t) across m in [0.04..0.22]
      and layered smearing N_s in {0, 3, 15} (resolves E340 M2: m^2 vs m^3 vs m^4).
    - Tests nonlinear self-interaction (lambda phi^3) for E82-style feedback heating vs linear drift.
  Part C (Test B — Localized 3D Gaussian Packet, T=6, R0=13.5, V~31,470 pts):
    - Checks s^2(t) vs width sigma & wavenumber k0, and measures 3+1D momentum-space swerve
      Delta <k^2> / T for N_s in {0, 3, 15} vs Kaloper-Mattingly bound (k < 1e-61 GeV^3).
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
from scipy.integrate import solve_ivp
from scipy.special import gammaln

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "research"))
from lab import INK, INK_2, MUTED, S1, S2, S3, style  # noqa: E402

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
M_PL_GEV = 1.220890e19
M_E_GEV = 0.51099895e-3
M_NU_GEV = 1.0e-11  # 0.01 eV
T_AGE_LP = 8.08e60  # 13.8 Gyr in Planck times


def g_N(N):
    return math.exp(gammaln(N + 1.5) - gammaln(N + 1.0))


def A_N(N, rho=1.0):
    return 1.0 / (2.0 * math.pi * math.sqrt(24.0 * rho / math.pi) * g_N(N))


# --------------------------------------------------------------------------------------
# 1. 3+1D Causal Frustum Sprinkling & GPU Sparse Layered Propagator Extraction
# --------------------------------------------------------------------------------------
def sprinkle_frustum(rng, T, R0, rho=1.0):
    """
    Uniform Poisson sprinkling in 3+1D frustum: t in [0, T], |x| <= R0 - t.
    Every point in this frustum has its entire [0, t] past light cone strictly inside the frustum.
    Returns time-sorted numpy arrays (t, x1, x2, x3).
    """
    R_top = R0 - T
    assert R_top > 0
    V = (math.pi / 3.0) * (R0 ** 4 - R_top ** 4)
    n = int(rng.poisson(rho * V))
    u = rng.uniform(0.0, 1.0, n)
    r_bound = (R0 ** 4 - u * (R0 ** 4 - R_top ** 4)) ** 0.25
    t = R0 - r_bound
    # Uniform inside 3-ball of radius r_bound
    dirs = rng.normal(0.0, 1.0, (n, 3))
    norms = np.linalg.norm(dirs, axis=1, keepdims=True)
    dirs = dirs / np.maximum(norms, 1e-12)
    rad = r_bound * (rng.uniform(0.0, 1.0, n) ** (1.0 / 3.0))
    x = dirs * rad[:, None]
    order = np.argsort(t)
    t = t[order].astype(np.float32)
    x = x[order].astype(np.float32)
    return t, x


def build_layered_edges_gpu(t_np, x_np, max_ns=15, chunk=2048):
    """
    On GPU: build causal matrix C (C[i, j] = 1 iff i in future of j), compute exact interval counts
    I = C @ C in fp32 chunks, and return sparse edge arrays (row, col, n_between) for n_between <= max_ns.
    Points must be sorted ascending in t.
    """
    N = len(t_np)
    t_g = torch.from_numpy(t_np).to(DEVICE)
    x_g = torch.from_numpy(x_np).to(DEVICE)

    # Build C as fp32 (N x N) in row chunks; for N <= 32,000, C takes <= 4.1 GB VRAM
    C = torch.zeros((N, N), dtype=torch.float32, device=DEVICE)
    for i0 in range(0, N, chunk):
        i1 = min(i0 + chunk, N)
        dt = t_g[i0:i1, None] - t_g[None, :]
        # Only columns j < i1 can have t_i > t_j
        dx = x_g[i0:i1, None, :] - x_g[None, :, :]
        dist2 = (dx * dx).sum(dim=-1)
        C[i0:i1] = ((dt > 0.0) & ((dt * dt) > dist2)).to(torch.float32)

    rows_list = []
    cols_list = []
    nls_list = []
    # Compute I_chunk = C[i0:i1] @ C (exact number of elements z with j < z < i)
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

    rows = torch.cat(rows_list)
    cols = torch.cat(cols_list)
    nls = torch.cat(nls_list)
    return t_g, x_g, rows, cols, nls


def build_slab_propagators(t_g, rows, cols, nls, T, N_s_list, rho=1.0, dt_slab=0.25):
    """
    Organize sparse causal edges into time slabs [0, dt_slab, ..., T] for exact causal forward
    substitution: within each slab s, a few Picard steps solve phi_s = base_s - K_ss (m^2 phi_s + lam phi_s^3)
    to machine precision.
    """
    N = len(t_g)
    n_slabs = int(math.ceil(T / dt_slab))
    slab_id = torch.clamp((t_g / dt_slab).to(torch.int64), 0, n_slabs - 1)
    # Boundaries of each slab in time-sorted array
    slab_bounds = []
    t_cpu = t_g.cpu().numpy()
    for s in range(n_slabs):
        lo = int(np.searchsorted(t_cpu, s * dt_slab, side="left"))
        hi = int(np.searchsorted(t_cpu, (s + 1) * dt_slab, side="left")) if s < n_slabs - 1 else N
        slab_bounds.append((lo, hi))

    # Build sparse COO matrices per N_s, split into intra-slab (same slab) and cross-slab?
    # Even simpler & faster on GPU: store ONE sparse CSR matrix K_full per N_s,
    # OR per-slab CSR slices K[lo:hi, :hi]! Wait: 40 slabs x sparse matvec on (500 x N) slice!
    # Actually, storing rows_s, cols_s per slab for each N_s is fast and trivial:
    props = {}
    for Ns in N_s_list:
        a = A_N(Ns, rho=rho)
        m = nls <= Ns
        r_ns = rows[m]
        c_ns = cols[m]
        vals = torch.full((len(r_ns),), a, dtype=torch.float32, device=DEVICE)
        K_csr = torch.sparse_coo_tensor(
            torch.stack([r_ns.to(torch.int64), c_ns.to(torch.int64)]),
            vals,
            size=(N, N),
        ).coalesce().to_sparse_csr()
        props[Ns] = K_csr
    return props, slab_bounds


def evolve_causal_wave(phi0_g, K_csr, slab_bounds, m2, lam=0.0, n_picard=5):
    """
    Solve phi = phi0 - K_csr @ (m2 * phi + lam * phi^3) causally slab-by-slab on GPU.
    Because K_csr is strictly lower-triangular and dt_slab=0.25 has spectral radius << 1e-2,
    5 Picard iterations per slab converge to ~1e-12!
    For linear (lam=0), we can check exact convergence directly; using K_csr @ rhs on the full
    vector? Wait: doing full K_csr @ rhs 40*5=200 times is 200 sparse matvecs (~10 ms total!).
    Even better: slice K_csr or just run per-slab update on phi! Let's check:
    In slab s=[lo:hi], updating ONLY rhs[lo:hi] and doing K_csr[lo:hi] @ rhs?
    To avoid CSR slicing overhead, simply maintain `rhs` (zero for future slabs!), and slice the
    sparse CSR rows [lo:hi] using crow_indices!
    """
    N = len(phi0_g)
    phi = phi0_g.clone()
    rhs = torch.zeros_like(phi0_g)
    crow = K_csr.crow_indices()
    ccol = K_csr.col_indices()
    cval = K_csr.values()

    for lo, hi in slab_bounds:
        if lo == hi:
            continue
        # Extract edges targeting rows in [lo, hi)
        e_start = int(crow[lo].item())
        e_end = int(crow[hi].item())
        if e_start == e_end:
            continue
        # Build local CSR/segment reduction for [lo, hi)
        row_lens = crow[lo + 1 : hi + 1] - crow[lo:hi]
        r_loc = torch.repeat_interleave(torch.arange(hi - lo, device=DEVICE), row_lens)
        c_loc = ccol[e_start:e_end]
        v_loc = cval[e_start:e_end]

        # Split edges into past (< lo) and intra-slab (>= lo)
        is_past = c_loc < lo
        base = phi0_g[lo:hi].clone()
        if torch.any(is_past):
            contrib_past = v_loc[is_past] * rhs[c_loc[is_past]]
            base.index_add_(0, r_loc[is_past], -contrib_past)

        has_intra = torch.any(~is_past)
        if not has_intra:
            phi[lo:hi] = base
            rhs[lo:hi] = m2 * base + lam * (base ** 3)
        else:
            r_in = r_loc[~is_past]
            c_in = c_loc[~is_past] - lo
            v_in = v_loc[~is_past]
            p_s = base.clone()
            for _ in range(n_picard):
                rhs_s = m2 * p_s + lam * (p_s ** 3)
                delta = torch.zeros_like(base)
                delta.index_add_(0, r_in, v_in * rhs_s[c_in])
                p_s = base - delta
            phi[lo:hi] = p_s
            rhs[lo:hi] = m2 * p_s + lam * (p_s ** 3)
    return phi


def solve_ode_nonlinear(t_vals, m, lam):
    """Exact continuum RK45 reference for d_t^2 phi + m^2 phi + lam phi^3 = 0, phi(0)=1, phi'(0)=0."""
    if lam == 0.0:
        return np.cos(m * t_vals), 0.0
    m2 = m * m

    def f(t, y):
        return [y[1], -m2 * y[0] - lam * (y[0] ** 3)]

    t_max = float(np.max(t_vals))
    sol = solve_ivp(f, (0.0, t_max + 1e-6), [1.0, 0.0], dense_output=True, rtol=1e-11, atol=1e-13)
    y = sol.sol(t_vals)
    E0 = 0.5 * m2 * 1.0 + 0.25 * lam * 1.0
    Et = 0.5 * (y[1] ** 2) + 0.5 * m2 * (y[0] ** 2) + 0.25 * lam * (y[0] ** 4)
    rel_E_err = float(np.max(np.abs(Et - E0) / max(E0, 1e-12)))
    return y[0], rel_E_err


# --------------------------------------------------------------------------------------
# 2. Localized 3D Gaussian Wave Packet & Momentum-Space Swerve
# --------------------------------------------------------------------------------------
def build_packet_fields_gpu(t_g, x_g, m, sig=1.2, k0=0.8, z0=-2.0):
    """
    Exact 3D Fourier-sum wave packet (phi_ref massive, phi0 massless with identical Cauchy data at t=0)
    centered at (0, 0, z0) with carrier (0, 0, k0) and Gaussian width sig.
    """
    dk = 2.0 * math.pi / 24.0
    n_half = 8  # covers +-2.09 around carrier (~3 sigma in k-space: 17^3 = 4913 modes)
    k1d = np.arange(-n_half, n_half + 1) * dk
    Kx, Ky, Kz = np.meshgrid(k1d, k1d, k1d + k0, indexing="ij")
    kx = torch.tensor(Kx.ravel(), dtype=torch.float32, device=DEVICE)
    ky = torch.tensor(Ky.ravel(), dtype=torch.float32, device=DEVICE)
    kz = torch.tensor(Kz.ravel(), dtype=torch.float32, device=DEVICE)
    k2 = kx * kx + ky * ky + kz * kz
    kmag = torch.sqrt(k2)
    om = torch.sqrt(k2 + m * m)

    # Normalized Gaussian k-space weights (dk/(2pi))^3 * (sqrt(2pi)*sig)^3 * exp(-0.5 sig^2 |k - k0 z|^2)
    dk_2pi = dk / (2.0 * math.pi)
    pref = (dk_2pi * sig * math.sqrt(2.0 * math.pi)) ** 3
    w = pref * torch.exp(-0.5 * (sig ** 2) * (kx * kx + ky * ky + (kz - k0) ** 2))

    # Shift coordinates relative to z0
    x_shift = x_g.clone()
    x_shift[:, 2] -= z0

    # Evaluate in chunks of points to keep memory minimal
    N = len(t_g)
    ref_re = torch.empty(N, dtype=torch.float32, device=DEVICE)
    ref_im = torch.empty(N, dtype=torch.float32, device=DEVICE)
    f0_re = torch.empty(N, dtype=torch.float32, device=DEVICE)
    f0_im = torch.empty(N, dtype=torch.float32, device=DEVICE)
    ch = 2048
    k_mat = torch.stack([kx, ky, kz], dim=0)  # (3, M)
    for i0 in range(0, N, ch):
        i1 = min(i0 + ch, N)
        ph = x_shift[i0:i1] @ k_mat  # (ch, M)
        cp, sp = torch.cos(ph), torch.sin(ph)
        tt = t_g[i0:i1, None]
        # Exact massive mode: exp(i(k.x - om*t))
        ph_m = ph - om[None, :] * tt
        ref_re[i0:i1] = (torch.cos(ph_m) @ w)
        ref_im[i0:i1] = (torch.sin(ph_m) @ w)
        # Massless mode with identical phi(0), d_t phi(0): exp(i k.x) * (cos(|k|t) - i (om/|k|) sin(|k|t))
        kt = kmag[None, :] * tt
        ck = torch.cos(kt)
        sk_ratio = torch.where(kmag[None, :] > 1e-6, torch.sin(kt) / torch.clamp(kmag[None, :], min=1e-6), tt)
        g_re = ck
        g_im = -om[None, :] * sk_ratio
        f0_re[i0:i1] = ((cp * g_re - sp * g_im) @ w)
        f0_im[i0:i1] = ((cp * g_im + sp * g_re) @ w)

    return ref_re, ref_im, f0_re, f0_im


def measure_packet_swerve(x_slab, phi_cs_re, phi_cs_im, phi_ref_re, phi_ref_im, k0=0.8):
    """
    Non-uniform spatial Fourier analysis on the final slab (t in [T-1.0, T]) to measure
    <k_z>, <k_perp^2>, <(k_z - k0)^2> for both phi_cs and phi_ref on the exact same points.
    Subtracting ref removes Poisson sampling aliasing cleanly!
    """
    k_perp_1d = torch.linspace(-1.6, 1.6, 17, device=DEVICE)
    k_z_1d = torch.linspace(k0 - 1.6, k0 + 1.6, 17, device=DEVICE)
    Kx, Ky, Kz = torch.meshgrid(k_perp_1d, k_perp_1d, k_z_1d, indexing="ij")
    kx, ky, kz = Kx.ravel(), Ky.ravel(), Kz.ravel()
    k_mat = torch.stack([kx, ky, kz], dim=0)  # (3, M)

    ph = x_slab @ k_mat  # (N_slab, M)
    cp, sp = torch.cos(ph), torch.sin(ph)

    def spec_moments(re, im):
        # F(k) = sum_j phi_j exp(-i k.x_j)
        F_re = re @ cp + im @ sp
        F_im = im @ cp - re @ sp
        P = F_re * F_re + F_im * F_im
        P_sum = torch.clamp(P.sum(), min=1e-30)
        mean_kz = float((P * kz).sum() / P_sum)
        var_kz = float((P * (kz - mean_kz) ** 2).sum() / P_sum)
        var_kp = float((P * (kx ** 2 + ky ** 2)).sum() / P_sum)
        return mean_kz, var_kz, var_kp

    mkz_cs, vkz_cs, vkp_cs = spec_moments(phi_cs_re, phi_cs_im)
    mkz_ref, vkz_ref, vkp_ref = spec_moments(phi_ref_re, phi_ref_im)
    return {
        "d_mean_kz": mkz_cs - mkz_ref,
        "d_var_kz": vkz_cs - vkz_ref,
        "d_var_kp": vkp_cs - vkp_ref,
        "d_k2_tot": (vkz_cs - vkz_ref) + (vkp_cs - vkp_ref),
    }


def stats_20(arr):
    a = np.asarray(arr, dtype=float)
    n = len(a)
    m = float(np.mean(a))
    sd = float(np.std(a, ddof=1)) if n > 1 else 0.0
    ci = 1.96 * sd / math.sqrt(n) if n > 1 else 0.0
    return dict(mean=m, sd=sd, ci95=ci, min=float(np.min(a)), max=float(np.max(a)), n=n)


def main():
    t0 = time.time()
    lines = []

    def log(s=""):
        print(s, flush=True)
        lines.append(s)

    log(f"E610 / r615: Candidate B 3+1D Stress Test (device={DEVICE})")
    log("============================================================")

    # ---- PART A: Controls & Baselines ----
    log("\n--- PART A: CONTROLS & BASELINES ---")
    # Control 4: RK45 conservation check
    t_test = np.linspace(0.0, 10.0, 200)
    _, rk_err = solve_ode_nonlinear(t_test, 0.15, 0.08)
    log(f"[Control 4] RK45 nonlinear ODE energy conservation max rel err: {rk_err:.2e}")
    assert rk_err < 1e-8

    # Generate 20 seeded frustums for Test A (T=10, R0=12, rho=1 => V=21,698 pts)
    N_SEEDS = 20
    T_A, R0_A = 10.0, 12.0
    N_S_LIST = [0, 3, 15]
    MASSES = [0.0, 0.04, 0.07, 0.10, 0.15, 0.22]
    LAMBDAS = [0.0, 0.01, 0.03, 0.08]
    slab_edges = np.linspace(0.0, T_A, 11)  # 10 time slabs [0..1, ..., 9..10]

    # Collect per-seed results
    s2_testA = {(m, Ns): [] for m in MASSES for Ns in N_S_LIST}
    s2_slabs_testA = {(m, Ns): np.zeros((N_SEEDS, 10)) for m in MASSES for Ns in N_S_LIST}
    mean_bias_m010 = {Ns: np.zeros((N_SEEDS, 10)) for Ns in N_S_LIST}
    s2_nonlin = {(lam, Ns): [] for lam in LAMBDAS for Ns in N_S_LIST}
    s2_nonlin_slabs = {(lam, Ns): np.zeros((N_SEEDS, 10)) for lam in LAMBDAS for Ns in N_S_LIST}

    t_spr = time.time()
    for seed_idx in range(N_SEEDS):
        rng = np.random.default_rng(610000 + seed_idx)
        t_np, x_np = sprinkle_frustum(rng, T_A, R0_A, rho=1.0)
        t_g, x_g, rows, cols, nls = build_layered_edges_gpu(t_np, x_np, max_ns=max(N_S_LIST))
        props, slab_bounds = build_slab_propagators(t_g, rows, cols, nls, T_A, N_S_LIST, rho=1.0, dt_slab=0.25)

        phi0_g = torch.ones_like(t_g)
        last_mask = (t_np >= 9.0) & (t_np <= 10.0)
        slab_masks = [(t_np >= slab_edges[s]) & (t_np < slab_edges[s + 1] + (1e-6 if s == 9 else 0.0)) for s in range(10)]

        # Run linear masses
        for m in MASSES:
            ref_np = np.cos(m * t_np)
            ref_g = torch.from_numpy(ref_np.astype(np.float32)).to(DEVICE)
            for Ns in N_S_LIST:
                phi_g = evolve_causal_wave(phi0_g, props[Ns], slab_bounds, m * m, lam=0.0, n_picard=5)
                phi_np = phi_g.cpu().numpy()
                err = phi_np - ref_np
                s2_last = float(np.mean(err[last_mask] ** 2) / np.mean(ref_np[last_mask] ** 2))
                s2_testA[(m, Ns)].append(s2_last)
                for s in range(10):
                    sm = slab_masks[s]
                    s2_slabs_testA[(m, Ns)][seed_idx, s] = float(np.mean(err[sm] ** 2) / np.mean(ref_np[sm] ** 2))
                    if abs(m - 0.10) < 1e-6:
                        mean_bias_m010[Ns][seed_idx, s] = float(np.mean(err[sm]))

        # Run nonlinear self-interaction at m = 0.10
        m_nl = 0.10
        for lam in LAMBDAS:
            ref_nl, _ = solve_ode_nonlinear(t_np, m_nl, lam)
            for Ns in N_S_LIST:
                phi_g = evolve_causal_wave(phi0_g, props[Ns], slab_bounds, m_nl * m_nl, lam=lam, n_picard=5)
                phi_np = phi_g.cpu().numpy()
                err = phi_np - ref_nl
                s2_last = float(np.mean(err[last_mask] ** 2) / np.mean(ref_nl[last_mask] ** 2))
                s2_nonlin[(lam, Ns)].append(s2_last)
                for s in range(10):
                    sm = slab_masks[s]
                    s2_nonlin_slabs[(lam, Ns)][seed_idx, s] = float(np.mean(err[sm] ** 2) / np.mean(ref_nl[sm] ** 2))

        del t_g, x_g, rows, cols, nls, props
        torch.cuda.empty_cache()

    log(f"  [Test A 20 seeds x (6 masses + 4 lambdas) x 3 N_s finished in {time.time() - t_spr:.1f}s]")

    # Control 1: m = 0 exactness
    for Ns in N_S_LIST:
        st0 = stats_20(s2_testA[(0.0, Ns)])
        log(f"[Control 1] m=0, N_s={Ns:2d}: s^2(T=10) mean={st0['mean']:.2e}, max={st0['max']:.2e}")
        assert st0["max"] < 1e-10

    # Control 2: Ensemble-mean unbiasedness at m = 0.10
    log("[Control 2] Ensemble mean bias E[phi_cs - cos(0.1*t)] at last slab (t in [9,10]):")
    for Ns in N_S_LIST:
        b_arr = mean_bias_m010[Ns][:, -1]
        st_b = stats_20(b_arr)
        se = st_b["sd"] / math.sqrt(N_SEEDS)
        log(f"  N_s={Ns:2d}: bias = {st_b['mean']:+.4f} +/- {se:.4f} (s.e.m.), t-stat = {st_b['mean']/max(se,1e-12):+.2f}")

    # Control 3: Continuum density convergence (rho=1 vs rho=2 on T=8, R0=10, m=0.10, 10 seeds)
    log("[Control 3] Density convergence (rho=1 vs rho=2, T=8, R0=10, m=0.10, 10 seeds):")
    rho_res = {}
    for rho_val in [1.0, 2.0]:
        vals_ns = {Ns: [] for Ns in N_S_LIST}
        for si in range(10):
            rng = np.random.default_rng(615000 + si)
            t_np, x_np = sprinkle_frustum(rng, 8.0, 10.0, rho=rho_val)
            t_g, x_g, rows, cols, nls = build_layered_edges_gpu(t_np, x_np, max_ns=15)
            props, sb = build_slab_propagators(t_g, rows, cols, nls, 8.0, N_S_LIST, rho=rho_val, dt_slab=0.25)
            phi0_g = torch.ones_like(t_g)
            ref_np = np.cos(0.10 * t_np)
            lm = t_np >= 7.0
            for Ns in N_S_LIST:
                phi_np = evolve_causal_wave(phi0_g, props[Ns], sb, 0.01, lam=0.0).cpu().numpy()
                vals_ns[Ns].append(float(np.mean((phi_np[lm] - ref_np[lm]) ** 2) / np.mean(ref_np[lm] ** 2)))
            del t_g, x_g, rows, cols, nls, props
            torch.cuda.empty_cache()
        rho_res[rho_val] = {Ns: stats_20(vals_ns[Ns]) for Ns in N_S_LIST}
    for Ns in N_S_LIST:
        r1, r2 = rho_res[1.0][Ns]["mean"], rho_res[2.0][Ns]["mean"]
        log(f"  N_s={Ns:2d}: s^2(rho=1)={r1:.4e}, s^2(rho=2)={r2:.4e}, ratio rho2/rho1={r2/r1:.3f}")

    # ---- PART B: Test A Headline Scaling (m^p_m * t^p_t, N_s suppression) ----
    log("\n--- PART B: 3+1D MASSIVE SCALING (Test A, cos(m*t), T=10, 20 seeds) ---")
    log(f"  {'m':>5s} {'Ns':>3s} | {'s^2(T=9..10) mean':>18s} {'SD':>10s} {'95% CI':>10s} {'[min, max]':>21s} | {'p_t (t^p)':>9s}")
    t_mids = 0.5 * (slab_edges[:-1] + slab_edges[1:])
    for Ns in N_S_LIST:
        for m in MASSES[1:]:
            st = stats_20(s2_testA[(m, Ns)])
            # Fit power law in t over slabs 2..9 (t in 2.5..9.5)
            y_t = np.mean(s2_slabs_testA[(m, Ns)], axis=0)[2:]
            p_t = float(np.polyfit(np.log(t_mids[2:]), np.log(np.maximum(y_t, 1e-30)), 1)[0])
            log(f"  {m:5.2f} {Ns:3d} | {st['mean']:18.4e} {st['sd']:10.2e} {st['ci95']:10.2e} [{st['min']:.2e}, {st['max']:.2e}] | {p_t:9.2f}")

    # Fit mass exponent p_m across m in [0.04..0.22] for each N_s
    log("\n  Mass-scaling power-law fits s^2(T=9.5) = C * m^(p_m):")
    ms_arr = np.array(MASSES[1:])
    fit_pm = {}
    for Ns in N_S_LIST:
        ys = np.array([stats_20(s2_testA[(m, Ns)])["mean"] for m in ms_arr])
        slope, intercept = np.polyfit(np.log(ms_arr), np.log(ys), 1)
        C_fit = math.exp(intercept)
        # Local slopes
        loc = [math.log(ys[i + 1] / ys[i]) / math.log(ms_arr[i + 1] / ms_arr[i]) for i in range(len(ms_arr) - 1)]
        fit_pm[Ns] = (C_fit, float(slope), loc)
        log(f"    N_s={Ns:2d}: C={C_fit:.3e}, p_m = {slope:.3f}  (local slopes: {[round(x, 2) for x in loc]})")

    # ---- PART B2: Nonlinear Self-Interaction (lambda phi^3) ----
    log("\n--- PART B2: NONLINEAR SELF-INTERACTION (m=0.10, lambda phi^3, 20 seeds) ---")
    log(f"  {'lam':>6s} {'Ns':>3s} | {'s^2(T=9..10) mean':>18s} {'ratio to lam=0':>15s} {'p_t (t^p)':>9s} {'max/min':>9s}")
    for Ns in N_S_LIST:
        base_nl = stats_20(s2_nonlin[(0.0, Ns)])["mean"]
        for lam in LAMBDAS:
            st = stats_20(s2_nonlin[(lam, Ns)])
            y_t = np.mean(s2_nonlin_slabs[(lam, Ns)], axis=0)[2:]
            p_t = float(np.polyfit(np.log(t_mids[2:]), np.log(np.maximum(y_t, 1e-30)), 1)[0])
            log(f"  {lam:6.2f} {Ns:3d} | {st['mean']:18.4e} {st['mean']/base_nl:15.3f} {p_t:9.2f} {st['max']/max(st['min'],1e-30):9.2f}")

    # ---- PART C: Localized 3D Gaussian Packet & Swerve (T=6.0, R0=13.5, 20 seeds) ----
    log("\n--- PART C: LOCALIZED 3D PACKET & MOMENTUM SWERVE (T=6.0, R0=13.5, 20 seeds) ---")
    T_B, R0_B = 6.0, 13.5
    PKT_CONFIGS = [
        ("m=0.10, sig=1.2, k0=0.8", 0.10, 1.2, 0.8),
        ("m=0.20, sig=1.2, k0=0.8", 0.20, 1.2, 0.8),
        ("m=0.10, sig=1.8, k0=0.8", 0.10, 1.8, 0.8),
        ("m=0.10, sig=1.2, k0=0.3", 0.10, 1.2, 0.3),
    ]
    pkt_results = {}
    t_pkt = time.time()
    # Pre-sprinkle 20 frustums for Test B so all configs share identical geometries
    frustums_B = []
    for si in range(N_SEEDS):
        rng = np.random.default_rng(618000 + si)
        t_np, x_np = sprinkle_frustum(rng, T_B, R0_B, rho=1.0)
        frustums_B.append((t_np, x_np))

    for cname, m_p, sig_p, k0_p in PKT_CONFIGS:
        pkt_results[cname] = {Ns: {"s2": [], "d_kz": [], "d_k2": []} for Ns in N_S_LIST}

    for si, (t_np, x_np) in enumerate(frustums_B):
        t_g, x_g, rows, cols, nls = build_layered_edges_gpu(t_np, x_np, max_ns=15)
        props, slab_bounds = build_slab_propagators(t_g, rows, cols, nls, T_B, N_S_LIST, rho=1.0, dt_slab=0.25)
        lm_g = (t_g >= T_B - 1.0) & (t_g <= T_B)
        x_slab = x_g[lm_g]
        for cname, m_p, sig_p, k0_p in PKT_CONFIGS:
            ref_re, ref_im, f0_re, f0_im = build_packet_fields_gpu(t_g, x_g, m_p, sig=sig_p, k0=k0_p, z0=-2.0)
            p_ref = (ref_re[lm_g] ** 2 + ref_im[lm_g] ** 2).mean()
            for Ns in N_S_LIST:
                cs_re = evolve_causal_wave(f0_re, props[Ns], slab_bounds, m_p * m_p)
                cs_im = evolve_causal_wave(f0_im, props[Ns], slab_bounds, m_p * m_p)
                err2 = ((cs_re[lm_g] - ref_re[lm_g]) ** 2 + (cs_im[lm_g] - ref_im[lm_g]) ** 2).mean()
                s2_val = float(err2 / p_ref)
                sw = measure_packet_swerve(x_slab, cs_re[lm_g], cs_im[lm_g], ref_re[lm_g], ref_im[lm_g], k0=k0_p)
                pkt_results[cname][Ns]["s2"].append(s2_val)
                pkt_results[cname][Ns]["d_kz"].append(sw["d_mean_kz"])
                pkt_results[cname][Ns]["d_k2"].append(sw["d_k2_tot"])
        del t_g, x_g, rows, cols, nls, props
        torch.cuda.empty_cache()

    log(f"  [Test B 20 seeds x 4 packet configs x 3 N_s finished in {time.time() - t_pkt:.1f}s]")
    log(f"  {'config':25s} {'Ns':>3s} | {'s^2(T=5.5) mean':>15s} {'95% CI':>9s} | {'d<kz>':>11s} {'d<k^2>/T (m_P^3)':>18s}")
    for cname, m_p, sig_p, k0_p in PKT_CONFIGS:
        for Ns in N_S_LIST:
            s_st = stats_20(pkt_results[cname][Ns]["s2"])
            kz_st = stats_20(pkt_results[cname][Ns]["d_kz"])
            k2_st = stats_20(np.array(pkt_results[cname][Ns]["d_k2"]) / 5.5)
            log(f"  {cname:25s} {Ns:3d} | {s_st['mean']:15.3e} {s_st['ci95']:9.2e} | {kz_st['mean']:+11.3e} {k2_st['mean']:+18.3e}")

    # Extrapolation table using measured 3+1D p_m & p_t
    log("\n--- EXTRAPOLATION TO PHYSICAL SCALES (using measured 3+1D Test A fit) ---")
    for Ns in N_S_LIST:
        C_fit, pm_fit, _ = fit_pm[Ns]
        # Note s^2(t) ~ C_0 * m^p_m * t^p_t, where C_fit was measured at T_avg ~ 9.5
        # Use p_t from m=0.07/0.10 to scale to T_AGE_LP
        y_t = np.mean(s2_slabs_testA[(0.10, Ns)], axis=0)[2:]
        pt_avg = float(np.polyfit(np.log(t_mids[2:]), np.log(np.maximum(y_t, 1e-30)), 1)[0])
        C_0 = C_fit / (9.5 ** pt_avg)
        m_e_pl = M_E_GEV / M_PL_GEV
        m_nu_pl = M_NU_GEV / M_PL_GEV
        s2_e_138 = C_0 * (m_e_pl ** pm_fit) * (T_AGE_LP ** pt_avg)
        s2_nu_138 = C_0 * (m_nu_pl ** pm_fit) * (T_AGE_LP ** pt_avg)
        # Swerve estimate from measured d<k^2>/T at m=0.10, scaled as (m_phys/0.10)^pm_fit
        d_k2_T_sim = abs(stats_20(np.array(pkt_results["m=0.10, sig=1.2, k0=0.8"][Ns]["d_k2"]) / 5.5)["mean"])
        k_nu_GeV3 = d_k2_T_sim * ((m_nu_pl / 0.10) ** pm_fit) * (M_PL_GEV ** 3)
        k_e_GeV3 = d_k2_T_sim * ((m_e_pl / 0.10) ** pm_fit) * (M_PL_GEV ** 3)
        log(f"  N_s={Ns:2d} (p_m={pm_fit:.2f}, p_t={pt_avg:.2f}): "
            f"s^2_e(13.8Gyr)={s2_e_138:.2e}, s^2_nu={s2_nu_138:.2e} | "
            f"swerve k_nu={k_nu_GeV3:.2e} GeV^3, k_e={k_e_GeV3:.2e} GeV^3 (KM limit: 1e-61)")

    out_txt = os.path.join(HERE, "r615_output.txt")
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    # Save JSON summary
    summary = {
        "fit_pm": {str(Ns): {"C": fit_pm[Ns][0], "p_m": fit_pm[Ns][1], "local_slopes": fit_pm[Ns][2]} for Ns in N_S_LIST},
        "testA": {f"m={m}_Ns={Ns}": stats_20(s2_testA[(m, Ns)]) for m in MASSES for Ns in N_S_LIST},
        "nonlin": {f"lam={lam}_Ns={Ns}": stats_20(s2_nonlin[(lam, Ns)]) for lam in LAMBDAS for Ns in N_S_LIST},
        "rho_conv": {str(rv): {str(Ns): rho_res[rv][Ns] for Ns in N_S_LIST} for rv in [1.0, 2.0]},
        "elapsed_s": time.time() - t0,
    }
    with open(os.path.join(HERE, "r615_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    # ---- Figures (3-panel summary, CLAUDE.md palette) ----
    style(plt)
    fig, axs = plt.subplots(1, 3, figsize=(16.5, 5.0), layout="constrained")

    # Panel 1: s^2 vs m for N_s = 0, 3, 15 (with slope reference)
    ax = axs[0]
    cols = {0: S2, 3: S1, 15: S3}
    for Ns in N_S_LIST:
        means = [stats_20(s2_testA[(m, Ns)])["mean"] for m in ms_arr]
        cis = [stats_20(s2_testA[(m, Ns)])["ci95"] for m in ms_arr]
        ax.errorbar(ms_arr, means, yerr=cis, fmt="o-", color=cols[Ns], capsize=3,
                    label=f"$N_s={Ns}$ ($p_m={fit_pm[Ns][1]:.2f}$)")
    ax.set_xscale("log")
    ax.set_yscale("log")
    # Reference m^2 and m^4 lines
    m_ref = np.array([0.04, 0.22])
    y0_base = stats_20(s2_testA[(0.10, 0)])["mean"]
    ax.plot(m_ref, y0_base * (m_ref / 0.10) ** 2, color=MUTED, ls="--", lw=1.1, label="$\\propto m^2$ ref")
    ax.plot(m_ref, y0_base * (m_ref / 0.10) ** 4, color=INK_2, ls=":", lw=1.1, label="$\\propto m^4$ ref")
    ax.set_xlabel("Mass $m$ (Planck units)")
    ax.set_ylabel("Error power $s^2(T=9.5)$")
    ax.set_title("3+1D mass scaling across 20 seeds")
    ax.legend(loc="upper left", fontsize=8)

    # Panel 2: s^2(t) growth vs time (linear vs nonlinear lambda=0.08 at m=0.10, N_s=0 vs 15)
    ax = axs[1]
    for (lam, Ns, col, ls, lbl) in [
        (0.0, 0, S2, "--", "$\\lambda=0, N_s=0$"),
        (0.08, 0, S2, "-", "$\\lambda=0.08, N_s=0$"),
        (0.08, 15, S1, "-", "$\\lambda=0.08, N_s=15$"),
    ]:
        y_m = np.mean(s2_nonlin_slabs[(lam, Ns)], axis=0)
        y_se = np.std(s2_nonlin_slabs[(lam, Ns)], axis=0, ddof=1) / math.sqrt(N_SEEDS)
        ax.errorbar(t_mids, y_m, yerr=1.96 * y_se, color=col, ls=ls, marker="o", ms=3.5, capsize=2, label=lbl)
    ax.set_yscale("log")
    ax.set_xlabel("Time $t$ (Planck units)")
    ax.set_ylabel("Error power $s^2(t)$")
    ax.set_title("Self-interaction ($\\lambda\\phi^3$, $m=0.10$)")
    ax.legend(loc="lower right", fontsize=8)

    # Panel 3: Packet s^2 and smearing suppression across N_s (Test B vs Test A)
    ax = axs[2]
    ns_x = np.array([1, 4, 16])  # N_s + 1
    for cname, lbl, col in [
        ("m=0.10, sig=1.2, k0=0.8", "Packet $m=0.10, \\sigma=1.2$", S1),
        ("m=0.20, sig=1.2, k0=0.8", "Packet $m=0.20, \\sigma=1.2$", S2),
        ("m=0.10, sig=1.8, k0=0.8", "Packet $m=0.10, \\sigma=1.8$", S3),
    ]:
        ym = [stats_20(pkt_results[cname][Ns]["s2"])["mean"] for Ns in N_S_LIST]
        yc = [stats_20(pkt_results[cname][Ns]["s2"])["ci95"] for Ns in N_S_LIST]
        ax.errorbar(ns_x, ym, yerr=yc, fmt="s-", color=col, capsize=3, label=lbl)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xticks(ns_x)
    ax.set_xticklabels(["$N_s=0$\n(links)", "$N_s=3$", "$N_s=15$"])
    ax.set_xlabel("Layer smearing $N_s + 1$")
    ax.set_ylabel("Packet error power $s^2(T=5.5)$")
    ax.set_title("3+1D wave packet error vs smearing")
    ax.legend(loc="lower left", fontsize=8)

    fig_path = os.path.join(HERE, "r615_causal_set_3plus1d.png")
    fig.savefig(fig_path, dpi=150, bbox_inches="tight")
    log(f"\n[done in {time.time() - t0:.1f}s] saved {out_txt} and {fig_path}")


if __name__ == "__main__":
    main()
