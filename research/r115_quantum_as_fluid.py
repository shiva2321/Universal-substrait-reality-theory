"""
r115 - Is quantum behaviour fluid behaviour?  (agenda Q5; LAB entry E110, standalone file E110_quantum_as_fluid.md)

Question (Shivam, via the agenda): fluid dynamics and quantum behaviour as one thing.  Test the Madelung (hydrodynamic) form of
quantum mechanics in the substrate picture, and find exactly where it holds and where it breaks.

Units hbar = m = 1 unless stated.  numpy only.

  A. One particle.  Madelung: psi = sqrt(rho) e^{iS}, v = dS/dx gives continuity + Euler with the quantum pressure
     Q = -(1/2) (sqrt rho)''/sqrt rho.  (A1) breathing Gaussian in a harmonic trap: Schroedinger (split-step) vs the fluid's own
     width equation sigma'' = 1/(4 sigma^3) - w^2 sigma, and vs pressure-free dust sigma'' = -w^2 sigma.  (A2) the fluid equations
     evaluated on an interference pattern: residuals away from nodes vs at nodes.
  B. Quantisation (Wallstrom 1994).  2D isotropic oscillator; the stationary fluid with azimuthal flow v = lambda/r and density
     rho = r^{2|lambda|} e^{-w r^2} solves the Madelung equations for ANY real lambda, energy E = w(|lambda| + 1).  Residual check
     at non-integer lambda; circulation 2 pi lambda.
  C. Two particles.  The fluid lives in configuration space (x1, x2).  Entangled 1D x 1D state; a local momentum kick on particle 2
     only.  (C1) particle 1's marginal density: unchanged (no signalling).  (C2) particle 1's Bohmian (fluid-element) trajectory:
     changes at once.  (C3) Schmidt rank: the state is not a product of two 3D (here 1D) fluids.
  D. Spin.  A medium whose local variables return to themselves after 360 degrees vs a spinor (720 degrees), against the neutron
     interferometer (Rauch et al. 1975).
  E. Bell / CHSH: the audit's a03 numbers against loophole-free measurements.
"""
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r115_quantum_as_fluid"
R = Report(NAME)


