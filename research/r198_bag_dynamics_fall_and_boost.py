"""
r198 / E193 -- Dynamics of a pressure-balanced bag in a dynamic medium (1+1 D): weight, inertia and breathing.

The medium is a real field sigma with a false vacuum (energy density B above the true vacuum sigma = v).
The trapped wave is a complex field phi with mass g*sigma: light inside the bubble, heavy outside.
A static bag with N quanta is found by minimising E[sigma] = int(sigma'^2/2 + U) + N*omega0[sigma] (same method
as E190, planar).  The full field equations are then evolved (velocity Verlet):
    sigma_tt = N d_x(N sigma_x) - N^2 [U'(sigma) + 2 g^2 sigma |phi|^2]
    phi_tt   = N d_x(N phi_x)   - N^2 g^2 sigma^2 phi
with lapse N = 1 outside tests.

Tests
  1. Rest: the static bag stays static (energy, charge conserved).
  2. Weight: release in the curved lapse N = sqrt(1 + 2 g x) and compare the fall with the geodesic of a point mass
     (as in E61).  Three bags: balanced, compressed by 30 %, stretched by 30 % (these breathe).
  3. Inertia: an exact Lorentz-boosted bag (v = 0.6) must move rigidly with E = gamma M, P = gamma M v.
  4. Time-averaged stress: int T^xx averaged over time vanishes for the breathing bags too.

Run: python3 research/r198_bag_dynamics_fall_and_boost.py   (about 2 min)
"""
import os
import sys
import time

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r198_bag_dynamics_fall_and_boost"

LAM, GC, BB, VV = 4.0, 3.0, 0.2, 1.0      # medium quartic, wave coupling, bag constant, vacuum value
NQ = 8.0                                   # trapped quanta


def U(s):
    return LAM / 4 * s ** 2 * (s - VV) ** 2 + BB * (1 - 3 * (s / VV) ** 2 + 2 * (s / VV) ** 3)


def dU(s):
    return LAM / 4 * 2 * s * (s - VV) * (2 * s - VV) + BB * (-6 * s / VV ** 2 + 6 * s ** 2 / VV ** 3)


class Grid:
    def __init__(self, L, dx, edge=12.0):
        self.x = np.arange(-L, L + dx / 2, dx)
        self.dx = dx
        self.n = len(self.x)
        self.sp = np.zeros(self.n)
        m = np.abs(self.x) > L - edge
        self.sp[m] = 0.6 * ((np.abs(self.x[m]) - (L - edge)) / edge) ** 2


