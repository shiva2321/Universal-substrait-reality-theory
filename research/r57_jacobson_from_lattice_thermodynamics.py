"""
r57 - Jacobson's derivation of Einstein's equation from dQ = T dS on the substrate lattice, and its non-equilibrium (shear-viscosity) extension
(write-up: research/E52_jacobson_from_lattice_thermodynamics.md; continues r14 and r47)

Jacobson (1995) needs three ingredients at every point and for every local Rindler horizon (every null direction k):
  (i)   a temperature  T = hbar kappa / 2 pi        (Unruh; the modular Hamiltonian is the boost generator)       -> r47 verified this on a 1D chain for heat
  (ii)  an entropy proportional to area, dS = eta dA, with ONE constant eta                                     -> this script, J1-J3
  (iii) a geometric identity for dA (Raychaudhuri), which turns dQ = T dS into R_kk = (2 pi / hbar eta) T_kk      -> assumed (it is geometry, not lattice physics)
Then  R_ab - (1/2) R g_ab + Lambda g_ab = 8 pi G T_ab  with  G = 1 / (4 hbar eta).   The tensor step needs (ii) for ALL null directions k.

Eling, Guedens & Jacobson (PRL 96, 121301 (2006)): keeping the shear term of Raychaudhuri, dS = dQ/T + d_iS, with internal entropy production from a horizon
shear viscosity  eta_shear = T eta / 2 = hbar eta / 4 pi = 1/(16 pi G) ("just as for a black-hole horizon"), so eta_shear / s = T / (2 hbar kappa) x 2 pi / 2 pi = 1/4 pi.

Tests in this script (free scalar field on the square / cubic substrate lattice, lattice units a = hbar = c = 1):
  J1. Is the area coefficient eta the same for every orientation of the horizon?  2D: cuts along (1,0), (1,1), (2,1) by real-space strips on a torus;
      2D and 3D: (100), (110), (111) by transverse Fourier decomposition into 1D chains (exact for a flat cut).
  J2. Does eta depend on the matter content / mass of the field?  (Jacobson needs one constant.)
  J3. Shape: a wavy cut. Is delta S = integral of eta(theta) ds over the curved cut (local area law), including the second-order (shear-like) part of the length?
  J4. The non-equilibrium (EGJ) step: what the lattice fixes in eta_shear / s, using the r47 temperatures; and the medium's own eta/s at weak coupling (literature).
"""
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r57_jacobson_from_lattice_thermodynamics"
R = Report(NAME)
T0 = time.time()


# ----------------------------------------------------------------------------------------------------------
# Gaussian-state entropy from position / momentum covariance blocks
# ----------------------------------------------------------------------------------------------------------
def entropy_xp(x, p):
    w, v = np.linalg.eigh(x)
    xh = (v * np.sqrt(w)) @ v.T
    nu2 = np.linalg.eigvalsh(xh @ p @ xh)
    nu = np.sqrt(np.clip(nu2, 0.25, None))
    a, b = nu + 0.5, nu - 0.5
    with np.errstate(divide="ignore", invalid="ignore"):
        s = a * np.log(a) - np.where(b > 1e-300, b * np.log(np.where(b > 1e-300, b, 1.0)), 0.0)
    return float(np.sum(s))


# ----------------------------------------------------------------------------------------------------------
# 1D chain K = a delta - t (shift): the half-line entropy depends only on mu^2 = a/t - 2  (S is invariant under K -> c K)
# ----------------------------------------------------------------------------------------------------------
RING = 2 ** 17


def chain_corr(mu2, nmax):
    k = 2 * np.pi * np.fft.fftfreq(RING)
    om = np.sqrt(mu2 + 2 - 2 * np.cos(k))
    x = np.real(np.fft.ifft(0.5 / om))[: nmax + 1]
    p = np.real(np.fft.ifft(0.5 * om))[: nmax + 1]
    return x, p


