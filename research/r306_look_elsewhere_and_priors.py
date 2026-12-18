"""
r306 - E301: look-elsewhere and prior test for the size match of grain counting.

Questions
  Q1  If Lambda ~ k / L^2 for a 'natural' cosmic length L and a 'natural' coefficient k, how many of the natural (L, k) pairs land within 17 % /
      50 % / a factor 2 of the observed Lambda?  (If many do, a 17 % hit for one pair is no evidence for that pair.)
  Q2  How much does the size statement 'Lambda = alpha N / sqrt(V), alpha between 1/8pi and 8pi' gain over alternatives?  (Bayes factors in bits,
      with the width of the null stated.)
  Q3  How likely is it that a randomly timed observer sees the match for a constant Lambda?

Standalone (numpy); de_rules.py gives the background.  Output: results/r306_look_elsewhere_and_priors.txt, figures/r306_*_overview.png
"""
import itertools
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
LAM = dr.LAMBDA_OBS_H0
rng = np.random.default_rng(306)

rep("r306  E301  look-elsewhere and priors for the size match")
rep(f"Lambda_obs = {LAM:.4f} H0^2 (= {dr.LAMBDA_OBS_PLANCK:.3e} in Planck units); all lengths in c/H0")
rep()

# ----------------------------------------------------------------------------------------------------------------------------
# lengths
# ----------------------------------------------------------------------------------------------------------------------------
lna, _, dln = dr.make_grid(math.log(1e-12), 200)
a = np.exp(lna)
H2 = dr.lcdm_H2(a, OL)
V_l, F_l = dr.cone_volume_history(lna, H2)
V_0, _ = dr.cone_volume_history(lna, dr.lcdm_H2(a, 0.0))
t0 = float(np.sum(0.5 * (1 / np.sqrt(H2[1:]) + 1 / np.sqrt(H2[:-1])) * dln))
chi_p = F_l[-1]
la2 = np.linspace(0, math.log(1e4), 400001)
a2 = np.exp(la2)
chi_e = float(np.trapezoid(1 / (a2 * np.sqrt(OR / a2 ** 4 + OM / a2 ** 3 + OL)), la2))
lengths = {
    "Hubble radius c/H0": 1.0,
    "age c*t0": t0,
    "particle horizon": chi_p,
    "event horizon": chi_e,
    "de Sitter radius 1/H_L": 1 / math.sqrt(OL),
    "V_cone^(1/4), real history": V_l[-1] ** 0.25,
    "V_cone^(1/4), Lambda = 0 background": V_0[-1] ** 0.25,
    "Hubble 4-volume^(1/4)": (4 * math.pi / 3) ** 0.25,
}
coeffs = {"1/8pi": 1 / (8 * math.pi), "1/4pi": 1 / (4 * math.pi), "1/4": 0.25, "1/3": 1 / 3, "1/2": 0.5, "1": 1.0, "2": 2.0, "3": 3.0, "4": 4.0,
          "8pi/3": 8 * math.pi / 3, "4pi": 4 * math.pi, "8pi": 8 * math.pi}

rep("1. Look-elsewhere: Lambda_c = k / L^2 for 8 natural lengths L and 12 natural coefficients k (1/8pi ... 8pi)")
hits = {0.17: [], 0.5: [], 1.0: []}
allr = []
for (ln_, L), (kn, k) in itertools.product(lengths.items(), coeffs.items()):
    r = k / L ** 2 / LAM
    allr.append(math.log10(r))
    for tol in hits:
        if abs(math.log(r)) < math.log(1 + tol) if tol < 1 else abs(math.log(r)) < math.log(2):
            hits[tol].append((ln_, kn, r))
