"""
r65 - A flowing medium plus a tensor texture: which waves, at what speed, and what the measurements allow
      (standalone note: research/E60_fluid_plus_tensor_texture.md; agenda Q1 part 3 and Q8)

E56: no density-and-flow medium carries the + and x gravitational waves; the substrate needs an independent symmetric-tensor
'texture' gamma_ij.  Shivam (2026-12-13): continue until the theory is definite.  Questions:
  P1  A texture gamma_ij alone (6 components): how many wave modes, and which?  Then add the medium's FLOW (shift n_i, E53/E58)
      and CLOCK RATE (lapse N = 1 + phi, E54) as fields with no time derivatives of their own.  Do they remove the extra modes?
      Linearised, Fourier, helicity by helicity, with the general Galilean-medium coefficients lambda (kinetic) and xi (stiffness):
          L = (K_ij K_ij - lambda K^2) + xi [ (sqrt(gamma) R)^(2) + phi R^(1) ],   K_ij = (d_t gamma_ij - d_i n_j - d_j n_i)/2
      (lambda = xi = 1 is General Relativity in its 3+1 'medium' form: Arnowitt-Deser-Misner 1959.)
  P2  A medium with one absolute clock (no local clock-rate field; 'projectable' Horava 2009): the extra scalar mode.
  P3  The general medium with a preferred rest frame at low energy is Einstein-aether / khronometric theory (Jacobson-Mattingly
      2001; Blas-Pujolas-Sibiryakov 2010).  Scan its four couplings against GW170817, Solar-System preferred-frame tests,
      gravi-Cherenkov limits and nucleosynthesis.  How strongly may the medium's own flow gravitate?
  P4  What this says about the 'drain law' of E55/E56.

Units c = 1.  Runs in about 10 s; needs sympy, numpy, matplotlib.
"""
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r65_fluid_plus_tensor_texture"
rep = Report(NAME)
T0 = time.time()

# --------------------------------------------------------------------------------------------------------------------------
t, z = sp.symbols("t z", real=True)
lam, xi = sp.symbols("lambda xi", real=True)
w, k = sp.symbols("omega k", positive=True)
Fn = lambda n: sp.Function(n)(t, z)  # noqa: E731
A, B, Vx, Vy, Sz, St = [Fn(n) for n in ["A", "B", "V_x", "V_y", "S_z", "S_t"]]
nx, ny, nz, phi = [Fn(n) for n in ["n_x", "n_y", "n_z", "phi"]]
h = sp.Matrix([[St + A, B, Vx], [B, St - A, Vy], [Vx, Vy, Sz]])      # wave along z: TT (A, B), vector (V), scalar (S_z, S_t)
nvec = [nx, ny, nz]


def d(f, i):
    return sp.diff(f, z) if i == 2 else 0


K = sp.Matrix(3, 3, lambda i, j: sp.Rational(1, 2) * (sp.diff(h[i, j], t) - d(nvec[j], i) - d(nvec[i], j)))
trK = K.trace()
KK = sum(K[i, j] ** 2 for i in range(3) for j in range(3))
hh = h.trace()
R1 = sum(d(d(h[i, j], i), j) for i in range(3) for j in range(3)) - sum(d(d(hh, i), i) for i in range(3))
R2 = (-sp.Rational(1, 4) * sum(d(h[i, j], q) ** 2 for i in range(3) for j in range(3) for q in range(3))
      + sp.Rational(1, 2) * sum(sum(d(h[i, j], i) for i in range(3)) ** 2 for j in range(3))
      - sp.Rational(1, 2) * sum(sum(d(h[i, j], i) for i in range(3)) * d(hh, j) for j in range(3))
      + sp.Rational(1, 4) * sum(d(hh, q) ** 2 for q in range(3)))
L_full = KK - lam * trK ** 2 + xi * (R2 + phi * R1)


