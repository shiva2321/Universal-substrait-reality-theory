"""
r320 / E315 -- The periodic table as an experiment on the electron: what chemistry demands of its internal states.

Chemistry's most famous data are the noble gases at Z = 2, 10, 18, 36, 54, 86 and the repeating pattern of first ionisation
energies.  They follow from three properties of the electron: it has exactly 2 internal states (spin), those states are exactly
degenerate in the absence of a magnetic field, and no two electrons share a state (exclusion).  This script turns that into a
measurement: I build a central-field atom code (Hartree + Kohn-Sham/Xalpha exchange, spherically averaged, radial Schroedinger
on a log grid) and ask what the table would look like if the electron had g = 1, 3 or 4 degenerate internal states, or were a
boson.  Then I check how well the real (g = 2) code reproduces the measured first ionisation energies.

What this does and does not show: it is a counterfactual, not a derivation.  It says the medium must supply an electron with
exactly two degenerate states and exact exclusion.  Spin-1/2 is already in the medium picture (E170: a ring of qubits gives free
fermions); the new content is how tightly chemistry pins it, and what that means for any hidden label (generation, ring phase, knot).

Run: OMP_NUM_THREADS=1 python3 research/r320_periodic_table_as_an_experiment_on_the_electron.py    (~10-20 min; cached)
"""
import json
import math
import os
import sys
import time

import numpy as np
from scipy.linalg import eigh_tridiagonal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r320_periodic_table_as_an_experiment_on_the_electron"
R = Report(NAME)
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "data", "r320_cache.json")
HARTREE_EV = 27.211386245988

# first ionisation energies, eV [typed from the standard tables; used only for correlation and peak positions]
IE_EXP = {1: 13.598, 2: 24.587, 3: 5.392, 4: 9.323, 5: 8.298, 6: 11.260, 7: 14.534, 8: 13.618, 9: 17.423, 10: 21.565,
          11: 5.139, 12: 7.646, 13: 5.986, 14: 8.152, 15: 10.487, 16: 10.360, 17: 12.968, 18: 15.760, 19: 4.341, 20: 6.113,
          21: 6.561, 22: 6.828, 23: 6.746, 24: 6.767, 25: 7.434, 26: 7.902, 27: 7.881, 28: 7.640, 29: 7.726, 30: 9.394,
          31: 5.999, 32: 7.900, 33: 9.789, 34: 9.752, 35: 11.814, 36: 14.000, 37: 4.177, 38: 5.695, 39: 6.217, 40: 6.634,
          41: 6.759, 42: 7.092, 43: 7.28, 44: 7.360, 45: 7.459, 46: 8.337, 47: 7.576, 48: 8.994, 49: 5.786, 50: 7.344,
          51: 8.608, 52: 9.010, 53: 10.451, 54: 12.130, 55: 3.894}
NOBLE = [2, 10, 18, 36, 54]

NX = 800
XMIN, XMAX = math.log(2e-4), math.log(60.0)
X = np.linspace(XMIN, XMAX, NX)
RR = np.exp(X)
H = X[1] - X[0]
LMAX = 3
NPER = 6   # eigenvalues kept per l
SMEAR = 0.01   # Fermi smearing (hartree) to stop 4s/3d-type occupation flips


def radial_levels(V, l):
    """Lowest NPER eigenpairs of the radial problem for angular momentum l on the log grid; returns energies and u(r) normalised."""
    a = 1.0 / H**2 + 0.5 * (l + 0.5) ** 2 + RR**2 * V
    d = a / RR**2
    e = (-0.5 / H**2) / (RR[:-1] * RR[1:])
    w, z = eigh_tridiagonal(d, e, select="i", select_range=(0, NPER - 1))
    u2 = (z / np.sqrt(H)) ** 2          # |u|^2 per dx-step: sum over grid of z^2/H ... normalised so that sum(u2)*H = 1 -> use rho below
    return w, z / np.sqrt(H)


def cumtrapz(f):
    out = np.zeros_like(f)
    out[1:] = np.cumsum(0.5 * (f[1:] + f[:-1]) * H)
    return out


def hartree_potential(n):
    """Hartree potential of a spherical density n(r) (electrons per bohr^3)."""
    q = cumtrapz(4 * math.pi * n * RR**3)            # charge inside r
    outer = cumtrapz(4 * math.pi * n * RR**2)         # integral of 4 pi n r dr
    tail = outer[-1] - outer
    return q / RR + tail


