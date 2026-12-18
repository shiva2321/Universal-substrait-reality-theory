"""
r316 / E311 -- How big can the electron be, as seen by atoms?  A Dirac solver for hydrogen-like ions.

Question (Shivam's chemistry idea, first hard test): the electron in an atom sits inside the field of a nucleus.  If the
electron (or the medium's smearing, version B's non-locality length L) has a charge distribution of size R_e, the
electron-nucleus Coulomb energy is flattened inside R_e exactly the way a finite nucleus flattens it, and the 1s level moves.
So an atom's spectrum is a ruler for the electron's size, and it is strongest for the innermost electron of a heavy ion.

Method.  I solve the radial Dirac equation for a hydrogen-like ion with a uniformly charged nucleus (Z up to 92) by shooting,
check it against the exact point-nucleus formula and against the known finite-nuclear-size shift of U91+, then use the same
solver to get the sensitivity dE_1s / d<r^2>.  Second moments of nuclear and electron charge add in the contact limit, so a
bound on the extra <r^2> is a bound on the electron's rms radius.  The bound is then put next to the LEP limit and next to
the sizes of the "electron = trapped energy" pictures killed earlier (E191, E220, E245, E267).

[typed] = literature numbers written from memory, not re-derived.
Run: OMP_NUM_THREADS=1 python3 research/r316_electron_size_from_atomic_spectra.py   (about 1 minute)
"""
import math
import os
import sys

import numpy as np
from scipy import constants as sc
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r316_electron_size_from_atomic_spectra"
R = Report(NAME)

ALPHA = sc.alpha
CL = 1.0 / ALPHA                  # speed of light in atomic units
HARTREE_EV = sc.physical_constants["Hartree energy in eV"][0]
BOHR_FM = sc.physical_constants["Bohr radius"][0] / 1e-15
ME_C2_EV = sc.physical_constants["electron mass energy equivalent in MeV"][0] * 1e6
LAMBDA_C_FM = sc.physical_constants["reduced Compton wavelength"][0] / 1e-15   # hbar/(m c) in fm


def potential(Z, Rn):
    """Uniformly charged sphere of radius Rn (bohr); Rn = 0 -> point."""
    def V(r):
        if r >= Rn:
            return -Z / r
        return -Z * (3.0 - (r / Rn) ** 2) / (2.0 * Rn)
    return V


def dirac_1s(Z, rms_fm, rtol=1e-12):
    """Binding energy of the 1s level (hartree, negative; rest mass removed) for rms radius rms_fm (uniform sphere)."""
    Rn = math.sqrt(5.0 / 3.0) * rms_fm / BOHR_FM
    V = potential(Z, Rn)
    V0 = -3.0 * Z / (2.0 * Rn)
    kappa = -1.0

    def rhs(r, y, E):
        P, Q = y
        v = V(r)
        return [-kappa / r * P + (E - v + 2 * CL**2) / CL * Q,
                kappa / r * Q - (E - v) / CL * P]

    def mismatch(E):
        lam = math.sqrt(-E * (E + 2 * CL**2)) / CL
        rm = 1.0 / lam if lam > 0 else 1.0
        rm = max(rm, 5 * Rn)
        # outward start: P = r, Q = a r^2
        r0 = Rn * 1e-3
        a = -(E - V0) / (3 * CL)
        y0 = [r0, a * r0**2]
        out = solve_ivp(rhs, [r0, rm], y0, args=(E,), method="DOP853", rtol=rtol, atol=1e-30)
        P1, Q1 = out.y[0, -1], out.y[1, -1]
        # inward start at large r
        rmax = rm + 40.0 / lam
        Pm, Qm = 1.0, -lam * CL / (E + 2 * CL**2)
        inn = solve_ivp(rhs, [rmax, rm], [Pm, Qm], args=(E,), method="DOP853", rtol=rtol, atol=1e-30)
        P2, Q2 = inn.y[0, -1], inn.y[1, -1]
        return Q1 / P1 - Q2 / P2

    gam = math.sqrt(1 - (Z * ALPHA) ** 2)
    E_pt = CL**2 * (gam - 1.0)          # exact point-nucleus 1s energy
    lo, hi = E_pt * 1.02 - 1e-3 * abs(E_pt), E_pt * 0.98 + 1e-3 * abs(E_pt)
    # finite size raises the energy a little; bracket generously
    f_lo, f_hi = mismatch(lo), mismatch(hi)
    if f_lo * f_hi > 0:
        lo, hi = E_pt * 1.2, E_pt * 0.8
    return brentq(mismatch, lo, hi, xtol=1e-14 * abs(E_pt), rtol=1e-14), E_pt


def contact_shift_ev(Z, d_r2_fm2, n=1):
    """Leading (non-relativistic) shift of an nS level for an extra mean-square radius, eV."""
    return (2.0 / 3.0) * (Z * ALPHA) ** 4 * ME_C2_EV * d_r2_fm2 / LAMBDA_C_FM**2 / n**3


