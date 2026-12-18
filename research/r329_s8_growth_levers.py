"""
r329 / E324 -- The S8 (weak-lensing) tension against the medium picture (status December 2026).

Question: the late-universe lensing and clustering probes ask for a few per cent less clumping than the CMB predicts.
Does the medium (A: rest-frame flow sector; B: Lorentz invariant; texture-wave radiation; B's Lambda ripple) shift the
growth of structure, and in which direction?

Levers and how they are computed
  L1. A's flow sector (Einstein-aether, E60): Friedmann's constant is G_cos = G_N/(1 + 3 c2/2) (c13 = 0, c2 > 0 for
      stability) while clumping follows Newton's G_N (quasi-static limit, aether-perturbation terms of order c14 ~ 1e-7
      dropped, an assumption).  Linear growth is integrated from z = 1000 with source (3/2) Omega_m(a) (1 + eps) delta,
      eps = G_N/G_cos - 1 = 3 c2/2, from the same CMB-set amplitude.  S8 ~ D(a=1) at fixed Omega_m.
  L2. Texture-wave radiation (E210, Delta N_eff <= 0.30): CAMB, all parameters refit along the Fisher degeneracy of E322,
      sigma8 and S8 recomputed.
  L3. B's Lambda ripple: zero-mean share s(a) of the energy budget (E322's Ornstein-Uhlenbeck model), growth recomputed.

Run: python3 research/r329_s8_growth_levers.py   (about 1 minute; numpy, scipy, camb, matplotlib; needs the E322 cache)
"""
import math
import os
import sys

import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r329_s8_growth_levers"
R = Report(NAME)

# ---------------------------------------------------------------- data (typed)
R.section("0. The tension (typed; sources in E324)")
S8 = {
    "CMB combined (Planck+ACT DR6+SPT-3G)": (0.836, 0.0125),
    "DES Y6 3x2pt": (0.789, 0.012),
    "KiDS-Legacy [from memory: 0.815 +0.016 -0.021]": (0.815, 0.0185),
    "HSC + BOSS lensing (Luo+ 2025)": (0.8294, 0.0110),
    "eROSITA clusters": (0.86, 0.010),
}
for k, (v, s) in S8.items():
    R(f"  {k:52s} S8 = {v:.4f} +- {s:.4f}   ratio to CMB {v / S8['CMB combined (Planck+ACT DR6+SPT-3G)'][0] - 1:+.1%}")
w = np.array([1 / S8[k][1] ** 2 for k in ("DES Y6 3x2pt", "KiDS-Legacy [from memory: 0.815 +0.016 -0.021]", "HSC + BOSS lensing (Luo+ 2025)")])
v = np.array([S8[k][0] for k in ("DES Y6 3x2pt", "KiDS-Legacy [from memory: 0.815 +0.016 -0.021]", "HSC + BOSS lensing (Luo+ 2025)")])
wl, wl_s = (w * v).sum() / w.sum(), 1 / math.sqrt(w.sum())
cmb, cmb_s = S8["CMB combined (Planck+ACT DR6+SPT-3G)"]
ratio, ratio_s = wl / cmb - 1, math.hypot(wl_s / cmb, cmb_s / cmb * wl / cmb)
R(f"  weighted weak-lensing mean {wl:.4f} +- {wl_s:.4f}: {ratio:+.1%} +- {ratio_s:.1%} of the CMB value ({abs(ratio) / ratio_s:.1f} sigma low)")
R("  DES Y6 alone is 2.6 sigma low in S8 (1.8 sigma in the full parameter space); KiDS-Legacy and HSC+BOSS agree with the CMB;")
R("  eROSITA clusters sit above. The tension is smaller than in 2021-2024 and is carried mainly by DES.")

# ---------------------------------------------------------------- growth ODE
OM, OR_ = 0.3153, 9.1e-5          # Omega_m and radiation (Planck-like, h = 0.6736)
OL = 1 - OM - OR_


