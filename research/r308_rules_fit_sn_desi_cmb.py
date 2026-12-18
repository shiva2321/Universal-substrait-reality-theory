"""
r308 - E303: dark-energy RULES that keep the 'size is set by the cosmos' idea, fitted to supernovae + DESI DR2 BAO + Planck CMB (omega_m, theta_*), with the
real early-universe limits (BBN, CMB) applied to the best fits.

Rules (all deterministic, mean field; units: H^2 in (100 km/s/Mpc)^2, 8 pi G / 3 = 1):
  LCDM            rho_L = constant                                        (reference)
  CPL             rho_L(a) with w0, wa                                     (reference ceiling: what any smooth history can gain)
  HDE-future      rho_L = c^2 / L^2, L = future event horizon              (non-local in the FUTURE; integration constant = Omega_L0)
  HDE-past        rho_L = c^2 / R_p^2, R_p = particle horizon              (causal, scale free: control, known to fail)
  Ricci           rho_L = alpha (dH/dt + 2 H^2)                            (local in H, scale free, integration constant)
  tracker         rho_L = alpha / (3 sqrt(V)), V = past-cone 4-volume      (B's mean field, causal, scale free)
  const+tracker   rho_L = (lam0 + alpha / sqrt(V)) / 3                     (how much of Lambda may follow the cone volume?)
Parameters: omega_m = Omega_m h^2 (prior 0.1430 +- 0.0011), h; for rules whose h follows from the rule, h is derived.
Engine and limits: de_rules.py (see its header for what it does and does not include).

Output: results/r308_rules_fit_sn_desi_cmb.txt, figures/r308_*_overview.png
"""
import math
import os
import sys
import time

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import de_rules as dr                                         # noqa: E402
import lam_bench as lb                                        # noqa: E402

OUT = []


def rep(s=""):
    print(s, flush=True)
    OUT.append(s)


LNA, _r, DLN = dr.make_grid(math.log(1e-12), 80)
A = np.exp(LNA)
BIG = 1e6


def build(model, p):
    """returns (rl, wm, h) on the grid A or None if invalid"""
    if model == "LCDM":
        wm, h = p
        if not (0.05 < wm < 0.3 and 0.4 < h < 1.0 and h * h > wm + dr.W_R):
            return None
        return dr.rule_lcdm(LNA, wm, h), wm, h
    if model == "CPL":
        wm, h, w0, wa = p
        if not (0.05 < wm < 0.3 and 0.4 < h < 1.0 and h * h > wm + dr.W_R):
            return None
        return dr.rule_cpl(LNA, wm, h, w0=w0, wa=wa), wm, h
    if model == "HDE-future":
        wm, h, c = p
        if not (0.05 < wm < 0.3 and 0.4 < h < 1.0 and h * h > wm + dr.W_R and 0.2 < c < 3.0):
            return None
        return dr.rule_hde_future(LNA, wm, h, c=c), wm, h
    if model == "Ricci":
        wm, h, al = p
        if not (0.05 < wm < 0.3 and 0.4 < h < 1.0 and 0.05 < al < 2.0):
            return None
        return dr.rule_ricci(LNA, wm, h, alpha=al), wm, h
    if model == "HDE-past":
        wm, c = p
        if not (0.05 < wm < 0.3 and 0.05 < c < 5.0):
            return None
        rl = dr.rule_hde_past(LNA, wm, 0.7, c=c)
        h = math.sqrt(dr.rho_nl(1.0, wm) + rl[-1])
        return rl, wm, h
    if model == "tracker":
        wm, al = p
        if not (0.05 < wm < 0.3 and 0.0 < al < 0.36):
            return None
        rl = dr.tracker_cone_curve(LNA, wm, 0.7, al)
        h = math.sqrt(dr.rho_nl(1.0, wm) + rl[-1])
        return rl, wm, h
    if model == "const+tracker":
        wm, lam0, al = p
        if not (0.05 < wm < 0.3 and lam0 > 0.0 and 0.0 <= al < 0.36):
            return None
        rl = dr.tracker_cone_curve(LNA, wm, 0.7, al, lam0=lam0)
        h = math.sqrt(dr.rho_nl(1.0, wm) + rl[-1])
        return rl, wm, h
    raise ValueError(model)


