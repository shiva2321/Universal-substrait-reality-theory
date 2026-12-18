"""
r271 / E266 -- Census: how much does each mass mechanism class actually explain?

For each class of lepton-mass mechanism we ask: with its OWN natural freedoms (O(1) coefficients between 1/3 and 3,
loop factors up to the strong-coupling limit, integer charges up to 6, ...), what fraction of random mass triples
(ln m_i uniform over the lepton spread, 8.15) can it accommodate?  A mechanism that accommodates ~100 % of random
triples explains nothing; its "explanatory bits" = -log2 of that fraction.  Classes:

  R  radiative ladder: m_tau at tree level, m_mu at 1 loop, m_e at 2 loops, one loop factor eps <= 1/(4 pi) (g^2 <= 4 pi)
  F  Froggatt-Nielsen ladder: m_mu = c1 eps^a, m_e = c2 eps^b, integers 1 <= a < b <= 6, eps in [0.02, 0.4]
  C  circulant-square, u free:  accommodates a triple if its circulant amplitude ratio u lies in [0.3, 3] (natural O(1))
  K  circulant-square with u = sqrt 2 imposed (Koide), delta free
  K' Koide AND delta equal to a 'simple' phase (E260 part E)
  Z  even Z3 fold ring, any hopping and flux (E173): accommodates iff m_tau^2 / sum m^2 <= 2/3
  U  uneven ring (E172): 7 inputs, 2 ratios: accommodates everything with gaps within a few decay lengths
  S  scale-only (texture/clock coupling, E262): accommodates nothing about ratios (ratios must be inputs)
and checks that the real leptons are accommodated by each.

Run: python3 research/r271_mechanism_census_natural_freedom.py   (about 40 s)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import m_e_MeV, m_mu_MeV, m_tau_MeV  # noqa: E402

NAME = "r271_mechanism_census_natural_freedom"
LEP = np.array([m_e_MeV[0], m_mu_MeV[0], m_tau_MeV[0]])
W = math.log(LEP[2] / LEP[0])
C_LO, C_HI = 1 / 3, 3.0


def accommodates_R(re, rmu):
    """m_mu/m_tau = c1 eps, m_e/m_tau = c2 eps^2, c in [1/3,3], eps <= 1/(4 pi) = 0.0796 (g^2 <= 4 pi)."""
    # eps must lie in [rmu/3, rmu*3] and <= 0.0796; then c2 = re/eps^2 in [1/3, 3]
    eps_lo = np.maximum(rmu / C_HI, np.sqrt(re / C_HI))
    eps_hi = np.minimum(np.minimum(rmu / C_LO, np.sqrt(re / C_LO)), 1 / (4 * math.pi))
    return eps_lo <= eps_hi


def accommodates_F(re, rmu, eps_grid):
    ok = np.zeros(re.shape, bool)
    for a in range(1, 7):
        for b in range(a + 1, 7):
            for eps in eps_grid:
                c1 = rmu / eps ** a
                c2 = re / eps ** b
                ok |= (c1 >= C_LO) & (c1 <= C_HI) & (c2 >= C_LO) & (c2 <= C_HI)
    return ok


def circ_u(m):
    r = np.sqrt(np.sort(m, axis=1)[:, ::-1])
    k = np.arange(3)
    z = (r * np.exp(-2j * np.pi * k / 3)[None, :]).sum(axis=1) * 2 / 3
    return np.abs(z) / r.mean(axis=1), np.abs(np.angle(z))


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r271 / E266 -- census: fraction of random mass triples each mechanism class can accommodate")
    rng = np.random.default_rng(271)
    n = 300_000
    m = np.sort(np.exp(rng.uniform(0, W, size=(n, 3))), axis=1)
    re, rmu = m[:, 0] / m[:, 2], m[:, 1] / m[:, 2]
    lre, lrmu = LEP[0] / LEP[2], LEP[1] / LEP[2]
    eps_grid = np.exp(np.linspace(math.log(0.02), math.log(0.4), 60))
    R(f"  null: {n} random triples with ln(m_tau/m_e) = {W:.2f};  leptons: m_e/m_tau = {lre:.3e}, m_mu/m_tau = {lrmu:.4f}")
    R(f"  natural freedom: O(1) coefficients in [{C_LO:.2f}, {C_HI:.0f}], loop factor <= 1/(4 pi), integer charges <= 6")

    rows = []
    # R
    pr = accommodates_R(re, rmu).mean()
    rl = bool(accommodates_R(np.array([lre]), np.array([lrmu]))[0])
    rows.append(("R  radiative ladder (tree, 1 loop, 2 loops; one loop factor)", pr, rl, "no content: accommodates most triples"))
    # F
    pf = accommodates_F(re[:100_000], rmu[:100_000], eps_grid).mean()
    fl = bool(accommodates_F(np.array([lre]), np.array([lrmu]), eps_grid)[0])
    rows.append(("F  Froggatt-Nielsen ladder (integers <= 6, one eps)", pf, fl, "no content"))
    # C
    u, d = circ_u(m)
    pc = np.mean((u >= 0.3) & (u <= 3))
    ul, dl = circ_u(LEP[None, :])
    rows.append(("C  circulant-square, u free in [0.3, 3]", pc, bool(0.3 <= ul[0] <= 3), "re-parametrisation: 3 numbers for 3 masses"))
    # K
    tol_u = 7.6e-6 * math.sqrt(2)
    pk = np.mean(np.abs(u - math.sqrt(2)) < tol_u)
    nbig = 6_000_000
    mb = np.sort(np.exp(rng.uniform(0, W, size=(nbig, 3))), axis=1)
    ub, db = circ_u(mb)
    pk = np.mean(np.abs(ub - math.sqrt(2)) < tol_u)
    rows.append(("K  circulant-square with u = sqrt 2 (Koide), delta free", pk, bool(abs(ul[0] - math.sqrt(2)) < tol_u), "one relation: m_tau predicted to 2.2e-5"))
    # K'
    pk2 = 6e-8
    rows.append(("K' Koide AND delta = a simple phase (E260 part E)", pk2, True, "two relations (look-elsewhere included); delta not exact"))
    # Z
    sm2 = (m ** 2).sum(axis=1)
    pz = np.mean(m[:, 2] ** 2 / sm2 <= 2 / 3)
    zl = bool(LEP[2] ** 2 / (LEP ** 2).sum() <= 2 / 3)
    rows.append(("Z  even Z3 fold ring, any hopping and flux (E173)", pz, zl, "ruled out: needs m_tau^2/sum m^2 <= 2/3"))
    # U
    rows.append(("U  uneven fold ring (E172), 7 inputs", 1.0, True, "accommodates everything"))
    # S
    rows.append(("S  scale-only coupling to texture / clock (E262)", 1.0, False, "ratios untouched: inputs"))
    R("")
    R(f"  {'class':64s} {'P(accommodate random triple)':>29s} {'bits':>6s}  real leptons?  comment")
    for name, p, ok, com in rows:
        bits = -math.log2(max(p, 1e-30))
        R(f"  {name:64s} {p:29.3e} {bits:6.1f}  {'yes' if ok else 'no ':3s}            {com}")
    R("")
    R("  Reading: F and C accommodate ~96-98 % of random triples (0.0-0.1 bits) and R accommodates 27 % (1.9 bits): a pattern of this")
    R("  kind is a parametrisation, not an explanation.  Z accommodates 14 % of random triples and the leptons are NOT among them")
    R("  (a clean failure, E173).  K is the only class with content: 16 bits (about 1 in 8e4), K' about 24 bits (the 6e-8 is taken")
    R("  from r265 part E), but u = sqrt 2 and the phase are postulates in every version.")
    R("  The 16 bits are the PRICE of postulating u = sqrt 2: a mechanism that DERIVES it earns them; one that assumes it earns 0.")
    R("  (Bits are relative to each class's own natural freedoms; the family and window choices are mine.)")

    style(plt)
    fig, ax = plt.subplots(figsize=(9, 4))
    names = [r[0].split("  ")[0] for r in rows]
    bits = [-math.log2(max(r[1], 1e-30)) for r in rows]
    cols = [S2 if not r[2] else S1 for r in rows]
    ax.bar(names, bits, color=cols)
    ax.set_ylabel("bits explained = -log2 P(random triple accommodated)")
    ax.set_title("what each mechanism class explains (orange: fails the real leptons)")
    save_fig(fig, NAME, "census")
    R.save()


if __name__ == "__main__":
    main()