def growth(eps, a_i=1e-3, shares=None, xgrid=None, rtol=1e-8):
    """D(a=1) with source (1+eps); optional ripple shares s(x) multiplying E^2 by 1/(1-s)."""
    def E2(x):
        base = OM * math.exp(-3 * x) + OR_ * math.exp(-4 * x) + OL
        if shares is None:
            return base, (-3 * OM * math.exp(-3 * x) - 4 * OR_ * math.exp(-4 * x)) / base
        s = np.interp(x, xgrid, shares)
        ds = (np.interp(x + 1e-4, xgrid, shares) - np.interp(x - 1e-4, xgrid, shares)) / 2e-4
        e2 = base / (1 - s)
        return e2, (-3 * OM * math.exp(-3 * x) - 4 * OR_ * math.exp(-4 * x)) / base + ds / (1 - s)

    def rhs(x, y):
        e2, dln = E2(x)
        om_a = OM * math.exp(-3 * x) / e2
        return [y[1], -(2 + 0.5 * dln) * y[1] + 1.5 * om_a * (1 + eps) * y[0]]

    aeq = OR_ / OM
    yy = a_i / aeq
    y0 = [1 + 1.5 * yy, 1.5 * yy]                       # Meszaros growing mode, same initial data for all eps
    sol = solve_ivp(rhs, [math.log(a_i), 0.0], y0, rtol=rtol, atol=1e-10, method='RK45')
    return sol.y[0, -1]


D0 = growth(0.0)
R.section("1. A's flow sector: growth against eps = G_N/G_cos - 1 = 3 c2/2")
R(f"  {'eps':>8s} {'c2':>8s} {'D(1)/D0 - 1':>12s}   S8 -> {'':s}")
slope_rows = []
for eps in (-0.02, -0.01, -0.005, 0.0, 0.002, 0.005, 0.01, 0.02, 0.05):
    d = growth(eps) / D0 - 1
    d4 = growth(eps, a_i=1e-4) / growth(0.0, a_i=1e-4) - 1
    slope_rows.append((eps, d))
    R(f"  {eps:+8.3f} {eps / 1.5:+8.4f} {d:+12.2%}   (start z = 1e4: {d4:+.2%})   S8 = {0.836 * (1 + d):.3f}")
k = (growth(0.001) / D0 - 1) / 0.001
R(f"  growth sensitivity: d ln D / d eps = {k:.2f}   (pure matter era from z = 1000 would give 0.6 ln(1000) = {0.6 * math.log(1000):.2f}; dark energy cuts it)")

R("  What the data would like: the weighted lensing mean is "
  f"{ratio:+.1%} below the CMB, which needs eps = {ratio / k:+.4f} (c2 = {ratio / k / 1.5:+.4f}), a NEGATIVE c2:")
R("  that makes the aether's scalar mode unstable (c_S^2 < 0, E60), so the stable sign of A's flow sector raises S8 and worsens this tension.")
eps_hi = (ratio + 1.64 * ratio_s) / k      # 95 % one-sided: how much extra growth the lensing mean allows
R(f"  95 % one-sided: the lensing mean allows at most eps <= {max(eps_hi, 0):.4f} on top of the CMB value ({ratio + 1.64 * ratio_s:+.1%} room);")
R(f"  taking the CMB side only (S8 free within its own 1.5 % error): eps <= {1.64 * cmb_s / cmb / k:.4f} -> c2 <= {1.64 * cmb_s / cmb / k / 1.5:.4f}")
R("  So c2 <~ 0.004 (and ~0 if the lensing mean is taken at face value), 20 times tighter than E60's 0.093 (assumption: growth uses G_N, expansion G_cos; a full aether")
R("  perturbation calculation was not done).")

# ---------------------------------------------------------------- texture-wave radiation
R.section("2. Texture-wave radiation (Delta N_eff = 0.30) and S8, CAMB with the other parameters refit")
import camb  # noqa: E402

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "r327_hubble_tension_levers_fisher.npz")
z = np.load(CACHE)
dC, C0 = z["dC"], z["C0"]
PN = ["ombh2", "omch2", "H0", "ln10As", "ns", "tau", "Neff"]
FID = dict(ombh2=0.02237, omch2=0.1200, H0=67.36, ln10As=3.044, ns=0.9649, tau=0.0544, Neff=3.044)
ell = np.arange(2, 2501)
FS = 0.57