def dispersion(L, fields):
    eqs = [sp.euler_equations(L, f, [t, z])[0].lhs for f in fields]
    amps = sp.symbols("a0:%d" % len(fields))
    ph = sp.exp(sp.I * (k * z - w * t))
    sub = {f: a * ph for f, a in zip(fields, amps)}
    M = sp.Matrix([[sp.diff(sp.expand(sp.simplify(e.subs(sub).doit() / ph)), a) for a in amps] for e in eqs])
    return sp.factor(sp.simplify(M.det()))


rep.section("P1. Wave modes of a tensor texture, without and with the medium's flow (shift) and clock rate (lapse)")
rep("    Determinant of the field equations for a plane wave exp(i(kz - wt)); a mode exists where it vanishes for some w(k).")
L_tex = (KK - trK ** 2 + R2).subs({nx: 0, ny: 0, nz: 0, phi: 0})
rep("    (a) Texture alone, GR's coefficients, no flow and no clock-rate field:")
rep("        tensor (+, x) :", dispersion(L_tex, [A]), "  -> waves at w = k")
rep("        vector        :", dispersion(L_tex, [Vx]), "  -> w = 0 twice: frozen modes that grow linearly in time")
rep("        scalar        :", dispersion(L_tex, [Sz, St]), "  -> w = 0 four times: the same")
rep("    (b) Texture + flow n_i + clock rate phi (none has its own time derivative); spatial relabelling fixed by V_x = 0, S_z = 0:")
rep("        tensor        :", dispersion(L_full, [A]), "  -> waves at speed sqrt(xi)")
rep("        vector        :", dispersion(L_full.subs({Vx: 0}), [nx]), "  -> never zero: NO vector mode")
dS = dispersion(L_full.subs({Sz: 0}), [St, nz, phi])
rep("        scalar        :", dS, "  -> no w dependence: NO scalar mode (for lambda != 1; lambda = 1 is GR's time relabelling)")
rep("    RESULT (computed here): the flow and the clock rate of E53-E58 are exactly the two fields that, acting as constraints with")
rep("    no dynamics of their own, remove the texture's four extra modes and leave the two observed polarisations.  This is GR's")
rep("    3+1 structure: texture = spatial metric, flow = shift, clock rate = lapse.  The flow does NOT obey a fluid (Euler/")
rep("    Bernoulli) equation; that is why E55 needed a 'drain'.")

# --------------------------------------------------------------------------------------------------------------------------
rep.section("P2. A medium with one absolute clock (no local clock-rate field): projectable Horava gravity")
dP = dispersion(L_full.subs({phi: 0, Sz: 0}), [St, nz])
rep("    scalar sector determinant:", dP)
wS2 = sp.solve(sp.Eq(dP, 0), w ** 2)
rep("    -> w^2/k^2 =", sp.simplify(wS2[0] / k ** 2) if wS2 else "none")
rep("    For lambda > 1 or lambda < 1/3: w^2 < 0, an exponential instability.  For 1/3 < lambda < 1: real w but negative energy (a")
rep("    ghost; standard result, e.g. Blas, Pujolas & Sibiryakov 2009).  At lambda = 1: w = 0, strongly coupled.")
rep("    RESULT: a medium whose clocks all tick together cannot carry gravity.  Its clock rate must vary from place to place, as")
rep("    E54 found inside matter (the clock rate is the local wave speed).")

