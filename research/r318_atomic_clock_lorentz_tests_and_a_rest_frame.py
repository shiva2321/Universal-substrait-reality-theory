"""
r318 / E313 -- What the atomic-clock Lorentz tests say about a substrate with a rest frame (candidate A).

Candidate A has a preferred frame (the substrate).  If the electron's limiting speed differs from light's by a fraction delta
in that frame, then in the laboratory, which moves through the CMB frame at v = 370 km/s, the electron's kinetic term becomes
anisotropic: in the standard-model-extension language c_jk ~ delta * beta_j beta_k (space-space) and c_TJ ~ delta * beta_J
(time-space).  The 2019 Yb+ clock comparison (Sanner et al., [checked]) bounds those coefficients at ~1e-20 (space-space) and
~1e-16 (time-space).  This script turns those numbers into a bound on delta, and compares it with the other bounds and with
the "leak" that E160 says a rest-frame substrate cannot avoid.

Assumption stated plainly: the preferred frame is the CMB frame (A's substrate is at rest relative to it).  If it were not
(say a frame moving at 1000 km/s), delta's bound changes by the squared velocity ratio, still far from the needed range.
O(1) numerical factors between delta and c_00 (traceless SME convention) are of order 1 and are not tracked.

Run: python3 research/r318_atomic_clock_lorentz_tests_and_a_rest_frame.py  (instant)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r318_atomic_clock_lorentz_tests_and_a_rest_frame"
R = Report(NAME)
C_KMS = 299792.458

# ---------------------------------------------------------------------------------------------------------------
R.section("A. The laboratory's velocity through the substrate frame (taken as the CMB frame) in Sun-centred coordinates")
# ---------------------------------------------------------------------------------------------------------------
v = 369.82            # km/s, CMB dipole (Planck 2018) [typed]
ra, dec = math.radians(167.942), math.radians(-6.944)   # direction of motion, equatorial J2000 [typed]
beta = v / C_KMS
bx, by, bz = beta * math.cos(dec) * math.cos(ra), beta * math.cos(dec) * math.sin(ra), beta * math.sin(dec)
R(f"  v = {v} km/s toward RA {math.degrees(ra):.1f} deg, Dec {math.degrees(dec):.1f} deg:  beta = {beta:.3e}")
R(f"  Sun-centred components: beta_X = {bx:+.3e}, beta_Y = {by:+.3e}, beta_Z = {bz:+.3e}")
R("  (Earth's orbital 30 km/s adds a yearly modulation of relative size 0.08; ignored here.)")

# SME coefficients as a function of delta (isotropic species-speed difference in the preferred frame), O(1) factors dropped:
# c_jk ~ delta * (beta_j beta_k - ...) ;  c_TJ ~ delta * beta_J
coef = {
    "cXY": bx * by, "cX-Y": (bx * bx - by * by) / 2.0, "cXZ": bx * bz, "cYZ": by * bz,
    "cTX": bx, "cTY": by, "cTZ": bz,
}
# Yb+ clock limits (1 sigma, Table 2 of arXiv:1809.10742 [checked]): value, sigma
yb = {"cX-Y": (0.9e-20, 1.6e-20), "cXY": (-6.9e-21, 8.0e-21), "cXZ": (1.3e-20, 1.3e-20), "cYZ": (1.7e-20, 1.3e-20),
      "cTX": (-4.6e-17, 8.4e-17), "cTY": (4.8e-17, 8.5e-17), "cTZ": (-2.4e-16, 1.6e-16)}
ca = {"cX-Y": (-0.2e-18, 2.3e-18), "cXY": (-0.8e-18, 1.2e-18), "cXZ": (-3.4e-19, 7.9e-19), "cYZ": (-1.7e-19, 7.1e-19)}   # Ca+ 2015 [checked via the Yb+ paper's comparison table]

R("")
R("  Bound on delta from each Yb+ coefficient (1 sigma, |central| + 1 sigma, then divided by the boost factor):")
R(f"  {'coefficient':8s} {'boost factor':>13s} {'Yb+ value +- sigma':>24s} {'delta bound (1 sigma)':>24s} {'Ca+ 2015 bound':>16s}")
best = 1.0
for k in yb:
    fac = abs(coef[k])
    val, sig = yb[k]
    b = (abs(val) + sig) / fac
    bca = ""
    if k in ca:
        bca = f"{(abs(ca[k][0]) + ca[k][1]) / fac:.1e}"
    R(f"  {k:8s} {fac:13.2e} {val:+10.1e} +- {sig:8.1e} {b:24.1e} {bca:>16s}")
    best = min(best, b)
R(f"  Best single bound: |delta| < {best:.1e}  (this is a two-sided bound on the electron-photon speed difference in the preferred frame).")

# ---------------------------------------------------------------------------------------------------------------
R.section("B. Compared with the other bounds and with the leak E160 says A cannot avoid")
# ---------------------------------------------------------------------------------------------------------------
rows = [
    ("A's quantum leak, light vs electrons (E160 floor alpha/(6 pi))", 3.9e-4),
    ("Resonator (Michelson-Morley) test in the CMB frame, [E160: indicative]", 1e-7),
    ("Collider: vacuum Cherenkov at LEP + photon decay at Tevatron [checked, Hohensee 2009]", 1.2e-11),
    ("Atomic clocks (Yb+ 2019) mapped to delta with the CMB-frame boost (this script)", best),
    ("UHE photons / cosmic rays: kappa_tr (E160: 6e-20 from Auger, Klinkhamer & Schreck 2008)", 6e-20),
    ("Needed for protons vs light (E80, Coleman & Glashow)", 1e-23),
]
for lab, vv in rows:
    R(f"  {vv:9.1e}  {lab}")
R("")
R(f"  The leak is {3.9e-4/best:.1e} times the clock bound and {3.9e-4/6e-20:.1e} times the cosmic-ray bound.")
R("  So atomic clocks agree with E160: a rest-frame substrate cannot let the electron differ from light by its natural loop size.")
R("  They do NOT improve on the cosmic-ray limit.  The reason is the boost suppression: clocks see delta only through beta^2 = 1.5e-6")
R("  (space-space) or beta = 1.2e-3 (time-space), and delta ~ 6e-20 would need c_jk ~ 1e-25, far beyond clock reach.")
R("")
R("  What would change this?  A direct, isotropic comparison of the electron's and the photon's speed is not possible with clocks (an")
R("  isotropic shift of all speeds is unobservable); only anisotropy is.  So the cosmic-ray and collider tests remain the decisive ones for A.")

# a quick look: required clock improvement to match the cosmic-ray bound
need = 6e-20 * abs(coef["cX-Y"])
R(f"  To match 6e-20 through the (X-Y) coefficient a clock would have to reach c_(X-Y) ~ {need:.0e}, i.e. {1.6e-20/need:.0e} times better than Yb+ 2019.")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

style(plt)
fig, ax = plt.subplots(figsize=(8.2, 4.4))
cols = [S2, MUTED, S1, S1, S3, S2]
for k, (lab, vv) in enumerate(rows):
    ax.plot([math.log10(vv)], [k], "<" if k not in (0, 5) else "o", color=cols[k], ms=10)
    ax.text(math.log10(vv) + 0.4, k, f"{vv:.0e}", va="center", fontsize=8, color=INK_2)
ax.set_yticks(range(len(rows)))
ax.set_yticklabels(["A's loop leak (E160)", "resonators", "LEP / Tevatron", "Yb+ clocks, mapped", "UHE photons (Auger)", "needed for protons"], fontsize=9)
ax.invert_yaxis()
ax.set_xlabel("log10 of |c_e - c_gamma| / c   (triangles: upper bounds; circles: sizes a rest frame needs to avoid / reach)")
ax.set_title("Atomic clocks check A's rest frame but do not beat the cosmic rays")
ax.set_xlim(-25, 0)
fig.tight_layout()
save_fig(fig, NAME, "overview")
R.save()
