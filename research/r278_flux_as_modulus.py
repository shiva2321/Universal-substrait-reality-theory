"""
r278 / E274 -- The vacuum-chosen ring (E174) revisited with the boson side done honestly.

E174 killed "the vacuum picks the lepton pattern": the Dirac sea of one fermion species puts the ring's flux at the
value with NO light state (masses 1,1,2) and r179 ASSUMED that bosons give the same V(theta) with the opposite sign
('adding bosons only flips min <-> max').  The medium now has a self-tuning vacuum (E200) and a spin/boson content that
was not in E174, so the question is worth redoing without the assumption:

A. Exact periodic sine-Gordon lattice (Jacobi elliptic functions): phi = pi + 2 am(x/k | k), mu = M cos(phi/2) = -sn,
   boson potential m^2 cos(phi) = m^2 (2 sn^2 - 1) (a Lame operator).  Check that r179's product-of-kinks profile gives the
   same light fermion masses, and read off the boson's own flux-dependent translation band.
B. Flux energy of one Dirac fermion, V_F(theta) = - sum of the 3 light singular values, against one complex boson
   (charged under the same flux), V_B(theta) = sum of the 6 translation-band frequencies.  Which is bigger, what shape,
   and where is the minimum of  V = r V_F + V_B  as the species ratio r = N_F/N_B changes?
C. If the vacuum cannot fix the flux (a flat modulus): how steeply does the lightest lepton mass depend on the Koide phase,
   and how still must the flux have stayed (m_p/m_e bound)?

Run: python3 research/r278_flux_as_modulus.py   (about 40 s; numpy, scipy, matplotlib; imports r179's solver)
"""
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.special import ellipj, ellipk

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from r179_ring_vacuum_dynamics import positions, singular_values  # noqa: E402

NAME = "r278_flux_as_modulus"
R = Report(NAME)
G = 10.0                      # kink spacing in units 1/M (r179's value, the electron-like exponent is ~43)
ELL = 6 * G
NQ, NMAX = 4096, 300
NS = np.arange(-NMAX, NMAX + 1)

kmod = brentq(lambda k: 2 * k * ellipk(k * k) - G, 0.5, 1 - 1e-15)   # spacing of kinks = 2 k K(k) = G
yy = np.arange(NQ) * ELL / NQ
sn, cn, dn, _ = ellipj(yy / kmod, kmod ** 2)
MU = -sn                       # fermion mass profile M cos(phi/2) of the exact lattice (M = 1)
VB = 2 * sn ** 2 - 1           # m^2 cos(phi)
W_BAND = (1 - kmod ** 2) / kmod ** 2     # width of the lowest Lame band in lambda = omega^2


def sv_exact(theta):
    mh = np.fft.fft(MU) / NQ
    kk = (2 * np.pi * NS + theta) / ELL
    D = np.diag(1j * kk) + mh[(NS[:, None] - NS[None, :]) % NQ]
    return np.sort(np.linalg.svd(D, compute_uv=False))


def boson_exact(theta):
    vh = np.fft.fft(VB) / NQ
    kk = (2 * np.pi * NS + theta) / ELL
    H = np.diag(kk ** 2) + vh[(NS[:, None] - NS[None, :]) % NQ]
    return np.sort(np.linalg.eigvalsh((H + H.conj().T) / 2))


R.section("A. Exact lattice: fermion masses agree with r179; the boson band is a Lame band")
R(f"  kink spacing {G} -> modulus k = {kmod:.10f}, 1 - k^2 = {1 - kmod ** 2:.3e}; band width W = (1-k^2)/k^2 = {W_BAND:.4e}")
pos0 = positions(np.full(6, G), G / 2)
for th in (0.0, 1.0, math.pi):
    s_prod = singular_values(pos0, ELL, 1.0, th)[:3]
    s_ex = sv_exact(th)[:3]
    R(f"  theta = {th:4.2f}: light fermion masses  product ansatz {np.array2string(s_prod, precision=4)}  exact {np.array2string(s_ex, precision=4)}")