# --------------------------------------------------------------------------------------------------------------------------
rep.section("P3. The general medium with a rest frame (Einstein-aether, unit flow u): how strongly may the flow gravitate?")
c1, c2, c3, c4 = sp.symbols("c1 c2 c3 c4", real=True)
c13, c14, c123 = c1 + c3, c1 + c4, c1 + c2 + c3
cT2 = 1 / (1 - c13)
cV2 = (2 * c1 - c13 * (2 * c1 - c13)) / (2 * c14 * (1 - c13))
cS2 = c123 * (2 - c14) / (c14 * (1 - c13) * (2 + c13 + 3 * c2))
a1 = -8 * (c3 ** 2 + c1 * c4) / (2 * c1 - c1 ** 2 + c3 ** 2)
a2 = a1 / 2 - (c1 + 2 * c3 - c4) * (2 * c1 + 3 * c2 + c3 + c4) / (c123 * (2 - c14))
Gcos_GN = (1 - c14 / 2) / (1 + (c13 + 3 * c2) / 2)
rep("    Action: S = (1/16 pi G_ae) Int sqrt(-g) [R - c1 (Du)^2 - c2 (D.u)^2 - c3 Du.Du^T + c4 (u.Du)^2 + lagrange(u.u + 1)]")
rep("    Mode speeds and preferred-frame parameters (Jacobson & Mattingly 2004; Foster 2006; as given in Oost, Mukohyama & Wang 2018):")
rep("      c_T^2 = 1/(1 - c13);  c_V^2 =", sp.simplify(cV2), ";  c_S^2 =", sp.simplify(cS2))
rep("    GW170817 + GRB 170817A: -3e-15 < c_T - 1 < 7e-16  ->  |c13| < 1e-15.  Set c3 = -c1 exactly. Then (sympy):")
sub13 = {c3: -c1}
a1r, a2r = sp.simplify(a1.subs(sub13)), sp.simplify(a2.subs(sub13))
rep("      alpha1 =", a1r, ";   alpha2 =", sp.factor(a2r))
rep("      c_V^2 =", sp.simplify(cV2.subs(sub13)), ";   c_S^2 =", sp.simplify(cS2.subs(sub13)), ";   G_cos/G_N =", sp.simplify(Gcos_GN.subs(sub13)))
rep("    Bounds (as used by Oost, Mukohyama & Wang 2018): |alpha1| <= 1e-4, |alpha2| <= 1e-7 (Solar System); c_S^2, c_V^2 >= 1 (no")
rep("    gravi-Cherenkov loss of cosmic rays); |G_cos/G_N - 1| <= 1/8 (nucleosynthesis); c_V^2 only needs c1 >= c14, so the")
rep("    allowed region lives in the (c14, c2) plane.")
C14s = sp.symbols("C14")
a2c = sp.simplify(a2r.subs(c4, C14s - c1))
rep("      alpha2 in terms of c14 only:", sp.factor(a2c), " (c1 drops out)")
fa2 = sp.lambdify((C14s, c2), a2c, "numpy")
c14g = np.logspace(-10, -3, 700)
c2g = np.logspace(-10, 0, 700)
C14, C2 = np.meshgrid(c14g, c2g)
alpha1 = 4 * C14
alpha2 = fa2(C14, C2)
cS2n = C2 * (2 - C14) / (C14 * (2 + 3 * C2))
Gr = (1 - C14 / 2) / (1 + 1.5 * C2)
ok_a1 = alpha1 <= 1e-4
ok_a2 = np.abs(alpha2) <= 1e-7
ok_ch = cS2n >= 1
ok_bbn = np.abs(Gr - 1) <= 1 / 8
allowed = ok_a1 & ok_a2 & ok_ch & ok_bbn
rep(f"    Scan on a {len(c14g)} x {len(c2g)} log grid, c14 in [1e-10, 1e-3], c2 in [1e-10, 1]:")
rep(f"      largest allowed c14 = {C14[allowed].max():.2e};  allowed c2 range {C2[allowed].min():.2e} - {C2[allowed].max():.3f}")
wide = allowed & (C14 > 3e-7)
for cc in (1e-7, 1e-6, 1e-5, 2e-5):
    j = int(np.argmin(np.abs(c14g - cc)))
    col = allowed[:, j]
    if col.any():
        rep(f"      at c14 = {c14g[j]:.1e}: allowed c2/c14 from {c2g[col].min() / c14g[j]:.3f} to {c2g[col].max() / c14g[j]:.3g}")
    else:
        rep(f"      at c14 = {c14g[j]:.1e}: no grid point inside (the band is narrower than the grid spacing there)")
rep("      i.e. above c14 ~ 3e-7 only a thin band survives, where alpha2's two terms cancel (c2 close to c14)")
rep("    RESULT: the medium's own flow may carry at most ~1e-7 of gravity's stiffness generically (up to 2.5e-5 in a tuned band),")
rep("    while the tensor texture must carry essentially all of it, at a speed equal to light's to 1e-15.  [Oost, Mukohyama & Wang")
rep("    2018 reach the same picture; Gupta et al. 2021 tighten it with binary pulsars (not re-derived here).]")

