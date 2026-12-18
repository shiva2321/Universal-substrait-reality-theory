"""
r237 (E232): Wheeler-DeWitt: a universe with no time variable, and what a clock has to be.

Model: closed (k=+1) FRW universe filled with a massless scalar field phi.
Variables: alpha = ln a (size), phi (matter).  The Hamiltonian is a constraint, not an
evolution generator:   C = -pi_alpha^2 + pi_phi^2 - e^(4 alpha) = 0.
Wheeler-DeWitt:        ( d_alpha^2 - d_phi^2 - e^(4 alpha) ) Psi = 0 .
The wave function Psi(alpha, phi) does not evolve: nothing in it is labelled "time".

Classical solutions (exact): e^(2 alpha) = p / cosh(2 (phi - phi0)):  expands, turns
round at a_max = sqrt(p) and recollapses.  phi is monotonic throughout, alpha is not.

Tests
 1. Use phi as the clock.  Psi_phi,phi = - Theta Psi with Theta = -d_alpha^2 + e^(4 alpha) >= 0,
    so the positive-frequency part obeys i d_phi Psi = sqrt(Theta) Psi: ordinary unitary
    evolution (norm conserved).  Follow a wave packet through the turn; compare <alpha>(phi)
    with the classical curve; vary p (size of the universe in Planck units, hbar = 1).
 2. Use alpha as the clock.  The flux of probability through a slice alpha = const is
    zero in total (up and back cancel); the same slice is crossed twice.  alpha cannot be a
    clock past the turn.  Measure it.
 3. Clock quality: how much of the evolution does each clock describe.

Run: python3 r237_wheeler_dewitt_clock_choice.py   (about 1-2 min)
"""
import os
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import digamma

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report, save_fig, style, S1, S2, S3, MUTED  # noqa: E402

rep = Report("r237_wheeler_dewitt_clock_choice")


def solve(p, s=1.0, a_lo=-16.0, a_hi=4.0, N=4001, a0=-6.0, nphi=401):
    alpha = np.linspace(a_lo, a_hi, N)
    h = alpha[1] - alpha[0]
    diag = 2.0 / h**2 + np.exp(4 * alpha)
    off = -np.ones(N - 1) / h**2
    lam, V = eigh_tridiagonal(diag, off)
    psi0 = np.exp(-(alpha - a0) ** 2 / (4 * s**2) + 1j * p * alpha)
    psi0 /= np.sqrt(np.sum(np.abs(psi0) ** 2) * h)
    c = V.T @ psi0
    w = np.sqrt(lam)
    # classical turn: phi0 = -a0 + 0.5 ln(2 p) measured from phi = 0 at alpha = a0
    phi0 = -a0 + 0.5 * np.log(2 * p)
    phi = np.linspace(0.0, 2 * phi0, nphi)
    Psi = np.empty((nphi, N), dtype=complex)
    for k, ph in enumerate(phi):
        Psi[k] = V @ (c * np.exp(-1j * w * ph))
    return alpha, h, phi, phi0, Psi, lam, V, w


def classical_alpha(p, phi, phi0):
    return 0.5 * np.log(p) - 0.5 * np.log(np.cosh(2 * (phi - phi0)))


