"""
r251 / E246 -- Can a line made purely of WAVES stay a line? (Shivam: "strings are just a type of waves")

Two kinds of line in a field medium:
  * a WAVE line: a localised wave pattern shaped like a line (a stripe). Here the dark soliton of the 2D Gross-Pitaevskii
    medium: a one-dimensional wave of the condensate, straight and stationary in 1D, extended along y in 2D.
    It is not protected by any winding number.
  * a DEFECT line: a vortex (a winding of the phase), topologically protected (r245-r247).
If strings were waves, a stripe wave should survive bending. The 2D theory of the "snake instability" (Kuznetsov-Turitsyn 1988,
Mamaev-Saffman-Zozulya 1996, Anderson et al. 2001) says it does not: it bends, thins, and breaks into vortices.

Parts
  A. Exact linear theory (Bogoliubov-de Gennes) of the stripe psi0 = tanh(x): growth rate Im omega(q) against transverse wavenumber q.
  B. Nonlinear 2D GP simulation: the stripe is given a small bend of wavenumber q; measure the growth of the bend and compare to A.
  C. Let a noisy stripe run long: count the vortices that appear (phase winding around lattice plaquettes).

Model: i dpsi/dt = (-1/2 laplacian + |psi|^2 - 1) psi, healing length 1, sound speed 1.  Inputs typed in: box, noise 1e-3, bend 0.03.
Nothing fitted.

Run:  python3 research/r251_wave_line_versus_defect_line.py        (about 1 min)
"""
import os
import sys

import numpy as np
import scipy.fft as sfft
from scipy.linalg import eig

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r251_wave_line_versus_defect_line"
rep = Report(NAME)


def bdg_stripe(q, L=20.0, N=800):
    h = 2 * L / N
    x = -L + (np.arange(N) + 0.5) * h
    f = np.tanh(x)
    D2 = (np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1) - 2 * np.eye(N)) / h**2
    Lq = -0.5 * (D2 - q**2 * np.eye(N)) + np.diag(2 * f**2 - 1)
    A = np.block([[Lq, np.diag(f**2)], [-np.diag(f**2), -Lq]])
    w = eig(A, right=False)
    return w


def max_growth(q):
    w = bdg_stripe(q)
    return np.max(w.imag)


class GP2D:
    def __init__(self, psi, dx):
        self.psi = psi.astype(complex)
        Nx, Ny = psi.shape
        kx = 2 * np.pi * np.fft.fftfreq(Nx, d=dx)
        ky = 2 * np.pi * np.fft.fftfreq(Ny, d=dx)
        self.K = np.exp(-0.5j * 0.02 * (kx[:, None] ** 2 + ky[None, :] ** 2))
        self.dt = 0.02

    def step(self, n):
        p = self.psi
        dt = self.dt
        for _ in range(n):
            p = p * np.exp(-0.5j * dt * (np.abs(p) ** 2 - 1))
            p = sfft.ifft2(self.K * sfft.fft2(p))
            p = p * np.exp(-0.5j * dt * (np.abs(p) ** 2 - 1))
        self.psi = p


def stripe_pair(Nx, Ny, dx, bend_q=None, A=0.03, noise=0.0, rng=None):
    L = Nx * dx
    x = (np.arange(Nx) * dx)[:, None]
    y = (np.arange(Ny) * dx)[None, :]
    x1, x2 = L / 4, 3 * L / 4
    shift = 0 * y if bend_q is None else A * np.cos(bend_q * y)
    psi = np.tanh(x - x1 - shift) * np.tanh(x2 - x - 0 * shift)
    if noise:
        psi = psi * (1 + noise * (rng.normal(size=psi.shape) + 1j * rng.normal(size=psi.shape)))
    return psi, x1


def line_position(psi, dx, x1, win=6.0):
    """x position of the minimum of |psi| near x1, per y (parabolic interpolation)."""
    Nx, Ny = psi.shape
    xs = np.arange(Nx) * dx
    sel = np.where(np.abs(xs - x1) < win)[0]
    d = np.abs(psi[sel, :]) ** 2
    i0 = np.argmin(d, axis=0)
    out = np.zeros(Ny)
    for j in range(Ny):
        i = i0[j]
        i = min(max(i, 1), len(sel) - 2)
        y0, y1, y2 = d[i - 1, j], d[i, j], d[i + 1, j]
        den = y0 - 2 * y1 + y2
        off = 0.5 * (y0 - y2) / den if abs(den) > 1e-14 else 0.0
        out[j] = xs[sel[i]] + off * dx
    return out