# --------------------------------------------------------------------------------------------------------------------------
rep.section("P4. The drain law of E55/E56, read in this structure")
rep("    E55's family of exact solutions (constant kappa) are DIFFERENT TIME SLICINGS of one Schwarzschild geometry.  In GR the")
rep("    slicing is a free choice (lapse and shift are constraint fields, P1), which is why no static observation could pick kappa")
rep("    (E56 P1).  In a medium with a physical rest frame (P3), the slicing is the medium's own and is fixed by the aether/")
rep("    khronon field equation: THAT equation is the drain law.  It must hold with couplings <= 1e-5-1e-7 (P3), so it hardly")
rep("    changes the geometry: the drain follows the geometry rather than making it.")
rep("    [cited from memory, not re-derived: for static black holes in Einstein-aether theory, regularity of the aether at the")
rep("    spin-0 'sound horizon' picks one member of a one-parameter family (Eling & Jacobson 2006), the analogue of fixing kappa.]")

# --------------------------------------------------------------------------------------------------------------------------
style(plt)
fig, ax = plt.subplots(1, 2, figsize=(12, 4.4))
lams = np.linspace(0.0, 2.0, 801)
ws2 = -(lams - 1) / (3 * lams - 1)
ws2[np.abs(3 * lams - 1) < 0.03] = np.nan
ax[0].plot(lams, ws2, color=S1, label="extra scalar mode, one absolute clock")
ax[0].axhline(0, color=MUTED, lw=0.8, ls="--")
ax[0].axvline(1, color=MUTED, lw=0.8, ls=":")
ax[0].axvspan(1 / 3, 1, color=S2, alpha=0.12, lw=0)
ax[0].text(0.67, 3.2, "real speed\nbut negative\nenergy (ghost)", ha="center", fontsize=8, color=INK_2)
ax[0].text(1.5, -1.4, "w^2 < 0:\ngrows exponentially", ha="center", fontsize=8, color=INK_2)
ax[0].set(xlim=(0, 2), ylim=(-2.5, 4.5), xlabel="kinetic coefficient lambda (GR: 1)", ylabel="w^2 / (xi k^2)",
          title="A medium whose clocks all tick together")
ax[0].legend(fontsize=8, loc="upper right")
code = np.zeros_like(C14)
code[~ok_a1] = 1
code[ok_a1 & ~ok_ch] = 2
code[ok_a1 & ok_ch & ~ok_a2] = 3
code[ok_a1 & ok_ch & ok_a2 & ~ok_bbn] = 4
code[allowed] = 5
from matplotlib.colors import ListedColormap  # noqa: E402
cmap = ListedColormap(["#ffffff", "#e4e3df", "#d6d4ce", "#eeeeea", "#c9c7c0", S3])
ax[1].pcolormesh(C14, C2, code, cmap=cmap, vmin=-0.5, vmax=5.5, shading="auto")
ax[1].set(xscale="log", yscale="log", xlabel="c14 (how strongly the flow's acceleration gravitates)",
          ylabel="c2 (how strongly the flow's expansion gravitates)", title="Einstein-aether couplings allowed by data")
ax[1].text(3e-10, 1e-3, "allowed\n(green)", fontsize=8, color=INK_2)
ax[1].text(2e-4, 1e-8, "alpha1\n> 1e-4", fontsize=8, color=INK_2, ha="center")
ax[1].text(1e-6, 3e-9, "gravi-Cherenkov\n(c_S < 1)", fontsize=8, color=INK_2, ha="center")
ax[1].text(3e-5, 3e-3, "alpha2 > 1e-7", fontsize=8, color=INK_2, ha="center")
ax[1].text(3e-8, 0.25, "nucleosynthesis (G_cos != G_N)", fontsize=8, color=INK_2, ha="center")
save_fig(fig, NAME, "overview")
rep(f"\nRuntime {time.time() - T0:.1f} s")
rep.save()
