"""
r166 - Moving rods and clocks made of substrate waves.   (E160, part B)

Question: if a "particle" is a knot of substrate waves (E61/E70), and it moves through the substrate at speed v,
does it shrink and does its internal clock slow by exactly Lorentz's factor gamma = 1/sqrt(1 - v^2/c^2)?
If yes, observers made of such particles cannot detect their motion through the medium with rods, clocks and light
(Lorentz-FitzGerald-Larmor; Bell 1976).  How large are the leftovers caused by the graininess of the substrate?

Model: phi^4 field on a 1D substrate of sites x_i (E59 geometry-consistent couplings):
      m_i phi_i'' = (phi_{i+1}-phi_i)/l_i - (phi_i-phi_{i-1})/l_{i-1} - m_i V'(phi_i),   V = (1 - phi^2)^2 / 2,
      m_i = cell length (x_{i+1}-x_{i-1})/2,  l_i = x_{i+1}-x_i.   Continuum: phi_tt - phi_xx + V'(phi) = 0, c = 1.
  * the "rod":   a kink phi = tanh(gamma (x - v t)), rest width 1, rest mass 4/3; its length is read from
                 W = sum_i m_i (1 - phi_i^2) = 2/gamma (continuum).
  * the "clock": the kink's internal shape mode, rest frequency sqrt(3) (continuum), seen as an oscillation of W(t).
  * light:       small waves of the same field; massless limit speed c = 1 at long wavelength.
Substrates (mean spacing a = 0.125, 0.0625, 0.03125 kink widths):
  uniform lattice;  jittered lattice (+-0.35 a uniform, 'evenly spread');  random gaps (Gamma(4) distributed).
Damping sponges at both ends absorb radiation.

Measured: kink speed v (fit of centre), contraction gamma_W = W(0)/W(v), clock ratio f(0)/f(v), slow-down dv/dt.
Outputs: results/r166_moving_rods_and_clocks.txt, figures/r166_moving_rods_and_clocks_overview.png.   ~5 min.
"""
import os
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r166_moving_rods_and_clocks"
R = Report(NAME)
VS = [0.0, 0.3, 0.5, 0.7, 0.85]
AS = [0.125, 0.0625, 0.03125]
SUBS = ["uniform", "jittered", "random"]
T_RUN = 200.0
EPS = 0.06


def sites(kind, a, Ltot, rng):
    n = int(Ltot / a)
    if kind == "uniform":
        x = np.arange(n) * a
    elif kind == "jittered":
        x = np.arange(n) * a + rng.uniform(-0.35, 0.35, n) * a
        x.sort()
    else:
        g = rng.gamma(4.0, a / 4.0, n)
        x = np.concatenate([[0], np.cumsum(g)])[:n]
    return x


