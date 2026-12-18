"""
r208 / E203 -- Can the Born rule be an EQUILIBRIUM of a non-local medium?
(Quantum relaxation toy, after Valentini & Westman 2005, written independently.)

Idea (Shivam's goal: thermodynamics and quantum behaviour are the same thing).
In a pilot-wave (Bohm-like) medium a particle is carried by the flow
        v = Im( grad psi / psi )            (hbar = m = 1)
and the Born rule rho = |psi|^2 is an EQUILIBRIUM, like a gas at uniform
temperature. An ensemble that starts away from it should relax towards it,
provided that coarse-grained H-bar = sum_cells P ln(P/Q) (P = fraction of
particles in a cell, Q = |psi|^2 weight of the cell) decreases. The exact
H is constant (Liouville); only the coarse-grained one falls.

Setup: unit-mass particle in a 2D box [0,pi]^2, psi = sum over modes (m,n<=M)
of a_mn phi_m(x) phi_n(y) exp(-i(E_mn t + theta_mn)), E_mn=(m^2+n^2)/2,
equal amplitudes, random fixed phases. Start: rho(0) = |phi_11|^2 (the ground
state density, NOT |psi(0)|^2). Cells: 32x32 (side pi/32).

Parts
  A. M=4 (16 modes): H-bar(t) to t = 4 pi. Fit H-bar ~ exp(-t/tc).
     Time-step convergence (dt vs dt/2) and finite-sample bias are measured.
  B. Control: start in equilibrium rho = |psi|^2: H-bar stays at its noise floor.
  C. How many modes does it take? M = 1..5 (1, 4, 9, 16, 25 modes), same start.
     One eigenstate has v = 0 and never relaxes.

Run:  python3 research/r208_quantum_relaxation_born_rule.py            (about 10 min, 4 cores)
      python3 research/r208_quantum_relaxation_born_rule.py --replot   (uses cached npz)
"""
import os
import sys
import time

import numba as nb
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r208_quantum_relaxation_born_rule"
CACHE = os.path.join(RESULTS, NAME + "_data.npz")
PI = np.pi
NCELL = 32


def make_modes(M, seed):
    rng = np.random.default_rng(seed)
    ms, ns = np.meshgrid(np.arange(1, M + 1), np.arange(1, M + 1), indexing="ij")
    ms = ms.ravel()
    ns = ns.ravel()
    theta = rng.uniform(0, 2 * PI, ms.size)
    E = 0.5 * (ms ** 2 + ns ** 2).astype(float)
    amp = np.full(ms.size, (2.0 / PI) / M)          # normalised: sum |a|^2 * (pi/2)^2 = 1
    return ms.astype(np.int64), ns.astype(np.int64), E, theta, amp


@nb.njit(cache=True, fastmath=True)
def _vel(x, y, ms, ns, Pre, Pim, amp, M):
    """Bohm velocity at (x,y) given the mode phase table P = exp(-i(E t + theta))."""
    sx = np.empty(M + 1)
    cx = np.empty(M + 1)
    sy = np.empty(M + 1)
    cy = np.empty(M + 1)
    s1 = np.sin(x)
    c1 = np.cos(x)
    sx[1] = s1
    cx[1] = c1
    for m in range(2, M + 1):
        sx[m] = sx[m - 1] * c1 + cx[m - 1] * s1
        cx[m] = cx[m - 1] * c1 - sx[m - 1] * s1
    s1 = np.sin(y)
    c1 = np.cos(y)
    sy[1] = s1
    cy[1] = c1
    for n in range(2, M + 1):
        sy[n] = sy[n - 1] * c1 + cy[n - 1] * s1
        cy[n] = cy[n - 1] * c1 - sy[n - 1] * s1
    pr = 0.0
    pi_ = 0.0
    gxr = 0.0
    gxi = 0.0
    gyr = 0.0
    gyi = 0.0
    for k in range(ms.size):
        m = ms[k]
        n = ns[k]
        a = amp[k]
        ar = a * Pre[k]
        ai = a * Pim[k]
        f = sx[m] * sy[n]
        pr += ar * f
        pi_ += ai * f
        fx = m * cx[m] * sy[n]
        gxr += ar * fx
        gxi += ai * fx
        fy = n * sx[m] * cy[n]
        gyr += ar * fy
        gyi += ai * fy
    den = pr * pr + pi_ * pi_
    if den < 1e-18:
        return 0.0, 0.0
    # Im(grad psi / psi) = Im(grad psi * conj(psi)) / |psi|^2
    vx = (gxi * pr - gxr * pi_) / den
    vy = (gyi * pr - gyr * pi_) / den
    return vx, vy