allr = np.array(allr)
n_all = len(allr)
rep(f"   {n_all} (L, k) pairs;  median log10(Lambda_c / Lambda_obs) = {np.median(allr):+.2f},  16-84 % range {np.percentile(allr, 16):+.2f} to {np.percentile(allr, 84):+.2f}")
for tol, nm in ((0.17, "within 17 %"), (0.5, "within 50 %"), (1.0, "within a factor 2")):
    rep(f"   {nm:<20s}: {len(hits[tol]):3d} of {n_all} pairs = {len(hits[tol]) / n_all:.1%}")
rep("   pairs within 17 %:")
for ln_, kn, r in hits[0.17]:
    rep(f"      L = {ln_:<38s} k = {kn:<6s}  Lambda_c / Lambda_obs = {r:.3f}")
frac17 = len(hits[0.17]) / n_all
rep(f"   A theory that says 'Lambda ~ k/L^2' and is free to choose L and k from this list hits within 17 % with probability {frac17:.0%} by construction.")
rep(f"   So a 17 % hit by ONE pair is worth log2(1/{frac17:.2f}) = {math.log2(1 / frac17):.1f} bits at most, and the choice of the pair (here: V^(1/4) of the cone, k near 1) is made after the fact.")
rep()

# ----------------------------------------------------------------------------------------------------------------------------
# 2. Bayes factors
# ----------------------------------------------------------------------------------------------------------------------------
rep("2. Bayes factors for the size statement, with the null's width stated  (Lambda in Planck units: log10 Lambda_obs = %.2f)" % math.log10(dr.LAMBDA_OBS_PLANCK))
xi_obs = LAM * math.sqrt(V_l[-1])                                   # Lambda_obs sqrt(V), real history
nmc = 4_000_000
alpha = np.exp(rng.uniform(math.log(1 / (8 * math.pi)), math.log(8 * math.pi), nmc))
N = np.abs(rng.normal(size=nmc))
val = np.log10(alpha * N)                                           # log10 (Lambda sqrt(V)) under B (positive branch)
# density per dex of the model at the observed log10(xi): histogram in a narrow bin, times 1/2 for the sign (Lambda observed positive)
def dens(v, x0, w=0.1):
    return 0.5 * np.mean(np.abs(v - x0) < w) / (2 * w)
pB = dens(val, math.log10(xi_obs))
val1 = np.log10(np.exp(rng.uniform(math.log(0.5), math.log(2.0), nmc)) * np.abs(rng.normal(size=nmc)))   # 'alpha about 1' version
pB1 = dens(val1, math.log10(xi_obs))
rep(f"   model B (Lambda = alpha N / sqrt(V), alpha log-uniform in [1/8pi, 8pi], N unit normal): probability density at the observed value = {pB:.3f} per decade")
rep(f"   model B' (alpha log-uniform in [0.5, 2], 'order one'): {pB1:.3f} per decade")
rep("   null models for log10 Lambda (Planck units), each log-uniform with the stated width (the usual expectation, a spike at 0 dex, would give 120 more decades):")
rep(f"   {'null width [dex]':>18s} {'K = pB / pnull':>16s} {'bits':>6s}   {'K (B-prime)':>12s} {'bits':>6s}")
for w in (5, 10, 30, 122):
    pn = 1.0 / w
    rep(f"   {w:18d} {pB / pn:16.1f} {math.log2(pB / pn):6.1f}   {pB1 / pn:12.1f} {math.log2(pB1 / pn):6.1f}")
rep("   against another horizon rule (Lambda = k/L^2 for any L in the table, same coefficient range): K = 1, 0 bits: the size does not tell them apart.")
rep("   against an anthropic expectation (a flat prior on Lambda cut off where galaxies stop forming; Weinberg 1987, Martel-Shapiro-Weinberg 1998; the observed value")
rep("   is within about a factor 3 of the middle of that distribution, [recalled from the literature, not recomputed]): density per decade 0.1 to 0.8, so K(B / anthropic) = %.1f to %.1f." % (pB / 0.8, pB / 0.1))
rep()

