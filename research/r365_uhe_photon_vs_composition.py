"""r365 / E360: decide candidate A's UHE-photon test with published Auger/TA composition numbers.

Question: E141 says A (rest-frame grain, eta=-0.67 at 3.15 lP) is excluded if the Einstein-picture photon
fraction above 10 EeV, f_GR = f_p * phi1, exceeds ~3e-4 (band 1.5-6e-4). Pin f_p and phi1 from published data.

INPUTS (typed from sources, see E360):
  Auger photon limit >10 EeV: 1.6 %  (arXiv:2209.05926, SD-1500, 46,900 km2 sr yr, 95% CL)
  E141 threshold T = 3e-4 band 1.5-6e-4 (toy flux boost B=53, factor ~2)
  Auger LIV paper (arXiv:2112.06773): reference scenario (13% H at source) -> no bound even for delta -> -inf,
     i.e. true transparent-universe boost B_max <~ 10-30 (E141 consistency check) -> T_alt = 1.6e-2/B_max = 5e-4..1.6e-3
  f_p(>10^19.5 eV) at Earth: combined fit H = 0.0% (0.2% alt. photodisintegration) [arXiv:2211.02857];
     Xmax data 'compatible with near-zero protons just above 1e19 eV, resurgence at most ~10% above 10^19.3' [2112.06773 sec 6]
  phi1 (photon fraction >10 EeV for a pure-proton population): 1e-4 .. few % (Gelmini+ 0706.2181);
     Auger: most optimistic pure-proton predictions are at the limit (1.6%), mixed ~1 order below.
PRIORS below are my choices (labelled), not data.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from lab import Report
R = Report("r365_uhe_photon_vs_composition")
rng = np.random.default_rng(365)

LIM = 1.6e-2
R.section("1. Required f_GR for exclusion today and after limit improvement X")
for name, T0 in [("E141 toy (B=53)", 3e-4), ("E141 low", 1.5e-4), ("E141 high", 6e-4),
                 ("Auger-calibrated B_max=30", LIM/30), ("Auger-calibrated B_max=10", LIM/10)]:
    R(f"{name:28s} T today {T0:.1e}   X=2: {T0/2:.1e}   X=3: {T0/3:.1e}   X=10: {T0/10:.1e}")

R.section("2. f_GR = f_p * phi1 grid (excluded today if f_GR > 3e-4)")
fps = [0.0, 0.01, 0.03, 0.05, 0.10, 0.20, 0.31]
phis = [1e-4, 1e-3, 3e-3, 1e-2, 3e-2]
R("f_p \\ phi1 " + "".join(f"{p:>9.0e}" for p in phis))
for fp in fps:
    R(f"{fp:9.2f}  " + "".join(f"{('EXCL' if fp*p>3e-4 else 'ok'):>9s}" for p in phis))
R("Max f_p allowed by data (~0.10, Auger 2112.06773 sec 6): excluded only if phi1 > %.1e" % (3e-4/0.10))
R("Combined-fit f_p ~ 0.002 at the top: excluded only if phi1 > %.1e (> limit 1.6e-2: impossible)" % (3e-4/0.002))

R.section("3. Monte Carlo with stated priors (my choice; not data)")
N = 400000
def run(label, fp_draw, phi_lo=1e-3, phi_hi=1e-2, T=3e-4, X=1.0):
    fp = fp_draw(N)
    phi = 10**rng.uniform(np.log10(phi_lo), np.log10(phi_hi), N)  # log-uniform
    Tj = T*np.exp(rng.normal(0, np.log(2), N))                   # factor-2 toy uncertainty on the threshold
    p = np.mean(fp*phi > Tj/X)
    R(f"{label:55s} X={X:>4}: P(A excluded) = {p:.3f}")
    return p
# prior 1: Auger combined fit (f_p ~ 0-1%, log-uniform 1e-3..1e-2)
pr1 = lambda n: 10**rng.uniform(-3, -2, n)
# prior 2: Xmax-compatible ceiling (uniform 0..0.10)
pr2 = lambda n: rng.uniform(0, 0.10, n)
# prior 3: alternative scenario with protons (0.10..0.31 uniform)
pr3 = lambda n: rng.uniform(0.10, 0.31, n)
for X in (1, 3, 10):
    run("f_p 0.1-1% (combined fit), phi1 1e-3..1e-2", pr1, X=X)
for X in (1, 3, 10):
    run("f_p 0-10% (Xmax ceiling), phi1 1e-3..1e-2", pr2, X=X)
for X in (1, 3, 10):
    run("f_p 10-31% (Auger alternative), phi1 1e-3..1e-2", pr3, X=X)
R("")
R("With Auger-calibrated threshold (looser, T=5e-4..1.6e-3): ")
for X in (1, 3):
    run("f_p 0-10%, phi1 1e-3..1e-2, T=1e-3", pr2, T=1e-3, X=X)
R.save()
