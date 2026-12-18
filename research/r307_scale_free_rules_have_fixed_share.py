"""
r307 - E302: any dark-energy rule built from the past history and Planck units alone has a FIXED share of the energy budget in each era.
Which rules escape, and what they pay.

Theorem (scale covariance).  Let Lambda(t) = F[a(.)](t) be a functional of the past expansion history only (so it is fixed once the history is given, no free
integration constant), using only c, hbar, G - no other scale - and covariant under t -> s t (Lambda -> Lambda / s^2).  In a power-law era a ~ t^n the
history is self-similar, so Lambda t^2 = c_n is a number and Omega_L = Lambda / 3H^2 = c_n / (3 n^2) is constant [any alpha, any delay, any average].
E252 proved it for Lambda = alpha S / V; here it is checked numerically for four more causal rules (mean-field 1/sqrt(V); the same delayed by a factor 2 in
time; a running average over the last Hubble time; the particle-horizon rule), each tuned so that Omega_L(today) = 0.685.

What escapes: rules with an INTEGRATION CONSTANT (a differential rule, a rule that looks at the future, a global constraint).  Their solution is a family;
the free member is a second scale; they are in r308.  The size is then an input (the amplitude of the growing mode), not a count.

Output: results/r307_scale_free_rules_have_fixed_share.txt, figures/r307_*_overview.png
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


WM = 0.1430          # omega_m: units h^2 -> matter density 0.315 * h^2 with h ~ 0.674
W_R = dr.W_R


def forward(rule, lna0=math.log(1e-12), n_per_efold=60, **kw):
    """Forward integration of H^2 = rho_NL + rho_L with rho_L = rule(state), explicit step in ln a.  state: t, V (cone volume), arrays of the history.
    Returns a, rho_L, t, V."""
    lna, _, dln = dr.make_grid(lna0, n_per_efold)
    a = np.exp(lna)
    n = len(a)
    a0 = a[0]
    t = 1 / (2 * math.sqrt(W_R) / a0 ** 2)
    chi = 2 * t / a0
    t1 = 1 / (2 * math.sqrt(W_R))
    M = [2 ** k * t1 ** ((k - 3) / 2) * t ** ((5 + k) / 2) / ((5 + k) / 2) for k in range(4)]
    V = (4 * math.pi / 3) * (chi ** 3 * M[0] - 3 * chi ** 2 * M[1] + 3 * chi * M[2] - M[3])
    tt = np.zeros(n)
    VV = np.zeros(n)
    rl = np.zeros(n)
    for i in range(n):
        tt[i] = t
        VV[i] = V
        rl[i] = rule(i, a, tt, VV, chi, rl)
        if i == n - 1:
            break
        aa = a[i]
        H2 = dr.rho_nl(aa, WM) + rl[i]
        dt = dln / math.sqrt(H2)
        t += dt
        chi_new = chi + dt / aa
        a3dt = aa ** 3 * dt
        cm = 0.5 * (chi + chi_new)
        for k in range(4):
            M[k] += a3dt * cm ** k
        chi = chi_new
        V = (4 * math.pi / 3) * (chi ** 3 * M[0] - 3 * chi ** 2 * M[1] + 3 * chi * M[2] - M[3])
    return a, rl, tt, VV


def omega_today(rl, a):
    return rl[-1] / (dr.rho_nl(1.0, WM) + rl[-1])


def make_cone(alpha):
    return lambda i, a, tt, VV, chi, rl: alpha / (3 * math.sqrt(max(VV[i], 1e-300)))


def make_delayed(alpha, f=2.0):
    def rule(i, a, tt, VV, chi, rl):
        td = tt[i] / f
        if td <= tt[0]:
            return alpha / (3 * math.sqrt(VV[0] * (td / tt[0]) ** 4 if td > 0 else VV[0]))
        Vd = np.interp(td, tt[:i + 1], VV[:i + 1])
        return alpha / (3 * math.sqrt(Vd))
    return rule


def make_running_mean(alpha):
    """Lambda = alpha * mean over the last half of the past volume of 1/sqrt(V(t'))  (t' in [t/2, t]):  causal, scale covariant."""
    def rule(i, a, tt, VV, chi, rl):
        t_lo = tt[i] / 2
        j0 = int(np.searchsorted(tt[:i + 1], t_lo))
        if j0 >= i:
            return alpha / (3 * math.sqrt(max(VV[i], 1e-300)))
        w = np.diff(tt[j0:i + 1])
        vals = 0.5 * (VV[j0:i] ** -0.5 + VV[j0 + 1:i + 1] ** -0.5)
        return alpha * float(np.sum(w * vals) / np.sum(w)) / 3
    return rule


def make_particle_horizon(c):
    """rho_L = c^2 / R_p^2,  R_p = a * chi (particle horizon, proper)."""
    return lambda i, a, tt, VV, chi, rl: c ** 2 / (a[i] * chi) ** 2


def tune(maker, lo, hi, target=0.685, n_per_efold=60):
    """bisection (in log) on the coupling so that Omega_L(today) = target."""
    def om(x):
        a, rl, _, _ = forward(maker(x), n_per_efold=n_per_efold)
        return rl[-1] / (dr.rho_nl(1.0, WM) + rl[-1]), (a, rl)
    for _ in range(40):
        mid = math.sqrt(lo * hi)
        o, _ = om(mid)
        if o < target:
            lo = mid
        else:
            hi = mid
    o, (a, rl) = om(math.sqrt(lo * hi))
    return math.sqrt(lo * hi), o, a, rl


rep("r307  E302  scale-free causal rules have a fixed share of the energy in each era")
rep("each rule is tuned so that Omega_L(today) = 0.685; shares Omega_L(a) = rho_L / (rho_NL + rho_L) are then read off at the epochs below")
rep()
epochs = [("BBN freeze-out", 2.10e-10), ("BBN deuterium", 3.35e-9), ("a = 1e-6", 1e-6), ("a = 9.1e-4 (CMB)", 9.1e-4), ("a = 0.01", 0.01), ("a = 0.1", 0.1),
          ("a = 0.5 (z=1)", 0.5), ("today", 1.0)]
rules = [("1/sqrt(V), mean field (B without noise)", make_cone, 0.02, 3.0),
         ("same, delayed to t/2", make_delayed, 0.02, 3.0),
         ("same, running mean over [t/2, t]", make_running_mean, 0.02, 3.0),
         ("particle-horizon rule  rho = c^2/R_p^2", make_particle_horizon, 0.02, 3.0)]
tab = {}
rep(f"   {'rule':<44s} {'coupling':>9s} " + " ".join(f"{e[0][:14]:>14s}" for e in epochs))
for nm, mk, lo, hi in rules:
    x, o, a, rl = tune(mk, lo, hi)
    sh = rl / (dr.rho_nl(a, WM) + rl)
    vals = [float(np.interp(math.log(e[1]), np.log(a), sh)) for e in epochs]
    tab[nm] = (x, vals, a, sh)
    rep(f"   {nm:<44s} {x:9.3f} " + " ".join(f"{v:14.3f}" for v in vals))
rep()
rep("   limits (E250): nucleosynthesis share < 0.05, CMB epoch < 0.0087 (loose) or 0.0036 (tight), z < 50 < 0.02")
rep("   => every causal rule of this kind carries 0.93 to 0.97 of the energy budget at nucleosynthesis and 0.96 to 0.99 at recombination when it carries 0.685 today (E254: 0.97).")
rep("   Self-similar (fixed-point) share of rule 1 in a power-law era, from the theorem: radiation 2.725 alpha, matter 1.812 alpha (E252).  With the tuned coupling:")
x1 = tab["1/sqrt(V), mean field (B without noise)"][0]
rep(f"   alpha = {x1:.3f}: radiation fixed point {2.725 * x1:.3f}, matter fixed point {1.812 * x1:.3f}; the run approaches them slowly (relaxation is stiff when the share is near 1):")
for nm in tab:
    x, vals, a, sh = tab[nm]
    r1 = np.interp(np.log([1e-9, 1e-7, 1e-5]), np.log(a), sh)
    m1 = np.interp(np.log([3e-3, 1e-2, 3e-2]), np.log(a), sh)
    rep(f"   {nm:<44s} radiation era a = 1e-9, 1e-7, 1e-5: {r1[0]:.3f} {r1[1]:.3f} {r1[2]:.3f};  matter era a = 3e-3, 1e-2, 3e-2: {m1[0]:.3f} {m1[1]:.3f} {m1[2]:.3f}")
rep()

# the numbers that settle it, in terms of the allowed share
rep("   What the data allow for any rule of this class (fixed share in the matter era, z ~ 1100 to 1):  <= 0.0087 (CMB).  Today it is 0.685.")
rep("   A fixed-share rule can therefore supply at most about 1 % of the dark energy; the other 99 % needs a second scale.")
rep()
rep("   Where a second scale can come from (each is a new ingredient, none is in B's counting):")
rep("   (a) the amount of matter (Omega_L tied to rho_m/rho_r: switches the rule on at equality)   -> E253's matter / collapsed-fraction variants, Ricci-type rules")
rep("   (b) the FUTURE (rho_L from the future event horizon) -> r308: its late scale is the de Sitter horizon, so it is quiet early by construction")
rep("   (c) an integration constant (differential rules, unimodular Lambda, a global constraint)  -> r308 / r309: size becomes an input")
rep("   (d) a finite comoving volume of the universe or of the foliation (Vc)  -> r310")

with open(os.path.join(HERE, "results", "r307_scale_free_rules_have_fixed_share.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(7.5, 4.6))
for nm, (x, vals, a, sh) in tab.items():
    ax.semilogx(a, sh, label=nm)
ax.axhspan(0, 0.0087, color="green", alpha=0.15)
ax.set_xlim(1e-11, 1.2)
ax.set_ylim(0, 1.05)
ax.set_xlabel("scale factor a")
ax.set_ylabel("dark-energy share Omega_L(a)")
ax.set_title("causal scale-free rules: flat shares in each era (green: allowed at CMB)")
ax.legend(fontsize=7)
plt.tight_layout()
plt.savefig(os.path.join(HERE, "figures", "r307_scale_free_rules_have_fixed_share_overview.png"), dpi=130)
print("saved")
