"""
r279 / E275 -- "A delayed pull" (E53) in a new role: the retarded field of a Lorentz-invariant medium.

E53 killed a pull aimed at where the source USED TO BE: for a binary it gives anti-damping (the orbit grows), the wrong
sign and much too large for Hulse-Taylor.  Version B builds fields from RETARDED propagators (E180, E181), which for a
Lorentz-invariant field are the Lienard-Wiechert fields: they carry the velocity-dependent terms that point the force
at the source's linearly extrapolated present position.  The old kill concerned only the first kind.

Test, on a circular binary (two equal bodies, opposite 'charges' so the force is attractive), c = 1, orbit radius a = 1:
  (a) naive pull toward the retarded position:   F = -(x2 - x1(t_r)) / R^3,
  (b) the full retarded vector field (Lienard-Wiechert, velocity and acceleration terms), force q2 (E + v2 x B).
Measure the orbit-averaged power P on body 2 (energy exchanged with the pair) as a function of v/c and fit the power
law.  A first-order, same-sign-forever term is the anti-damping that killed the idea; a pair-symmetric
Lorentz-invariant field should leave only higher-order, time-asymmetric terms (radiation reaction).

What this does not do: spin-2 gravity (E.g. the 2.5 PN quadrupole loss) is textbook, not computed here; the vector
toy has dipole radiation that gravity lacks, so (b)'s power law is an upper-order check (>= 3), not GR's 5.

Run: python3 research/r279_delayed_pull_retarded_field.py   (a few seconds; numpy, scipy, matplotlib)
"""
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r279_delayed_pull_retarded_field"
R = Report(NAME)


def orbit(t, om):
    x = np.array([math.cos(om * t), math.sin(om * t)])
    v = om * np.array([-math.sin(om * t), math.cos(om * t)])
    a = -om * om * x
    return x, v, a


def powers(beta, nt=240):
    om = beta                      # a = 1, c = 1, v = beta
    Pa, Pb, Pn = 0.0, 0.0, 0.0
    for i in range(nt):
        t = 2 * math.pi / om * (i + 0.5) / nt
        x2, v2, a2 = (-q for q in orbit(t, om))   # body 2 = opposite point
        f = lambda tau: np.linalg.norm(x2 - orbit(t - tau, om)[0]) - tau
        tau = brentq(f, 1e-9, 2.2, xtol=1e-15, rtol=1e-15)
        x1, v1, a1 = orbit(t - tau, om)
        Rv = x2 - x1
        Rn = np.linalg.norm(Rv)
        n = Rv / Rn
        # (a) naive pull toward the retarded position
        Fa = -Rv / Rn ** 3
        Pa += Fa @ v2
        # (b) Lienard-Wiechert force on the opposite charge, 2D vectors lifted to 3D
        b1 = np.append(v1, 0.0)
        a1_ = np.append(a1, 0.0)
        n3 = np.append(n, 0.0)
        kap = 1 - n3 @ b1
        E = (n3 - b1) * (1 - b1 @ b1) / (kap ** 3 * Rn ** 2) + np.cross(n3, np.cross(n3 - b1, a1_)) / (kap ** 3 * Rn)
        B = np.cross(n3, E)
        b2 = np.append(v2, 0.0)
        F = -(E + np.cross(b2, B))          # opposite charge: attractive for the Coulomb term
        Pb += F @ b2
        # (c) instantaneous Newtonian pull (control: exactly zero work on a circle)
        Fn = -(x2 - x1orb(t, om)) / np.linalg.norm(x2 - x1orb(t, om)) ** 3
        Pn += Fn @ v2
    return Pa / nt, Pb / nt, Pn / nt


def x1orb(t, om):
    return orbit(t, om)[0]


R.section("A. Orbit-averaged power on one body, in units of P0 = (Coulomb force) x v")
betas = np.array([0.003, 0.005, 0.01, 0.02, 0.03, 0.05, 0.1])
rows = []
for b in betas:
    Pa, Pb, Pn = powers(b)
    d = 2.0                      # separation 2a
    P0 = (1.0 / d ** 2) * b
    rows.append((b, Pa / P0, Pb / P0, Pn / P0))
    R(f"  v/c = {b:6.3f}:  naive delayed pull P/P0 = {Pa / P0:+.3e}   retarded vector field P/P0 = {Pb / P0:+.3e}   (instantaneous control {Pn / P0:+.1e})")
rows = np.array(rows)
sa = np.polyfit(np.log(rows[:, 0]), np.log(np.abs(rows[:, 1])), 1)[0]
okb = np.abs(rows[:, 2]) > 1e-14
sb = np.polyfit(np.log(rows[okb, 0]), np.log(np.abs(rows[okb, 2])), 1)[0]
R(f"  fitted exponents: naive delayed pull ~ (v/c)^{sa:.2f},  retarded field ~ (v/c)^{sb:.2f}")
sign_a = "anti-damping (the orbit gains energy)" if rows[0, 1] > 0 else "damping"
R(f"  sign of the naive pull's effect: {sign_a}; sign of the retarded field's: {'gain' if rows[0, 2] > 0 else 'loss'} (expected: loss, radiation reaction)")

R.section("B. What that means for a Hulse-Taylor-like orbit")
beta_ht = 1.0e-3
d_e = lambda c, e: 4 * math.pi * c * beta_ht ** e
c_a = abs(rows[0, 1]) / rows[0, 0]
c_b = abs(rows[0, 2]) / rows[0, 0] ** 3
frac_a = 4 * math.pi * c_a * beta_ht
frac_b = 4 * math.pi * c_b * beta_ht ** 3
obs = (2.0 / 3.0) * 2.4056e-12 * 27906.98            # |dE/E| per orbit from dP/dt = -2.4056e-12 and P = 7.75 h (typed)
R(f"  circular analogue at v/c = {beta_ht:.0e}: fractional orbital energy change per orbit = 4 pi P/P0")
R(f"    naive delayed pull : {frac_a:+.2e} per orbit ({'gain' if rows[0, 1] > 0 else 'loss'}), observed |dE/E| = {obs:.1e} loss  ->  x{frac_a / obs:.1e} too large, wrong sign")
R(f"    retarded vector    : {frac_b:+.2e} per orbit (loss), i.e. {frac_b / obs:.2f} of the observed (a coincidence of the toy: EM has dipole radiation, gravity does not)")
R("  Gravity's tensor field has no dipole radiation: its first loss is the quadrupole at (v/c)^5 relative [established].")

R.section("C. Plain reading")
R("  1. The old kill is real and sharp: a pull toward the retarded position carries a first-order, same-sign work.")
R("  2. The retarded FIELD of a Lorentz-invariant medium has no first-order work; what is left is a loss at (v/c)^3 or higher.")
R("  3. So 'delayed pull' as such stays dead, while 'the field arrives with a delay' is exactly what version B and GR already use.")
R("  4. Shivam's history idea survives only as the field's memory (E120 position shifts, E204) and the tail term of the self-force,")
R("     which is far below any orbit test (order-of-magnitude statement, not computed here).")
R.save()

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.loglog(rows[:, 0], np.abs(rows[:, 1]), "o-", color=S2, label=f"naive delayed pull (slope {sa:.2f})")
ax.loglog(rows[okb, 0], np.abs(rows[okb, 2]), "o-", color=S1, label=f"retarded field (slope {sb:.2f})")
ax.set_xlabel("v/c")
ax.set_ylabel("|mean power| / (Coulomb force x v)")
ax.set_title("Pull toward the old position vs the retarded field")
ax.legend(fontsize=8)
save_fig(fig, NAME, "overview")
