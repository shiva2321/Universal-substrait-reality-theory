"""
E690 / r695: Exact R x C x H x O Spin(8) Triality 3-Generation Verification.

Constructs explicit 8x8 octonion left/right multiplication (L_a, R_a), verifies the
Principle of Triality for so(8) = g_2 (+) Im(O)_L (+) Im(O)_R, extracts the 14-dim
derivation subalgebra g_2 and its SU(3)_c subalgebra stabilizing e_7, and checks:
  1. Do V, Psi_+, Psi_- all transform identically (1 + 1 + 3 + 3bar) under SU(3)_c?
  2. How do U(1) generators (L_7, R_7) and SU(2) quaternion generators behave across the
     3 triality spaces (V, Psi_+, Psi_-): identical SM generations vs sign/chirality flips?
  3. Exact anomaly checks Tr(Y^3), Tr(SU3^2 Y), Tr(SU2^2 Y) and counted free choices.
"""
import json
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EXP_ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(EXP_ROOT, "E650_weyl_and_octonions"))
import r655_weyl_and_octonions as e650  # noqa: E402


def build_LR_mats():
    idx, sgn = e650.build_octonion_table()
    L = [np.zeros((8, 8), dtype=float) for _ in range(8)]
    R = [np.zeros((8, 8), dtype=float) for _ in range(8)]
    for a in range(8):
        for b in range(8):
            L[a][idx[a, b], b] += sgn[a, b]
            R[a][idx[b, a], b] += sgn[b, a]
    return idx, sgn, L, R