def s_half_numeric(mu2):
    """Half-line entropy: (entropy of an interval of length L >> correlation length) / 2."""
    xi = 1.0 / math.sqrt(mu2)
    L = int(min(2400, max(60, 14 * xi)))
    x, p = chain_corr(mu2, L)
    idx = np.abs(np.subtract.outer(np.arange(L), np.arange(L)))
    return 0.5 * entropy_xp(x[idx], p[idx]), L


R.section("J0. Half-line entropy of a 1D chain, S_half(mu^2)  (the building block of every flat cut)")
MU2_GRID = np.logspace(-4, 4, 49)
S_GRID = []
for mu2 in MU2_GRID:
    s, L = s_half_numeric(mu2)
    S_GRID.append(s)
S_GRID = np.array(S_GRID)
# small-mu^2 tail: CFT form S = -(1/12) ln mu^2 + c0 (c = 1 boson, one end), fitted on mu^2 <= 1e-3
sel = MU2_GRID <= 1e-3
slope, c0 = np.polyfit(np.log(MU2_GRID[sel]), S_GRID[sel], 1)
R(f"    fit for mu^2 <= 1e-3: S_half = {slope:.4f} ln mu^2 + {c0:.4f}   (conformal field theory, c = 1, one end: slope -1/12 = {-1/12:.4f})")
for mu2 in (1e-4, 1e-2, 1.0, 1e2, 1e4):
    i = int(np.argmin(np.abs(MU2_GRID - mu2)))
    R(f"    mu^2 = {MU2_GRID[i]:9.1e}:  S_half = {S_GRID[i]:.6f}")
R("    (large mu^2: S_half ~ (1/mu^2)^2 ln: weakly coupled layers carry almost no entanglement)")

lg_mu, lg_S = np.log(MU2_GRID), np.log(np.maximum(S_GRID, 1e-300))


def s_half(mu2):
    mu2 = np.asarray(mu2, dtype=float)
    out = np.empty_like(mu2)
    low = mu2 < MU2_GRID[0]
    high = mu2 > MU2_GRID[-1]
    mid = ~(low | high)
    out[mid] = np.exp(np.interp(np.log(mu2[mid]), lg_mu, lg_S))
    out[low] = slope * np.log(mu2[low]) + c0
    out[high] = S_GRID[-1] * (MU2_GRID[-1] / mu2[high]) ** 2
    return out


def mu2_of(a, t):
    t = np.abs(t)
    with np.errstate(divide="ignore"):
        return np.where(t > 1e-14, a / np.maximum(t, 1e-300) - 2.0, np.inf)


def eta_transverse(dim, orient, m2, n=512):
    """Entropy per unit area of a flat cut, by transverse Fourier decomposition. Midpoint grid of n points per transverse momentum."""
    k = -np.pi + (np.arange(n) + 0.5) * 2 * np.pi / n
    if dim == 2:
        if orient == "100":
            a, t, area = 4 + m2 - 2 * np.cos(k), np.ones_like(k), 1.0
        elif orient == "110":
            a, t, area = (4 + m2) * np.ones_like(k), np.abs(1 + np.exp(-1j * k)), math.sqrt(2)
        mu2 = mu2_of(a, t)
        s = np.where(np.isfinite(mu2), s_half(np.where(np.isfinite(mu2), mu2, 1.0)), 0.0)
        return float(np.mean(s)) / area
    k1, k2 = np.meshgrid(k, k, indexing="ij")
    if orient == "100":
        a, t, area = 6 + m2 - 2 * np.cos(k1) - 2 * np.cos(k2), np.ones_like(k1), 1.0
    elif orient == "110":
        a, t, area = 6 + m2 - 2 * np.cos(k2), np.abs(1 + np.exp(-1j * k1)), math.sqrt(2)
    elif orient == "111":
        a, t, area = (6 + m2) * np.ones_like(k1), np.abs(1 + np.exp(-1j * k1) + np.exp(-1j * (k1 + k2))), math.sqrt(3)
    mu2 = mu2_of(a, t)
    fin = np.isfinite(mu2)
    s = np.zeros_like(mu2)
    s[fin] = s_half(mu2[fin])
    return float(np.mean(s)) / area


