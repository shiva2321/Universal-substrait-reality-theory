"""
r286 / E281 -- Does 'equal weight between the common mode and the relative modes' come out of a natural medium
ensemble?  Three folds tied to the vacuum and to each other by springs.

Setup.  Three equivalent sites (the three folds), each tied to a fixed reference (the vacuum) by a spring k0, and to each
other by springs kappa (a triangle).  Normal modes of the 3x3 stiffness matrix K = k0 I + kappa (3 I - J):
    singlet (common mode)         omega_0^2 = k0,
    doublet (relative modes, x2)  omega_1^2 = k0 + 3 kappa.
Koide is u^2 = 2 D/S with S = power in the singlet, D = total power in the doublet (r285, F3).  Four states of the cluster:
    zero point  (each mode in its ground state):   power ~ 1/omega,  u^2 = 4 omega_0/omega_1 = 4/sqrt(1+3 rho)
    thermal     (equal energy kT per mode):        power ~ 1/omega^2, u^2 = 4/(1+3 rho)
    equal quanta in both doublet modes             same as zero point
    one quantum each in singlet and one circular doublet mode (a chiral state):  u^2 = 2 omega_0/omega_1
with rho = kappa/k0.  Part A solves for rho, part B checks the n-site generalisation, part C runs a Monte Carlo that shows what
the ensemble statement does and does not give for ONE realised triple, part D lists the verdict.

Run: python3 research/r286_equal_springs_ensembles.py      (a few seconds)
"""
import math
import os
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r286_equal_springs_ensembles"
R = Report(NAME)
rng = np.random.default_rng(286)

R.section("A. The cluster: exact formulas and where u^2 = 2")
rho = sp.symbols("rho", positive=True)
w0 = 1
w1 = sp.sqrt(1 + 3 * rho)
u2_zp = sp.simplify(4 * w0 / w1)
u2_th = sp.simplify(4 * w0 ** 2 / w1 ** 2)
u2_chiral = sp.simplify(2 * w0 / w1)
R(f"  zero point (also equal quanta in each mode): u^2(rho) = {u2_zp};  solves u^2 = 2 at rho = {sp.solve(sp.Eq(u2_zp, 2), rho)}")
R(f"  thermal (equal energy kT per mode)        : u^2(rho) = {u2_th};  solves u^2 = 2 at rho = {sp.solve(sp.Eq(u2_th, 2), rho)}")
R(f"  chiral one-quantum-each                   : u^2(rho) = {u2_chiral};  equals 2 only at rho = 0 (kappa = 0, independent oscillators; the solver restricted to rho > 0 returns none)")
R("  rho = kappa/k0: the zero-point route needs the bond spring EQUAL to the spring that ties a fold to the vacuum.")
R("  Equal springs everywhere is a complete graph on four nodes (the three folds + the vacuum node), i.e. a regular tetrahedron:")
R("  with the vacuum node held fixed the 3x3 stiffness matrix is 4 I - J (eigenvalues 1, 4, 4 in units of the spring).")

# numeric check with explicit matrices
def cluster(rho_):
    K = np.eye(3) + rho_ * (3 * np.eye(3) - np.ones((3, 3)))
    w2, V = np.linalg.eigh(K)
    return K, w2, V


def D_over_S(state, rho_):
    K, w2, V = cluster(rho_)
    # orthonormal singlet = (1,1,1)/sqrt3
    sing = np.ones(3) / math.sqrt(3)
    amp = {"zp": 1 / np.sqrt(w2), "th": 1 / w2}[state]
    var_modes = amp  # variance per eigenmode
    # variance of the singlet coordinate and total variance
    S = float(sum(var_modes[i] * (V[:, i] @ sing) ** 2 for i in range(3)))
    tot = float(var_modes.sum())
    return (tot - S) / S


for rho_ in (0.0, 1 / 3, 1.0, 3.0):
    R(f"  rho = {rho_:6.3f}:  zero point u^2 = {2 * D_over_S('zp', rho_):.6f} (formula {float(u2_zp.subs(rho, rho_)):.6f}); "
      f"thermal u^2 = {2 * D_over_S('th', rho_):.6f} (formula {float(u2_th.subs(rho, rho_)):.6f})")

R.section("B. n sites tied to one fixed vacuum node: where does 'singlet power = doublet power' hold?")
R("  n folds, bond spring kappa between every pair, vacuum spring k0 each.  Singlet omega_0^2 = k0; the other n-1 modes omega_1^2 = k0 + n kappa.")
R("  Zero-point power ratio D/S = (n-1) omega_0/omega_1 = (n-1)/sqrt(1 + n rho).  D = S needs (n-1)^2 = 1 + n rho, i.e. rho = n - 2.")
for n in range(2, 8):
    R(f"    n = {n}: rho = {n - 2}   ({'equal springs' if n == 3 else ''})")
R("  So 'all springs equal' picks out n = 3 and no other cluster size.  It is one equation among small integers (n, rho): the chance a")
R("  random small integer pair satisfies a relation of this kind is of order 10-20 %, so the n = 3 match is a curiosity, not evidence.")

