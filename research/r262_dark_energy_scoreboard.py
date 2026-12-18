"""
r262 - Scoreboard figure for E255: best joint probability that a history of each Lambda dynamics of version B passes the early limits and the late tests.

Two rows per model: the lenient late rule (Omega_L today 0.65-0.72, within 30 % of constant at z = 0.25-1.5, z<50 limit; E250, E251, E253) and the real
supernova + DESI shape test (Delta chi^2 < 4 against the best flat LCDM; E252, E253).  Arrows mark upper limits (no hit).  The numbers are copied from the result
files named in each tuple (typed by hand; the sources print them to two digits).
Standalone: python3 r262_dark_energy_scoreboard.py
"""
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r262_dark_energy_scoreboard"
# (label, lenient joint, data-test joint, data is an upper limit?, source)
ROWS = [
    ("simple everpresent (alpha 0.18)", 2.5e-10, 1.0e-10, True, "r255, r258"),
    ("+ Das notch", 3.6e-10, 1.0e-9, True, "r257"),
    ("ZAS Model 2 (best)", 1.8e-8, 7.0e-8, False, "r256, r258"),
    ("noise ~ matter fraction", 5.0e-8, 2.5e-8, True, "r257"),
    ("noise on after z = 330", 1.2e-6, 1.0e-7, True, "r257, r260"),
    ("noise on after z = 32", 9.2e-7, 1.0e-7, True, "r257, r260"),
    ("noise ~ collapsed fraction", 3.4e-5, 7.0e-8, True, "r257, r260"),
    ("noise ~ a^2", 1.2e-4, 7.0e-8, True, "r257, r260"),
    ("constant + noise (alpha 0.008)", 0.49, 0.49, False, "r261"),
    ("flat LCDM, flat prior", 0.07, 0.07, False, "E250"),
]
rep = Report(NAME)


def main():
    style(plt)
    fig, ax = plt.subplots(1, 1, figsize=(9, 5))
    y = np.arange(len(ROWS))[::-1]
    for yy, (lab, p1, p2, ub, src) in zip(y, ROWS):
        ax.plot([p1], [yy + 0.14], "o", color=S2, label="lenient 30 % rule" if yy == y[0] else None)
        ax.plot([p2], [yy - 0.14], "v" if ub else "o", color=S1, label="real data test (v = upper limit)" if yy == y[0] else None)
        rep(f"  {lab:34s} lenient {p1:8.1e}   data {'<' if ub else ' '}{p2:8.1e}   ({src})")
    ax.set_xscale("log")
    ax.set_yticks(y)
    ax.set_yticklabels([r[0] for r in ROWS])
    ax.set_xlim(1e-11, 1.5)
    ax.set_xlabel("probability that a history passes the early limits and the late tests")
    ax.axvline(0.07, color=MUTED, ls="--", lw=1)
    ax.legend(loc="upper right", fontsize=8)
    ax.set_title("Version B's dark-energy dynamics: only constant + noise passes the data")
    save_fig(fig, NAME, "overview")
    plt.close(fig)
    rep.save()


if __name__ == "__main__":
    main()
