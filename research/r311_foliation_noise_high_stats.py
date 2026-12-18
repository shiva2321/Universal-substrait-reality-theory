"""
r311 - E305b: high-statistics rerun of r310 part (C). Original docstring: does a preferred foliation (version A, Bohmian foliation fixed by the wave function, Duerr-Goldstein-Norsen-Struyve-Zanghi arXiv:1307.1714)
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


rep("r311  E305b  foliation count with zero-mean noise, high statistics around the best coupling")
bg_lna, _, bg_dln = dr.make_grid(math.log(1e-12), 108)
bg_a = np.exp(bg_lna)
bg_H2 = OR / bg_a ** 4 + OM / bg_a ** 3
bg_I = np.concatenate([[0.0], np.cumsum(0.5 * (bg_a[1:] ** 3 / np.sqrt(bg_H2[1:]) + bg_a[:-1] ** 3 / np.sqrt(bg_H2[:-1])) * bg_dln)])
bg_I += bg_a[0] ** 3 * (1 / (2 * math.sqrt(OR) / bg_a[0] ** 2)) / 2.5
sig = lambda aa, beta: beta / (3 * np.interp(math.log(aa), bg_lna, bg_H2) * math.sqrt(np.interp(math.log(aa), bg_lna, bg_I)))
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
a_grid = np.exp(lna_s + np.arange(nsteps + 1) * bg_dln)
ref = ld.lcdm_reference(a_grid)
ref_chi = ref["chi"]
rep(f"late grid a = 0.01 to 1, reference LCDM chi2 = {ref_chi:.1f} (Omega_m {ref['om']:.3f})")
NH = 100000
NB = int(os.environ.get("NB", "300"))
rep(f"{'beta':>6s} {'histories':>11s} {'P(today)':>10s} {'+steady 30%':>12s} {'+z<50':>10s} {'P(dchi2<4)':>11s} {'hits':>5s} {'P(dchi2<9)':>11s} {'min dchi2':>10s} {'sigma_CMB':>10s} {'P(CMB tight)~':>14s}")
import math as _m
for beta in tuple(float(x) for x in os.environ.get("BETAS", "0.3,0.4").split(",")):
    tot = today = steady = ede = ok4 = ok9 = 0
    best_d = 1e9
    t_start = time.time()
    for b in range(NB):
        curve = np.zeros((NH, nsteps + 1), dtype=np.float32)
        summ = np.zeros((NH, 4))
        fol_run(NH, 7000003 * (b + 1) + int(beta * 1000), beta, lna_s, bg_dln, nsteps, I_s, iz, im0, im1, np.ones(NH), curve, summ)
        al = summ[:, 0] > 0
        td = al & (summ[:, 1] > 0.65) & (summ[:, 1] < 0.72)
        with np.errstate(divide="ignore", invalid="ignore"):
            rat = curve[:, iz[:4]] / summ[:, 2:3]
        st = td & np.all(np.abs(rat - 1) < 0.3, axis=1)
        ed = td & (np.abs(summ[:, 3]) < lb.LIMITS["late_early_de"])
        tot += NH
        today += int(td.sum())
        steady += int(st.sum())
        ede += int((st & ed).sum())
        if td.sum() > 0:
            dchi = ld.score_curves(curve[td].astype(np.float64), a_grid, ref_chi)
            ok4 += int((dchi < 4).sum())
            ok9 += int((dchi < 9).sum())
            best_d = min(best_d, float(dchi.min()))
    scmb = sig(9.1e-4, beta)
    ptight = _m.erf(lb.LIMITS["cmb_tight"] / (scmb * _m.sqrt(2)))
    rep(f"{beta:6.2f} {tot:11d} {today / tot:10.2e} {steady / tot:12.2e} {ede / tot:10.2e} {ok4 / tot:11.2e} {ok4:5d} {ok9 / tot:11.2e} {best_d:10.1f} {scmb:10.2e} {ptight:14.3f}   ({time.time() - t_start:.0f} s)")
rep("P(CMB tight)~ = P(|Omega| < 0.0036) for a Gaussian of the profile sigma at a = 9.1e-4 (approximate: the sound-horizon-weighted average of an OU process is smaller than its value at one epoch, so this is a lower bound).")
with open(os.path.join(HERE, "results", "r311_foliation_noise_high_stats.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")
print("saved")
