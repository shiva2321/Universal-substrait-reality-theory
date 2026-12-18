"""
r210 / E204 -- Gravitational-wave memory as a test of the medium picture.

E120 found that the medium's texture keeps a permanent displacement (memory) after a wave passes.
What could erase it, what would that mean, and can memory separate candidate A (rest-frame substrate)
from candidate B (random in spacetime)?

A. Exact step response of a field with a restoring term (mass mu), 3D Klein-Gordon retarded Green function:
       R(tau) = h_massive / h_massless = 1 - r mu  Int_0^W J1(mu w)/sqrt(r^2 + w^2) dw,   W = sqrt(t^2 - r^2),
   compared with the large-distance form J0(mu sqrt(2 r tau)) (tau = t - r) and with the late-time Yukawa value exp(-mu r).
B. Friction vs restoring force: spherical step response of the 1D radial equation
       u_tt + Gamma u_t + mu^2 u - u_rr = 0   (u = r h), source u(0,t) = Theta(t).
   Does friction erase the memory? Does a mass term?
C. Reach: for each detector band, the largest mu (graviton-like mass, i.e. restoring term / shear stiffness) for which a
   memory step could still be seen, versus the present bound m_g < 1.27e-23 eV (GWTC-3).
D. Grain corrections: ordering of the dispersion correction (k a)^2 for the two candidate substrates at memory frequencies.

Inputs typed in: source distances and detector frequencies (rough, listed), m_g bound (LVK GWTC-3, via E150).
Run:  python3 research/r210_gw_memory_as_a_test.py        (about 1 min)
"""
import os
import sys

import numpy as np
from scipy import special

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, c, eV, hbar, lP, save_fig, style  # noqa: E402

NAME = "r210_gw_memory_as_a_test"
MPC = 3.0856775814913673e22
YR = 3.15576e7


def R_exact(mu, r, tau, n=400001):
    """h_massive/h_massless at distance r (light-seconds), time tau after the front. mu in 1/s."""
    W = np.sqrt((r + tau) ** 2 - r ** 2)
    w = np.linspace(0.0, W, n)
    f = special.j1(mu * w) / np.sqrt(r ** 2 + w ** 2)
    return 1.0 - r * mu * np.trapezoid(f, w)


def telegraph(Gamma, mu, r0=100.0, Rmax=2500.0, T=1700.0, dx=0.25):
    """Step source in u = r h: u(0,t)=1. Returns t, h(r0,t) = u(r0,t)/r0 relative to massless front value 1/r0."""
    nx = int(Rmax / dx)
    dt = 0.5 * dx
    u = np.zeros(nx + 1)
    um = np.zeros(nx + 1)
    nt = int(T / dt)
    ir = int(r0 / dx)
    ts, hs = [], []
    for it in range(nt):
        t = it * dt
        un = np.zeros_like(u)
        lap = (u[2:] - 2 * u[1:-1] + u[:-2]) / dx ** 2
        # u_tt + Gamma u_t + mu^2 u = lap
        un[1:-1] = (2 * u[1:-1] - um[1:-1] * (1 - 0.5 * Gamma * dt) + dt ** 2 * (lap - mu ** 2 * u[1:-1])) / (1 + 0.5 * Gamma * dt)
        un[0] = 1.0
        un[-1] = 0.0
        um, u = u, un
        if it % 20 == 0:
            ts.append(t + dt)
            hs.append(u[ir])
    return np.array(ts), np.array(hs)