def fisher(scale=1.0, tau_prior=0.0073):
    s_ = 5.0 / 60 * math.pi / 180 / math.sqrt(8 * math.log(2))
    f = np.exp(ell * (ell + 1) * s_ ** 2)
    nT = (33 * scale / 60 * math.pi / 180) ** 2 * f
    nP = (57 * scale / 60 * math.pi / 180) ** 2 * f
    cov = np.zeros((len(ell), 2, 2))
    cov[:, 0, 0], cov[:, 0, 1], cov[:, 1, 0], cov[:, 1, 1] = C0[:, 0] + nT, C0[:, 1], C0[:, 1], C0[:, 2] + nP
    inv = np.linalg.inv(cov)
    M = np.zeros((7, len(ell), 2, 2))
    for i in range(7):
        M[i, :, 0, 0], M[i, :, 0, 1], M[i, :, 1, 0], M[i, :, 1, 1] = dC[i, :, 0], dC[i, :, 1], dC[i, :, 1], dC[i, :, 2]
    wl_ = (2 * ell + 1) / 2 * FS
    F = np.zeros((7, 7))
    for i in range(7):
        for j in range(i, 7):
            F[i, j] = F[j, i] = np.sum(wl_ * np.einsum("lab,lbc,lcd,lda->l", inv, M[i], inv, M[j]))
    F[5, 5] += 1 / tau_prior ** 2
    return F


F = fisher()
idx = list(range(6))
slope = -np.linalg.inv(F[np.ix_(idx, idx)]) @ F[idx, 6]


def sigma8(p):
    pars = camb.set_params(H0=p["H0"], ombh2=p["ombh2"], omch2=p["omch2"], tau=p["tau"], As=math.exp(p["ln10As"]) * 1e-10,
                           ns=p["ns"], nnu=p["Neff"], mnu=0.06, lmax=2000)
    pars.set_matter_power(redshifts=[0.0], kmax=2.0)
    pars.NonLinear = camb.model.NonLinear_none
    res = camb.get_results(pars)
    s8 = res.get_sigma8_0()
    om = (p["ombh2"] + p["omch2"]) / (p["H0"] / 100) ** 2
    return s8, om


s8_0, om_0 = sigma8(FID)
p1 = dict(FID)
dN = 4.40 * 0.51 ** 4
for kk, sl in zip(PN[:6], slope):
    p1[kk] += sl * dN
p1["Neff"] += dN
s8_1, om_1 = sigma8(p1)
S8_0, S8_1 = s8_0 * math.sqrt(om_0 / 0.3), s8_1 * math.sqrt(om_1 / 0.3)
R(f"  baseline: sigma8 = {s8_0:.4f}, Omega_m = {om_0:.4f}, S8 = {S8_0:.4f}")
R(f"  + Delta N_eff = {dN:.2f} with H0 {p1['H0']:.2f}, omch2 {p1['omch2']:.4f}, ombh2 {p1['ombh2']:.5f}, ns {p1['ns']:.4f}, ln10As {p1['ln10As']:.3f} refit:")
R(f"    sigma8 = {s8_1:.4f} ({s8_1 / s8_0 - 1:+.2%}), Omega_m = {om_1:.4f}, S8 = {S8_1:.4f} ({S8_1 / S8_0 - 1:+.2%})")
R(f"  sigma8 rises {s8_1 / s8_0 - 1:+.1%} but Omega_m falls {om_1 / om_0 - 1:+.1%} along the degeneracy, so S8 is nearly unchanged ({S8_1 / S8_0 - 1:+.2%}): radiation does not help S8.")