# --------------------------------------------------------------------------------------------- A1
def a1_breathing():
    R.section("A1. One particle: breathing Gaussian in a harmonic trap (Schroedinger vs Madelung fluid vs dust)")
    w = 1.0
    L, N = 40.0, 2048
    x = (np.arange(N) - N // 2) * (L / N)
    k = 2 * np.pi * np.fft.fftfreq(N, d=L / N)
    s0 = 0.25                                   # initial width of rho (std dev); ground state has 1/sqrt(2w) = 0.707
    psi = np.exp(-x ** 2 / (4 * s0 ** 2)).astype(complex)
    psi /= np.sqrt(np.sum(abs(psi) ** 2) * (L / N))
    dt, T = 1e-3, 2 * np.pi
    nsteps = int(round(T / dt))
    V = 0.5 * w ** 2 * x ** 2
    half = np.exp(-0.5j * V * dt)
    kin = np.exp(-0.5j * k ** 2 * dt)
    ts, sq = [], []
    for n in range(nsteps + 1):
        if n % 20 == 0:
            rho = abs(psi) ** 2
            ts.append(n * dt)
            sq.append(math.sqrt(np.sum(rho * x ** 2) * (L / N)))
        psi = half * np.fft.ifft(kin * np.fft.fft(half * psi))
    ts, sq = np.array(ts), np.array(sq)

    def rk4(f, y, t):
        out = [y.copy()]
        for i in range(len(t) - 1):
            h = t[i + 1] - t[i]
            k1 = f(y); k2 = f(y + h / 2 * k1); k3 = f(y + h / 2 * k2); k4 = f(y + h * k3)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            out.append(y.copy())
        return np.array(out)

    tf = np.linspace(0, T, 20001)
    fluid = rk4(lambda y: np.array([y[1], 1 / (4 * y[0] ** 3) - w ** 2 * y[0]]), np.array([s0, 0.0]), tf)[:, 0]
    dust = s0 * np.cos(w * tf)
    fl_i = np.interp(ts, tf, fluid)
    err = np.max(abs(sq - fl_i))
    R(f"  initial width 0.25, trap w = 1, one full period 2 pi; split-step dt = 1e-3, 2048 points")
    R(f"  max |sigma_Schroedinger - sigma_fluid| over the period = {err:.2e}")
    R(f"  max sigma: Schroedinger {sq.max():.5f}, fluid {fluid.max():.5f}, analytic 1/(2 w s0) = {(1/(2*w*s0)):.5f}")
    R(f"  pressure-free dust: width reaches |0| at t = pi/2 (collapse to a point); quantum pressure is what stops it")
    R(f"  -> the quantum pressure is a real, exact force in the one-particle fluid. [computed]")
    return dict(ts=ts, sq=sq, tf=tf, fluid=fluid, dust=dust, err=err)


# --------------------------------------------------------------------------------------------- A2
def a2_nodes():
    R.section("A2. The fluid equations on an interference pattern: where do they hold?")
    L, N = 60.0, 4096
    x = (np.arange(N) - N // 2) * (L / N)
    dx = L / N
    k = 2 * np.pi * np.fft.fftfreq(N, d=dx)
    p = 3.0
    psi = np.exp(-(x + 8) ** 2 / 4 + 1j * p * x) + np.exp(-(x - 8) ** 2 / 4 - 1j * p * x)
    psi /= np.sqrt(np.sum(abs(psi) ** 2) * dx)
    dt = 2e-4

    def step(ps, h):
        return np.fft.ifft(np.exp(-0.5j * k ** 2 * h) * np.fft.fft(ps))

    t0 = 8.0 / p                                       # packets overlap
    psi_m = step(psi, t0 - dt); psi_0 = step(psi, t0); psi_p = step(psi, t0 + dt)

    def d(f):
        return np.fft.ifft(1j * k * np.fft.fft(f))

    def vel(ps):
        return np.imag(np.conj(ps) * d(ps)) / np.maximum(abs(ps) ** 2, 1e-300)

    def qpot(ps):
        # Q = -(1/2) sqrt(rho)''/sqrt(rho) = -(1/2)[Re(psi''/psi) + v^2]: smooth wherever psi != 0 (no |psi| kinks)
        return -0.5 * (np.real(d(d(ps)) / ps) + vel(ps) ** 2)

    rho = abs(psi_0) ** 2
    rho_t = (abs(psi_p) ** 2 - abs(psi_m) ** 2) / (2 * dt)
    j = np.imag(np.conj(psi_0) * d(psi_0))
    cont = rho_t + np.real(d(j))
    v = vel(psi_0)
    v_t = (vel(psi_p) - vel(psi_m)) / (2 * dt)
    Q = qpot(psi_0)
    # spatial derivatives of v and Q by centred differences (they are smooth away from nodes; FFT would ring off the node spikes)
    euler = v_t + np.gradient(0.5 * v ** 2 + Q, dx)
    mask_core = (abs(x) < 6)
    bulk = mask_core & (rho > 0.2 * rho[mask_core].max())
    near = mask_core & (rho < 1e-4 * rho[mask_core].max())
    R(f"  two packets with momenta +-3 overlapping at t = {t0:.3f}; fringe spacing pi/3 = {math.pi/3:.3f}")
    R(f"  continuity residual / max |d_t rho| : bulk {np.max(abs(cont[bulk]))/np.max(abs(rho_t)):.1e}, all points {np.max(abs(cont[mask_core]))/np.max(abs(rho_t)):.1e}")
    R(f"  Euler residual / max |v_t| where rho > 20% of peak: {np.max(abs(euler[bulk]))/np.max(abs(v_t[bulk])):.1e} (centred differences, dx = {dx:.4f})")
    R(f"  near the nodes (rho < 1e-4 of peak): max |v| = {np.max(abs(v[near])):.1f}, max |Q| = {np.max(abs(Q[near])):.1f}"
      f" (vs {np.max(abs(v[bulk])):.1f} and {np.max(abs(Q[bulk])):.1f} in the bulk)")
    R("  -> continuity holds to the time-step error; the Euler form holds where rho > 0 to the second-order differencing error")
    R("     (it is an identity there), and the quantum pressure blows up at the nodes, where the phase jumps by pi and the")
    R("     fluid picture has no velocity. [computed]")
    return dict(x=x, rho=rho, v=v, Q=Q, mask=mask_core)


# --------------------------------------------------------------------------------------------- B
def b_wallstrom():
    R.section("B. Quantisation: does the fluid choose whole numbers by itself? (Wallstrom 1994)")
    w = 1.0
    r = np.linspace(0.05, 6, 4000)
    rows = []
    for lam in [0.0, 0.37, 0.5, 1.0, 1.73, 2.0]:
        a = abs(lam)
        sr = r ** a * np.exp(-w * r ** 2 / 2)              # sqrt(rho)
        # 2D Laplacian of sqrt(rho) for a radial function, analytic
        dsr = (a / r - w * r) * sr
        d2sr = ((a / r - w * r) ** 2 - a / r ** 2 - w) * sr
        lap = d2sr + dsr / r
        Q = -0.5 * lap / sr
        Vt = 0.5 * w ** 2 * r ** 2
        vphi = lam / r
        # Stationary Euler (radial): -v_phi^2/r = -d/dr (V + Q)  ->  d/dr(V + Q) - v_phi^2 / r = 0.
        # Equivalent Bernoulli: v^2/2 + V + Q = E constant.
        bern = 0.5 * vphi ** 2 + Vt + Q
        E = float(np.mean(bern))
        rows.append((lam, E, w * (a + 1), np.max(abs(bern - E)), 2 * math.pi * lam))
    R("  lambda   Bernoulli E (fluid)   w(|lambda|+1)   max|E(r) - E|   circulation (units hbar/m)")
    for lam, E, Eth, res, circ in rows:
        R(f"  {lam:5.2f}   {E:12.8f}        {Eth:10.6f}     {res:9.1e}       {circ:7.4f}")
    R("  -> every real lambda gives a smooth, single-valued density and velocity that solve the stationary fluid equations")
    R("     exactly, with energy w(|lambda| + 1): a CONTINUOUS spectrum.  The Schroedinger equation allows only integer lambda")
    R("     (psi single-valued).  The fluid needs the extra rule 'circulation = 2 pi n hbar/m' put in by hand. [computed]")
    R("     Measured spectra are discrete (atoms, quantum dots), so the rule is real; a superfluid substrate supplies it only")
    R("     because its own order parameter is a single-valued complex field, i.e. a quantum wavefunction underneath.")
    return rows


# --------------------------------------------------------------------------------------------- C
def c_two_particles():
    R.section("C. Two particles: the fluid lives in (x1, x2); an operation on particle 2 only")
    L, N = 80.0, 512
    dx = L / N
    x = (np.arange(N) - N // 2) * dx
    k = 2 * np.pi * np.fft.fftfreq(N, d=dx)
    X1, X2 = np.meshgrid(x, x, indexing="ij")

    def g(xx, c, p, s=2.0):
        return np.exp(-(xx - c) ** 2 / (4 * s ** 2) + 1j * p * xx)

    # particle 1 in two overlapping packets with momenta +-1.2; particle 2 correlated with them (momenta +-0.8)
    psi0 = g(X1, 0, 1.2) * g(X2, 0, 0.8) + g(X1, 0, -1.2) * g(X2, 0, -0.8)
    psi0 /= np.sqrt(np.sum(abs(psi0) ** 2) * dx * dx)
    # Schmidt rank
    sv = np.linalg.svd(psi0 * dx, compute_uv=False)
    sv2 = sv ** 2 / np.sum(sv ** 2)
    R(f"  Schmidt weights of the initial state: {sv2[0]:.4f}, {sv2[1]:.4f}, next {sv2[2]:.1e}  (a product of two fluids has one weight = 1)")
    # local operation on particle 2 only: a thin phase plate (phase pi) on the x2 > 0 side, psi -> psi * exp(i pi step(x2)).
    # Control: a uniform momentum kick exp(i 1.5 x2) (a Galilean boost of particle 2), which Bohmian flow must leave x1(t) unchanged.
    psiK = psi0 * np.exp(1j * np.pi * 0.5 * (1 + np.tanh(X2 / 0.5)))   # smooth plate edge (width 0.5) so no node is cut in
    psiBoost = psi0 * np.exp(1j * 1.5 * X2)
    K1, K2 = np.meshgrid(k, k, indexing="ij")
    dt, nst = 0.02, 400
    prop = np.exp(-0.5j * (K1 ** 2 + K2 ** 2) * dt)

    def vfield(ps):
        f = np.fft.fft2(ps)
        d1 = np.fft.ifft2(1j * K1 * f)
        d2 = np.fft.ifft2(1j * K2 * f)
        den = np.maximum(abs(ps) ** 2, 1e-300)
        return np.imag(np.conj(ps) * d1) / den, np.imag(np.conj(ps) * d2) / den

    def interp(F, a, b):
        i = (a - x[0]) / dx; j = (b - x[0]) / dx
        i0 = int(np.floor(i)); j0 = int(np.floor(j)); fi = i - i0; fj = j - j0
        return ((1 - fi) * (1 - fj) * F[i0, j0] + fi * (1 - fj) * F[i0 + 1, j0]
                + (1 - fi) * fj * F[i0, j0 + 1] + fi * fj * F[i0 + 1, j0 + 1])

    rng = np.random.default_rng(115)
    rho0 = (abs(psi0) ** 2).ravel(); rho0 /= rho0.sum()
    idx = rng.choice(rho0.size, size=400, p=rho0)
    A = np.stack([x[idx // N] + rng.uniform(-dx / 2, dx / 2, 400), x[idx % N] + rng.uniform(-dx / 2, dx / 2, 400)], 1)
    B = A.copy()

    def interp(F, P):
        i = (P[:, 0] - x[0]) / dx; j = (P[:, 1] - x[0]) / dx
        i0 = np.clip(np.floor(i).astype(int), 0, N - 2); j0 = np.clip(np.floor(j).astype(int), 0, N - 2); fi = i - i0; fj = j - j0
        return ((1 - fi) * (1 - fj) * F[i0, j0] + fi * (1 - fj) * F[i0 + 1, j0]
                + (1 - fi) * fj * F[i0, j0 + 1] + fi * fj * F[i0 + 1, j0 + 1])

    Cc = A.copy()
    pa, pb, pc = psi0.copy(), psiK.copy(), psiBoost.copy()
    halfp = np.exp(-0.25j * (K1 ** 2 + K2 ** 2) * dt)
    max_drho = 0.0
    times = [0.0]; trajA = [A[:, 0].copy()]; trajB = [B[:, 0].copy()]
    rho1A_list, rho1B_list = [], []
    for n in range(nst):
        for ps, P in ((pa, A), (pb, B), (pc, Cc)):
            v1, v2 = vfield(ps)                                        # midpoint (RK2) step, dt = 0.02
            Pm = P + 0.5 * dt * np.stack([interp(v1, P), interp(v2, P)], 1)
            v1, v2 = vfield(np.fft.ifft2(halfp * np.fft.fft2(ps)))
            P += dt * np.stack([interp(v1, Pm), interp(v2, Pm)], 1)
        pa = np.fft.ifft2(prop * np.fft.fft2(pa)); pb = np.fft.ifft2(prop * np.fft.fft2(pb)); pc = np.fft.ifft2(prop * np.fft.fft2(pc))
        r1a = np.sum(abs(pa) ** 2, axis=1) * dx; r1b = np.sum(abs(pb) ** 2, axis=1) * dx
        max_drho = max(max_drho, np.max(abs(r1a - r1b)) / np.max(r1a))
        times.append((n + 1) * dt); trajA.append(A[:, 0].copy()); trajB.append(B[:, 0].copy())
        if n + 1 in (100, 400):
            rho1A_list.append(r1a); rho1B_list.append(r1b)
    trajA = np.array(trajA).T; trajB = np.array(trajB).T; times = np.array(times)
    switched = np.sign(trajA[:, -1]) != np.sign(trajB[:, -1])
    dfin = abs(trajA[:, -1] - trajB[:, -1])
    dboost = np.median(abs(trajA[:, -1] - Cc[:, 0]))
    endA = np.histogram(trajA[:, -1], bins=[-1e9, 0, 1e9])[0] / 400; endB = np.histogram(trajB[:, -1], bins=[-1e9, 0, 1e9])[0] / 400
    R(f"  operation on particle 2 only at t = 0: phase plate, phase pi on the x2 > 0 side (edge width 0.5); free evolution to t = {nst*dt:.0f}")
    R(f"  (C1) particle 1's marginal density, max relative change over the whole run: {max_drho:.1e}  -> no signal")
    R(f"  (C2) 400 fluid elements drawn from |psi|^2, run twice from the same start (with / without the plate on particle 2):")
    R(f"       particle 1 ends in the other branch (left/right) in {switched.mean()*100:.1f} % of runs; median |shift| {np.median(dfin):.2f},"
      f" max {dfin.max():.2f} (branch separation at t = 8: ~{2*1.2*8:.0f})")
    R(f"       the fraction ending left is {endA[0]:.3f} without and {endB[0]:.3f} with the plate (400 samples: +-{1/np.sqrt(400)/2:.3f} statistical;")
    R(f"       the exact marginal (C1) is unchanged, so the difference is sampling noise)")
    R(f"  control: a uniform momentum kick on particle 2 (Galilean boost) moves particle 1's final position by median {dboost:.1e}")
    R(f"       (Bohmian flow is Galilean covariant), so the effect above is not a numerical artefact")
    R("  -> what happens to particle 1's fluid element depends at once on an operation done only to particle 2, while")
    R("     nothing measurable at particle 1 changes. The flow is in configuration space; it is not a flow in 3D space. [computed]")
    return dict(times=times, trajA=trajA, trajB=trajB, switched=switched, max_drho=max_drho, x=x, r1a=rho1A_list, r1b=rho1B_list, sv2=sv2)


# --------------------------------------------------------------------------------------------- D
def d_spin():
    R.section("D. Spin: 360 or 720 degrees?  (neutron interferometer)")
    meas, err = 704.0, 38.0       # Rauch et al. 1975: field-integral period 144 +- 8 G cm vs 149 G cm expected for 720 deg
    for name, P in (("medium with vector/scalar local variables (returns after 360 deg)", 360.0),
                    ("spinor medium (returns after 720 deg)", 720.0)):
        R(f"  {name}: predicted period {P:.0f} deg, measured {meas:.0f} +- {err:.0f} -> {(P-meas)/err:+.1f} sigma")
    R("  The Pauli equation itself has an exact fluid form (Takabayasi 1955; Bohm, Schiller & Tiomno 1955): density, velocity")
    R("  and a spin-vector field.  Those local fields are all unchanged by a 360 deg rotation; the 720 deg period sits in the phase,")
    R("  and the fluid needs a HALF-integer version of rule B to reproduce it.  A substrate must therefore carry a spinor order")
    R("  parameter (as superfluid 3He and spinor condensates do: half-quantum vortices, Autti et al. 2016), not just a vector. [established + computed]")
    return meas, err


# --------------------------------------------------------------------------------------------- E
def e_bell():
    R.section("E. Bell / CHSH: local medium vs measurement")
    S_local = 1.999      # audit a03, local shared-phase model, 400k pairs
    data = [("Hensen et al. 2015 (Delft, NV spins, loophole-free)", 2.42, 0.20),
            ("Storz et al. 2023 (ETH, superconducting, loophole-free)", 2.0747, 0.0033)]
    R(f"  local 3D medium (any model, Bell bound): S <= 2; audit a03 local model S = {S_local}; Tsirelson 2 sqrt 2 = {2*math.sqrt(2):.3f}")
    for nm, S, e in data:
        R(f"  {nm}: S = {S} +- {e} -> above the local bound by {(S-2)/e:.1f} sigma")
    R("  -> no medium whose state lives in 3D space and acts locally reproduces the data; the configuration-space fluid of C")
    R("     (= Bohmian mechanics) does, and it is non-local in exactly the way C shows. [measured + established]")
    return data


def figure(A1, A2, Brows, C, D, E):
    style(plt)
    fig, ax = plt.subplots(2, 3, figsize=(15, 8.6))
    # A1
    a = ax[0, 0]
    a.plot(A1["ts"], A1["sq"], "o", ms=2.5, color=S1, label="Schrödinger (split-step)")
    a.plot(A1["tf"], A1["fluid"], color=S2, lw=1.4, label="fluid with quantum pressure")
    a.plot(A1["tf"], abs(A1["dust"]), color=MUTED, ls="--", lw=1.2, label="fluid without it (dust)")
    a.set_xlabel("time (units of 1/ω)"); a.set_ylabel("width of the density"); a.set_ylim(0, 2.75)
    a.set_title("A1  One particle: the fluid matches exactly")
    a.legend(loc="upper right", fontsize=7.5, ncol=2)
    # A2
    a = ax[0, 1]
    m = A2["mask"]
    a.plot(A2["x"][m], A2["rho"][m] / A2["rho"][m].max(), color=S1, label="density (scaled)")
    a2 = a.twinx()
    a2.plot(A2["x"][m], np.clip(A2["Q"][m], -60, 60), color=S2, lw=1.0, label="quantum pressure Q")
    a2.set_ylabel("quantum pressure Q (clipped at ±60)", color=S2); a2.grid(False)
    a.set_xlabel("x"); a.set_ylabel("density / peak")
    a.set_title("A2  Interference: quantum pressure spikes at nodes")
    # B
    a = ax[0, 2]
    lam = np.linspace(0, 3, 300)
    a.plot(lam, lam + 1, color=S2, label="allowed by the fluid equations")
    n = np.arange(0, 4)
    a.plot(n, n + 1, "o", color=S1, ms=7, label="allowed by Schrödinger")
    bl = [r for r in Brows if abs(r[0] - round(r[0])) > 1e-9]
    a.plot([r[0] for r in bl], [r[1] for r in bl], "x", color=INK_2, ms=8, label="non-integer fluid solutions (checked)")
    a.set_xlabel("circulation / (2πħ/m)"); a.set_ylabel("energy / ħω")
    a.set_title("B  The fluid alone does not quantise")
    a.legend(fontsize=8, loc="upper left")
    # C
    a = ax[1, 0]
    t = C["times"]
    pick = np.where(C["switched"])[0][:4]
    for n_, i in enumerate(pick):
        a.plot(t, C["trajA"][i], color=S1, lw=1.3, label="particle 1, no plate" if n_ == 0 else None)
        a.plot(t, C["trajB"][i], color=S2, lw=1.3, ls="--", label="same start, phase plate on particle 2" if n_ == 0 else None)
    a.set_xlabel("time"); a.set_ylabel("particle 1 position")
    a.set_title(f"C  Act on particle 2: {C['switched'].mean()*100:.0f}% of particle-1 paths switch")
    a.legend(fontsize=8, loc="upper left")
    a = ax[1, 1]
    xx = C["x"]; sel = abs(xx) < 25
    a.plot(xx[sel], C["r1a"][-1][sel], color=S1, label="no plate")
    a.plot(xx[sel], C["r1b"][-1][sel], color=S2, ls="--", label="phase plate on particle 2")
    a.set_xlabel("x1"); a.set_ylabel("particle 1 density at t = 8")
    a.set_title(f"C  …but its density does not change ({C['max_drho']:.0e})")
    a.legend(fontsize=8)
    # D + E
    a = ax[1, 2]
    labels = ["period, 360° medium", "period, spinor", "CHSH, local medium"]
    a.set_axis_off()
    al = np.linspace(0, 1440, 600)
    inset = fig.add_axes([0.70, 0.285, 0.25, 0.155])
    inset.plot(al, 0.5 * (1 + np.cos(np.radians(al))), color=MUTED, ls="--", label="360° medium")
    inset.plot(al, 0.5 * (1 + np.cos(np.radians(al) / 2)), color=S1, label="spinor")
    inset.axvspan(D[0] - D[1], D[0] + D[1], color=S2, alpha=0.25, label="measured period (Rauch 1975)")
    inset.set_xlabel("spin rotation in one arm (degrees)", fontsize=8); inset.set_ylabel("count rate", fontsize=8)
    inset.set_title("D  Neutron spin returns after 720°", fontsize=10)
    inset.set_ylim(0, 1.45); inset.legend(fontsize=6.5, loc="upper center", ncol=3); inset.tick_params(labelsize=7)
    inset2 = fig.add_axes([0.70, 0.065, 0.25, 0.14])
    names = ["local 3D medium\n(bound)", "Hensen 2015", "Storz 2023", "quantum\n(Tsirelson)"]
    vals = [2.0, E[0][1], E[1][1], 2 * math.sqrt(2)]
    errs = [0, E[0][2], E[1][2], 0]
    inset2.bar(range(4), vals, yerr=errs, color=[MUTED, S2, S2, S1], capsize=3)
    inset2.axhline(2.0, color=MUTED, ls="--", lw=1)
    inset2.set_xticks(range(4)); inset2.set_xticklabels(names, fontsize=7)
    inset2.set_ylim(1.6, 3.0); inset2.set_ylabel("CHSH S", fontsize=8); inset2.tick_params(labelsize=7)
    inset2.set_title("E  Bell: data beat every local medium", fontsize=10)
    fig.suptitle("Is quantum behaviour fluid behaviour?  Exact for one particle; needs extra rules for quantisation, spin and many particles",
                 fontsize=12, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    ax[1, 2].set_visible(False)
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    A1 = a1_breathing()
    A2 = a2_nodes()
    B = b_wallstrom()
    C = c_two_particles()
    D = d_spin()
    E = e_bell()
    figure(A1, A2, B, C, D, E)
    R.save()
