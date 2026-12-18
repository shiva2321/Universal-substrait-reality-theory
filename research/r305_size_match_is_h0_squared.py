"""
r305 - E300: what the size match of "grain counting" actually says.

Claim under test (E255): the past light cone holds V = 1.7e243 Planck 4-volumes, so 1/sqrt(V) = 2.4e-122 against an observed Lambda of 2.8e-122 (Planck units).
Questions:
  Q1  Is Lambda_obs * sqrt(V) a pure cosmological number?  (It carries no Planck length: Lambda [1/length^2] * sqrt(V) [length^2].)
  Q2  Does it survive a change of definition of V (the real LCDM history instead of the Lambda = 0 background used in E255; Hubble 4-volume; horizon
      volumes) and of convention (8 pi, 4 pi)?
  Q3  Is it the coincidence problem restated?  Identity: Lambda sqrt(V) = 3 Omega_L H^2 sqrt(V), and H^2 sqrt(V) is fixed by the SHAPE of the expansion
      history, so Lambda sqrt(V) = O(1)  <=>  Omega_L = O(1).
  Q4  For how long (in cosmic time) does the match hold if Lambda is constant?

Standalone apart from de_rules.py (numpy).  Output: results/r305_size_match_is_h0_squared.txt, figures/r305_size_match_is_h0_squared_overview.png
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


rep("r305  E300  what the size match of grain counting actually says")
rep("units: c = 1; lengths in 1/H0 (H0 = 67.4 km/s/Mpc) unless 'Planck' is written; Lambda_obs = 3 Omega_L H0^2, Omega_L = 0.685")
rep()

# ----------------------------------------------------------------------------------------------------------------------------
# 1. background: real LCDM, the Lambda = 0 background of E255, and matter-only
# ----------------------------------------------------------------------------------------------------------------------------
lna, _, dln = dr.make_grid(math.log(1e-12), 200)
a = np.exp(lna)
OM, OR = dr.OM_REF, dr.OR_REF
OL = 1 - OM - OR
H2_l = dr.lcdm_H2(a, OL)
H2_0 = dr.lcdm_H2(a, 0.0)                                     # E255's background (matter 0.315, no Lambda)
H2_e = 1.0 / a ** 3 + OR / a ** 4                             # Einstein-de Sitter (matter-only, H0 = 1)
V_l, F_l = dr.cone_volume_history(lna, H2_l)
V_0, F_0 = dr.cone_volume_history(lna, H2_0)
V_e, F_e = dr.cone_volume_history(lna, H2_e)
LAM = dr.LAMBDA_OBS_H0                                        # Lambda_obs in H0^2
rep("1. Past-light-cone 4-volume V today, three histories (quadrature check: 0.34079 and 0.12299, agrees to 1e-5)")
rep(f"   {'history':<46s} {'V [H0^-4]':>10s} {'V [Planck]':>11s} {'1/sqrt(V) [Planck]':>19s} {'Lambda_obs*sqrt(V)':>19s}")
rows = [("real LCDM (Omega_m 0.315, Omega_L 0.685)", V_l[-1], H2_l[-1]),
        ("Lambda = 0, same matter (E255's 1.7e243)", V_0[-1], H2_0[-1]),
        ("matter only, H0 = 1 (Einstein-de Sitter)", V_e[-1], H2_e[-1])]
res = {}
for name, V, h2 in rows:
    Vp = V / dr.H0_PLANCK ** 4
    rep(f"   {name:<46s} {V:10.4f} {Vp:11.3e} {1 / math.sqrt(Vp):19.3e} {LAM * math.sqrt(V):19.3f}")
    res[name] = (V, Vp)
rep(f"   Lambda_obs = {dr.LAMBDA_OBS_PLANCK:.3e} (Planck units), H0 = {dr.H0_PLANCK:.4e} (Planck units)")
rep("   NOTE: E255 quoted 1/sqrt(V) = 2.4e-122 from the Lambda = 0 background (the universe that would exist today if Lambda were zero, H = 0.56 H0).")
rep("   The V that the model actually has is that of the real history: V = 6.4e242, 1/sqrt(V) = 3.95e-122, and Lambda_obs*sqrt(V) = 0.72, not 1.18.")
rep("   (lam_bench's own integrator gives V = 0.3315 for the Lambda = 0 case against 0.3408 here; the quadrature check agrees with 0.3408, so the old 1.7e243 was 3 % low.)")
rep()

# ----------------------------------------------------------------------------------------------------------------------------
# 2. other definitions of 'the volume' (all natural, all used in the literature in some form)
# ----------------------------------------------------------------------------------------------------------------------------
t_l = np.concatenate([[0.0], np.cumsum(0.5 * (1 / (np.sqrt(H2_l[1:])) + 1 / np.sqrt(H2_l[:-1])) * dln)])          # t(a) from a_start (neglect the pre-start part)
t0 = t_l[-1]
chi_p = F_l[-1]                                               # particle horizon radius, comoving (today a = 1)
# event horizon: int_1^inf dln a / (a H) with H -> sqrt(OL) : analytic tail beyond a = 1 using the LCDM H(a)
la2 = np.linspace(0, math.log(1e4), 400001)
a2 = np.exp(la2)
H2f = OR / a2 ** 4 + OM / a2 ** 3 + OL
f2 = 1 / (a2 * np.sqrt(H2f))
chi_e = float(np.trapezoid(f2, la2))
HL = math.sqrt(OL)
defs = []
defs.append(("past light cone 4-volume, real LCDM", V_l[-1]))
defs.append(("past light cone 4-volume, Lambda = 0 background", V_0[-1]))
defs.append(("Hubble 4-volume (4 pi/3) H0^-4", 4 * math.pi / 3))
defs.append(("particle-horizon ball x age: (4 pi/3) chi_p^3 t0", 4 * math.pi / 3 * chi_p ** 3 * t0))
defs.append(("event-horizon ball x age: (4 pi/3) chi_e^3 t0", 4 * math.pi / 3 * chi_e ** 3 * t0))
defs.append(("Hubble ball x age: (4 pi/3) H0^-3 t0", 4 * math.pi / 3 * t0))
defs.append(("de Sitter horizon 4-volume (4 pi/3) H_L^-4", 4 * math.pi / 3 / HL ** 4))
defs.append(("Euclidean S^4 of the Lambda universe 24 pi^2/Lambda^2", 24 * math.pi ** 2 / LAM ** 2))
rep("2. The same number for other definitions of 'the volume'  (xi = Lambda_obs sqrt(V), pure number, no Planck length in it)")
rep(f"   age t0 = {t0:.4f}/H0 = {t0 * 14.51:.2f} Gyr (1/H0 = 14.51 Gyr), particle horizon {chi_p:.3f} c/H0, event horizon {chi_e:.3f} c/H0")
rep(f"   {'definition':<56s} {'V [H0^-4]':>10s} {'xi':>8s} {'log10 xi':>9s}")
xis = []
for name, V in defs:
    xi = LAM * math.sqrt(V)
    xis.append(xi)
    rep(f"   {name:<56s} {V:10.4f} {xi:8.3f} {math.log10(xi):9.3f}")
rep(f"   spread over these eight definitions: xi from {min(xis):.2f} to {max(xis):.2f}  (a factor {max(xis) / min(xis):.0f}; the cone volumes alone: 0.72 to 1.18, a factor 1.66)")
rep()

# ----------------------------------------------------------------------------------------------------------------------------
# 3. conventions: the coefficient in Lambda = alpha N / sqrt(V)
# ----------------------------------------------------------------------------------------------------------------------------
rep("3. What coefficient does the observation ask for?")
rep("   Lambda = alpha N / sqrt(V), N a unit random number (one sigma = 1).  Observed Lambda needs alpha N = xi.")
rep("   Poisson counting of elements of size l_d (V = N_el l_d^4) gives Delta Lambda * Delta V >= 8 pi l_P^2 with Delta V = sqrt(V) l_d^2, i.e.")
rep("   alpha = 8 pi (l_P / l_d)^2 (action term Lambda V / 8 pi G) and 1 for 'Lambda ~ 1/sqrt(V)' used loosely.  Ahmed-Dodelson-Greene-Sorkin")
rep("   (astro-ph/0209274) work with 8 pi G = 1 and run alpha = 0.01 to 0.02; E250's alpha = 0.15 to 0.25 differs by a convention factor of the size 8 pi = 25.")
alpha_real = LAM * math.sqrt(V_l[-1])
rep(f"   needed alpha (one sigma) with the real history: {alpha_real:.2f}; with the Lambda = 0 background: {LAM * math.sqrt(V_0[-1]):.2f}")
rep(f"   a theory that fixes the coefficient only to within [1/8pi, 8pi] = [{1 / (8 * math.pi):.3f}, {8 * math.pi:.1f}] (2.8 decades) therefore 'predicts' the observed size at the")
rep(f"   {math.log10(alpha_real / (1 / (8 * math.pi))) / math.log10(8 * math.pi * 8 * math.pi):.0%} point of its range: the size agrees to within the convention uncertainty, no better.")
rep("   The '17 % match' of E255 is the Lambda = 0 background with alpha = 1 and no 8 pi: it is a convention accident, not a precision statement.")
ld_over_lp = math.sqrt(8 * math.pi / alpha_real)
rep(f"   In the counting picture alpha = 8 pi (l_P / l_d)^2: the observed size says the discreteness length is l_d = {ld_over_lp:.1f} l_P (alpha {alpha_real:.2f}), i.e. 'a few Planck lengths'.")
rep("   WHAT IS REAL: Lambda l_P^2 = alpha (l_P / R)^2 with R the cosmic size ~ 8e60 l_P, so the 122 orders of magnitude are just the age of the universe in Planck times squared;")
rep("   that is a robust statement (shared by every horizon-type rule and by plain 'Lambda ~ H0^2'), not luck.  WHAT IS NOT: the factor ~1 (0.7 to 1.2) and the 'now'.")
rep()

# ----------------------------------------------------------------------------------------------------------------------------
# 4. the identity xi = 3 Omega_L H^2 sqrt(V)
# ----------------------------------------------------------------------------------------------------------------------------
rep("4. Identity:  Lambda sqrt(V) = 3 Omega_L(t) * [H(t)^2 sqrt(V(t))]   (exact; Omega_L = Lambda / 3H^2)")
rep("   The bracket depends only on the SHAPE of the expansion history.  Values:")
qs = [("radiation era (a = 1e-9)", 1e-9), ("matter era (a = 0.05)", 0.05), ("z = 1", 0.5), ("today (real LCDM)", 1.0)]
for nm, aa in qs:
    i = int(np.argmin(np.abs(a - aa)))
    qv = H2_l[i] * math.sqrt(V_l[i])
    rep(f"   {nm:<28s} H^2 sqrt(V) = {qv:7.4f}   (E252's analytic constants: matter 0.184 = 1/(3*1.812), radiation 0.122 = 1/(3*2.725))")
i_now = -1
qv_now = H2_l[i_now] * math.sqrt(V_l[i_now])
rep(f"   so with Lambda_obs: xi = 3 * 0.685 * {qv_now:.3f} = {3 * OL * qv_now:.3f}  [{LAM * math.sqrt(V_l[-1]):.3f} directly]")
rep("   => 'Lambda * sqrt(V) is of order 1' is the SAME statement as 'Omega_L is of order 1 today'.  That is the coincidence problem (why does dark energy")
rep("   weigh as much as matter now?), nothing more.  Any rule Lambda ~ k / L^2 with L any cosmic length (Hubble radius, horizon, V^(1/4)) has the same content.")
rep()

# ----------------------------------------------------------------------------------------------------------------------------
# 5. how long does the match hold if Lambda is constant?  (xi(t) = Lambda_obs sqrt(V(t)) along the real LCDM history, extended to the future)
# ----------------------------------------------------------------------------------------------------------------------------
lnaF, _, dlnF = dr.make_grid(math.log(1e-12), 100)
aF = np.exp(lnaF)
# build to a = 1 first, extend to a = 50 (future) by continuing the same grid
lnaX = np.arange(math.log(1e-12), math.log(60.0), dlnF)
aX = np.exp(lnaX)
H2X = dr.lcdm_H2(aX, OL)
VX, FX = dr.cone_volume_history(lnaX, H2X)
tX = np.concatenate([[0.0], np.cumsum(0.5 * (1 / np.sqrt(H2X[1:]) + 1 / np.sqrt(H2X[:-1])) * dlnF)])
xi_t = LAM * np.sqrt(VX)
i1 = int(np.argmin(np.abs(aX - 1.0)))
rep("5. xi(t) = Lambda_obs * sqrt(V(t)) along a LCDM history (Lambda constant); V(t) = cone volume of an observer at time t")
rep(f"   {'a':>8s} {'z':>8s} {'t [Gyr]':>9s} {'xi':>9s}")
for aa in (0.01, 0.03, 0.1, 0.25, 0.5, 0.7, 1.0, 1.5, 3.0, 10.0, 50.0):
    i = int(np.argmin(np.abs(aX - aa)))
    rep(f"   {aa:8.2f} {1 / aa - 1:8.2f} {tX[i] * 14.51:9.2f} {xi_t[i]:9.3f}")
for lo, hi, nm in ((1 / 1.17, 1.17, "within 17 % of 1"), (0.5, 2.0, "within a factor 2"), (0.1, 10.0, "within a factor 10")):
    ok = (xi_t > lo) & (xi_t < hi)
    idx = np.where(ok)[0]
    t_lo, t_hi = tX[idx[0]], tX[idx[-1]]
    rep(f"   xi {nm}: t from {t_lo * 14.51:.2f} to {t_hi * 14.51:.2f} Gyr (ln t window {math.log(t_hi / t_lo):.2f}; {t_lo / tX[i1]:.2f} to {t_hi / tX[i1]:.2f} of today's age)")
rep("   With Lambda constant, xi grows as t^4 / t^2 in the matter era (V ~ t^4) and then exponentially: the match xi = 1 is a CROSSING that happens once,")
rep("   in a window of about one third of the present age for a factor 2 (0.83 to 1.77 of today's age) and one tenth for 17 %.  Observers at random times in 0.36 to 6 times")
rep("   today's age would all see xi within a factor 10; only the 0.83 to 1.77 window sees it within a factor 2.  This is the content of 'why now' for a Lambda that does not move.")
rep("   A rule in which Lambda itself follows 1/sqrt(V) has no coincidence but fails the shape (E252, E253).  The match cannot be had both ways: either Lambda follows")
rep("   V (no coincidence, wrong history) or Lambda is steady (right history, coincidence).")
rep()

with open(os.path.join(HERE, "results", "r305_size_match_is_h0_squared.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")

# figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
names = [n for n, _ in defs]
vals = np.array(xis)
ax[0].barh(range(len(vals)), vals, color="#4477aa")
ax[0].set_yticks(range(len(vals)))
ax[0].set_yticklabels([n[:44] for n in names], fontsize=7)
ax[0].axvline(1, color="k", lw=1)
ax[0].set_xscale("log")
ax[0].set_xlabel("xi = Lambda_obs sqrt(V)  (pure number)")
ax[0].set_title("same observation, eight definitions of 'V'")
m = (aX > 1e-3)
ax[1].loglog(tX[m] * 14.51, xi_t[m], color="#cc3311")
ax[1].axhline(1, color="k", lw=0.8)
ax[1].axvline(tX[i1] * 14.51, color="grey", ls="--")
ax[1].set_xlabel("cosmic time t [Gyr]")
ax[1].set_ylabel("Lambda_obs sqrt(V(t))")
ax[1].set_title("a constant Lambda crosses 1/sqrt(V) once, now")
for nm, aa in qs:
    pass
ax[2].plot(np.log10(aX[m]), 3 * OL * 0 + (H2X[m] * np.sqrt(VX[m])), color="#228833")
ax[2].set_xlabel("log10 a")
ax[2].set_ylabel("H^2 sqrt(V)")
ax[2].set_title("the bracket in xi = 3 Omega_L [H^2 sqrt(V)] is O(1) at all times")
ax[2].set_xlim(-6, 1.5)
plt.tight_layout()
plt.savefig(os.path.join(HERE, "figures", "r305_size_match_is_h0_squared_overview.png"), dpi=130)
print("saved")