R.section("C. One realised triple versus the ensemble (Monte Carlo, rho = 1 zero point, 1e7 samples in 5 blocks)")
K, w2, V = cluster(1.0)
cov = V @ np.diag(1 / np.sqrt(w2)) @ V.T      # zero-point covariance (hbar/2M = 1), proportional to K^{-1/2}
L = np.linalg.cholesky(cov)
blocks = []
u2_all = []
for b in range(5):
    X = (L @ rng.standard_normal((3, 2_000_000))).T
    S_pow = (X.sum(axis=1) ** 2) / 3.0
    tot = (X ** 2).sum(axis=1)
    blocks.append(2 * (tot.mean() - S_pow.mean()) / S_pow.mean())
    u2_all.append(2 * (tot - S_pow) / S_pow)
u2_samp = np.concatenate(u2_all)
blocks = np.array(blocks)
R(f"  ensemble u^2 = 2 (D_mean - S_mean)/S_mean per block of 2e6: {np.array2string(blocks, precision=4)}  mean {blocks.mean():.4f} +- {blocks.std(ddof=1) / math.sqrt(5):.4f}  (exact: 2)")
q16, q50, q84 = np.percentile(u2_samp, [16, 50, 84])
R(f"  single samples: u^2 has median {q50:.2f}, 16-84 % range {q16:.2f} to {q84:.2f} (heavy upper tail: the singlet power can be near zero)")
win = np.mean(np.abs(u2_samp - 2) < 1.5e-5)
R(f"  fraction of samples with |u^2 - 2| < 1.5e-5 (the measured precision): {win:.1e}")
R("  => the equal-springs ensemble gives Koide ON AVERAGE (of the powers).  A particular triple is a random draw (F-distributed), so the")
R("     measured u^2 = 1.999987 is not what the ensemble predicts for one realisation; it would need the radial amplitudes frozen")
R("     (a deterministic state), not fluctuating.")

R.section("D. A deterministic state with the same property: equal quanta, circular doublet")
R("  A classical normal-mode state with n quanta in the singlet and n in ONE circular doublet mode (x_j = C + B cos(2 pi j/3 + phase)):")
R("  energies E_0 = (3/2) M omega_0^2 C^2, E_1 = (3/4) M omega_1^2 B^2, E_k/omega_k equal.  Then B^2/C^2 = 2 omega_0/omega_1, so")
R("  u^2 = B^2/C^2 = 2 only when omega_0 = omega_1 (kappa = 0, three independent oscillators); the phase is a free angle (delta).")
R("  Equivalent statement at kappa = 0: the energy of the common mode equals the energy of the circular relative mode (50:50).  For")
R("  comparison a rolling hoop has E_translation = E_rotation exactly (I = M R^2), the same 50:50 sharing; equipartition over the")
R("  three real modes would share 1/3 : 2/3 (u^2 = 4, one heavy lepton, Q = 1).")

R.section("E. Verdict")
R("  1. A natural ensemble DOES give Koide's equal weight, exactly, at a natural parameter: zero-point fluctuations of three folds tied to")
R("     the vacuum and to each other by springs of EQUAL strength (4 nodes, tetrahedron, vacuum fixed).  That is one coupling ratio equal")
R("     to 1, not 16 bits of tuning.  Two other states (chiral one-quantum-each at kappa = 0; thermal at kappa = k0/3) also give u^2 = 2.")
R(f"  2. But the statement is about an AVERAGE.  A realised triple scatters (16-84 % range of u^2 {q16:.1f} to {q84:.0f}), so the measured 1.5e-5")
R("     match is not predicted; a frozen deterministic state is needed, and then the equality is again a coupling relation.")
R("  3. The symmetric state is democratic (all three roots equal); the hierarchy needs the phase delta and a symmetry-breaking")
R("     choice, which nothing here fixes.  The phase stays an input.")
R("  4. The accounting is in E283: several families give u^2 = 2 at a 'natural' ratio, which a census shows is common, not evidence.")
R.save()

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
ax = axs[0]
rr = np.linspace(0, 4, 400)
ax.plot(rr, [float(u2_zp.subs(rho, r)) for r in rr], color=S1, label="zero point: 4/sqrt(1+3 rho)")
ax.plot(rr, [float(u2_th.subs(rho, r)) for r in rr], color=S2, label="thermal: 4/(1+3 rho)")
ax.plot(rr, [float(u2_chiral.subs(rho, r)) for r in rr], color=S3, label="chiral 1+1: 2/sqrt(1+3 rho)")
ax.axhline(2, color=MUTED, ls="--")
ax.axvline(1, color=S1, ls=":")
ax.axvline(1 / 3, color=S2, ls=":")
ax.set_xlabel("rho = bond spring / vacuum spring")
ax.set_ylabel("u^2 (Koide: 2)")
ax.set_ylim(0, 4.2)
ax.set_title("Where u^2 = 2 sits in the cluster")
ax.legend(fontsize=8)
ax = axs[1]
ax.hist(np.clip(u2_samp, 0, 12), bins=120, color=S1, alpha=0.8, density=True)
ax.axvline(2, color=S2, ls="--", label="Koide u^2 = 2")
ax.set_xlabel("u^2 of one realised triple (zero point, rho = 1)")
ax.set_ylabel("density")
ax.set_title("Ensemble average is exactly 2, one draw is not")
ax.legend(fontsize=8)
save_fig(fig, NAME, "overview")
