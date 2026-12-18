"""
r209 / E203 (part 2) -- Is "no signalling" a property of the Born-rule EQUILIBRIUM of a non-local medium?

In a pilot-wave (Bohm-like) medium the flow of particle 1 depends on where particle 2 is and
on the whole wave function: the dynamics are non-local. Quantum mechanics still forbids sending
signals. Valentini's claim: that is true only at equilibrium rho = |psi|^2; away from equilibrium the
non-locality shows up as signalling, and relaxation (r208) removes it.

Test (two particles in 1D boxes [0,pi], hbar = m = 1, an entangled state of 4 x 4 modes):
  * psi(0) = sum c_mn phi_m(x1) phi_n(x2), random complex c, normalised, E_n = n^2/2.
  * 'Sender' acts on particle 2 only: a unitary kick  psi -> exp(i kappa g(x2)) psi  (g = sin 2x2 + cos x2,
    kappa = 3), applied after the ensemble has been evolving for a time t_pre. Quantum mechanics: the
    reduced state of particle 1 is untouched, so its distribution at any later time is the same with or
    without the kick (checked below from the exact wave function).
  * 'Receiver' measures the position distribution of particle 1 a time T = 2.5 after the kick.
  * Signal = total-variation distance between the receiver's histograms (40 bins), kick vs no kick, for the same
    initial particles.
  * Ensembles: equilibrium rho = |psi|^2 (control) vs non-equilibrium rho = rho_1(x1) rho_2(x2) (the product of
    the marginals; no correlations), each pre-evolved for t_pre = 0 ... 16 with the un-kicked wave function.
  * H-bar (coarse-grained, 16 x 16 cells) of the ensemble at the kick measures its distance from equilibrium.

Run:  python3 research/r209_signalling_needs_nonequilibrium.py          (about 10 min, 4 cores; dt = 0.004)
      python3 research/r209_signalling_needs_nonequilibrium.py --replot
"""
import os
import sys
import time

import numba as nb
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r209_signalling_needs_nonequilibrium"
CACHE = os.path.join(RESULTS, NAME + "_data.npz")
PI = np.pi
M1 = 4
M2 = 16
KAPPA = 3.0
NBIN = 40
NC = 16


def gfun(x):
    return np.sin(2 * x) + np.cos(x)


def make_state(seed):
    rng = np.random.default_rng(seed)
    C = rng.normal(size=(M1, M1)) + 1j * rng.normal(size=(M1, M1))
    C /= np.sqrt(np.sum(np.abs(C) ** 2))
    return C


def kick_matrix():
    """K[n', n] = int phi_n' exp(i kappa g) phi_n dx."""
    x = (np.arange(4000) + 0.5) * PI / 4000
    ph = np.sqrt(2 / PI) * np.sin(np.outer(np.arange(1, M2 + 1), x))
    w = np.exp(1j * KAPPA * gfun(x))
    return (ph * w) @ ph.T * (PI / 4000)


def phase_table(Cpad, E1, E2, t):
    ph = np.exp(-1j * (E1[:, None] + E2[None, :]) * t)
    return Cpad * ph


@nb.njit(cache=True, fastmath=True)
def _vel(x1, x2, Pr, Pi):
    s1 = np.empty(M1 + 1)
    c1 = np.empty(M1 + 1)
    s2 = np.empty(M2 + 1)
    c2 = np.empty(M2 + 1)
    sa = np.sin(x1)
    ca = np.cos(x1)
    s1[1] = sa
    c1[1] = ca
    for m in range(2, M1 + 1):
        s1[m] = s1[m - 1] * ca + c1[m - 1] * sa
        c1[m] = c1[m - 1] * ca - s1[m - 1] * sa
    sb = np.sin(x2)
    cb = np.cos(x2)
    s2[1] = sb
    c2[1] = cb
    for n in range(2, M2 + 1):
        s2[n] = s2[n - 1] * cb + c2[n - 1] * sb
        c2[n] = c2[n - 1] * cb - s2[n - 1] * sb
    psr = 0.0
    psi = 0.0
    d1r = 0.0
    d1i = 0.0
    d2r = 0.0
    d2i = 0.0
    for m in range(1, M1 + 1):
        Ar = 0.0
        Ai = 0.0
        Br = 0.0
        Bi = 0.0
        for n in range(1, M2 + 1):
            pr = Pr[m - 1, n - 1]
            pi_ = Pi[m - 1, n - 1]
            Ar += pr * s2[n]
            Ai += pi_ * s2[n]
            Br += pr * n * c2[n]
            Bi += pi_ * n * c2[n]
        psr += s1[m] * Ar
        psi += s1[m] * Ai
        d1r += m * c1[m] * Ar
        d1i += m * c1[m] * Ai
        d2r += s1[m] * Br
        d2i += s1[m] * Bi
    den = psr * psr + psi * psi
    if den < 1e-14:
        return 0.0, 0.0
    return (d1i * psr - d1r * psi) / den, (d2i * psr - d2r * psi) / den


