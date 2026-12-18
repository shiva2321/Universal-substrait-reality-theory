"""
r66 -- Mass as trapped, oscillating wave energy in the medium (entry E61).

Question (Shivam, 2026-12-13): "masses are the trapped energy waves which oscillate and are
trapped, which exerts pressure in the reality medium which generates mass and effects,
behaviours, properties ... light is a byproduct of the resonance energy that leaves the
oscillating energy trapped in the medium ... how does the energy get trapped and based on what?"

Tests (c = 1 throughout; every model is a textbook field theory, cited in E61):
  A  Trap = zero net pressure (von Laue).  Integrated stress of trapped objects vs free radiation.
  B  Inertia.  Push a phi^4 kink carrying a trapped oscillation (its shape mode) with a uniform
     force; fit its inertial mass; compare with its trapped energy.  Contrast: a self-trapped
     lump of a Galilean medium (bright soliton of the nonlinear Schroedinger equation).
  C  Weight.  Put kinks, a wobbling kink and sine-Gordon breathers in a curved static lapse
     N(x) = sqrt(1 + 2 g x) and compare their fall with a point-particle geodesic.
  D  Leakage ("light from the resonance").  Radiation from the wobbling kink (at 2 omega) and from
     a 3D oscillon (Derrick's theorem forbids a static 3D lump); trapped frequency vs the gap.
  E  Discreteness.  Bohr-Sommerfeld quantisation of the sine-Gordon breather vs the
     Dashen-Hasslacher-Neveu spectrum.

Run:  python3 research/r66_mass_as_trapped_waves.py            (~3 min on 4 cores)
      python3 research/r66_mass_as_trapped_waves.py --replot   (figure from cached npz)
"""
import os
import sys

import numpy as np
from scipy.optimize import curve_fit, brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lab import Report, save_fig, style, S1, S2, S3, MUTED, INK_2, RESULTS  # noqa: E402

NAME = "r66_mass_as_trapped_waves"
CACHE = os.path.join(RESULTS, NAME + "_data.npz")
R = Report(NAME)

# ----------------------------------------------------------------------------------------
# 1+1D leapfrog solver for  phi_tt = N d_x(N phi_x) - N^2 V'(phi) + f - sponge*phi_t
# ----------------------------------------------------------------------------------------


class Grid1D:
    def __init__(self, L=100.0, dx=0.05, edge=20.0):
        self.x = np.arange(-L, L + dx / 2, dx)
        self.dx = dx
        n = len(self.x)
        self.sp = np.zeros(n)
        m = np.abs(self.x) > L - edge
        self.sp[m] = 0.5 * ((np.abs(self.x[m]) - (L - edge)) / edge) ** 2


def evolve(grid, phi, vel, dVdphi, T, dt=0.025, force=0.0, lapse=None, every=20, probe=None):
    """Velocity-Verlet.  Returns list of (t, phi, vel) snapshots via callback `probe`."""
    x, dx, sp = grid.x, grid.dx, grid.sp
    n = len(x)
    if lapse is None:
        Nn = np.ones(n)
    else:
        Nn = lapse(x)
    Nh = 0.5 * (Nn[1:] + Nn[:-1])           # lapse at half points

    def acc(p, v):
        a = np.zeros(n)
        flux = Nh * (p[1:] - p[:-1]) / dx
        a[1:-1] = Nn[1:-1] * (flux[1:] - flux[:-1]) / dx
        return a - Nn ** 2 * dVdphi(p) + force - sp * v

    a = acc(phi, vel)
    out = []
    steps = int(round(T / dt))
    for k in range(steps + 1):
        if k % every == 0 and probe is not None:
            out.append(probe(k * dt, phi, vel))
        if k == steps:
            break
        vh = vel + 0.5 * dt * a
        phi = phi + dt * vh
        a = acc(phi, vh)
        vel = vh + 0.5 * dt * a
    return out, phi, vel