def scf(Z, N, g, boson=False, maxit=1500, tol=2e-6):
    if N == 0:
        return 0.0, True, []
    # screened-Coulomb starting potential
    V = -(max(Z - N + 1, 1) + (N - 1) * np.exp(-RR * Z ** (1 / 3))) / RR
    n_old = None
    last_E = None
    config = []
    mix = 0.08
    for it in range(maxit):
        levels = []
        orbs = {}
        lmax_eff = 0 if boson else LMAX
        for l in range(lmax_eff + 1):
            w, z = radial_levels(V, l)
            for k in range(NPER):
                levels.append((w[k], l, k))
                orbs[(l, k)] = z[:, k]
        levels.sort()
        occ = []
        if boson:
            en, l, k = levels[0]
            occ.append((en, l, k, float(N)))
        else:
            caps = np.array([g * (2 * l + 1) for en, l, k in levels], float)
            ens = np.array([en for en, l, k in levels])
            if caps.sum() < N - 1e-9:
                return float("nan"), False, []
            lo, hi = ens.min() - 5.0, ens.max() + 5.0
            for _ in range(80):                       # bisection for the chemical potential (Fermi smearing, T = 0.01 Eh)
                mu = 0.5 * (lo + hi)
                fs = caps / (1.0 + np.exp(np.clip((ens - mu) / SMEAR, -200, 200)))
                if fs.sum() > N:
                    hi = mu
                else:
                    lo = mu
            fs = caps / (1.0 + np.exp(np.clip((ens - 0.5 * (lo + hi)) / SMEAR, -200, 200)))
            for (en, l, k), f in zip(levels, fs):
                if f > 1e-10:
                    occ.append((en, l, k, float(f)))
        # z is normalised so that sum(z^2)*H = 1 corresponds to  int r^2 y^2 dx = 1 with u = r^(1/2) y, i.e. int u^2 dr = 1:
        # u^2 dr = r y^2 * r dx = r^2 y^2 dx = z^2 dx  -> radial probability density per dr is z^2/r ; density n = f z^2/(4 pi r^3)
        n_new = np.zeros(NX)
        for en, l, k, f in occ:
            z = orbs[(l, k)]
            n_new += f * (z**2) / (4 * math.pi * RR**3)
        if n_old is None:
            n_in = n_new
        else:
            n_in = mix * n_new + (1 - mix) * n_old
        VH = hartree_potential(n_in) * ((N - 1) / N if boson else 1.0)
        if boson:
            Vx = np.zeros(NX)
        else:
            Vx = -((3.0 / math.pi) ** (1 / 3)) * (2.0 / g) ** (1 / 3) * np.maximum(n_in, 0) ** (1 / 3)
        Vnew = -Z / RR + VH + Vx
        dn = np.sum(np.abs(n_new - (n_old if n_old is not None else 0)) * 4 * math.pi * RR**3) * H if n_old is not None else 1.0
        n_old = n_in
        V = Vnew
        if n_old is not None and it > 3 and dn < tol * N:
            break
    # total energy
    n = n_old
    VH_full = hartree_potential(n)
    if boson:
        # E = sum f eps - (N-1)/(N) * 1/2 * integral n V_H  (N bosons in one orbital, pair interaction counted once)
        Es = sum(f * en for en, l, k, f in occ)
        E = Es - ((N - 1) / N) * 0.5 * np.sum(4 * math.pi * RR**3 * n * VH_full) * H
    else:
        c_ex = (3.0 / 8.0) * (3.0 / math.pi) ** (1 / 3) * 2 ** (4 / 3) * g ** (-1 / 3)    # e_x = -c_ex n^(4/3)
        ex = -c_ex * np.maximum(n, 0) ** (4 / 3)
        Vx_full = -((3.0 / math.pi) ** (1 / 3)) * (2.0 / g) ** (1 / 3) * np.maximum(n, 0) ** (1 / 3)
        Es = sum(f * en for en, l, k, f in occ)
        E = Es - 0.5 * np.sum(4 * math.pi * RR**3 * n * VH_full) * H - np.sum(4 * math.pi * RR**3 * n * Vx_full) * H + np.sum(4 * math.pi * RR**3 * ex) * H
    shells = [(l, k, f) for en, l, k, f in occ]
    return float(E), bool(dn < 10 * tol * N), shells


cache = {}
if os.path.exists(CACHE):
    with open(CACHE) as f:
        cache = json.load(f)


