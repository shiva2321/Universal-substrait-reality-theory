"""
r176 / E171 -- Can the QUANTUM vacuum energy of the medium fix the size of the hidden loop,
and so the electron's mass?  And what does a quantum medium need to make tiny masses?

Background (E70/E71): matter = spin-1/2 waves pinned between winding-protected folds of a
hidden circle of circumference l. The lightest pinned mass is m ~ M_f exp(-M_f l/2), so
the electron/Planck ratio 4.19e-23 needs M_f l/2 ~ 51.5 (M_f = fold mass ~ medium scale).
Open: what fixes l?

Parts
  A. The zero-point (Casimir) energy of a quantum lattice medium wrapped on a circle of N
     sites, for 1, 2 and 4 large dimensions (D = 2, 3, 5 spacetime), computed directly on the
     lattice, vs. the continuum Bessel-function formula. Checks the tool used in B.
  B. Radius stabilisation scan: graviton (always there) + massless and massive bosons/fermions,
     periodic or antiperiodic. Every local minimum x* = M_h l is recorded (no fitting; all
     combinations reported). Compare with the x ~ 103 the electron needs.
  C. The one known way a quantum medium makes exponentially small masses without tuning:
     dimensional transmutation. Large-N Gross-Neveu gap equation on a 2D Wilson lattice
     (a lattice of interacting fermions): m = exp(-2 pi / lambda) x const.
     Calibration with the real world: QCD coupling run to the Planck scale (1-loop).

Run: python3 research/r176_loop_size_from_vacuum_energy.py   (about 1 min)
"""
import itertools
import os
import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import gamma, kv, zeta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, mP, save_fig, style  # noqa: E402
from common import c, eV, m_e_MeV  # noqa: E402

NAME = "r176_loop_size_from_vacuum_energy"


# ------------------------------------------------------------------ A. Casimir tools
def V_formula(D, m, l, ap=False, nmax=400):
    """One real bosonic dof on a circle of length l, mass m, D spacetime dims:
    vacuum energy per unit large volume (integrated over the circle), finite part.
    ap=True: antiperiodic. A fermionic dof has the opposite overall sign."""
    n = np.arange(1, nmax + 1)
    s = (-1.0) ** n if ap else 1.0
    if m == 0:
        return -gamma(D / 2) * np.sum(s / n ** D) / (np.pi ** (D / 2) * l ** (D - 1))
    return -2 * l * np.sum(s * (m / (2 * np.pi * n * l)) ** (D / 2) * kv(D / 2, n * m * l))


def _F(D, s):
    """Non-analytic part of the (D-1)-dim one-loop energy of a mode of mass^2 s."""
    if s <= 0:
        return 0.0
    if D == 3:
        return -(s / (8 * np.pi)) * np.log(s)
    if D == 5:
        return (s ** 2 / (64 * np.pi ** 2)) * np.log(s)
    raise ValueError


def V_lattice(D, m, N, ap=False):
    """Same quantity computed on an N-site lattice circle: sum over the N lattice modes minus
    N x (Brillouin-zone average). Polynomial parts cancel exactly on the lattice."""
    tw = 0.5 if ap else 0.0
    q = 2 * np.pi * (np.arange(N) + tw) / N
    mu2 = m ** 2 + (2 * np.sin(q / 2)) ** 2
    if D == 2:
        S = 0.5 * np.sqrt(mu2).sum()
        I = quad(lambda t: 0.5 * np.sqrt(m ** 2 + 4 * np.sin(t / 2) ** 2), 0, 2 * np.pi,
                 limit=400, epsabs=1e-14)[0] / (2 * np.pi)
        return S - N * I
    S = sum(_F(D, s) for s in mu2)
    I = quad(lambda t: _F(D, m ** 2 + 4 * np.sin(t / 2) ** 2), 0, 2 * np.pi, limit=400,
             epsabs=1e-15, points=[np.pi])[0] / (2 * np.pi)
    return S - N * I


# ------------------------------------------------------------------ B. stabilisation
X = np.geomspace(0.02, 400, 8000)
_n = np.arange(1, 300)[:, None]


def u(x, ap=False):
    """l^4 V for one bosonic dof of mass M_h, as a function of x = M_h l (D = 5)."""
    s = (-1.0) ** _n if ap else 1.0
    t = np.where(_n * x < 700, (x / (2 * np.pi * _n)) ** 2.5 * kv(2.5, np.minimum(_n * x, 700)), 0.0)
    return -2 * np.sum(s * t, axis=0)