def run(kind, a, v, seed=0):
    rng = np.random.default_rng(seed)
    X0 = 40.0
    Ltot = X0 + v * T_RUN + 40.0
    x = sites(kind, a, Ltot, rng)
    l = np.diff(x)
    m = np.empty_like(x)
    m[1:-1] = 0.5 * (x[2:] - x[:-2])
    m[0], m[-1] = l[0] / 2, l[-1] / 2
    k = 1 / l
    g = 1 / np.sqrt(1 - v * v)
    # exact Lorentz boost of the rest-frame linearised solution tanh(x') + EPS*eta(x')*cos(w_s t'),  eta = sech*tanh
    # (x' = g(x - X0 - v t), t' = g(t - v (x - X0))), evaluated at lab time t = 0
    ws = np.sqrt(3.0)
    xi = g * (x - X0)
    ph = ws * g * v * (x - X0)
    sech = 1 / np.cosh(xi)
    eta = sech * np.tanh(xi)
    deta = sech ** 3 - np.tanh(xi) ** 2 * sech
    phi = np.tanh(xi) + EPS * eta * np.cos(ph)
    pi = -g * v * sech ** 2 + EPS * (-g * v * deta * np.cos(ph) + ws * g * eta * np.sin(ph))
    sponge = np.zeros_like(x)
    sw = 25.0
    sponge += np.clip((sw - (x - x[0])) / sw, 0, 1) ** 2
    sponge += np.clip((sw - (x[-1] - x)) / sw, 0, 1) ** 2
    sponge *= 2.0
    wmax2 = np.max((np.r_[0, k] + np.r_[k, 0]) * 2 / m) + 8
    dt = 0.5 * 2 / np.sqrt(wmax2)

    def force(p):
        f = np.zeros_like(p)
        fl = k * np.diff(p)
        f[:-1] += fl
        f[1:] -= fl
        f = f / m + 2 * p * (1 - p * p)
        f[0] = f[-1] = 0.0
        return f

    nsteps = int(T_RUN / dt)
    every = max(1, int(0.05 / dt))
    ts, Xs, Ws = [], [], []
    acc = force(phi)
    for n in range(nsteps):
        pi += 0.5 * dt * acc
        pi *= (1 - dt * sponge)
        phi += dt * pi
        acc = force(phi)
        pi += 0.5 * dt * acc
        if n % every == 0:
            j = np.searchsorted(phi[(x > 20) & (x < x[-1] - 20)] > 0, True)
            core = np.where((x > 20) & (x < x[-1] - 20))[0]
            jj = core[0] + j
            p0, p1 = phi[jj - 1], phi[jj]
            Xc = x[jj - 1] + (x[jj] - x[jj - 1]) * (-p0) / (p1 - p0)
            win = np.abs(x - Xc) < 12
            ts.append(n * dt)
            Xs.append(Xc)
            Ws.append(np.sum(m[win] * (1 - phi[win] ** 2)))
    ts, Xs, Ws = map(np.array, (ts, Xs, Ws))
    sel = ts > 15
    t, X, W = ts[sel], Xs[sel], Ws[sel]
    pv = np.polyfit(t, X, 2)
    vfit = np.polyval(np.polyder(pv), t.mean())
    decel = 2 * pv[0]
    # internal clock: fit W(t) = B + C t + A cos(w t + ph)
    Wd = W - np.polyval(np.polyfit(t, W, 1), t)
    fr = np.fft.rfftfreq(len(t), t[1] - t[0]) * 2 * np.pi
    sp_ = np.abs(np.fft.rfft(Wd * np.hanning(len(t))))
    w0 = fr[np.argmax(sp_ * (fr > 0.3))]
    f = lambda tt, B, C, A, w, ph: B + C * tt + A * np.cos(w * tt + ph)
    popt, _ = curve_fit(f, t, W, p0=[W.mean(), 0, Wd.std() * 1.4, w0, 0], maxfev=20000)
    return dict(v=vfit, decel=decel, W=popt[0] + popt[1] * t.mean(), w=abs(popt[3]), amp=abs(popt[2]), t=ts, Wt=Ws)


