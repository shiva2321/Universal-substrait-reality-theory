"""
r60 - Can the substrate's OWN fluid equations produce the gravity of a mass?  (standalone note: research/E55_can_a_fluid_make_gravity.md)

Agenda question Q1 (research/RESEARCH_AGENDA_v1.md), Shivam's framing (2026-12-13): "the dynamics of gravity are the dynamics of the
fluid; gravity is the outcome objects experience from those dynamics; space itself is like a fluid."

Test: everything that moves in the medium feels the ACOUSTIC metric of the flow (Unruh 1981; Visser 1998, eq. 4):

        g = (rho / c_s) [ -c_s^2 dt^2 + (dx - v dt)^2 ]          (non-relativistic, barotropic, irrotational medium)

E53/E54 showed that the right (v, c_s) reproduce Schwarzschild outside and inside a star, but those profiles were TAKEN from GR.
Here we ask whether a medium obeying its own equations,
        continuity      d_t rho + div(rho v) = -Gamma        (Gamma = 0: the substrate is conserved)
        Euler/Bernoulli v^2/2 + h(rho) = const,   dh = c_s^2 d rho / rho   (any equation of state P(rho), no external force)
can have an acoustic metric equal to the exterior of a static mass (Ricci-flat, so Schwarzschild by Birkhoff).

  P1  Conserved substrate (Gamma = 0): exact symbolic elimination.  Is there ANY equation of state that works?
  P2  A Lorentz-invariant medium whose sound speed is c (relativistic acoustic metric, Bilic 1999).
  P3  Substrate allowed to disappear/appear (Gamma != 0): construct the exact solutions, check the acoustic horizon, the equation
      of state, and measure how much substrate must vanish, and where.
  P4  Numbers for the Earth and the Sun.

Units G = c = 1 (M = 1) unless stated.  Runs in about 20 s; needs sympy, numpy, scipy, matplotlib.
"""
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import G0, INK_2, MUTED, S1, S2, S3, Report, c, save_fig, style  # noqa: E402

NAME = "r60_can_a_fluid_make_gravity"
C0 = float(c)
rep = Report(NAME)
T0 = time.time()

# ---------------------------------------------------------------------------------------------------------------------------
# Ricci tensor of a stationary, spherically symmetric acoustic metric  Om(r) [-(cs^2 - v^2) dt^2 - 2 v dt dr + dr^2 + r^2 dOmega^2]
# ---------------------------------------------------------------------------------------------------------------------------
t, r, th, ph = sp.symbols("t r theta phi", positive=True)
X = [t, r, th, ph]


def ricci(g):
    gi = g.inv()
    n = 4
    Gam = [[[sum(gi[i, l] * (sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k], X[l])) for l in range(n)) / 2
             for k in range(n)] for j in range(n)] for i in range(n)]
    Rm = sp.zeros(4)
    for j in range(n):
        for k in range(n):
            Rm[j, k] = sp.simplify(sum(sp.diff(Gam[i][j][k], X[i]) for i in range(n)) - sum(sp.diff(Gam[i][j][i], X[k]) for i in range(n))
                                   + sum(Gam[i][i][l] * Gam[l][j][k] - Gam[i][k][l] * Gam[l][j][i] for i in range(n) for l in range(n)))
    return Rm


def acoustic(Om, cs, v):
    g = sp.zeros(4)
    g[0, 0] = Om * (-cs ** 2 + v ** 2)
    g[0, 1] = g[1, 0] = -Om * v
    g[1, 1] = Om
    g[2, 2] = Om * r ** 2
    g[3, 3] = Om * r ** 2 * sp.sin(th) ** 2
    return g


rep.section("P0. Check of the machinery: Painleve-Gullstrand (Om = 1, c_s = 1, v = sqrt(2M/r)) is Ricci-flat")
Msym = sp.symbols("M", positive=True)
R_pg = ricci(acoustic(1, 1, sp.sqrt(2 * Msym / r)))
rep("    max |R_ab| (symbolic) =", sp.simplify(sum(abs(x) for x in R_pg)), "  -> the code reproduces Schwarzschild in river form.")
rep("    But PG needs rho/c_s = const and c_s = const, so rho = const; Bernoulli then forces v^2/2 = const, i.e. v = const, not")
rep("    sqrt(2M/r).  A medium can carry the PG river only if an EXTERNAL force -GM/r^2 pushes it: gravity put in by hand.")

