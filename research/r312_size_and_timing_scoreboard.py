"""
r312 - E306: scoreboard figure for the block E300-E306.  All numbers are copied from the result files named in each panel title (r305, r307, r308, r310/r311,
and E255 for the older rows); nothing is recomputed here.  Output: figures/r312_size_and_timing_scoreboard_overview.png
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
fig, ax = plt.subplots(2, 2, figsize=(14, 9))

# (1) size: xi = Lambda_obs sqrt(V) for definitions of the volume (results/r305)
names = ["cone, real LCDM", "cone, Lambda=0 bg (E255)", "Hubble 4-volume", "Hubble ball x age", "event-horizon ball x age", "de Sitter horizon 4-vol",
         "Euclid S4 of Lambda", "particle-horizon ball x age"]
xi = [0.721, 1.200, 4.205, 4.100, 5.054, 6.140, 15.391, 23.254]
a = ax[0, 0]
a.barh(range(len(xi)), xi, color=["#cc3311", "#ee7733"] + ["#4477aa"] * 6)
a.set_yticks(range(len(xi)))
a.set_yticklabels(names, fontsize=8)
a.axvspan(1 / 25.13, 25.13, color="#ccbb44", alpha=0.25)
a.axvline(1, color="k", lw=0.8)
a.set_xscale("log")
a.set_xlabel("xi = Lambda_obs sqrt(V)   (shaded: natural coefficient range 1/8pi to 8pi)")
a.set_title("1. size (r305): a pure number, 0.7 to 23 by definition")

# (2) fixed shares of causal rules at BBN and CMB (results/r307)
rules = ["1/sqrt(V)", "delayed t/2", "mean [t/2,t]", "particle horizon"]
bbn = [0.964, 0.967, 0.965, 0.967]
cmb = [0.964, 0.970, 0.967, 0.994]
x = np.arange(4)
a = ax[0, 1]
a.bar(x - 0.2, bbn, 0.4, label="BBN (deuterium epoch)", color="#cc3311")
a.bar(x + 0.2, cmb, 0.4, label="CMB epoch", color="#4477aa")
a.axhline(0.05, color="g", ls="--", label="BBN limit 0.05")
a.axhline(0.0087, color="g", ls=":", label="CMB limit 0.0087")
a.set_yscale("log")
a.set_ylim(3e-3, 2)
a.set_xticks(x)
a.set_xticklabels(rules, fontsize=9)
a.set_ylabel("dark-energy share when 0.685 today")
a.legend(fontsize=8)
a.set_title("2. causal rules (r307): share 0.96-0.99 early")

# (3) data fits (results/r308)
fits = [("LCDM", 0), ("CPL (ceiling)", -13.5), ("HDE-future", 62.4), ("Ricci", 1465), ("HDE-past", 8371), ("tracker 1/sqrt(V)", 7732), ("const + tracker (alpha<=0.002)", 4.2)]
a = ax[1, 0]
vals = [min(v, 100) for _, v in fits]
a.barh(range(len(fits)), vals, color=["k", "#999933", "#228833", "#aa3377", "#66ccee", "#cc3311", "#ee7733"])
a.set_yticks(range(len(fits)))
a.set_yticklabels([f[0] for f in fits], fontsize=8)
for i, (_, v) in enumerate(fits):
    a.text(max(min(v, 100), 0) + 1.5, i, f"{v:+.1f}", va="center", fontsize=8)
a.axvline(0, color="k", lw=0.8)
a.set_xlim(-20, 130)
a.set_xlabel("chi2 - chi2(LCDM): SN + DESI DR2 + Planck (omega_m, theta*)   (bars clipped at 100)")
a.set_title("3. rules fitted (r308): none beats a constant")

# (4) per-history pass rates of noise models against the SN + DESI shape test (E252, E253, E255, r310/r311)
rows = [("simple cone, alpha=0.2 (E252)", 3e-8, True), ("ZAS Model 2, best (E251)", 7e-8, False), ("noise off early: a^2 / matter / step (E253)", 7e-8, True),
        ("foliation count, V_c finite (E305)", 1.3e-7, False), ("constant + noise, alpha=0.008 (E253)", 0.49, False)]
a = ax[1, 1]
for i, (n, v, ub) in enumerate(rows):
    a.barh(i, v, color="#cc3311" if v < 1e-3 else "#228833")
    a.text(v * 1.5, i, ("< " if ub else "") + f"{v:.0e}", va="center", fontsize=8)
a.set_yticks(range(len(rows)))
a.set_yticklabels([r[0] for r in rows], fontsize=8)
a.set_xscale("log")
a.set_xlim(1e-9, 5)
a.set_xlabel("P(fits like LCDM, dchi2 < 4) per random history")
a.set_title("4. noise models: ~1e-7 at best (E252, E253, E305)")

plt.tight_layout()
plt.savefig(os.path.join(HERE, "figures", "r312_size_and_timing_scoreboard_overview.png"), dpi=130)
print("saved")