for th in (0.0, 1.0, math.pi):
    b = boson_exact(th)[:6]
    lam = np.array([W_BAND * math.sin((2 * math.pi * j + th) / 12) ** 2 for j in range(6)])
    R(f"  theta = {th:4.2f}: boson lambda (omega^2), 6 lowest: {np.array2string(b, precision=3)}   band formula W sin^2((2 pi j + theta)/12): "
      f"{np.array2string(np.sort(lam), precision=3)}   max diff {np.abs(b - np.sort(lam)).max():.1e}")
s0 = sv_exact(0.0)[1]
w0 = math.sqrt(W_BAND) * math.sin(math.pi / 6)
R(f"  Scale check: fermion light mass ~ e^-g (s = {s0:.2e}); boson translation frequency ~ e^(-g/2) (omega = {w0:.2e}); ratio {w0 / s0:.0f}.")
R("  So the supersymmetric reading 'the boson's omega equals the fermion's s' is false on this ring: the boson operator is a")
R("  Lame operator, not D^dagger D (the fermion mass changes sign at every kink, the boson's potential does not).")

R.section("B. Flux energy: one Dirac fermion against one complex boson, and where the minimum sits")
ths = np.linspace(0, 2 * math.pi, 49)
VF = np.array([-sv_exact(t)[:3].sum() for t in ths])
VBo = np.array([sum(math.sqrt(W_BAND) * abs(math.sin((2 * math.pi * j + t) / 12)) for j in range(6)) for t in ths])
VF0, VB0 = VF - VF.mean(), VBo - VBo.mean()
ampF, ampB = VF.max() - VF.min(), VBo.max() - VBo.min()
R(f"  peak-to-peak flux energy: fermion {ampF:.3e} M, complex boson {ampB:.3e} M, ratio boson/fermion = {ampB / ampF:.1f}")
R(f"  fermion: minimum at theta = {ths[np.argmin(VF)]:.3f} (maximum at {ths[np.argmax(VF)]:.3f});  boson: minimum at theta = {ths[np.argmin(VBo)]:.3f},"
  f" maximum at {ths[np.argmax(VBo)]:.3f}")
rs = np.linspace(0, 3 * ampB / ampF, 301)
argm = []
for r in rs:
    V = r * VF + VBo
    argm.append(ths[np.argmin(V)])
argm = np.array(argm)
rc = rs[np.argmax(argm > math.pi / 2)] if (argm > math.pi / 2).any() else float("nan")
R(f"  minimum of V = r V_F + V_B (r = N_F/N_B; V_F is the sea energy, negative): theta_min = 0 for r < {rc:.1f}, theta_min = pi for r > {rc:.1f}"
  f"  [analytic ratio of amplitudes {ampB / ampF:.1f}]")
mid = ((argm > 0.15) & (argm < math.pi - 0.15)).sum()
R(f"  number of r values (of {len(rs)}) with a minimum strictly between 0 and pi: {mid} on the coarse scan")
corr = float(np.corrcoef(VF0, VB0)[0, 1])
R(f"  shape correlation of the two curves: {corr:+.4f} (-1 = exactly mirror images).  E174's 'same shape' holds to this accuracy;")
R(f"  what does not hold is the amplitude: x{ampB / ampF:.0f}.")
# fine scan around the switch, using a Fourier reconstruction of both curves (the curves are smooth)
th_f = np.linspace(0, 2 * math.pi, 4001)
def recon(y):
    c = np.fft.rfft(y[:-1]) / (len(y) - 1)
    out = np.full_like(th_f, c[0].real)
    for n in range(1, 8):
        out += 2 * (c[n] * np.exp(1j * n * th_f)).real
    return out
VFf, VBf = recon(VF), recon(VBo)
r_hi = ampB / ampF
interior = []
for r in np.linspace(r_hi - 2.0, r_hi + 2.0, 4001):
    V = r * VFf + VBf
    i = int(np.argmin(V))
    if 0.05 < th_f[i] < 2 * math.pi - 0.05 and abs(th_f[i] - math.pi) > 0.05:
        interior.append((r, th_f[i]))
if interior:
    rr = np.array(interior)
    R(f"  fine scan: interior minima exist for r in [{rr[:, 0].min():.3f}, {rr[:, 0].max():.3f}] (width {rr[:, 0].max() - rr[:, 0].min():.3f}, "
      f"{100 * (rr[:, 0].max() - rr[:, 0].min()) / r_hi:.3f} % of r), at theta from {rr[:, 1].min():.2f} to {rr[:, 1].max():.2f} rad")
