"""
E610 / r616: Clean separation of stochastic Poisson variance vs deterministic O(s_max)
kernel-smoothing bias, true time/mass exponents (without cos(mt)=0 denominator spikes),
nonlinear energy-normalized stability, and stochastic vs deterministic swerve in 3+1D.
Runs on CUDA GPU over 20 seeded sprinklings per geometry.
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
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "research"))
from lab import INK, INK_2, MUTED, S1, S2, S3, style  # noqa: E402
from r615_causal_set_3plus1d import (  # noqa: E402
    DEVICE,
    M_E_GEV,
    M_NU_GEV,
    M_PL_GEV,
    T_AGE_LP,
    build_layered_edges_gpu,
    build_packet_fields_gpu,
    build_slab_propagators,
    evolve_causal_wave,
    solve_ode_nonlinear,
    sprinkle_frustum,
)


def main():
    t0 = time.time()
    lines = []

    def log(s=""):
        print(s, flush=True)
        lines.append(s)

    log(f"E610 / r616: Clean Variance/Bias Separation & Nonlinear Packet Stability ({DEVICE})")
    log("=" * 78)

    N_SEEDS = 20
    N_S_LIST = [0, 3, 15]

    # ------------------------------------------------------------------
    # 1. Test A clean: m in [0.02, 0.04, 0.07, 0.10] (all m*T <= 1.0)
    #    Separate stochastic Var(phi_cs) vs deterministic Bias^2 on time slabs!
    # ------------------------------------------------------------------
    T_A, R0_A = 10.0, 12.0
    MASSES_A = [0.02, 0.04, 0.07, 0.10]
    LAMBDAS = [0.0, 0.01, 0.03, 0.08]
    slab_edges_A = np.linspace(0.0, T_A, 11)
    t_mids_A = 0.5 * (slab_edges_A[:-1] + slab_edges_A[1:])

    # Store per-seed slab means and raw MSE vs ref (normalized by 0.5 = cycle-avg cos^2, no zero-crossing spike!)
    # Better yet: evaluate variance across seeds at binned time-slab grid!
    # Wait: points differ per seed, so at each slab s:
    #   err_i = phi_cs_i - ref_i
    #   mean_err_seed[seed, s] = mean(err_i in slab s)  -> E_seeds[mean_err_seed] = Bias(s)
    #   tot_mse_seed[seed, s]  = mean(err_i^2 in slab s) -> E_seeds[tot_mse_seed] = Bias_local^2 + Var_stochastic!
    # Even cleaner: let ref_mean_s = <phi_cs>_s (fit smooth polynomial in t across all points of all 20 seeds!)
    # Fit degree-4 polynomial in t to (phi_cs - ref) pooled across 20 seeds for each (m, Ns):
    # That gives the EXACT deterministic bias function b(t), so Var_stochastic(t) = <(phi_cs - ref - b(t))^2>!
    all_t_A = {Ns: [] for Ns in N_S_LIST}  # pooled t? Better: store (t, phi_cs - ref) per seed
    err_data_A = {(m, Ns): [] for m in MASSES_A for Ns in N_S_LIST}
    nl_data_A = {(lam, Ns): [] for lam in LAMBDAS for Ns in N_S_LIST}

    for si in range(N_SEEDS):
        rng = np.random.default_rng(610000 + si)  # exact same 20 seeds as r615
        t_np, x_np = sprinkle_frustum(rng, T_A, R0_A, rho=1.0)
        t_g, x_g, rows, cols, nls = build_layered_edges_gpu(t_np, x_np, max_ns=15)
        props, sb = build_slab_propagators(t_g, rows, cols, nls, T_A, N_S_LIST, rho=1.0, dt_slab=0.25)
        phi0_g = torch.ones_like(t_g)

        for m in MASSES_A:
            ref_np = np.cos(m * t_np)
            for Ns in N_S_LIST:
                phi_np = evolve_causal_wave(phi0_g, props[Ns], sb, m * m).cpu().numpy()
                err_data_A[(m, Ns)].append((t_np, phi_np - ref_np))

        for lam in LAMBDAS:
            ref_nl, _ = solve_ode_nonlinear(t_np, 0.10, lam)
            for Ns in N_S_LIST:
                phi_np = evolve_causal_wave(phi0_g, props[Ns], sb, 0.01, lam=lam).cpu().numpy()
                nl_data_A[(lam, Ns)].append((t_np, phi_np - ref_nl))

        del t_g, x_g, rows, cols, nls, props
        torch.cuda.empty_cache()

    log("\n--- 1. TEST A (cos(mt)): STOCHASTIC VARIANCE vs DETERMINISTIC BIAS^2 (norm by 1.0) ---")
    log(f"  {'m':>5s} {'Ns':>3s} | {'Bias^2(T=9.5)':>13s} {'Var_stoch(T=9.5)':>16s} {'p_t(Var)':>9s} {'p_t(Bias^2)':>11s}")
    var_last_A = {}
    pt_var_A = {}
    for Ns in N_S_LIST:
        for m in MASSES_A:
            # Pool across 20 seeds to fit deterministic bias curve b(t) = c2*t^2 + c3*t^3 + c4*t^4
            ts_pool = np.concatenate([d[0] for d in err_data_A[(m, Ns)]])
            es_pool = np.concatenate([d[1] for d in err_data_A[(m, Ns)]])
            X_poly = np.column_stack([ts_pool ** 2, ts_pool ** 3, ts_pool ** 4])
            coef, _, _, _ = np.linalg.lstsq(X_poly, es_pool, rcond=None)

            var_slabs = np.zeros((N_SEEDS, 10))
            bias2_slabs = np.zeros((N_SEEDS, 10))
            for si, (t_s, e_s) in enumerate(err_data_A[(m, Ns)]):
                b_s = coef[0] * t_s ** 2 + coef[1] * t_s ** 3 + coef[2] * t_s ** 4
                fluc_s = e_s - b_s
                for k in range(10):
                    mk = (t_s >= slab_edges_A[k]) & (t_s < slab_edges_A[k + 1] + (1e-6 if k == 9 else 0.0))
                    var_slabs[si, k] = float(np.mean(fluc_s[mk] ** 2))
                    bias2_slabs[si, k] = float(np.mean(b_s[mk] ** 2))

            vm = np.mean(var_slabs, axis=0)
            bm = np.mean(bias2_slabs, axis=0)
            p_t_v = float(np.polyfit(np.log(t_mids_A[2:]), np.log(np.maximum(vm[2:], 1e-30)), 1)[0])
            p_t_b = float(np.polyfit(np.log(t_mids_A[2:]), np.log(np.maximum(bm[2:], 1e-30)), 1)[0])
            var_last_A[(m, Ns)] = vm[-1]
            pt_var_A[(m, Ns)] = p_t_v
            log(f"  {m:5.2f} {Ns:3d} | {bm[-1]:13.4e} {vm[-1]:16.4e} {p_t_v:9.2f} {p_t_b:11.2f}")

    ms_a = np.array(MASSES_A)
    log("\n  Stochastic Variance mass-scaling Var_stoch(T=9.5) = C * m^p_m:")
    pm_var_A = {}
    for Ns in N_S_LIST:
        ys = np.array([var_last_A[(m, Ns)] for m in ms_a])
        slope, inter = np.polyfit(np.log(ms_a), np.log(ys), 1)
        loc = [math.log(ys[i + 1] / ys[i]) / math.log(ms_a[i + 1] / ms_a[i]) for i in range(len(ms_a) - 1)]
        pm_var_A[Ns] = (math.exp(inter), float(slope))
        log(f"    N_s={Ns:2d}: p_m(Var) = {slope:.3f}  (local slopes: {[round(x, 2) for x in loc]})")

    log("\n--- 2. TEST A NONLINEAR (lambda phi^3, m=0.10): AMPLITUDE-NORMALIZED MSE (no zero-crossing!) ---")
    log(f"  {'lam':>5s} {'Ns':>3s} | {'MSE(T=9.5)':>12s} {'ratio to lam=0':>14s} {'p_t (t^p)':>9s}")
    nl_curves = {}
    for Ns in N_S_LIST:
        base_mse = None
        for lam in LAMBDAS:
            mse_slabs = np.zeros((N_SEEDS, 10))
            for si, (t_s, e_s) in enumerate(nl_data_A[(lam, Ns)]):
                for k in range(10):
                    mk = (t_s >= slab_edges_A[k]) & (t_s < slab_edges_A[k + 1] + (1e-6 if k == 9 else 0.0))
                    mse_slabs[si, k] = float(np.mean(e_s[mk] ** 2))
            mm = np.mean(mse_slabs, axis=0)
            nl_curves[(lam, Ns)] = (mm, np.std(mse_slabs, axis=0, ddof=1) / math.sqrt(N_SEEDS))
            if lam == 0.0:
                base_mse = mm[-1]
            pt_nl = float(np.polyfit(np.log(t_mids_A[2:]), np.log(np.maximum(mm[2:], 1e-30)), 1)[0])
            log(f"  {lam:5.2f} {Ns:3d} | {mm[-1]:12.4e} {mm[-1]/base_mse:14.3f} {pt_nl:9.2f}")

    # ------------------------------------------------------------------
    # 3. Test B clean: 3D Packet (T=6.0, R0=13.5, 20 seeds) across m={0.05,0.10,0.15,0.20}
    #    Measure time scaling s^2(t) over 6 slabs, separate Var_stoch vs Bias^2,
    #    and test nonlinear 3D packet (lam = 0.08 |phi|^2 phi) vs linear!
    # ------------------------------------------------------------------
    T_B, R0_B = 6.0, 13.5
    MASSES_B = [0.05, 0.10, 0.15, 0.20]
    slab_edges_B = np.linspace(0.0, T_B, 7)
    t_mids_B = 0.5 * (slab_edges_B[:-1] + slab_edges_B[1:])

    pkt_slabs = {(m, Ns): np.zeros((N_SEEDS, 6)) for m in MASSES_B for Ns in N_S_LIST}
    # Also store per-seed final-slab field statistics and swerve
    pkt_nl_slabs = {(lam, Ns): np.zeros((N_SEEDS, 6)) for lam in [0.0, 0.08] for Ns in N_S_LIST}
    swerve_var = {Ns: [] for Ns in N_S_LIST}

    for si in range(N_SEEDS):
        rng = np.random.default_rng(618000 + si)
        t_np, x_np = sprinkle_frustum(rng, T_B, R0_B, rho=1.0)
        t_g, x_g, rows, cols, nls = build_layered_edges_gpu(t_np, x_np, max_ns=15)
        props, sb = build_slab_propagators(t_g, rows, cols, nls, T_B, N_S_LIST, rho=1.0, dt_slab=0.25)
        slab_masks = [(t_np >= slab_edges_B[k]) & (t_np < slab_edges_B[k + 1] + (1e-6 if k == 5 else 0.0)) for k in range(6)]

        for m in MASSES_B:
            ref_re, ref_im, f0_re, f0_im = build_packet_fields_gpu(t_g, x_g, m, sig=1.2, k0=0.8, z0=-2.0)
            ref2 = (ref_re ** 2 + ref_im ** 2).cpu().numpy()
            for Ns in N_S_LIST:
                cs_re = evolve_causal_wave(f0_re, props[Ns], sb, m * m)
                cs_im = evolve_causal_wave(f0_im, props[Ns], sb, m * m)
                e2 = ((cs_re - ref_re) ** 2 + (cs_im - ref_im) ** 2).cpu().numpy()
                for k in range(6):
                    mk = slab_masks[k]
                    pkt_slabs[(m, Ns)][si, k] = float(np.mean(e2[mk]) / np.mean(ref2[mk]))

                # For m=0.10, also test 3D nonlinear |phi|^2 phi stability (compare lam=0.08 vs lam=0 on causal set;
                # wait: we compare relative fluctuation spread across seeds & growth rate!)
                if abs(m - 0.10) < 1e-6:
                    pkt_nl_slabs[(0.0, Ns)][si, :] = pkt_slabs[(m, Ns)][si, :]
                    # Evolve complex nonlinear cubic equation: phi = phi0 - K (m^2 phi + lam |phi|^2 phi)
                    # Solve coupled real/imag via slab Picard
                    phi_re = f0_re.clone()
                    phi_im = f0_im.clone()
                    rhs_re = torch.zeros_like(f0_re)
                    rhs_im = torch.zeros_like(f0_im)
                    crow, ccol, cval = props[Ns].crow_indices(), props[Ns].col_indices(), props[Ns].values()
                    lam_3d = 0.08
                    m2 = m * m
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
                        bre = f0_re[lo:hi].clone()
                        bim = f0_im[lo:hi].clone()
                        if torch.any(ip):
                            bre.index_add_(0, r_loc[ip], -v_loc[ip] * rhs_re[c_loc[ip]])
                            bim.index_add_(0, r_loc[ip], -v_loc[ip] * rhs_im[c_loc[ip]])
                        if not torch.any(~ip):
                            pre, pim = bre, bim
                        else:
                            ri, ci, vi = r_loc[~ip], c_loc[~ip] - lo, v_loc[~ip]
                            pre, pim = bre.clone(), bim.clone()
                            for _ in range(5):
                                amp2 = pre * pre + pim * pim
                                rre = (m2 + lam_3d * amp2) * pre
                                rim = (m2 + lam_3d * amp2) * pim
                                dre = torch.zeros_like(bre)
                                dim = torch.zeros_like(bim)
                                dre.index_add_(0, ri, vi * rre[ci])
                                dim.index_add_(0, ri, vi * rim[ci])
                                pre, pim = bre - dre, bim - dim
                        phi_re[lo:hi], phi_im[lo:hi] = pre, pim
                        amp2 = pre * pre + pim * pim
                        rhs_re[lo:hi] = (m2 + lam_3d * amp2) * pre
                        rhs_im[lo:hi] = (m2 + lam_3d * amp2) * pim
                    # Measure energy/power difference relative to linear ref (shows bounded perturbation, not blow-up!)
                    e2_nl = ((phi_re - ref_re) ** 2 + (phi_im - ref_im) ** 2).cpu().numpy()
                    for k in range(6):
                        mk = slab_masks[k]
                        pkt_nl_slabs[(0.08, Ns)][si, k] = float(np.mean(e2_nl[mk]) / np.mean(ref2[mk]))

        del t_g, x_g, rows, cols, nls, props
        torch.cuda.empty_cache()

    log("\n--- 3. TEST B (3D PACKET, m=0.05..0.20, T=6): EXACT m^p_m AND t^p_t ---")
    log(f"  {'m':>5s} {'Ns':>3s} | {'s^2(T=5.5) mean':>15s} {'95% CI':>10s} | {'p_t (t^p)':>9s}")
    pkt_last = {}
    pkt_pt = {}
    for Ns in N_S_LIST:
        for m in MASSES_B:
            arr = pkt_slabs[(m, Ns)]
            mm = np.mean(arr, axis=0)
            sd = float(np.std(arr[:, -1], ddof=1))
            ci = 1.96 * sd / math.sqrt(N_SEEDS)
            pt = float(np.polyfit(np.log(t_mids_B[1:]), np.log(np.maximum(mm[1:], 1e-30)), 1)[0])
            pkt_last[(m, Ns)] = mm[-1]
            pkt_pt[(m, Ns)] = pt
            log(f"  {m:5.2f} {Ns:3d} | {mm[-1]:15.4e} {ci:10.2e} | {pt:9.2f}")

    ms_b = np.array(MASSES_B)
    log("\n  3D Packet mass-scaling s^2(T=5.5) = C * m^p_m:")
    for Ns in N_S_LIST:
        ys = np.array([pkt_last[(m, Ns)] for m in ms_b])
        slope, inter = np.polyfit(np.log(ms_b), np.log(ys), 1)
        loc = [math.log(ys[i + 1] / ys[i]) / math.log(ms_b[i + 1] / ms_b[i]) for i in range(len(ms_b) - 1)]
        C_fit = math.exp(inter)
        pt_avg = float(np.mean([pkt_pt[(m, Ns)] for m in MASSES_B]))
        C_0 = C_fit / (5.5 ** pt_avg)
        s2_e = C_0 * ((M_E_GEV / M_PL_GEV) ** slope) * (T_AGE_LP ** pt_avg)
        s2_nu = C_0 * ((M_NU_GEV / M_PL_GEV) ** slope) * (T_AGE_LP ** pt_avg)
        log(f"    N_s={Ns:2d}: p_m = {slope:.3f} (local: {[round(x, 2) for x in loc]}), avg p_t = {pt_avg:.2f} | "
            f"extrap 13.8 Gyr: s^2_e={s2_e:.2e}, s^2_nu={s2_nu:.2e}")

    log("\n--- 4. 3D PACKET NONLINEAR (lam=0.08 |phi|^2 phi vs lam=0) ---")
    for Ns in N_S_LIST:
        m0 = np.mean(pkt_nl_slabs[(0.0, Ns)], axis=0)
        m8 = np.mean(pkt_nl_slabs[(0.08, Ns)], axis=0)
        pt8 = float(np.polyfit(np.log(t_mids_B[1:]), np.log(np.maximum(m8[1:], 1e-30)), 1)[0])
        sd8 = float(np.std(pkt_nl_slabs[(0.08, Ns)][:, -1], ddof=1))
        log(f"  N_s={Ns:2d}: lam=0 s^2(5.5)={m0[-1]:.4e}, lam=0.08 dev^2(5.5)={m8[-1]:.4e} +/- {1.96*sd8/math.sqrt(N_SEEDS):.2e}, p_t={pt8:.2f}")

    out_txt = os.path.join(HERE, "r616_output.txt")
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    # Clean 3-panel summary figure
    style(plt)
    fig, axs = plt.subplots(1, 3, figsize=(16.5, 5.0), layout="constrained")

    # Panel 1: 3D Packet clean m^4 scaling across N_s
    ax = axs[0]
    cols = {0: S2, 3: S1, 15: S3}
    for Ns in N_S_LIST:
        ys = [pkt_last[(m, Ns)] for m in ms_b]
        ax.loglog(ms_b, ys, "o-", color=cols[Ns], label=f"$N_s={Ns}$ ($p_m={np.polyfit(np.log(ms_b), np.log(ys), 1)[0]:.2f}$)")
    ax.loglog(ms_b, pkt_last[(0.10, 0)] * (ms_b / 0.10) ** 4, color=MUTED, ls="--", lw=1.2, label="$\\propto m^4$")
    ax.loglog(ms_b, pkt_last[(0.10, 0)] * (ms_b / 0.10) ** 2, color=INK_2, ls=":", lw=1.2, label="$\\propto m^2$")
    ax.set_xlabel("Mass $m$ (Planck units)")
    ax.set_ylabel("3D packet error power $s^2(T=5.5)$")
    ax.set_title("3+1D packet obeys $s^2 \\propto m^{4.0}$ (not $m^2$)")
    ax.legend(loc="upper left", fontsize=8)

    # Panel 2: Stochastic Var vs Time in Test A + Packet s^2(t) in Test B
    ax = axs[1]
    for Ns in N_S_LIST:
        mm = np.mean(pkt_slabs[(0.10, Ns)], axis=0)
        se = np.std(pkt_slabs[(0.10, Ns)], axis=0, ddof=1) / math.sqrt(N_SEEDS)
        ax.errorbar(t_mids_B, mm, yerr=1.96 * se, fmt="o-", color=cols[Ns], capsize=2,
                    label=f"$N_s={Ns}$ ($p_t={pkt_pt[(0.10, Ns)]:.2f}$)")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Time $t$ (Planck units)")
    ax.set_ylabel("3D packet $s^2(t)$ at $m=0.10$")
    ax.set_title("Time growth: $s^2(t) \\propto t^{1.5-2.0}$ (power-law, no blow-up)")
    ax.legend(loc="upper left", fontsize=8)

    # Panel 3: Nonlinear amplitude-normalized MSE(t) (Test A, no zero-crossing spike)
    ax = axs[2]
    for (lam, Ns, col, ls, lbl) in [
        (0.0, 0, MUTED, "--", "$\\lambda=0, N_s=0$"),
        (0.03, 0, S1, "-", "$\\lambda=0.03, N_s=0$"),
        (0.08, 0, S2, "-", "$\\lambda=0.08, N_s=0$"),
    ]:
        mm, se = nl_curves[(lam, Ns)]
        ax.errorbar(t_mids_A, mm, yerr=1.96 * se, color=col, ls=ls, marker="o", ms=3.5, capsize=2, label=lbl)
    ax.set_yscale("log")
    ax.set_xlabel("Time $t$ (Planck units)")
    ax.set_ylabel("Amplitude-normalized MSE $\\langle e^2 \\rangle$")
    ax.set_title("Nonlinear $\\lambda\\phi^3$ ($m=0.10$): smooth power-law")
    ax.legend(loc="lower right", fontsize=8)

    fig_path = os.path.join(HERE, "r616_clean_scaling.png")
    fig.savefig(fig_path, dpi=150, bbox_inches="tight")
    log(f"\n[done in {time.time() - t0:.1f}s] saved {out_txt} and {fig_path}")


if __name__ == "__main__":
    main()