# phi^4 with meson mass 1:  V = (phi^2 - 1)^2 / 8,  kink tanh(x/2),  M = 2/3,
# shape mode omega_s = sqrt(3)/2, profile eta = sinh(x/2)/cosh^2(x/2)
V4 = lambda p: (p * p - 1) ** 2 / 8
dV4 = lambda p: 0.5 * p * (p * p - 1)
M4 = 2.0 / 3.0
OM_S = np.sqrt(3) / 2
eta = lambda x: np.sinh(x / 2) / np.cosh(x / 2) ** 2
# sine-Gordon with m = 1:  V = 1 - cos phi, kink M = 8, breather E = 16 sqrt(1 - w^2)
VSG = lambda p: 1 - np.cos(p)
dVSG = np.sin


def breather(x, t, w):
    k = np.sqrt(1 - w * w)
    return 4 * np.arctan(k / w * np.sin(w * t) / np.cosh(k * x))


def breather_dt(x, t, w, h=1e-5):
    return (breather(x, t + h, w) - breather(x, t - h, w)) / (2 * h)


def zero_cross(x, phi, level, near):
    s = np.sign(phi - level)
    i = np.where(s[1:] != s[:-1])[0]
    i = i[np.argmin(np.abs(x[i] - near))]
    return x[i] + (level - phi[i]) * (x[i + 1] - x[i]) / (phi[i + 1] - phi[i])


def window_moments(x, dx, phi, vel, V, X, half=20.0):
    px = np.gradient(phi, dx)
    w = np.abs(x - X) < half
    e = 0.5 * vel ** 2 + 0.5 * px ** 2 + V(phi)
    E = e[w].sum() * dx
    P = -(vel * px)[w].sum() * dx
    Txx = (0.5 * vel ** 2 + 0.5 * px ** 2 - V(phi))[w].sum() * dx
    Xc = (x * e)[w].sum() * dx / E
    return E, P, Txx, Xc


