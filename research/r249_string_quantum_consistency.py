"""
r249 / E244 -- What string THEORY gets from vibrating strings (a graviton, extra dimensions) and does a medium's string get it too?

String theory's headline results: the closed string's first excited level contains a massless spin-2 particle
(the graviton), and this works only in a critical number of dimensions (26 bosonic, 10 super). Shivam's idea is that the
strings are waves/defects of the medium. If so, does the medium's string inherit these?  We separate three things.

 A. The zero-point (Casimir) energy of the string's transverse waves. Computed numerically here by heat-kernel
    regularisation: sum_n n e^{-eps n} - 1/eps^2 -> -1/12.  For D-2 transverse waves on a string of length R this is
    E0 = -pi (D-2)/(24 R): the Luscher term, a MEASURED quantity of lattice flux tubes (r248, arXiv:2411.03435).
    In critical string theory the same sum is the intercept a = (D-2)/24 that must equal 1 for the level-1 state to
    be massless.
 B. State counting at the first excited level, light-cone gauge, for D = 3 ... 26: open string level 1 has D-2 states,
    closed string level (1,1) has (D-2)^2 states. Massless particles need the little group SO(D-2) (those counts);
    massive ones need SO(D-1) multiplets. Which D is Lorentz-consistent? (answer: only a = 1, D = 26).
 C. Helicity bookkeeping for D = 4 closed string (1,1): which spins exist, and what a massive spin-2 would need.
 D. What a flux tube in the medium has instead (from lattice data quoted in r248): 2 massless transverse phonons
    (Goldstones of broken translations), and a massive pseudoscalar (worldsheet axion, m = 1.85 sqrt(sigma)): no graviton.

All arithmetic and bookkeeping; no free parameters. Prior art: Green-Schwarz-Witten 1987, Polchinski 1998 (sec 1.4, 1.5),
Zwiebach 2004 (ch. 12-13), Polchinski-Strominger 1991, Luscher 1981, Aharony-Komargodski 2013, Dubovsky-Flauger-Gorbenko 2013.

Run:  python3 research/r249_string_quantum_consistency.py        (1 s)
"""
import os
import sys
from itertools import product

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r249_string_quantum_consistency"
rep = Report(NAME)


