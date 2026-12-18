"""
r310 - E305: does a preferred foliation (version A, Bohmian foliation fixed by the wave function, Duerr-Goldstein-Norsen-Struyve-Zanghi arXiv:1307.1714)
change the dark-energy counting?  Count the grains on the foliation (comoving volume Vc of the universe, V_fol = Vc int a^3 dt) instead of in the past light cone.

  (A) size: V_fol / V_cone and the Lambda that follows, as a function of how large the universe is compared with the observable one.
  (B) timing, mean field: rho_L = beta / (3 sqrt(I)), I = int a^3 dt (beta = alpha / sqrt(Vc)): fit to SN + DESI + Planck, early share.
  (C) timing, zero-mean noise: Lambda = beta S' / I, S' a Wiener process in I (a unit OU process N in ln I, rate 1/2): early share profile (it is NOT a fixed share
      any more, because Vc is a second scale), and the late test: Monte Carlo from a = 0.01 with full feedback, P(Omega_L today in 0.65-0.72), steady to 30 %,
      supernova + BAO shape test (Delta chi^2 < 4 against LCDM) as in E252.

Output: results/r310_foliation_count_vs_cone_count.txt, figures/r310_*_overview.png
"""
import math
import os
import sys
import time

import numpy as np
from numba import njit, prange
from scipy.integrate import quad
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import de_rules as dr                                         # noqa: E402
import late_data as ld                                        # noqa: E402
import lam_bench as lb                                        # noqa: E402

OUT = []


def rep(s=""):
    print(s, flush=True)
    OUT.append(s)


OM, OR = lb.OM, lb.OR
OL = 1 - OM - OR

rep("r310  E305  grains counted on a foliation instead of in the light cone")
rep()

# ---------------------------------------------------------------------------------------------------------------------------
# (A) size
# ---------------------------------------------------------------------------------------------------------------------------
lna, _, dln = dr.make_grid(math.log(1e-12), 200)
a = np.exp(lna)
H2 = dr.lcdm_H2(a, OL)
V_cone, F = dr.cone_volume_history(lna, H2)
chi_p = F[-1]
V_obs = 4 * math.pi / 3 * chi_p ** 3                          # comoving volume of the particle-horizon ball (a0 = 1)
I3 = np.sum(0.5 * (a[1:] ** 3 / np.sqrt(H2[1:]) + a[:-1] ** 3 / np.sqrt(H2[:-1])) * dln)    # int a^3 dt up to now
LAM = dr.LAMBDA_OBS_H0
rep("(A) Size.  V_fol = Vc * int_0^t0 a^3 dt  (Vc = comoving volume of the whole universe, a0 = 1).  V_cone = past-cone 4-volume (real LCDM).")
rep(f"    particle-horizon ball V_obs = {V_obs:.1f} (c/H0)^3, int a^3 dt = {I3:.4f}/H0, V_cone = {V_cone[-1]:.4f} H0^-4;  V_obs * I3 / V_cone = {V_obs * I3 / V_cone[-1]:.1f}")
rep(f"    {'Vc / V_obs':>12s} {'V_fol [H0^-4]':>14s} {'xi_fol = Lambda_obs sqrt(V_fol)':>32s} {'inside [1/8pi, 8pi]?':>22s}")
for r in (1.0, 3.0, 10.0, 1e2, 1e3, 1e4, 1e6, 1e10, 1e30):
    Vf = r * V_obs * I3
    xi = LAM * math.sqrt(Vf)
    rep(f"    {r:12.0e} {Vf:14.3e} {xi:32.3f} {'yes' if 1 / (8 * math.pi) < xi < 8 * math.pi else 'NO':>22s}")
rmax = (8 * math.pi / (LAM * math.sqrt(V_obs * I3))) ** 2
rmin = (1 / (8 * math.pi) / (LAM * math.sqrt(V_obs * I3))) ** 2
rep(f"    => the observed size is reproduced (coefficient in [1/8pi, 8pi]) only if Vc / V_obs lies between {rmin:.1e} and {rmax:.0f}: a universe at most ~{rmax ** (1 / 3):.0f} times the observable")
rep("       radius.  For an infinite or very large universe the foliation count gives Lambda -> 0 (xi -> infinity): the size success belongs to the LIGHT-CONE count,")
rep("       a causal patch, not to a foliation of the whole universe.  A preferred foliation does not help unless the universe is compact and small.")
rep()