def main():
    rep.section("Closed FRW + massless scalar: Wheeler-DeWitt Psi(alpha, phi), clock = phi")
    rep("units: hbar = 1; p = momentum conjugate to phi (the size of the universe: a_max = sqrt(p) in these units)")
    rep(f"{'p':>5s} {'a_max,cl':>9s} {'norm drift':>11s} {'eigen-residual':>15s} {'<alpha>@turn-cl':>16s} "
        f"{'time above -3':>14s} {'classical':>10s} {'delay':>9s} {'grid err':>9s} {'corrected':>10s} {'exact':>9s}")
    store = {}
    for p in [4.0, 10.0, 25.0, 60.0]:
        alpha, h, phi, phi0, Psi, lam, V, w = solve(p)
        dens = np.abs(Psi) ** 2
        norm = dens.sum(axis=1) * h
        mean_a = (dens * alpha[None, :]).sum(axis=1) * h / norm
        var_a = (dens * alpha[None, :] ** 2).sum(axis=1) * h / norm - mean_a**2
        cl = classical_alpha(p, phi, phi0)
        imax = int(np.argmax(mean_a))
        # the Wheeler-DeWitt equation holds exactly mode by mode: residual of Theta chi = lam chi on the grid
        Th_v = (2.0 / h**2 + np.exp(4 * alpha))[:, None] * V[:, ::40]
        Th_v[1:] -= V[:-1, ::40] / h**2
        Th_v[:-1] -= V[1:, ::40] / h**2
        eres = np.max(np.linalg.norm(Th_v - V[:, ::40] * lam[::40][None, :], axis=0)) / np.max(lam[::40])
        # time spent above alpha = -3 (a clock-phi duration), packet centre vs classical curve
        lvl = -3.0
        idx = np.where(mean_a > lvl)[0]
        def cross(i0, i1):
            return phi[i0] + (lvl - mean_a[i0]) * (phi[i1] - phi[i0]) / (mean_a[i1] - mean_a[i0])
        t_up = cross(idx[0] - 1, idx[0])
        t_dn = cross(idx[-1], idx[-1] + 1)
        T_q = t_dn - t_up
        # classical duration above the same level
        xx = np.linspace(-20, 20, 400001)
        ac = classical_alpha(p, xx, 0.0)
        above = xx[ac > lvl]
        T_c = above[-1] - above[0]
        delay = T_q - T_c
        # second-order finite differences slow a wave of wavenumber p by (p h)^2/8: spurious extra duration
        grid_err = T_c * (p * h) ** 2 / 8.0
        exact = digamma(1j * p / 2).real - np.log(p / 2)      # exact Liouville reflection time delay
        rep(f"{p:5.0f} {0.5 * np.log(p):9.3f} {np.ptp(norm):11.1e} {eres:15.1e} {mean_a[imax] - cl.max():16.3f} "
            f"{T_q:14.4f} {T_c:10.4f} {delay:+9.4f} {grid_err:9.4f} {delay - grid_err:+10.4f} {exact:+9.4f}")
        store[p] = dict(alpha=alpha, h=h, phi=phi, phi0=phi0, Psi=Psi, mean_a=mean_a, cl=cl, var_a=var_a, delay=delay, exact=exact)
    rep("(a_max,cl = ln sqrt(p).  'norm drift' = change of total probability over the whole motion: unitary in the clock phi.")
    rep(" '<alpha>@turn-cl' is about -0.5 for every p: a finite-width packet (width 1 in alpha) is partly still in the free region")
    rep(" when its centre reaches the wall; it is a packet-width effect, not a property of the clock.")
    rep(" 'time above -3' = how long (on the clock phi) the packet centre stays above alpha = -3; 'delay' = quantum minus classical.")
    rep(" 'grid err' = (p h)^2/8 x duration: the finite-difference grid slows fast waves; 'corrected' = delay - grid err.")
    rep(" 'exact' = Re psi(i p/2) - ln(p/2), the exact reflection time delay of the e^(4 alpha) wall from the Gamma-function")
    rep(" phase of K_{ip/2}; large p: 1/(3 p^2).  At p = 25 and 60 the grid error is larger than the effect, so only p = 4 and 10 test it.)")

    rep.section("Clock choice: phi works through the turn, alpha does not")
    p = 25.0
    S = store[p]
    alpha, h, phi, Psi = S["alpha"], S["h"], S["phi"], S["Psi"]
    dphi = phi[1] - phi[0]
    # probability current in alpha at fixed alpha slices, integrated over phi
    dPsi = np.gradient(Psi, h, axis=1)
    J = np.imag(np.conj(Psi) * dPsi)                      # positive = moving to larger alpha (for positive frequency, up to sign)
    net = J.sum(axis=0) * dphi
    tot = np.abs(J).sum(axis=0) * dphi
    for a_probe in [-4.0, -1.0, 0.5, 1.2]:
        i = int(np.argmin(np.abs(alpha - a_probe)))
        rep(f"alpha = {alpha[i]:5.2f} (a_max,cl = {0.5 * np.log(p):.2f}):  integral over phi of the current: net = {net[i]:+9.3f}, "
            f"gross = {tot[i]:9.3f}")
    rep("net ~ 0 and gross ~ 2x something: the slice alpha = const is crossed upward and downward with equal weight,")
    rep("so 'probability that the clock reads alpha' (the flux) cancels; alpha is not a clock after the turn.")
    # fraction of the packet moving to larger alpha at the clock-phi readings
    mom = np.imag(np.conj(Psi) * dPsi).sum(axis=1) * h / (np.abs(Psi) ** 2).sum(axis=1) / h
    i_turn = int(np.argmax(S["mean_a"]))
    rep(f"mean momentum along alpha: {mom[0]:+.2f} at the start, {mom[i_turn]:+.2f} at the turn, {mom[-1]:+.2f} at the end "
        f"(classical sign flip: p -> -p)")
    # the quantum smoothing of the turn: mean_a max vs classical
    rep("")
    rep("What the Wheeler-DeWitt clock phi gives: an exactly unitary evolution; the turn happens at the classical clock reading up to a")
    rep("quantum time delay Re psi(i p/2) - ln(p/2) = 1/(3 p^2) at large p (exact: p = 4: 0.0214, p = 25: 0.00053).  For a universe whose")
    rep("size is ~1e60 Planck lengths (p ~ a^2 ~ 1e120; units hbar = 1, Planck-size units assumed) the delay is ~1e-242 on the clock.  Relational time with a matter clock is")
    rep("exact in the quantum theory and has no observable quantum correction at cosmological size.")
    figure(store, p, net, tot)
    rep.save()