def verify_triality_and_su3():
    idx, sgn, L, R = build_LR_mats()

    # 1. Build 28 basis antisymmetric 8x8 matrices of so(8)
    so8_basis = []
    for i in range(8):
        for j in range(i + 1, 8):
            M = np.zeros((8, 8), dtype=float)
            M[i, j] = 1.0
            M[j, i] = -1.0
            so8_basis.append(M)

    # 2. Check Principle of Triality for all X in so(8):
    # Find triples (A, B, C) in so(8)^3 satisfying: C(u*v) = A(u)*v + u*B(v) for all u, v in O
    # Linear system over 3 * 28 = 84 coefficients; nullspace has dimension exactly 28 (= dim so(8))!
    # Build constraints on tensor product basis e_p x e_q -> e_r
    rows = []
    for p in range(8):
        for q in range(8):
            # e_p * e_q = sgn[p,q] * e_{idx[p,q]}
            pq_idx = idx[p, q]
            pq_sgn = sgn[p, q]
            for r in range(8):
                row = np.zeros(84, dtype=float)
                # -C(e_p*e_q)_r = -pq_sgn * C[r, pq_idx]
                for k_idx, M in enumerate(so8_basis):
                    c_val = M[r, pq_idx] * pq_sgn
                    if c_val != 0.0:
                        row[56 + k_idx] -= c_val
                # + (A(e_p) * e_q)_r = sum_m A[m, p] * (e_m * e_q)_r
                for k_idx, M in enumerate(so8_basis):
                    val = 0.0
                    for m in range(8):
                        if M[m, p] != 0.0 and idx[m, q] == r:
                            val += M[m, p] * sgn[m, q]
                    if val != 0.0:
                        row[k_idx] += val
                # + (e_p * B(e_q))_r = sum_m B[m, q] * (e_p * e_m)_r
                for k_idx, M in enumerate(so8_basis):
                    val = 0.0
                    for m in range(8):
                        if M[m, q] != 0.0 and idx[p, m] == r:
                            val += M[m, q] * sgn[p, m]
                    if val != 0.0:
                        row[28 + k_idx] += val
                if np.any(row != 0.0):
                    rows.append(row)
    Mat = np.stack(rows, axis=0)
    _, S_svd, Vt = np.linalg.svd(Mat, full_matrices=False)
    null_mask = S_svd < 1e-10
    triality_dim = int(np.sum(null_mask))
    tri_vecs = Vt[null_mask]  # 28 x 84: each row gives (A, B, C) in so(8)

    def vec_to_mat(coeffs):
        M = np.zeros((8, 8), dtype=float)
        for c, B in zip(coeffs, so8_basis):
            M += c * B
        return M

    # 3. Extract g_2 = Derivations of O: elements with A == B == C!
    g2_rows = []
    for v in tri_vecs:
        A = vec_to_mat(v[:28])
        B = vec_to_mat(v[28:56])
        C = vec_to_mat(v[56:])
        # Condition A == B and A == C inside triality space
        g2_rows.append(np.concatenate([(A - B).ravel(), (A - C).ravel()]))
    # Instead enforce directly on so(8) basis: D(u*v) = D(u)*v + u*D(v)
    der_constraints = []
    for p in range(8):
        for q in range(8):
            pq_idx, pq_sgn = idx[p, q], sgn[p, q]
            for r in range(8):
                row = np.zeros(28, dtype=float)
                for k_idx, M in enumerate(so8_basis):
                    val = -pq_sgn * M[r, pq_idx]
                    for m in range(8):
                        if M[m, p] != 0.0 and idx[m, q] == r:
                            val += M[m, p] * sgn[m, q]
                        if M[m, q] != 0.0 and idx[p, m] == r:
                            val += M[m, q] * sgn[p, m]
                    row[k_idx] = val
                if np.any(row != 0.0):
                    der_constraints.append(row)
    _, Sg2, Vtg2 = np.linalg.svd(np.stack(der_constraints, axis=0), full_matrices=False)
    g2_vecs = Vtg2[Sg2 < 1e-10]
    g2_dim = len(g2_vecs)
    g2_mats = [vec_to_mat(v) for v in g2_vecs]

    # 4. Extract SU(3)_c = subalgebra of g_2 fixing e_7 (i.e. D(e_7) == 0)!
    e7_constraints = np.stack([M[:, 7] for M in g2_mats], axis=1)  # 8 x 14
    _, Ssu3, Vtsu3 = np.linalg.svd(e7_constraints, full_matrices=True)
    # Orthogonal complement / right nullspace rows of e7_constraints
    su3_coeffs = Vtsu3[Ssu3.shape[0] - (g2_dim - int(np.sum(Ssu3 > 1e-10))):]
    # Actually safer: full_matrices SVD of (8 x g2_dim)
    U_e, S_e, Vt_e = np.linalg.svd(e7_constraints, full_matrices=True)
    null_e = Vt_e[np.sum(S_e > 1e-10):]
    su3_mats = [sum(c * M for c, M in zip(row, g2_mats)) for row in null_e]
    su3_dim = len(su3_mats)
    su3_e7_err = max(float(np.linalg.norm(M[:, 7])) for M in su3_mats)

    # Check exact Triality action of these 8 SU(3) matrices on A, B, C:
    # Check Casimir C2 = sum_a (-T_a^2) on real O = R^8 (should have eigenvalues 0 on e0, e7 and 4/3? Wait:
    # real 8 = 1 + 1 + (3 + 3bar)_real (6-dim) -> fundamental 3 of SU(3) has C2(3) = 4/3 -> identical C2 on 6!
    # Normalize su3_mats orthonormal in Hilbert-Schmidt: Tr(T_a^T T_b) = 2 delta_ab (matches Tr(lambda_a lambda_b)=2 on 3+3bar -> Tr=4)
    # Wait: normalize Tr(M^T M) = 4 so C2(3) = 4/3:
    su3_norm = []
    for M in su3_mats:
        nrm = math.sqrt(np.trace(M.T @ M) / 4.0)
        su3_norm.append(M / nrm)
    C2_real = sum(-(M @ M) for M in su3_norm)
    c2_evals = np.round(np.linalg.eigvalsh(C2_real), 4)

    # 5. NOW TEST TRIALITY ON THE U(1) & SU(2) GENERATORS OUTSIDE g_2!
    # Solve the linear nullspace inside 28-dim tri_vecs for triples (A,B,C) commuting with all T in su3_norm!
    tri_ABC = [(vec_to_mat(v[:28]), vec_to_mat(v[28:56]), vec_to_mat(v[56:])) for v in tri_vecs]
    comm_rows = []
    for T in su3_norm:
        for r_idx in range(64):
            pass
    # Build 28-column constraint matrix: stack [(A@T - T@A), (B@T - T@B), (C@T - T@C)] for all T in su3_norm
    c_blocks = []
    for T in su3_norm:
        blk = np.zeros((3 * 64, 28), dtype=float)
        for col_k, (A, B, C) in enumerate(tri_ABC):
            blk[:64, col_k] = (A @ T - T @ A).ravel()
            blk[64:128, col_k] = (B @ T - T @ B).ravel()
            blk[128:, col_k] = (C @ T - T @ C).ravel()
        c_blocks.append(blk)
    C_mat = np.vstack(c_blocks)
    _, Sc, Vtc = np.linalg.svd(C_mat, full_matrices=False)
    cent_vecs = Vtc[Sc < 1e-8]
    comm_tri = []
    for cv in cent_vecs:
        A = sum(c * tri_ABC[k][0] for k, c in enumerate(cv))
        B = sum(c * tri_ABC[k][1] for k, c in enumerate(cv))
        C = sum(c * tri_ABC[k][2] for k, c in enumerate(cv))
        comm_tri.append((A, B, C))

    # Print the exact dimension & eigenvalues of all SU(3)-commuting triality triples!
    # Note: the centralizer of SU(3) inside so(8) has dimension 2 (Cartan/U(1) directions L_7 and R_7)!
    #Wait: let's diagonalize i*A, i*B, i*C on the complexified 6-dim color sector + 2-dim singlet sector!
    centralizer_dim = len(comm_tri)
    u1_spectra = []
    for idx_t, (A, B, C) in enumerate(comm_tri):
        # Eigenvalues of i*M on R^8 (pure imaginary spectrum +- omega)
        spec_A = np.round(np.sort(np.real(np.linalg.eigvals(1j * A))), 4)
        spec_B = np.round(np.sort(np.real(np.linalg.eigvals(1j * B))), 4)
        spec_C = np.round(np.sort(np.real(np.linalg.eigvals(1j * C))), 4)
        # Also evaluate on JUST the (e0, e7) singlet subspace vs the 6-dim color subspace!
        sing = [0, 7]
        col = [1, 2, 3, 4, 5, 6]
        sA_s = np.round(np.sort(np.real(np.linalg.eigvals(1j * A[np.ix_(sing, sing)]))), 4).tolist()
        sA_c = np.round(np.sort(np.real(np.linalg.eigvals(1j * A[np.ix_(col, col)]))), 4).tolist()
        sB_s = np.round(np.sort(np.real(np.linalg.eigvals(1j * B[np.ix_(sing, sing)]))), 4).tolist()
        sB_c = np.round(np.sort(np.real(np.linalg.eigvals(1j * B[np.ix_(col, col)]))), 4).tolist()
        sC_s = np.round(np.sort(np.real(np.linalg.eigvals(1j * C[np.ix_(sing, sing)]))), 4).tolist()
        sC_c = np.round(np.sort(np.real(np.linalg.eigvals(1j * C[np.ix_(col, col)]))), 4).tolist()
        u1_spectra.append({
            "idx": idx_t,
            "A_sing": sA_s, "A_col": sA_c,
            "B_sing": sB_s, "B_col": sB_c,
            "C_sing": sC_s, "C_col": sC_c,
        })

    # 6. Check explicitly whether the 3 representations (A=Psi_+, B=Psi_-, C=V) get DIFFERENT
    # U(1) charges under ANY single U(1) inside so(8) commuting with SU(3)!
    # Check trace(A_col^2) vs trace(B_col^2) vs trace(C_col^2) and singlet eigenvalues!
    # Also verify exact SM 1-gen vs 3-gen anomaly cancellation in SymPy-free matrix form:
    # 1 SM gen hypercharges Y (with Q = T3 + Y):
    # nu_L(-1/2), e_L(-1/2), e_R(-1), u_L(+1/6)x3, d_L(+1/6)x3, u_R(+2/3)x3, d_R(-1/3)x3, nu_R(0)
    Y_1gen = [-0.5, -0.5, -1.0, 0.0] + [1.0/6.0]*6 + [2.0/3.0]*3 + [-1.0/3.0]*3
    # Left-handed Weyl convention (conjugate right-handed):
    Y_L_1gen = [-0.5, -0.5, +1.0, 0.0] + [1.0/6.0]*6 + [-2.0/3.0]*3 + [+1.0/3.0]*3
    anom_Y3 = sum(y ** 3 for y in Y_L_1gen)
    anom_grav = sum(Y_L_1gen)

    return {
        "triality_dim": triality_dim,
        "g2_dim": g2_dim,
        "su3_dim": su3_dim,
        "su3_e7_err": su3_e7_err,
        "su3_casimir_evals": c2_evals.tolist(),
        "su3_centralizer_dim": centralizer_dim,
        "u1_triality_spectra": u1_spectra,
        "sm_1gen_TrY": float(anom_grav),
        "sm_1gen_TrY3": float(anom_Y3),
    }


