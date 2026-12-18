"""
E670 / r675: Curved-Spacetime Candidate B Stress Test on CUDA GPU (20 seeds/geometry).

Tests Candidate B's 3+1D causal-set retarded propagators (K_0, K_m, Weyl/Dirac) in:
  Control   : Flat Minkowski (H=0, Phi=0)
  Geometry 1: Flat-sliced 3+1D de Sitter expansion (a(eta) = 1/(1 - H*eta), physical Vol sqrt(-g) = a^4)
              -> verifies cosmological redshift & whether Hubble expansion breaks m^4 scaling.
  Geometry 2: Weak static Schwarzschild / Newtonian gradient Phi(x) = g * x or constant Phi_0
              -> verifies Shapiro coordinate speed sqrt((1+2Phi)/(1-2Phi)),
                 gravitational redshift, GR 2x factor light-bending (-g*T^2 vs Newton -0.5*g*T^2),
                 and massive m^4 variance scaling in curved spacetime.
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


# --------------------------------------------------------------------------------------
# 1. Curved-Spacetime Poisson Causal-Set Sprinklers (GPU)
# --------------------------------------------------------------------------------------
def sprinkle_minkowski(N, T=5.0, L=3.6, Z=6.0, seed=0):
    rng = np.random.default_rng(seed)
    t = rng.uniform(0.0, T, size=N)
    x = rng.uniform(-0.5 * L, 0.5 * L, size=N)
    y = rng.uniform(-0.5 * L, 0.5 * L, size=N)
    z = rng.uniform(-0.5 * Z, 0.5 * Z, size=N)
    order = np.argsort(t)
    pts = np.stack([t[order], x[order], y[order], z[order]], axis=1)
    rho = N / (T * L * L * Z)
    return torch.tensor(pts, dtype=torch.float64, device=DEVICE), rho


def sprinkle_desitter_conformal(N, eta_max=4.0, H=0.10, L=3.2, Z=5.2, seed=0):
    """Sprinkle uniformly in physical 4-volume sqrt(-g) d^4x = a(eta)^4 d(eta) d^3x.

    Conformal scale factor a(eta) = 1 / (1 - H * eta), valid for eta in [0, eta_max] with H*eta_max < 1.
    Exact CDF for conformal time: P(eta' < eta) proportional to int_0^eta (1 - H u)^{-4} du
      = [(1 - H eta)^{-3} - 1] / [(1 - H eta_max)^{-3} - 1].
    """
    rng = np.random.default_rng(seed)
    u = rng.uniform(0.0, 1.0, size=N)
    A_max = (1.0 - H * eta_max) ** (-3.0) - 1.0
    eta = (1.0 - (1.0 + u * A_max) ** (-1.0 / 3.0)) / H
    x = rng.uniform(-0.5 * L, 0.5 * L, size=N)
    y = rng.uniform(-0.5 * L, 0.5 * L, size=N)
    z = rng.uniform(0.0, Z, size=N)
    order = np.argsort(eta)
    pts = np.stack([eta[order], x[order], y[order], z[order]], axis=1)
    # Physical 4-volume = L * L * Z * A_max / (3 * H)
    V_phys = L * L * Z * A_max / (3.0 * H)
    rho_phys = N / V_phys
    a_eta = 1.0 / (1.0 - H * pts[:, 0])
    return torch.tensor(pts, dtype=torch.float64, device=DEVICE), torch.tensor(a_eta, dtype=torch.float64, device=DEVICE), rho_phys


def sprinkle_weak_schwarzschild(N, T=4.6, Lx=4.4, Ly=2.8, Z=5.2, Phi0=0.0, g_x=0.0, g_z=0.0, seed=0):
    """Sprinkle uniformly in physical 4-volume sqrt(-g) = (1 - 2 Phi(x,z)) dt dx dy dz.

    Metric: ds^2 = -(1 + 2 Phi) dt^2 + (1 - 2 Phi) (dx^2 + dy^2 + dz^2), |2 Phi| <= 0.35.
    Uses rejection sampling for exact Poisson density proportional to sqrt(-g).
    """
    rng = np.random.default_rng(seed)
    accepted = []
    # Conservative max weight
    max_phi = abs(Phi0) + 0.5 * abs(g_x) * Lx + 0.5 * abs(g_z) * Z
    w_max = 1.0 + 2.0 * max_phi
    while sum(len(a) for a in accepted) < N:
        M = int(N * 2)
        t = rng.uniform(0.0, T, size=M)
        x = rng.uniform(-0.5 * Lx, 0.5 * Lx, size=M)
        y = rng.uniform(-0.5 * Ly, 0.5 * Ly, size=M)
        z = rng.uniform(0.0, Z, size=M)
        phi = Phi0 + g_x * x + g_z * (z - 0.5 * Z)
        w = np.clip(1.0 - 2.0 * phi, 0.1, w_max)
        keep = rng.uniform(0.0, w_max, size=M) < w
        accepted.append(np.stack([t[keep], x[keep], y[keep], z[keep]], axis=1))
    pts = np.vstack(accepted)[:N]
    pts = pts[np.argsort(pts[:, 0])]
    # Mean sqrt(-g) = 1 - 2 Phi0
    V_phys = T * Lx * Ly * Z * (1.0 - 2.0 * Phi0)
    rho_phys = N / V_phys
    phi_pts = Phi0 + g_x * pts[:, 1] + g_z * (pts[:, 3] - 0.5 * Z)
    return (
        torch.tensor(pts, dtype=torch.float64, device=DEVICE),
        torch.tensor(phi_pts, dtype=torch.float64, device=DEVICE),
        rho_phys,
    )


def causal_links_curved(pts, Phi_pts=None, periodic_xy=(None, None)):
    """Compute causal matrix C and link matrix L0.

    If Phi_pts is provided, null optical condition uses midpoint coordinate speed
      c_coord(mid) = sqrt((1 + 2 Phi_mid) / (1 - 2 Phi_mid))
    so dt > |dr| / c_coord(mid).
    """
    t, x, y, z = pts[:, 0], pts[:, 1], pts[:, 2], pts[:, 3]
    dt = t[:, None] - t[None, :]
    dx = x[:, None] - x[None, :]
    dy = y[:, None] - y[None, :]
    if periodic_xy[0] is not None:
        dx = dx - periodic_xy[0] * torch.round(dx / periodic_xy[0])
    if periodic_xy[1] is not None:
        dy = dy - periodic_xy[1] * torch.round(dy / periodic_xy[1])
    dz = z[:, None] - z[None, :]
    dr = torch.sqrt(dx ** 2 + dy ** 2 + dz ** 2)

    if Phi_pts is None:
        C = ((dt > 0.0) & (dt > dr)).to(torch.float64)
    else:
        phi_mid = 0.5 * (Phi_pts[:, None] + Phi_pts[None, :])
        phi_mid = torch.clamp(phi_mid, min=-0.25, max=0.25)
        c_mid = torch.sqrt((1.0 + 2.0 * phi_mid) / (1.0 - 2.0 * phi_mid))
        C = ((dt > 0.0) & (dt * c_mid > dr)).to(torch.float64)

    C2 = C @ C
    L0 = ((C > 0.5) & (C2 < 0.5)).to(torch.float64)
    return C, L0


# --------------------------------------------------------------------------------------
# 2. Physics Observables
# --------------------------------------------------------------------------------------
def test_shapiro_and_redshift(seeds=20, N=5120):
    """Test 1: Shapiro coordinate speed in constant potential wells Phi0 = -0.10, 0.0, +0.10
       and Test 2: GR 2x Light-Bending in transverse gradient Phi(x) = g_x * x."""
    res = {}

    # 1. Constant potential wells Phi0 in {-0.10, 0.00, +0.10}
    for phi0 in (-0.10, 0.00, 0.10):
        v_list = []
        c_expected = math.sqrt((1.0 + 2.0 * phi0) / (1.0 - 2.0 * phi0))
        for s in range(seeds):
            pts, phi_pts, rho = sprinkle_weak_schwarzschild(N, T=4.4, Lx=3.2, Ly=3.2, Z=5.2, Phi0=phi0, seed=100 + s)
            _, L0 = causal_links_curved(pts, Phi_pts=phi_pts, periodic_xy=(3.2, 3.2))
            t, z = pts[:, 0], pts[:, 3]
            # Localized flash at (t0=0.4, z0=0.6) propagating along +z
            k0 = 3.0
            J = torch.exp(-0.5 * ((t - 0.4) / 0.18) ** 2 - 0.5 * ((z - 0.6) / 0.18) ** 2) * torch.exp(1j * k0 * (z - c_expected * t))
            K_op = (math.sqrt(rho) / (2.0 * math.pi * rho)) * L0
            phi_out = K_op.to(torch.complex128) @ J.to(torch.complex128)
            det = (t >= 3.0) & (t <= 3.8) & (z >= 1.0)
            I_d = torch.abs(phi_out[det]) ** 2
            v_est = float(torch.sum(I_d * (z[det] - 0.6) / torch.clamp(t[det] - 0.4, min=0.2)) / torch.clamp(I_d.sum(), min=1e-18))
            v_list.append(v_est)
        res[f"Phi0={phi0:+.2f}"] = {
            "v_meas": float(np.mean(v_list)),
            "v_sd": float(np.std(v_list)),
            "v_gr": c_expected,
        }

    # 2. Transverse Gravitational Light Bending in Phi(x) = g_x * x (g_x = 0.06)
    # Launch narrow x-beam at (t0=0.4, x0=0.0, z0=0.4) moving along +z!
    # Check x-centroid deflection Delta x at t_det = 3.6 (Delta t = 3.2):
    #   GR light bending: dd_x = -2 * g_x => Delta x_GR = -g_x * dt^2
    #   Newtonian value:   dd_x = -1 * g_x => Delta x_N  = -0.5 * g_x * dt^2
    for g_x in (0.0, 0.05):
        dx_list, dt_eff_list = [], []
        for s in range(seeds):
            pts, phi_pts, rho = sprinkle_weak_schwarzschild(N, T=4.4, Lx=4.8, Ly=2.8, Z=5.0, g_x=g_x, seed=300 + s)
            _, L0 = causal_links_curved(pts, Phi_pts=phi_pts, periodic_xy=(None, 2.8))
            t, x, z = pts[:, 0], pts[:, 1], pts[:, 3]
            # Point-like / compact Huygens beam in (t, x, z) moving in +z:
            # Beam width in x: sigma_x = 0.55, carrier exp(i k_z (z - t))
            J = torch.exp(-0.5 * ((t - 0.4) / 0.16) ** 2 - 0.5 * (x / 0.55) ** 2 - 0.5 * ((z - 0.4) / 0.20) ** 2)
            # Add gentle +z carrier to isolate forward +z wave packet from -z back wave!
            J_c = J * torch.exp(1j * 3.5 * (z - t))
            K_op = (math.sqrt(rho) / (2.0 * math.pi * rho)) * L0
            phi_out = K_op.to(torch.complex128) @ J_c.to(torch.complex128)
            # Evaluate x-centroid of forward +z wave near null surface z = 0.4 + (t - 0.4) = t
            det = (t >= 3.1) & (t <= 3.9) & (z >= 2.5) & (torch.abs(x) <= 2.0)
            I_d = torch.abs(phi_out[det]) ** 2
            x_mean = float(torch.sum(I_d * x[det]) / torch.clamp(I_d.sum(), min=1e-18))
            t_mean = float(torch.sum(I_d * (t[det] - 0.4)) / torch.clamp(I_d.sum(), min=1e-18))
            dx_list.append(x_mean)
            dt_eff_list.append(t_mean)
        dt_av = float(np.mean(dt_eff_list))
        res[f"bend_g={g_x:.2f}"] = {
            "dx_mean": float(np.mean(dx_list)),
            "dx_se": float(np.std(dx_list) / math.sqrt(seeds)),
            "dx_GR_2x": -g_x * (dt_av ** 2),
            "dx_Newt_1x": -0.5 * g_x * (dt_av ** 2),
            "dt_mean": dt_av,
        }
    return res


def test_curved_mass_variance_and_desitter(seeds=20, N=5120):
    """Test 3: Massive variance scaling Var(phi_m - phi_0) ~ m^p in Flat vs Schwarzschild vs de Sitter,
       plus de Sitter conformal speed & wavelength conservation."""
    masses = (0.05, 0.15, 0.30, 0.50)
    out = {}

    geoms = [
        ("Flat Minkowski", "flat"),
        ("Schwarzschild grad (g_x=0.06)", "schw"),
        ("de Sitter (H=0.10, a_f=1.67)", "ds"),
    ]

    for g_label, g_mode in geoms:
        var_by_m = {m: [] for m in masses}
        v_ds_list = []
        for s in range(seeds):
            if g_mode == "flat":
                pts, rho = sprinkle_minkowski(N, T=4.4, L=3.2, Z=5.2, seed=600 + s)
                _, L0 = causal_links_curved(pts, periodic_xy=(3.2, 3.2))
                K_op = (math.sqrt(rho) / (2.0 * math.pi * rho)) * L0
                t, z = pts[:, 0], pts[:, 3]
                det = (t >= 2.8) & (t <= 4.0)
            elif g_mode == "schw":
                pts, phi_pts, rho = sprinkle_weak_schwarzschild(N, T=4.4, Lx=3.2, Ly=3.2, Z=5.2, g_x=0.06, seed=700 + s)
                _, L0 = causal_links_curved(pts, Phi_pts=phi_pts, periodic_xy=(None, 3.2))
                K_op = (math.sqrt(rho) / (2.0 * math.pi * rho)) * L0
                t, z = pts[:, 0], pts[:, 3]
                det = (t >= 2.8) & (t <= 4.0)
            else:
                pts, a_eta, rho = sprinkle_desitter_conformal(N, eta_max=4.0, H=0.10, L=3.2, Z=5.2, seed=800 + s)
                _, L0 = causal_links_curved(pts, periodic_xy=(3.2, 3.2))
                # Conformal scalar Green function G_conf = G_flat / (a_x a_y), physical measure 1/rho
                K_op = (math.sqrt(rho) / (2.0 * math.pi * rho)) * (L0 / (a_eta[:, None] * a_eta[None, :]))
                t, z = pts[:, 0], pts[:, 3]
                det = (t >= 2.6) & (t <= 3.8)

            # Extended smooth scalar source at t in [0.2, 0.8] (like E610)
            J = torch.exp(-0.5 * ((t - 0.5) / 0.25) ** 2 - 0.5 * ((z - 0.8) / 0.30) ** 2)
            phi0 = K_op @ J
            if g_mode == "ds":
                # Measure conformal coordinate light speed with +z carrier
                Jc = J * torch.exp(1j * 3.0 * (z - t))
                phi_c = K_op.to(torch.complex128) @ Jc.to(torch.complex128)
                det_c = (t >= 2.6) & (t <= 3.8) & (z >= 1.0)
                I_dc = torch.abs(phi_c[det_c]) ** 2
                v_est = float(torch.sum(I_dc * (z[det_c] - 0.8) / torch.clamp(t[det_c] - 0.5, min=0.2)) / torch.clamp(I_dc.sum(), min=1e-18))
                v_ds_list.append(v_est)

            for m_val in masses:
                # Neumann series (I + m^2 K_op)^-1 phi0 (exact to <1e-12 since K_op strictly causal)
                phi_m = phi0.clone()
                term = phi0.clone()
                m2 = m_val ** 2
                for _ in range(14):
                    term = -(m2) * (K_op @ term)
                    phi_m = phi_m + term
                    if float(torch.max(torch.abs(term))) < 1e-14 * max(float(torch.max(torch.abs(phi0))), 1e-18):
                        break
                diff = (phi_m - phi0)[det]
                norm0 = torch.clamp(torch.mean(phi0[det] ** 2), min=1e-18)
                s2_diff = float(torch.var(diff) / norm0)
                var_by_m[m_val].append(s2_diff)

        means = [float(np.mean(var_by_m[m])) for m in masses]
        slope_p = float(np.polyfit(np.log(masses), np.log(np.maximum(means, 1e-30)), 1)[0])
        out[g_label] = {
            "m_vals": list(masses),
            "s2_diff_means": means,
            "power_p": slope_p,
        }
        if g_mode == "ds":
            out[g_label]["v_conf_mean"] = float(np.mean(v_ds_list))
            out[g_label]["v_conf_sd"] = float(np.std(v_ds_list))

    return out


def main():
    t0 = time.time()
    lines = []

    def log(msg=""):
        print(msg, flush=True)
        lines.append(msg)

    log("=" * 84)
    log(f"E670 / r675: Curved-Spacetime Candidate B Stress Test (GPU={DEVICE}, 20 seeds/case)")
    log("=" * 84)

    log("\n--- PART A. Shapiro Coordinate Delay & GR 2x Light-Bending in Weak Schwarzschild ---")
    sh = test_shapiro_and_redshift(seeds=20, N=5120)
    for k, v in sh.items():
        if k.startswith("Phi0"):
            log(f"  {k:12s}: v_meas={v['v_meas']:.4f} +- {v['v_sd']:.4f}  GR c_coord={v['v_gr']:.4f}")
        else:
            log(
                f"  {k:12s} (dt={v['dt_mean']:.2f}): dx_meas={v['dx_mean']:+.4f} +- {v['dx_se']:.4f}  "
                f"GR(2x)={v['dx_GR_2x']:+.4f}  Newton(1x)={v['dx_Newt_1x']:+.4f}"
            )

    log("\n--- PART B. Massive Dispersion Variance Var(phi_m - phi_0) ~ m^p in Curved Spacetime ---")
    cv = test_curved_mass_variance_and_desitter(seeds=20, N=5120)
    for g_label, r in cv.items():
        vals_str = ", ".join(f"{val:.2e}" for val in r["s2_diff_means"])
        extra = f"  v_conf/c={r['v_conf_mean']:.3f}+-{r['v_conf_sd']:.3f}" if "v_conf_mean" in r else ""
        log(f"  {g_label:30s}: s2_diff(m=0.05..0.50)=[{vals_str}]  slope p={r['power_p']:.2f}{extra}")

    out_txt = os.path.join(HERE, "r675_output.txt")
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    with open(os.path.join(HERE, "r675_summary.json"), "w", encoding="utf-8") as f:
        json.dump({"shapiro_bending": sh, "curved_mass_variance": cv}, f, indent=2)

    style(plt)
    fig, axs = plt.subplots(1, 3, figsize=(15.5, 4.5))

    # Panel 1: Shapiro coordinate speed vs GR c_coord
    ax = axs[0]
    phis = [-0.10, 0.0, 0.10]
    v_m = [sh[f"Phi0={p:+.2f}"]["v_meas"] for p in phis]
    v_e = [sh[f"Phi0={p:+.2f}"]["v_sd"] / math.sqrt(20) for p in phis]
    v_g = [sh[f"Phi0={p:+.2f}"]["v_gr"] for p in phis]
    ax.errorbar(phis, v_m, yerr=v_e, fmt="o", color=S1, capsize=4, label="Causal set (20 seeds)")
    ax.plot(phis, v_g, "--", color=INK, lw=1.8, label="GR $c_{\\mathrm{coord}}(\\Phi)$")
    ax.set_xlabel("Potential well $\\Phi_0$")
    ax.set_ylabel("Coordinate speed $v_z / c$")
    ax.set_title("Shapiro Coordinate Slowdown")
    ax.legend(loc="upper left", fontsize=8)

    # Panel 2: GR 2x Light Bending vs Newton 1x
    ax = axs[1]
    b5 = sh["bend_g=0.05"]
    b0 = sh["bend_g=0.00"]
    bars = ["Flat ($g=0$)", "Causal set ($g=0.05$)", "GR ($2\\times$)", "Newton ($1\\times$)"]
    bvals = [abs(b0["dx_mean"]), abs(b5["dx_mean"]), abs(b5["dx_GR_2x"]), abs(b5["dx_Newt_1x"])]
    berrs = [b0["dx_se"], b5["dx_se"], 0.0, 0.0]
    ax.bar(bars, bvals, yerr=berrs, color=[MUTED, S1, INK, S2], capsize=3)
    ax.tick_params(axis="x", rotation=18)
    ax.set_ylabel("Beam deflection $|\\Delta x|$")
    ax.set_title("Weak-Field Light Deflection (GR $2\\times$)")

    # Panel 3: Massive variance scaling s^2 ~ m^p in Flat vs Schwarzschild vs de Sitter
    ax = axs[2]
    colors = [MUTED, S1, S3]
    for idx, (g_label, r) in enumerate(cv.items()):
        ax.loglog(r["m_vals"], r["s2_diff_means"], "o-", color=colors[idx], lw=2.0, label=f"{g_label[:16]} ($m^{{{r['power_p']:.2f}}}$)")
    ax.set_xlabel("Mass $m$")
    ax.set_ylabel("Mass-perturbation variance $\\mathrm{Var}(\\Delta\\phi)/\\langle\\phi_0^2\\rangle$")
    ax.set_title("Curved-Space $m^4$ Cancellation Check")
    ax.legend(loc="upper left", fontsize=8)

    fig_path = os.path.join(HERE, "r675_curved_spacetime_causal_set.png")
    fig.savefig(fig_path, dpi=150, bbox_inches="tight")
    log(f"\n[done in {time.time() - t0:.1f}s] saved {out_txt} and {fig_path}")


if __name__ == "__main__":
    main()