# ----------------------------------------------------------------------------------------------------------
# 2D torus: real-space entropies of strips (any rational orientation) and of wavy bands
# ----------------------------------------------------------------------------------------------------------
def torus_corr(n, m2):
    k = 2 * np.pi * np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k, indexing="ij")
    om = np.sqrt(m2 + 4 - 2 * np.cos(kx) - 2 * np.cos(ky))
    return np.real(np.fft.ifft2(0.5 / om)), np.real(np.fft.ifft2(0.5 * om))


def region_entropy(n, cx, cp, mask):
    pts = np.argwhere(mask)
    dx = (pts[:, None, 0] - pts[None, :, 0]) % n
    dy = (pts[:, None, 1] - pts[None, :, 1]) % n
    return entropy_xp(cx[dx, dy], cp[dx, dy])


M2_2D = 0.04          # correlation length 5 sites
N_T = 60              # torus side
CX, CP = torus_corr(N_T, M2_2D)
XX, YY = np.meshgrid(np.arange(N_T), np.arange(N_T), indexing="ij")

R.section("J1. Is the area coefficient eta the same for every horizon orientation?")
R(f"  2D square lattice, m^2 = {M2_2D} (correlation length {1/math.sqrt(M2_2D):.0f} sites).")
R(f"  (a) real space: a strip covering half of a {N_T} x {N_T} torus, bounded by two straight cuts of direction (p, q); S / (total cut length) = eta.")
strip = {}
for (p, q) in [(1, 0), (1, 1), (2, 1), (3, 1)]:
    u = (q * XX - p * YY) % N_T                   # cut lines q x - p y = const have direction (p, q)
    mask = u < N_T // 2
    strip[(p, q)] = region_entropy(N_T, CX, CP, mask)
# Euclidean boundary length: the strip {0 <= u < N/2} with u = q x - p y (mod N) has area N^2/2 and width (N/2)/sqrt(p^2+q^2) in the normal direction, so each of its two
# boundaries has length (area / width) = N sqrt(p^2+q^2).  Total cut length 2 N sqrt(p^2+q^2).
eta_strip = {}
R(f"      {'direction':>10} {'angle':>7} {'S':>10} {'cut length':>11} {'eta = S/length':>15} {'eta/eta(1,0)':>13} {'cut bonds/length':>17}")
for (p, q), s in strip.items():
    length = 2 * N_T * math.hypot(p, q)
    eta_strip[(p, q)] = s / length
    bonds_per_len = (abs(p) + abs(q)) / math.hypot(p, q)   # taxicab / Euclidean: bonds cut per unit length
    R(f"      {str((p, q)):>10} {math.degrees(math.atan2(q, p)):6.1f}d {s:10.4f} {length:11.2f} {s/length:15.5f} {s/length/(strip[(1,0)]/(2*N_T)):13.4f} {bonds_per_len:17.4f}")
R("      The two estimates of the boundary length (Euclidean vs number of cut bonds) bracket the possible 'area' definitions on a lattice.")

R("  (b) transverse Fourier decomposition (exact flat cut, infinite lattice), same mass:")
e2_100, e2_110 = eta_transverse(2, "100", M2_2D, 4096), eta_transverse(2, "110", M2_2D, 4096)
R(f"      2D: eta(1,0) = {e2_100:.5f}, eta(1,1) = {e2_110:.5f}, ratio {e2_110/e2_100:.4f}   [real space: {eta_strip[(1,0)]:.5f}, {eta_strip[(1,1)]:.5f}]")
R(f"          agreement real space vs Fourier: {abs(eta_strip[(1,0)]/e2_100-1)*100:.2f} % and {abs(eta_strip[(1,1)]/e2_110-1)*100:.2f} %")