U0 = -3 * zeta(5) / (4 * np.pi ** 2)       # massless periodic boson, l^4 V


def minima(nB0, nF0, dF, fap, dB, bap, uP, uAP):
    U = (nB0 - nF0) * U0 - dF * (uAP if fap else uP) + dB * (uAP if bap else uP)
    W = U / X ** 4                         # V(l) in units of M_h^4
    i = np.where((W[1:-1] < W[:-2]) & (W[1:-1] < W[2:]))[0] + 1
    return [(X[j], W[j]) for j in i]


def x_star_for_ratio(r):
    """Minimum of V for graviton-like massless bosons vs r times as many massive periodic fermions."""
    lx = np.geomspace(1, 400, 40000)

    def W(x):
        # large-x asymptotics of K_{5/2}: exact closed form K_{5/2}(z)=sqrt(pi/2z)e^-z(1+3/z+3/z^2)
        k = np.sqrt(np.pi / (2 * x)) * np.exp(-x) * (1 + 3 / x + 3 / x ** 2)
        uu = -2 * (x / (2 * np.pi)) ** 2.5 * k
        return (U0 - r * uu) / x ** 4
    w = W(lx)
    i = np.where((w[1:-1] < w[:-2]) & (w[1:-1] < w[2:]))[0] + 1
    return lx[i[0]] if len(i) else np.nan


