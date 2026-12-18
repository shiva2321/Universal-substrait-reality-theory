"""
E631 / r636: Candidate A vs Auger-Matched GR Mixed Baseline (S1) and High-Rigidity Proton Alternative (S2).

Imports transport solver from E630/r635_mixed_auger_test.py and overrides injection
with E631 pre-registered hard-index Auger combined-fit core (gamma_HE = -1.0,
log10(R_cut/V) = 18.2, LE matched at 5 EeV ankle, E_min = 10^17.5 eV).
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

HERE = os.path.dirname(os.path.abspath(__file__))
EXP_ROOT = os.path.dirname(HERE)
ROOT = os.path.dirname(EXP_ROOT)
sys.path.insert(0, os.path.join(EXP_ROOT, "E600_uhecr_multibg"))
sys.path.insert(0, os.path.join(EXP_ROOT, "E630_mixed_auger"))
sys.path.insert(0, os.path.join(ROOT, "research"))

import r635_mixed_auger_test as e630  # noqa: E402
from lab import INK, MUTED, S1, S2, S3, style  # noqa: E402

E_GRID = e630.E_GRID
N_BINS = e630.N_BINS
N_NUC = e630.N_NUC
Z_LIST = e630.Z_LIST
IDX_BY_A = e630.IDX_BY_A
ETA_GAMMA_A = e630.ETA_GAMMA_A
AUGER_LIM = e630.AUGER_LIM
AUGER_E3J_10 = e630.AUGER_E3J_10
AUGER_SSPEC_60 = e630.AUGER_SSPEC_60
ICECUBE_LIM_1EEV = e630.ICECUBE_LIM_1EEV


def build_e631_spectra(scenario="S1", f_p_he=0.0, E_max_p=10.0 ** 20.5):
    Q = np.zeros((N_NUC, N_BINS), dtype=float)
    E_ref = 1.0e18

    # Hard-index HE mixed core (gamma_HE = -1.0, log10(R_cut/V) = 18.2)
    R_cut_he = 10.0 ** 18.2
    gamma_he = -1.0
    w_he = {1: 0.05, 4: 0.35, 14: 0.45, 28: 0.12, 56: 0.03}
    Q_he = np.zeros((N_NUC, N_BINS), dtype=float)
    for A, w in w_he.items():
        g = IDX_BY_A[A]
        Z = Z_LIST[g]
        qA = w * ((E_GRID / E_ref) ** (-gamma_he)) * np.exp(-E_GRID / (Z * R_cut_he))
        qA[E_GRID < 10.0 ** 17.5] = 0.0
        Q_he[g] = qA

    # LE sub-ankle extragalactic component anchored at 5 EeV ankle
    R_cut_le = 10.0 ** 18.5
    gamma_le = 3.3
    w_le = {1: 0.70, 4: 0.30}
    Q_le = np.zeros((N_NUC, N_BINS), dtype=float)
    for A, w in w_le.items():
        g = IDX_BY_A[A]
        Z = Z_LIST[g]
        qA = w * ((E_GRID / E_ref) ** (-gamma_le)) * np.exp(-E_GRID / (Z * R_cut_le))
        qA[E_GRID < 10.0 ** 17.5] = 0.0
        Q_le[g] = qA

    idx_ank = int(np.argmin(np.abs(E_GRID - 5.0e18)))
    scale_le = float(np.sum(Q_he[:, idx_ank])) / max(float(np.sum(Q_le[:, idx_ank])), 1e-300)
    Q_base = Q_he + scale_le * Q_le
    Q += Q_base

    if scenario == "S2" and f_p_he > 0.0:
        m_above = E_GRID >= 1.0e18
        E_base_tot = float(np.sum(Q_base[:, m_above] * E_GRID[None, m_above]))
        q_p_raw = ((E_GRID / E_ref) ** (-2.2)) * np.exp(-E_GRID / E_max_p)
        q_p_raw[E_GRID < 10.0 ** 17.5] = 0.0
        E_p_raw = float(np.sum(q_p_raw[m_above] * E_GRID[m_above]))
        norm_p = (f_p_he / (1.0 - f_p_he)) * (E_base_tot / max(E_p_raw, 1e-300))
        Q[IDX_BY_A[1]] += norm_p * q_p_raw
    elif scenario == "PURE_P":
        Q[:] = 0.0
        q_p = ((E_GRID / E_ref) ** (-2.2)) * np.exp(-E_GRID / E_max_p)
        q_p[E_GRID < 10.0 ** 17.5] = 0.0
        Q[IDX_BY_A[1]] = q_p

    tot_E = float(np.sum(Q * E_GRID[None, :]))
    return Q / max(tot_E, 1e-300)


# Monkey-patch E630 source builder for E631 runs cleanly
e630.build_source_spectra = build_e631_spectra


def main():
    t0 = time.time()
    lines = []

    def log(msg=""):
        print(msg, flush=True)
        lines.append(msg)

    log("=" * 84)
    log("E631 / r636: Candidate A vs Auger-Matched GR Mixed Baseline (gamma_HE=-1.0, R_cut=10^18.2 V)")
    log(f"Auger target: S_60={AUGER_SSPEC_60:.3f}, E_1/2~6.6e19 eV (at E3J=0.5), IceCube(1 EeV)<{ICECUBE_LIM_1EEV:.1e}")
    log("=" * 84)

    # Control 4 in E631: Check GR baseline matches Auger first!
    log("\n--- PART A. Control 4: GR (kappa=0, eta_g=0) S1 Baseline vs Auger ---")
    gr_m0 = e630.run_mixed_transport(scenario="S1", kappa=0.0, eta_g=0.0, m_evol=0.0)
    gr_m3 = e630.run_mixed_transport(scenario="S1", kappa=0.0, eta_g=0.0, m_evol=3.0)
    for tag, r in (("GR S1 m=0", gr_m0), ("GR S1 m=3", gr_m3)):
        log(
            f"{tag:10s}: E_1/2={r['E_half']:.2e} eV  S_60={r['S_spec_60']:.3f}  "
            f"<ln A>(18.5,19.0,19.5)=({r['lnA_3e18']:.2f},{r['lnA_1e19']:.2f},{r['lnA_3e19']:.2f})  "
            f"phi(>10)={r['phi_10']:.2e}  nu(1EeV)={r['nu_1EeV']:.2e}  nu_peak={r['nu_peak']:.2e}"
        )

    # Part B1: Candidate A on S1
    log("\n--- PART B1. Scenario S1 (Auger-Matched Mixed Core) under Candidate A ---")
    log("evol   kappa     E_1/2[eV]  S_60   <lnA>(18.5/19.0/19.5)   phi(>10)   phi(>20)   phi(>40)   nu(1EeV)   nu_peak   f_p(>40)")
    res_s1 = {}
    for m_ev in (0.0, 3.0):
        res_s1[m_ev] = {}
        for kap in (0.0, 1e-4, 0.01, 0.03, 0.1, 0.3):
            r = e630.run_mixed_transport(scenario="S1", kappa=kap, eta_g=ETA_GAMMA_A, m_evol=m_ev)
            res_s1[m_ev][kap] = r
            log(
                f"m={m_ev:.0f}  {kap:7.4f}  {r['E_half']:9.2e}  {r['S_spec_60']:5.3f}   "
                f"({r['lnA_3e18']:4.2f}, {r['lnA_1e19']:4.2f}, {r['lnA_3e19']:4.2f})   "
                f"{r['phi_10']:8.2e}  {r['phi_20']:8.2e}  {r['phi_40']:8.2e}  "
                f"{r['nu_1EeV']:8.2e}  {r['nu_peak']:8.2e}  {r['f_p_40']:6.3f}"
            )

    # Part B2: Scenario S2 (High-Rigidity Protons added to Auger-Matched Mixed Core)
    log("\n--- PART B2. Scenario S2 (High-Rigidity Protons added to S1) ---")
    log("f_p_inj  evol   kappa    E_1/2[eV]  S_60   <lnA>(19.5)  f_p(10) f_p(>40)  phi(>10)   phi(>40)   nu(1EeV)   nu_peak   Verdict(S60/Gam/Nu)")
    res_s2 = {}
    for m_ev in (0.0, 3.0):
        res_s2[m_ev] = {}
        for f_p_inj in (0.05, 0.10, 0.20, 0.31):
            res_s2[m_ev][f_p_inj] = {}
            for kap in (0.0, 0.03, 0.1, 0.3):
                r = e630.run_mixed_transport(scenario="S2", f_p_he=f_p_inj, kappa=kap, eta_g=ETA_GAMMA_A, m_evol=m_ev)
                res_s2[m_ev][f_p_inj][kap] = r
                # Compare S_60 against observed 0.611: > 1.2 means un-suppressed overshoot (x2 Auger)
                v_spec = "FAIL_S60" if r["S_spec_60"] > 1.20 else "PASS"
                v_gam = "FAIL_GAM" if (r["phi_10"] > AUGER_LIM[1e19] or r["phi_20"] > AUGER_LIM[2e19] or r["phi_40"] > AUGER_LIM[4e19]) else "PASS"
                v_nu = "FAIL_NU" if r["nu_1EeV"] > ICECUBE_LIM_1EEV else "PASS"
                log(
                    f"{f_p_inj:6.2f}   m={m_ev:.0f}  {kap:6.2f}  {r['E_half']:9.2e}  {r['S_spec_60']:5.3f}     "
                    f"{r['lnA_3e19']:4.2f}     {r['f_p_10']:5.3f}   {r['f_p_40']:5.3f}   {r['phi_10']:8.2e}  {r['phi_40']:8.2e}  "
                    f"{r['nu_1EeV']:8.2e}  {r['nu_peak']:8.2e}  {v_spec}/{v_gam}/{v_nu}"
                )

    # Compute 80 EeV and 100 EeV suppression ratio S_spec(80, 100) for S1 vs S2
    log("\n--- PART B3. High-Energy Tail Suppression S(80 EeV) and S(100 EeV) vs Auger PRD 2020 ---")
    i19 = int(np.argmin(np.abs(E_GRID - 1.0e19)))
    i80 = int(np.argmin(np.abs(E_GRID - 8.0e19)))
    i100 = int(np.argmin(np.abs(E_GRID - 1.0e20)))
    auger_s80 = float(((8e19 ** 3) * e630.auger_J_cm2(8e19)) / AUGER_E3J_10)
    auger_s100 = float(((1e20 ** 3) * e630.auger_J_cm2(1e20)) / AUGER_E3J_10)
    log(f"Auger PRD 2020 observed: S(60)={AUGER_SSPEC_60:.3f}  S(80)={auger_s80:.3f}  S(100)={auger_s100:.3f}")
    for tag, r in (
        ("GR S1 m=0", gr_m0),
        ("Cand A S1 m=0 k=0.1", res_s1[0.0][0.1]),
        ("Cand A S1 m=3 k=0.1", res_s1[3.0][0.1]),
        ("Cand A S2(10% H) m=0 k=0.1", res_s2[0.0][0.10][0.1]),
        ("Cand A S2(20% H) m=0 k=0.1", res_s2[0.0][0.20][0.1]),
        ("Cand A S2(31% H) m=0 k=0.1", res_s2[0.0][0.31][0.1]),
        ("Cand A S2(20% H) m=3 k=0.1", res_s2[3.0][0.20][0.1]),
        ("Cand A S2(31% H) m=3 k=0.3", res_s2[3.0][0.31][0.3]),
    ):
        s80 = float(r["E3J"][i80] / r["E3J"][i19])
        s100 = float(r["E3J"][i100] / r["E3J"][i19])
        log(f"{tag:28s}: S(60)={r['S_spec_60']:.3f}  S(80)={s80:.3f}  S(100)={s100:.3f}  E_1/2={r['E_half']:.2e}")

    out_txt = os.path.join(HERE, "r636_output.txt")
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    # 3-panel plot (<= 3 series/panel)
    style(plt)
    fig, axs = plt.subplots(1, 3, figsize=(15.5, 4.6))

    ax = axs[0]
    m_sp = (E_GRID >= 1.8e18) & (E_GRID <= 2.0e20)
    Es = E_GRID[m_sp]
    ax.loglog(Es, (Es ** 3) * e630.auger_J_cm2(Es) / AUGER_E3J_10, color=INK, lw=2.2, ls="--", label="Auger PRD 2020 fit")
    ax.loglog(Es, res_s1[0.0][0.1]["E3J"][m_sp] / AUGER_E3J_10, color=S1, lw=2.0, label="Cand. A Mixed S1 ($\\kappa=0.1$)")
    ax.loglog(Es, res_s2[0.0][0.31][0.1]["E3J"][m_sp] / AUGER_E3J_10, color=S2, lw=2.0, label="Cand. A + 31% H ($\\kappa=0.1$)")
    ax.set_ylim(2e-2, 4.0)
    ax.set_xlabel("Cosmic-ray energy $E$ (eV)")
    ax.set_ylabel("$E^3 J(E) / [E^3 J(10\\,\\mathrm{EeV})]$")
    ax.set_title("Spectrum suppression vs Auger")
    ax.legend(loc="lower left", fontsize=8)

    ax = axs[1]
    m_comp = (E_GRID >= 2.0e18) & (E_GRID <= 8.0e19)
    Ec = E_GRID[m_comp]
    ax.semilogx(Ec, gr_m0["mean_lnA"][m_comp], color=MUTED, lw=2.0, ls="--", label="GR Mixed S1 ($\\kappa=0$)")
    ax.semilogx(Ec, res_s1[0.0][0.1]["mean_lnA"][m_comp], color=S1, lw=2.0, label="Cand. A Mixed S1 ($\\kappa=0.1$)")
    ax.semilogx(Ec, res_s2[0.0][0.31][0.1]["mean_lnA"][m_comp], color=S2, lw=2.0, label="Cand. A + 31% H ($\\kappa=0.1$)")
    ax.set_ylim(-0.1, 4.2)
    ax.set_xlabel("Cosmic-ray energy $E$ (eV)")
    ax.set_ylabel("$\\langle \\ln A \\rangle$")
    ax.set_title("Composition $\\langle \\ln A \\rangle(E)$")
    ax.legend(loc="upper left", fontsize=8)

    ax = axs[2]
    m_nu = (E_GRID >= 1.0e17) & (E_GRID <= 1.0e20)
    En = E_GRID[m_nu]
    ax.loglog(En, res_s1[3.0][0.1]["E2_Phi_nu_GeV"][m_nu], color=S1, lw=2.0, label="Cand. A Mixed S1 (SFR $m=3$)")
    ax.loglog(En, res_s2[3.0][0.31][0.1]["E2_Phi_nu_GeV"][m_nu], color=S2, lw=2.0, label="Cand. A + 31% H (SFR $m=3$)")
    ax.axhline(ICECUBE_LIM_1EEV, color=INK, lw=1.6, ls=":", label="IceCube 12.6-yr 90% CL (1 EeV)")
    ax.set_ylim(1e-13, 1e-7)
    ax.set_xlabel("Neutrino energy $E_\\nu$ (eV)")
    ax.set_ylabel("$E_\\nu^2 \\Phi_\\nu$ (GeV cm$^{-2}$ s$^{-1}$ sr$^{-1}$)")
    ax.set_title("Cosmogenic neutrinos vs IceCube")
    ax.legend(loc="lower left", fontsize=8)

    fig_path = os.path.join(HERE, "r636_auger_matched_neutrinos.png")
    fig.savefig(fig_path, dpi=150, bbox_inches="tight")
    log(f"\n[done in {time.time() - t0:.1f}s] saved {out_txt} and {fig_path}")


if __name__ == "__main__":
    main()