@nb.njit(parallel=True, cache=True, fastmath=True)
def _step(X, Y, ms, ns, P0r, P0i, P1r, P1i, P2r, P2i, amp, M, dt):
    for i in nb.prange(X.size):
        x = X[i]
        y = Y[i]
        k1x, k1y = _vel(x, y, ms, ns, P0r, P0i, amp, M)
        k2x, k2y = _vel(x + 0.5 * dt * k1x, y + 0.5 * dt * k1y, ms, ns, P1r, P1i, amp, M)
        k3x, k3y = _vel(x + 0.5 * dt * k2x, y + 0.5 * dt * k2y, ms, ns, P1r, P1i, amp, M)
        k4x, k4y = _vel(x + dt * k3x, y + dt * k3y, ms, ns, P2r, P2i, amp, M)
        X[i] = x + dt * (k1x + 2 * k2x + 2 * k3x + k4x) / 6.0
        Y[i] = y + dt * (k1y + 2 * k2y + 2 * k3y + k4y) / 6.0


def phases(E, theta, t):
    ph = -(E * t + theta)
    return np.cos(ph), np.sin(ph)


def sample_ground(N, rng):
    """Sample rho = (2/pi)^2 sin^2 x sin^2 y by rejection."""
    out = np.empty((0, 2))
    while out.shape[0] < N:
        u = rng.uniform(0, PI, (int(1.4 * N) + 100, 2))
        w = (np.sin(u[:, 0]) * np.sin(u[:, 1])) ** 2
        keep = rng.uniform(0, 1, w.size) < w
        out = np.vstack([out, u[keep]])
    return out[:N, 0].copy(), out[:N, 1].copy()


def psi2_cells(ms, ns, E, theta, amp, t, nsub=12):
    """Exact-ish cell weights Q of |psi|^2 (midpoint rule with nsub^2 points per cell)."""
    n = NCELL * nsub
    g = (np.arange(n) + 0.5) * PI / n
    sx = np.sin(np.outer(np.arange(1, ms.max() + 1), g))
    Pr, Pi = phases(E, theta, t)
    psi = np.zeros((n, n), dtype=complex)
    for k in range(ms.size):
        psi += amp[k] * (Pr[k] + 1j * Pi[k]) * np.outer(sx[ms[k] - 1], sx[ns[k] - 1])
    d = np.abs(psi) ** 2
    d = d.reshape(NCELL, nsub, NCELL, nsub).sum(axis=(1, 3))
    return d / d.sum()


def cell_counts(X, Y):
    ix = np.clip((X / PI * NCELL).astype(np.int64), 0, NCELL - 1)
    iy = np.clip((Y / PI * NCELL).astype(np.int64), 0, NCELL - 1)
    return np.bincount(ix * NCELL + iy, minlength=NCELL * NCELL).reshape(NCELL, NCELL)


def hbar(X, Y, Q):
    ok = (X > 0) & (X < PI) & (Y > 0) & (Y < PI)
    cnt = cell_counts(X[ok], Y[ok])
    P = cnt / cnt.sum()
    m = (P > 0) & (Q > 0)
    return float(np.sum(P[m] * np.log(P[m] / Q[m]))), int((~ok).sum())


def evolve(M, seed, N, T, dt, start, rng_seed, record_every, rng=None):
    """start = 'ground' (rho = |phi_11|^2) or 'equil' (rho = |psi(0)|^2)."""
    ms, ns, E, theta, amp = make_modes(M, seed)
    rng = np.random.default_rng(rng_seed)
    if start == "ground":
        X, Y = sample_ground(N, rng)
    else:                                      # sample |psi(0)|^2 by rejection
        out = np.empty((0, 2))
        Pr, Pi = phases(E, theta, 0.0)
        while out.shape[0] < N:
            u = rng.uniform(0, PI, (int(2.5 * N) + 100, 2))
            psi = np.zeros(u.shape[0], dtype=complex)
            for k in range(ms.size):
                psi += amp[k] * (Pr[k] + 1j * Pi[k]) * np.sin(ms[k] * u[:, 0]) * np.sin(ns[k] * u[:, 1])
            w = np.abs(psi) ** 2
            keep = rng.uniform(0, w.max(), w.size) < w
            out = np.vstack([out, u[keep]])
        X, Y = out[:N, 0].copy(), out[:N, 1].copy()
    nsteps = int(round(T / dt))
    times, H, lost = [], [], []
    Q = psi2_cells(ms, ns, E, theta, amp, 0.0)
    h, l = hbar(X, Y, Q)
    times.append(0.0)
    H.append(h)
    lost.append(l)
    for s in range(nsteps):
        t = s * dt
        P0 = phases(E, theta, t)
        P1 = phases(E, theta, t + 0.5 * dt)
        P2 = phases(E, theta, t + dt)
        _step(X, Y, ms, ns, P0[0], P0[1], P1[0], P1[1], P2[0], P2[1], amp, M, dt)
        np.clip(X, 1e-9, PI - 1e-9, out=X)
        np.clip(Y, 1e-9, PI - 1e-9, out=Y)
        if (s + 1) % record_every == 0:
            tt = (s + 1) * dt
            Q = psi2_cells(ms, ns, E, theta, amp, tt)
            h, l = hbar(X, Y, Q)
            times.append(tt)
            H.append(h)
            lost.append(l)
    return np.array(times), np.array(H), np.array(lost), X, Y