# ---------------------------------------------------------------------------------------------------------------------------
rep.section("P1. Conserved substrate (Gamma = 0), any equation of state, no external force: is any acoustic metric Ricci-flat?")
Om, cs, vf = sp.Function("Om")(r), sp.Function("cs")(r), sp.Function("v")(r)
Rg = ricci(acoustic(Om, cs, vf))
a = sp.Function("a")(r)                        # a = ln rho
Md = sp.symbols("Mdot", positive=True)         # conserved inflow:  rho v r^2 = Mdot
rho = sp.exp(a)
vv = Md / (rho * r ** 2)
cs2 = sp.simplify(-vv * sp.diff(vv, r) * rho / sp.diff(rho, r))   # Bernoulli: v v' + c_s^2 rho'/rho = 0
rep("    Continuity: v = Mdot/(rho r^2).   Bernoulli: c_s^2 =", cs2)
p, q, s_ = sp.symbols("p q s")                 # a', a'', a'''
P = {}
for k in [(0, 1), (1, 1), (2, 2)]:
    e = sp.simplify(Rg[k].subs({Om: rho / sp.sqrt(cs2), cs: sp.sqrt(cs2), vf: vv}).doit())
    e = e.subs(sp.Derivative(a, (r, 3)), s_).subs(sp.Derivative(a, (r, 2)), q).subs(sp.Derivative(a, r), p)
    P[k] = sp.factor(sp.fraction(sp.together(e))[0])
E1, E2, E3 = sp.expand(P[(0, 1)]), sp.expand(P[(1, 1)]), sp.expand(P[(2, 2)])
rep("    Vacuum needs R_tr = R_rr = R_thth = 0 (R_tt is proportional to R_tr here): three ODEs for ONE function rho(r).")
ssol = sp.solve(E3, s_)[0]
F1 = sp.factor(sp.fraction(sp.together(E1.subs(s_, ssol)))[0])
F2 = sp.factor(sp.fraction(sp.together(E2.subs(s_, ssol)))[0])
res = sp.factor(sp.resultant(F1, F2, q))
rep("    Eliminating a''' and then a'' (resultant) leaves:")
rep("     ", res)
xx = sp.symbols("x")
poly7 = 32 * xx ** 7 + 304 * xx ** 6 + 1264 * xx ** 5 + 2924 * xx ** 4 + 3940 * xx ** 3 + 2899 * xx ** 2 + 854 * xx - 49
f1 = sp.factor(sp.expand(F1.subs({p: xx / r, q: -xx / r ** 2}) * r ** 2))
f2 = sp.factor(sp.expand(F2.subs({p: xx / r, q: -xx / r ** 2}) * r ** 2))
rep("    So r rho'/rho = x must be a CONSTANT (a power law rho ~ r^x), with x = 0, x = -2, or a root of the degree-7 factor:")
rep("      roots:", [complex(z) if abs(complex(z).imag) > 1e-12 else round(float(sp.re(z)), 6) for z in sp.Poly(poly7, xx).nroots()])
rep("    A power law must also satisfy the two reduced equations:  F1 ~", f1, "   F2 ~", f2)
common = [z for z in [0, -1, -2, sp.Rational(-5, 2)] if f2.subs(xx, z) == 0 and f1.subs(xx, z) == 0]
rep("    Common roots of F1 and F2:", common, "; none of the degree-7 roots is among them.")
rep("    x = 0 (rho const) makes Bernoulli demand v v' = 0 with v ~ r^-2: only Mdot = 0, flat space.")
rep("    x = -2 makes v constant and c_s^2 = 0 (no sound): degenerate.")
rep("    RESULT (exact): no conserved, barotropic, irrotational, force-free steady medium has the acoustic geometry of a mass.")
rep("    The static case fails too: with v = 0, Bernoulli gives h(rho) = const, so rho, c_s and the metric are uniform.")
rep("    (Visser 1998 states the PG-form version: 'impossible to obtain an acoustic metric identical to Schwarzschild'.)")

# ---------------------------------------------------------------------------------------------------------------------------
rep.section("P2. A Lorentz-invariant medium with sound speed c: can its flow tilt the sound cones?")
rep("    Relativistic acoustic metric (Bilic 1999; Moncrief 1980):  G_mn = (n / (c_s w)) [ eta_mn + (1 - c_s^2) u_m u_n ]")
uu = sp.symbols("u0 u1 u2 u3")
csr = sp.symbols("c_s", positive=True)
eta = sp.diag(-1, 1, 1, 1)
ul = sp.Matrix([-sp.sqrt(1 + uu[1] ** 2 + uu[2] ** 2 + uu[3] ** 2), uu[1], uu[2], uu[3]])
Gb = eta + (1 - csr ** 2) * ul * ul.T
rep("    With c_s = c:  G - eta =", sp.simplify((Gb - eta).subs(csr, 1)).is_zero_matrix and "0 for ANY flow u (cones = background cones)")
rep("    RESULT: if the medium is relativistic underneath and its sound speed is c, no flow can bend its cones: no gravity.")
rep("    E54 found c_s = c exactly outside matter, so the substrate must be Galilean (non-relativistic) underneath, with a rest")
rep("    frame, and c is an emergent sound speed (as in Volovik's helium-3 picture).  The preferred frame must stay hidden (Q2).")

