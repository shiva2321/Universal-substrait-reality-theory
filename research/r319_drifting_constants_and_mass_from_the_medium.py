"""
r319 / E314 -- Atomic and molecular clocks say the electron's mass does not drift: what that demands of "mass from the medium".

Several ideas in this project tie a particle mass to a property of the medium:
  * E190/E191: a trapped wave's mass scales as B^(1/4), B the energy density of the medium's higher state (and B = the dark-energy
    density gives a 9.6 meV bag, a coincidence the entries flagged);
  * E70/E71: the pinned spin-1/2 mass is m = M e^(-x) with x = M l/2 = about 51 (l the length of a hidden loop, M the grain mass);
  * E250-E255: version B's dark energy is a constant plus a small ripple (coupling up to ~0.01).
If the medium quantity moves with cosmic time, so does the mass.  Clocks and molecules bound that to extraordinary precision:
  1/alpha d alpha/dt = 1.0(1.1)e-18 /yr, 1/mu d mu/dt = -8(36)e-18 /yr  [checked: Lange et al., arXiv:2010.06620]
  Delta mu/mu = (-1.0 +- 0.8 +- 1.0)e-7 at z = 0.89, 7.5 Gyr ago, from methanol  [checked: arXiv:1311.3438]
  c^2 d ln mu/dPhi = 7(45)e-8, c^2 d ln alpha/dPhi = 14(11)e-9 (annual modulation in the Sun's potential)  [checked]

Only the ratio mu = m_p/m_e is measured, so a coupling counts only if the proton does not follow the electron.  For E70/E71 and for
"a lepton mass set by B" that is natural (the proton's mass comes from QCD).

Run: python3 research/r319_drifting_constants_and_mass_from_the_medium.py   (instant)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r319_drifting_constants_and_mass_from_the_medium"
R = Report(NAME)

YR = 365.25 * 86400
H0 = 67.4 * 1e3 / 3.0857e22 * YR       # per year (Planck 2018 H0 = 67.4)
R(f"  H0 = {H0:.2e} per year (Hubble time {1/H0/1e9:.1f} Gyr)")

mu_dot = (8e-18, 36e-18)               # |central|, sigma per yr
mu_dot_max = mu_dot[0] + mu_dot[1]
al_dot_max = 1.0e-18 + 1.1e-18
R("")
R("  Drift of constants, in units of the Hubble rate (what fraction of H0 a constant is allowed to drift today, 1 sigma + |central|):")
R(f"    alpha: {al_dot_max:.1e} /yr = {al_dot_max/H0:.1e} H0")
R(f"    mu   : {mu_dot_max:.1e} /yr = {mu_dot_max/H0:.1e} H0")
dmu_q = 1.0e-7 + 1.3e-7                # |central| + quadrature(0.8, 1.0)
LOOK = 7.5e9
R(f"  Quasar methanol (z = 0.89, lookback {LOOK/1e9} Gyr): |Delta mu/mu| < {dmu_q:.1e}  ->  average drift < {dmu_q/LOOK:.1e} /yr = {dmu_q/LOOK/H0:.1e} H0")

# ---------------------------------------------------------------------------------------------------------------
R.section("A. If the electron's mass is set by a medium quantity that tracks the dark-energy density (E190/E191 coincidence)")
# ---------------------------------------------------------------------------------------------------------------
R("  Write m_e proportional to rho_L^p (p = 1/4 for 'mass of a bag with B = rho_L').  The dark energy changes as d ln rho/dt = -3 H (1 + w).")
R(f"  The drift bound gives p < {mu_dot_max:.1e} / (3 H0 |1+w|).")
R(f"  {'|1+w| today':>12s}  {'p bound (clock)':>16s}  {'p bound (quasar, avg over 7.5 Gyr)':>36s}")
for w1 in (0.3, 0.1, 0.03, 0.01):
    pb = mu_dot_max / (3 * H0 * w1)
    pq = dmu_q / (3 * H0 * w1 * LOOK)   # crude: same |1+w| held over the whole lookback
    R(f"  {w1:12.2f}  {pb:16.1e}  {pq:36.1e}")
R(f"  p = 1/4 (a bag's mass at B = rho_L) needs |1+w| < {mu_dot_max/(3*H0*0.25):.1e} (clock) or < {dmu_q/(3*H0*0.25*LOOK):.1e} (quasar); for a true cosmological constant (w = -1 exactly) there is no drift and no bound.")
R("  So: a medium whose dark-energy-like term is exactly constant (A or B's 'constant plus small ripple') may set a lepton mass; a dynamical dark energy may not.")
R("  DESI DR2 + CMB + SN hints at w0 = -0.7..-0.9 with evolution [typed]: that would exclude B = rho_DE as the lepton mass scale, by ~5 orders.")

R("")
R("  Version B's noise (E250-E255): constant Lambda plus a ripple with coupling up to ~0.01, so |d ln rho/dt| ~ 0.01 H0 at most.")
rip = 0.01
pb_B = mu_dot_max / (rip * H0)
R(f"    for a ripple of relative size {rip}: p < {pb_B:.1e}.  The natural coupling p = 1/4 is excluded by a factor {0.25/pb_B:.0e}.")

# ---------------------------------------------------------------------------------------------------------------
R.section("B. E70/E71: m = M e^(-x) with x = M l / 2 = 51.  The exponent amplifies any drift of the hidden loop")
# ---------------------------------------------------------------------------------------------------------------
x = 51.0
R(f"  d ln m / d ln l = -x = -{x:.0f}: a fractional drift of the hidden loop's length (or of any quantity in the exponent) moves the electron mass {x:.0f} times as much.")
R(f"    clock bound   : |d ln l/dt| < {mu_dot_max/x:.1e} /yr = {mu_dot_max/x/H0:.1e} H0")
R(f"    quasar bound  : |Delta ln l| < {dmu_q/x:.1e} over 7.5 Gyr")
R("  A hidden modulus with Hubble-scale drift (m_modulus < H0) is excluded by 8 orders; the loop length must be locked by a modulus of mass")
R("  >~ a few H0 that tracks a fixed minimum, with no dependence on the matter density at the 1e-8 level (a chameleon-type response would show up).")
R("  This is a real constraint on E70/E71's mechanism (it needs a stabilised hidden loop), not a new prediction.")
R(f"  For dimensional transmutation m = Lambda e^(-8 pi^2/(b g^2)) the exponent is ~{x:.0f} as well: the coupling g must be constant to {dmu_q/x:.0e}.")

# ---------------------------------------------------------------------------------------------------------------
R.section("C. Does the medium's own clock rate (the lapse) change the electron mass?  Gravitational-potential coupling")
# ---------------------------------------------------------------------------------------------------------------
k_mu = (7e-8, 45e-8)
k_al = (14e-9, 11e-9)
R(f"  c^2 d ln mu/dPhi = 7(45)e-8 -> |k_mu| < {k_mu[0]+k_mu[1]:.1e}; c^2 d ln alpha/dPhi = 14(11)e-9 -> |k_alpha| < {k_al[0]+k_al[1]:.1e}   [checked, Lange 2021]")
R("  In the medium picture the clock rate IS the lapse: Phi = c^2 (N - 1).  So these are bounds on how the electron's mass can depend on the local clock rate.")
R("  E262 already gave |k_e - k_nucleon| < 2.1e-10 from MICROSCOPE (a force test), 100-2500 times tighter.  The clock bounds add nothing, but they agree and")
R("  they cover alpha (the coupling strength) as well, which the equivalence-principle test only reaches through nuclear and electromagnetic binding energy.")

# ---------------------------------------------------------------------------------------------------------------
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

style(plt)
fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.4))
w1s = np.logspace(-6, 0, 100)
ax[0].loglog(w1s, mu_dot_max / (3 * H0 * w1s), color=S1, label="clock bound on p (m_e ~ rho_L^p)")
ax[0].axhline(0.25, color=S2, ls="--")
ax[0].text(2e-6, 0.33, "p = 1/4: a bag whose B is the dark-energy density", color=S2, fontsize=8)
ax[0].axvline(0.1, color=MUTED, ls=":")
ax[0].text(0.11, 3e-9, "typical\n|1+w| today\nin hints", color=INK_2, fontsize=8)
ax[0].set_xlabel("|1 + w| of the dark energy")
ax[0].set_ylabel("largest allowed power p")
ax[0].set_title("A lepton mass tied to dark energy needs a constant Lambda")
ax[0].legend(loc="lower left", fontsize=8)
items = [("alpha drift", al_dot_max / H0), ("mu drift", mu_dot_max / H0), ("hidden loop l\n(x = 51 amplifier)", mu_dot_max / x / H0)]
for k, (lab, v) in enumerate(items):
    ax[1].plot([math.log10(v)], [k], "<", color=S1, ms=10)
    ax[1].text(math.log10(v) + 0.3, k, f"{v:.0e}", va="center", fontsize=8, color=INK_2)
ax[1].set_yticks(range(len(items)))
ax[1].set_yticklabels([i[0] for i in items], fontsize=9)
ax[1].invert_yaxis()
ax[1].set_xlim(-10, 0)
ax[1].set_xlabel("log10 of the largest allowed drift rate, as a fraction of the Hubble rate")
ax[1].set_title("Constants drift at under 1e-6 of the expansion rate")
fig.tight_layout()
save_fig(fig, NAME, "overview")
R.save()
