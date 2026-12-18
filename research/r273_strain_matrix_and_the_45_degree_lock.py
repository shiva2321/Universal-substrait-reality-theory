"""
r273 / E268 -- Three leptons as the three principal modes of a 3x3 strain/twist matrix: does anything lock the
sqrt(mass) vector at 45 degrees from (1,1,1) (Koide)?

Shivam's idea: a static strain or twist in a 3-D medium is a symmetric 3x3 matrix S with three principal values; take
masses m_k proportional to s_k^2 (energy is quadratic in strain).  Koide Q = sum m / (sum sqrt m)^2 = 2/3 is then
the statement that (s_1, s_2, s_3) makes 45 degrees with (1,1,1).

Parts
  A  exact identity: the eigenvalues of ANY real symmetric 3x3 matrix have the Brannen/circulant form
     s_k = sbar [1 + u cos(phi + 2 pi k/3)], with u^2 = 6 |dev S|^2 / (tr S)^2 and phi = the Lode angle.  So the
     'circulant' structure needs no Z3 symmetry; the whole content of Koide is u^2 = 2 <=> |dev S|^2 = (tr S)^2 / 3.
  B  isotropic energy functionals: the Lode angle enters only through r = tr(dev S^3), LINEAR for all terms up to degree 5,
     so a minimum is always axisymmetric (two equal eigenvalues = two equal masses).  Three distinct values need a
     degree-6 term (r^2), and then the Lode angle and the ratio |dev|^2/(tr)^2 are free functions of the couplings.
     Random-coupling scan (exact grid minimisation) measures how often 45 degrees comes out.
  C  other candidate 'locks': bulk/shear energy equipartition (Poisson ratio), Cauchy relation, plane stress fit
     (closed form), two equal sources at the magic angle (electron massless limit).
  D  random-matrix census: fraction of random real symmetric matrices that give a lepton-like triple.

Run: OMP_NUM_THREADS=1 python3 research/r273_strain_matrix_and_the_45_degree_lock.py    (~1-2 min)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import m_e_MeV, m_mu_MeV, m_tau_MeV  # noqa: E402

NAME = "r273_strain_matrix_and_the_45_degree_lock"
R = Report(NAME)
rng = np.random.default_rng(273)
M = np.array([m_e_MeV[0], m_mu_MeV[0], m_tau_MeV[0]])
SIG = np.array([m_e_MeV[1], m_mu_MeV[1], m_tau_MeV[1]])


def Qabs(s):
    s = np.abs(np.asarray(s, float))
    return (s ** 2).sum(-1) / s.sum(-1) ** 2


def lode(s):
    """sbar, u^2, cos(3 phi), phi in [0, pi/3] for eigenvalue triples s (last axis 3)."""
    s = np.asarray(s, float)
    p = s.sum(-1)
    d = s - p[..., None] / 3
    q = (d ** 2).sum(-1)
    rho = np.sqrt(2 * q / 3)
    det = d[..., 0] * d[..., 1] * d[..., 2]
    with np.errstate(divide="ignore", invalid="ignore"):
        c3 = np.clip(4 * det / rho ** 3, -1, 1)
    return p / 3, 6 * q / p ** 2, c3, np.arccos(c3) / 3


# =============================================================================================================
R.section("A. Any real symmetric 3x3 matrix is a Brannen/circulant triple (no Z3 needed); Koide = 45 degrees")
N = 20000
mats = rng.normal(size=(N, 3, 3))
mats = (mats + mats.transpose(0, 2, 1)) / 2
ev = np.linalg.eigvalsh(mats)
sbar, u2, c3, phi = lode(ev)
# rebuild eigenvalues from (sbar, u, phi) and compare as sorted sets
rec = np.empty_like(ev)
rho = np.sqrt((2 / 3) * ((ev - sbar[:, None]) ** 2).sum(1))      # positive amplitude of the traceless part
for k in range(3):
    rec[:, k] = sbar + rho * np.cos(phi + 2 * np.pi * k / 3)
err = np.abs(np.sort(rec, axis=1) - ev).max()
R(f"  20000 random symmetric matrices: max |rebuilt - exact eigenvalues| = {err:.1e}   (u^2 = 6 |dev|^2/(tr S)^2, phi = Lode angle)")
R("  -> the circulant parametrisation is an identity: it holds for every strain matrix.  Koide is the single extra condition u^2 = 2.")
R("")
s_lep = np.sqrt(M)
sbar_l, u2_l, c3_l, phi_l = lode(s_lep)
draws = M[None, :] + SIG[None, :] * rng.normal(size=(200000, 3))
Qs = Qabs(np.sqrt(draws))
th = np.degrees(np.arccos(np.sqrt(1 / (3 * Qs))))
R(f"  measured leptons: Q = {Qs.mean():.7f} +- {Qs.std():.1e}   angle between sqrt(m) and (1,1,1) = {th.mean():.4f} +- {th.std():.4f} deg")
R(f"  u^2 = {u2_l:.6f}  (needs 2),  |dev S|^2/(tr S)^2 = {u2_l / 6:.6f}  (needs 1/3)")
R(f"  Lode angle of the lepton triple: cos(3 phi) = {c3_l:.4f}, phi = {phi_l:.4f} rad = {np.degrees(phi_l):.2f} deg of the 0..60 deg range")
R("  (0 and 60 deg are the two axisymmetric ends: two equal values.  The leptons sit 21% of the way from one end.)")
R("  electron-like smallness: the smallest sqrt(m) is positive and small only because phi is near pi/12 = 15 deg (E260).")

# =============================================================================================================
R.section("B. Isotropic energy functionals: when can the three principal values differ at all?")
R("  Invariants of S under rotations: p = tr S, q = |dev S|^2, r = tr (dev S)^3.  With s_k = p/3 + rho cos(phi + 2 pi k/3):")
R("  q = 3 rho^2/2,  r = (3/4) rho^3 cos(3 phi) =: (3/4) rho^3 c.   Terms up to degree 5 containing r: r, p r, p^2 r, q r  -> all LINEAR in c.")
R("  A function linear in c on [-1, 1] is minimised at c = +-1 (a boundary) -> phi = 0 or pi/3 -> two equal principal values")
R("  -> two equal masses.  Only r^2 (degree 6) makes c* interior, c* = -L/(2 t (9/16) rho^6).  Verified below by exact grid minimisation.")

NP, NR = 241, 121
P = np.linspace(-3, 3, NP)[:, None]
RHO = np.linspace(0, 3, NR)[None, :]
Q_ = 1.5 * RHO ** 2
R3 = 0.75 * RHO ** 3


def minimise(co, sextic):
    a, b, c1, c2, c3_, d, e, f, g = co[:9]
    F0 = a * P ** 2 + b * Q_ + c1 * P ** 3 + c2 * P * Q_ + d * P ** 4 + e * P ** 2 * Q_ + f * Q_ ** 2
    L = (c3_ + g * P) * R3
    if sextic:
        t, w1, w2, w3, w4 = co[9:14]
        F0 = F0 + w1 * P ** 6 + w2 * P ** 4 * Q_ + w3 * P ** 2 * Q_ ** 2 + w4 * Q_ ** 3
        Qc = t * R3 ** 2
    else:
        Qc = np.zeros_like(L)
    with np.errstate(divide="ignore", invalid="ignore"):
        cstar = np.where(Qc > 1e-14, np.clip(-L / (2 * Qc), -1, 1), -np.sign(L))
    cstar = np.where(np.isfinite(cstar), cstar, 1.0)
    F = F0 + L * cstar + Qc * cstar ** 2
    i = np.unravel_index(np.argmin(F), F.shape)
    return P[i[0], 0], RHO[0, i[1]], cstar[i], F[i]


def sample(sextic):
    a, b, c1, c2, c3_, g = rng.uniform(-1, 1, 6)
    d, f = rng.uniform(0.2, 1, 2)
    e = 2 * math.sqrt(d * f) * rng.uniform(-1, 1)
    co = [a, b, c1, c2, c3_, d, e, f, g]
    if sextic:
        co += list(rng.uniform(0.05, 1, 5))
    return co


stats = {}
for label, sextic in (("degree <= 4 (all invariants, no r^2)", False), ("degree <= 6 (adds r^2, p^6, ...)", True)):
    nsamp = 3000 if not sextic else 30000
    cs, qs, ratios, rhos, u2s = [], [], [], [], []
    nontriv = 0
    n_iso = 0
    for _ in range(nsamp):
        co = sample(sextic)
        p, rho, cst, Fm = minimise(co, sextic)
        if abs(p) + rho < 0.06 or abs(p) < 0.03:
            continue
        nontriv += 1
        if rho < 0.04:
            n_iso += 1          # all three principal values equal (pure hydrostatic): three equal masses
            continue
        phi_ = math.acos(max(-1, min(1, cst))) / 3
        s_ = p / 3 + rho * np.cos(phi_ + 2 * np.pi * np.arange(3) / 3)
        cs.append(cst)
        qs.append(Qabs(s_))
        srt = np.sort(np.abs(s_))
        ratios.append((srt[0] / srt[2], srt[1] / srt[2]))
    cs = np.array(cs)
    qs = np.array(qs)
    ratios = np.array(ratios)
    n_ax = int(np.sum(np.abs(cs) > 0.999))
    n_int = len(cs) - n_ax
    stats[label] = (cs, qs, ratios, nontriv, nsamp)
    R(f"  {label}: {nsamp} random couplings, {nontriv} with a non-trivial minimum")
    R(f"      three equal values (hydrostatic): {100 * n_iso / nontriv:.1f}%   two equal values (axisymmetric, |cos 3phi| > 0.999): "
      f"{100 * n_ax / nontriv:.1f}%   three distinct values: {100 * n_int / nontriv:.1f}%")
    if sextic:
        inter = np.abs(cs) <= 0.999
        qi, ri = qs[inter], ratios[inter]
        win = np.abs(qi - 2 / 3) < 0.01
        R(f"      among the {inter.sum()} three-distinct minima: Q within 0.01 of 2/3 for {100 * win.mean():.2f}%  "
          f"-> a +-5.1e-6 window is ~{win.mean() * 5.1e-6 / 0.01:.1e} of them")
        lep = (ri[:, 0] > 0.005) & (ri[:, 0] < 0.05) & (ri[:, 1] > 0.15) & (ri[:, 1] < 0.35)
        R(f"      lepton-like hierarchy (s_min/s_max 0.005-0.05, s_mid/s_max 0.15-0.35): {100 * lep.mean():.2f}% of them")
        R(f"      lepton-like AND Q within 0.01 of 2/3: {100 * (lep & win).mean():.3f}%; "
          f"given the hierarchy, a +-5.1e-6 Koide window is ~{(lep & win).sum() / max(lep.sum(), 1) * 5.1e-6 / 0.01:.1e}")
R("  -> an isotropic medium energy of degree <= 5 gives only hydrostatic or axisymmetric triples (1 or 2 distinct masses).")
R("     Three distinct masses need the degree-6 r^2 term, and then the Lode angle and u^2 are set by coupling ratios (no 45 degree point).")

# =============================================================================================================
R.section("C. Other candidate 'locks'")
R("C1. Bulk/shear energy split.  W = (K/2)(tr eps)^2 + mu |dev eps|^2.  With the Koide ratio |dev|^2 = (tr)^2/3:")
R("     W_bulk / W_shear = 3K / (2 mu).  Equal split <=> K = 2 mu/3 <=> Poisson ratio nu = (3K - 2mu)/(2(3K + mu)) = 0.")
for nu, name in ((0.0, "nu = 0 (equal split, cork-like)"), (0.25, "nu = 1/4 (Cauchy relation, central forces)"), (1 / 3, "nu = 1/3"), (0.5, "nu = 1/2 (incompressible)")):
    ratio_KM = 2 * (1 + nu) / (3 * (1 - 2 * nu)) if nu < 0.5 else float("inf")
    R(f"       {name:42s} K/mu = {ratio_KM:6.3f}   W_bulk/W_shear = {1.5 * ratio_KM:6.3f}")
R("     So equipartition would be a statement about the medium's Poisson ratio, not an automatic lock: a second assumption that")
R("     the strain TRIPLE (not just its energy) is at that split.  And nu = 0 is not special for gravity's medium (E55-E60 do not fix it).")

R("")
R("C2. Plane-stress reading (two principal stresses, the third zero), eps = (s1 - nu s2, s2 - nu s1, -nu (s1+s2)), m ~ eps^2.")
R("     Closed form for the assignment eps1:eps2:eps3 = 1 : r21 : r31 gives nu = -r31/(1 + r21 - r31), s2/s1 = (r21+nu)/(1+r21 nu).")
t = np.sqrt(M[::-1] / M[2])        # tau, mu, e relative amplitudes: 1, 0.2438, 0.0170
labels = ("tau", "mu", "e")
import itertools  # noqa: E402
rows = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=2):
        tt = t[list(perm)]
        r21 = sg[0] * tt[1] / tt[0]
        r31 = sg[1] * tt[2] / tt[0]
        den = 1 + r21 - r31
        if abs(den) < 1e-9:
            continue
        nu = -r31 / den
        den2 = 1 + r21 * nu
        if abs(den2) < 1e-9:
            continue
        rho_ = (r21 + nu) / den2
        if -1 < nu < 0.5:
            rows.append((nu, rho_, perm, sg))
R("     (every solution with -1 < nu < 1/2; 3 masses from 3 numbers (scale, s2/s1, nu): always solvable, so only 'niceness' counts)")
for nu, rho_, perm, sg in sorted(rows):
    order = "/".join(labels[i] for i in perm)
    R(f"       eps1/eps2/eps3 = {order:10s} signs ({sg[0]:+d},{sg[1]:+d}):  nu = {nu:+.4f}   s2/s1 = {rho_:+.4f}")
nice = sorted({f / n for n in range(1, 9) for f in range(-n, n // 2 + 1) if -1 < f / n < 0.5})
best = None
for nu, rho_, perm, sg in rows:
    for val, nm in ((nu, "nu"), (rho_, "s2/s1")):
        k = min(nice, key=lambda x: abs(x - val))
        if abs(k - val) > 1e-12 and (best is None or abs(k - val) < best[0]):
            best = (abs(k - val), nm, val, k)
R(f"     nearest 'nice' fraction (denominator <= 8) over all solutions: {best[1]} = {best[2]:+.4f} vs {best[3]:+.4f} "
  f"(miss {best[0]:.4f}; the masses fix nu to ~1e-4) -> no nice value emerges.")

R("")
R("C3. Two equal axisymmetric sources (strength A) whose axes meet at angle theta: eigenvalues 0, A(1 +- cos theta).")
R("     Q = (1 + cos^2 theta)/2 = 1 - sin^2(theta)/2.   Q = 2/3 <=> cos theta = 1/sqrt 3 (the magic angle:")
R("     cube axis vs body diagonal).  Then m_mu/m_tau = ((1-cos)/(1+cos))^2 = (2 - sqrt 3)^2 = 0.0718 and m_e = 0 (E260 limit).")
cth = 1 / math.sqrt(3)
A = 1.0
for cc in (0.0, 0.0273):
    s = np.array([cc, cc + A * (1 - cth), cc + A * (1 + cth)])
    R(f"     with an isotropic offset c = {cc:.4f}: sqrt(m) ~ {np.round(s, 4)},  Q = {Qabs(s):.4f},  s_mid/s_max = {s[1] / s[2]:.4f}"
      f"  (data: Q = 0.6667, 0.2438, s_min/s_max = 0.0170)")
R("     -> giving the electron its mass by an isotropic offset moves Q to 0.64 and the muon ratio to 0.28: the magic-angle")
R("        configuration is the electron-massless limit, not the leptons (the 17% muon miss of E260 again).")

# =============================================================================================================
R.section("D. Random-matrix census: how often does a random strain matrix give lepton-like masses?")
NN = 4_000_000
mm = rng.normal(size=(NN, 3, 3))
mm = (mm + mm.transpose(0, 2, 1)) / 2
ev = np.sort(np.abs(np.linalg.eigvalsh(mm)), axis=1)
qq = Qabs(ev)
r1 = ev[:, 0] / ev[:, 2]
r2 = ev[:, 1] / ev[:, 2]
hier = (r1 > 0.005) & (r1 < 0.05) & (r2 > 0.15) & (r2 < 0.35)
koide = np.abs(qq - 2 / 3) < 0.01
R(f"  {NN:,} Gaussian symmetric matrices, masses = eigenvalues squared (signs ignored):")
R(f"    Q within 0.01 of 2/3:                         {100 * koide.mean():.3f}%   -> +-5.1e-6 window ~ {koide.mean() * 5.1e-6 / 0.01:.1e}")
R(f"    lepton-like hierarchy (0.005-0.05, 0.15-0.35): {100 * hier.mean():.3f}%")
R(f"    both:                                          {100 * (hier & koide).mean():.4f}%")
R(f"    electron-like smallness alone (s_min/s_max < 0.017): {100 * (r1 < 0.017).mean():.2f}%")
R(f"    given the lepton-like hierarchy, a +-5.1e-6 window around Q = 2/3 holds ~{(hier & koide).sum() / hier.sum() * 5.1e-6 / 0.01:.1e} of the cases")
R("  -> a strain triple makes ordinary hierarchies at the percent level; the 45 degrees is a 1e-5 window with no mechanism.")

# ---- figure -----------------------------------------------------------------------------------------------
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
style(plt)
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
a = ax[0]
for (label, (cs, qs, rt, nt, ns)), col in zip(stats.items(), (S2, S1)):
    a.hist(cs, bins=np.linspace(-1, 1, 41), alpha=0.7, color=col, label=label.split(" (")[0])
a.set_xlabel("cos(3 phi) at the minimum  (+-1 = two equal masses)")
a.set_ylabel("random isotropic functionals")
a.set_title("Where the minimum of an isotropic strain energy sits")
a.legend()
b = ax[1]
b.hist(qq[(qq > 0.3) & (qq < 1.001)], bins=80, color=S3, alpha=0.8, density=True)
b.axvline(2 / 3, color=S2, ls="--")
b.axvline(0.6666645, color=S1, ls=":")
b.set_xlabel("Q of |eigenvalues|^2 of random symmetric 3x3")
b.set_ylabel("density")
b.set_title("Koide Q is a point inside a broad distribution")
save_fig(fig, NAME, "lode_angle_and_Q")
R.save()
