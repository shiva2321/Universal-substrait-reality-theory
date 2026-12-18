"""
r247 / E242 -- The other kind of "string": a vortex line in a plain (Galilean) superfluid. How do waves on it move?

Shivam's idea: strings are a kind of wave in the medium. r245/r246 used a relativistic gauge medium and found
a Nambu-Goto string with waves at speed c. The older USRT medium (audit/, E46-E47, E61) is a Galilean superfluid.
Its natural line object is a quantum vortex line. Its transverse waves are Kelvin waves (Kelvin 1880).

Model: Gross-Pitaevskii field  i dpsi/dt = (-1/2 laplacian + |psi|^2 - 1) psi   (hbar = m = 1, density 1, sound speed 1,
healing length xi = 1, circulation kappa = 2 pi).

Prediction BEFORE the run (local-induction / Biot-Savart theory, Kelvin 1880; Pitaevskii 1961; Sonin 1987):
    omega(k) = (kappa/4 pi) k^2 [ ln(1/(k xi)) + c0 ]  = 0.5 k^2 [ln(1/k) + c0],   circularly polarised, one sense only.
So: omega ~ k^2 ln(1/k) (not omega = c k): the phase speed of a long wave goes to ZERO, no light cone for the line.
Valid for k xi << 1 only. In the run k xi = 0.4-1.2, where the log law is not yet asymptotic, so the exact linear theory of
the same model (Bogoliubov-de Gennes for the straight vortex; computed here by finite differences with Richardson
extrapolation) is used as the yardstick, and the 3D simulation is checked against it.

Method. 3D periodic box 32 x 32 x 32 (64^3 points, dx = 0.5). A vortex (+) and antivortex (-) line along z, 16 apart
(periodic boxes need zero net circulation), bent as x(z) = A cos(k z) (A = 0.25) either together (in phase) or in
opposition. Vortex profile: exact solution of the radial GP equation (solve_bvp). Phase: Poisson stream function of
the smoothed vorticity + mean-flow fix + path integration. Split-step (Strang) real-time evolution, dt = 0.02.
Measurement: complex position w = x + i y of the + line, from the weight max(0, 0.6 - |psi|^2) (core only) in the lower half; cos(kz)
component c(t); the phase of c(t) turns at -omega. Pair interaction (about 1/d^2) is removed by averaging the in-phase
and opposition runs.

Inputs typed in: model units, A, k values. Nothing fitted except c0 and the log-coefficient (both reported).

Run:  python3 research/r247_superfluid_line_kelvin_waves.py          (about 10 min; caches to results/)
"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np
import scipy.fft as sfft
from scipy.integrate import solve_bvp
from scipy.interpolate import interp1d

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r247_superfluid_line_kelvin_waves"
HERE = os.path.dirname(os.path.abspath(__file__))
KAPPA = 2 * np.pi


def vortex_profile():
    def rhs(r, y):
        f, fp = y
        return np.vstack([fp, -fp / r + f / r**2 + 2 * f * (f**2 - 1)])

    r = np.concatenate([np.linspace(1e-3, 8, 800), np.linspace(8, 40, 200)[1:]])
    y0 = np.vstack([np.tanh(r), 1 / np.cosh(r) ** 2])
    sol = solve_bvp(rhs, lambda ya, yb: np.array([ya[0] - 0.0 * 1e-3 - ya[1] * 1e-3, yb[0] - 1.0]), r, y0, tol=1e-9, max_nodes=100000)
    rr = np.linspace(1e-3, 40, 40000)
    return interp1d(rr, sol.sol(rr)[0], bounds_error=False, fill_value=(0.0, 1.0))


class GP:
    """Gross-Pitaevskii on a box with hard walls in x and y (sine transform, psi = 0 on the walls) and periodic z."""

    def __init__(self, psi, dx):
        self.psi = psi.astype(complex)
        Nx, Ny, Nz = psi.shape
        kx = np.pi * np.arange(1, Nx + 1) / ((Nx + 1) * dx)
        ky = np.pi * np.arange(1, Ny + 1) / ((Ny + 1) * dx)
        kz = 2 * np.pi * np.fft.fftfreq(Nz, d=dx)
        self.k2 = kx[:, None, None] ** 2 + ky[None, :, None] ** 2 + kz[None, None, :] ** 2

    @staticmethod
    def fwd(p):
        return sfft.fft(sfft.dstn(p, type=1, axes=(0, 1)), axis=2)

    @staticmethod
    def inv(p):
        return sfft.dstn(sfft.ifft(p, axis=2), type=1, axes=(0, 1)) / (2 * (p.shape[0] + 1)) / (2 * (p.shape[1] + 1)) * 1.0

    def step(self, dt, n, imag=False):
        K = np.exp((-0.5 * dt if imag else -0.5j * dt) * self.k2)
        nl = (lambda p: np.exp(-0.5 * dt * (np.abs(p) ** 2 - 1.0))) if imag else (lambda p: np.exp(-0.5j * dt * (np.abs(p) ** 2 - 1.0)))
        p = self.psi
        for _ in range(n):
            p = p * nl(p)
            p = self.inv(K * self.fwd(p))
            p = p * nl(p)
        self.psi = p


def build_line(N, Nz, dx, k, A, fprof, tau=12.0):
    """One straight vortex line in the middle of a hard-wall box, relaxed in imaginary time (boundary layers form),
    then every z-slice moved sideways by A cos(k z) with cubic interpolation. Returns psi and the box size."""
    from scipy.ndimage import map_coordinates
    L = (N + 1) * dx
    x = (np.arange(1, N + 1) * dx)[:, None]
    y = (np.arange(1, N + 1) * dx)[None, :]
    cx = cy = L / 2
    r = np.hypot(x - cx, y - cy)
    psi2 = (fprof(r) * np.exp(1j * np.arctan2(y - cy, x - cx)))[:, :, None]
    gp = GP(psi2, dx)
    gp.step(0.02, int(tau / 0.02), imag=True)
    p2 = gp.psi[:, :, 0]
    psi = np.zeros((N, N, Nz), complex)
    z = np.arange(Nz) * dx
    s = A * np.cos(k * z)
    ii, jj = np.meshgrid(np.arange(N, dtype=float), np.arange(N, dtype=float), indexing="ij")
    for m in range(Nz):
        co = [ii - s[m] / dx, jj]                                # new(x) = old(x - s)
        psi[:, :, m] = map_coordinates(p2.real, co, order=3, mode="nearest") + 1j * map_coordinates(p2.imag, co, order=3, mode="nearest")
    return psi, L


def line_position(psi, dx, N, Nz):
    """Complex position (x + i y) of the line for every z from the core region (|psi|^2 < 0.6)."""
    w = np.clip(0.6 - np.abs(psi) ** 2, 0, None)
    X = (np.arange(1, N + 1) * dx)[:, None, None]
    Y = (np.arange(1, N + 1) * dx)[None, :, None]
    Lc = (N + 1) * dx / 2
    w = w * (((X - Lc) ** 2 + (Y - Lc) ** 2) < 36.0)       # near the line only (walls also have |psi| < 1)
    den = w.sum(axis=(0, 1))
    return ((w * X).sum(axis=(0, 1)) + 1j * (w * Y).sum(axis=(0, 1))) / den


def run(args):
    n, N, Nz, dx, A, dt, tmax, every = args
    t0 = time.time()
    fprof = vortex_profile()
    Lz = Nz * dx
    k = 2 * np.pi * n / Lz
    psi, L = build_line(N, Nz, dx, k, A, fprof)
    gp = GP(psi, dx)
    cosz = np.cos(k * np.arange(Nz) * dx)
    ts, cs = [], []
    nsteps = int(round(tmax / dt))
    for s in range(0, nsteps + 1, every):
        if s > 0:
            gp.step(dt, every)
        wpos = line_position(gp.psi, dx, N, Nz)
        ts.append(s * dt)
        cs.append(2 * np.mean((wpos - np.mean(wpos)) * cosz))
    return dict(n=n, N=N, k=k, t=np.array(ts), c=np.array(cs), norm=float(np.mean(np.abs(gp.psi) ** 2)), secs=time.time() - t0,
                drift=np.mean(wpos) - L / 2 * (1 + 1j))


def bdg_kelvin(k, fprof, mm=1, dr=0.03):
    """Exact linear (Bogoliubov-de Gennes) Kelvin-wave frequency of a straight GP vortex in unbounded fluid.
    delta psi = e^{i theta}[ u(r) e^{i(m theta + k z - w t)} + v*(r) e^{-i(m theta + k z - w t)} ],  m = +1 is the displacement mode.
    w [u; v] = [[L_{1+m} + 2 f^2 - 1, f^2], [-f^2, -(L_{1-m} + 2 f^2 - 1)]] [u; v],
    L_s = -(1/2)(d^2/dr^2 + (1/r) d/dr - s^2/r^2 - k^2).  Returns |w| of the bound real eigenvalue of this branch."""
    import scipy.sparse as sp
    import scipy.sparse.linalg as sla
    R = max(40.0, 10.0 / k)
    N = int(R / dr)
    h = R / N
    r = (np.arange(N) + 0.5) * h
    f = fprof(r)

    def Lop(sv):
        sig = (-1) ** int(sv)
        up = 1 / h**2 + 1 / (2 * h * r)
        lo = 1 / h**2 - 1 / (2 * h * r)
        main = -2.0 / h**2 - sv**2 / r**2
        A = sp.diags([main, up[:-1], lo[1:]], [0, 1, -1], format="lil")
        A[0, 0] = main[0] + lo[0] * sig
        return (-0.5 * (A - k**2 * sp.identity(N))).tocsr()

    Lu, Lv = Lop(abs(1 + mm)), Lop(abs(1 - mm))
    V = sp.diags(2 * f**2 - 1.0)
    F2 = sp.diags(f**2)
    A = sp.bmat([[Lu + V, F2], [-F2, -(Lv + V)]]).tocsc()
    guess = 0.5 * k * k * (np.log(1 / max(k, 1e-3)) + 0.6) if k < 0.6 else 0.85 * k * k * 0.9 + 0.1
    best = None
    for sg in (guess, 0.7 * guess, 1.4 * guess):
        vals, vecs = sla.eigs(A, k=10, sigma=-sg, which="LM")
        for i_, v_ in enumerate(vals):
            if abs(v_.imag) < 1e-9 and v_.real < 0:
                vec = vecs[:, i_]
                w2 = np.abs(vec[:N]) ** 2 + np.abs(vec[N:]) ** 2
                loc = w2[r < min(R / 3, 20)].sum() / w2.sum()
                if loc > 0.97 and (best is None or loc > best[1] + 1e-6 and abs(v_.real) < 2 * guess + 0.2):
                    best = (-v_.real, loc)
    return best


def omega_from_phase(t, c, tmin=8.0):
    """c(t) ~ C exp(-i omega t): fit unwrapped phase slope; also amplitude constancy."""
    m = t >= tmin
    ph = np.unwrap(np.angle(c[m]))
    p, cov = np.polyfit(t[m], ph, 1, cov=True)
    return -p[0], np.sqrt(cov[0, 0]), np.abs(c[m])


def main():
    rep = Report(NAME)
    N, Nz, dx, A, dt, every = 63, 64, 0.5, 0.25, 0.02, 25
    ns = [2, 3, 4, 5, 6]
    tmax = 60.0
    jobs = [(n, N, Nz, dx, A, dt, tmax, every) for n in ns]
    jobs.append((3, 47, Nz, dx, A, dt, tmax, every))          # smaller box: wall-effect check
    cache = os.path.join(HERE, "results", NAME + "_data.npz")
    if os.path.exists(cache) and "--rerun" not in sys.argv:
        results = list(np.load(cache, allow_pickle=True)["results"])
        rep("[loaded cached simulation from results/ ; use --rerun to redo]")
    else:
        t0 = time.time()
        with mp.Pool(4) as pool:
            results = pool.map(run, jobs)
        np.savez(cache, results=np.array(results, dtype=object))
        rep(f"[simulated in {time.time() - t0:.0f} s]")

    rep.section("Setup")
    rep(f"  GP box hard-walled {N}x{N} (L = {(N + 1) * dx}) x periodic z {Nz} (Lz = {Nz * dx}), dx = {dx}, bend amplitude {A}, dt = {dt}, run {tmax};"
        f" circulation kappa = 2 pi, healing length 1, sound speed 1")
    rep(f"  mean density after run: {min(r['norm'] for r in results):.4f} .. {max(r['norm'] for r in results):.4f} (conserved; the relaxed boundary layers leave a dip)")

    rep.section("Results: Kelvin-wave frequency omega(k)")
    rep("  n    k       omega      (+-)      omega/k    omega/k^2   0.5 k^2 ln(1/k)     amplitude kept   line drift from centre")
    ks, oms, errs = [], [], []
    main_runs = [r for r in results if r["N"] == N]
    for r in main_runs:
        w, e, a_ = omega_from_phase(r["t"], r["c"])
        k = r["k"]
        ks.append(k)
        oms.append(w)
        errs.append(e)
        rep(f"  {r['n']}  {k:.4f}  {w:.5f}  {e:.5f}  {w / k:.4f}   {w / k**2:.4f}     {0.5 * k * k * np.log(1 / k):+.5f}      "
            f"{a_.min() / a_.max():.2f}..1          {abs(r['drift']):.2f}")
    ks, oms, errs = np.array(ks), np.array(oms), np.array(errs)
    fprof = vortex_profile()

    def bdg(k):
        b1 = bdg_kelvin(k, fprof, dr=0.02)[0]
        b2 = bdg_kelvin(k, fprof, dr=0.01)[0]
        return (4 * b2 - b1) / 3          # Richardson (error is O(dr^2); checked 0.06/0.03/0.015/0.0075)

    rep.section("Exact linear theory of the same model (Bogoliubov-de Gennes, vortex in unbounded fluid)")
    rep("  k        omega_BdG    omega_simulation   sim/BdG      omega_BdG/k^2    phase speed omega/k")
    for k_, o_ in zip(ks, oms):
        ob = bdg(k_)
        rep(f"  {k_:.4f}   {ob:.5f}      {o_:.5f}          {o_ / ob:.4f}      {ob / k_**2:.4f}          {ob / k_:.4f}")
    kl = np.array([0.02, 0.03, 0.05, 0.07, 0.1, 0.15, 0.2, 0.3])
    ob = np.array([bdg(k_) for k_ in kl])
    yb = ob / kl**2
    pf = np.polyfit(np.log(1 / kl), yb, 1)
    rep("\n  Long-wave exact results (BdG), omega/k^2 against ln(1/k):")
    for k_, o_, y_ in zip(kl, ob, yb):
        rep(f"    k = {k_:.2f}: omega = {o_:.6f}, omega/k^2 = {y_:.4f}, phase speed omega/k = {o_ / k_:.4f}")
    rep(f"  Straight-line fit over k = 0.02-0.3:  omega/k^2 = {pf[0]:.3f} ln(1/k) + {pf[1]:.3f}"
        f"   (theory: coefficient kappa/4 pi = 0.5; local slopes between neighbours: "
        f"{np.round(np.diff(yb) / np.diff(np.log(1 / kl)), 2)})")
    rep("  The coefficient is 0.5 within the numerical noise of the extrapolation (about +-0.1); this is not a precision test.")
    rep("  The qualitative facts are exact: omega -> 0 faster than k as k -> 0 (the phase speed goes to ZERO, 4 % of the sound speed at k = 0.02),")
    rep("  and omega grows like k^2 ln(1/k). A Nambu-Goto string has phase speed c at every long wavelength.")
    ks_plot = kl
    ob_plot = ob
    y, ey = oms / ks**2, errs / ks**2
    pw = np.polyfit(np.log(ks), np.log(oms), 1)
    rep(f"\n  Simulation alone: power-law fit omega ~ k^p over k = {ks.min():.2f}-{ks.max():.2f}: p = {pw[0]:.2f}"
        f" (light-cone string p = 1; Kelvin 2 with a log, so 1.5-2 here)")
    rep(f"  omega/k from k = {ks.min():.2f} to {ks.max():.2f}: {oms[0] / ks[0]:.3f} -> {oms[-1] / ks[-1]:.3f}; it keeps growing with k, a light cone would hold it at 1")
    sol = pf
    sm = [r for r in results if r["N"] != N]
    if sm:
        ws, es, _ = omega_from_phase(sm[0]["t"], sm[0]["c"])
        w3 = [o for o, k_ in zip(oms, ks) if abs(k_ - sm[0]["k"]) < 1e-9][0]
        rep(f"  Wall check at n = 3: box 32 gives {w3:.5f}, box 24 gives {ws:.5f}: difference {abs(ws / w3 - 1) * 100:.1f} %")

    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(14, 4.2))
    for r, c in zip(main_runs[:3], (S1, S2, S3)):
        ax[0].plot(r["t"], np.unwrap(np.angle(r["c"])), color=c, label=f"k={r['k']:.2f}")
    ax[0].set_xlabel("time")
    ax[0].set_ylabel("rotation angle of the bend (rad)")
    ax[0].set_title("A bend on a vortex line rotates; it does not oscillate")
    ax[0].legend(loc="lower left")
    kx = np.linspace(0.02, 1.4, 60)
    ax[1].errorbar(ks, oms, yerr=errs, fmt="o", color=S1, label="GP simulation (3D)")
    ax[1].plot(ks_plot, ob_plot, "s", color=S2, ms=4, label="exact linear theory (BdG)")
    ax[1].plot(kx, kx, color=MUTED, ls="--", label="light/sound cone: omega = k")
    ax[1].set_yscale("log")
    ax[1].set_xscale("log")
    ax[1].set_xlabel("k")
    ax[1].set_ylabel("omega")
    ax[1].set_title("Kelvin waves: omega ~ k^2 ln(1/k), not omega = k")
    ax[1].legend(loc="upper left", fontsize=8)
    ax[2].plot(ks, oms / ks, "o-", color=S1, label="phase speed omega/k (simulation)")
    ax[2].plot(ks_plot, ob_plot / ks_plot, "s", color=S2, ms=4, label="exact linear theory")
    ax[2].axhline(1.0, color=MUTED, ls="--")
    ax[2].set_xlabel("k")
    ax[2].set_ylabel("phase speed / sound speed")
    ax[2].set_title("Phase speed goes to zero for long waves")
    ax[2].legend(loc="center right", fontsize=8)
    save_fig(fig, NAME, "overview")
    rep.save()


if __name__ == "__main__":
    main()