# ---------------------------------------------------------------------------------------------------------------
R.section("A. Solver check: exact point-nucleus formula and the finite-size shift of U91+")
# ---------------------------------------------------------------------------------------------------------------
R("  Point-like nucleus (rms 1e-3 fm) against E = c^2 (sqrt(1-(Z alpha)^2) - 1):")
for Z in (20, 50, 82, 92):
    E, Ept = dirac_1s(Z, 1e-3)
    R(f"    Z = {Z:3d}: solver {E*HARTREE_EV/1e3:14.6f} keV, exact {Ept*HARTREE_EV/1e3:14.6f} keV, diff {(E-Ept)*HARTREE_EV:+.3e} eV (point-size shift is tiny but positive)")

R("")
R("  Finite nuclear size, uniform sphere, nuclear rms radii [typed]: shift of the 1s level (eV) and the contact estimate")
nuc = [(20, 3.48, "40Ca"), (50, 4.65, "120Sn"), (82, 5.50, "208Pb"), (92, 5.86, "238U")]
res = {}
for Z, rr, lab in nuc:
    E0, _ = dirac_1s(Z, 1e-3)
    E1, _ = dirac_1s(Z, rr)
    shift = (E1 - E0) * HARTREE_EV
    res[Z] = shift
    R(f"    {lab:6s} Z = {Z:2d}, rms {rr:4.2f} fm: Dirac shift {shift:9.3f} eV; leading contact term {contact_shift_ev(Z, rr**2):8.3f} eV (ratio {shift/contact_shift_ev(Z, rr**2):5.2f}, relativistic enhancement)")
R("  Literature value for U91+ 1s finite nuclear size (uniform sphere, rms 5.86 fm): about 198 eV [typed, e.g. Shabaev; Gumberidze 2005 table]:")
R(f"    solver gives {res[92]:.1f} eV  -> agreement {'good' if abs(res[92]-198.5) < 4 else 'CHECK'} ({res[92]-198.5:+.1f} eV)")

# ---------------------------------------------------------------------------------------------------------------
R.section("B. Sensitivity of the 1s level to a small extra mean-square radius (the electron's own size adds to the nuclear one)")
# ---------------------------------------------------------------------------------------------------------------
R("  dE/d<r^2> in eV per fm^2, for a hydrogen-like ion with a nucleus of the listed rms radius, from the solver (second difference in <r^2>):")
Zs = [10, 20, 36, 50, 66, 82, 92]
rms_nuc = {10: 3.0, 20: 3.48, 36: 4.2, 50: 4.65, 66: 5.2, 82: 5.50, 92: 5.86}   # typed approximate rms radii (fm)
sens = {}
for Z in Zs:
    r0 = rms_nuc[Z]
    d = 0.05 * r0
    Ep, _ = dirac_1s(Z, r0 + d)
    Em, _ = dirac_1s(Z, r0 - d)
    dE = (Ep - Em) * HARTREE_EV
    dr2 = (r0 + d) ** 2 - (r0 - d) ** 2
    sens[Z] = dE / dr2
    R(f"    Z = {Z:3d} (rms {r0:4.2f} fm): dE/d<r^2> = {sens[Z]:10.4e} eV/fm^2   (contact formula {contact_shift_ev(Z, 1.0):9.4e}; ratio {sens[Z]/contact_shift_ev(Z, 1.0):5.2f})")
R("    (The ratio grows as Z alpha -> 0.67: the strong-field enhancement of the contact term, and it is the same for the nucleus and for the electron.)")

# hydrogen from the formula (the solver cannot resolve 4e-9 eV out of 13.6 eV at this tolerance)
sens[1] = contact_shift_ev(1, 1.0)
R(f"    Z =   1 (hydrogen 1S): dE/d<r^2> = {sens[1]:.3e} eV/fm^2 = {sens[1]/sc.h*sc.e/1e6:.3f} MHz/fm^2 (contact formula; relativistic enhancement 1.0000)")
R(f"      -> the proton's 0.84 fm gives {sens[1]*0.84**2/sc.h*sc.e/1e6:.2f} MHz in the 1S level, the known size.")