def main():
    import matplotlib.pyplot as plt
    style(plt)
    rep = Report(NAME)
    rep.section("r210 / E204  Gravitational-wave memory as a test of the medium picture")

    # ------------------------------------------------------------------ A
    rep("A. step response with a restoring term mu: exact retarded Green function vs approximations")
    rep("   units: c = 1, r in light-time. Check: R(tau) exact vs J0(mu sqrt(2 r tau)), and R(inf) vs exp(-mu r).")
    rep("     mu*r      mu*tau        R exact     J0(mu sqrt(2 r tau))   difference")
    checks = []
    for mur in (20.0, 200.0):
        r = 1.0
        mu = mur / r
        for mut in (0.05, 0.2, 0.5, 1.0):
            tau = mut / mu
            Re = R_exact(mu, r, tau)
            Ja = special.j0(mu * np.sqrt(2 * r * tau))
            rep("   %7.1f   %7.2f     %+9.5f      %+9.5f             %+.1e" % (mur, mut, Re, Ja, Re - Ja))
            checks.append((mur, mut, Re, Ja))
    # late-time Yukawa
    mur = 3.0
    r = 1.0
    mu = mur / r
    Rl = R_exact(mu, r, 4000.0 / mu, n=2_000_001)
    rep("   late-time check, mu r = 3: R(t -> 4000/mu) = %+.4f  (oscillating tail around Yukawa exp(-mu r) = %.4f)" % (Rl, np.exp(-mur)))
    rep("   => the memory step does not disappear at the front: it decays over tau_c = 1/(2 r mu^2) and then rings down")
    rep("      towards the Yukawa value exp(-mu r) ~ 0 for mu r >> 1. (Prior art: arXiv:1805.02240, 'Graviton mass and memory',")
    rep("      finds the Yukawa factor and a finite shift of the tensor structure for Fierz-Pauli; this is the time profile.)")

    # ------------------------------------------------------------------ B
    rep("")
    rep("B. friction vs a restoring force (radial step response at r0 = 100, c = 1; h in units of the massless step value)")
    rep("   equation u_tt + Gamma u_t + mu^2 u = u_rr, u = r h, source u(0,t) = 1; box 2500 wide, run to t = 1700 (no boundary echo yet)")
    rep("     case                    h at t-r0=20   +100     +300     +1500    expected late value")
    cases = [("massless", 0.0, 0.0, "1  (static 1/r)"),
             ("friction Gamma = 0.02", 0.02, 0.0, "1, reached only as erfc(r0/2 sqrt(t/Gamma^-1)): slow"),
             ("mass mu = 0.02", 0.0, 0.02, "exp(-mu r0) = %.2f (Yukawa), rings around it" % np.exp(-0.02 * 100))]
    curves = {}
    for name, G, mu, exp in cases:
        t, h = telegraph(G, mu)
        curves[name] = (t, h)
        def at(tt):
            return h[np.argmin(abs(t - tt))]
        rep("     %-24s %8.3f   %8.3f  %8.3f  %8.3f    %s" % (name, at(120), at(200), at(400), at(1600), exp))
    # analytic late-time check for friction (diffusive regime D = 1/Gamma): u = erfc(r / (2 sqrt(D t)))
    tt = np.array([400.0, 1600.0])
    ana = special.erfc(100.0 / (2 * np.sqrt(tt / 0.02)))
    rep("   check: friction run vs diffusion law erfc(r0 / 2 sqrt(t/Gamma)):  t=400: %.3f   t=1600: %.3f  (numbers above: %.3f, %.3f)" % (
        ana[0], ana[1], curves["friction Gamma = 0.02"][1][np.argmin(abs(curves["friction Gamma = 0.02"][0] - 400))],
        curves["friction Gamma = 0.02"][1][np.argmin(abs(curves["friction Gamma = 0.02"][0] - 1600))]))
    rep("   => friction does not remove the final displacement, but it dims the sharp step by exp(-Gamma r / 2c) and the displacement then")
    rep("      arrives only as a slow diffusive tail (time ~ Gamma r^2 / c^2), so over a real observation window a strong friction looks like")
    rep("      'no memory'. A restoring (mass-like) term removes it for good (Yukawa). Friction large enough to matter would also dim the")
    rep("      waves themselves by exp(-Gamma r / 2c); standard-siren distances (GW170817) agree with the light distance to tens of percent,")
    rep("      so Gamma r / 2c <~ 0.2 for sources at 40-400 Mpc [rough, from my reading of the siren result, not recomputed here].")
    rep("      'A substrate that forgets' therefore needs a graviton mass / shear stiffness; E150 bounds it (shear modulus < 1e10 Pa).")

    # ------------------------------------------------------------------ C
    rep("")
    rep("C. reach: largest mass for which a memory step survives a time 1/omega at the source distance, mu_max = sqrt(omega/(2 r))")
    rep("   (criterion tau_c = 1/(2 r mu^2) >= 1/omega; scalar toy, c = 1, cosmological redshift ignored: order of magnitude)")
    mg_bound = 1.27e-23                      # eV, LVK GWTC-3 (E150)
    G_bound = 1.0e10                         # Pa, E150
    rep("   band / source                     omega (1/s)   r (light-s)     m_g reach (eV)   reach / LVK bound   shear modulus < (Pa)")
    bands = [
        ("LIGO 10 Hz, GW150914-like 410 Mpc", 2 * np.pi * 10.0, 410 * MPC / c),
        ("Einstein Telescope 3 Hz, 1 Gpc", 2 * np.pi * 3.0, 1000 * MPC / c),
        ("DECIGO 0.1 Hz, supernova 10 kpc", 2 * np.pi * 0.1, 0.010 * MPC / c),
        ("LISA 1 mHz, SMBH merger 3 Gpc", 2 * np.pi * 1e-3, 3000 * MPC / c),
        ("pulsar timing 1/(10 yr), 100 Mpc", 2 * np.pi / (10 * YR), 100 * MPC / c),
    ]
    reach = []
    for name, om, r in bands:
        mu = np.sqrt(om / (2 * r))
        mg = mu * hbar / eV
        reach.append((name, mg))
        rep("   %-34s %9.2e   %9.2e     %9.2e        %9.2e          %9.2e" % (name, om, r, mg, mg / mg_bound, G_bound * (mg / mg_bound) ** 2))
    rep("   (shear modulus scales as m_g^2, anchored at E150's 1.0e10 Pa for 1.27e-23 eV: a rescaling, not a new derivation.)")
    rep("   => a memory step seen in the LIGO band or from a supernova at 10 kpc would only say m_g < ~2e-23 or 4e-22 eV: no better than the")
    rep("      wave-dispersion bound already in hand. Einstein Telescope would improve it by ~2, LISA by ~200, pulsar timing by ~2e4 (to")
    rep("      m_g ~ 6e-28 eV, texture shear stiffness ~ 30 Pa) -- but only if a memory step is actually detected there. Far-infrared rigidity test.")
    rep("   Status of memory searches (from the literature as fetched on 2026-12-14): NANOGrav 15 yr (arXiv:2502.18599): no")
    rep("   detection, max Bayes factor 3.1, limits not below h ~ 1e-14 in the best sky regions. LVK stacking (arXiv:2607.04909,")
    rep("   GWTC-4.0, 84 BBH): log10 B = 1.38 +- 0.79 for the (2,0) mode, memory-only SNR 0.9 (1.4 with six GWTC-5.0 events);")
    rep("   ~166 (+82/-55) events needed for decisive evidence. So memory is not yet measured (E120's ~45-event estimate was optimistic).")

    # ------------------------------------------------------------------ D
    rep("")
    rep("D. can memory separate candidate A (rest frame) from candidate B (random in spacetime)?")
    f_mem = 10.0                                       # Hz
    k = 2 * np.pi * f_mem / c
    for name, a in (("A: grain a = 3.15 lP (Jacobson spacing)", 3.15 * lP()), ("B: nonlocality length 4e-15 m (E82 toy)", 4e-15)):
        rep("   %-44s (k a)^2 at 10 Hz = %.1e" % (name, (k * a) ** 2))
    rep("   Both are below 1e-42 at memory frequencies. Memory probes wavelengths of 10^4-10^26 m; the A/B")
    rep("   differences live at the Planck/collider scale. => memory CANNOT distinguish A from B; it tests whether the long-wavelength")
    rep("   texture is exactly GR (no restoring term), and it adds nothing to the UHE-photon and dark-energy tests.")
    rep.save()

    # ----------------------------------------------------------------- figure
    fig, ax = plt.subplots(1, 3, figsize=(14.5, 4.3))
    a = ax[0]
    mur = 200.0
    mu = mur
    r = 1.0
    taus = np.linspace(0.0002, 1.5 / mu, 120)
    Re = np.array([R_exact(mu, r, tt) for tt in taus])
    a.plot(taus * mu, Re, color=S1, label="exact (Klein-Gordon)")
    a.plot(taus * mu, special.j0(mu * np.sqrt(2 * r * taus)), color=S2, ls="--", label="J$_0$($\\mu\\sqrt{2r\\tau}$)")
    a.axhline(0, color=MUTED, lw=0.8)
    a.set_xlabel("$\\mu\\tau$ (time since the front arrived, in units of 1/mass)"); a.set_ylabel("memory step / massless step")
    a.set_title("A restoring term erases the step ($\\mu r$ = 200)")
    a.legend(fontsize=8)
    a = ax[1]
    for (name, (t, h)), col in zip(curves.items(), (MUTED, S2, S1)):
        a.plot(t - 100, h, color=col, label=name)
    a.set_xlim(0, 1500); a.set_ylim(-0.15, 1.2)
    a.axhline(1.0, color=MUTED, lw=0.6, ls=':')
    a.set_xlabel("time since the front reached r = 100"); a.set_ylabel("displacement / massless step")
    a.set_title("Friction delays the step; a mass removes it")
    a.legend(fontsize=8, loc="center right")
    a = ax[2]
    short = ["LIGO\n10 Hz", "ET\n3 Hz", "DECIGO\nSN 10 kpc", "LISA\n1 mHz", "pulsar\ntiming"]
    gain = [mg_bound / x[1] for x in reach]            # >1: memory could test smaller masses than the present bound
    vals = [np.log10(g) for g in gain]
    a.bar(range(len(vals)), vals, color=S1, width=0.6)
    a.axhline(0, color=MUTED, lw=1.2, ls="--")
    for i, (v, g) in enumerate(zip(vals, gain)):
        a.text(i, v + (0.15 if v >= 0 else -0.15), "x%.2g" % g if g >= 1 else "x%.2g" % g, ha="center", va="bottom" if v >= 0 else "top", fontsize=8)
    a.set_xticks(range(len(vals))); a.set_xticklabels(short, fontsize=8)
    a.set_ylim(-2.2, 5.2)
    a.set_ylabel("orders of magnitude gained over the\npresent mass bound (0 = no gain)")
    a.set_title("Only low-frequency memory could add anything")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