# ------------------------------------------------------------------ C. transmutation
def gn_integral(m):
    """BZ average of 1/(sin^2 k1 + sin^2 k2 + (m + W)^2), Wilson r=1 (no doublers).
    The integrand has a peak of width ~m at k=0, so the k-ranges are split at multiples of m."""
    br = np.unique(np.r_[[0.0], [m * f for f in (0.3, 1, 3, 10, 30, 100, 300, 1000)]])
    br = br[br < np.pi]
    edges = np.r_[-br[::-1][:-1], br, np.pi]
    edges = np.r_[-np.pi, edges]
    edges = np.unique(edges)

    def piecewise(f):
        return sum(quad(f, a, b, limit=200, epsabs=0, epsrel=1e-11)[0] for a, b in zip(edges[:-1], edges[1:]))

    def inner(k1):
        a = np.sin(k1) ** 2
        w1 = 1 - np.cos(k1)
        return piecewise(lambda k2: 1.0 / (a + np.sin(k2) ** 2 + (m + w1 + 1 - np.cos(k2)) ** 2))
    return piecewise(inner) / (4 * np.pi ** 2)


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r176 / E171 -- loop size from the quantum vacuum energy; tiny masses from a quantum medium")

    R.section("A. Vacuum (Casimir) energy of a quantum lattice medium on a circle: lattice vs formula")
    R("   D   m     N    lattice            continuum formula    ratio")
    checks = []
    for D in (2, 3, 5):
        for m in (0.0, 0.05, 0.2):
            for N in (20, 60, 120):
                a = V_lattice(D, m, N)
                b = V_formula(D, m, N)
                checks.append((D, m, N, a / b))
                note = "   (below the ~1e-12 quadrature floor: not a test)" if abs(b) < 1e-11 else ""
                R(f"   {D}  {m:4.2f}  {N:4d}  {a: .6e}   {b: .6e}    {a / b:.4f}{note}")
        a = V_lattice(D, 0.1, 60, ap=True)
        b = V_formula(D, 0.1, 60, ap=True)
        R(f"   {D}  0.10    60  {a: .6e}   {b: .6e}    {a / b:.4f}   (antiperiodic)")
    R("  -> where the energy is above the numerical floor, lattice and formula agree to 0.1-5%")
    R("     (the larger deviations are for m = 0.2, where the lattice dispersion differs). The")
    R("     formula is therefore used in B. The lattice zero-point energy approaches it as N grows (lattice")
    R("     corrections ~1/N^2, larger when m is not << 1). Massless bosons pull the circle shut")
    R("     (V<0, ~ -1/l^4); periodic fermions push it open; massive fields fade as e^(-M l).")

    R.section("B. Does the vacuum energy hold the loop at the size the electron needs?")
    uP, uAP = u(X), u(X, True)
    R(f"  check: massless limit of u(x) / (-3 zeta(5)/4pi^2) = {uP[0] / U0:.5f} (P), {uAP[0] / U0:.5f} (AP, -15/16)")
    rows = []
    grid = itertools.product([5, 8, 41], [0, 8, 32], [4, 8, 16, 32, 64, 128, 256, 512, 4096],
                             [False, True], [0, 1, 8, 64, 512], [False, True])
    ncomb = 0
    for nB0, nF0, dF, fap, dB, bap in grid:
        ncomb += 1
        for xs, ws in minima(nB0, nF0, dF, fap, dB, bap, uP, uAP):
            rows.append((nB0, nF0, dF, fap, dB, bap, xs, ws))
    xs_all = np.array([r[6] for r in rows])
    R(f"  field contents scanned: {ncomb} (massless bosons 5/8/41 = graviton / +photon / +12 gauge;")
    R("     massless fermions 0/8/32; massive fermion dof 4..4096; massive boson dof 0..512; P/AP)")
    R(f"  contents with a stable loop size (local minimum): {len(set(r[:6] for r in rows))}")
    R(f"  loop size at the minimum, x* = M_h l:  median {np.median(xs_all):.2f},  max {xs_all.max():.2f}")
    top = rows[int(np.argmax(xs_all))]
    R(f"  largest x* from: {top[0]} massless bosons, {top[1]} massless fermions, {top[2]} massive fermion dof"
      f" ({'AP' if top[3] else 'P'}), {top[4]} massive boson dof ({'AP' if top[5] else 'P'});"
      f" V(min) = {top[7]:.2e} M_h^4 (negative)")
    R("  vacuum energy at every minimum found is negative: an extra constant must be added to make")
    R("  the 4D cosmological constant ~0 (the usual cosmological-constant tuning, not solved here).")
    x_need = 2 * np.log(1 / 4.19e-23)
    R(f"  electron needs M_f l = 2 ln(M_P/m_e) = {x_need:.1f} (E71, prefactor ignored)")
    ratios = np.geomspace(1, 1e45, 300)
    xr = np.array([x_star_for_ratio(r) for r in ratios])
    i = np.nanargmin(np.abs(xr - x_need))
    R(f"  x* grows only like ln(dof ratio): ratio 1e2 -> x*={x_star_for_ratio(1e2):.1f}, 1e4 -> "
      f"{x_star_for_ratio(1e4):.1f}, 1e8 -> {x_star_for_ratio(1e8):.1f}")
    R(f"  to reach x* = {x_need:.0f} with M_f = M_h one needs ~{ratios[i]:.0e} massive fermion dof per")
    R("  massless boson dof: impossible.")
    R(f"  what it gives instead, if M_f = M_h: m/M = e^(-x*/2) between {np.exp(-xs_all.max() / 2):.1e} and"
      f" {np.exp(-np.median(xs_all) / 2):.1e} -- off from 4.2e-23 by 1e19-1e21.")
    R(f"  or: the vacuum energy fixes l, and the electron needs M_f/M_h = {x_need / xs_all.max():.1f} to"
      f" {x_need / np.median(xs_all):.1f}: a mild input ratio, not a prediction.")
    R("  VERDICT: the medium's quantum vacuum energy DOES fix the loop size (stable minima exist in")
    R("  most contents) but at M l ~ 1-12, never ~100. It moves the electron's 51 into a ratio of two")
    R("  medium masses of order 10; it does not compute it. [prior art: Appelquist-Chodos 1983;")
    R("  Ponton-Poppitz 2001 (radius stabilisation by Casimir energy)]")

    R.section("C. Tiny masses without tuning: dimensional transmutation in a quantum medium")
    ms = np.geomspace(3e-1, 1e-6, 14)
    Is = np.array([gn_integral(m) for m in ms])
    sl, icpt = np.polyfit(np.log(ms[4:]), Is[4:], 1)
    R("  large-N Gross-Neveu on a 2D Wilson lattice (interacting fermion medium): gap equation")
    R("  1/lambda = <1/(sin^2 k + (m + W(k))^2)>_BZ.   m(lattice units) vs 1/lambda:")
    for m, I in zip(ms[::3], Is[::3]):
        R(f"     m = {m:.1e}   1/lambda = {I:.4f}")
    R(f"  fit d(1/lambda)/d ln m = {sl:.4f}  (continuum: -1/(2pi) = {-1 / (2 * np.pi):.4f})")
    R(f"  -> m = C exp(-2pi/lambda): exponent 51.5 (electron/Planck) needs 1/lambda ="
      f" {icpt + sl * np.log(4.19e-23):.2f}, i.e. lambda = {1 / (icpt + sl * np.log(4.19e-23)):.3f}")
    R("     a coupling of order 0.1, no fine tuning (compare section of E170: |h-J| ~ 1e-23).")
    # QCD calibration (1-loop, established physics)
    aZ, daZ = 0.1180, 0.0009      # PDG 2024 world average alpha_s(M_Z)
    MZ, mt = 91.1876, 172.57      # GeV
    MP_GeV = mP() * c ** 2 / eV / 1e9
    def inv_aP(a):
        return 1 / a + (23 / 3) / (2 * np.pi) * np.log(mt / MZ) + 7 / (2 * np.pi) * np.log(MP_GeV / mt)
    ia = inv_aP(aZ)
    R(f"  real-world calibration (1-loop, nf=5 -> 6): 1/alpha_s(M_Planck) = {ia:.1f}"
      f" (+-{abs(inv_aP(aZ + daZ) - ia):.1f} from alpha_s(M_Z) = {aZ} +- {daZ})")
    R(f"     proton/Planck = {0.93827 / MP_GeV:.2e} = e^-{np.log(MP_GeV / 0.93827):.1f}: the medium's coupling of 1/{ia:.0f}"
      f" at the Planck scale becomes an exponent 2pi/(7 alpha) = {2 * np.pi * ia / 7:.0f}.")
    R("     This is how ~99% of visible mass (protons, neutrons) gets its size: established QCD.")
    R("  -> A quantum medium makes tiny masses naturally ONLY through running couplings")
    R("     (transmutation) or through overlaps of pinned waves (E70); both turn an O(0.1) number into")
    R("     a 10^-20 ratio. Neither fixes the electron's number without one medium input.")

    # ---------------------------------------------------------------- figure
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    a = ax[0]
    for D, col in ((2, S1), (3, S2), (5, S3)):
        Ns = np.arange(8, 161 if D < 5 else 101, 4)   # D=5 beyond N~100 hits the quadrature floor
        lat = np.array([abs(V_lattice(D, 0.05, N)) for N in Ns])
        a.loglog(Ns, lat, "o", ms=3, color=col, label=f"D={D} lattice")
        a.loglog(Ns, [abs(V_formula(D, 0.05, N)) for N in Ns], "-", color=col, lw=1)
    a.set_xlabel("loop size N (lattice sites)")
    a.set_ylabel("|vacuum energy| (lattice units)")
    a.set_title("A. Lattice zero-point energy = formula (lines)")
    a.legend(loc="lower left")
    a = ax[1]
    for (nB0, nF0, dF, fap, dB, bap), col, lab in (((5, 0, 64, False, 0, False), S1, "graviton + 64 massive fermion dof"),
                                                    ((5, 0, 4096, False, 0, False), S2, "graviton + 4096 massive fermion dof"),
                                                    ((41, 8, 4096, False, 64, True), S3, "41 gauge + 8 light F + 4096 F + 64 AP B")):
        U = (nB0 - nF0) * U0 - dF * (uAP if fap else uP) + dB * (uAP if bap else uP)
        W = U / X ** 4
        mn = minima(nB0, nF0, dF, fap, dB, bap, uP, uAP)
        sc = abs(mn[0][1]) if mn else 1
        a.plot(X, W / sc, color=col, label=lab)
        for xs, ws in mn:
            a.plot([xs], [ws / sc], "o", color=col)
    a.axvline(x_need, color=MUTED, ls="--", lw=1)
    a.text(x_need * 0.62, 0.7, "electron\nneeds\nM l = 103", color=INK_2, fontsize=9, ha="right")
    a.set_xscale("log")
    a.set_ylim(-1.6, 1.5)
    a.set_xlim(0.5, 200)
    a.axhline(0, color=MUTED, lw=0.8)
    a.text(0.55, -1.45, "dots: stable loop sizes", color=INK_2, fontsize=8)
    a.set_xlabel("loop size x = M_h l")
    a.set_ylabel("vacuum energy V(l) / |V(min)|")
    a.set_title("B. Vacuum energy holds the loop, at M l < 13")
    a.legend(loc="lower right", fontsize=8)
    a = ax[2]
    a.semilogy(Is, ms, "o", color=S1, label="lattice gap equation")
    ii = np.linspace(Is.min(), 9, 50)
    a.semilogy(ii, np.exp((ii - icpt) / sl), "-", color=S1, lw=1, label="m = C e^(-2 pi / lambda)")
    a.axhline(4.19e-23, color=MUTED, ls="--", lw=1)
    a.text(0.6, 1.5e-22, "electron / Planck", color=INK_2, fontsize=9)
    a.set_xlabel("1 / coupling (1/lambda)")
    a.set_ylabel("mass (lattice = Planck units)")
    a.set_title("C. Running coupling: O(0.1) coupling -> 1e-22 mass")
    a.legend(loc="upper right")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    R.save()


if __name__ == "__main__":
    main()