def chi2(model, p, detail=False):
    b = build(model, p)
    if b is None:
        return BIG
    rl, wm, h = b
    if not np.all(np.isfinite(rl)) or h <= 0.3 or h > 1.2:
        return BIG
    try:
        return dr.chi2_cmb_bao_sn(rl, wm, h, a_grid=A, detail=detail)
    except Exception:
        return BIG


def fit(model, starts, bounds_scale=None):
    best = None
    for s in starts:
        r = minimize(lambda p: chi2(model, p), s, method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-4, maxiter=4000, maxfev=4000))
        if best is None or r.fun < best.fun:
            best = r
    return best


def w_today(rl):
    """w of the dark energy today: w = -1 - (1/3) dln rho / dln a"""
    i = len(rl) - 1
    d = (math.log(rl[i]) - math.log(rl[i - 3])) / (LNA[i] - LNA[i - 3])        # backward difference over 0.04 e-fold (w today to ~0.01)
    return -1 - d / 3


rep("r308  E303  rules that keep the size idea, fitted to SN + DESI DR2 BAO + Planck (omega_m, theta_*), with the early limits")
rep("data: Pantheon+ (1580 SNe, shape only, diagonal errors), DESI DR2 BAO (13 numbers, absolute with r_d from omega_m), Planck 2018 omega_m = 0.1430 +- 0.0011,")
rep("100 theta_* = 1.04110 +- 0.00031.  chi^2 totals; 'dchi2' is against the best LCDM on the same data.  limits from E250 (lam_bench.LIMITS).")
rep()

t0 = time.time()
res = {}
res["LCDM"] = fit("LCDM", [[0.143, 0.68]])
base = res["LCDM"].fun
d0 = chi2("LCDM", res["LCDM"].x, detail=True)
rep(f"LCDM: omega_m = {res['LCDM'].x[0]:.4f}, h = {res['LCDM'].x[1]:.4f} (Omega_m = {res['LCDM'].x[0] / res['LCDM'].x[1] ** 2:.4f}), chi2 = {base:.2f}: "
    f"SN {d0['sn']:.1f}, BAO {d0['bao']:.1f}, theta {d0['theta']:.2f}, omega_m {d0['wm']:.2f}")
res["CPL"] = fit("CPL", [[0.141, 0.67, -0.8, -0.8], [0.14, 0.66, -0.9, -0.3], [0.145, 0.70, -1.0, 0.0]])
res["HDE-future"] = fit("HDE-future", [[0.141, 0.68, 0.8], [0.14, 0.67, 1.0], [0.14, 0.66, 0.6]])
res["Ricci"] = fit("Ricci", [[0.14, 0.68, 0.4], [0.14, 0.68, 0.2], [0.14, 0.68, 0.8]])
res["HDE-past"] = fit("HDE-past", [[0.141, 1.0], [0.141, 0.5], [0.141, 2.0]])
res["tracker"] = fit("tracker", [[0.141, 0.2], [0.141, 0.3], [0.141, 0.1]])
res["const+tracker"] = fit("const+tracker", [[0.141, 1.3, 0.003], [0.141, 1.3, 0.02], [0.141, 1.2, 0.1]])
rep(f"(fits took {time.time() - t0:.0f} s)")
rep()

names = ["LCDM", "CPL", "HDE-future", "Ricci", "HDE-past", "tracker", "const+tracker"]
npar = {"LCDM": 2, "CPL": 4, "HDE-future": 3, "Ricci": 3, "HDE-past": 2, "tracker": 2, "const+tracker": 3}
parn = {"LCDM": "omega_m, h", "CPL": "omega_m, h, w0, wa", "HDE-future": "omega_m, h, c", "Ricci": "omega_m, h, alpha", "HDE-past": "omega_m, c",
        "tracker": "omega_m, alpha", "const+tracker": "omega_m, lam0, alpha"}
