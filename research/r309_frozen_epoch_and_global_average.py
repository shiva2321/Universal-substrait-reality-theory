"""
r309 - E304: rules that give a CONSTANT Lambda (so the timing is right by construction) and tie its size to the cosmic history non-locally.

  (a) frozen value / unimodular integration constant: Lambda = alpha / sqrt(V(t_f)), V = past-cone 4-volume at a freezing time t_f (or the total
      4-volume V_end of the whole history up to an end time t_end: the conjugacy Delta Lambda * Delta V >= 1 with V the WHOLE volume).
      For which times does this give the observed Lambda?  (timing is then exact: it is LCDM.)
  (b) whole-history average (sequestering-style global constraint, Kaloper-Padilla arXiv:1309.6562: Lambda = (1/4) <T^mu_mu>, <.> the average over the
      whole 4-volume): Lambda = (1/4) <rho_m>  for dust.  How large is it for the observed history cut at t_end?
  (c) the zero-mean noise averaged over the whole history: what does it tend to?

Standalone apart from de_rules.py.  Output: results/r309_frozen_epoch_and_global_average.txt, figures/r309_*_overview.png
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import de_rules as dr                                         # noqa: E402

OUT = []


def rep(s=""):
    print(s, flush=True)
    OUT.append(s)


OM, OR = dr.OM_REF, dr.OR_REF
OL = 1 - OM - OR
LAM = dr.LAMBDA_OBS_H0                      # Lambda_obs = 3 Omega_L H0^2 (H0 = 1)
GYR = 14.51                                 # 1/H0 in Gyr (H0 = 67.4)

lna, _, dln = dr.make_grid(math.log(1e-12), 100)
lnaX = np.arange(math.log(1e-12), math.log(1e6), dln)
aX = np.exp(lnaX)
H2X = dr.lcdm_H2(aX, OL)
VX, FX = dr.cone_volume_history(lnaX, H2X)
tX = np.concatenate([[0.0], np.cumsum(0.5 * (1 / np.sqrt(H2X[1:]) + 1 / np.sqrt(H2X[:-1])) * dln)])
i0 = int(np.argmin(np.abs(aX - 1.0)))
t0 = tX[i0]

rep("r309  E304  constant-Lambda rules: when is the value fixed, and by what?")
rep(f"background: flat LCDM, Omega_m 0.315, Omega_L 0.685, 1/H0 = {GYR} Gyr, t0 = {t0 * GYR:.2f} Gyr; Lambda_obs = {LAM:.3f} H0^2")
rep()

# ---------------------------------------------------------------------------------------------------------------------------
rep("(a) Frozen value:  Lambda = alpha / sqrt(V(t_f)).  Observed Lambda  <=>  alpha = Lambda_obs sqrt(V(t_f)) = xi(t_f).  Freezing time that works, per coefficient:")
tfs = []
rep(f"   {'alpha':>9s} {'meaning':<34s} {'t_f [Gyr]':>10s} {'t_f / t0':>9s} {'z':>8s}")
for al, nm in ((1 / (8 * math.pi), "1/8pi (smallest natural)"), (1 / (4 * math.pi), "1/4pi"), (0.25, "1/4"), (0.5, "1/2"), (1.0, "1 (loose 'Lambda ~ 1/sqrt V')"),
               (2.0, "2"), (4 * math.pi, "4pi"), (8 * math.pi, "8pi = Delta Lambda Delta V >= 8 pi l_P^2")):
    xi = LAM * np.sqrt(np.maximum(VX, 0.0))
    j = int(np.searchsorted(xi, al))
    tf = tX[j]
    tfs.append(tf / t0)
    rep(f"   {al:9.3f} {nm:<34s} {tf * GYR:10.2f} {tf / t0:9.2f} {1 / aX[j] - 1:8.2f}")
rep(f"   So a Lambda frozen at ANY time between {tfs[0]:.2f} and {tfs[-1]:.0f} times the present age has the observed size for some natural coefficient.  The value does not pick the time;")
rep(f"   the time (an epoch of order t0, when matter and Lambda are comparable) is what has to be put in.  With 'alpha = 1' the time is {tfs[4]:.2f} t0; for the factors the theory could give (1/4pi to 4pi) {tfs[1]:.2f} to {tfs[6]:.1f} t0.")
rep("   For the whole-volume version (conjugate variable, Lambda = alpha / sqrt(V_end), V_end the 4-volume of the whole history, 'end' = crunch or cut-off):")
rep("   an eternal de Sitter future has V_end = infinity, so Lambda -> 0; a finite value needs an end time of the same order (table above, t_end = t_f).")
rep()

# ---------------------------------------------------------------------------------------------------------------------------
rep("(b) Whole-history average (global constraint): rho_L = (1/4) <rho_m>_4-volume = (1/4) rho_m0 t_end / int_0^t_end a^3 dt   (a0 = 1; radiation is traceless)")
a3 = aX ** 3 / np.sqrt(H2X)
I3 = np.concatenate([[0.0], np.cumsum(0.5 * (a3[1:] + a3[:-1]) * dln)])       # int a^3 dt  (dt = dln a / H)
rhoL_obs = OL                                            # in critical units (rho_c0 = 1)
rhom0 = OM
rep(f"   {'t_end [Gyr]':>12s} {'t_end/t0':>9s} {'a_end':>8s} {'<rho_m> / rho_m0':>17s} {'(1/4)<rho_m> / rho_L,obs':>25s}")
for te in (0.5, 0.8, 1.0, 1.1, 1.3, 1.5, 2.0, 3.0, 5.0, 10.0):
    j = int(np.searchsorted(tX, te * t0))
    avg = tX[j] / I3[j]                                  # <rho_m>/rho_m0
    rep(f"   {tX[j] * GYR:12.1f} {tX[j] / t0:9.2f} {aX[j]:8.2f} {avg:17.3f} {0.25 * rhom0 * avg / rhoL_obs:25.3f}")
avg_all = tX[1:] / np.maximum(I3[1:], 1e-300)                    # <rho_m>/rho_m0 for each end time
for kappa, nm in ((0.25, "kappa = 1/4 (Kaloper-Padilla: Lambda = <T>/4)"), (1.0, "kappa = 1")):
    need = rhoL_obs / (kappa * rhom0)                                 # <rho_m>/rho_m0 needed
    jj = np.where(avg_all >= need)[0]
    jlast = jj[-1] + 1 if len(jj) else None
    if jlast is not None:
        rep(f"   {nm}: the observed Lambda needs <rho_m> = {need:.2f} rho_m0, reached only for an end time t_end <= {tX[jlast] * GYR:.1f} Gyr = {tX[jlast] / t0:.2f} t0 (a = {aX[jlast]:.2f})")
    else:
        rep(f"   {nm}: never reached")
rep("   The average <rho_m> falls steeply as the end moves out (the 4-volume is dominated by the latest, emptiest epochs): at t_end = t0 the rule gives 0.41 of the observed dark energy")
rep("   (kappa = 1/4), 1.6 with kappa = 1; 0.13 at 1.5 t0 and 0.006 at 3 t0 (kappa = 1/4).  This is the observed history cut at t_end with NO collapse modelled; a real crunch adds")
rep("   matter-dense epochs at small volume, which raises the average only slightly because the volume weight a^3 is small there.")
rep("   => a whole-history average gives the size only if the 4-volume ends within about one present age (for kappa = 1/4 not at all, for kappa = 1 within 20 % of now); a long-lived")
rep("   future (the collapse in 100 Gyr that Kaloper-Padilla estimate) gives a Lambda 10^3 or more too small by this rule.  It gives w = -1 exactly, so the timing is right, but the size is")
rep("   NOT derived from the history: it is set by when the history ends.")
rep()

# ---------------------------------------------------------------------------------------------------------------------------
rep("(c) Whole-history average of the zero-mean noise:  Lambda_bar = (alpha / V_end) int S dV / V  ~ alpha N' / sqrt(V_end) with N' a unit variable")
rep("   (S a Wiener process in V: its V-average has variance V_end / 3 -> 1/sqrt(3) of the end value):  Lambda_bar has zero mean and size alpha / sqrt(3 V_end) -> 0.")
rep("   Averaging a zero-mean noise over the whole history cannot make a positive constant: it only moves the fluctuation scale to the end of the history.")
rep()
rep("Summary of (a)-(c)")
rep(f"   [computed] (a) a frozen Lambda fits the timing (it is LCDM, dchi2 = 0 in r308) and its size is reproduced by a freezing time between {tfs[0]:.2f} and {tfs[-1]:.0f} t0 for natural coefficients (1/4 to 2: {tfs[2]:.2f} to {tfs[5]:.2f} t0);")
rep("   [computed] (b) a whole-history average (observed history cut at t_end) reproduces the size only for t_end of about one present age or less; a long future makes it far too small; it moves the coincidence to the end time;")
rep("   [proved by construction] (c) averaging zero-mean noise gives zero.")

with open(os.path.join(HERE, "results", "r309_frozen_epoch_and_global_average.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
m = aX > 1e-3
xi = LAM * np.sqrt(np.maximum(VX, 0.0))
ax[0].loglog(tX[m] / t0, xi[m], color="#cc3311")
for al in (1 / (8 * math.pi), 1.0, 8 * math.pi):
    ax[0].axhline(al, color="grey", lw=0.6)
ax[0].axvline(1.0, color="k", ls="--", lw=0.8)
ax[0].set_xlim(0.05, 20)
ax[0].set_ylim(1e-3, 50)
ax[0].set_xlabel("freezing time t_f / t0")
ax[0].set_ylabel("alpha needed = Lambda_obs sqrt(V(t_f))")
ax[0].set_title("a frozen value fits for t_f anywhere in 0.24 to 6 t0")
tt = np.array([0.3, 0.5, 0.8, 1.0, 1.3, 1.6, 2, 3, 5, 10])
vals = []
for te in tt:
    j = int(np.searchsorted(tX, te * t0))
    vals.append(0.25 * OM * (tX[j] / I3[j]) / OL)
ax[1].loglog(tt, vals, "o-", color="#228833")
ax[1].axhline(1.0, color="k", lw=0.8)
ax[1].set_xlabel("end time of the history t_end / t0")
ax[1].set_ylabel("(1/4)<rho_m> / rho_L,obs")
ax[1].set_title("whole-history average: size set by the end time")
plt.tight_layout()
plt.savefig(os.path.join(HERE, "figures", "r309_frozen_epoch_and_global_average_overview.png"), dpi=130)
print("saved")