def main():
    style(plt)
    R.section("r166  Moving rods and clocks made of substrate waves (phi^4 kink on 1D substrates)")
    R("continuum predictions: W(v) = W(0)/gamma,  clock frequency w(v) = w(0)/gamma,  w(0) = sqrt(3) = 1.7321,  W(0) = 2")
    res = {}
    t0 = time.time()
    for kind in SUBS:
        for a in AS:
            for v in VS:
                res[(kind, a, v)] = run(kind, a, v, seed=166)
    R(f"(45 runs, {time.time()-t0:.0f}s)")
    for kind in SUBS:
        R.section(f"substrate: {kind}")
        R("   a      v_set  v_meas    W        gamma_W/gamma-1   w        (w0/w)/gamma-1    dv/dt")
        for a in AS:
            r0 = res[(kind, a, 0.0)]
            for v in VS:
                r = res[(kind, a, v)]
                g = 1 / np.sqrt(1 - r["v"] ** 2)
                gw = r0["W"] / r["W"]
                gc = r0["w"] / r["w"]
                r["dg_rod"] = gw / g - 1
                r["dg_clk"] = gc / g - 1
                R(f"  {a:.3f}  {v:.2f}   {r['v']:.5f}  {r['W']:.5f}  {gw/g-1:+.2e}         {r['w']:.5f}  {gc/g-1:+.2e}        {r['decel']:+.1e}")
    # scaling of the leftovers with a at v = 0.7 and 0.85
    R.section("leftover (graininess) effects versus spacing a, uniform lattice and random substrates")
    for kind in SUBS:
        for v in (0.7, 0.85):
            rod = [abs(res[(kind, a, v)]["dg_rod"]) for a in AS]
            clk = [abs(res[(kind, a, v)]["dg_clk"]) for a in AS]
            sr = np.polyfit(np.log(AS), np.log(np.maximum(rod, 1e-12)), 1)[0]
            sc = np.polyfit(np.log(AS), np.log(np.maximum(clk, 1e-12)), 1)[0]
            R(f"  {kind:9s} v={v}: |rod| {['%.1e' % q for q in rod]} (slope {sr:.2f});  |clock| {['%.1e' % q for q in clk]} (slope {sc:.2f})")
    R("")
    R("Michelson-Morley bridge (analytic): if rods contract with gamma_m = (1 - v^2/c_m^2)^(-1/2) while light moves at c,")
    R("the arm-direction asymmetry of round-trip times is  dT/T = (v^2/c^2) * (c_m - c)/c  (to leading order).")
    R("Lab motion through the CMB frame v = 369.8 km/s -> v^2/c^2 = 1.52e-6.")

    # ---------------------------------------------------------------------- figure
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
    vv = np.linspace(0, 0.9, 100)
    ax[0].plot(vv, np.sqrt(1 - vv ** 2), color=MUTED, ls="--", lw=1, label="Lorentz 1/gamma")
    for kind, col in zip(SUBS, (S1, S3, S2)):
        a = 0.0625
        r0 = res[(kind, a, 0.0)]
        ax[0].plot([res[(kind, a, v)]["v"] for v in VS], [res[(kind, a, v)]["W"] / r0["W"] for v in VS], "o", color=col, label=f"rod length, {kind}")
        ax[0].plot([res[(kind, a, v)]["v"] for v in VS], [res[(kind, a, v)]["w"] / r0["w"] for v in VS], "x", color=col, ms=8)
    ax[0].set_xlabel("speed through the substrate v / c")
    ax[0].set_ylabel("moving / resting   (o rod length, x clock rate)")
    ax[0].set_title("Rods shrink and clocks slow by Lorentz's factor")
    ax[0].legend(fontsize=7)
    for kind, col in zip(SUBS, (S1, S3, S2)):
        ax[1].loglog(AS, [max(abs(res[(kind, a, 0.85)]["dg_rod"]), 1e-9) for a in AS], "o-", color=col, label=f"rod, {kind}")
        ax[1].loglog(AS, [max(abs(res[(kind, a, 0.85)]["dg_clk"]), 1e-9) for a in AS], "x--", color=col, ms=8)
    aa = np.array(AS)
    ax[1].loglog(aa, 0.003 * (aa / 0.125) ** 2, color=MUTED, ls=":", lw=1, label="slope 2 guide (x dashed = clocks)")
    ax[1].set_xlabel("substrate spacing a / particle size")
    ax[1].set_ylabel("|measured / Lorentz - 1| at v = 0.85 c")
    ax[1].set_title("Leftovers shrink with graininess")
    ax[1].legend(fontsize=7)
    r = res[("random", 0.03125, 0.7)]
    r0 = res[("random", 0.03125, 0.0)]
    ax[2].plot(r0["t"], r0["Wt"], color=S1, lw=1, label="at rest")
    ax[2].plot(r["t"], r["Wt"], color=S2, lw=1, label="moving at 0.7 c")
    ax[2].set_xlabel("time")
    ax[2].set_ylabel("kink length W(t)")
    ax[2].set_title("Internal clock: shorter and slower when moving")
    ax[2].set_xlim(15, 60)
    ax[2].legend(fontsize=8, loc="center right")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    R.save()
    return res


if __name__ == "__main__":
    main()
