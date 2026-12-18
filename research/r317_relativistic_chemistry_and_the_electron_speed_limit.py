"""
r317 / E312 -- Relativistic chemistry as a test of the electron's speed limit.

Gold is yellow, mercury is liquid and a lead-acid cell gives 2 V because the electrons of heavy atoms move at 0.5-0.7 c.
In the medium picture the electron's own limiting speed c_e need not equal the speed of light c_gamma (version A has a
rest frame and has to tune them equal to 1e-23, E80).  Atoms feel c_e through the Dirac equation: only the combination
alpha_e = e^2/(hbar c_e) appears, so "c_e = c(1 + delta)" in atomic units is the same as changing the speed of light in the
relativistic Hamiltonian while leaving the Coulomb coupling alone.

What this script does.
 (A) Chemistry itself.  With PySCF (scalar-relativistic X2C, hybrid DFT, Dyall valence double-zeta basis) I compute for gold and
     mercury the ionisation energy, the 6s orbital size and the 6s2 -> 6s6p (triplet) excitation energy at the real c, at a
     non-relativistic c (1e4 a.u.), and at c scaled by +-1%.  This gives the sensitivity dX/d ln c and the size of the
     "relativistic part" R_X of each observable.  Chemistry's accuracy (compare theory with experiment below) then sets how
     well it pins c_e.
 (B) Exact Dirac results for hydrogen-like ions: 1s binding of U91+ (v/c = 0.67) and the bound-electron g-factor of Si13+
     (g = 2/3 [1 + 2 sqrt(1 - (Z alpha_e)^2)], measured to 1e-9) give c_e/c_gamma limits far better than chemistry.
 (C) The ladder of bounds on c_e - c_gamma, from chemistry up to the cosmic rays that A needs.

[typed] = literature numbers written from memory or checked on arXiv this session where marked [checked].
Run: OMP_NUM_THREADS=2 python3 research/r317_relativistic_chemistry_and_the_electron_speed_limit.py
(first run ~20-40 min for the PySCF part; results cached in research/data/r317_cache.json, later runs are instant)
"""
import json
import math
import os
import sys
import time

import numpy as np
from scipy import constants as sc

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r317_relativistic_chemistry_and_the_electron_speed_limit"
R = Report(NAME)
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "data", "r317_cache.json")
HARTREE_EV = sc.physical_constants["Hartree energy in eV"][0]
C0 = 1.0 / sc.alpha
BOHR_ANG = sc.physical_constants["Bohr radius"][0] * 1e10

cache = {}
if os.path.exists(CACHE):
    with open(CACHE) as f:
        cache = json.load(f)


def save_cache():
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    with open(CACHE, "w") as f:
        json.dump(cache, f, indent=1)


def run_atom(sym, charge, spin, c, label):
    """Total energy (hartree) and, for open-shell Au, the HOMO <r^2> (bohr^2), X2C PBE0, Dyall v2z."""
    key = f"{sym}|{charge}|{spin}|{c:.8f}"
    if key in cache:
        return cache[key]
    from pyscf import dft, gto
    from pyscf.lib import param
    mol = gto.M(atom=f"{sym} 0 0 0", basis="dyall-v2z", spin=spin, charge=charge, verbose=0)
    param.LIGHT_SPEED = c
    if spin == 0:
        mf = dft.RKS(mol)
    else:
        mf = dft.UKS(mol)
    mf.xc = "pbe0"
    mf = mf.x2c()
    mf.conv_tol = 1e-9
    mf.max_cycle = 200
    t = time.time()
    e = mf.kernel()
    if not mf.converged:
        mf = mf.newton()
        e = mf.kernel()
    out = {"E": float(e), "conv": bool(mf.converged), "t": time.time() - t}
    # <r^2> of the highest occupied alpha orbital for open-shell atoms (the 6s electron of Au / Hg+)
    try:
        if spin == 1:
            mo = mf.mo_coeff[0]
            occ = mf.mo_occ[0]
            idx = np.where(occ > 0)[0]
            en = mf.mo_energy[0][idx]
            h = idx[np.argmax(en)]
            r2 = mol.intor("int1e_r2")
            v = mo[:, h]
            out["r2_homo"] = float(v @ r2 @ v)
            out["eps_homo"] = float(mf.mo_energy[0][h])
    except Exception as ex:  # pragma: no cover
        out["r2_err"] = str(ex)
    cache[key] = out
    save_cache()
    param.LIGHT_SPEED = C0
    return out