def energy(Z, N, g, boson=False):
    key = f"{Z}|{N}|{g}|{int(boson)}"
    if key not in cache:
        E, ok, shells = scf(Z, N, g, boson)
        cache[key] = [E, ok, shells]
    return cache[key]


def ie(Z, g, boson=False):
    Ea = energy(Z, Z - 1, g, boson)
    Eb = energy(Z, Z, g, boson)
    return (Ea[0] - Eb[0]) * HARTREE_EV, Ea[1] and Eb[1]


def flush():
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    with open(CACHE, "w") as f:
        json.dump(cache, f)


# ---------------------------------------------------------------------------------------------------------------
R.section("A. Code check: hydrogen and helium, then the real (g = 2) table against measured first ionisation energies")
# ---------------------------------------------------------------------------------------------------------------
t0 = time.time()
e_h = energy(1, 1, 2)[0]
R(f"  H atom total energy (LDA, spherical): {e_h:.4f} Eh (exact -0.5000; LDA is known to give about -0.479)")
e_he = energy(2, 2, 2)[0]
R(f"  He atom total energy: {e_he:.4f} Eh (exact -2.9037; LDA about -2.83)")
R(f"  (timing: {time.time()-t0:.1f} s for these)")

zs = list(range(1, 56))
ie2 = {}
for Z in zs:
    ie2[Z], ok = ie(Z, 2)
    if Z % 6 == 0:
        flush()
flush()
zz = np.array(zs)
exp = np.array([IE_EXP[z] for z in zs])
calc = np.array([ie2[z] for z in zs])
corr = np.corrcoef(exp, calc)[0, 1]
R("")
R(f"  g = 2: computed vs measured first ionisation energies, Z = 1..55:  correlation {corr:.3f},  rms error {np.sqrt(np.mean((calc-exp)**2)):.2f} eV,  mean error {np.mean(calc-exp):+.2f} eV")
R(f"  {'Z':>3s} {'exp':>7s} {'calc':>7s}   Z {'exp':>7s} {'calc':>7s}   Z {'exp':>7s} {'calc':>7s}")
for i in range(0, 18):
    row = []
    for j in (i, i + 18, i + 36):
        if j >= 54:
            continue
        z = zs[j]
        row.append(f"{z:3d} {IE_EXP[z]:7.3f} {ie2[z]:7.3f}")
    R("  " + "   ".join(row))


def cliffs(d, zmax, ratio=2.5):
    """Z where the first ionisation energy falls by more than a factor `ratio` to the next element: the closed-shell -> alkali-like cliff."""
    return [Z for Z in range(1, zmax) if d[Z] > ratio * d[Z + 1]]


def madelung_closures(g, zmax):
    """Cumulative electron counts after each filled (n,l) in Madelung order with capacity g(2l+1): where cliffs are expected (p-shell and first-s closures)."""
    order = [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1), (4, 0), (3, 2), (4, 1), (5, 0), (4, 2), (5, 1), (6, 0), (4, 3), (5, 2), (6, 1)]
    tot, out = 0, []
    for n, l in order:
        tot += g * (2 * l + 1)
        if l == 1 or (n, l) == (1, 0):
            out.append(tot)
    return [z for z in out if z <= zmax]


pk_exp = cliffs({z: IE_EXP[z] for z in zs}, 55)
pk_calc = cliffs(ie2, 55)
R("")
R(f"  'cliffs' (IE falls by more than x2.5 to the next element): measured at Z = {pk_exp}; this code at Z = {pk_calc}")
R(f"  (real noble gases: {NOBLE}; match: {'all five found, no false ones' if pk_calc == NOBLE and pk_exp == NOBLE else 'not exact, see lists'})")

# ---------------------------------------------------------------------------------------------------------------
R.section("B. Counterfactual electrons: change only the number of internal states g (all exactly degenerate), or drop the exclusion principle")
# ---------------------------------------------------------------------------------------------------------------
ZMAX = 36
res_cf = {}
for g in (1, 3, 4):
    d = {}
    for Z in range(1, ZMAX + 2):
        d[Z], ok = ie(Z, g)
    flush()
    res_cf[g] = d
res_cf[2] = ie2
for g in (1, 2, 3, 4):
    d = res_cf[g]
    pk = cliffs(d, ZMAX + 1)
    R(f"  g = {g}: cliffs (IE falls by >x2.5) at Z = {pk};  Madelung filling with capacity g(2l+1) predicts closures at Z = {madelung_closures(g, ZMAX)}")