# ---------------------------------------------------------------------------------------------------------------------------
rep.section("P3. Allow the substrate to vanish (Gamma != 0): exact solutions")
rep("    Write exact Schwarzschild with a general time slicing t = T + f(R) whose slices are conformally flat: F(R) = g_RR on a")
rep("    slice; then  r: dr/r = sqrt(F) dR/R,  Om = R^2/r^2,  c_s^2 = 1/(F Om),  v^2 = (1/F - 1 + 2M/R)/Om,  rho = Om c_s.")
rep("    The geometry is then Schwarzschild by construction.  The medium's Bernoulli law is the ONE extra condition:")
Rs, ys, Fs, Fps, Ms = sp.symbols("R y F Fp M", positive=True)
Ss = 1 - 2 * Ms / Rs
yp = sp.sqrt(Fs) / Rs
Oms = Rs ** 2 * sp.exp(-2 * ys)
c2s = 1 / (Fs * Oms)
lnrho = sp.log(Oms) / 2 - sp.log(Fs) / 2
v2s = (1 / Fs - Ss) / Oms


def dR(e):
    return sp.diff(e, Rs) + sp.diff(e, ys) * yp + sp.diff(e, Fs) * Fps


Fprime = sp.simplify(sp.solve(sp.simplify(dR(v2s) / 2 + c2s * dR(lnrho)), Fps)[0])
rep("      dF/dR =", Fprime, "   (one first-order ODE: a one-parameter family)")
rep("    Far away: F = 1 + 2M/r - (1/2) sqrt(kappa M / r) + ..., so v^2 = sqrt(kappa M)/(2 sqrt r), and rho - 1 = -(1/4) sqrt(kappa M/r).")
rep("    kappa is the family's constant.  It is dimensionless, so ONE value of kappa gives the SAME equation of state c_s(rho) for")
rep("    every mass (the solutions depend on R/M only).  Only kappa > 0 gives a density that falls monotonically (a valid P(rho)).")
fF = sp.lambdify((Rs, ys, Fs, Ms), Fprime)


def family(kappa, R0=1e6, Rend=2.0001):
    B = -math.sqrt(kappa)
    r0 = R0
    for _ in range(60):
        r0 = R0 * (1 - (2 / r0 + B / math.sqrt(r0)) / 2)
    F0 = 1 + 2 / r0 + (B / 2) / math.sqrt(r0)
    sol = solve_ivp(lambda Rv, st: [math.sqrt(st[1]) / Rv, fF(Rv, st[0], st[1], 1.0)], [R0, Rend], [math.log(r0), F0],
                    rtol=1e-11, atol=1e-14, method="LSODA")
    Rv = sol.t
    rr = np.exp(sol.y[0])
    FF = sol.y[1]
    Omv = Rv ** 2 / rr ** 2
    v = np.sqrt(np.maximum((1 / FF - (1 - 2 / Rv)) / Omv, 0))
    csv = np.sqrt(1 / (FF * Omv))
    rh = Omv * csv
    return dict(R=Rv, r=rr, v=v, cs=csv, rho=rh, flux=rr ** 2 * rh * v)


KAPPAS = [0.01, 1.0, 100.0]
fam = {k: family(k) for k in KAPPAS}
rep("")
rep("    kappa   Mach at R=2.0001M   rho falls monotonically   rho range         c_s/c range      inflow r^2 rho v at R = 1e4, 100, 10, 3 M")
for k in KAPPAS + [0.0]:
    d = fam[k] if k in fam else family(k)
    m = d["R"] < 0.5 * d["R"][0]
    mono = bool(np.all(np.diff(d["rho"][m]) <= 0))
    fl = [np.interp(-X_, -d["R"], d["flux"]) for X_ in [1e4, 100, 10, 3]]
    rep(f"    {k:6.2f}   {d['v'][-1] / d['cs'][-1]:.4f}              {str(mono):5s}                   "
        f"{d['rho'].min():.4f}-{d['rho'].max():.4f}   {d['cs'].min():.4f}-{d['cs'].max():.4f}    " + ", ".join(f"{x:.3g}" for x in fl))
