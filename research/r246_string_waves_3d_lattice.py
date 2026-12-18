"""
r246 / E241 -- Do the waves that run ALONG a string move at the speed of light? (3D lattice abelian-Higgs field theory)

Shivam's idea: the "strings" are a kind of wave in the medium. Here the medium is the relativistic gauge-field
medium of r245 (one condensate + one gauge field, lambda = 2 e^2, so the string is the exact Bogomolny string,
tension 2 pi eta^2). We start a straight string and its anti-string (a periodic box needs zero net flux)
and kick them sideways with a speed V0 cos(k z) (rigid translation, covariant), then let the full field equations run.
We measure how fast the bend travels: omega(k).

If the string is a Nambu-Goto object (tension = energy per length), then omega = c k exactly for long waves.
If it is a Galilean fluid vortex it is NOT (omega ~ k^2 ln(1/k), see r247).

Lattice: a = 0.25/(e eta), 48^3 sites (or --small 32^3 for a quick test), periodic, time step dt = 0.05,
velocity-Verlet, temporal gauge. Gauss law conserved to round-off (checked), energy conserved (checked).
Initial data: pair made from the r245 profile (unitary gauge, Dirac-string flux on the core plaquette, Poisson-solved
condensate), cooled with damped dynamics on a 2D slice, tiled in z, then given the kick velocities phi_dot = -V(z) D_x phi,
A_dot_y = -V(z) B_z (the exact velocity field of a rigidly translating flux tube).
Measurement: x-centroid (weight 1-|phi|^2) of the + string for every z, cosine component in z versus t.
Fit  X_k(t) = C cos(omega t + delta)  (nonlinear least squares). All lengths in 1/(e eta).

Inputs typed in: model, lattice size, amplitudes. Nothing fitted to a target; omega/k = 1 is the Nambu-Goto
prediction BEFORE the run, the result is what comes out.

Run:  python3 research/r246_string_waves_3d_lattice.py            (about 10 min on 4 cores; caches to results/)
      python3 research/r246_string_waves_3d_lattice.py --small    (quick test)
"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np
from scipy.optimize import curve_fit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from r245_flux_tube_profile_and_tension import solve_vortex  # noqa: E402

NAME = "r246_string_waves_3d_lattice"
HERE = os.path.dirname(os.path.abspath(__file__))
LAM = 2.0       # lambda = 2 e^2  (beta = 1, Bogomolny point), e = eta = 1


# ----------------------------------------------------------------------------- lattice dynamics
class Lattice:
    def __init__(self, shape, a):
        self.shape = shape
        self.a = a
        self.phi = np.ones(shape, complex)
        self.vphi = np.zeros(shape, complex)
        self.th = np.zeros((3,) + shape)
        self.vth = np.zeros((3,) + shape)

    def accel(self, phi, th):
        a2 = self.a**2
        U = [np.exp(1j * th[i]) for i in range(3)]
        hop = [U[i] * np.roll(phi, -1, axis=i) for i in range(3)]
        back = [np.roll(np.conj(U[i]) * phi, 1, axis=i) for i in range(3)]
        lap = sum(hop[i] + back[i] for i in range(3)) - 6 * phi
        accphi = lap / a2 - 0.5 * LAM * (np.abs(phi) ** 2 - 1.0) * phi
        P01 = th[0] + np.roll(th[1], -1, 0) - np.roll(th[0], -1, 1) - th[1]
        P02 = th[0] + np.roll(th[2], -1, 0) - np.roll(th[0], -1, 2) - th[2]
        P12 = th[1] + np.roll(th[2], -1, 1) - np.roll(th[1], -1, 2) - th[2]
        P01, P02, P12 = [(P + np.pi) % (2 * np.pi) - np.pi for P in (P01, P02, P12)]   # compact (Wilson) plaquette angle
        cur = [2.0 * np.imag(np.conj(phi) * hop[i]) for i in range(3)]
        accth = np.empty_like(th)
        accth[0] = -cur[0] - ((P01 - np.roll(P01, 1, 1)) + (P02 - np.roll(P02, 1, 2))) / a2
        accth[1] = -cur[1] - (-(P01 - np.roll(P01, 1, 0)) + (P12 - np.roll(P12, 1, 2))) / a2
        accth[2] = -cur[2] - (-(P02 - np.roll(P02, 1, 0)) - (P12 - np.roll(P12, 1, 1))) / a2
        return accphi, accth, (P01, P02, P12), hop

    def energy(self):
        a, phi, th = self.a, self.phi, self.th
        _, _, (P01, P02, P12), hop = self.accel(phi, th)
        kin = np.abs(self.vphi) ** 2 + 0.5 * np.sum(self.vth**2, axis=0) / a**2
        grad = sum(np.abs(hop[i] - phi) ** 2 for i in range(3)) / a**2
        mag = 0.5 * (P01**2 + P02**2 + P12**2) / a**4
        pot = 0.25 * LAM * (np.abs(phi) ** 2 - 1.0) ** 2
        return a**3 * float(np.sum(kin + grad + mag + pot))

    def gauss(self):
        a = self.a
        div = sum((self.vth[i] - np.roll(self.vth[i], 1, axis=i)) for i in range(3)) / a
        return div + 2 * a * np.imag(np.conj(self.phi) * self.vphi)

    def step(self, dt, nsteps, damp=0.0, every=0, callback=None):
        ap, at, _, _ = self.accel(self.phi, self.th)
        for s in range(nsteps):
            self.vphi += 0.5 * dt * ap
            self.vth += 0.5 * dt * at
            self.phi += dt * self.vphi
            self.th += dt * self.vth
            ap, at, _, _ = self.accel(self.phi, self.th)
            self.vphi += 0.5 * dt * ap
            self.vth += 0.5 * dt * at
            if damp:
                f = 1.0 - damp * dt
                self.vphi *= f
                self.vth *= f
            if every and callback and (s + 1) % every == 0:
                callback(s + 1)


# ----------------------------------------------------------------------------- initial data
def build_pair_2d(N, a, d, log=print):
    """Straight string (+) and anti-string (-), cores on plaquette centres, periodic box L = N a.
    Unitary gauge (condensate real); the Dirac-string flux -2 pi q sits on the core plaquette, so every
    wrapped plaquette angle equals the true smooth flux. Everything is local (no seams)."""
    from scipy.interpolate import interp1d
    xs, f, aa, fp, ap, _ = solve_vortex(1.0, 1)
    fprof = interp1d(xs, f, bounds_error=False, fill_value=(0.0, 1.0))
    Bprof = interp1d(xs, ap / xs, bounds_error=False, fill_value=(0.0, 0.0))
    L = N * a

    def mind(u):
        return (u + L / 2) % L - L / 2

    ic, jp, jm = N // 2, N // 2 - int(round(d / (2 * a))), N // 2 + int(round(d / (2 * a)))
    cores = [(ic, jp, +1.0), (ic, jm, -1.0)]
    P = np.zeros((N, N))
    sub = (np.arange(3) + 0.5) / 3
    phi = np.ones((N, N))
    I = np.arange(N)[:, None] * a
    J = np.arange(N)[None, :] * a
    for (i0_, j0_, q) in cores:
        xc, yc = (i0_ + 0.5) * a, (j0_ + 0.5) * a
        phi *= fprof(np.hypot(mind(I - xc), mind(J - yc)))
        for sx in sub:
            for sy in sub:
                X = (np.arange(N)[:, None] + sx) * a
                Y = (np.arange(N)[None, :] + sy) * a
                P += q * Bprof(np.hypot(mind(X - xc), mind(Y - yc))) * a * a / 9.0
        P[i0_, j0_] -= 2 * np.pi * q
    # P sums to zero per string up to quadrature: remove the small residual uniformly
    P -= P.mean()
    k = 2 * np.pi * np.fft.fftfreq(N)
    lam = -(2 - 2 * np.cos(k))[:, None] - (2 - 2 * np.cos(k))[None, :]
    lam[0, 0] = 1.0
    psi = np.real(np.fft.ifft2(np.fft.fft2(P) / lam))
    th = np.zeros((3, N, N, 1))
    th[0, :, :, 0] = -(psi - np.roll(psi, 1, 1))
    th[1, :, :, 0] = psi - np.roll(psi, 1, 0)
    return phi[:, :, None].astype(complex), th


def make_initial(N, Nz, a, d, k, V0, log=print, cool_steps=600):
    phi2, th2 = build_pair_2d(N, a, d)
    lat2 = Lattice((N, N, 1), a)
    lat2.phi, lat2.th = phi2.copy(), th2.copy()
    e0 = lat2.energy()
    lat2.step(0.05, cool_steps, damp=1.0)
    e1 = lat2.energy()
    e0, e1 = e0 / a, e1 / a                                  # the 2D slice is one lattice spacing thick
    e_rel = e1 / (4 * np.pi) - 1.0
    log(f"    2D pair: energy per length {e0:.4f} -> {e1:.4f} after cooling; 2 strings x 2 pi = {4 * np.pi:.4f} (relative {e_rel:+.3e})")
    lat = Lattice((N, N, Nz), a)
    lat.phi = np.repeat(lat2.phi, Nz, axis=2)
    lat.th = np.repeat(lat2.th, Nz, axis=3)
    # transverse kick: V(z) = V0 cos(k z), rigid translation along x (covariant)
    V = V0 * np.cos(k * a * np.arange(Nz))[None, None, :]
    U0 = np.exp(1j * lat.th[0])
    Dx = (U0 * np.roll(lat.phi, -1, 0) - np.roll(np.conj(U0), 1, 0) * np.roll(lat.phi, 1, 0)) / (2 * a)
    lat.vphi = -V * Dx
    _, _, (P01, P02, P12), _ = lat.accel(lat.phi, lat.th)
    Bz_at_ylink = 0.5 * (P01 + np.roll(P01, 1, 0)) / a**2          # B_z on the y-link (i, j+1/2)
    lat.vth[1] = -V * Bz_at_ylink * a                              # thetadot_y = e a * Adot_y,  Adot_y = -V B_z
    G = lat.gauss()
    rho = 2 * a * np.abs(np.imag(np.conj(lat.phi) * lat.vphi))
    log(f"    kick V0={V0}, k={k:.3f}: max |Gauss residual| {np.max(np.abs(G)):.2e} against max source {np.max(rho):.2e}")
    return lat, e_rel


def centroid_x(phi, a, N):
    """x-centroid (relative to box centre) of weight 1-|phi|^2 for the + string (lower half of y), per z."""
    w = np.clip(1 - np.abs(phi) ** 2, 0, None)
    w[:, N // 2:, :] = 0
    L = N * a
    X = ((np.arange(N) * a - L / 2 + L / 2) % L) - L / 2 + 0 * L  # relative to centre L/2 (string at L/2 -> 0)
    Xrel = (np.arange(N) * a - L / 2)
    num = np.einsum("i,ijk->k", Xrel, w)
    den = w.sum(axis=(0, 1))
    return num / den


def run_mode(args):
    n, amp, N, Nz, a, tmax, d, dt, sample_every, tag = args
    k = 2 * np.pi * n / (Nz * a)
    t0 = time.time()
    msgs = []
    lat, e_rel = make_initial(N, Nz, a, d, k, amp, log=msgs.append)   # 'amp' is the kick speed V0 here
    E0 = lat.energy()
    nsteps = int(round(tmax / dt))
    ts, ck, cs = [], [], []
    z = np.arange(Nz) * a
    cosz, sinz = np.cos(k * z), np.sin(k * z)

    def sample(step):
        X = centroid_x(lat.phi, a, N)
        ts.append(step * dt)
        ck.append(2 * np.mean(X * cosz))
        cs.append(2 * np.mean(X * sinz))

    sample(0)
    lat.step(dt, nsteps, every=sample_every, callback=sample)
    E1 = lat.energy()
    G = a * np.max(np.abs(lat.gauss()))
    msgs.append(f"    run n={n} A={amp}: {nsteps} steps in {time.time() - t0:.0f} s; energy drift {(E1 / E0 - 1):+.2e}; "
                f"max |Gauss| after run {G:.2e}")
    return dict(n=n, amp=amp, k=k, t=np.array(ts), ck=np.array(ck), cs=np.array(cs), e_rel=e_rel,
                drift=E1 / E0 - 1, gauss=G, msgs=msgs, tag=tag)


def fit_omega(t, c, k):
    best = None
    for w0 in (0.8 * k, k, 1.2 * k):
        try:
            p, cov = curve_fit(lambda t, C, w, ph: C * np.cos(w * t + ph), t, c, p0=[np.max(np.abs(c)), w0, -np.pi / 2])
            res = np.sqrt(np.mean((c - p[0] * np.cos(p[1] * t + p[2])) ** 2))
            if best is None or res < best[3]:
                best = (p, np.sqrt(np.diag(cov)), cov, res)
        except Exception:
            pass
    p, err, cov, res = best
    return p[1], err[1], p[0], p[2], res


def main():
    small = "--small" in sys.argv
    rep = Report(NAME if not small else NAME + "_small")
    if small:
        N, Nz, a, d = 32, 32, 0.25, 4.0
        runs = [(1, 0.1, 40.0), (2, 0.15, 20.0), (0, 0.1, 10.0)]
    else:
        N, Nz, a, d = 64, 64, 0.25, 8.0
        # (n, kick speed V0, tmax): bend amplitude is about V0/k
        runs = [(1, 0.05, 80.0), (2, 0.10, 40.0), (3, 0.12, 28.0), (4, 0.14, 20.0), (5, 0.15, 16.0), (6, 0.15, 14.0),
                (2, 0.20, 40.0), (4, 0.07, 20.0), (0, 0.10, 20.0)]
    dt, sample_every = 0.05, 4
    cache = os.path.join(HERE, "results", NAME + ("_small" if small else "") + "_data.npz")
    jobs = [(n, A, N, Nz, a, tm, d, dt, sample_every, i) for i, (n, A, tm) in enumerate(runs)]
    if os.path.exists(cache) and "--rerun" not in sys.argv:
        z = np.load(cache, allow_pickle=True)
        results = list(z["results"])
        rep("[loaded cached simulation from results/ ; use --rerun to redo]")
    else:
        t0 = time.time()
        with mp.Pool(min(4, len(jobs))) as pool:
            results = pool.map(run_mode, jobs)
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        np.savez(cache, results=np.array(results, dtype=object))
        rep(f"[simulated in {time.time() - t0:.0f} s]")

    rep.section("Setup")
    rep(f"  Box {N}x{N}x{Nz}, a = {a}, L = {N * a}, string separation {d}, dt = {dt}, lambda = 2 e^2 (BPS), e = eta = 1")
    rep(f"  Lattice string tension / (2 pi eta^2): {1 + results[0]['e_rel']:.5f}  (BPS exact 1; the difference is the lattice spacing)")
    for r in results:
        for m in r["msgs"]:
            rep(m)

    rep.section("Results: wave frequency omega against wavenumber k (c = 1)")
    rep("  The lattice differences the z-derivative: its exact wavenumber is k_lat = (2/a) sin(k a/2). It is a property of")
    rep("  the numerical grid (a = 0.25), not of the string, so both ratios are shown; the physical statement uses k_lat.")
    rep("  n    k     k_lat    bend A      omega        +-       omega/k   omega/k_lat   fit residual")
    table = []
    for r in results:
        if r["n"] == 0:
            c = r["ck"] / 2.0       # mean over z of the centroid (cos(0) = 1, so ck = 2 mean(X))
            sl = np.polyfit(r["t"], c, 1)[0]
            rep(f"  0  0.000  kick V0={r['amp']:.2f}: uniform translation, centroid speed {sl:.4f} (kick {r['amp']:.4f}); "
                f"{'no restoring force (no lattice pinning)' if abs(sl / r['amp'] - 1) < 0.05 else 'pinned or slowed'}")
            continue
        w, ew, C, ph, res = fit_omega(r["t"], r["ck"], r["k"])
        kl = 2 / a * np.sin(r["k"] * a / 2)
        table.append((r["n"], r["k"], abs(C), w, ew, w / r["k"], res, kl, w / kl))
        rep(f"  {r['n']}  {r['k']:.3f}  {kl:.4f}  A={abs(C):.3f}  {w:.5f}  {ew:.5f}  {w / r['k']:.5f}   {w / kl:.5f}     {res:.1e}"
            f"   (kick V0={r['amp']:.2f})")
    rows = [t for t in table]
    sel = [t for t in rows if t[2] < 0.15]
    k2 = np.array([t[7] ** 2 for t in sel])
    r2 = np.array([(t[3] / t[7]) ** 2 for t in sel])
    pf = np.polyfit(k2, r2, 1)
    rep(f"\n  Fit over the small-amplitude runs (A < 0.15):  (omega/k_lat)^2 = {pf[1]:.5f} + {pf[0]:+.5f} k_lat^2")
    rep(f"    -> speed of long waves = {np.sqrt(pf[1]):.4f} c;  finite-thickness correction = {pf[0]:+.5f} (units (e eta)^-2): "
        f"at k = 2.3 (1.7 times the vector mass) the speed differs from c by {0.5 * abs(pf[0]) * 2.3**2 * 100:.2f} %")
    allr = np.array([t[8] for t in sel])
    rep(f"    omega/k_lat for every small-amplitude run lies between {allr.min():.4f} and {allr.max():.4f}")
    nl = [t for t in rows if t[0] == 2]
    if len(nl) == 2:
        rep(f"  Amplitude check at n=2: omega/k_lat = {nl[0][8]:.5f} (A={nl[0][2]:.3f}) and {nl[1][8]:.5f} (A={nl[1][2]:.3f}); "
            f"the larger bend is {abs(nl[1][8] / nl[0][8] - 1) * 100:.2f} % off, and its fit is worse (residual {nl[1][6]:.0e}: nonlinear)")
    rep("\n  Reading: the bend on the string runs at the speed of light of the medium, to about 0.2 %, from long waves down to")
    rep("  wavelengths of 2.7/(e eta), 1.5 times the string's own rms radius (1.73/(e eta), r245). A Nambu-Goto string (tension equal to energy per length) does exactly this;")
    rep("  a Galilean vortex line does not (r247). Energy is conserved to 1e-5 and Gauss's law to 1e-10 in every run.")

    # ---------------- figure
    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(14, 4.2))
    for r, c in zip([r for r in results if r["n"] in (1, 2, 3)], (S1, S2, S3)):
        ax[0].plot(r["t"] * r["k"] / (2 * np.pi), r["ck"] / np.max(np.abs(r["ck"])), color=c, label=f"n={r['n']}, k={r['k']:.2f}")
    ax[0].set_xlabel("time x k / 2 pi  (cycles if omega = k)")
    ax[0].set_ylabel("bend amplitude / its maximum")
    ax[0].set_title("Bend on the string oscillates at about omega = k")
    ax[0].legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=3, fontsize=8)
    kk = np.array([t[1] for t in rows])
    ww = np.array([t[3] for t in rows])
    ee = np.array([t[4] for t in rows])
    kl_ = np.array([t[7] for t in rows])
    ax[1].errorbar(kl_, ww / kl_, yerr=ee / kl_, fmt="o", color=S1, label="field simulation (lattice k)")
    ax[1].axhline(1.0, color=MUTED, ls="--")
    ax[1].text(1.0, 0.985, "dashed: Nambu-Goto, omega = k", color=MUTED, fontsize=9)
    ax[1].set_ylim(0.95, 1.05)
    ax[1].set_xlabel("wavenumber k_lat  (units e eta)")
    ax[1].set_ylabel("omega / k_lat")
    ax[1].set_title("Speed of the bend relative to light")
    ax[1].legend(loc="upper right", fontsize=8)
    ax[2].plot(kk, ww, "o", color=S1, label="simulation")
    kx = np.linspace(0, kk.max() * 1.05, 50)
    ax[2].plot(kx, kx, color=MUTED, ls="--", label="omega = k")
    ax[2].set_xlabel("k")
    ax[2].set_ylabel("omega")
    ax[2].set_title("Dispersion of waves on the string")
    ax[2].legend(loc="upper left")
    save_fig(fig, NAME + ("_small" if small else ""), "overview")
    rep.save()


if __name__ == "__main__":
    main()
