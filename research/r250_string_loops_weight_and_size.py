"""
r250 / E245 -- A string loop as "trapped energy": does it weigh what it carries, how does a straight string gravitate,
and can a loop be an electron?

Shivam's idea: strings are waves/lines in the medium, and (E190-E193) mass is trapped energy held by the medium.
A closed string loop is the simplest trapped-energy object made of a string. Questions:

 A. Gravity of a straight string (r245 field solution): pressure integrates to zero across it (virial: E_mag = E_pot),
    along it the pressure is -tension. So rho + sum p = mu + 0 - mu = 0: the straight string has NO Newtonian pull
    (it only bends space into a cone, deficit angle 8 pi G mu). Check with the actual r245 profiles for beta = 0.25, 1, 4.
 B. Loop energy and weight: Nambu-Goto loop in conformal gauge, X = (a(sigma - t) + b(sigma + t))/2, |a'| = |b'| = 1.
    E = 2 pi mu, P = (mu/2)(oint b' - oint a'),  and the integrated stress averaged over a period: <int T^ij> = P^i P^j / E.
    So for a loop at rest the average pressure is zero (von Laue, as for the bag in E190) and weight = inertia = E/c^2.
    Checked numerically on random loops (including moving ones, where the identity <int T^ii> = P^2/E must hold).
 C. Size: a loop of tension mu and mass M has radius R0 = M/(2 pi mu) (circular loop, R(t) = R0 cos(t/R0)).
    A string description needs R0 larger than the tube's own width w. With the rest as arithmetic:
    thin loop => M >= 2 pi mu w.  For hadron strings (mu = 0.184 GeV^2, w ~ 0.35 fm from lattice, typed in from memory) that is
    M >~ 2 GeV: compare with the lightest glueballs (about 1.7 GeV, lattice, from memory).
    For a lepton: the loop needs sqrt(mu) <~ M/(2 pi) and then R0 >= 2 pi hbar/(M c): compare with the 2.8e-19 m limit E191 used.

Inputs typed in: masses (PDG), tube width 0.35 fm and glueball mass (flagged), electron size limit 2.8e-19 m (as in E191).

Run:  python3 research/r250_string_loops_weight_and_size.py       (10 s)
"""
import os
import sys

import numpy as np
from scipy.integrate import trapezoid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from r245_flux_tube_profile_and_tension import solve_vortex  # noqa: E402

NAME = "r250_string_loops_weight_and_size"
rep = Report(NAME)
HBARC_GEV_FM = 0.1973269804
HBARC_GEV_M = HBARC_GEV_FM * 1e-15


def energy_pieces(beta):
    x, f, a, fp, ap, _ = solve_vortex(beta, 1)
    grad = trapezoid(x * (fp**2 + (1 - a) ** 2 * f**2 / x**2), x)
    mag = trapezoid(x * ap**2 / (2 * x**2), x)
    pot = trapezoid(x * 0.5 * beta * (f**2 - 1) ** 2, x)
    return grad, mag, pot


def rot_about(axis, ang):
    k = axis / np.linalg.norm(axis)
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * (K @ K)


def random_loop(rng, moving, nharm=3, M=4096):
    """Random CLOSED Nambu-Goto loops. Closure needs oint (a' + b') = 0.
    rest loop: a', b' independent unit curves built from odd harmonics only (mean zero, so closure holds, P = 0).
    moving loop: a' a unit curve with mean A != 0 and b'(v) = -R a'(v + c), R a rotation about A, so oint b' = -A."""
    u = np.linspace(0, 2 * np.pi, M, endpoint=False)

    def unit_curve(odd_only):
        w = np.zeros((M, 3))
        ks = range(1, nharm + 1, 2) if odd_only else range(1, nharm + 1)
        for k in ks:
            w += np.outer(np.cos(k * u), rng.normal(size=3)) + np.outer(np.sin(k * u), rng.normal(size=3))
        if not odd_only:
            w += rng.normal(size=3) * 0.8
        return w / np.linalg.norm(w, axis=1, keepdims=True)

    if not moving:
        return u, unit_curve(True), unit_curve(True)
    ap = unit_curve(False)
    A = ap.mean(axis=0)
    R = rot_about(A, rng.uniform(0, 2 * np.pi))
    shift = int(rng.integers(0, M))
    bp = -(np.roll(ap, -shift, axis=0) @ R.T)
    return u, ap, bp