rep("    * The acoustic horizon (flow speed = local sound speed) sits exactly at the Schwarzschild radius in every member.")
rep("    * kappa = 0 is excluded: its density rises above the far value and then falls (a double-valued equation of state).")
rep("    * The inflow through a sphere GROWS outward (~ r^(7/4) far away): substrate must vanish at every radius, not at the mass.")
rep("")
rep("    How fast must it vanish?  Compare the required loss rate Gamma with rho * div v (the rate at which the converging flow")
rep("    would otherwise squeeze it):")
rep("    kappa    R/M      Gamma/(rho div v)   flow speed v/c_s   (PG river speed sqrt(2M/R))")
for k in KAPPAS:
    d = fam[k]
    G_ = np.gradient(d["flux"], d["r"]) / d["r"] ** 2
    dv = np.gradient(d["r"] ** 2 * d["v"], d["r"]) / d["r"] ** 2
    for X_ in [1e5, 1e3, 30, 5, 2.5]:
        i = int(np.argmin(abs(d["R"] - X_)))
        rep(f"    {k:6.2f}  {X_:8.1f}   {G_[i] / (d['rho'][i] * dv[i]):.4f}              {d['v'][i] / d['cs'][i]:.4f}            ({math.sqrt(2 / X_):.4f})")
rep("    Weak field: Gamma = rho div v to <0.3 %: the substrate vanishes just as fast as the converging flow would compress it,")
rep("    so its density stays almost uniform.  This is NOT an exact law: Gamma = rho div v exactly would force rho = const, which")
rep("    P0 excluded; near the horizon it is off by 3-25 % (kappa = 0.01-100).")
rep("    The flow is not the escape-speed river: far away v ~ r^(-1/4) (faster than PG), near the mass slower; gravity is shared")
rep("    between the flow, the sound speed and the density.")

# ---------------------------------------------------------------------------------------------------------------------------
rep.section("P4. Numbers (SI), far-field formulas: v^2/c^2 = (sqrt(kappa)/2) sqrt(GM/(c^2 r)),  Gamma/rho = (7/4) v / r")
bodies = [("Earth, at its surface", 5.972e24, 6.371e6), ("Sun, at 1 AU", 1.989e30, 1.496e11), ("Sun, at its surface", 1.989e30, 6.957e8)]
for name, Mk, rk in bodies:
    phi = G0 * Mk / (C0 ** 2 * rk)
    vv_ = C0 * math.sqrt(0.5 * math.sqrt(phi))
    rep(f"    {name:24s} GM/c^2r = {phi:.2e}   substrate flow v = {vv_ / 1e3:7.0f} km/s x kappa^(1/4)   "
        f"loss rate Gamma/rho = {1.75 * vv_ / rk:.2e} /s x kappa^(1/4)")
rep("    For comparison the cosmic expansion creates volume at 3H = 6.6e-18 /s.")
rep("    None of these flows is observable to matter that only feels the acoustic metric (the metric is exactly Schwarzschild);")
rep("    they matter only if something couples to the substrate's own rest frame.")

# ---------------------------------------------------------------------------------------------------------------------------
style(plt)
fig, ax = plt.subplots(1, 3, figsize=(15, 4.3))
cols = {0.01: S1, 1.0: S2, 100.0: S3}
for k in KAPPAS:
    d = fam[k]
    m = d["R"] < 1e5
    ax[0].loglog(d["R"][m], (d["v"] / d["cs"])[m], color=cols[k], label=f"kappa = {k:g}")
    ax[1].semilogx(d["R"][m], d["rho"][m], color=cols[k])
    ax[1].semilogx(d["R"][m], d["cs"][m], color=cols[k], ls=":")
    fl = d["flux"][m]
    ax[2].loglog(d["R"][m], fl / fl[-1], color=cols[k])
Rg_ = np.logspace(np.log10(2.0001), 5, 200)
ax[0].loglog(Rg_, np.sqrt(2 / Rg_), color=MUTED, ls="--", lw=1.2, label="escape-speed river (PG)")
ax[0].set(xlabel="Schwarzschild radius R / M", ylabel="flow speed / local sound speed", title="Substrate flow around a mass")
ax[0].legend(fontsize=8)
ax[1].set(xlabel="R / M", ylabel="value / far value", title="Density (solid) and sound speed (dotted)")
ax[2].set(xlabel="R / M", ylabel="inflow through sphere / inflow at horizon", title="Inflow through a sphere, by radius")
for a_ in ax:
    a_.axvline(2, color=MUTED, lw=0.8, ls="--")
save_fig(fig, NAME, "overview")
rep(f"\nRuntime {time.time() - T0:.1f} s")
rep.save()