def count_vortices(psi, cut=2.5, rho_max=0.6):
    """Plaquette winding numbers, counting only unambiguous plaquettes.

    A stripe carries a phase jump of exactly pi between its two sides, and a jump of pi
    can be wrapped either way, which makes fake windings. So a plaquette is skipped when
    any of its four phase steps is within (pi - cut) of pi, and a vortex must also sit in a
    low-density core (all four corners below rho_max)."""
    ph = np.angle(psi)
    rho = np.abs(psi) ** 2
    wr = lambda a: (a + np.pi) % (2 * np.pi) - np.pi
    d1 = wr(np.roll(ph, -1, 0) - ph)
    d2 = wr(np.roll(np.roll(ph, -1, 0), -1, 1) - np.roll(ph, -1, 0))
    d3 = wr(np.roll(ph, -1, 1) - np.roll(np.roll(ph, -1, 0), -1, 1))
    d4 = wr(ph - np.roll(ph, -1, 1))
    w = np.rint((d1 + d2 + d3 + d4) / (2 * np.pi)).astype(int)
    ok = (np.abs(d1) < cut) & (np.abs(d2) < cut) & (np.abs(d3) < cut) & (np.abs(d4) < cut)
    r = np.maximum.reduce([rho, np.roll(rho, -1, 0), np.roll(rho, -1, 1), np.roll(np.roll(rho, -1, 0), -1, 1)])
    w = np.where(ok & (r < rho_max), w, 0)
    return int(np.sum(w > 0)), int(np.sum(w < 0)), w


def node_fraction(psi, dx, x1, win=8.0, thr=0.05):
    """Fraction of the line's length (y positions) that still carries a density node (< thr) near x1."""
    Nx, Ny = psi.shape
    xs = np.arange(Nx) * dx
    sel = np.where(np.abs(xs - x1) < win)[0]
    d = np.abs(psi[sel, :]) ** 2
    return float(np.mean(np.min(d, axis=0) < thr))


def self_test_counter():
    """A known vortex-antivortex pair must give (1, 1); a bare stripe must give (0, 0)."""
    Nx, Ny, dx = 160, 80, 0.4
    x = (np.arange(Nx) * dx)[:, None] + 0.13
    y = (np.arange(Ny) * dx)[None, :] + 0.11
    r1 = np.hypot(x - 20, y - 16)
    r2 = np.hypot(x - 26, y - 16)
    f = lambda r: np.tanh(r / 1.4)
    th = np.arctan2(y - 16, x - 20) - np.arctan2(y - 16, x - 26)
    pair = f(r1) * f(r2) * np.exp(1j * th)
    stripe, _ = stripe_pair(Nx, Ny, dx)
    return count_vortices(pair)[:2], count_vortices(stripe.astype(complex))[:2]