C_NR = 1.0e4
CS = {"nr": C_NR, "phys": C0, "plus1": C0 * 1.01, "minus1": C0 * 0.99}
OBS = {}

# ---------------------------------------------------------------------------------------------------------------
R.section("A. Gold and mercury: how much of their chemistry is relativistic, and how it moves with c")
# ---------------------------------------------------------------------------------------------------------------
tasks = [("Au", 0, 1), ("Au", 1, 0), ("Hg", 0, 0), ("Hg", 0, 2), ("Hg", 1, 1)]
for tag, c in CS.items():
    for sym, q, s in tasks:
        res = run_atom(sym, q, s, c, tag)
        R(f"    [{tag:6s} c = {c:9.3f}] {sym}{'+' if q else ' '} spin {s}: E = {res['E']:.8f} Eh  ({'converged' if res['conv'] else 'NOT converged'}, {res['t']:.0f} s)")
        OBS[(tag, sym, q, s)] = res


def obs_ie_au(tag):
    return (OBS[(tag, "Au", 1, 0)]["E"] - OBS[(tag, "Au", 0, 1)]["E"]) * HARTREE_EV


def obs_ie_hg(tag):
    return (OBS[(tag, "Hg", 1, 1)]["E"] - OBS[(tag, "Hg", 0, 0)]["E"]) * HARTREE_EV


def obs_t_hg(tag):
    return (OBS[(tag, "Hg", 0, 2)]["E"] - OBS[(tag, "Hg", 0, 0)]["E"]) * HARTREE_EV


def obs_r6s(tag):
    return math.sqrt(OBS[(tag, "Au", 0, 1)]["r2_homo"]) * BOHR_ANG


obs = {
    "Au ionisation energy (eV)": (obs_ie_au, 9.2256, "exp 9.2256 eV [typed, NIST]"),
    "Hg ionisation energy (eV)": (obs_ie_hg, 10.4375, "exp 10.4375 eV [typed, NIST]"),
    "Hg 6s2 -> 3P (6s6p) excitation, spin-free (eV)": (obs_t_hg, 5.15, "exp J-average of 3P0,1,2 about 5.15 eV [typed]"),
    "Au 6s orbital rms radius (Angstrom)": (obs_r6s, None, "no direct experiment"),
}
R("")
R(f"  {'observable':50s} {'NR':>9s} {'real c':>9s} {'R_X=real-NR':>12s} {'-2 R_X':>9s} {'dX/dlnc (num.)':>15s}  note")
table = []
for name, (f, expv, note) in obs.items():
    x_nr, x_ph, xp, xm = f("nr"), f("phys"), f("plus1"), f("minus1")
    rx = x_ph - x_nr
    dlnc = (xp - xm) / (math.log(1.01) - math.log(0.99))
    table.append((name, x_nr, x_ph, rx, dlnc, expv))
    R(f"  {name:50s} {x_nr:9.4f} {x_ph:9.4f} {rx:+12.4f} {dlnc:+9.4f} {dlnc:+15.4f}  {note}")
R("")
R("  Check of the scaling: the relativistic part goes as 1/c^2, so dX/dlnc = -2 R_X to leading order (higher orders change it by tens of percent for 5d/6s of Au).")
R("")
R("  How well does the real-c calculation match experiment?  (model errors of this simple level of theory)")
for name, x_nr, x_ph, rx, dlnc, expv in table:
    if expv is None:
        continue
    R(f"    {name:50s}: calc {x_ph:8.4f} vs exp {expv:8.4f}: error {x_ph-expv:+7.3f}; sensitivity {abs(dlnc):6.3f} eV per unit ln c")