# ---------------------------------------------------------------------------------------------------------------
R.section("C. What the data allow: bound on the electron's rms radius")
# ---------------------------------------------------------------------------------------------------------------
R("  Hydrogen: the proton radius from electron data and from muonic hydrogen differ by about 0.01-0.02 fm (other thread's puzzle);")
R("  I use only the spread as an uncertainty: delta<r^2> <~ 2 * 0.84 * 0.015 = 0.025 fm^2 [typed estimate].")
d_r2_H = 0.025
RH = math.sqrt(d_r2_H)
R(f"    => electron rms radius < sqrt({d_r2_H}) = {RH:.2f} fm = {RH*1e-15:.1e} m   (1 sigma-ish; no firm number is possible while the proton radius is argued)")
R("  H-like uranium (Gumberidze 2005): measured 1s Lamb shift 460.2 +- 4.6 eV [typed], nuclear size part 198 eV known to about 0.5%:")
dE_meas = 4.6
r2_U = dE_meas / sens[92]
R(f"    4.6 eV / ({sens[92]:.2f} eV/fm^2) = {r2_U:.2f} fm^2  =>  electron rms radius < {math.sqrt(r2_U):.2f} fm = {math.sqrt(r2_U)*1e-15:.1e} m")
R("  g-2 (rough, the textbook scaling for an unprotected composite): a_e measured and predicted agree to about 3e-13;")
dA = 3e-13
Lam_MeV = 0.51099895 / math.sqrt(dA)
R(f"    delta a ~ (m/Lambda)^2  ->  Lambda > {Lam_MeV/1e6:.2f} TeV, size < hbar c/Lambda = {197.327/Lam_MeV:.1e} fm = {197.327/Lam_MeV*1e-15:.1e} m   (a chirally protected structure escapes: not a bound on every model)")
R("  LEP contact interactions (as used in E191): 2.8e-19 m.   So atoms are about 1000 times weaker than the collider bound.")

# candidate sizes from earlier entries (rms radius in m)
cands = [("pressure bag (E191)", 7.7e-13), ("closed string loop e (E245)", 3.3e-13),
         ("electron Compton length", LAMBDA_C_FM * 1e-15), ("point-defect cloud scale (E267)", 2.8e-19)]
R("")
R("  Candidate electron sizes against hydrogen's 1S level (contact formula, linear in <r^2>):")
for lab, r_m in cands:
    r_fm = r_m / 1e-15
    shift_mhz = sens[1] * r_fm**2 / sc.h * sc.e / 1e6
    R(f"    {lab:34s}: R = {r_m:8.1e} m -> 1S shift {shift_mhz:11.3e} MHz = {shift_mhz*1e6/10:9.2e} x the 10 Hz measurement error; radius is {r_fm/RH:9.2e} x the hydrogen bound")
R("  The bag and the string loop are excluded by atoms alone by a factor of ~1e3-1e5 in radius, as they are by scattering.")

# ---------------------------------------------------------------------------------------------------------------
R.section("D. What this means for version B's smearing length")
# ---------------------------------------------------------------------------------------------------------------
R("  B (E181) smears the interaction over a length L with window 1e-28 m < L < 2e-19 m (collider).  A Gaussian smearing of variance L^2 per axis")
R("  is an extra <r^2> = 3 L^2.  So atoms give L < " + f"{math.sqrt(d_r2_H/3)*1e-15:.1e} m (hydrogen), {math.sqrt(r2_U/3)*1e-15:.1e} m (U91+): about a thousand times looser than the collider.")
R("  Atoms and chemistry therefore add NOTHING to B's window; they only confirm it is not violated.")

# ---------------------------------------------------------------------------------------------------------------
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

style(plt)
fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.4))
zz = np.array(Zs)
ax[0].plot(zz, [sens[z] for z in Zs], "o-", color=S1, label="Dirac solver (this script)")
ax[0].plot(zz, [contact_shift_ev(z, 1.0) for z in Zs], "s--", color=MUTED, label="leading contact formula")
ax[0].set_yscale("log")
ax[0].set_xlabel("nuclear charge Z of the hydrogen-like ion")
ax[0].set_ylabel("eV per fm^2 of extra <r^2>")
ax[0].set_title("A heavy ion's 1s level is a sharper ruler")
ax[0].legend(loc="upper left")

items = [("LEP contact limit", 2.8e-19, S3), ("g-2 (unprotected estimate)", 197.327 / Lam_MeV * 1e-15, S1),
         ("hydrogen 1S spread", RH * 1e-15, S1), ("U91+ Lamb shift", math.sqrt(r2_U) * 1e-15, S1),
         ("string loop (E245)", 3.3e-13, S2), ("pressure bag (E191)", 7.7e-13, S2), ("Compton length", LAMBDA_C_FM * 1e-15, MUTED)]
for k, (lab, v, col) in enumerate(items):
    mk = "<" if col == S1 or col == S3 else "o"
    ax[1].plot([math.log10(v)], [k], mk, color=col, ms=10)
    ax[1].hlines(k, -22, math.log10(v), color=col, lw=1.2, alpha=0.5 if mk == "<" else 0.0)
    ax[1].text(math.log10(v) + 0.25, k, f"{v:.0e} m", va="center", ha="left", fontsize=8, color=INK_2)
ax[1].set_yticks(range(len(items)))
ax[1].set_yticklabels([i[0] for i in items], fontsize=9)
ax[1].set_xlabel("log10 of length in metres (triangles: upper bounds on the electron; circles: sizes the old pictures needed)")
ax[1].set_title("Atoms bound the electron at ~1e-16 m; the old pictures need 1e-13 m")
ax[1].set_xlim(-21, -10.5)
fig.tight_layout()
save_fig(fig, NAME, "overview")
R.save()