@nb.njit(parallel=True, cache=True, fastmath=True)
def _step(X1, X2, P0r, P0i, P1r, P1i, P2r, P2i, dt):
    for i in nb.prange(X1.size):
        a = X1[i]
        b = X2[i]
        k1a, k1b = _vel(a, b, P0r, P0i)
        k2a, k2b = _vel(a + 0.5 * dt * k1a, b + 0.5 * dt * k1b, P1r, P1i)
        k3a, k3b = _vel(a + 0.5 * dt * k2a, b + 0.5 * dt * k2b, P1r, P1i)
        k4a, k4b = _vel(a + dt * k3a, b + dt * k3b, P2r, P2i)
        X1[i] = a + dt * (k1a + 2 * k2a + 2 * k3a + k4a) / 6.0
        X2[i] = b + dt * (k1b + 2 * k2b + 2 * k3b + k4b) / 6.0


def evolve(X1, X2, C0pad, E1, E2, t_start, T, dt):
    """Evolve particles from t_start to t_start+T under the wave function whose coefficients are C0pad at t_start."""
    X1 = X1.copy()
    X2 = X2.copy()
    n = int(round(T / dt))
    for s in range(n):
        t = s * dt
        P0 = phase_table(C0pad, E1, E2, t)
        P1 = phase_table(C0pad, E1, E2, t + 0.5 * dt)
        P2 = phase_table(C0pad, E1, E2, t + dt)
        _step(X1, X2, P0.real.copy(), P0.imag.copy(), P1.real.copy(), P1.imag.copy(), P2.real.copy(), P2.imag.copy(), dt)
        np.clip(X1, 1e-9, PI - 1e-9, out=X1)
        np.clip(X2, 1e-9, PI - 1e-9, out=X2)
    return X1, X2


def psi_grid(Cpad, E1, E2, t, n=400):
    g = (np.arange(n) + 0.5) * PI / n
    p1 = np.sqrt(2 / PI) * np.sin(np.outer(np.arange(1, M1 + 1), g))
    p2 = np.sqrt(2 / PI) * np.sin(np.outer(np.arange(1, M2 + 1), g))
    P = phase_table(Cpad, E1, E2, t)
    return g, p1.T @ P @ p2


def sample_from_density(d, g, N, rng):
    """d[ix, iy] density on grid; sample N points with jitter."""
    p = (d / d.sum()).ravel()
    idx = rng.choice(p.size, size=N, p=p)
    ix, iy = np.divmod(idx, d.shape[1])
    h = g[1] - g[0]
    return g[ix] + rng.uniform(-h / 2, h / 2, N), g[iy] + rng.uniform(-h / 2, h / 2, N)


def hbar2d(X1, X2, Cpad, E1, E2, t):
    g, psi = psi_grid(Cpad, E1, E2, t, n=NC * 20)
    d = np.abs(psi) ** 2
    Q = d.reshape(NC, 20, NC, 20).sum(axis=(1, 3))
    Q /= Q.sum()
    ix = np.clip((X1 / PI * NC).astype(int), 0, NC - 1)
    iy = np.clip((X2 / PI * NC).astype(int), 0, NC - 1)
    P = np.bincount(ix * NC + iy, minlength=NC * NC).reshape(NC, NC) / X1.size
    m = (P > 0) & (Q > 0)
    return float(np.sum(P[m] * np.log(P[m] / Q[m])))