M2_3D_LIST = [0.0, 1e-2, 1e-1, 1.0]
R("      3D cubic lattice (the substrate of r13/r14):")
R(f"      {'m^2':>7} {'eta(100)':>10} {'eta(110)':>10} {'eta(111)':>10} {'110/100':>8} {'111/100':>8}")
eta3 = {}
for m2 in M2_3D_LIST:
    e = [eta_transverse(3, o, m2, 384) for o in ("100", "110", "111")]
    eta3[m2] = e
    R(f"      {m2:7.2g} {e[0]:10.5f} {e[1]:10.5f} {e[2]:10.5f} {e[1]/e[0]:8.4f} {e[2]/e[0]:8.4f}")
e_conv = eta_transverse(3, "100", 0.0, 768)
R(f"      grid check: eta(100, m=0) with 768^2 transverse points = {e_conv:.5f} (384^2: {eta3[0.0][0]:.5f}); r14 (cubes in a 48^3 box, fit) gave 0.02421")
an110, an111 = eta3[0.0][1] / eta3[0.0][0], eta3[0.0][2] / eta3[0.0][0]
R(f"  => The area coefficient depends on the orientation of the cut: eta(110)/eta(100) = {an110:.3f}, eta(111)/eta(100) = {an111:.3f} for the massless field.")
R("     The area-law coefficient is set at the lattice scale, so this anisotropy does NOT fade at large distances: it is a property of every macroscopic horizon.")
G3 = {o: 1 / (4 * v) for o, v in zip(("100", "110", "111"), eta3[0.0])}
R(f"     Jacobson's G = 1/(4 hbar eta) per scalar species: G(100) = {G3['100']:.2f}, G(110) = {G3['110']:.2f}, G(111) = {G3['111']:.2f} a^2 (spread {100*(max(G3.values())/min(G3.values())-1):.0f} %).")
R("     Consequence for the tensor step: R_kk = 8 pi G(n) T_kk with G depending on the spatial direction n of the horizon normal is not of the form (tensor) x k k for all null k,")
R("     so Einstein's equation does NOT follow; one gets Einstein's equation only if the anisotropy is removed (see the verdict).")

R.section("J2. Does eta depend on what the field is? (Jacobson needs one universal constant)")
for m2 in M2_3D_LIST:
    R(f"    3D (100), m^2 = {m2:5.2g} (m = {math.sqrt(m2):.2f}/a): eta = {eta3[m2][0]:.5f}  ({100*(eta3[m2][0]/eta3[0.0][0]-1):+.1f} % vs massless)")
R("  => a field lighter than ~0.1/a changes eta by a few per cent; a heavy field (m ~ 1/a) carries much less entanglement.  In the continuum this is the known")
R("     renormalisation of 1/G by matter (Susskind-Uglum, Jacobson 1994): the induced G depends on the masses and on the number of species; it is a constant only after")
R("     all fields are fixed.  A local change of a mass (e.g. a scalar condensate) would change G locally: a scalar-tensor theory, not GR (EGJ found the same for f(R)).")

R.section("J3. Shape: a wavy cut.  Does the entropy follow the local area law along a curved horizon?")
R(f"  2D torus {N_T} x {N_T}, m^2 = {M2_2D}; band {{y0 + f(x) <= y < y0 + N/2 + f(x)}} with f(x) = round(h sin(2 pi x / N)), both boundaries wavy.")
R("  Predictions for delta S = S(h) - S(0):  (A) eta(1,0) x change of Euclidean length of the smooth curve;  (B) integral of eta(theta) ds along the smooth curve,")
R("  with eta(theta) interpolated from the J1(a) strips (smooth in theta);  (C) eta(1,0) x change in the number of cut bonds of the pixelated boundary.")
th_tab = np.array([math.atan2(q, p) for (p, q) in eta_strip])
eta_tab = np.array(list(eta_strip.values()))
order = np.argsort(th_tab)
th_tab, eta_tab = th_tab[order], eta_tab[order]


def eta_theta(th):
    th = np.abs(np.arctan(np.tan(th)))            # fold to [0, pi/2]
    th = np.where(th > np.pi / 4, np.pi / 2 - th, th)   # square-lattice symmetry
    return np.interp(th, th_tab, eta_tab)