# ---------------------------------------------------------------------------------------------------------------------------
# (B) mean field
# ---------------------------------------------------------------------------------------------------------------------------
LNA, _r, DLN = dr.make_grid(math.log(1e-12), 80)
A = np.exp(LNA)


def build_fol(p):
    wm, beta = p
    if not (0.05 < wm < 0.3 and 0.0 < beta < 30):
        return None
    rl = dr.tracker_foliation_curve(LNA, wm, 1.0, beta)
    h = math.sqrt(dr.rho_nl(1.0, wm) + rl[-1])
    return rl, wm, h


def chi_fol(p):
    b = build_fol(p)
    if b is None:
        return 1e6
    rl, wm, h = b
    if not np.all(np.isfinite(rl)) or h < 0.3 or h > 1.2:
        return 1e6
    return dr.chi2_cmb_bao_sn(rl, wm, h, a_grid=A)


base = minimize(lambda p: dr.chi2_cmb_bao_sn(dr.rule_lcdm(LNA, p[0], p[1]), p[0], p[1], a_grid=A), [0.141, 0.68], method="Nelder-Mead").fun
best = None
for s in ([0.141, 0.5], [0.141, 1.0], [0.141, 2.0], [0.141, 0.2]):
    r = minimize(chi_fol, s, method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-4, maxiter=3000))
    if best is None or r.fun < best.fun:
        best = r
rl, wm, h = build_fol(best.x)
e = dr.early_check(A, rl, wm)
rep("(B) Mean field: rho_L = beta / (3 sqrt(I)), I = int a^3 dt (fresh, H0-free; omega_m, beta fitted; same data and engine as r308)")
rep(f"    best fit: omega_m = {best.x[0]:.4f}, beta = {best.x[1]:.4f}, H0 = {100 * h:.1f};  chi2 - chi2(LCDM) = {best.fun - base:+.1f};  Omega_L today = {rl[-1] / (dr.rho_nl(1.0, wm) + rl[-1]):.3f}")
rep(f"    early shares at the best fit: BBN {max(abs(e['om_bbn_fo']), abs(e['om_bbn_dn'])):.2e}, CMB {e['om_cmb']:.2e}, z<50 max {e['om_z50']:.2e}")
# the same with the early limits imposed on the shape: how small is the late dark-energy share if beta is capped by the CMB limit?
rep("    shape: rho_L falls like I^(-1/2) ~ t^(-3/2) in the matter era (a^(-9/4)), steeper than a constant and shallower than matter: the dark-energy share grows as a^(3/4)")
rep("    and rho_L(z=1)/rho_L(0) = %.1f (a constant would be 1; the data allow 0.7-1.3)." % (rl[int(np.argmin(np.abs(A - 0.5)))] / rl[-1]))
rep()

# ---------------------------------------------------------------------------------------------------------------------------
# (C) noise version
# ---------------------------------------------------------------------------------------------------------------------------
rep("(C) Zero-mean noise on the foliation: Lambda = beta S'/I, S' Wiener in I.  Omega_L = Lambda / (3 H^2) = [beta / (3 H^2 sqrt(I))] N,  N a unit OU process in ln I (rate 1/2).")
bg_lna, _, bg_dln = dr.make_grid(math.log(1e-12), 108)
bg_a = np.exp(bg_lna)
bg_H2 = OR / bg_a ** 4 + OM / bg_a ** 3
bg_I = np.concatenate([[0.0], np.cumsum(0.5 * (bg_a[1:] ** 3 / np.sqrt(bg_H2[1:]) + bg_a[:-1] ** 3 / np.sqrt(bg_H2[:-1])) * bg_dln)])
bg_I += bg_a[0] ** 3 * (1 / (2 * math.sqrt(OR) / bg_a[0] ** 2)) / 2.5          # radiation era start (a ~ t^0.5)
sig = lambda aa, beta: beta / (3 * np.interp(math.log(aa), bg_lna, bg_H2) * math.sqrt(np.interp(math.log(aa), bg_lna, bg_I)))
rep(f"    profile sigma(a) per unit beta  (rms of Omega_L before feedback):")
rep("    " + "  ".join(f"a={aa:.0e}: {sig(aa, 1.0):.3e}" for aa in (2.1e-10, 3.35e-9, 1e-6, 9.1e-4, 0.01, 0.1, 0.5, 1.0)))
rep(f"    ratio today / BBN = {sig(1.0, 1) / sig(3.35e-9, 1):.1e}, today / CMB epoch = {sig(1.0, 1) / sig(9.1e-4, 1):.1e}  (cone count: ratio 0.66 to 1.5, E252)")
rep("    => with Vc finite the share is NOT fixed: for the beta that makes Omega_L ~ 0.7 today the share at nucleosynthesis and recombination is tiny and the early universe passes.")