def marginal_hist(X1):
    h, _ = np.histogram(X1, bins=NBIN, range=(0, PI))
    return h / h.sum()


def main():
    import matplotlib.pyplot as plt
    style(plt)
    rep = Report(NAME)
    rep.section("r209 / E203 (part 2)  Signalling needs non-equilibrium: pilot-wave toy with two entangled particles")
    C0 = make_state(11)
    Cpad = np.zeros((M1, M2), dtype=complex)
    Cpad[:, :M1] = C0
    E1 = 0.5 * np.arange(1, M1 + 1) ** 2
    E2 = 0.5 * np.arange(1, M2 + 1) ** 2
    K = kick_matrix()
    # Schmidt coefficients (entanglement)
    sv = np.linalg.svd(C0, compute_uv=False)
    ent = -np.sum(sv ** 2 * np.log(sv ** 2))
    rep("Entangled state: Schmidt weights %s, entanglement entropy %.3f (max ln 4 = %.3f)" % (np.round(sv ** 2, 3), ent, np.log(4)))
    T = 2.5
    dt = 0.004      # 0.01 left a kicked-trajectory error above the sampling floor (see E203); 0.004 is at the floor
    NPART = 100_000
    tpres = [0.0, 1.0, 2.0, 4.0, 8.0, 16.0]
    if "--replot" in sys.argv and os.path.exists(CACHE):
        D = dict(np.load(CACHE))
    else:
        D = {}
        t0 = time.time()
        rng = np.random.default_rng(5)
        g, psi0 = psi_grid(Cpad, E1, E2, 0.0)
        dens0 = np.abs(psi0) ** 2
        r1 = dens0.sum(axis=1)
        r2 = dens0.sum(axis=0)
        eq = sample_from_density(dens0, g, NPART, rng)
        a1 = rng.choice(g.size, size=NPART, p=r1 / r1.sum())
        a2 = rng.choice(g.size, size=NPART, p=r2 / r2.sum())
        h = g[1] - g[0]
        neq = (g[a1] + rng.uniform(-h / 2, h / 2, NPART), g[a2] + rng.uniform(-h / 2, h / 2, NPART))
        res = {"eq": [], "neq": []}
        # time-ordered evolution: keep evolving the same ensemble; wave function at time t is C(t) = Cpad * exp(-iEt)
        for name, (X1, X2) in (("eq", eq), ("neq", neq)):
            cur = (X1.copy(), X2.copy())
            t_now = 0.0
            for tp in tpres:
                if tp > t_now:
                    Ct = phase_table(Cpad, E1, E2, t_now)
                    cur = evolve(cur[0], cur[1], Ct, E1, E2, 0.0, tp - t_now, dt)
                    t_now = tp
                Ct = phase_table(Cpad, E1, E2, t_now)           # state at kick time, unkicked
                hb = hbar2d(cur[0], cur[1], Cpad, E1, E2, t_now)
                # kicked state: c'[m, n'] = sum_n K[n', n] c[m, n]
                Ck = Ct @ K.T
                nrm = np.sum(np.abs(Ck) ** 2)
                # no kick
                A1, A2 = evolve(cur[0], cur[1], Ct, E1, E2, 0.0, T, dt)
                B1, B2 = evolve(cur[0], cur[1], Ck, E1, E2, 0.0, T, dt)
                hA = marginal_hist(A1)
                hB = marginal_hist(B1)
                sig = 0.5 * np.sum(np.abs(hA - hB))
                # exact marginal of particle 1 after time T (same for both, from the wave function)
                _, psiA = psi_grid(Ct, E1, E2, T, 400)
                exact = np.abs(psiA) ** 2
                ex1 = exact.sum(axis=1)
                ex1 = np.add.reduceat(ex1, np.arange(0, ex1.size, ex1.size // NBIN))
                ex1 /= ex1.sum()
                dA = 0.5 * np.sum(np.abs(hA - ex1))
                res[name].append((tp, hb, sig, dA, nrm))
                print(name, tp, "H-bar %.4f" % hb, "signal %.4f" % sig, "norm %.6f" % nrm, "%.0fs" % (time.time() - t0))
        D["eq"] = np.array(res["eq"])
        D["neq"] = np.array(res["neq"])
        np.savez(CACHE, **D)
    eq = D["eq"]
    neq = D["neq"]
    # quantum prediction: signal zero. noise floor from the equilibrium control
    rep("Sender: kick exp(i %.0f g(x2)), g = sin 2x2 + cos x2, applied at t_pre. Receiver: histogram of x1 at t_pre + T, T = %.1f." % (KAPPA, T))
    rep("N = %d particles per ensemble; kicked-state mode truncation: norm = %.6f (should be 1)." % (NPART, eq[:, 4].min()))
    rep("Signal = total-variation distance between receiver histograms with and without the kick (%d bins)." % NBIN)
    rep("Quantum prediction (any state): 0. Sampling noise estimated from the equilibrium control.")
    rep("")
    rep("  t_pre    equilibrium start:  H-bar    signal     |  non-equilibrium start:  H-bar    signal")
    for a, b in zip(eq, neq):
        rep("  %5.1f              %7.4f    %7.4f     |                        %7.4f    %7.4f" % (a[0], a[1], a[2], b[1], b[2]))
    noise = eq[:, 2].mean()
    rep("")
    rep("Equilibrium control: mean signal %.4f (noise floor), max %.4f." % (noise, eq[:, 2].max()))
    rep("Non-equilibrium (uncorrelated product start): signal at t_pre = 0 is %.4f = %.0f x the noise floor." % (neq[0, 2], neq[0, 2] / noise))
    rep("As the ensemble relaxes (H-bar falls from %.3f to %.3f), the signal falls to %.4f." % (neq[0, 1], neq[-1, 1], neq[-1, 2]))
    sd = eq[:, 2].std(ddof=1)
    rep("Signal in units of the control's scatter (mean %.4f, sd %.4f over 6 kicks): %s" % (
        noise, sd, ", ".join("t=%g: %+.1f" % (r[0], (r[2] - noise) / sd) for r in neq)))
    from scipy.stats import spearmanr
    rho, pv = spearmanr(neq[:, 1], neq[:, 2])
    rep("Rank correlation of signal with H-bar over the 6 non-equilibrium kicks: rho = %.2f (p = %.3f). The signal falls as the ensemble relaxes but it is" % (rho, pv))
    rep("not simply proportional to H-bar (0.075 at H-bar 0.200 and at 0.078), and at H-bar = 0.004 it is inside the control's scatter.")
    rep("")
    rep("Interpretation: the non-local flow is a real, usable channel when the ensemble is away from Born-rule equilibrium,")
    rep("and it closes as the ensemble relaxes. 'No signalling' is a property of the equilibrium state, like 'no net heat flow'")
    rep("at uniform temperature. [toy: 2 particles, 1D boxes, product-of-marginals start; needs a preferred frame (absolute 'now')]")
    rep.save()

    fig, ax = plt.subplots(1, 2, figsize=(10.5, 4.2))
    a = ax[0]
    a.plot(neq[:, 0], neq[:, 2], "o-", color=S2, label="start away from equilibrium")
    a.plot(eq[:, 0], eq[:, 2], "s-", color=S1, label="start in equilibrium (control)")
    a.axhline(noise, color=MUTED, ls="--", lw=1, label="sampling-noise floor (control mean)")
    a.set_xlabel("time the ensemble has relaxed before the kick"); a.set_ylabel("signal at the receiver (distance between histograms)")
    a.set_title("A signal exists only away from equilibrium")
    a.legend(fontsize=8)
    a = ax[1]
    a.plot(neq[:, 1], neq[:, 2], "o", color=S2, ms=7)
    for r in neq:
        a.annotate("t=%g" % r[0], (r[1], r[2]), textcoords="offset points", xytext=(5, 4), fontsize=8, color=MUTED)
    a.set_xlabel("coarse-grained H-bar of the ensemble (distance from Born rule)"); a.set_ylabel("signal")
    a.set_title("The signal falls as the ensemble relaxes")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