wav = []
s_flat = None
xs = np.linspace(0, N_T, 20001)
for h in [0, 1, 2, 3, 4, 5, 6, 8]:
    f = np.round(h * np.sin(2 * np.pi * np.arange(N_T) / N_T)).astype(int)
    y0 = N_T // 4
    rel = (YY - y0 - f[:, None]) % N_T
    mask = rel < N_T // 2
    s = region_entropy(N_T, CX, CP, mask)
    if h == 0:
        s_flat = s
    # smooth curve: y = h sin(2 pi x / N)
    dydx = h * 2 * np.pi / N_T * np.cos(2 * np.pi * xs / N_T)
    ds = np.sqrt(1 + dydx ** 2)
    length = np.trapezoid(ds, xs)
    th = np.arctan(dydx)
    eint = np.trapezoid(eta_theta(th) * ds, xs)
    bonds = N_T + np.sum(np.abs(np.diff(np.append(f, f[0]))))
    wav.append((h, s, length, eint, bonds))
R(f"      {'h':>3} {'max slope':>9} {'delta S':>9} {'(A) eta0 dL':>12} {'(B) int eta ds':>15} {'(C) eta0 dBonds':>16} {'dS/(B)':>7} {'dS/(C)':>7}")
wav_rows = []
for h, s, length, eint, bonds in wav:
    dS = s - s_flat
    pa = 2 * eta_strip[(1, 0)] * (length - N_T)
    pb = 2 * (eint - eta_strip[(1, 0)] * N_T)
    pc = 2 * eta_strip[(1, 0)] * (bonds - N_T)
    wav_rows.append((h, dS, pa, pb, pc))
    rb = dS / pb if pb else float("nan")
    rc = dS / pc if pc else float("nan")
    R(f"      {h:3d} {h*2*math.pi/N_T:9.3f} {dS:9.4f} {pa:12.4f} {pb:15.4f} {pc:16.4f} {rb:7.3f} {rc:7.3f}")
R("  (the factor 2 counts the two boundaries.  The smooth-curve length change (A) is second order in the slope, like the shear term -sigma^2 in Raychaudhuri.)")
steps = np.array([r[4] / (2 * eta_strip[(1, 0)]) for r in wav_rows[1:]])          # extra cut bonds (both boundaries)
dSs = np.array([r[1] for r in wav_rows[1:]])
STEP_W = float(np.sum(dSs[:4] * steps[:4]) / np.sum(steps[:4] ** 2)) / (2 * eta_strip[(1, 0)])   # two boundaries, each with steps extra bonds
R(f"  => delta S is LINEAR in h, not quadratic: the computed delta S grows by {dSs[0]:.3f} per unit of h, while the smooth length change grows as h^2.")
R(f"     Each extra step of the pixelated cut carries {STEP_W:.3f} of the entropy of one axis-aligned cut bond (fit to h = 1-4; ratio dS/(C) = 0.49-0.53 for all h).")
R("     So near a lattice plane the entropy per length has a CUSP, eta(theta) ~ eta(0) (cos theta + w |sin theta|), first order in the tilt, like the surface tension of")
R(f"     a crystal at a facet (Wulff construction).  Check of this one-parameter form against the strips: w = {STEP_W:.3f} predicts eta(theta)/eta(0) = " + ", ".join(
    f"{math.cos(t) + STEP_W*abs(math.sin(t)):.3f}" for t in (math.atan2(1,3), math.atan2(1,2), math.pi/4)) + " at 18.4, 26.6, 45 deg; measured " + ", ".join(
    f"{eta_strip[k]/eta_strip[(1,0)]:.3f}" for k in ((3,1),(2,1),(1,1))) + ".")

