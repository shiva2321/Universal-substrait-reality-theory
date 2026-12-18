"""
r240 (E235): How far do the data say that "now" can be relabelled, and what does each
relational picture of time cost or buy for versions A and B?

Not a new simulation: a scoreboard.  It pulls the numbers of r235-r239 from their result
files and sets them beside published bounds on any absolute (preferred) time structure.

Published bounds used (dimensionless; every one is a number somebody measured):
  GW speed vs light, GW170817 + GRB 170817A:   -3e-15 .. +7e-16        (Abbott et al., ApJ 848, L13 (2017))
  Light-speed species mismatch, UHE cosmic rays: 1e-23                  (Coleman & Glashow 1999; used in E80/E160)
  Cavity/clock anisotropy, frequency:           (9.2 +- 10.7)e-19       (Nagel et al., Nat. Commun. 6, 8174 (2015); E160)
  Time dilation, Ives-Stilwell parameter:        2.0e-8                  (Botermann et al., PRL 113, 120405 (2014), Li+ at 0.338 c)
  Gravitational redshift (LPI), Galileo 5/6:    (0.19 +- 2.48)e-5       (Delva et al., PRL 121, 231101 (2018); E23)
  Clock stability, 1 s:                          4.8e-17                 (Oelker et al., Nat. Photon. 13, 714 (2019))
  Clock stability, 1 h:                          5.8e-19                 (Oelker et al., arXiv:1902.02741)
  Temperature-redshift law T = T0 (1+z)^(1-beta): beta = 0.016 +- 0.012  (Luzzi et al., ApJ 814, 12 (2015), SZ clusters + others)
  Sr coherence time 3.4 s at 429 THz:            (Norcia et al., Science 366, 93 (2019))
Run: python3 r240_time_scorecard.py   (seconds; run r235-r239 first)
"""
import os
import re
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report, save_fig, style, S1, S2, S3, MUTED, INK_2  # noqa: E402

rep = Report("r240_time_scorecard")
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")


def grab(name, pattern, group=1, cast=float):
    path = os.path.join(RES, name)
    if not os.path.exists(path):
        return None
    txt = open(path, encoding="utf-8").read()
    m = re.search(pattern, txt)
    return cast(m.group(group)) if m else None