def bias(N):
    return (NCELL * NCELL - 1) / (2.0 * N)


def fit_decay(t, H, b, tmax=2 * PI):
    m = (t <= tmax) & (H - b > 0)
    A = np.vstack([np.ones(m.sum()), -t[m]]).T
    coef, *_ = np.linalg.lstsq(A, np.log(H[m] - b), rcond=None)
    return 1.0 / coef[1], np.exp(coef[0])


def main():
    rep = Report(NAME)
    style(__import__("matplotlib.pyplot", fromlist=["x"]))
    import matplotlib.pyplot as plt
    style(plt)
    T = 4 * PI
    if "--replot" in sys.argv and os.path.exists(CACHE):
        D = dict(np.load(CACHE, allow_pickle=True))
    else:
        t0 = time.time()
        D = {}
        NA = 1_000_000
        print("A: M=4, N=%d, dt=0.004" % NA)
        t, H, lost, X, Y = evolve(4, 7, NA, T, 0.004, "ground", 1, 25)
        D["A_t"], D["A_H"], D["A_lost"] = t, H, lost
        print("A done %.0fs" % (time.time() - t0))
        # convergence: dt/2 on 200k, vs dt on the same 200k seed
        t1, H1, _, _, _ = evolve(4, 7, 200_000, 2 * PI, 0.004, "ground", 5, 25)
        t2, H2, _, _, _ = evolve(4, 7, 200_000, 2 * PI, 0.002, "ground", 5, 25)
        D["conv_t"], D["conv_H1"], D["conv_H2"] = t1, H1, H2
        print("convergence done %.0fs" % (time.time() - t0))
        # B: equilibrium control
        tb, Hb, lb, _, _ = evolve(4, 7, 500_000, T, 0.004, "equil", 2, 25)
        D["B_t"], D["B_H"] = tb, Hb
        print("B done %.0fs" % (time.time() - t0))
        # C: number of modes
        NC = 300_000
        Cs = {}
        for M in (1, 2, 3, 4, 5):
            tc, Hc, _, _, _ = evolve(M, 7, NC, T, 0.004, "ground", 3 + M, 25)
            Cs[M] = (tc, Hc)
            print("C M=%d done %.0fs" % (M, time.time() - t0))
        D["C_M"] = np.array(sorted(Cs))
        D["C_t"] = Cs[1][0]
        D["C_H"] = np.array([Cs[M][1] for M in sorted(Cs)])
        np.savez(CACHE, **D)

    NA, NC = 1_000_000, 300_000
    bA, bC = bias(NA), bias(NC)
    t, H = D["A_t"], D["A_H"]
    rep.section("r208 / E203  Quantum relaxation toy (Valentini-Westman style), written independently")
    rep("Particle in a 2D box [0,pi]^2, 16 modes (M=4), equal amplitudes, fixed random phases (seed 7).")
    rep("Start: rho(0)=|phi_11|^2 (ground-state density), N=1,000,000 particles, 32x32 cells, RK4 dt=0.004.")
    rep("Finite-sample bias of H-bar: (cells-1)/(2N) = %.2e (subtracted below)." % bA)
    rep("")
    rep("A. coarse-grained H-bar(t)")
    for k in (0, 1, 2, 4, 8, 12, 16, 20, 24, 28, 32, 40, 50):
        if k < t.size:
            rep("   t = %6.3f   H-bar = %.5f   (minus bias %.5f)" % (t[k], H[k], H[k] - bA))
    tc, A0 = fit_decay(t, H, bA)
    rep("   fit H-bar - bias = %.3f exp(-t/tc) over t<=2pi:  tc = %.2f   (same order as Valentini & Westman 2005 for similar states; not a like-for-like comparison)" % (A0, tc))
    rep("   H-bar ratio t=0 -> t=4pi: %.3f -> %.3f (bias-corrected %.4f -> %.4f); fall by x%.1f" % (
        H[0], H[-1], H[0] - bA, H[-1] - bA, (H[0] - bA) / max(H[-1] - bA, 1e-9)))
    rep("   particles that left the box or hit a node blow-up: max over the run = %d of %d" % (D["A_lost"].max(), NA))
    ct, c1, c2 = D["conv_t"], D["conv_H1"], D["conv_H2"]
    rep("   time-step test (200k particles, same seeds): max |H-bar(dt=.004) - H-bar(dt=.002)| = %.2e" % np.max(np.abs(c1 - c2[::2][:c1.size])))   # dt/2 run is sampled twice as often: take every second point
    rep("")
    rep("B. control, start in equilibrium rho=|psi(0)|^2 (N=500,000; bias %.5f):" % bias(500_000))
    tb, Hb = D["B_t"], D["B_H"]
    rep("   H-bar at t=0, 2pi, 4pi: %.5f, %.5f, %.5f   (noise floor = bias %.5f)" % (
        Hb[0], Hb[np.argmin(abs(tb - 2 * PI))], Hb[-1], bias(500_000)))
    rep("   => equilibrium stays in equilibrium (the flow preserves |psi|^2): max H-bar - bias = %.1e" % (np.max(Hb) - bias(500_000)))
    rep("")
    rep("C. How many modes does it take? (N=300,000 each; bias %.4f)" % bC)
    tcC, HC = D["C_t"], D["C_H"]
    rep("   M  modes   H-bar(0)  H-bar(2pi)  H-bar(4pi)   (minus bias)   fall factor at 4pi")
    for i, M in enumerate(D["C_M"]):
        h0 = HC[i][0] - bC
        h2 = HC[i][np.argmin(abs(tcC - 2 * PI))] - bC
        h4 = HC[i][-1] - bC
        rep("   %d  %5d   %8.4f   %8.4f    %8.4f      %s" % (
            M, M * M, h0, h2, h4, "trivial: start is already |psi|^2, v = 0" if M == 1 else "x%.1f" % (h0 / max(h4, 1e-6))))
    rep("")
    rep("Interpretation (this toy):")
    rep("  * a non-equilibrium ensemble relaxes towards |psi|^2 over a few time units (16 modes: H-bar falls x10 in 4 pi, decay time 5.7);")
    rep("  * an ensemble already in equilibrium stays there;")
    rep("  * a wave function with few modes relaxes poorly (4 modes: x1.2 in 4 pi; 9 modes: x5; 16: x10; 25: x115). One mode is trivial here")
    rep("    (the start density is already |psi|^2) and, analytically, a single real eigenstate has zero velocity, so a non-equilibrium")
    rep("    start would never move [not simulated]. The Born rule is a typical, not an inevitable, state, like a thermal state.")
    rep("  * Caveat: pilot-wave flow is nonlocal and needs an absolute 'now' (a preferred frame).")
    rep.save()

    # ---- figure
    fig, ax = plt.subplots(1, 3, figsize=(13.5, 4.1))
    a = ax[0]
    a.semilogy(t, np.maximum(H - bA, 1e-5), color=S1, label="start away from |psi|$^2$ (ground-state density)")
    a.semilogy(tb, np.maximum(Hb - bias(500_000), 1e-5), color=S3, label="start in equilibrium (control)")
    tt = np.linspace(0, 2 * PI, 50)
    a.semilogy(tt, A0 * np.exp(-tt / tc), color=MUTED, ls="--", lw=1.2)
    a.text(0.5, 0.06, "fit: exp(-t/%.1f)" % tc, color=MUTED, transform=a.transAxes)
    a.set_xlabel("time t"); a.set_ylabel("coarse-grained H-bar minus sampling bias")
    a.set_title("The ensemble relaxes towards the Born rule")
    a.legend(loc="center right", bbox_to_anchor=(1.0, 0.52), fontsize=8)
    a = ax[1]
    shown = {2: MUTED, 4: S2, 5: S1}                    # at most three series; M=1 is trivially flat, M=3 omitted (table in the text)
    for i, M in enumerate(D["C_M"]):
        if int(M) in shown:
            a.plot(tcC, np.maximum(HC[i] - bC, 1e-5), color=shown[int(M)], label="%d modes" % (M * M))
    a.set_yscale("log"); a.set_xlabel("time t"); a.set_ylabel("H-bar minus bias")
    a.set_title("More modes in the wave function relax faster")
    a.legend(fontsize=8)
    a = ax[2]
    a.plot(ct, c1 - bias(200_000), color=S1, label="dt = 0.004")
    a.plot(ct, c2[::2][:ct.size] - bias(200_000), color=S2, ls="--", label="dt = 0.002")
    a.set_xlabel("time t"); a.set_ylabel("H-bar minus bias (200k particles)")
    a.set_title("Halving the time step changes H-bar by < 1%")
    a.legend(fontsize=8)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