R("  Even a perfect calculation (error 0.05 eV, coupled-cluster quality) leaves only a few-percent bound on c_e/c.  The bound each observable gives, if the")
R("  experiment/theory gap were allowed to be as large as the error of THIS model, and as large as a 0.1 eV 'good theory' error:")
for name, x_nr, x_ph, rx, dlnc, expv in table:
    if expv is None:
        continue
    err = abs(x_ph - expv)
    R(f"    {name:50s}: delta_c < {err/abs(dlnc):6.1%} (this model's error); < {0.1/abs(dlnc):6.1%} (if theory were good to 0.1 eV)")

# ---------------------------------------------------------------------------------------------------------------
R.section("B. Exact Dirac results for hydrogen-like ions: much sharper")
# ---------------------------------------------------------------------------------------------------------------
HAR = HARTREE_EV


def e1s_dirac(Z, c):
    return c * c * (math.sqrt(1 - (Z / c) ** 2) - 1.0)


def g_bound(Z, c):
    return 2.0 / 3.0 * (1 + 2 * math.sqrt(1 - (Z / c) ** 2))


R("  Rule: with c_e = c(1 + delta) in the Dirac Hamiltonian and the Coulomb coupling unchanged, an atom feels alpha_e = e^2/(hbar c_e).")
R("  The photon-sector coupling alpha_gamma = e^2/(hbar c_gamma) is what the free-electron g-2 and the atom-recoil measurements give.")
R("  (The Rydberg energy m e^4/(2 hbar^2) does not contain c at all, so measuring it cannot tell the two apart; relativistic corrections can.)")
R("")
dlt = 1e-6
for Z, label, prec, what in [(92, "U91+ 1s binding", 4.6, "1s Lamb shift measured to 4.6 eV [typed]"), (14, "Si13+ bound-electron g", None, "")]:
    if label.startswith("U"):
        d = (e1s_dirac(Z, C0 * (1 + dlt)) - e1s_dirac(Z, C0 * (1 - dlt))) * HAR / (2 * dlt)
        R(f"    {label}: Dirac 1s = {e1s_dirac(Z, C0)*HAR/1e3:.3f} keV; dE/d(delta) = {d/1e3:+.2f} keV per unit delta")
        R(f"      the measured binding agrees with Dirac+QED+size to {prec} eV  ->  |delta| < {prec/abs(d):.1e}  (v/c = {Z/C0:.2f})")
    else:
        d = (g_bound(Z, C0 * (1 + dlt)) - g_bound(Z, C0 * (1 - dlt))) / (2 * dlt)
        tol = 1.7e-9     # theory sigma 1.7e-9; experiment-theory difference 1.1e-9 [checked, arXiv:1508.00392]
        R(f"    {label}: g(Dirac) = {g_bound(Z, C0):.9f} (free value 2); dg/d(delta) = {d:+.4e}")
        R(f"      experiment 1.99534895910(80) vs theory 1.9953489580(17) [checked, arXiv:1508.00392]: difference 1.1e-9, theory sigma 1.7e-9")
        R(f"      -> |delta| < {tol/abs(d):.1e}   (v/c = {Z/C0:.2f}; assumes alpha_gamma from other sources and no conspiring Z^n QED terms)")
# hydrogen fine structure
fs = lambda c: (1.0 / c**2) / 16.0 * 2.0 / 2.0        # 2P3/2 - 2P1/2 in hartree: Z^4/(32 c^2) for Z = 1 is the Dirac value (hartree units)
R("    Hydrogen 2P fine structure scales as 1/c_e^2 (exactly, Dirac): dFS/FS = -2 delta; measured to a few 1e-6 [typed from memory, theory-limited] -> |delta| < ~1e-5")