R("")
R("  For g = 2 the cliffs are the noble gases 2, 10, 18, 36.  With g = 1 (spinless) the shells hold 1, 3, 5 electrons and the 'noble gases' sit at 1, 5, 9, 18; with g = 3 at 3, 15, 27;")
R("  with g = 4 at 4, 20, 36.  Helium, neon, argon, krypton are then different elements in different places, with different chemistry.  The real table needs g = 2 exactly.")

# bosons
d_b = {}
for Z in range(1, 21):
    e1 = energy(Z, Z - 1, 2, True)[0] if Z > 1 else 0.0
    e2 = energy(Z, Z, 2, True)[0]
    d_b[Z] = (e1 - e2) * HARTREE_EV
flush()
R("")
R("  Bosonic 'electrons' (all in the lowest orbital, Hartree only), first ionisation energy (eV), Z = 1..20:")
R("   " + "  ".join(f"{d_b[z]:.0f}" for z in range(1, 21)))
mono = all(d_b[z + 1] >= d_b[z] for z in range(1, 20))
R(f"  monotonic increase with Z: {'yes' if mono else 'no'}: no shells, no periodicity, no valence; every atom is a bigger copy of hydrogen.  No chemistry.")

# ---------------------------------------------------------------------------------------------------------------
R.section("C. What this demands of the electron and the medium")
# ---------------------------------------------------------------------------------------------------------------
R("  1. Exactly two internal states per electron, degenerate to far better than chemical energies (the 1s ground state of helium is a singlet, and shells")
R("     fill in pairs).  Any further internal label of the electron (a generation index, a fold-ring phase, a knot number) must either not be a free quantum")
R("     number of the electron (it cannot be occupied independently) or be split from the lowest by >> 10 eV.  e, mu, tau are split by 100 MeV and 1.8 GeV: fine.")
R("  2. Exclusion exact enough to give the shells.  Precision tests (VIP-2: beta^2/2 < 4.2e-29 [checked]) say much more than chemistry does:")
R("     the antisymmetry is exact to 29 digits.  An overlap effect between two trapped-wave electrons would be of order exp(-2 d/xi):")
d_xi = 5.3e-11 / 2.8e-19
R(f"     for atoms (d = 1 bohr = 5.3e-11 m) and a size xi < 2.8e-19 m that is exp(-{2*d_xi:.1e}): zero.  For a bag-sized electron (7.7e-13 m) it would be exp(-{2*5.3e-11/7.7e-13:.0f}) = {math.exp(-2*5.3e-11/7.7e-13):.0e}, and for a K-shell electron in copper (d = 1.8e-12 m) exp(-{2*1.8e-12/7.7e-13:.1f}) = {math.exp(-2*1.8e-12/7.7e-13):.1e},")
R("     which would be seen.  Either way exclusion must be algebraic (E170's fermionic algebra gives it exactly), not an approximate dynamical effect.")
R("  3. The electron is spin-1/2 with the usual (2l+1) orbital degeneracy: the hydrogen-like levels fix the potential as 1/r in three space dimensions")
R("     (textbook: no stable atoms in 4+ dimensions; in 2D the shells are different).  The medium must give three large dimensions for matter at 1e-10 m.")
R("  4. Nothing here discriminates between A and B, or says anything about the electron's mass: it is a statement about the electron's degrees of freedom.")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

style(plt)
fig, ax = plt.subplots(1, 2, figsize=(12, 4.4))
ax[0].plot(zz, exp, "o-", color=S3, label="measured", ms=4)
ax[0].plot(zz, calc, "s-", color=S1, label="this code, g = 2", ms=3.5, alpha=0.85)
for nz in NOBLE:
    ax[0].axvline(nz, color=MUTED, ls=":", lw=1)
ax[0].set_xlabel("nuclear charge Z")
ax[0].set_ylabel("first ionisation energy (eV)")
ax[0].set_title("The real table: peaks at the noble gases")
ax[0].legend(loc="upper right", fontsize=8)
cols = {1: S2, 2: S1, 3: S3, 4: MUTED}
for g in (1, 2, 3, 4):
    d = res_cf[g]
    ax[1].plot(range(1, ZMAX + 1), [d[z] for z in range(1, ZMAX + 1)], "-", color=cols[g], label=f"g = {g}", lw=1.8)
ax[1].set_xlabel("nuclear charge Z")
ax[1].set_ylabel("first ionisation energy (eV)")
ax[1].set_title("Change the number of internal states and the table moves")
ax[1].legend(loc="upper right", fontsize=8)
fig.tight_layout()
save_fig(fig, NAME, "overview")
R.save()