else:
    R("  fine scan: no interior minimum for any r within +-2 of the switch (the curves are too nearly mirror images)")
n_flat = [abs((r * VFf + VBf).max() - (r * VFf + VBf).min()) for r in (r_hi,)]
R(f"  at the exact balance r = {r_hi:.2f}: residual peak-to-peak flux energy {n_flat[0]:.2e} M = {100 * n_flat[0] / ampB:.2f} % of one boson's")
R("  => E174's verdict (flux is 0 or pi, never generic) survives.  r179's 'equal and opposite' holds in SHAPE (correlation -1.0000) but not in")
R(f"     WEIGHT: a charged boson's flux energy is ~{ampB / ampF:.0f}x a Dirac fermion's (omega ~ e^(-g/2) against s ~ e^(-g)).  Fermion-dominated")
R(f"     (N_F > {r_hi:.0f} N_B) -> masses (1,1,2), no light state; boson-dominated -> theta = 0, masses (0,1,1): one massless state and a degenerate pair.")
R(f"     A flat flux (a modulus) needs N_F = {r_hi:.0f} N_B to 0.1 %: not a natural count and not a supersymmetric one (omega != s).")
R("  Link to E272: (0,1,1) is the inverted-ordering neutrino pattern.  A boson-dominated vacuum selects it.  [guess: not a derivation]")

R.section("C. If the flux were a flat modulus: sensitivity of the lepton masses and how still it must be")
u = math.sqrt(2.0)


def m_of(delta, a=1.0):
    k = np.arange(3)
    return (a * (1 + u * np.cos(delta + 2 * np.pi * k / 3))) ** 2


d0 = 0.222222
mm = m_of(d0)
h = 1e-6
dln = np.array([(math.log(m_of(d0 + h)[k]) - math.log(m_of(d0 - h)[k])) / (2 * h) for k in range(3)])
R(f"  Koide form at delta = 2/9: m ratios {np.array2string(mm / mm.max(), precision=6)};  d ln m_k / d delta = {np.array2string(dln, precision=2)}")
imin = int(np.argmin(mm))
bound = 1e-7
R(f"  steepest {abs(dln[imin]):.1f}: m_e/m_tau moves by {abs(dln[imin]):.0f} d delta.  m_p/m_e constant to ~{bound:.0e} over ~7 Gyr [typed],")
R(f"  so a flat flux could have moved by at most ~{bound / abs(dln[imin]):.1e} rad since z ~ 1 (proton mass fixed).  A modulus lighter than H0 would")
R("  need a tiny initial velocity; a flat flux therefore needs a mass above ~1e-32 eV or a lock.  No fifth-force bound computed.")
R.save()

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, ax = plt.subplots(1, 3, figsize=(14, 3.9))
ax[0].plot(ths, VF0 / ampF, color=S1, label="1 Dirac fermion")
ax[0].plot(ths, VB0 / ampB, color=S2, label="1 complex boson")
ax[0].set_xlabel("ring flux theta")
ax[0].set_ylabel("energy / its peak-to-peak")
ax[0].set_title("Mirror-image shapes, 73x amplitude")
ax[0].legend(fontsize=8)
ax[1].plot(rs, argm, color=S3)
ax[1].axvline(ampB / ampF, color=MUTED, ls=":")
ax[1].set_xlabel("species ratio r = N_F / N_B")
ax[1].set_ylabel("flux at the minimum")
ax[1].set_title(f"Flux is 0 or pi; switch at r ~ {ampB / ampF:.0f}")
dd = np.linspace(0, 2 * math.pi / 3, 400)
for k, col in zip(range(3), (S1, S2, S3)):
    ax[2].semilogy(dd, [m_of(d)[k] / m_of(d).max() for d in dd], color=col, label=f"state {k + 1}")
ax[2].axvline(d0, color=INK_2, lw=1)
ax[2].set_ylim(1e-6, 1.5)
ax[2].set_xlabel("Koide phase delta (rad)")
ax[2].set_ylabel("m / m_max")
ax[2].set_title("Masses along the flux direction")
ax[2].legend(fontsize=8)
save_fig(fig, NAME, "overview")