def figure(store, p, net, tot):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15.5, 4.4))
    S = store[p]
    a = ax[0]
    dens = np.abs(S["Psi"]) ** 2
    ext = [S["alpha"][0], S["alpha"][-1], S["phi"][0], S["phi"][-1]]
    a.imshow(dens, origin="lower", aspect="auto", extent=ext, cmap="Blues")
    a.plot(S["cl"], S["phi"], color=S2, lw=1.6, label="classical a(phi)")
    a.set_xlim(-8, 3)
    a.set_xlabel("size alpha = ln a")
    a.set_ylabel("matter clock phi")
    a.set_title(f"|Psi(alpha, phi)|^2 for p = {p:g}: a frozen state with a history")
    a.legend(loc="upper left")
    a.grid(False)
    b = ax[1]
    for pp, col in zip([4.0, 25.0, 60.0], [S1, S2, S3]):
        Sx = store[pp]
        x = (Sx["phi"] - Sx["phi0"])
        b.plot(x, Sx["mean_a"] - Sx["cl"].max(), color=col, label=f"p = {pp:g}: quantum <alpha>")
        b.plot(x, Sx["cl"] - Sx["cl"].max(), color=col, ls="--", lw=1.0)
    b.set_xlabel("clock reading phi - phi0 (turn at 0)")
    b.set_ylabel("alpha - alpha_max,classical")
    b.set_ylim(-8, 1)
    b.set_xlim(-8, 8)
    b.set_title("Relative to phi the packet follows the classical turn")
    b.legend(loc="lower center", fontsize=8)
    c_ = ax[2]
    alpha = S["alpha"]
    c_.plot(alpha, tot, color=S1, label="gross crossing probability")
    c_.plot(alpha, net, color=S2, label="net (what a clock needs)")
    c_.axvline(0.5 * np.log(p), color=MUTED, ls="--", lw=1.0)
    c_.set_xlim(-6, 2.2)
    c_.set_xlabel("size alpha")
    c_.set_ylabel("integrated current through the slice")
    c_.set_title("As a clock, size cancels itself after the turn")
    c_.legend(loc="upper left", fontsize=8)
    plt.tight_layout()
    save_fig(fig, "r237_wheeler_dewitt_clock_choice", "overview")
    plt.close(fig)


if __name__ == "__main__":
    main()