rep(f"{'rule':<14s} {'k':>2s} {'chi2':>9s} {'dchi2':>8s} {'dAIC':>8s}  {'SN':>7s} {'BAO':>6s} {'theta':>6s}  best parameters")
tabd = {}
for m in names:
    r = res[m]
    d = chi2(m, r.x, detail=True)
    tabd[m] = d
    if d is BIG or not isinstance(d, dict):
        rep(f"{m:<14s}  no valid fit")
        continue
    dd = r.fun - base
    pstr = ", ".join(f"{v:.4f}" for v in r.x)
    rep(f"{m:<14s} {npar[m]:2d} {r.fun:9.2f} {dd:+8.2f} {dd + 2 * (npar[m] - 2):+8.2f}  {d['sn']:7.1f} {d['bao']:6.2f} {d['theta']:6.2f}  [{parn[m]}] = {pstr}   H0 = {d['H0']:.2f}")
rep()

# ---------------------------------------------------------------------------------------------------------------------------
# early-universe check of every best fit, and dark-energy history summary
# ---------------------------------------------------------------------------------------------------------------------------
rep("Early universe and history of the best fits  (limits: |H/Hstd - 1| < 0.025 at BBN, Omega_DE < 0.0087 loose / 0.0036 tight at the CMB epoch, < 0.02 at z < 50)")
rep(f"{'rule':<14s} {'Om_L today':>10s} {'w today':>8s} {'Om_L BBN':>10s} {'dS BBN':>8s} {'Om_L CMB':>10s} {'Om_L z<50 max':>14s}  {'BBN':>4s} {'CMB':>4s} {'tight':>5s} {'z<50':>5s}")
early = {}
for m in names:
    r = res[m]
    b = build(m, r.x)
    if b is None:
        continue
    rl, wm, h = b
    e = dr.early_check(A, rl, wm)
    early[m] = e
    om_today = rl[-1] / (dr.rho_nl(1.0, wm) + rl[-1])
    pz50 = "yes" if abs(e["om_z50"]) < lb.LIMITS["late_early_de"] else "NO"
    rep(f"{m:<14s} {om_today:10.3f} {w_today(rl):8.3f} {max(abs(e['om_bbn_fo']), abs(e['om_bbn_dn'])):10.2e} {e['dS_bbn']:8.2e} {e['om_cmb']:10.2e} {e['om_z50']:14.2e}  "
        f"{'yes' if e['pass_bbn'] else 'NO':>4s} {'yes' if e['pass_cmb'] else 'NO':>4s} {'yes' if e['pass_cmb_tight'] else 'NO':>5s} {pz50:>5s}")
rep()


# robustness: drop the omega_m prior (omega_m then fixed only by theta_* and BAO)
rep("Robustness: omega_m prior dropped (theta_* and BAO only)")
dr.USE_WM_PRIOR = False
b0 = fit("LCDM", [[0.141, 0.68]]).fun
for m, st in (("CPL", [[0.141, 0.67, -0.8, -0.8], [0.14, 0.66, -0.9, -0.3]]), ("HDE-future", [[0.141, 0.68, 0.8], [0.13, 0.66, 0.7]]), ("Ricci", [[0.14, 0.68, 0.4]])):
    r = fit(m, st)
    rep(f"   {m:<12s} dchi2 vs LCDM (same data, no omega_m prior) = {r.fun - b0:+8.2f}   parameters {', '.join(f'{v:.4f}' for v in r.x)}")