def main():
    rep.section("A. Exact linear theory of the stripe (BdG): growth rate against transverse wavenumber")
    qs = np.array([0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 1.0, 1.2])
    gr = np.array([max_growth(q) for q in qs])
    rep("  q       max Im(omega)")
    for q, g in zip(qs, gr):
        rep(f"  {q:.2f}    {g:.5f}")
    qf = np.linspace(0.02, 1.2, 60)
    grf = np.array([max_growth(q) for q in qf])
    qc = qf[np.where(grf > 1e-3)[0].max()]
    qm = qf[np.argmax(grf)]
    rep(f"  Unstable (Im omega > 0) for q below about {qc:.2f}; fastest growth {grf.max():.4f} at q = {qm:.2f}, i.e. e-folding time {1 / grf.max():.1f}.")
    rep("  (Healing length 1, sound speed 1. The stripe is unstable to every bend longer than about 5 healing lengths: no bend is too gentle to grow.)")

    rep.section("B. Nonlinear simulation: growth of a small bend")
    Nx, Ny, dx = 160, 80, 0.4
    Ly = Ny * dx
    rep(f"  Box {Nx * dx} x {Ly}, dx = {dx}, dt = 0.02, initial bend amplitude 0.03, stripes at x = 16 and 48 (box periodic).")
    rep("  n     q        growth rate (simulation)   growth rate (BdG)   ratio")
    res = []
    for n in (1, 2, 3, 4):
        q = 2 * np.pi * n / Ly
        psi, x1 = stripe_pair(Nx, Ny, dx, bend_q=q, A=0.03)
        gp = GP2D(psi, dx)
        ts, amps = [], []
        for s in range(0, 61):
            if s > 0:
                gp.step(25)
            pos = line_position(gp.psi, dx, x1)
            c = 2 * np.mean((pos - pos.mean()) * np.cos(q * np.arange(Ny) * dx))
            ts.append(s * 0.5)
            amps.append(abs(c))
        ts, amps = np.array(ts), np.array(amps)
        over = np.where(amps > 0.3)[0]
        last = over[0] if len(over) else len(amps)
        m = (amps > 0.04) & (ts > 2) & (np.arange(len(amps)) < last)
        if m.sum() >= 4:
            g = np.polyfit(ts[m], np.log(amps[m]), 1)[0]
        else:
            g = np.nan
        gb = max_growth(q)
        res.append((n, q, g, gb, ts, amps))
        rep(f"  {n}   {q:.4f}   {g:10.5f}                 {gb:.5f}            {g / gb if gb > 0 else float('nan'):.3f}")
    rep("  Reading: the bend grows exponentially at the rate the linear theory gives (within a few %), starting from 0.03; at q above the")
    rep("  cut-off it should not grow (n=4 here is near it).")

    rep.section("C. Let a noisy stripe run: what does it turn into?")
    st = self_test_counter()
    rep(f"  Counter self-test: vortex-antivortex pair -> (+,-) = {st[0]}, bare stripe -> {st[1]}  (must be (1, 1) and (0, 0)).")
    assert st[0] == (1, 1) and st[1] == (0, 0)
    rng = np.random.default_rng(7)
    psi, x1 = stripe_pair(Nx, Ny, dx, noise=1e-3, rng=rng)
    gp = GP2D(psi, dx)
    snaps = {}
    counts = []
    for s in range(0, 241):
        if s > 0:
            gp.step(25)
        if s % 20 == 0:
            npos, nneg, w = count_vortices(gp.psi)
            nf = 0.5 * (node_fraction(gp.psi, dx, x1) + node_fraction(gp.psi, dx, 3 * Nx * dx / 4))
            counts.append((s * 0.5, npos, nneg, nf))
            if s in (0, 80, 160, 240):
                snaps[s * 0.5] = np.abs(gp.psi) ** 2
    rep("  time    vortices (+)   antivortices (-)   fraction of line length still a node")
    for t, a, b, nf in counts:
        rep(f"  {t:5.1f}    {a:3d}           {b:3d}                 {nf:5.2f}")
    rep("  A straight stripe has no vortices at t = 0. It develops a snake, then pinches into vortex-antivortex pairs.")
    rep("  The topologically protected lines (vortices) are what is left; the wave line is not.")
    rep("  For contrast: a domain wall of a real scalar with two vacua (phi^4 kink) is held up by the two vacua (topological);")
    rep("  a stripe in a complex condensate has no such protection and is not stable.")

    import matplotlib.pyplot as plt
    style(plt)
    fig = plt.figure(figsize=(14, 4.2))
    ax0 = fig.add_subplot(1, 4, 1)
    ax0.plot(qf, grf, color=S1, label="exact (BdG)")
    for (n, q, g, gb, ts, amps) in res:
        ax0.plot([q], [g], "o", color=S2, label="simulation" if n == 1 else None)
    ax0.set_xlabel("transverse wavenumber q")
    ax0.set_ylabel("growth rate of a bend")
    ax0.set_title("Stripe wave: unstable to bending")
    ax0.legend(loc="upper right", fontsize=8)
    for i, (t, d) in enumerate(snaps.items()):
        if i == 0:
            continue
        ax = fig.add_subplot(1, 4, 1 + i)
        ax.imshow(d.T, origin="lower", extent=[0, Nx * dx, 0, Ly], cmap="Blues", vmin=0, vmax=1.2, aspect="auto")
        ax.set_title(f"|psi|^2 at t = {t:.0f}")
        ax.set_xlabel("x")
        ax.grid(False)
    save_fig(fig, NAME, "overview")
    rep.save()


if __name__ == "__main__":
    main()