def compute():
    data = {}
    g1 = Grid1D()
    x, dx = g1.x, g1.dx

    # ------------------------------------------------------------------ B: inertia (relativistic)
    R.section("B. Inertia of trapped oscillation energy: push a wobbling phi^4 kink")
    eps = 0.0005
    F = 2 * eps                      # force on the kink = vacuum-energy difference
    amps = [0.0, 0.2, 0.35, 0.5]
    rows = []
    for A in amps:
        phi0 = np.tanh(x / 2) + A * eta(x)

        def probe(t, p, v):
            X = zero_cross(x, p, 0.0, 0.0)
            E, P, Txx, _ = window_moments(x, dx, p, v, V4, X)
            return t, X, E, P

        out, _, _ = evolve(g1, phi0, np.zeros_like(x), lambda p: dV4(p) - eps, 160.0, probe=probe)
        out = np.array(out)
        t, X, E, P = out.T
        f = lambda tt, M, x0: x0 - (M / F) * (np.sqrt(1 + (F * tt / M) ** 2) - 1)
        (Mfit, x0), cov = curve_fit(f, t, X, p0=[0.7, 0.0])
        Erest = np.sqrt(E ** 2 - P ** 2)
        rows.append((A, Mfit, np.sqrt(cov[0, 0]), Erest.mean(), Erest.std(), E[0]))
        data[f"push_t_{A}"] = t
        data[f"push_X_{A}"] = X
        data[f"push_M_{A}"] = Mfit
        R(f"  A = {A:4.2f}: fitted inertial mass {Mfit:.4f} +- {np.sqrt(cov[0,0]):.4f};"
          f"  trapped rest energy sqrt(E^2-P^2) = {Erest.mean():.4f} (spread {Erest.std():.4f});"
          f"  ratio {Mfit/Erest.mean():.4f}")
    rows = np.array(rows)
    data["push_rows"] = rows
    dE = rows[:, 3] - rows[0, 3]
    dM = rows[:, 1] - rows[0, 1]
    slope = np.sum(dE[1:] * dM[1:]) / np.sum(dE[1:] ** 2)
    R(f"  Extra inertia / extra trapped energy (slope through bare kink): {slope:.3f}  (E = mc^2 predicts 1)")
    R(f"  Bare kink: fitted {rows[0,1]:.4f} vs exact M = 2/3 = {M4:.4f}")
    data["push_slope"] = slope

    # ------------------------------------------------------------------ B': Galilean contrast
    R.section("B'. Galilean contrast: self-trapped lump (bright NLS soliton) under a uniform force")
    Lg, Ng = 100.0, 4096
    xs = np.linspace(-Lg, Lg, Ng, endpoint=False)
    kx = 2 * np.pi * np.fft.fftfreq(Ng, d=xs[1] - xs[0])
    Fn, dtn, Tn = 0.01, 0.005, 40.0
    Nat = 2.0
    nls = []
    for gcpl in [0.5, 1.0, 2.0, 3.0]:
        kap = gcpl * Nat / 2
        psi = np.sqrt(gcpl) * 0 + (kap / np.sqrt(gcpl)) / np.cosh(kap * xs)   # norm = Nat
        Nn = np.sum(np.abs(psi) ** 2) * (xs[1] - xs[0])
        Eint = -(gcpl ** 2) * Nat ** 3 / 24
        ts, Xs = [], []
        half = np.exp(-0.25j * dtn * kx ** 2)
        for k in range(int(Tn / dtn) + 1):
            if k % 100 == 0:
                rho = np.abs(psi) ** 2
                ts.append(k * dtn)
                Xs.append(np.sum(xs * rho) / np.sum(rho))
            psi = np.fft.ifft(half * np.fft.fft(psi))
            psi = psi * np.exp(-1j * dtn * (-gcpl * np.abs(psi) ** 2 + Fn * xs))
            psi = np.fft.ifft(half * np.fft.fft(psi))
        ts, Xs = np.array(ts), np.array(Xs)
        a = np.polyfit(ts, Xs, 2)[0] * 2
        m_in = Fn * Nn / (-a)            # total force / acceleration
        nls.append((gcpl, Nn, Eint, m_in))
        R(f"  coupling {gcpl:3.1f}: norm {Nn:.4f}, internal (binding) energy {Eint:+.4f},"
          f" inertial mass F_tot/a = {m_in:.5f}")
    nls = np.array(nls)
    data["nls"] = nls
    sl = np.polyfit(nls[:, 2], nls[:, 3], 1)[0]
    R(f"  Galilean: d(inertial mass)/d(trapped energy) = {sl:.2e}  (relativistic: 1).")
    R("  The lump's inertia is its particle count, not its energy: binding energy has no inertia.")
    data["nls_slope"] = sl

    # ------------------------------------------------------------------ A: von Laue / virial
    R.section("A. Trapping = zero integrated pressure (von Laue); free waves carry pressure")
    px = np.gradient(np.tanh(x / 2), dx)
    Txx_k = np.sum(0.5 * px ** 2 - V4(np.tanh(x / 2))) * dx
    R(f"  phi^4 kink at rest: int T_xx = {Txx_k:.2e}  (energy {np.sum(px**2)*dx:.4f})")
    laue = {"phi4 kink": (Txx_k, M4)}
    for w in [0.3, 0.6, 0.9]:
        Tper = 2 * np.pi / w
        tt = np.linspace(0, Tper, 401)[:-1]
        tx, ee = [], []
        for t in tt:
            p = breather(x, t, w)
            v = breather_dt(x, t, w)
            q = np.gradient(p, dx)
            tx.append(np.sum(0.5 * v ** 2 + 0.5 * q ** 2 - VSG(p)) * dx)
            ee.append(np.sum(0.5 * v ** 2 + 0.5 * q ** 2 + VSG(p)) * dx)
        R(f"  SG breather w = {w}: <int T_xx> over a period = {np.mean(tx):+.2e}; instantaneous range"
          f" [{min(tx):+.3f}, {max(tx):+.3f}];  E = {np.mean(ee):.4f} (exact {16*np.sqrt(1-w*w):.4f})")
        laue[f"breather w={w}"] = (np.mean(tx), np.mean(ee))
    # wobbling kink, force free
    A = 0.5
    rec = []

    def probe_w(t, p, v):
        E, P, Txx, _ = window_moments(x, dx, p, v, V4, 0.0, half=15.0)
        return t, Txx, E

    out, _, _ = evolve(g1, np.tanh(x / 2) + A * eta(x), np.zeros_like(x), dV4, 60.0, every=2,
                       probe=probe_w)
    out = np.array(out)
    nper = int((2 * np.pi / OM_S) * 6 / (0.025 * 2))
    R(f"  wobbling phi^4 kink (A = 0.5): <int T_xx> over 6 wobble periods = {out[-nper:,1].mean():+.2e};"
      f" instantaneous range [{out[:,1].min():+.3f}, {out[:,1].max():+.3f}], E = {out[-1,2]:.4f}")
    laue["wobbling kink"] = (out[-nper:, 1].mean(), out[-1, 2])
    # free massless pulse
    p = np.exp(-x ** 2 / 4)
    v = np.gradient(p, dx)          # right-moving pulse phi(x - t): phi_t = -phi_x ... sign irrelevant
    q = np.gradient(p, dx)
    Txx_r = np.sum(0.5 * v ** 2 + 0.5 * q ** 2) * dx
    E_r = Txx_r
    R(f"  free massless pulse: int T_xx / E = {Txx_r/E_r:.4f} (radiation pressure equals its energy in 1D)")
    R("  => naive inertia of 'light in a box' without its walls: (E + int p)/c^2 = 2E/c^2 in 1D")
    R("     (4E/3c^2 in 3D); the trap's tension supplies -int p, and only then does m = E/c^2.")
    data["laue_names"] = np.array(list(laue.keys()))
    data["laue_vals"] = np.array(list(laue.values()))

    # ------------------------------------------------------------------ C: weight (fall in a lapse)
    R.section("C. Weight: fall in a curved static lapse N = sqrt(1 + 2 g x), compared with a geodesic")
    gg = 0.0015
    lapse = lambda xx: np.sqrt(1 + 2 * gg * xx)
    g2 = Grid1D(L=90.0)
    x2, dx2 = g2.x, g2.dx
    T = 150.0

    # geodesic of a point particle released at rest at x = 0
    def geo(Tend, dt=0.01):
        xx, pp = 0.0, 0.0
        res = [(0.0, 0.0)]
        Nf = lambda z: np.sqrt(1 + 2 * gg * z)
        dN = lambda z: gg / np.sqrt(1 + 2 * gg * z)

        def rhs(z, p):
            N = Nf(z)
            return p * N / np.sqrt(1 + p * p), -dN(z) * np.sqrt(1 + p * p)
        for k in range(int(Tend / dt)):
            k1 = rhs(xx, pp)
            k2 = rhs(xx + dt / 2 * k1[0], pp + dt / 2 * k1[1])
            k3 = rhs(xx + dt / 2 * k2[0], pp + dt / 2 * k2[1])
            k4 = rhs(xx + dt * k3[0], pp + dt * k3[1])
            xx += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            pp += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
            res.append(((k + 1) * dt, xx))
        return np.array(res)
    G = geo(T)
    data["geo"] = G
    objs = {
        "phi4 kink": (np.tanh(x2 / 2), np.zeros_like(x2), dV4, V4, "zero"),
        "phi4 kink + trapped wobble (A=0.5)": (np.tanh(x2 / 2) + 0.5 * eta(x2), np.zeros_like(x2), dV4, V4, "zero"),
        "sine-Gordon kink": (4 * np.arctan(np.exp(x2)), np.zeros_like(x2), dVSG, VSG, "pi"),
        "sine-Gordon breather w=0.8": (breather(x2, 0.0, 0.8), breather_dt(x2, 0.0, 0.8), dVSG, VSG, "cent"),
        "sine-Gordon breather w=0.4": (breather(x2, 0.0, 0.4), breather_dt(x2, 0.0, 0.4), dVSG, VSG, "cent"),
    }
    fall = {}
    for name, (p0, v0, dV, V, mode) in objs.items():
        state = {"X": 0.0}

        def probe(t, p, v, mode=mode, V=V):
            if mode == "zero":
                X = zero_cross(x2, p, 0.0, state["X"])
            elif mode == "pi":
                X = zero_cross(x2, p, np.pi, state["X"])
            else:
                X = window_moments(x2, dx2, p, v, V, state["X"], half=25.0)[3]
            state["X"] = X
            return t, X
        out, _, _ = evolve(g2, p0, v0, dV, T, lapse=lapse, probe=probe)
        out = np.array(out)
        Xg = np.interp(out[:, 0], G[:, 0], G[:, 1])
        # breather centroid oscillates slightly at its frequency; fit X = s * Xgeo + c
        s, c0 = np.polyfit(Xg, out[:, 1], 1)
        fall[name] = (s, out[-1, 1], Xg[-1])
        data[f"fall_{name}"] = out
        R(f"  {name:38s}: fall / geodesic fall = {s:.4f};  X(150) = {out[-1,1]:+.3f}  (geodesic {Xg[-1]:+.3f})")
    data["fall_names"] = np.array(list(fall.keys()))
    data["fall_vals"] = np.array(list(fall.values()))

    # ------------------------------------------------------------------ D1: leakage, wobbling kink
    R.section("D. Leakage: the trapped oscillation radiates ('light from the resonance')")
    g3 = Grid1D(L=160.0, edge=40.0)
    x3, dx3 = g3.x, g3.dx
    i40 = np.argmin(np.abs(x3 - 40.0))
    def probe_l(t, p, v):
        amp = np.sum((p - np.tanh(x3 / 2)) * eta(x3)) * dx3 / (4.0 / 3.0)
        return t, amp, p[i40] - 1.0
    A0 = 0.5
    out, _, _ = evolve(g3, np.tanh(x3 / 2) + A0 * eta(x3), np.zeros_like(x3), dV4, 2000.0, every=4,
                       probe=probe_l)
    out = np.array(out)
    t, amp, rad = out.T
    # envelope: running max of |amp| over one period
    per = 2 * np.pi / OM_S
    nb = int(per / (0.025 * 4)) + 1
    env_t, env = [], []
    for j in range(0, len(t) - nb, nb):
        env_t.append(t[j:j + nb].mean())
        env.append(np.abs(amp[j:j + nb]).max())
    env_t, env = np.array(env_t), np.array(env)
    late = env_t > 1000
    pexp = np.polyfit(np.log(env_t[late]), np.log(env[late]), 1)[0]
    # Manton-Merabet law A^2 = A0^2 / (1 + k A0^2 t)  <=>  1/A^2 linear in t
    mid = env_t > 100
    kk, c0 = np.polyfit(env_t[mid], 1 / env[mid] ** 2, 1)
    resid = 1 / env[mid] ** 2 - (kk * env_t[mid] + c0)
    r2 = 1 - np.sum(resid ** 2) / np.sum((1 / env[mid] ** 2 - np.mean(1 / env[mid] ** 2)) ** 2)
    # spectra
    sel = t > 200
    fr = 2 * np.pi * np.fft.rfftfreq(sel.sum(), d=t[1] - t[0])
    S_core = np.abs(np.fft.rfft((amp[sel] - amp[sel].mean()) * np.hanning(sel.sum())))
    S_rad = np.abs(np.fft.rfft((rad[sel] - rad[sel].mean()) * np.hanning(sel.sum())))
    w_core = fr[np.argmax(S_core * (fr > 0.3))]
    w_rad = fr[np.argmax(S_rad * (fr > 1.0))]
    R(f"  wobbling kink: trapped frequency {w_core:.4f} (shape mode sqrt(3)/2 = {OM_S:.4f}; gap = 1)")
    R(f"  radiation at x = 40 peaks at {w_rad:.4f} (2 x trapped = {2*w_core:.4f}; above the gap)")
    R(f"  wobble amplitude: 1/A^2 is linear in t (R^2 = {r2:.4f}, slope k = {kk:.4f}) for t > 100, i.e."
      f" A^2 = A0^2/(1 + k A0^2 t), the Manton & Merabet (1997) law (A ~ t^-1/2 asymptotically);")
    R(f"    local log-slope at t > 1000 = {pexp:.3f} (still approaching -1/2); A = {env[0]:.3f} -> {env[-1]:.3f} over t = 2000")
    data.update(wob_t=t, wob_amp=amp, wob_env_t=env_t, wob_env=env, wob_fr=fr, wob_Score=S_core,
                wob_Srad=S_rad, wob_pexp=pexp, wob_k=kk, wob_r2=r2)

    # ------------------------------------------------------------------ D2: 3D oscillon
    R.section("D'. 3D: Derrick forbids a static lump; an oscillating one (oscillon) self-traps and leaks")
    dr, Rmax = 0.05, 200.0
    r = (np.arange(int(Rmax / dr)) + 0.5) * dr
    n = len(r)
    spr = np.zeros(n)
    m = r > Rmax - 50
    spr[m] = 0.5 * ((r[m] - (Rmax - 50)) / 50) ** 2
    dt3 = 0.02
    i40r = np.argmin(np.abs(r - 40.0))

    def run_osc(R0, Tend, keep=False):
        p = -1 + 2 * np.exp(-r ** 2 / R0 ** 2)
        v = np.zeros(n)

        def acc(p, v):
            gh = np.empty(n + 2)
            gh[1:-1] = p
            gh[0] = p[0]
            gh[-1] = p[-1]
            lap = (gh[2:] - 2 * gh[1:-1] + gh[:-2]) / dr ** 2 + (gh[2:] - gh[:-2]) / (dr * r)
            return lap - p * (p * p - 1) - spr * v
        a = acc(p, v)
        rec = []
        core = r < 10
        for k in range(int(Tend / dt3) + 1):
            if k % 10 == 0:
                pr = np.gradient(p, dr)
                Vv = 0.25 * (p * p - 1) ** 2
                w4 = 4 * np.pi * r * r * dr
                Ec = ((0.5 * v * v + 0.5 * pr * pr + Vv) * w4)[core].sum()
                Tii = ((1.5 * v * v - 0.5 * pr * pr - 3 * Vv) * w4)[core].sum()   # T_ij = d_i phi d_j phi + delta_ij L
                rec.append((k * dt3, Ec, p[0], p[i40r], Tii))
            vh = v + 0.5 * dt3 * a
            p = p + dt3 * vh
            a = acc(p, vh)
            v = vh + 0.5 * dt3 * a
        return np.array(rec)

    life = []
    for R0 in [1.5, 2.0, 2.4, 2.86, 3.5, 4.5, 5.5]:
        rec = run_osc(R0, 6000.0)
        E0 = rec[0, 1]
        tt, Ec = rec[:, 0], rec[:, 1]
        # lifetime: last time the core still holds more than 15 energy units (vacuum bubble ~ 0)
        alive = Ec > 15.0
        tl = tt[alive][-1] if alive.any() else 0.0
        life.append((R0, E0, tl, Ec[np.searchsorted(tt, 300.0)]))
        data[f"osc_{R0}"] = rec[::5]
        R(f"  R0 = {R0:4.2f}: initial energy {E0:7.2f}; core energy at t=300 {Ec[np.searchsorted(tt,300.0)]:6.2f};"
          f" core holds > 15 until t = {tl:7.1f}{' (still alive at 6000)' if tl >= 5999 else ''}")
        if R0 == 2.86:
            sel = (tt > 300) & (tt < 2300)
            fr3 = 2 * np.pi * np.fft.rfftfreq(sel.sum(), d=tt[1] - tt[0])
            Sc = np.abs(np.fft.rfft((rec[sel, 2] - rec[sel, 2].mean()) * np.hanning(sel.sum())))
            Sr = np.abs(np.fft.rfft((rec[sel, 3] - rec[sel, 3].mean()) * np.hanning(sel.sum())))
            wc = fr3[np.argmax(Sc * (fr3 > 0.3))]
            wr = fr3[np.argmax(Sr * (fr3 > 1.5))]
            Tavg = rec[sel, 4].mean()
            Eavg = rec[sel, 1].mean()
            R(f"    oscillon core frequency {wc:.4f} < gap sqrt(2) = {np.sqrt(2):.4f};"
              f" radiation at r = 40 peaks at {wr:.4f} = {wr/wc:.2f} x core (above the gap)")
            R(f"    time-averaged int T_ii (r<10) = {Tavg:+.3f} vs core energy {Eavg:.2f}"
              f" (ratio {Tavg/Eavg:+.4f}; von Laue predicts 0 for a trapped object)")
            data.update(osc_fr=fr3, osc_Sc=Sc, osc_Sr=Sr, osc_wc=wc, osc_wr=wr, osc_Tratio=Tavg / Eavg)
    data["osc_life"] = np.array(life)

    # ------------------------------------------------------------------ E: discreteness
    R.section("E. Discreteness: Bohr-Sommerfeld quantisation of the trapped oscillation (sine-Gordon breather)")
    # L = (1/b2)[ phi_t^2/2 - phi_x^2/2 + cos phi - 1 ],  M_kink = 8/b2,  breather E = (16/b2) sqrt(1-w^2)
    xq = np.linspace(-60, 60, 6001)
    dxq = xq[1] - xq[0]

    def action(w, b2):
        kw = np.sqrt(1 - w * w)
        xq = np.linspace(-40 / kw, 40 / kw, 4001)    # breather width 1/k grows as w -> 1
        dxq = xq[1] - xq[0]
        Tp = 2 * np.pi / w
        tt = np.linspace(0, Tp, 801)[:-1]
        J = 0.0
        for t in tt:
            J += np.sum(breather_dt(xq, t, w) ** 2) * dxq
        return J * (Tp / len(tt)) / b2

    ws = np.sort(1 - np.geomspace(1e-4, 0.98, 140))
    for b2 in [1.0, 4.0]:
        J = np.array([action(w, b2) for w in ws])
        Ecl = 16 / b2 * np.sqrt(1 - ws ** 2)
        nmax = int(np.floor(J.max() / (2 * np.pi)))
        levels = []
        for nlev in range(1, nmax + 1):
            wn = brentq(lambda w: np.interp(w, ws, J) - 2 * np.pi * nlev, ws[0], ws[-1])
            En = 16 / b2 * np.sqrt(1 - wn ** 2)
            Edhn = 2 * (8 / b2) * np.sin(nlev * b2 / 16)
            levels.append((nlev, En, Edhn))
        levels = np.array(levels)
        err = np.max(np.abs(levels[:, 1] / levels[:, 2] - 1))
        R(f"  beta^2 = {b2}: {nmax} bound levels below 2M (DHN: n < 8 pi / beta^2 = {8*np.pi/b2:.2f});"
          f" max |E_n / [2M sin(n beta^2/16)] - 1| = {err:.1e}")
        R("    E_n / m = " + ", ".join(f"{e:.3f}" for e in levels[:6, 1]) + (" ..." if nmax > 6 else ""))
        data[f"q_J_{b2}"] = J
        data[f"q_E_{b2}"] = Ecl
        data[f"q_levels_{b2}"] = levels
    data["q_ws"] = ws
    np.savez(CACHE, **data)
    return data