def loop_stress(u, ap, bp, nt=64):
    """Time-averaged integrated stress <int T^ij> (units mu), P, E for X = (a(s-t) + b(s+t))/2."""
    M = len(u)
    shifts = np.arange(M)
    Tij = np.zeros((3, 3))
    ts = np.linspace(0, M, nt, endpoint=False).astype(int)
    for ts_ in ts:
        a_ = np.roll(ap, ts_, axis=0)          # a'(sigma - t)
        b_ = np.roll(bp, -ts_, axis=0)         # b'(sigma + t)
        xd = 0.5 * (b_ - a_)                   # X dot
        xp = 0.5 * (a_ + b_)                   # X prime
        Tij += (np.einsum("si,sj->ij", xd, xd) - np.einsum("si,sj->ij", xp, xp)) * (2 * np.pi / M)
    Tij /= nt
    P = 0.5 * (bp.sum(axis=0) - ap.sum(axis=0)) * (2 * np.pi / M)
    E = 2 * np.pi
    return Tij, P, E


def main():
    rep.section("A. Straight string: integrated stress from the r245 field profiles (per unit length, units 2 pi eta^2)")
    rep("  beta    E_grad    E_mag     E_pot   total    E_mag - E_pot   transverse pressure int(Txx+Tyy)/E   sum of rho+3p")
    for b in (0.25, 1.0, 4.0):
        g, m_, p_ = energy_pieces(b)
        tot = g + m_ + p_
        # virial: int (Txx + Tyy) d^2x = 2 (E_pot - E_mag)   (2D scaling argument), and T_zz = -T_00
        trans = 2 * (p_ - m_)
        rep(f"  {b:4.2f}   {g:.5f}  {m_:.5f}  {p_:.5f}  {tot:.5f}   {m_ - p_:+.2e}        {trans / tot:+.2e}                      {(tot - tot + trans) / tot:+.2e}")
    rep("  E_mag = E_pot to 1e-6 for every beta (Derrick/virial identity of the exact solution), so the transverse pressure integrates to zero.")
    rep("  Along the string T_zz = -T_00 (boost invariance along z): rho + p_x + p_y + p_z = mu + 0 - mu = 0.")
    rep("  Hence a straight string has no Newtonian pull, only a cone with deficit angle 8 pi G mu. For the hadronic tension mu = 0.184 GeV^2:")
    G = 6.70883e-39   # GeV^-2
    rep(f"  G mu = {G * 0.184:.2e}, deficit angle {8 * np.pi * G * 0.184:.2e} rad: unobservable. (G = 6.709e-39 GeV^-2.)")

    rep.section("B. String loop: average pressure and weight (random Nambu-Goto loops)")
    rng = np.random.default_rng(20261214)
    rep("  (closure of the loop needs oint(a' + b') = 0; a first test with loops that did not close broke the identity, as it must)")
    rep("  kind     |P|/E     <int T^ii>/E (computed)    P^2/E^2 (identity)    max |<T^ij> - P^i P^j/E|/E")
    for i, mv in enumerate((False, False, True, True, True)):
        u, ap, bp = random_loop(rng, mv)
        assert np.allclose(ap.sum(0) + bp.sum(0), 0, atol=1e-9 * len(u)), "loop not closed"
        T, P, E = loop_stress(u, ap, bp, nt=256)
        resid = np.max(np.abs(T - np.outer(P, P) / E)) / E
        rep(f"  {'moving' if mv else 'at rest':7s}  {np.linalg.norm(P) / E:.4f}   {np.trace(T) / E:+.6f}                 {P @ P / E**2:.6f}            {resid:.1e}")
    # a loop at rest: remove the mean of a', b' by the boost-free symmetric construction a' = -b'(reversed) : use circle
    u = np.linspace(0, 2 * np.pi, 4096, endpoint=False)
    ap = np.stack([np.cos(u), np.sin(u), 0 * u], axis=1)
    bp = np.stack([np.cos(u), -np.sin(u), 0 * u], axis=1) * 1.0
    T, P, E = loop_stress(u, ap, bp)
    rep(f"  circular loop at rest: |P|/E = {np.linalg.norm(P) / E:.1e}, <int T^ii>/E = {np.trace(T) / E:+.2e} (average pressure zero)")
    rep("  The identity <int T^ij> = P^i P^j/E is what any isolated bound system obeys (von Laue/virial theorem, as for the bag of E190-E193 and")
    rep("  the breather/oscillon of E61). So a loop at rest weighs E/c^2 on average; during a cycle the instantaneous pressure swings (it is not static).")
    rep("  Circular loop: R(t) = R0 cos(t/R0), shrinks to a point every half period pi R0 and re-expands. Energy 2 pi mu R0.")

    rep.section("C. Can a loop be a particle? Size against mass")
    mu = 0.184
    w_tube = 0.35 / HBARC_GEV_FM      # GeV^-1
    Mmin = 2 * np.pi * mu * w_tube
    rep(f"  Hadronic tension mu = {mu} GeV^2, tube width w = 0.35 fm = {w_tube:.2f} GeV^-1 (typed in, lattice flux-tube profile, from memory).")
    rep(f"  A loop is 'thin' (R0 >= w) only if M >= 2 pi mu w = {Mmin:.2f} GeV. Lightest glueball masses from lattice are about 1.7 GeV")
    rep("  (SU(3), pure gauge, from memory): the same size, as it should be if glueballs are closed flux loops.")
    rep("  Particle  M [GeV]    R0 = M/(2 pi mu) [fm]   R0 / w     (for the hadronic mu)")
    for name, M in (("electron", 0.51099895e-3), ("muon", 0.1056583755), ("tau", 1.77693), ("proton", 0.93827209)):
        R0 = M / (2 * np.pi * mu) * HBARC_GEV_FM
        rep(f"  {name:9s} {M:9.5f}   {R0:12.5f}            {R0 / 0.35:9.4f}")
    rep("  A loop with the hadronic tension is far thinner than its own tube for e, mu and about as wide as the tube for tau and p: the")
    rep("  Nambu-Goto picture fails for them. Choose a smaller tension instead? Requirement R0 >= w with w >~ 1/sqrt(mu) gives sqrt(mu) <~ M/(2 pi)")
    rep("  and then R0 = M/(2 pi mu) >= 2 pi / M (in hbar = c = 1):")
    rep("  Particle  size floor 2 pi hbar/(M c) [m]    limit used in E191 [m]    ratio")
    lim = 2.8e-19
    for name, M in (("electron", 0.51099895e-3), ("muon", 0.1056583755), ("tau", 1.77693)):
        R = 2 * np.pi * HBARC_GEV_M / M
        rep(f"  {name:9s} {R:.3e}                  {lim:.1e}               {R / lim:.2e}")
    rep("  E191 found a trapped massless wave needs M R_rms >= 1.99 hbar c (ratios 2.7e6, 1.3e4, 7.9e2); a string loop needs M R >= 2 pi:")
    rep("  the same kind of failure, 3.2 times worse. Any object made only of trapped energy of its own mass is at least a Compton wavelength big.")

    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    rng = np.random.default_rng(1)
    u, ap, bp = random_loop(rng, False)
    pts = []
    M_ = len(u)
    for t in np.linspace(0, 2 * np.pi, 5, endpoint=False):
        sh = int(t / (2 * np.pi) * M_)
        a_ = np.roll(ap, sh, axis=0)
        b_ = np.roll(bp, -sh, axis=0)
        # X(s,t) = integrate (a'(s-t) + b'(s+t))/2 ds
        Xp = 0.5 * (a_ + b_)
        X = np.cumsum(Xp, axis=0) * (2 * np.pi / M_)
        X -= X.mean(axis=0)
        pts.append(X)
    for k_, (X, c) in enumerate(zip(pts, (S1, S2, S3, MUTED, "#bbbbbb"))):
        ax[0].plot(X[:, 0], X[:, 1], color=c, lw=1.2, label=f"t = {k_ * 2 * np.pi / 5:.2f}")
    ax[0].set_aspect("equal")
    ax[0].set_title("A random Nambu-Goto loop at five times (projected)")
    ax[0].legend(loc="upper right", fontsize=7)
    ms = np.logspace(-3.4, 0.5, 100)
    ax[1].loglog(ms, 2 * np.pi * HBARC_GEV_M / ms, color=S1, label="size floor 2 pi hbar/(M c)")
    ax[1].axhline(2.8e-19, color=S2, ls="--", label="electron size limit (E191)")
    for name, M in (("e", 0.511e-3), ("mu", 0.10566), ("tau", 1.777)):
        ax[1].plot([M], [2 * np.pi * HBARC_GEV_M / M], "o", color=S1)
        ax[1].annotate(name, (M, 2 * np.pi * HBARC_GEV_M / M), textcoords="offset points", xytext=(5, 5))
    ax[1].set_xlabel("mass (GeV)")
    ax[1].set_ylabel("smallest loop size (m)")
    ax[1].set_title("A loop of the lepton's own mass is far too big")
    ax[1].legend(loc="upper right", fontsize=8)
    save_fig(fig, NAME, "overview")
    rep.save()


if __name__ == "__main__":
    main()