R.section("J4. Non-equilibrium version (Eling, Guedens & Jacobson 2006): the horizon's shear viscosity and eta_shear / s")
R("  EGJ: dS = dQ/T + d_iS.  Keeping -sigma_ab sigma^ab in Raychaudhuri, the extra area loss is matched by internal entropy production of a viscous horizon with")
R("  eta_shear = T alpha / 2  (alpha = entropy per area, T = hbar kappa / 2 pi, kappa = 1 for the unit-normalised boost) = hbar alpha / 4 pi = 1/(16 pi G)  [gr-qc/0602001].")
R("  So eta_shear / s = eta_shear / alpha = T / 2 = 1 / 4 pi exactly, for ANY alpha:  the ratio does not test the area coefficient at all;")
R("  it tests only (a) the Unruh normalisation of T and (b) that the entropy reacts to the second-order (shear) area change with the same alpha.")
R("  (a) from r47 (1D chain, 110 digits): entropy per unit heat / [2 pi d (1 - d/L)] = 1.011-1.042 (potential heat), 1.056-1.165 (kinetic heat) for d = 1.5-9.5 sites;")
r47_ratios = {"potential": (1.011, 1.042), "kinetic": (1.056, 1.165)}
for kind, (lo, hi) in r47_ratios.items():
    R(f"      lattice T / T_Unruh = 1/ratio = {1/hi:.3f}-{1/lo:.3f} ({kind})  =>  eta_shear / s = {1/hi:.3f}-{1/lo:.3f} x 1/4 pi")
R("      (the ratio grows with distance from the cut: lattice and mass corrections; at the cut itself B_ii/(2 pi x) -> 0.99, i.e. the Unruh value)")
rb_all = [r[1] / r[3] for r in wav_rows if r[3] != 0]
R(f"  (b) from J3: for a horizon lying along a lattice plane a small transverse deformation changes the entropy at FIRST order in its amplitude (w = {STEP_W:.2f} per step),")
R("      whereas Raychaudhuri's shear term changes the area at SECOND order (-sigma^2).  The EGJ entropy production d_iS = (eta_shear/T) sigma^2 then has no lattice counterpart")
R("      of the right form near lattice planes: the 'horizon fluid' of a cubic substrate is not a Newtonian viscous fluid there, and eta_shear / s is not defined by the lattice.")
R(f"      Away from the cusp, using the measured eta(theta) (interpolated), delta S / int eta ds = {min(rb_all):.2f}-{max(rb_all):.2f}: consistent with a local, orientation-dependent area law,")
R("      but the interpolation through the cusp is coarse (4 orientations).")
R("  The medium's OWN eta/s, as a fluid (not the horizon): for a weakly coupled scalar (lambda/4! phi^4), eta = 3033.54 T^3/lambda^2 at leading order")
R("  (Jeon 1995; Moore 2007, arXiv:0706.3692), s = 2 pi^2 T^3 / 45 (free massless boson):")
for lam in (0.1, 1.0, 10.0):
    r = 3033.54 / lam ** 2 / (2 * math.pi ** 2 / 45)
    R(f"      lambda = {lam:5.1f}:  eta/s = {r:12.1f} = {r*4*math.pi:12.1f} x (1/4 pi)")
lam_kss = math.sqrt(3033.54 / (2 * math.pi ** 2 / 45) * 4 * math.pi)
R(f"      eta/s reaches 1/4 pi only at lambda ~ {lam_kss:.0f}, far outside the weak-coupling formula: a weakly coupled substrate is a poor fluid (eta/s >> 1/4 pi),")
R("      while its horizons are 'perfect' fluids (eta/s = 1/4 pi).  The 1/4 pi of the horizon comes from the Unruh temperature + Raychaudhuri, not from the medium's collisions.")