def plot(d):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(2, 3, figsize=(15, 9))

    # (a) push test
    a = ax[0, 0]
    for A, col in [(0.0, S1), (0.5, S2)]:
        t, X = d[f"push_t_{A}"], d[f"push_X_{A}"]
        a.plot(t, X, color=col, label=f"kink, wobble A={A}: fitted m = {float(d[f'push_M_{A}']):.3f}")
    a.set_xlabel("time  (1/m)")
    a.set_ylabel("kink position")
    a.set_title("Same push, two kinks: the one with a trapped wobble moves less")
    a.legend(loc="lower left", fontsize=8)

    # (b) inertia vs trapped energy
    a = ax[0, 1]
    rows = d["push_rows"]
    dE = rows[:, 3] - rows[0, 3]
    dM = rows[:, 1] - rows[0, 1]
    a.plot([-0.2, 0.2], [-0.2, 0.2], "--", color=MUTED, lw=1)
    a.text(0.03, 0.17, "slope 1: Δm = ΔE/c²", color=INK_2, fontsize=8)
    a.errorbar(dE, dM, yerr=rows[:, 2], fmt="o", color=S1, label="relativistic medium (φ⁴ kink + wobble)")
    nls = d["nls"]
    a.plot(nls[:, 2] - nls[0, 2], (nls[:, 3] - nls[0, 3]), "s", color=S2,
           label="Galilean medium (bright NLS lump)")
    a.set_xlabel("extra trapped energy  ΔE")
    a.set_ylabel("extra inertial mass  Δm")
    a.set_title("Trapped energy has inertia only if the medium is relativistic")
    a.legend(loc="upper left", fontsize=8)
    a.set_xlim(-3.1, 0.3)
    a.set_ylim(-0.03, 0.2)

    # (c) fall
    a = ax[0, 2]
    G = d["geo"]
    a.plot(G[:, 0], G[:, 1], "--", color=MUTED, lw=1.2, label="point-particle geodesic")
    for nm, col, ms in [("phi4 kink", S1, 9), ("phi4 kink + trapped wobble (A=0.5)", S2, 6),
                    ("sine-Gordon breather w=0.4", S3, 3)]:
        o = d[f"fall_{nm}"]
        a.plot(o[::10, 0], o[::10, 1], "o", ms=ms, mfc="none" if ms > 4 else col, color=col, label=nm.replace("phi4", "φ⁴"))
    a.set_xlabel("time")
    a.set_ylabel("position")
    a.set_title("Weight: kink, wobbling kink and breather fall on the geodesic")
    a.legend(loc="lower left", fontsize=8)

    # (d) leakage spectra
    a = ax[1, 0]
    fr, Sc, Sr = d["wob_fr"], d["wob_Score"], d["wob_Srad"]
    a.semilogy(fr, Sc / Sc.max(), color=S1, label="trapped wobble (at the kink)")
    a.semilogy(fr, Sr / Sr.max(), color=S2, label="radiation far away (x = 40)")
    a.axvline(1.0, color=MUTED, ls="--", lw=1)
    a.text(1.02, 2e-5, "gap m", color=INK_2, fontsize=8)
    a.set_xlim(0, 2.6)
    a.set_ylim(1e-6, 2)
    a.set_xlabel("frequency ω  (units of m)")
    a.set_ylabel("spectrum (normalised)")
    a.set_title("Trapped below the gap at ω_s; leaks at 2ω_s, above it")
    a.legend(loc="upper right", fontsize=8)

    # (e) oscillon
    a = ax[1, 1]
    for R0, col in [(1.5, S1), (2.86, S2), (5.5, S3)]:
        o = d[f"osc_{R0}"]
        a.plot(o[:, 0], o[:, 1], color=col, lw=1.2, label=f"initial radius {R0}")
    a.set_xlabel("time  (1/m)")
    a.set_ylabel("energy inside r < 10")
    a.set_title("3D oscillon: only starting sizes 2.4–3.5 self-trap (hundreds of periods)")
    a.legend(loc="upper right", fontsize=8)

    # (f) quantisation
    a = ax[1, 2]
    ws = d["q_ws"]
    b2 = 4.0
    J, E = d[f"q_J_{b2}"], d[f"q_E_{b2}"]
    a.plot(J / (2 * np.pi), E, color=S1, label="classical breathers (continuous)")
    lv = d[f"q_levels_{b2}"]
    a.plot(lv[:, 0], lv[:, 1], "o", color=S2, label="Bohr–Sommerfeld: action = 2πnħ")
    a.plot(lv[:, 0], lv[:, 2], "x", color=INK_2, ms=8, label="DHN: 2M sin(nβ²/16)")
    a.axhline(16 / b2, color=MUTED, ls="--", lw=1)
    a.text(0.2, 16 / b2 * 1.02, "2M (kink + antikink)", color=INK_2, fontsize=8)
    a.set_xlabel("action / 2πħ")
    a.set_ylabel("energy  (units of m c²)")
    a.set_title("Discrete masses appear only when ħ quantises the action (β² = 4)")
    a.legend(loc="lower right", fontsize=8)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    if "--replot" in sys.argv and os.path.exists(CACHE):
        d = dict(np.load(CACHE, allow_pickle=True))
    else:
        d = compute()
        R.save()
    plot(d)