dr.USE_WM_PRIOR = True
rep()
# ---------------------------------------------------------------------------------------------------------------------------
# how much of Lambda may follow the cone volume?  profile in alpha for const + tracker
# ---------------------------------------------------------------------------------------------------------------------------
rep("How much of Lambda may follow 1/sqrt(V)?  profile of chi2 in alpha for rho_L = (lam0 + alpha/sqrt(V))/3  (omega_m and lam0 refitted at each alpha)")
rep(f"{'alpha':>8s} {'dchi2 (data)':>13s} {'tracker share of rho_L today':>30s} {'Om_tracker BBN':>15s} {'Om_tracker CMB':>15s}")
prof = []
last = res["const+tracker"].x
for al in (0.0, 0.0005, 0.001, 0.002, 0.003, 0.005, 0.01, 0.02, 0.05, 0.1):
    r = minimize(lambda p: chi2("const+tracker", [p[0], p[1], al]), [last[0], last[1]], method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-4, maxiter=3000))
    wm, lam0 = r.x
    b = build("const+tracker", [wm, lam0, al])
    if b is None:
        continue
    rl, wm, h = b
    rl_tr = dr.tracker_cone_curve(LNA, wm, 0.7, al, lam0=0.0) if al > 0 else np.zeros_like(rl)
    # tracker piece computed in the SAME history is not separable exactly (V depends on the total); the share below uses the piece alpha/(3 sqrt(V)) on that history
    # recompute with the history of the combined model: V from the combined expansion
    H2 = dr.rho_nl(A, wm) + rl
    V, _ = dr.cone_volume_history(LNA, H2)
    piece = al / (3 * np.sqrt(np.maximum(V, 1e-300)))
    sh_today = piece[-1] / rl[-1]
    rn = dr.rho_nl(A, wm)
    om_piece = piece / (rn + rl)
    ibbn = int(np.argmin(np.abs(A - 3.35e-9)))
    icmb = int(np.argmin(np.abs(A - 9.1e-4)))
    prof.append((al, r.fun - base, sh_today, om_piece[ibbn], om_piece[icmb]))
    rep(f"{al:8.4f} {r.fun - base:13.2f} {sh_today:30.4f} {om_piece[ibbn]:15.4f} {om_piece[icmb]:15.4f}")
    last = [wm, lam0]
rep("   (data: dchi2 < 4 is 2 sigma for one parameter; the early limits are 0.0036 to 0.0087 at the CMB epoch and 0.05 at BBN, for the same piece)")
rep()

with open(os.path.join(HERE, "results", "r308_rules_fit_sn_desi_cmb.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")

# ---------------------------------------------------------------------------------------------------------------------------
# figure
# ---------------------------------------------------------------------------------------------------------------------------
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 3, figsize=(16, 4.6))
cols = {"LCDM": "k", "CPL": "#999933", "HDE-future": "#228833", "Ricci": "#aa3377", "HDE-past": "#66ccee", "tracker": "#cc3311", "const+tracker": "#ee7733"}
ma = (A > 1e-4)
for m in names:
    r = res[m]
    b = build(m, r.x)
    if b is None:
        continue
    rl, wm, h = b
    ax[0].semilogy(np.log10(1 / A[ma] - 1 + 1e-9) if False else A[ma], (rl / (dr.rho_nl(A, wm) + rl))[ma] + 1e-12, color=cols[m], label=m)
ax[0].set_xscale("log")
ax[0].set_xlabel("scale factor a")
ax[0].set_ylabel("dark-energy share")
ax[0].set_ylim(1e-9, 1.5)
ax[0].legend(fontsize=7)
ax[0].set_title("share of dark energy, best fit of each rule")
mm = A > 0.2
for m in names:
    r = res[m]
    b = build(m, r.x)
    if b is None:
        continue
    rl, wm, h = b
    ax[1].plot(1 / A[mm] - 1, rl[mm] / rl[-1], color=cols[m], label=m)
ax[1].set_xlim(2.5, 0)
ax[1].set_ylim(0, 5)
ax[1].set_xlabel("z")
ax[1].set_ylabel("rho_L(z) / rho_L(0)")
ax[1].set_title("history of the dark-energy density")
dd = [res[m].fun - base for m in names]
ax[2].barh(range(len(names)), np.clip(dd, -20, 300), color=[cols[m] for m in names])
ax[2].set_yticks(range(len(names)))
ax[2].set_yticklabels(names)
ax[2].axvline(0, color="k", lw=0.8)
for i, d in enumerate(dd):
    ax[2].text(max(min(d, 300), 0) + 3, i, f"{d:+.1f}", va="center", fontsize=8)
ax[2].set_xlabel("chi2 - chi2(LCDM)   (SN + DESI + Planck omega_m, theta_*)")
ax[2].set_title("data fit")
plt.tight_layout()
plt.savefig(os.path.join(HERE, "figures", "r308_rules_fit_sn_desi_cmb_overview.png"), dpi=130)
print("saved")