def main():
    rep.section("A. Zero-point energy of the transverse waves, by regularised sum")
    rep("  S(eps) = sum_{n>=1} n exp(-eps n) - 1/eps^2  should tend to -1/12 as eps -> 0")
    for eps in (0.1, 0.03, 0.01, 0.003):
        n = np.arange(1, int(60 / eps))
        S = np.sum(n * np.exp(-eps * n)) - 1 / eps**2
        rep(f"    eps = {eps:6.3f}: S = {S:+.8f}   (-1/12 = {-1 / 12:+.8f})")
    rep("  So (D-2) waves of frequencies n pi/R have E0 = (D-2)/2 * (pi/R) * (-1/12) = -pi (D-2)/(24 R) -- the Luscher term (D = 4: -pi/(12 R)).")
    rep("  In the medium this is physical and measured (r248). In critical string theory the same number a = (D-2)/24 is the intercept.")

    rep.section("B. First excited levels: do the states fit Lorentz multiplets?")
    rep("  Open string: M^2 = (N - a)/alpha', N = 1 has D-2 states.  Closed: M^2 = (4/alpha')(N - a), level (1,1) has (D-2)^2 states. a = (D-2)/24.")
    rep("  D   a=(D-2)/24   open N=1: states, M^2 alpha'   needs   closed (1,1): states, M^2 alpha'   consistent?")
    rows = []
    for D in (3, 4, 5, 6, 10, 26):
        a = (D - 2) / 24
        m2o = 1 - a
        m2c = 4 * (1 - a)
        n_o, n_c = D - 2, (D - 2) ** 2
        need_o = "massless vector: D-2" if abs(m2o) < 1e-12 else f"massive vector: D-1 = {D - 1}"
        need_c = "massless graviton + B + dilaton: (D-2)^2" if abs(m2c) < 1e-12 else "massive sym. tensor etc."
        ok = abs(m2o) < 1e-12
        rows.append((D, a, n_o, m2o, n_c, m2c, ok))
        rep(f"  {D:2d}   {a:.4f}        {n_o:3d}, {m2o:+.4f}             {need_o:28s}   {n_c:4d}, {m2c:+.4f}          {'YES' if ok else 'no'}")
    rep("  Only D = 26 makes the level-1 open state a massless vector and the closed (1,1) states a massless graviton + antisymmetric B + dilaton.")
    rep("  In any other D the level-1 states have D-2 components but are massive, which needs D-1 components: the Lorentz algebra fails")
    rep("  (the light-cone 'anomaly'). Same statement, found by Lovelace 1971, Brower 1972, Goddard-Thorn 1972.")
    rep("  Tachyon (N = 0): alpha' M^2 = -a per open string, i.e. negative for every D >= 3 (bosonic): D = 26 bosonic strings are unstable;")
    rep("  superstrings fix that at D = 10. (Not recomputed here.)")

    rep.section("C. D = 4 closed string, level (1,1): what spins are there?")
    # states alpha^i_{-1} alpha~^j_{-1}|0>, i,j in {1,2}; helicity of alpha^i: +1, -1 (circular combos)
    hel = []
    for hi, hj in product((+1, -1), repeat=2):
        hel.append(hi + hj)
    hel = sorted(hel)
    rep(f"  Available helicities (SO(2) charge) of the 4 states: {hel}")
    need = list(range(-2, 3))
    rep(f"  A massive spin-2 particle needs helicities {need} (5 states, an SO(3) multiplet); available: 4 states with no |h| = 1.")
    rep("  A massless graviton would need helicities +2, -2 only, plus the antisymmetric (h = 0) and trace (h = 0) states: that IS the content")
    rep("  here, but only if the state is massless, i.e. a = 1, i.e. D = 26. In D = 4 with a = 1/12 the state is massive, M^2 alpha' = %.4f," % (4 * (1 - 1 / 12)))
    sig_rel = 4 * (1 - 1 / 12) * 2 * np.pi
    rep(f"  with alpha' = 1/(2 pi sigma): M^2 = {sig_rel:.2f} sigma, M = {np.sqrt(sig_rel):.2f} sqrt(sigma) -- a MASSIVE state whose 4 components do not form an SO(3) multiplet.")
    rep("  For a flux tube this is no contradiction: its Lorentz symmetry is broken by the tube itself and nonlinearly realised")
    rep("  (Polchinski-Strominger term, coefficient proportional to 26 - D); the tower is not a set of particles in 4D but a set of tube states.")

    rep.section("D. What the medium's string has instead")
    rep("  Massless sector of a flux tube in D = 4 (Goldstone theorem + lattice): 2 transverse waves (r246: speed c), nothing else massless.")
    rep("  First extra state (lattice, arXiv:2411.03435): massive pseudoscalar 'worldsheet axion', m = 1.85 sqrt(sigma) (+0.02 -0.03), Q = 0.38 +- 0.04.")
    rep("  No massless spin-2 state on the tube. The medium's graviton is the texture wave (E60); the tube cannot supply it.")
    rep("  Extra dimensions: a flux tube needs none, since Lorentz symmetry is not required linear. Critical string theory needs 22 (bosonic) or 6 (super).")
    rep("  Verdict for 'strings are waves in the medium': the stringy ingredients that need D = 26/10 (graviton, extra dimensions) do not transfer;")
    rep("  what transfers is the Nambu-Goto part (r246, r248), which needs no extra dimension.")

    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    Ds = np.arange(3, 28)
    ax[0].plot(Ds, (Ds - 2) / 24, "o-", color=S1, label="intercept a(D) = (D-2)/24")
    ax[0].axhline(1.0, color=S2, ls="--", label="needed for a massless level-1 state: a = 1")
    ax[0].axvline(26, color=MUTED, ls=":")
    ax[0].set_xlabel("spacetime dimension D")
    ax[0].set_ylabel("zero-point intercept")
    ax[0].set_title("The Casimir sum hits 1 only at D = 26")
    ax[0].legend(loc="upper left")
    n = np.arange(1, 60000)
    eps = np.geomspace(0.3, 0.003, 20)
    S = [np.sum(n * np.exp(-e_ * n)) - 1 / e_**2 for e_ in eps]
    ax[1].semilogx(eps, S, "o-", color=S1, label="regularised sum")
    ax[1].axhline(-1 / 12, color=S2, ls="--", label="-1/12")
    ax[1].set_xlabel("cut-off eps")
    ax[1].set_ylabel("S(eps), tends to -1/12")
    ax[1].set_title("The zero-point sum behind the Luscher term")
    ax[1].legend(loc="upper left")
    save_fig(fig, NAME, "overview")
    rep.save()


if __name__ == "__main__":
    main()