R.section("Verdict (every number is computed above or quoted with its source)")
v = []
v.append(("Clausius half: dQ = T dS with T = 1/2 pi d (r47)", "HOLDS for localised heat on a 1D chain (1-17 %); not for a mass lump in a nearly massless field (r47 R3b)"))
v.append(("Area law: dS = eta dA with a constant eta", f"HOLDS for a given orientation and field content; eta(100) = {eta3[0.0][0]:.4f} per a^2 per massless scalar (r14: 0.0242)"))
v.append(("eta independent of horizon orientation (needed for all null k)", f"FAILS on the cubic lattice: eta(110)/eta(100) = {an110:.3f}, eta(111)/eta(100) = {an111:.3f}; 2D (1,1)/(1,0) = {eta_strip[(1,1)]/eta_strip[(1,0)]:.3f}"))
v.append(("eta independent of the matter (one G)", f"PARTLY: {100*(eta3[0.01][0]/eta3[0.0][0]-1):+.1f} % for m = 0.1/a, {100*(eta3[1.0][0]/eta3[0.0][0]-1):+.0f} % for m = 1/a: G is fixed only once the field content is fixed"))
v.append(("Local area law on curved cuts", f"HOLDS as a local but orientation-dependent law (delta S / int eta(theta) ds = {min(rb_all):.2f}-{max(rb_all):.2f}); a CUSP at lattice planes makes delta S first order in the tilt"))
v.append(("Einstein's equation from the lattice", "NOT DERIVED: the geometric half (Raychaudhuri, a dynamical metric) is assumed, and the anisotropic eta breaks the tensor step"))
v.append(("EGJ shear viscosity, eta_shear/s = 1/4 pi", "IDENTITY of the argument (= T/2 with T = 1/2 pi), not a prediction; with r47's lattice T: (0.86-0.99) x 1/4 pi; near lattice planes the cusp gives O(|sigma|), not O(sigma^2), so no viscosity is defined there"))
v.append(("The medium itself as a fluid has eta/s = 1/4 pi", f"NO at weak coupling (eta/s ~ 6900/lambda^2; needs lambda ~ {lam_kss:.0f})"))
for a, b in v:
    R(f"   {a:66s} -> {b}")
R(f"   runtime {time.time()-T0:.0f} s")
R.save()

# ----------------------------------------------------------------------------------------------------------
# Figure
# ----------------------------------------------------------------------------------------------------------
style(plt)
fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
a = ax[0]
labels = ["(100)", "(110)", "(111)"]
for j, (m2, col) in enumerate([(0.0, S1), (0.1, S2), (1.0, S3)]):
    a.bar(np.arange(3) + (j - 1) * 0.26, eta3[m2], width=0.25, color=col, label=f"m² = {m2:g}")
a.set_xticks(range(3), labels)
a.set_ylabel("entropy per unit area η  (per a², one scalar)")
a.set_title("Cubic lattice: area coefficient by cut orientation")
a.legend()

a = ax[1]
hs = [r[0] for r in wav_rows]
a.plot(hs, [r[1] for r in wav_rows], "o-", color=S1, label="δS computed (real space)")
a.plot(hs, [r[3] for r in wav_rows], "s--", color=S2, label="∫ η(θ) ds  (local area law)")
a.plot(hs, [r[2] for r in wav_rows], "^:", color=S3, label="η(1,0) × δ(Euclidean length)")
a.set_xlabel("amplitude h of the wavy cut (sites)")
a.set_ylabel("δS (nats)")
a.set_title("2D: entropy change of a wavy cut")
a.legend()

a = ax[2]
th = np.linspace(0, np.pi / 4, 50)
a.plot(np.degrees(th_tab[th_tab <= np.pi / 4 + 1e-9]), eta_tab[th_tab <= np.pi / 4 + 1e-9] / eta_strip[(1, 0)], "o-", color=S1, label="η(θ)/η(0)  real-space strips")
a.plot(np.degrees(th), np.cos(th) + STEP_W * np.sin(th), color=S2, ls="--", lw=1.5, label=f"cusp form cos θ + {STEP_W:.2f} sin θ (fit to the wavy cut)")
a.axhline(1, color=MUTED, lw=1, ls=":")
a.set_xlabel("cut direction θ (degrees)")
a.set_ylabel("relative to the axis-aligned cut")
a.set_title("2D: entropy per length vs cut direction")
a.set_ylim(0.98, 1.16)
a.legend(loc="upper left")
fig.tight_layout()
save_fig(fig, NAME, "jacobson")
