"""
r269 / E264 -- Is Koide's relation a property of "three generations", or of the charged leptons only?

If a mechanism of the medium (a hidden ring, a flavour symmetry, a profile) produced Koide's relation, it should say
whether it applies to neutrinos, up quarks, down quarks.  Tested with data:

  A. Neutrinos: with the measured mass-squared differences, what Q can the three neutrino masses have, as a function of
     the lightest mass (normal and inverted ordering)?  Is Q = 2/3 reachable?  What mass-squared ratio would be needed?
  B. Quarks (running masses at M_Z, with their uncertainties): Q for the up and down triples, scheme-dependence.
  C. Look-elsewhere accounting: 4 fermion triples, 1 hit.
  D. What the neutrino sector says about flavour labels (typed constraints: CLFV limits, PMNS angles).

Inputs typed from memory (NuFIT 6.0 / PDG 2024 / Xing-Zhang-Zhou 2012): flagged where used.

Run: python3 research/r269_neutrinos_and_other_triples.py   (instant)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r269_neutrinos_and_other_triples"


def Q(m):
    m = np.asarray(m, float)
    return m.sum(axis=-1) / np.sqrt(m).sum(axis=-1) ** 2


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r269 / E264 -- Koide's Q for neutrinos and quarks: is it a generation property?")

    # ------------------------------------------------------------------ A
    R.section("A. Neutrinos with the measured mass-squared differences")
    d21 = 7.49e-5       # eV^2 (NuFIT 6.0, typed from memory)
    d31_no = 2.513e-3   # normal ordering
    d32_io = -2.484e-3  # inverted ordering (m3 lightest -> negative Delta m32^2)
    R(f"  inputs (typed): dm21^2 = {d21:.2e} eV^2, dm31^2(NO) = {d31_no:.3e}, dm32^2(IO) = {d32_io:.3e}")
    m0 = np.concatenate([[0.0], np.logspace(-5, 0, 4000)])
    # normal: m1 = m0, m2 = sqrt(m0^2 + d21), m3 = sqrt(m0^2 + d31)
    mno = np.stack([m0, np.sqrt(m0 ** 2 + d21), np.sqrt(m0 ** 2 + d31_no)], axis=1)
    # inverted: m3 = m0, m2 = sqrt(m0^2 + |d32|), m1 = sqrt(m0^2 + |d32| - d21)
    mio = np.stack([np.sqrt(m0 ** 2 + abs(d32_io) - d21), np.sqrt(m0 ** 2 + abs(d32_io)), m0], axis=1)
    qno = np.array([Q(m) if m[0] > 0 else Q(m + 1e-30) for m in mno])
    qio = np.array([Q(m) if m[2] > 0 else Q(m + 1e-30) for m in mio])
    R(f"  normal ordering:   Q ranges from {qno.min():.4f} (large lightest mass, 1/3) to a maximum of {qno.max():.4f} at lightest mass = {m0[np.argmax(qno)]:.1e} eV")
    R(f"  inverted ordering: Q ranges from {qio.min():.4f} to a maximum of {qio.max():.4f} at lightest mass = {m0[np.argmax(qio)]:.1e} eV")
    R(f"  => Q = 2/3 is NOT reachable: the maximum is {qno.max():.3f} (NO) / {qio.max():.3f} (IO), {2 / 3 - qno.max():.3f} below Koide.")
    r_obs = d21 / d31_no
    s = 2 - math.sqrt(3)
    r_need = s ** 4
    R(f"  Koide with a massless lightest neutrino needs dm21^2/dm31^2 = (2 - sqrt3)^4 = {r_need:.5f}; measured {r_obs:.4f} ({r_obs / r_need:.1f}x larger).")
    R("  Even in the best case the neutrino triple is far from 2/3, so Koide cannot be a property of 'any three generations'.")
    # Q at the cosmological sum bound region
    for sig in (0.06, 0.10):
        # find lightest mass giving the sum for NO
        f = lambda x: mno_sum(x, d21, d31_no) - sig  # noqa: E731
        x = brent(f, 0.0, 0.2)
        R(f"  NO with sum of masses = {sig} eV: lightest {x * 1e3:.1f} meV, Q = {Q([x if x > 0 else 1e-30, math.sqrt(x * x + d21), math.sqrt(x * x + d31_no)]):.3f}")

    # ------------------------------------------------------------------ B
    R.section("B. Quarks (MS-bar masses at M_Z, Xing-Zhang-Zhou 2012, typed from memory; 1 sigma errors)")
    up = np.array([1.38, 638.0, 172100.0])
    up_e = np.array([0.42, 43.0, 1200.0])
    dn = np.array([2.82, 57.0, 2860.0])
    dn_e = np.array([0.48, 6.0, 80.0])
    rng = np.random.default_rng(269)
    for name, m, e in (("up (u, c, t)", up, up_e), ("down (d, s, b)", dn, dn_e)):
        samp = rng.normal(m, e, size=(200_000, 3))
        samp = samp[(samp > 0).all(axis=1)]
        q = Q(samp)
        R(f"  {name:16s}: Q = {Q(m):.3f}, 1-sigma spread {q.std():.3f}; distance from 2/3 = {(Q(m) - 2 / 3) / q.std():+.1f} sigma")
    R("  (scheme dependence is larger than these errors; the gap to 2/3 is 0.07 to 0.22, far beyond any scheme effect)")

    # ------------------------------------------------------------------ C
    R.section("C. Look-elsewhere on 'which triples'")
    R("  triples tested: charged leptons (Q = 0.666664), neutrinos (<= 0.59), up quarks (~0.89), down quarks (~0.74).")
    R("  1 of 4 near 2/3 (to 5e-6); the 3 others miss by >= 0.07.  In E175's accounting the chance is 1e-5 per triple that is")
    R("  given a fixed relation; choosing the best of 4 triples multiplies the chance by about 4, so charged leptons alone")
    R("  reach ~5e-5 for this family, not better.  More important: the relation is CHARGED-LEPTON-SPECIFIC.")
    R("  Differences of the charged leptons from the other triples: they carry electromagnetic charge but no colour; they are")
    R("  the only triple with pole masses free of strong-interaction running (E261); in the Standard Model they have both chiralities, while neutrinos have no right-handed")
    R("  partner (in E71's ring picture a Dirac mass pairs a left mode at a wall with a right mode at an anti-wall).")

    # ------------------------------------------------------------------ D
    R.section("D. Neutrino oscillations and the meaning of a flavour label (typed constraints)")
    R("  PMNS (NuFIT 6.0, NO, typed): sin^2 theta12 ~ 0.307, sin^2 theta13 ~ 0.0220, sin^2 theta23 ~ 0.57 -> labels are NOT conserved")
    R("  in the neutral sector: neutrino flavour changes with O(1) probability.")
    R("  Charged-lepton flavour violation limits: BR(mu -> e gamma) < 1.5e-13 (MEG II), BR(mu -> 3e) < 1e-12 (SINDRUM), mu-e conversion")
    R("  < 7e-13 (SINDRUM II, Au): the charged labels are conserved to a probability ~1e-13; as a scaling estimate that is a mixing amplitude")
    R("  below ~1e-6 for a tree-level exchange at TeV masses.  So a topological label (E71, E221) must be exact for charged leptons and")
    R("  broken in the neutrino mass sector at O(1): the flavour label is a property of the Dirac (charged) zero modes, not of the")
    R("  medium as a whole.")
    sin2_12, sin2_13 = 0.307, 0.0220
    ue2 = sin2_12 * (1 - sin2_13)
    R(f"  Trimaximal (TM2) check: |U_e2|^2 = sin^2 th12 cos^2 th13 = {ue2:.3f} against 1/3 (the Z3-singlet column): "
      f"{(1 / 3 - ue2) / 0.013:.1f} sigma (sigma(sin^2 th12) ~ 0.013).")
    R("  This is the one place where a Z3 structure shared with the charged-lepton circulant would show in the mixing; the data")
    R("  are neither for nor decisively against it (2.5 sigma), and it says nothing about the masses.")

    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].semilogx(m0[1:], qno[1:], color=S1, label="normal")
    ax[0].semilogx(m0[1:], qio[1:], color=S2, label="inverted")
    ax[0].axhline(2 / 3, color=MUTED, ls="--")
    ax[0].set_xlabel("lightest neutrino mass (eV)")
    ax[0].set_ylabel("Koide Q of the three neutrinos")
    ax[0].set_ylim(0.3, 0.72)
    ax[0].legend()
    ax[0].set_title("neutrinos cannot reach Q = 2/3")
    ax[1].bar(["leptons", "neutrinos\n(max)", "down q", "up q"], [0.666664, max(qno.max(), qio.max()), Q(dn), Q(up)], color=[S3, S1, S2, MUTED])
    ax[1].axhline(2 / 3, color=INK_2, ls="--")
    ax[1].set_ylabel("Q")
    ax[1].set_title("only the charged leptons sit on 2/3")
    save_fig(fig, NAME, "overview")
    R.save()


def mno_sum(x, d21, d31):
    return x + math.sqrt(x * x + d21) + math.sqrt(x * x + d31)


def brent(f, a, b):
    from scipy.optimize import brentq
    return brentq(f, a, b)


if __name__ == "__main__":
    main()