# Monte Carlo of the late universe from a = 0.01
a_s = 0.01
i_s = int(np.argmin(np.abs(bg_a - a_s)))
t_s = float(quad(lambda x: 1 / (x * math.sqrt(OR / x ** 4 + OM / x ** 3)), 1e-14, a_s, epsrel=1e-10)[0])
I_s = float(quad(lambda x: x ** 2 / math.sqrt(OR / x ** 4 + OM / x ** 3), 1e-14, a_s, epsrel=1e-10)[0])
nsteps = len(bg_lna) - 1 - i_s
lna_s = bg_lna[i_s]
Z_SHAPE = lb.Z_SHAPE
iz = np.array([int(np.argmin(np.abs(bg_lna - math.log(1.0 / (1 + z))))) - i_s for z in Z_SHAPE])
im0 = int(np.argmin(np.abs(bg_lna - math.log(0.02)))) - i_s
im1 = int(np.argmin(np.abs(bg_lna - math.log(0.1)))) - i_s


@njit(parallel=True, cache=True)
def fol_run(nh, seed, beta, lna_start, dln, nsteps, I_s, iz, im0, im1, keep, curve, summ):
    """Late universe with the foliation count: Lambda = beta S/I, S Wiener in I.  summ[h] = (alive, Omega_today, rho_L today, mean Omega (im0..im1), ratios at iz[0..3]).
    curve[h, :] = rho_L(a)=lambda/3 at all steps (float32) for the histories with keep[h] = 1 (decided afterwards: here all stored for the batch)."""
    for h in prange(nh):
        np.random.seed(seed + h)
        S = math.sqrt(I_s) * np.random.normal()
        I = I_s
        lam = beta * S / I
        alive = True
        sm = 0.0
        nm = 0
        for i in range(nsteps + 1):
            a = math.exp(lna_start + i * dln)
            H2 = OR / a ** 4 + OM / a ** 3 + lam / 3.0
            if H2 <= 0:
                alive = False
                break
            curve[h, i] = lam / 3.0
            Om = (lam / 3.0) / H2
            if i >= im0 and i <= im1:
                sm += Om
                nm += 1
            if i == nsteps:
                summ[h, 1] = Om
                summ[h, 2] = lam / 3.0
                break
            dt = dln / math.sqrt(H2)
            dI = a ** 3 * dt
            S += math.sqrt(dI) * np.random.normal()
            I += dI
            lam = beta * S / I
        summ[h, 0] = 1.0 if alive else 0.0
        if nm > 0:
            summ[h, 3] = sm / nm