def main():
    rep.section("1. How well do data say the 'now' is relabelable?  (bounds on any absolute-time structure)")
    bounds = [
        # (label, value, kind)
        ("light speed differs by species (UHE cosmic rays)", 1e-23, "limit"),
        ("cavity / clock anisotropy (frequency)", 1.0e-18, "limit"),
        ("gravitational-wave speed vs light (GW170817)", 3e-15, "limit"),
        ("time dilation, Ives-Stilwell (Li+ at 0.34 c)", 2.0e-8, "limit"),
        ("gravitational redshift, Galileo 5/6", 2.5e-5, "limit"),
        ("temperature redshift T0(1+z)^(1-beta): |beta| (2 sigma)", 0.04, "limit"),
    ]
    for lab, v, _ in bounds:
        rep(f"  {lab:55s} < {v:.1e}")
    rep("")
    rep("These are bounds on departures from 'time is only a relabelable measure of change':")
    rep("an absolute 'now' that couples to any of these must hide below these numbers.")

    rep.section("2. The relational pictures, as computed in this thread")
    rate_out = grab("r236_ephemeris_time_from_shape.txt", r"outer planets \(Jupiter-Neptune\):\n  E_fit / E_true - 1 = [^\n]+\n  rate of recovered time minus rate of ephemeris time = ([-+0-9.eE]+)")
    rate_all = grab("r236_ephemeris_time_from_shape.txt", r"all eight planets:\n  E_fit / E_true - 1 = [^\n]+\n  rate of recovered time minus rate of ephemeris time = ([-+0-9.eE]+)")
    ut1 = grab("r236_ephemeris_time_from_shape.txt", r"mean rate of UT1 relative to atomic time over [0-9.]+ yr: ([0-9.eE+-]+)")
    toy = grab("r236_ephemeris_time_from_shape.txt", r"max \|t_rec - t_true\| = [0-9.eE+-]+ +\(= ([0-9.eE+-]+) of the span")
    pw_ideal = grab("r235_relational_time_real_clocks.txt", r"clock runs forward \(sign \+1\): max infidelity over \d+ clock readings = ([0-9.eE+-]+)")
    sig_max = grab("r235_relational_time_real_clocks.txt", r"sigma_t < ([0-9.eE+-]+) s")
    sig_nd = grab("r235_relational_time_real_clocks.txt", r"t_P\^\(2/3\) T\^\(1/3\) = ([0-9.eE+-]+) s")
    tol_cov = grab("r238_thermal_time_tolman.txt", r"covariant: local beta_loc / beta0 scales as N\^s with s = ([+-][0-9.]+)")
    tol_r08 = grab("r238_thermal_time_tolman.txt", r"r08      : local beta_loc / beta0 scales as N\^s with s = ([+-][0-9.]+)")
    cnt4 = grab("r239_counting_clock_noise.txt", r"d = 4: measured relative-noise exponent [0-9.]+; extrapolated relative noise of a 1 s count at Planck density = ([0-9.eE+-]+)")
    cnt4g = grab("r239_counting_clock_noise.txt", r"d = 4: measured relative-noise exponent ([0-9.]+);")
    rows = [
        ("Page-Wootters (E23, r235)", "frozen total state; clock + system recovers Schroedinger evolution (infidelity %s)" % (f"{pw_ideal:.0e}" if pw_ideal else "n/a"),
         "extra clock dephasing: bound sigma_t < %s s; Planck-scale models sit 6-13 orders below" % (f"{sig_max:.1e}" if sig_max else "n/a")),
        ("Barbour / Jacobi (r236)", "time read from shape alone: toy to %s of the span" % (f"{toy:.0e}" if toy else "n/a"),
         "real planets: rate error %s (outer) / %s (all eight); Earth rotation vs atomic %s" % (
             f"{abs(rate_out):.1e}" if rate_out else "n/a", f"{abs(rate_all):.1e}" if rate_all else "n/a", f"{ut1:.1e}" if ut1 else "n/a")),
        ("Wheeler-DeWitt (r237)", "no time in Psi; matter clock gives unitary evolution through a turn; size does not",
         "quantum delay 1/(3 p^2): ~1e-241 for our universe's size"),
        ("Thermal time (r238)", "heat reads the clock rate: T_loc proportional to N^-s, s = %s (covariant), %s (r08)" % (tol_cov, tol_r08),
         "same covariance clocks need; data: T(z) law beta = 0.016 +- 0.012"),
        ("Causal-set counting (E25, r239)", "time = longest chain; twin paradox from counting (E25)",
         "1 s count noise ~ %s (extrapolated 170 orders, exponent %s); clock bound 4.8e-17" % (f"{cnt4:.0e}" if cnt4 else "n/a", cnt4g)),
    ]
    for name, what, test in rows:
        rep(f"* {name}")
        rep(f"    computed: {what}")
        rep(f"    against data: {test}")

    rep.section("3. What it means for A and B (reasoned from the computed pieces)")
    rep("A (spatial substrate with a rest frame): its substrate time is an extra, unmeasured label.  The data above force any")
    rep("coupling to it below 1e-15 (GW speed) and 1e-23 (UHE species speeds).  In relational terms an unobservable label is not")
    rep("a physical time; a consistent A has to be a 'preferred foliation' built from matter (CMB or volume time), which is a")
    rep("relational time too.  Relational time therefore does not rule A out, but it removes the argument FOR an absolute time and")
    rep("sharpens the existing cost: the foliation must decouple from the laws to 1e-23.")
    rep(f"B (causal set): time is counting; no label exists to hide.  If the 4D noise exponent measured here ({cnt4g}) held for 170 more")
    rep(f"orders, a counted second would be stable to ~{cnt4:.0e} (a guess); the clock bound is reached only if the exponent were below 0.095.")
    rep("So counting is not blurred by discreteness at any measurable level; the order (before/after) is primitive, the number of ticks derived.")
    rep("Neither relational formalism predicts a number that ordinary time does not.  They differ from ordinary time only through a")
    rep("noisy clock (r235), which is 6-13 orders below the best bound; so relational time cannot be told from ordinary time by")
    rep("any current measurement, and cannot decide between A and B; the deciding tests stay those of E141, E182, E181.")
    figure(bounds, dict(rate_out=rate_out, rate_all=rate_all, ut1=ut1))
    rep.save()


def figure(bounds, d):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(13.5, 4.6))
    a = ax[0]
    labs = [b[0] for b in bounds][::-1]
    vals = [b[1] for b in bounds][::-1]
    a.barh(range(len(vals)), [-np.log10(v) for v in vals], color=S1)
    for i, v in enumerate(vals):
        a.text(-np.log10(v) + 0.3, i, f"< {v:.0e}", va="center", fontsize=8.5)
    a.set_yticks(range(len(vals)))
    a.set_yticklabels(labs, fontsize=8.5)
    a.set_xlabel("-log10 of the bound (longer bar = tighter: 'now' is relabelable to this precision)")
    a.set_xlim(0, 28)
    a.set_title("Data bounds on any absolute-time structure")
    a.grid(axis="y", visible=False)
    b = ax[1]
    items = [("Earth rotation (UT1)\nvs atomic time", d["ut1"], S2),
             ("planets' shape clock vs\nephemeris, all eight", abs(d["rate_all"]) if d["rate_all"] else None, S1),
             ("planets' shape clock vs\nephemeris, outer four", abs(d["rate_out"]) if d["rate_out"] else None, S1),
             ("Li+ ions at 0.34 c\n(time dilation)", 2.3e-9, S3)]
    items = [it for it in items if it[1]]
    for i, (lab, v, col) in enumerate(items[::-1]):
        b.plot([np.log10(v)], [i], "o", color=col, markersize=9)
        b.text(np.log10(v) + 0.15, i, f"{v:.1e}", va="center", fontsize=8.5)
    b.set_yticks(range(len(items)))
    b.set_yticklabels([it[0] for it in items[::-1]], fontsize=8.5)
    b.set_xlim(-10, -6.5)
    b.set_xlabel("log10 of fractional rate disagreement between two clocks")
    b.set_title("Clocks compared as rates: the rotating Earth is the odd one out")
    b.grid(axis="y", visible=False)
    plt.tight_layout()
    save_fig(fig, "r240_time_scorecard", "overview")
    plt.close(fig)


if __name__ == "__main__":
    main()