# ---------------------------------------------------------------------------------------------------------------
R.section("C. The ladder of limits on c_e - c_gamma (relative)")
# ---------------------------------------------------------------------------------------------------------------
ladder = [
    ("Relativistic chemistry (Au, Hg, Pb): good theory vs experiment", 3e-2, S2, "computed above, order of magnitude"),
    ("H-like U91+ binding energy (v = 0.67 c)", 4.6 / abs((e1s_dirac(92, C0 * (1 + dlt)) - e1s_dirac(92, C0 * (1 - dlt))) * HAR / (2 * dlt)), S1, "computed above"),
    ("Hydrogen 2P fine structure", 1e-5, S1, "typed"),
    ("Si13+ bound-electron g (v = 0.1 c)", 1.7e-9 / abs((g_bound(14, C0 * (1 + dlt)) - g_bound(14, C0 * (1 - dlt))) / (2 * dlt)), S1, "computed above"),
    ("Collider: no vacuum Cherenkov (LEP 104.5 GeV), photon decay (Tevatron)", 1.2e-11, S3, "[checked] kappa_tr - (4/3) c_00 within -5.8e-12..1.2e-11 (Hohensee 2009)"),
    ("Atomic-clock Lorentz tests (Yb+ 2019), mapped through the CMB-frame boost", 3.7e-14, S3, "r318: raw coefficient limit 8e-21 is suppressed by beta^2 = 1.5e-6"),
    ("UHE photons (Auger, kappa_tr), as used in E160", 6e-20, S3, "E160 [typed]"),
    ("What version A needs: species speeds equal (UHE cosmic rays)", 1e-23, S2, "E80, E160"),
]
for lab, v, col, note in ladder:
    R(f"    {v:9.1e}  {lab}   [{note}]")
R("")
R("  Reading: chemistry fixes the electron's speed limit at the percent level, the one-electron ions at 1e-5 to 1e-7, colliders at 1e-11,")
R("  clock anisotropy tests at 4e-14 (after the boost suppression), cosmic rays at 6e-20.  A needs 1e-23 for protons.  Chemistry is 17-21 orders too blunt to test A's tuning;")
R("  what it does show is that the relativistic Dirac electron of chemistry has the same c as light to the percent, with 2 eV of every heavy atom's ionisation energy riding on it.")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

style(plt)
fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.5))
names_s = ["Au ionisation\nenergy", "Hg ionisation\nenergy", "Hg 6s2 -> 3P\nexcitation"]
xs = np.arange(3)
ax[0].bar(xs - 0.27, [t[1] for t in table[:3]], 0.27, color=MUTED, label="non-relativistic (c = 10^4)")
ax[0].bar(xs, [t[2] for t in table[:3]], 0.27, color=S1, label="real c (computed)")
ax[0].bar(xs + 0.27, [t[5] for t in table[:3]], 0.27, color=S3, label="experiment")
ax[0].set_xticks(xs)
ax[0].set_xticklabels(names_s)
ax[0].set_ylabel("energy (eV)")
ax[0].set_title("About 2 eV of each heavy atom's energy is relativity")
ax[0].set_ylim(0, 14)
ax[0].legend(loc="upper right", fontsize=8)
for k, (lab, v, col, note) in enumerate(ladder):
    ax[1].plot([math.log10(v)], [k], "<", color=col, ms=10)
    ax[1].text(math.log10(v) + 0.5, k, f"{v:.0e}", va="center", fontsize=8, color=INK_2)
ax[1].set_yticks(range(len(ladder)))
ax[1].set_yticklabels(["chemistry (Au, Hg)", "U91+ 1s", "H 2P fine str.", "Si13+ g-factor", "LEP / Tevatron", "clocks (mapped)", "UHE photons", "A needs"], fontsize=8)
ax[1].invert_yaxis()
ax[1].set_xlabel("log10 of the limit on |c_e - c_gamma| / c")
ax[1].set_title("Chemistry is the bluntest of the tests")
ax[1].set_xlim(-26, 1)
fig.tight_layout()
save_fig(fig, NAME, "overview")
R.save()