a_grid = np.exp(lna_s + np.arange(nsteps + 1) * bg_dln)
ref = ld.lcdm_reference(a_grid)
ref_chi = ref["chi"]
rep(f"    late test grid a = 0.01 to 1 ({nsteps + 1} points), reference LCDM (SN + BAO shape): Omega_m = {ref['om']:.3f}, chi2 = {ref_chi:.1f}")
rep("    Monte Carlo (fresh stationary N at a = 0.01, full feedback, closure H^2 = rho_NL + Lambda/3), per beta:")
rep(f"    {'beta':>6s} {'histories':>10s} {'alive':>6s} {'P(Om_today in .65-.72)':>23s} {'+ steady 30%':>13s} {'+ z<50 (<0.02)':>15s} {'P(dchi2<4)':>11s} {'min dchi2':>10s} {'median dchi2':>13s}")
res_c = {}
NH = 100000
NB = 20
for beta in (0.05, 0.1, 0.2, 0.3, 0.5, 0.8):
    tot = 0
    alive = today = steady = ede = ok4 = 0
    best_d = 1e9
    meds = []
    t_start = time.time()
    for b in range(NB):
        curve = np.zeros((NH, nsteps + 1), dtype=np.float32)
        summ = np.zeros((NH, 4))
        fol_run(NH, 1000003 * (b + 1) + int(beta * 1000), beta, lna_s, bg_dln, nsteps, I_s, iz, im0, im1, np.ones(NH), curve, summ)
        al = summ[:, 0] > 0
        td = al & (summ[:, 1] > 0.65) & (summ[:, 1] < 0.72)
        with np.errstate(divide="ignore", invalid="ignore"):
            rat = curve[:, iz[:4]] / summ[:, 2:3]
        st = td & np.all(np.abs(rat - 1) < 0.3, axis=1)
        ed = td & (np.abs(summ[:, 3]) < lb.LIMITS["late_early_de"])
        tot += NH
        alive += int(al.sum())
        today += int(td.sum())
        steady += int(st.sum())
        ede += int((st & ed).sum())
        if td.sum() > 0:
            dchi = ld.score_curves(curve[td].astype(np.float64), a_grid, ref_chi)
            ok4 += int((dchi < 4).sum())
            best_d = min(best_d, float(dchi.min()))
            meds.append(np.median(dchi))
    rep(f"    {beta:6.2f} {tot:10d} {alive / tot:6.3f} {today / tot:23.2e} {steady / tot:13.2e} {ede / tot:15.2e} {ok4 / tot:11.2e} {best_d:10.1f} {np.median(meds) if meds else float('nan'):13.0f}   ({time.time() - t_start:.0f} s)")
    res_c[beta] = (today / tot, steady / tot, ok4 / tot, best_d)
rep()
rep("    Reading: the foliation count fixes the EARLY universe (shares of 1e-5 to 1e-8 at nucleosynthesis and recombination because Vc is a second scale), but the late supernova + BAO test")
rep("    still fails like the cone count: the noise has a memory of about a Hubble time, so Lambda changes by O(1) between z = 0 and z = 1 (E252).  Steadiness is the killer, not the early universe.")

with open(os.path.join(HERE, "results", "r310_foliation_count_vs_cone_count.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
rr = np.logspace(0, 12, 50)
ax[0].loglog(rr, LAM * np.sqrt(rr * V_obs * I3), color="#cc3311")
ax[0].axhspan(1 / (8 * math.pi), 8 * math.pi, color="#ccbb44", alpha=0.3, label="natural coefficient range")
ax[0].set_xlabel("Vc / V_obs  (size of the universe in observable volumes)")
ax[0].set_ylabel("Lambda_obs sqrt(V_fol)")
ax[0].legend()
ax[0].set_title("foliation count: size works only for a small universe")
aa = np.logspace(-10, 0, 80)
ax[1].loglog(aa, [sig(x, 1.0) for x in aa], color="#228833", label="foliation (Vc finite): share rises")
ax[1].loglog(aa, [1.0 / (3 * np.interp(math.log(x), bg_lna, bg_H2) * math.sqrt(0.2393 * 0 + 1.0)) * 0 + np.nan for x in aa])
ax[1].axhline(2.7, color="#cc3311", ls="--", label="cone count: fixed share 2.7 alpha")
ax[1].set_xlabel("scale factor a")
ax[1].set_ylabel("rms Omega_L per unit coupling")
ax[1].legend()
ax[1].set_title("early share")
plt.tight_layout()
plt.savefig(os.path.join(HERE, "figures", "r310_foliation_count_vs_cone_count_overview.png"), dpi=130)
print("saved")