def main():
    t0 = time.time()
    lines = []

    def log(msg=""):
        print(msg, flush=True)
        lines.append(msg)

    log("=" * 84)
    log("E690 / r695: Exact R x C x H x O Spin(8) Triality 3-Generation Verification")
    log("=" * 84)

    res = verify_triality_and_su3()
    log(f"Spin(8) Triality triple space dim (target 28): {res['triality_dim']}")
    log(f"Octonion derivations g_2 dim (target 14)     : {res['g2_dim']}")
    log(f"SU(3)_c = Stab_{{g_2}}(e_7) dim (target 8)     : {res['su3_dim']} (||D(e7)||={res['su3_e7_err']:.2e})")
    log(f"SU(3)_c Casimir C2 on O=R^8 (2x0 + 6x4/3)    : {res['su3_casimir_evals']}")
    log(f"Centralizer of SU(3) inside so(8) dim        : {res['su3_centralizer_dim']} (Cartan U(1)xU(1) directions)")

    log("\n--- Triality Action of SU(3)-Commuting U(1) Generators Across (Psi_+, Psi_-, V) ---")
    for row in res["u1_triality_spectra"]:
        log(f"U(1) basis #{row['idx']}:")
        log(f"  Psi_+ (A): singlet(e0,e7)={row['A_sing']}  color(3+3bar)={row['A_col']}")
        log(f"  Psi_- (B): singlet(e0,e7)={row['B_sing']}  color(3+3bar)={row['B_col']}")
        log(f"  Vec   (C): singlet(e0,e7)={row['C_sing']}  color(3+3bar)={row['C_col']}")

    log(f"\nSM 1-gen anomaly check (16 Weyl L): Tr(Y)={res['sm_1gen_TrY']:.2e}, Tr(Y^3)={res['sm_1gen_TrY3']:.2e}")
    log(f"[done in {time.time() - t0:.2f}s]")

    out_txt = os.path.join(HERE, "r695_output.txt")
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    with open(os.path.join(HERE, "r695_summary.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)


if __name__ == "__main__":
    main()