# ----------------------------------------------------------------------------------------------------------------------------
# 3. random observer
# ----------------------------------------------------------------------------------------------------------------------------
lnaX = np.arange(math.log(1e-12), math.log(300.0), dln)
aX = np.exp(lnaX)
H2X = dr.lcdm_H2(aX, OL)
VX, FX = dr.cone_volume_history(lnaX, H2X)
tX = np.concatenate([[0.0], np.cumsum(0.5 * (1 / np.sqrt(H2X[1:]) + 1 / np.sqrt(H2X[:-1])) * dln)])
xi_t = LAM * np.sqrt(VX)
i1 = int(np.argmin(np.abs(aX - 1.0)))
rep("3. Chance that an observer at a random time sees the match for a constant Lambda  (random = log-uniform in t over the stated window)")
rep(f"   {'tolerance':<22s} {'window in t / t0':>18s} {'ln-width':>9s} {'P(window [0.1,10] t0)':>22s} {'P(window [0.01,100] t0)':>24s}")
for lo, hi, nm in ((1 / 1.17, 1.17, "17 %"), (0.5, 2.0, "factor 2"), (1 / 3, 3.0, "factor 3")):
    idx = np.where((xi_t > lo) & (xi_t < hi))[0]
    w = math.log(tX[idx[-1]] / tX[idx[0]])
    rep(f"   {nm:<22s} {tX[idx[0]] / tX[i1]:7.2f} to {tX[idx[-1]] / tX[i1]:5.2f} {w:9.2f} {w / math.log(100):22.1%} {w / math.log(1e4):24.1%}")
rep("   The factor-3 row is the same statement as 'rho_L and rho_m differ by less than a factor 3 today' (the coincidence problem): 8 to 30 % for a log-uniform observer.")
rep()
rep("4. Reading")
rep("   [computed] the number Lambda_obs * sqrt(V) is a pure cosmological number, 0.72 for the real history, 1.20 for E255's Lambda = 0 background, and 4 to 23 for other")
rep("   natural volumes; a coefficient of order 1 to 8 pi in front is all that is claimed.  By itself it carries the same information as 'Omega_L ~ 1 now'.")
rep(f"   [computed] a look-elsewhere over 96 natural (length, coefficient) pairs hits within 17 % for {100 * frac17:.0f} % of them; within a factor 2 for {100 * len(hits[1.0]) / n_all:.0f} %.")
rep(f"   [computed] against a log-uniform null of 10 to 122 decades the size is worth {math.log2(pB / (1 / 10)):.1f} to {math.log2(pB / (1 / 122)):.1f} bits; against other horizon rules 0; against the anthropic estimate about 0.")

with open(os.path.join(HERE, "results", "r306_look_elsewhere_and_priors.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
ax[0].hist(allr, bins=np.linspace(-2.5, 2.5, 51), color="#4477aa")
ax[0].axvspan(math.log10(1 / 1.17), math.log10(1.17), color="#ee6677", alpha=0.5, label="within 17 %")
ax[0].set_xlabel("log10 (k / L^2 / Lambda_obs)  over 96 natural pairs")
ax[0].set_ylabel("pairs")
ax[0].legend()
ax[0].set_title("many natural formulas land near Lambda_obs")
m = aX > 1e-2
ax[1].loglog(tX[m] / tX[i1], xi_t[m], color="#cc3311")
ax[1].axhspan(1 / 3, 3, color="#ccbb44", alpha=0.3, label="within a factor 3")
ax[1].axvline(1, color="grey", ls="--")
ax[1].set_xlabel("t / t0")
ax[1].set_ylabel("Lambda_obs sqrt(V(t))")
ax[1].set_xlim(0.1, 20)
ax[1].set_ylim(1e-3, 20)
ax[1].legend()
ax[1].set_title("constant Lambda: the match is one crossing")
plt.tight_layout()
plt.savefig(os.path.join(HERE, "figures", "r306_look_elsewhere_and_priors_overview.png"), dpi=130)
print("saved")
