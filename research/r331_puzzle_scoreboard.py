"""
r331 / E326 -- Scoreboard of the six puzzles: how much of each can the medium's levers close, and how much do they make worse?

No new physics here: the numbers are copied from r325-r330 (each line names its source) and put on one scale,
"best help" and "worst harm" as a percentage of the size of the puzzle, using the bounds the theory itself already carries
(E60 aether bound, E210 radiation bound, E253-E255 ripple).  Positive = closes part of the gap.

Run: python3 research/r331_puzzle_scoreboard.py   (instant; numpy, matplotlib)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r331_puzzle_scoreboard"
R = Report(NAME)

# name, gap (with unit), best help (same unit; positive closes the gap), best-help lever, worst harm (negative), harm lever, source
ROWS = [
    ("Hubble tension", "6.3 km/s/Mpc", 6.3, 2.1, "texture-wave radiation at its largest allowed size (r327)", -0.2, "A aether at c2 = 0.0044 (r327; -4.3 at E60's crude 0.093)"),
    ("S8 tension", "2.9 % (lensing mean; DES Y6 alone 5.6 %)", 2.9, 0.0, "no lever lowers S8 (r329: radiation +0.1 %, B zero-mean)", -2.4, "A aether at c2 = 0.0044 (r329; +5.7 % at 0.01)"),
    ("Lithium problem", "66 % (7Li too high by 2.9x)", 66.0, 2.6, "texture-wave gas, Delta N_eff = 0.30 (r328)", -0.5, "A aether at c2 = 0.0044 (r328; -9.8 at E60's crude 0.093, -5.3 at 0.05)"),
    ("Muon g-2", "38e-11 (0.6 sigma; lattice HVP)", 38.0, 2.7, "B collider-edge smearing, C = alpha/pi, sign unknown (r326)", 0.0, "none computed"),
    ("Proton radius", "0.31 meV (2010-18); 0.02 meV today", 0.31, 0.0, "texture exchange 1e-28 meV (r325)", 0.0, "none"),
    ("Neutron lifetime", "9.6 s (1.1 %)", 9.6, 0.0, "bag g_A is 15 % low; gravity channel 1e-36 (r330)", 0.0, "none"),
]

R.section("Scoreboard: best help and worst harm from the medium's levers, as % of the gap")
R(f"  {'puzzle':18s} {'gap':44s} {'best help':>10s} {'worst harm':>11s}")
help_, harm_ = [], []
for name, gap_t, gap, best, blab, worst, wlab in ROWS:
    h = 100 * best / gap
    w = 100 * worst / gap
    help_.append(h)
    harm_.append(w)
    R(f"  {name:18s} {gap_t:44s} {h:9.1f}% {w:10.1f}%")
    R(f"      help: {blab}")
    R(f"      harm: {wlab}")
R("")
R("  Reading: Hubble 1/3 at best (needs the texture waves at their limit, which the data disfavour); lithium 4 %; g-2 at most 7 % and")
R("  only if a calculation not done here comes out at order one; nothing for S8, the proton radius or the neutron lifetime.")
R("  Harm comes only from A's flow sector (c2 > 0), evaluated here at the new growth bound c2 = 0.0044 (E324); at E60's old 0.093 it would be far larger.")
R("  Not examined: W mass, Cabibbo-angle anomaly, cosmic birefringence, JWST early galaxies, rotation curves.")
R.save()

import matplotlib.pyplot as plt  # noqa: E402
style(plt)
fig, ax = plt.subplots(figsize=(8.2, 4.4))
y = np.arange(len(ROWS))[::-1]
names = [r[0] for r in ROWS]
ax.barh(y, help_, color=S3, height=0.55, label="best help from a medium lever")
ax.barh(y, harm_, color=S2, height=0.55, label="worst harm within the theory's bounds")
for yi, h, w in zip(y, help_, harm_):
    ax.text(max(h, 0) + 1.2, yi, f"{h:.0f} %" if h >= 1 else ("<1 %" if h > 0 else "0"), va="center", fontsize=9, color=INK_2)
    if w < 0:
        ax.text(w - 1.2, yi, f"{w:.0f} %", va="center", ha="right", fontsize=9, color=INK_2)
ax.axvline(0, color=MUTED)
ax.set_yticks(y)
ax.set_yticklabels(names)
ax.set_xlim(-110, 45)
ax.set_xlabel("percent of the gap closed (+) or opened (-)")
ax.set_title("E326: the medium closes at most a third of one puzzle and widens S8")
ax.legend(loc="lower left", fontsize=8)
save_fig(fig, NAME, "overview")
