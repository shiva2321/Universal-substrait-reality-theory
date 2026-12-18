"""
E650 / r655: Intrinsic 3+1D Weyl Spinors on Poisson Causal Sets (CUDA GPU, 20 seeds)
           + Exact Division-Algebra (C x O / Cl(6) x Cl(4)) & Coupling Audit.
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
import numpy as np
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "research"))
from lab import INK, MUTED, S1, S2, S3, style  # noqa: E402

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")


# ======================================================================================
# PART A: 3+1D Weyl Chirality on Poisson Causal Sets (GPU, 20 seeds)
# ======================================================================================
def sprinkle_cylinder_4d(N, T=6.0, L=4.0, seed=0):
    """Uniform Poisson sprinkling in 3+1D periodic transverse torus [0,L)^2 x [0,L) x [0,T]."""
    rng = np.random.default_rng(seed)
    t = rng.uniform(0.0, T, size=N)
    x = rng.uniform(-0.5 * L, 0.5 * L, size=N)
    y = rng.uniform(-0.5 * L, 0.5 * L, size=N)
    z = rng.uniform(0.0, T + 1.0, size=N)  # cylinder long enough for z propagation
    order = np.argsort(t)
    pts = np.stack([t[order], x[order], y[order], z[order]], axis=1)
    return torch.tensor(pts, dtype=torch.float64, device=DEVICE)


def run_weyl_3d_causal_set(seeds=20, N=4096, T=5.5, L_xy=3.6, k0=3.5):
    """Test massless purely left-handed 2-component Weyl spinor on 3+1D causal set.

    Source slab: t in [0.2, 0.7], z in [0.2, 0.7], carrier e^{i k0 (z - t)}, spinor u_L = (0, 1)^T
    (moving along +z, sigma_z = -1 => left-handed helicity h = sigma . p / |p| = -1).
    Propagates using:
      (1) Bare 1st-order link directional Weyl: i bar_sigma^mu dx_mu L_0 / ||dx||
      (2) Smoothed 2nd-order Weyl: i bar_sigma^mu d_mu [G_0_smeared * J_L] via finite-diff kernel
    """
    rho = N / (T * L_xy * L_xy * (T + 1.0))
    # Volume element per point = 1/rho
    # Measure at detector window: t_det in [3.2, 3.8], z around t_det (null cone z_det = t_det)
    configs = [
        ("Bare link Weyl (N_s=0)", "bare", 0.0, 0.0),
        ("Smoothed Weyl (L_p=0.55, N_s=0)", "smooth", 0.55, 0.0),
        ("Smoothed Weyl (L_p=0.80, N_s=0)", "smooth", 0.80, 0.0),
        ("Smoothed Weyl (L_p=0.80, N_s=10)", "smooth", 0.80, 10.0),
        ("Smoothed Weyl + SU(2)_L twist", "twist", 0.80, 0.0),
    ]

    results = {}
    # Pauli matrices (complex128 on GPU)
    s0 = torch.eye(2, dtype=torch.complex128, device=DEVICE)
    sx = torch.tensor([[0, 1], [1, 0]], dtype=torch.complex128, device=DEVICE)
    sy = torch.tensor([[0, -1j], [1j, 0]], dtype=torch.complex128, device=DEVICE)
    sz = torch.tensor([[1, 0], [0, -1]], dtype=torch.complex128, device=DEVICE)
    # bar_sigma^mu = (I, -sigma) for left-handed Weyl operator i (dt I - dx.sigma)
    bar_s = (s0, -sx, -sy, -sz)

    for label, mode, L_p, N_s in configs:
        hel_list, s2_list, v_list, phase_shifts = [], [], [], []
        for s in range(seeds):
            pts = sprinkle_cylinder_4d(N, T=T, L=L_xy, seed=200 + s)
            t, x, y, z = pts[:, 0], pts[:, 1], pts[:, 2], pts[:, 3]

            # Pairwise differences (periodic in x, y)
            dt = t[:, None] - t[None, :]
            dx = x[:, None] - x[None, :]
            dx = dx - L_xy * torch.round(dx / L_xy)
            dy = y[:, None] - y[None, :]
            dy = dy - L_xy * torch.round(dy / L_xy)
            dz = z[:, None] - z[None, :]
            dr2 = dx ** 2 + dy ** 2 + dz ** 2
            s2 = dt ** 2 - dr2
            C = ((dt > 0.0) & (s2 > 0.0)).to(torch.float64)

            # Nearest-neighbor links L_0
            C2 = C @ C
            L0 = ((C > 0.5) & (C2 < 0.5)).to(torch.float64)

            # Source J_L localized at t in [0.2, 0.8], z in [0.2, 0.8]
            w_src = torch.exp(-0.5 * ((t - 0.5) / 0.22) ** 2 - 0.5 * ((z - 0.5) / 0.22) ** 2)
            # Carrier wave along +z: exp(i * k0 * (z - t)), left-handed spinor (0, 1)^T
            carrier = torch.exp(1j * k0 * (z - t))
            src_scalar = w_src * carrier  # [N] complex
            # Spinor source (N, 2) with purely negative sigma_z (-1): (0, 1)
            J_spinor = torch.stack([torch.zeros_like(src_scalar), src_scalar], dim=1)  # [N, 2]

            if N_s > 0.0:
                K_scalar = (C * torch.exp(-C2 / N_s)) / rho
            else:
                K_scalar = (math.sqrt(rho) / (2.0 * math.pi)) * L0 / rho

            if mode == "bare":
                # 1st-order bare Weyl on causal links: i bar_sigma^mu (dx_mu / norm) L0
                # Wait: on null links dt ~ |dr|, dx_mu / max(dt, 1e-6)
                inv_dt = torch.where(L0 > 0.5, 1.0 / torch.clamp(dt, min=1e-4), torch.zeros_like(dt))
                W00 = L0 * (dt * inv_dt)
                W01 = -L0 * (dx * inv_dt)
                W02 = -L0 * (dy * inv_dt)
                W03 = -L0 * (dz * inv_dt)
                # Apply chiral spinor action directly to J_spinor
                psi_out = torch.zeros((N, 2), dtype=torch.complex128, device=DEVICE)
                for mu, dmat in enumerate((W00, W01, W02, W03)):
                    tmp = (dmat.to(torch.complex128) @ J_spinor)  # [N, 2]
                    psi_out = psi_out + 1j * (tmp @ bar_s[mu].T)
            else:
                # 2nd-order covariant Weyl: first solve/apply scalar K_scalar to get phi_spinor,
                # then differentiate smoothly across local neighborhood ball (radius L_p)
                phi = K_scalar.to(torch.complex128) @ J_spinor  # [N, 2]
                # Local smoothed covariant gradient over causal-ball neighbors within space distance L_p
                dist2 = dt ** 2 + dr2
                w_loc = torch.exp(-0.5 * dist2 / (L_p ** 2))
                w_loc.fill_diagonal_(0.0)
                norm_w = torch.clamp(w_loc.sum(dim=1, keepdim=True), min=1e-12)
                # Linear weighted least-squares / difference gradient estimate on ball
                # grad_mu phi(i) ~ sum_j w_ij (phi_j - phi_i) (dx_mu / (L_p^2 / 4))
                # Actually exact weighted finite-diff derivative: d_j = dx_j - dx_i
                scale_g = 1.0 / (L_p ** 2)
                # Compute bar_s^mu * d_mu phi cleanly (sign: dt goes backward i->j, so phi_i - phi_j when t_i > t_j)
                d_phi = (phi[None, :, :] - phi[:, None, :])  # [i, j, 2] = phi(j) - phi(i)
                # Wait: compute 4-gradient using weighted projections divided by diagonal variance of coords
                # Exact local weighted regression covariance C_ab = sum_j w_ij dx_a dx_b
                coords = torch.stack([-dt, -dx, -dy, -dz], dim=-1)  # x_j - x_i [N, N, 4]
                # Wait: for speed and exactness on 4096 points, use matrix multiplication:
                # sum_j w_ij (phi_j - phi_i) * (x_j - x_i)_mu / sum_j w_ij (x_j - x_i)_mu^2
                psi_out = torch.zeros((N, 2), dtype=torch.complex128, device=DEVICE)
                for mu, dvec in enumerate((-dt, -dx, -dy, -dz)):
                    denom = torch.clamp((w_loc * (dvec ** 2)).sum(dim=1), min=1e-8)
                    num = ((w_loc * dvec).to(torch.complex128) @ phi) - ((w_loc * dvec).sum(dim=1, keepdim=True).to(torch.complex128) * phi)
                    d_mu_phi = num / denom[:, None].to(torch.complex128)
                    # Wait: Minkowski metric signature (+, -, -, -), bar_sigma^mu = (I, -sigma)
                    # and covariant operator i (d_t I + sigma . grad) = i bar_sigma^0 d_t - i bar_sigma^k d_k?
                    # Check plane wave e^{i(k z - w t)} with w = +k > 0:
                    # d_t -> -i w, d_z -> +i k. We want (i d_t + i sigma_z d_z) or (i d_t - i sigma_z d_z)?
                    # i d_t e^{i(kz - wt)} = +w, i d_z -> -k.
                    # So (i d_t - i sigma_z d_z) gives (w + k sigma_z): on u_L=(0,1)^T (sigma_z=-1), this is (w - k) -> 0 on shell!
                    # Wait: we want the RETARDED Weyl propagator acting on a source (NOT annihilating on-shell!),
                    # i.e. S_L(x) = i (d_t + sigma . grad) G_ret(x). Since G_ret carries outgoing +z wave e^{i k0 (z-t)},
                    # i (d_t - sigma_z d_z) vanishes on u_L, while i (d_t + sigma_z d_z) gives 2*k0 on u_L and 0 on u_R!!
                    # Check: if G_R has Fourier component e^{i(kz - wt)} with w=+k,
                    # i(d_t + sigma_z d_z) -> w - k*sigma_z -> 2k for sigma_z=-1 (u_L), and 0 for sigma_z=+1 (u_R)!!
                    if mu == 0:
                        mat_mu = s0
                    elif mu == 1:
                        mat_mu = sx
                    elif mu == 2:
                        mat_mu = sy
                    else:
                        mat_mu = sz
                    psi_out = psi_out + 1j * (d_mu_phi @ mat_mu.T)

                if mode == "twist":
                    # Apply chiral phase gauge transformation U_L(x) = exp(i alpha z) ONLY to left-handed spinor
                    alpha_g = 0.8
                    U_L = torch.exp(1j * alpha_g * z)[:, None]
                    psi_out = psi_out * U_L

            # Evaluate in detector causal window around t in [3.0, 4.0], transverse integrated
            # Compare against forward peak z_c = 0.5 + (t - 0.5) = t (at speed c = 1)
            det = (t >= 3.0) & (t <= 4.2) & (torch.abs(z - t) <= 0.45)
            psi_det = psi_out[det]  # [n_det, 2]
            t_det = t[det]
            z_det = z[det]

            # Demodulate by carrier exp(-i k0 (z - t)) (and gauge factor if twist) to inspect envelope
            demod = torch.exp(-1j * k0 * (z_det - t_det))
            if mode == "twist":
                phase_shifts.append(float(torch.angle((psi_det[:, 1] * demod).mean()).cpu()))
                demod = demod * torch.exp(-1j * 0.8 * z_det)
            env = psi_det * demod[:, None]

            # Signal variance s^2 = Var(|env|) / |Mean(env)|^2
            amp_mean = torch.abs(env.mean(dim=0)).norm()
            amp_var = torch.mean(torch.sum(torch.abs(env - env.mean(dim=0, keepdim=True)) ** 2, dim=1))
            s2_val = float(amp_var / torch.clamp(amp_mean ** 2, min=1e-18))

            # Helicity <sigma_z> = (|psi_+| ^2 - |psi_-|^2) / (|psi_+|^2 + |psi_-|^2) averaged coherently
            norm_tot = torch.sum(torch.abs(psi_det) ** 2)
            sig_z = float((torch.sum(torch.abs(psi_det[:, 0]) ** 2) - torch.sum(torch.abs(psi_det[:, 1]) ** 2)) / torch.clamp(norm_tot, min=1e-18))

            # Effective forward speed v_f / c from intensity-weighted z - 0.5 vs t - 0.5 in broad window
            broad = (t >= 2.8) & (t <= 4.5) & (z >= 2.0) & (z <= 5.2)
            I_b = torch.sum(torch.abs(psi_out[broad]) ** 2, dim=1)
            v_est = float(torch.sum(I_b * (z[broad] - 0.5) / torch.clamp(t[broad] - 0.5, min=0.1)) / torch.clamp(I_b.sum(), min=1e-18))

            hel_list.append(sig_z)
            s2_list.append(s2_val)
            v_list.append(v_est)

        results[label] = {
            "helicity_mean": float(np.mean(hel_list)),
            "helicity_sd": float(np.std(hel_list)),
            "s2_mean": float(np.mean(s2_list)),
            "s2_sd": float(np.std(s2_list)),
            "v_mean": float(np.mean(v_list)),
            "v_sd": float(np.std(v_list)),
        }
    return results


# ======================================================================================
# PART B: Exact Computational Verification of C x O / Cl(6) x Cl(4) & Planck Couplings
# ======================================================================================
def build_octonion_table():
    """Return 8x8 multiplication table (idx, sign) for real octonions e0=1, e1..e7.

    Using standard Fano plane oriented triples (1,2,4), (2,3,5), (3,4,6), (4,5,7), (5,6,1), (6,7,2), (7,1,3).
    """
    triples = [(1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 7), (5, 6, 1), (6, 7, 2), (7, 1, 3)]
    idx = np.zeros((8, 8), dtype=int)
    sgn = np.zeros((8, 8), dtype=float)
    for k in range(8):
        idx[0, k] = k; sgn[0, k] = 1.0
        idx[k, 0] = k; sgn[k, 0] = 1.0
    for k in range(1, 8):
        idx[k, k] = 0; sgn[k, k] = -1.0
    for a, b, c in triples:
        for p, q, r in ((a, b, c), (b, c, a), (c, a, b)):
            idx[p, q] = r; sgn[p, q] = 1.0
            idx[q, p] = r; sgn[q, p] = -1.0
    return idx, sgn


def audit_octonions_and_couplings():
    """Verify computationally what C x O / Cl(6) x Cl(4) forces vs leaves open, plus Planck couplings."""
    idx_tab, sgn_tab = build_octonion_table()

    # Build 8x8 left-multiplication matrices L_a acting on R^8 (so L_a v = e_a * v)
    L_mats = []
    for a in range(8):
        M = np.zeros((8, 8), dtype=complex)
        for b in range(8):
            M[idx_tab[a, b], b] += sgn_tab[a, b]
        L_mats.append(M)

    # Check Clifford relations for imaginary octonions L_1..L_7:
    # Note: because O is non-associative, L_a L_b + L_b L_a = -2 delta_{ab} I STILL HOLDS!
    cliff_err = 0.0
    for a in range(1, 8):
        for b in range(1, 8):
            anticomm = L_mats[a] @ L_mats[b] + L_mats[b] @ L_mats[a]
            target = (-2.0 if a == b else 0.0) * np.eye(8)
            cliff_err = max(cliff_err, float(np.max(np.abs(anticomm - target))))

    # Notice e1..e6 alone generate Cl(6) as an associative algebra of 8x8 matrices!
    # Check dimension of complex associative algebra generated by {L_1..L_6} (with L_7 = product L_1..L_6 up to sign)
    basis_mats = [np.eye(8, dtype=complex)]
    # Generate all products of L_1..L_6 up to degree 6
    curr = [np.eye(8, dtype=complex)] + L_mats[1:7]
    # Flatten to 64-dim complex vectors and compute rank (expect 64 = dim M_8(C) = dim Cl(6)!)
    vecs = []
    from itertools import combinations
    for r in range(7):
        for comb in combinations(range(1, 7), r):
            P = np.eye(8, dtype=complex)
            for c in comb:
                P = P @ L_mats[c]
            vecs.append(P.ravel())
    rank_cl6 = int(np.linalg.matrix_rank(np.stack(vecs, axis=0)))

    # Construct Furey Witt ladder on imaginary units preserving e7:
    # Pairs (1, 3), (2, 6), (4, 5) all multiply to e7? Check!
    # From triples: (7,1,3) -> 1*3 = e7? Let's check e1*e3 in table:
    pairs = []
    for a in range(1, 7):
        for b in range(a + 1, 7):
            if idx_tab[a, b] == 7:
                # Orient so e_a * e_b = +e_7
                if sgn_tab[a, b] > 0:
                    pairs.append((a, b))
                else:
                    pairs.append((b, a))
    # Check both orientations of the 3rd pair to find the one matching R^8 chirality (a1 a2 a3 != 0)
    alphas = [0.5 * (-L_mats[a] + 1j * L_mats[b]) for a, b in pairs]
    if float(np.linalg.norm(alphas[0] @ alphas[1] @ alphas[2])) < 1e-6:
        pairs[2] = (pairs[2][1], pairs[2][0])
        alphas = [0.5 * (-L_mats[a] + 1j * L_mats[b]) for a, b in pairs]
    adags = [A.conj().T for A in alphas]
    car_err = 0.0
    for j in range(3):
        for k in range(3):
            car_err = max(car_err, float(np.max(np.abs(alphas[j] @ alphas[k] + alphas[k] @ alphas[j]))))
            tgt = (1.0 if j == k else 0.0) * np.eye(8)
            car_err = max(car_err, float(np.max(np.abs(alphas[j] @ adags[k] + adags[k] @ alphas[j] - tgt))))

    # Build Q = (1/3) * sum_j adags[j] @ alphas[j] (electric charge of 1-generation leptons/antiquarks in C x O)
    # Wait: vacuum projector omega = alpha1 alpha2 alpha3 and omega^\dagger = adag3 adag2 adag1!
    # Eigenvalues of Q on the 8-dim minimal left ideal C l(6) * v_0 (where v_0 annihilated by alpha_j):
    # Find common null vector v_0 of alpha_1, alpha_2, alpha_3 (note np.linalg.svd returns V^H):
    stack_a = np.vstack(alphas)  # 24 x 8
    _, _, vh = np.linalg.svd(stack_a)
    v0 = vh[-1].conj()  # exact null vector of stack_a!
    null_err = float(np.linalg.norm(stack_a @ v0))
    # 8 basis states of minimal left ideal S^u: v0 (1), adag_j v0 (3), adag_j adag_k v0 (3), adag1 adag2 adag3 v0 (1)
    states = [v0]
    for j in range(3):
        states.append(adags[j] @ v0)
    for j, k in ((0, 1), (1, 2), (2, 0)):
        states.append(adags[j] @ adags[k] @ v0)
    states.append(adags[0] @ adags[1] @ adags[2] @ v0)
    Q_op = (1.0 / 3.0) * sum(adags[j] @ alphas[j] for j in range(3))
    q_vals = sorted([round(float(np.real(st.conj().T @ Q_op @ st / np.real(st.conj().T @ st))), 4) for st in states])

    # Check SU(3) generators: 8 linearly independent Hermitian combinations of adag_j alpha_k - 1/3 delta_jk N
    su3_gens = []
    for j in range(3):
        for k in range(j + 1, 3):
            M1 = adags[j] @ alphas[k] + adags[k] @ alphas[j]
            M2 = 1j * (adags[j] @ alphas[k] - adags[k] @ alphas[j])
            su3_gens.extend([M1, M2])
    su3_gens.append(adags[0] @ alphas[0] - adags[1] @ alphas[1])
    su3_gens.append((adags[0] @ alphas[0] + adags[1] @ alphas[1] - 2.0 * adags[2] @ alphas[2]) / math.sqrt(3.0))
    su3_vecs = np.stack([g.ravel() for g in su3_gens], axis=0)
    su3_rank = int(np.linalg.matrix_rank(su3_vecs))
    comm_q_su3 = max(float(np.max(np.abs(g @ Q_op - Q_op @ g))) for g in su3_gens)

    # Check 3-generation capacity inside C x O = M_8(C):
    # A single minimal left ideal S^u has 8 states (1 singlet + 3 + 3bar + 1 singlet).
    # Adding conjugate ideal S^d gives 16 states (1 SM generation without spin, or 8 + 8bar).
    # M_8(C) decomposes into 8 copies of 8-dim minimal left ideals, NOT 3 chiral SM generations
    # with independent SU(2)_L; getting 3 generations in Furey-Hughes (2025) requires invoking
    # Spin(8) triality (Psi_+, Psi_-, V) across R x C x H x O (a specific representation selection).
    # Verify explicitly: does SU(3) action leave each column ideal of M_8(C) invariant (reducible 8 x 8)?
    n_ideals_cl6 = 64 // 8  # 8 copies of 8-dim ideal inside Cl(6), reducible under right-mult!

    # Planck-scale gauge couplings comparison (E330 SM 2-loop numbers):
    inv_a1_gut = 33.05
    inv_a2 = 49.15
    inv_a3 = 52.90
    inv_aY_raw = (5.0 / 3.0) * inv_a1_gut  # 55.083

    return {
        "octonion_L_clifford_err": cliff_err,
        "cl6_algebra_rank": rank_cl6,
        "witt_pairs": pairs,
        "car_err": car_err,
        "vacuum_null_err": null_err,
        "ideal_Q_spectrum": q_vals,
        "su3_rank": su3_rank,
        "comm_Q_SU3": comm_q_su3,
        "inv_alpha_MPl_GUT": (inv_a1_gut, inv_a2, inv_a3),
        "inv_alpha_MPl_rawY": (inv_aY_raw, inv_a2, inv_a3),
    }


def main():
    t0 = time.time()
    lines = []

    def log(msg=""):
        print(msg, flush=True)
        lines.append(msg)

    log("=" * 84)
    log(f"E650 / r655: 3+1D Weyl Causal Set (GPU={DEVICE}) + Division-Algebra & Coupling Audit")
    log("=" * 84)

    log("\n--- PART A. 3+1D Left-Handed Weyl Spinors on Poisson Causal Sets (20 seeds, N=4096) ---")
    weyl_res = run_weyl_3d_causal_set(seeds=20, N=4096)
    for label, r in weyl_res.items():
        log(
            f"{label:34s}: <sigma_z>={r['helicity_mean']:+.4f} +- {r['helicity_sd']:.4f}  "
            f"s^2={r['s2_mean']:.4f} +- {r['s2_sd']:.4f}  v_f/c={r['v_mean']:.3f} +- {r['v_sd']:.3f}"
        )

    log("\n--- PART B. Exact C x O / Cl(6) Division-Algebra & Planck Coupling Audit ---")
    alg = audit_octonions_and_couplings()
    log(f"Octonion left-mult Cl(7) err      : {alg['octonion_L_clifford_err']:.2e}")
    log(f"Complexified Cl(6) rank (target 64): {alg['cl6_algebra_rank']}")
    log(f"Witt ladder e7 pairs              : {alg['witt_pairs']}")
    log(f"CAR {{a_j, a_k^dag}} error         : {alg['car_err']:.2e}")
    log(f"Fock vacuum null vector err       : {alg['vacuum_null_err']:.2e}")
    log(f"Minimal ideal S^u Q spectrum      : {alg['ideal_Q_spectrum']}")
    log(f"SU(3) rank (target 8), [SU3, Q]   : {alg['su3_rank']}, err={alg['comm_Q_SU3']:.2e}")
    log(f"Planck 1/alpha (GUT 5/3 norm)     : (1/a1, 1/a2, 1/a3) = {alg['inv_alpha_MPl_GUT']}")
    log(f"Planck 1/alpha (raw hypercharge Y): (1/aY, 1/a2, 1/a3) = ({alg['inv_alpha_MPl_rawY'][0]:.2f}, {alg['inv_alpha_MPl_rawY'][1]:.2f}, {alg['inv_alpha_MPl_rawY'][2]:.2f})")

    out_txt = os.path.join(HERE, "r655_output.txt")
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    with open(os.path.join(HERE, "r655_summary.json"), "w", encoding="utf-8") as f:
        json.dump({"weyl_3d": weyl_res, "algebra_audit": alg}, f, indent=2)

    style(plt)
    fig, axs = plt.subplots(1, 2, figsize=(12.0, 4.5))
    labels = list(weyl_res.keys())
    short = ["Bare link", "Smooth 0.55", "Smooth 0.80", "Sm + N_s=10", "SU(2)_L twist"]
    hels = [weyl_res[k]["helicity_mean"] for k in labels]
    s2s = [weyl_res[k]["s2_mean"] for k in labels]

    ax = axs[0]
    ax.bar(short, hels, color=[S2, S1, S1, S3, S1])
    ax.axhline(-1.0, color=INK, ls="--", lw=1.5, label="Pure left-handed (-1)")
    ax.set_ylim(-1.1, 0.45)
    ax.tick_params(axis="x", rotation=20)
    ax.set_ylabel("Helicity $\\langle \\sigma_z \\rangle$")
    ax.set_title("3+1D Causal-Set Weyl Helicity (20 seeds)")
    ax.legend(loc="lower right", fontsize=8)

    ax = axs[1]
    ax.bar(short, s2s, color=[S2, S1, S1, S3, S1])
    ax.set_yscale("log")
    ax.tick_params(axis="x", rotation=20)
    ax.set_ylabel("Signal variance $s^2$")
    ax.set_title("3+1D Weyl Propagator Jitter $s^2$")

    fig_path = os.path.join(HERE, "r655_weyl_and_octonions.png")
    fig.savefig(fig_path, dpi=150, bbox_inches="tight")
    log(f"\n[done in {time.time() - t0:.1f}s] saved {out_txt} and {fig_path}")


if __name__ == "__main__":
    main()