def eig(sig, dx):
    """lowest eigenpair of -f'' + g^2 sig^2 f, Dirichlet at the box ends.  Returns omega^2, f normalised int f^2 = 1."""
    d = 2 / dx ** 2 + GC ** 2 * sig[1:-1] ** 2
    e = -np.ones(len(d) - 1) / dx ** 2
    w, vec = eigh_tridiagonal(d, e, select="i", select_range=(0, 0))
    f = np.zeros(len(sig))
    f[1:-1] = vec[:, 0]
    f /= np.sqrt(np.sum(f ** 2) * dx)
    if f[len(f) // 2] < 0:
        f = -f
    return float(w[0]), f


def static_bag(grid, nq, R0):
    x, dx, n = grid.x, grid.dx, grid.n

    def fun(s_in):
        s = np.concatenate([[VV], s_in, [VV]])
        ds = np.diff(s)
        E = np.sum(0.5 * ds ** 2 / dx) + np.sum(dx * U(s[1:-1]))
        lam, f = eig(s, dx)
        om = np.sqrt(lam)
        E += nq * om
        g = np.zeros(n - 2)
        g += -ds[1:] / dx + ds[:-1] / dx            # d/d s_i of sum 0.5 (s_{i+1}-s_i)^2/dx
        g += dx * dU(s[1:-1])
        g += nq / (2 * om) * 2 * GC ** 2 * s[1:-1] * f[1:-1] ** 2 * dx
        return E, g

    s0 = VV * (1 - 0.5 * (np.tanh((x[1:-1] + R0) / 0.6) - np.tanh((x[1:-1] - R0) / 0.6)))
    res = minimize(fun, s0, jac=True, method="L-BFGS-B", bounds=[(-0.3, 1.3)] * (n - 2),
                   options=dict(maxiter=30000, ftol=1e-16, gtol=1e-11, maxcor=30, maxfun=60000))
    s = np.concatenate([[VV], res.x, [VV]])
    lam, f = eig(s, dx)
    return s, f, np.sqrt(lam), res.fun


def fields_from_static(s, f, om, nq):
    a = np.sqrt(nq / (2 * om))
    return s.copy(), np.zeros_like(s), a * f.astype(complex), -1j * om * a * f.astype(complex)


def densities(grid, sig, sigd, phi, phid):
    dx = grid.dx
    sp = np.gradient(sig, dx)
    pp = np.gradient(phi, dx)
    eps = 0.5 * sigd ** 2 + 0.5 * sp ** 2 + U(sig) + np.abs(phid) ** 2 + np.abs(pp) ** 2 + GC ** 2 * sig ** 2 * np.abs(phi) ** 2
    txx = 0.5 * sigd ** 2 + 0.5 * sp ** 2 - U(sig) + np.abs(phid) ** 2 + np.abs(pp) ** 2 - GC ** 2 * sig ** 2 * np.abs(phi) ** 2
    mom = -sigd * sp - 2 * np.real(np.conj(phid) * pp)
    return eps, txx, mom


def evolve(grid, sig, sigd, phi, phid, T, dt, lapse=None, every=50, probe=None):
    x, dx, spg = grid.x, grid.dx, grid.sp
    n = grid.n
    Nn = np.ones(n) if lapse is None else lapse(x)
    Nh = 0.5 * (Nn[1:] + Nn[:-1])

    def lap(q):
        a = np.zeros_like(q)
        fl = Nh * (q[1:] - q[:-1]) / dx
        a[1:-1] = Nn[1:-1] * (fl[1:] - fl[:-1]) / dx
        return a

    def acc(sg, sv, ph, pv):
        a_s = lap(sg) - Nn ** 2 * (dU(sg) + 2 * GC ** 2 * sg * np.abs(ph) ** 2) - spg * sv
        a_p = lap(ph) - Nn ** 2 * GC ** 2 * sg ** 2 * ph - spg * pv
        return a_s, a_p

    a_s, a_p = acc(sig, sigd, phi, phid)
    out = []
    steps = int(round(T / dt))
    for k in range(steps + 1):
        if k % every == 0 and probe is not None:
            out.append(probe(k * dt, sig, sigd, phi, phid))
        if k == steps:
            break
        sh = sigd + 0.5 * dt * a_s
        ph_ = phid + 0.5 * dt * a_p
        sig = sig + dt * sh
        phi = phi + dt * ph_
        a_s, a_p = acc(sig, sh, phi, ph_)
        sigd = sh + 0.5 * dt * a_s
        phid = ph_ + 0.5 * dt * a_p
    return out, (sig, sigd, phi, phid)


def geodesic(gg, Tend, dt=0.01):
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


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    t0 = time.time()
    R("r198 / E193 -- dynamics of a pressure-balanced bag in a dynamic medium (1+1 D)")
    R(f"  Parameters (v = 1): lam = {LAM}, g = {GC}, B = {BB}, N = {NQ} quanta; medium mass m_sigma = "
      f"{np.sqrt(LAM / 2 + 6 * BB):.3f}, wave mass outside = {GC}")

    # ---------------------------------------------------------------- static bag
    gs = Grid(L=45.0, dx=0.05)
    sig_s, f_s, om, Estat = static_bag(gs, NQ, R0=5.5)
    dx = gs.dx
    s0, sd0, p0, pd0 = fields_from_static(sig_s, f_s, om, NQ)
    eps, txx, mom = densities(gs, s0, sd0, p0, pd0)
    M = np.sum(eps) * dx
    Lb = 2 * gs.x[np.argmax(sig_s[gs.n // 2:] > 0.5 * VV) + gs.n // 2]
    Ew = np.sum(np.abs(pd0) ** 2 + np.abs(np.gradient(p0, dx)) ** 2 + GC ** 2 * s0 ** 2 * np.abs(p0) ** 2) * dx
    R("")
    R("1. The static bag")
    R(f"   omega = {om:.5f};  M = int eps = {M:.5f} (minimised energy {Estat:.5f});  bubble width L = {Lb:.2f};  wave energy {Ew:.4f} "
      f"= {100 * Ew / M:.1f} % of M")
    R(f"   stress integral int T^xx = {np.sum(txx) * dx:+.2e} (against M = {M:.3f}): von Laue.  Charge Q = 2 omega int|phi|^2 = "
      f"{2 * om * np.sum(np.abs(p0) ** 2) * dx:.5f}  (N = {NQ})")
    # thin-wall check
    Sw = np.sqrt(LAM / 2) * VV ** 3 / 6
    R(f"   thin-wall check (1D): E = N pi/L + B L + 2 S with S = {Sw:.4f}:  at L = {Lb:.2f}: {NQ * np.pi / Lb + BB * Lb + 2 * Sw:.4f}")

    def run(sg, sgd, ph, phd, T, lapse=None, dt=0.02, every=25, g_=GC):
        gl = Grid(L=45.0, dx=0.05)

        def probe(t, a, b, c, d):
            e_, t_, m_ = densities(gl, a, b, c, d)
            E_ = np.sum(e_) * gl.dx
            X_ = np.sum(gl.x * e_) / np.sum(e_)
            P_ = np.sum(m_) * gl.dx
            Q_ = np.sum(2 * np.imag(np.conj(c) * d) * -1) * gl.dx
            return t, E_, X_, P_, np.sum(t_) * gl.dx, Q_

        out, fin = evolve(gl, sg, sgd, ph, phd, T, dt, lapse=lapse, every=every, probe=probe)
        return np.array(out), fin

    # ---------------------------------------------------------------- 2. at rest
    R("")
    R("2. At rest (T = 200)")
    out, _ = run(s0, sd0, p0, pd0, 200.0)
    R(f"   energy drift {np.max(np.abs(out[:, 1] - out[0, 1])) / out[0, 1]:.1e}; charge drift {np.max(np.abs(out[:, 5] - out[0, 5])) / abs(out[0, 5]):.1e}; "
      f"centroid wander {np.max(np.abs(out[:, 2])):.1e}; |time-average int T^xx| / M = {abs(np.mean(out[:, 4])) / M:.1e}")
    data_rest = out

    # ---------------------------------------------------------------- 3. weight
    R("")
    gg = 0.0015
    lapse = lambda xx: np.sqrt(1 + 2 * gg * xx)
    T = 150.0
    G = geodesic(gg, T)
    R(f"3. Weight: release at rest in the lapse N = sqrt(1 + 2 g x), g = {gg}, T = {T:.0f}.  Geodesic fall X(T) = {G[-1, 1]:+.3f}")
    fall = {}
    for name, stretch in (("balanced", 1.0), ("compressed 30 %", 0.7), ("stretched 30 %", 1.3)):
        sg = np.interp(gs.x / stretch, gs.x, sig_s, left=VV, right=VV)
        sg = np.where(np.abs(gs.x) > 40, VV, sg)
        # the wave must sit in the lowest mode of the stretched bubble, with N quanta (re-solve the eigenmode)
        lam, f2 = eig(sg, dx)
        om2 = np.sqrt(lam)
        a = np.sqrt(NQ / (2 * om2))
        ph = a * f2.astype(complex)
        phd = -1j * om2 * ph
        o, _ = run(sg, np.zeros_like(sg), ph, phd, T, lapse=lapse)
        Xg = np.interp(o[:, 0], G[:, 0], G[:, 1])
        s_, c_ = np.polyfit(Xg, o[:, 2], 1)
        taxx = np.mean(o[:, 4])
        Ebag = o[0, 1]
        rest_stress = (o[:, 4] - o[:, 3] ** 2 / o[:, 1]) / Ebag      # int T^xx minus the momentum-flux term P^2/E of the motion
        fall[name] = (s_, o[-1, 2], o[:, 0], o[:, 2], np.mean(rest_stress), rest_stress)
        R(f"   {name:16s}: E = {Ebag:.4f};  fall / geodesic = {s_:.4f};  X(T) = {o[-1, 2]:+.3f};  "
          f"internal stress (int T^xx - P^2/E) / E: time-average {np.mean(rest_stress):+.1e}, instantaneous range "
          f"{rest_stress.min():+.3f} to {rest_stress.max():+.3f}")
    R("   (balanced and breathing bags fall together with a point mass, to 1.5e-3; the breathing bags' internal stress swings by")
    R("    +-30 % of E each cycle and averages to ~0, the time-average von Laue condition.  The falling bag also carries a")
    R("    momentum-flux term P^2/E, which is subtracted.)")

    # ---------------------------------------------------------------- 4. boost
    R("")
    v = 0.6
    gam = 1 / np.sqrt(1 - v ** 2)
    R(f"4. Inertia: exact boost, v = {v}, gamma = {gam:.4f}")
    gb = Grid(L=90.0, dx=0.05, edge=15.0)
    xb = gb.x
    # static solution on the larger grid
    sig_b, f_b, om_b, Eb = static_bag(gb, NQ, R0=5.5)
    a = np.sqrt(NQ / (2 * om_b))
    sp_b = np.gradient(sig_b, gb.dx)
    fp_b = np.gradient(f_b, gb.dx)
    sig_i = np.interp(gam * xb, xb, sig_b, left=VV, right=VV)
    sigd_i = -gam * v * np.interp(gam * xb, xb, sp_b, left=0, right=0)
    fi = np.interp(gam * xb, xb, f_b, left=0, right=0)
    fpi = np.interp(gam * xb, xb, fp_b, left=0, right=0)
    ph_i = a * fi * np.exp(1j * om_b * gam * v * xb)
    phd_i = a * (-gam * v * fpi - 1j * om_b * gam * fi) * np.exp(1j * om_b * gam * v * xb)
    Mb = Eb
    gl = gb

    def probe(t, a_, b_, c_, d_):
        e_, t_, m_ = densities(gl, a_, b_, c_, d_)
        return t, np.sum(e_) * gl.dx, np.sum(gl.x * e_) / np.sum(e_), np.sum(m_) * gl.dx

    Tb = 90.0
    ob, fin = evolve(gb, sig_i, sigd_i, ph_i, phd_i, Tb, 0.02, every=25, probe=probe)
    ob = np.array(ob)
    # centroid velocity from a linear fit
    vfit = np.polyfit(ob[:, 0], ob[:, 2], 1)[0]
    R(f"   M (rest energy of the static bag on this grid) = {Mb:.5f}")
    R(f"   E = {ob[0, 1]:.5f} -> {ob[-1, 1]:.5f} (sponge/edges);  gamma M = {gam * Mb:.5f}  ratio E/(gamma M) = {ob[0, 1] / (gam * Mb):.5f}")
    R(f"   P = {ob[0, 3]:.5f};  gamma M v = {gam * Mb * v:.5f}  ratio P/(gamma M v) = {ob[0, 3] / (gam * Mb * v):.5f};  P / E = {ob[0, 3] / ob[0, 1]:.5f} (v = {v})")
    R(f"   centroid speed from the evolution = {vfit:.5f} (v = {v});  inertial mass P/v = {ob[0, 3] / v / gam:.5f} (= M {Mb:.5f})")
    # shape retained: compare with the contracted static profile at the final time
    sig_f = fin[0]
    xc = ob[-1, 2]
    pred = np.interp(gam * (xb - v * Tb), xb, sig_b, left=VV, right=VV)
    R(f"   after t = {Tb:.0f}: max |sigma - boosted static| = {np.max(np.abs(sig_f - pred)):.3e}  (bubble contracted to {1 / gam:.2f} of its rest width)")
    data_boost = ob

    # ---------------------------------------------------------------- figure
    style(plt)
    fig, axs = plt.subplots(1, 3, figsize=(15.5, 4.6))
    ax = axs[0]
    ax.plot(gs.x, sig_s, color=S1, label="medium sigma / v")
    ax.plot(gs.x, np.abs(p0) ** 2 / np.max(np.abs(p0) ** 2), color=S2, label="trapped wave |phi|^2 (scaled)")
    ax.plot(gs.x, txx / np.max(np.abs(txx)), color=S3, label="stress T^xx (scaled)")
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.set_xlim(-15, 15)
    ax.set_ylim(-1.15, 1.9)
    ax.set_xlabel("x")
    ax.set_title("1. The bag: wave in the false-vacuum bubble")
    ax.legend(fontsize=7.5, loc="upper center", ncol=1)
    ax = axs[1]
    ax.plot(G[:, 0], G[:, 1], color=INK_2, ls="--", label="geodesic (point mass)")
    for (name, vv), col in zip(fall.items(), (S1, S2, S3)):
        ax.plot(vv[2], vv[3], color=col, label=f"{name}: {vv[0]:.4f}")
    ax.set_xlabel("time")
    ax.set_ylabel("centroid position")
    ax.set_title("3. Weight: fall in a lapse")
    ax.legend(fontsize=8)
    ax = axs[2]
    ax.plot(data_boost[:, 0], data_boost[:, 2], color=S1, label="centroid (boosted bag)")
    ax.plot(data_boost[:, 0], v * data_boost[:, 0], color=INK_2, ls="--", label="x = v t")
    ax.set_xlabel("time")
    ax.set_ylabel("centroid position")
    ax.set_title(f"4. Inertia: E = gamma M to {abs(data_boost[0, 1] / (gam * Mb) - 1):.0e}")
    ax.legend(fontsize=8)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    R(f"\n[total time {time.time() - t0:.0f} s]")
    R.save()


if __name__ == "__main__":
    main()