# ---------------------------------------------------------------- B ripple
R.section("3. B's Lambda ripple (alpha = 0.01 and 0.03), growth from the same initial data")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(329)
zz = np.exp(np.linspace(math.log(1 + 1e-4), math.log(1 + 3e4), 3000)) - 1
x = -np.log(1 + zz)
order = np.argsort(x)                               # increasing x
xs = x[order]
E = np.sqrt(OM * (1 + zz) ** 3 + OR_ * (1 + zz) ** 4 + OL)
age = np.concatenate([np.cumsum((((1 / E)[:-1] + (1 / E)[1:]) / 2 * np.abs(np.diff(np.log(1 + zz))))[::-1])[::-1], [0]]) + 1e-12
u = 4 * np.log(age)                                 # ln V ~ 4 ln t; increasing with x


def ou_shares(sigma, n):
    uo = u[order]
    out = np.empty((n, len(uo)))
    xx = rng.standard_normal(n)
    out[:, 0] = xx
    rho = np.exp(-np.diff(uo) / 2)
    for kq in range(1, len(uo)):
        xx = rho[kq - 1] * xx + np.sqrt(1 - rho[kq - 1] ** 2) * rng.standard_normal(n)
        out[:, kq] = xx
    return out * sigma


for alpha in (0.01, 0.03):
    sh = ou_shares(2.0 * alpha, 60)
    d = []
    for s_ in sh:
        s_ = np.clip(s_, -0.3, 0.3)
        s_ = np.where(zz[order] > 50, np.clip(s_, -0.0087, 0.0087), s_)   # Planck early-dark-energy bound on the early part
        d.append(growth(0.0, shares=s_, xgrid=xs, rtol=1e-6) / growth(0.0, rtol=1e-6) - 1)
    d = np.array(d)
    R(f"  alpha = {alpha}: change of S8 mean {d.mean():+.2%}, rms {d.std():.2%}, 5-95 % [{np.percentile(d, 5):+.2%}, {np.percentile(d, 95):+.2%}]")
R("  The ripple is zero-mean: a random universe can have S8 higher or lower by a few per cent, not systematically lower.")

# ---------------------------------------------------------------- verdict
R.section("Verdict")
R("  Direction needed: S8 lower by ~3 % (lensing mean) or 5.6 % (DES Y6 alone). The medium offers: A's flow sector with its stable sign raises")
R(f"  S8 by {k:.1f} % per % of eps (c2 = 0.01 gives {(growth(0.015) / D0 - 1):+.1%}); extra radiation leaves it unchanged ({S8_1 / S8_0 - 1:+.1%});")
R("  B's ripple is zero-mean scatter (about +-2 % at alpha 0.01, +-5 % at 0.03); B itself (Lorentz invariant, G_cos = G_N) predicts the plain CMB value. Nothing helps; A hurts.")
R("  Plus: the growth bound c2 <~ 0.004 is a new, tighter limit on A (E60: 0.093; deuterium alone gives 0.06).")
R.save()

# ---------------------------------------------------------------- figure
import matplotlib.pyplot as plt  # noqa: E402
style(plt)
fig, ax = plt.subplots(figsize=(7.6, 4.3))
es = np.linspace(-0.02, 0.05, 36)
ax.plot(es / 1.5, [(growth(e) / D0 - 1) * 100 for e in es], color=S2, label="A: growth vs c2 (G_N/G_cos - 1 = 3 c2/2)")
ax.axhspan(ratio * 100 - ratio_s * 100, ratio * 100 + ratio_s * 100, color=S1, alpha=0.2, label="lensing mean vs CMB (1 sigma)")
ax.axhline(-5.6, color=S1, ls="--", lw=1)
ax.text(0.03, -5.4, "DES Y6 alone", color=S1, fontsize=8)
ax.axvspan(-0.0134, 0, color=MUTED, alpha=0.25)
ax.text(-0.0125, 3.2, "c2 < 0:\nunstable", fontsize=8, color=INK_2)
ax.axhline(0, color=MUTED)
ax.set_xlabel("aether coupling c2")
ax.set_ylabel("change of S8 (%)")
ax.set_title("E324: A's stable aether raises S8; the lensing data want it lower")
ax.legend(loc="upper left", fontsize=8)
save_fig(fig, NAME, "overview")
