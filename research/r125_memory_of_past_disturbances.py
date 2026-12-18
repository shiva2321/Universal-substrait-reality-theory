"""
r125 - Does space keep a memory of past disturbances?  Gravitational-wave memory in the substrate picture  (note: research/E120_memory_of_past_disturbances.md)

Question (Shivam, 2026-12-13): "Nothing is static.  Before the Sun there was a star that went supernova; its effect on the substrate,
and the effect of the galaxy's black hole, set the space around the solar system moving; then the Sun added its own effect."  r58 (E53)
showed that the FIELD of a spherical explosion keeps no memory (Birkhoff) and that a pull from a source's past position is ruled out.
This script tests the one place where GR does keep a permanent record of a passing disturbance: the gravitational-wave MEMORY effect
(Zel'dovich & Polnarev 1974, Braginsky & Thorne 1987, Christodoulou 1991, Thorne 1992).  In the medium picture of THEORY_CURRENT.md the
'texture' (strain gamma_ij) of the substrate carries gravitational waves; memory = the texture does not return to its old state.

  M1  Free test masses in the substrate while a strain wave passes: what is left afterwards, a displacement or a velocity?
  M2  Supernova: memory from anisotropic neutrino emission (Epstein 1978) and asymmetric ejecta, at 10 kpc, against detectors.
  M3  Mergers: nonlinear (Christodoulou) memory of GW150914, GW170817, GW190521 and a supermassive pair, against aLIGO and pulsar timing.
  M4  Fluid analogue: the Stokes drift left behind by a passing water-wave packet (computed by tracking fluid particles).
  M5  The accumulated imprint of the Galaxy's whole history of supernovae, and of all black-hole mergers in the observable universe.

SI units unless stated.  Inputs typed by hand are marked [typed]; formulas used without derivation here are cited.
"""
import math
import os
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import G0, INK_2, MUTED, S1, S2, S3, Report, c, save_fig, style  # noqa: E402

NAME = "r125_memory_of_past_disturbances"
C0 = float(c)
M_SUN = 1.98892e30
PC = 3.0857e16
KPC, MPC = 1e3 * PC, 1e6 * PC
YR = 3.15576e7
AU = 1.495978707e11
GM_SUN_M = G0 * M_SUN / C0 ** 2          # 1477 m
G_C4 = G0 / C0 ** 4                       # 8.26e-45 s^2 kg^-1 m^-1


# ----------------------------------------------------------------------------------------------------------------------
def m1_test_masses(p):
    p.section("M1. A ring of free particles while a strain wave passes: displacement or velocity left behind?")
    p("Geodesic deviation in TT gauge (valid to first order in h): d^2 xi^i/dt^2 = (1/2) d^2 h_ij/dt^2 xi^j.  Peak strain h0 = 1e-6 (the")
    p("response is linear; displacements are reported in units of h0 x ring radius):  (a) an oscillating burst with no memory;  (b) the")
    p("same burst plus a memory step that rises to Delta h = 0.3 h0 over the burst.  Integrated numerically for 16 particles on a ring.")
    tau, f0 = 1.0, 3.0
    def h_osc(t):
        return math.exp(-(t / tau) ** 2) * math.cos(2 * math.pi * f0 * t)
    def h_mem(t, D=0.3):
        return D * 0.5 * (1 + math.tanh(t / (0.5 * tau)))
    out = {}
    H0 = 1e-6
    for label, hfun in (("burst, no memory", lambda t: H0 * h_osc(t)), ("burst + memory", lambda t: H0 * h_osc(t) + H0 * h_mem(t))):
        dt = 1e-3
        ts = np.arange(-5, 5, dt)
        hs = np.array([hfun(t) for t in ts])
        hdd = np.gradient(np.gradient(hs, dt), dt)
        phis = np.linspace(0, 2 * math.pi, 16, endpoint=False)
        X0, Y0 = np.cos(phis), np.sin(phis)
        X, Y, VX, VY = X0.copy(), Y0.copy(), 0 * X0, 0 * Y0
        for k in range(len(ts)):                         # plus polarisation: h_xx = -h_yy = h
            VX += 0.5 * hdd[k] * X * dt
            VY += -0.5 * hdd[k] * Y * dt
            X += VX * dt
            Y += VY * dt
        p(f"    {label:18s}: final displacement of the particle on the x-axis = {(X[0] - X0[0]) / H0:+.5f} h0 (theory h_final/2 = {hs[-1] / 2 / H0:+.5f} h0);"
          f"  max final speed {np.max(np.hypot(VX, VY)) / H0:.1e} h0")
        out[label] = (ts, hs, X, Y, X0, Y0)
    p("    Result: after the wave has passed the particles are at rest again, but displaced by Delta h / 2 times their separation.")
    p("    The record of the disturbance is a permanent change of DISTANCES (the substrate's texture), not a lasting flow or force.")
    p("    (A 'velocity memory' exists only for special plane-wave set-ups; for waves from bounded sources it vanishes at this order.)")
    return out


# ----------------------------------------------------------------------------------------------------------------------
def m2_supernova(p):
    p.section("M2. A core-collapse supernova at 10 kpc: neutrino memory and ejecta memory")
    p("Neutrino memory (Epstein 1978; Mueller & Janka 1997):  h(t) = (2G / c^4 R) Int_{-inf}^{t} L_nu(t') alpha(t') dt'.")
    p("alpha = anisotropy parameter of the neutrino emission (0 for a spherical burst).  Simulations give |alpha| ~ 1e-3 to 1e-2 [typed range,")
    p("e.g. Mueller et al. 2012, Vartanyan & Burrows 2020].  L_nu(t): E_nu = 3e46 J [typed] radiated with an accretion phase (0.3 s) plus a")
    p("cooling tail (tau = 3 s) [typed shape].")
    R = 10 * KPC
    E_nu = 3e46
    t = np.linspace(-0.5, 15, 4000)
    acc = np.where(t > 0, np.exp(-t / 0.3), 0) / 0.3
    cool = np.where(t > 0, np.exp(-t / 3.0), 0) / 3.0
    L = E_nu * (0.4 * acc + 0.6 * cool)
    cumE = np.concatenate([[0], np.cumsum(0.5 * (L[1:] + L[:-1]) * np.diff(t))])
    res = {}
    for alpha in (1e-3, 1e-2):
        h = 2 * G_C4 / R * alpha * cumE
        res[alpha] = h
        t90 = t[np.searchsorted(h, 0.9 * h[-1])]
        p(f"    alpha = {alpha:.0e}:  final memory Delta h = {h[-1]:.2e}, 90% reached after {t90:.1f} s  (frequency ~ {1 / (2 * math.pi * t90):.2f} Hz)")
    # ejecta (matter) memory, linear memory of unbound masses: Delta h ~ (4G/c^4 R) Delta(sum m v^i v^j)^TT ~ (4G/c^4R) 2 E_kin beta_asym
    E_kin, beta = 1e44, 0.1
    h_ej = 4 * G_C4 / R * 2 * E_kin * beta
    p(f"    ejecta: E_kin = 1e44 J, quadrupolar asymmetry 0.1 [typed] -> Delta h ~ {h_ej:.1e} (rise over ~0.1-1 s)")
    p("    Detectors: the step rises over 0.3-3 s, i.e. 0.05-0.5 Hz, below aLIGO's ~10 Hz seismic wall.  It is in the band of planned")
    p("    deci-Hz detectors (DECIGO, ~1e-23 at 0.1-1 Hz [typed, Kawamura 2021]); a Galactic supernova's memory would be detectable there")
    p("    (Mukhopadhyay, Cardona & Lunardini 2021 reach the same conclusion).  Not yet measured.")
    return t, res, h_ej


# ----------------------------------------------------------------------------------------------------------------------
def aligo_psd(f):
    """aLIGO zero-detuned high-power design noise, analytic fit (Ajith 2011, PRD 84, 084037, eq. 4.7) [typed fit]."""
    x = f / 245.4
    return 1e-48 * (0.0152 * x ** -4 + 0.2935 * x ** (9 / 4) + 2.7951 * x ** (3 / 2) - 6.5080 * x ** (3 / 4) + 17.7622)


def m3_mergers(p):
    p.section("M3. Mergers: nonlinear (Christodoulou) memory, sourced by the energy the waves carry away")
    p("Leading order (Favata 2009, ApJL 696 L159): h_mem = (2 eta M x / R) sin^2(i)(17 + cos^2 i)/96, x = (G M omega/c^3)^(2/3).  The")
    p("binding energy radiated up to x is E_rad = eta M c^2 x / 2, so h_mem = (4 G E_rad / c^4 R) sin^2(i)(17 + cos^2 i)/96.")
    p("We insert the TOTAL radiated energy (including merger and ringdown) [approximation: assumes the (2,2) emission pattern throughout;")
    p("good to a factor ~2 against numerical relativity].  i = inclination.")
    events = [  # name, E_rad (M_sun c^2), luminosity distance (Mpc), inclination (rad), detector-frame total mass (M_sun)  [typed, GWTC]
        ("GW150914", 3.1, 440.0, 2.69, 70.6),
        ("GW170817 (inspiral in band)", 0.04, 40.0, 2.6, 2.74),
        ("GW190521", 7.6, 5300.0, 1.4, 270.0),
        ("GW150914-like, edge-on", 3.1, 440.0, math.pi / 2, 70.6),
    ]
    rows = []
    for name, Erad, Dmpc, inc, Mdet in events:
        ang = math.sin(inc) ** 2 * (17 + math.cos(inc) ** 2) / 96
        h = 4 * Erad * GM_SUN_M / (Dmpc * MPC) * ang
        # SNR of a step of height h with rise time ~ tau = 10 G M / c^3: h~(f) = h / (2 pi i f) / (1 + (2 pi f tau)^2)^(1/2)
        snrs = []
        for k in (5.0, 20.0):
            tau = k * G0 * Mdet * M_SUN / C0 ** 3
            f = np.logspace(1, 3.5, 4000)
            ht = h / (2 * math.pi * f) / np.sqrt(1 + (2 * math.pi * f * tau) ** 2)
            snrs.append(math.sqrt(4 * np.trapezoid(ht ** 2 / aligo_psd(f), f)))
        rows.append((name, h, snrs))
        p(f"    {name:30s}: Delta h_mem = {h:.1e};  aLIGO-design SNR of the memory step {min(snrs):.2f}-{max(snrs):.2f} (rise time 5-20 GM/c^3)")
    snr150914 = max(rows[0][2])
    p(f"    Stacking: SNR grows as sqrt(N); for 3 sigma with GW150914-like events need N ~ (3/{snr150914:.2f})^2 ~ {(3 / snr150914) ** 2:.0f}")
    p("    (Lasky et al. 2016 estimate ~ 35-90 events at aLIGO design; Huebner et al. 2020 and later LVK catalogues find no individual memory,")
    p("    consistent with these numbers.)  Third-generation detectors and LISA are expected to see memory in single events.")
    # supermassive pair for pulsar timing
    Mtot = 2e9
    Erad = 0.05 * Mtot
    D = 100 * MPC
    h_smbh = 4 * Erad * GM_SUN_M / D * (17 / 96) * 0.7
    p(f"    Supermassive pair 1e9 + 1e9 M_sun at 100 Mpc, E_rad = 5% [typed]: Delta h ~ {h_smbh:.1e}.  Pulsar-timing memory-burst searches")
    p("    (NANOGrav 15-yr, Agazie et al. 2023) set upper limits of order 1e-14 to 1e-13; no event found, consistent with such mergers being")
    p("    rare (expected << 1 within 100 Mpc in a decade).")
    return rows, h_smbh


# ----------------------------------------------------------------------------------------------------------------------
def m4_stokes(p):
    p.section("M4. Fluid analogue: the Stokes drift left behind by a passing deep-water wave packet")
    p("Linear deep-water packet: surface eta = a(x,t) cos(kx - omega t), omega^2 = g k, a(x,t) = a0 exp(-(x - c_g t)^2 / 2 sigma^2), c_g = omega/2k.")
    p("Particle velocities u = a omega e^{kz} cos(kx - omega t), w = a omega e^{kz} sin(kx - omega t).  Track particles; measure the net")
    p("displacement after the packet has gone.  Theory (second order): Delta x = omega k e^{2kz} Int a^2 dt = omega k e^{2kz} a0^2 sigma sqrt(pi)/c_g.")
    g, k = 9.81, 1.0
    om = math.sqrt(g * k)
    cg = om / (2 * k)
    sigma = 15.0
    x0 = 0.0
    out = []
    track = None
    for a0 in (0.02, 0.04, 0.08):
        for z in (0.0, -1.0):
            def rhs(t, y):
                x, zz = y
                a = a0 * math.exp(-((x - cg * t) ** 2) / (2 * sigma ** 2))
                th = k * x - om * t
                e = math.exp(k * zz)
                return [a * om * e * math.cos(th), a * om * e * math.sin(th)]
            t0, t1 = -6 * sigma / cg, 6 * sigma / cg
            sol = solve_ivp(rhs, (t0, t1), [x0, z], rtol=1e-10, atol=1e-12, max_step=0.05, dense_output=True)
            dx = sol.y[0, -1] - x0
            th = om * k * math.exp(2 * k * z) * a0 ** 2 * sigma * math.sqrt(math.pi) / cg
            vend = rhs(t1, sol.y[:, -1])
            out.append((a0, z, dx, th))
            p(f"    a0 = {a0:.2f} m, depth {abs(z):.0f} m:  net drift {dx:.4f} m  (theory {th:.4f} m; ratio {dx / th:.3f});  speed afterwards {math.hypot(*vend):.1e} m/s")
            if a0 == 0.08 and z == 0.0:
                tt = np.linspace(t0, t1, 6000)
                track = (tt, sol.sol(tt))
    p("    Same pattern as gravitational memory: (1) the displacement is SECOND order in the wave amplitude, i.e. set by the wave energy that")
    p("    passed (Christodoulou memory is sourced by the GW energy flux); (2) afterwards the particles are at rest: a lasting change of")
    p("    position, not of velocity.  [analogy, not identity: Stokes drift is a Lagrangian-mean effect in a real fluid, includes a return")
    p("    flow for bounded packets (McIntyre 1981), and needs no curvature; GW memory is a change of the vacuum (BMS supertranslation).]")
    return out, track


# ----------------------------------------------------------------------------------------------------------------------
def m5_history(p, rng):
    p.section("M5. The accumulated imprint: every supernova in the Galaxy's history, and every black-hole merger in the universe")
    p("Memory steps add with random signs and polarisations, so the accumulated strain is a random walk: h_acc = sqrt(sum h_i^2).")
    # Galactic SNe: rate 1.63 per century [typed, Rozwadowska 2021], 1e10 yr; exponential disk, scale 2.6 kpc, Sun at 8.2 kpc [typed]
    rate = 1.63 / 100
    T = 1e10
    N = rate * T
    n = 400000
    Rg = rng.gamma(2.0, 2.6, n)          # radial distribution of an exponential disk (surface density ~ e^{-R/Rd} -> pdf ~ R e^{-R/Rd})
    ph = rng.uniform(0, 2 * math.pi, n)
    zg = rng.laplace(0, 0.1, n)
    d = np.sqrt((Rg * np.cos(ph) - 8.2) ** 2 + (Rg * np.sin(ph)) ** 2 + zg ** 2)
    d = np.maximum(d, 0.05) * KPC
    alpha = 10 ** rng.uniform(-3, -2, n)
    h_i = 2 * G_C4 * 3e46 * alpha / d * rng.choice([-1, 1], n) * np.abs(np.cos(2 * rng.uniform(0, math.pi, n)))
    h2 = np.mean(h_i ** 2)
    h_acc_sn = math.sqrt(N * h2)
    p(f"    Galactic supernovae: N = {N:.1e} over 1e10 yr; rms single step at the Sun {math.sqrt(h2):.1e}; accumulated h ~ {h_acc_sn:.1e}")
    # BBH mergers: local rate 17-45 Gpc^-3 yr^-1 [typed, GWTC-3]; E_rad ~ 3 M_sun; sum to R_max = 4 Gpc (no cosmology) over 1e10 yr
    Rbbh = 30e-9 / MPC ** 3           # per m^3 per yr  (30 Gpc^-3 yr^-1 = 30e-9 Mpc^-3 yr^-1)
    Erad = 3 * GM_SUN_M
    ci = rng.uniform(-1, 1, 200000)
    A2 = np.mean(((1 - ci ** 2) * (17 + ci ** 2) / 96) ** 2)   # isotropic average of the angular factor squared
    Rmax = 4000 * MPC
    sum_h2 = Rbbh * T * 4 * math.pi * Rmax * (4 * Erad) ** 2 * A2   # sum over shells: rate T 4 pi R^2 dR (4E/R)^2 <A^2>
    h_acc_bbh = math.sqrt(sum_h2)
    p(f"    Black-hole mergers out to 4 Gpc over 1e10 yr (rate 30 Gpc^-3 yr^-1, 3 M_sun radiated each) [rough, no cosmology]: h ~ {h_acc_bbh:.1e}")
    p(f"      (dominated by the most distant events: sum h_i^2 grows linearly with R_max)")
    tot = math.hypot(h_acc_sn, h_acc_bbh)
    p(f"    Total permanent strain of 'our' patch of substrate from its recorded history: ~ {tot:.0e}")
    p(f"    Consequence for the solar system: the Earth-Sun distance is shifted by ~ h/2 x 1 AU = {tot / 2 * AU * 1e6:.2f} micrometres in total,")
    p(f"    against 1 AU = 1.5e11 m; a single Galactic supernova at 10 kpc shifts it by ~ {1.6e-20 / 2 * AU * 1e9:.1f} nm.")
    p("    The history IS written into the substrate, permanently.  But the record is a change of relative positions of ~1e-16, not a flow")
    p("    that drives motion today.  Present-day motion of the Sun and planets is set by present-day masses (constraint equations) and by")
    p("    initial conditions inherited from the gas (E53, S2b).")
    return h_acc_sn, h_acc_bbh, d, h_i


# ----------------------------------------------------------------------------------------------------------------------
def make_fig(m1, m2, m3, m4, m5):
    fig, ax = plt.subplots(2, 3, figsize=(16, 9.5))
    a = ax[0, 0]
    for lab, col in (("burst, no memory", S1), ("burst + memory", S2)):
        ts, hs, X, Y, X0, Y0 = m1[lab]
        a.plot(ts, hs / 1e-6, color=col, label=lab)
    a.set_xlabel("time (burst widths)")
    a.set_ylabel("strain h / h0")
    a.set_title("M1: strain at the detector")
    a.legend(fontsize=8)
    a = ax[1, 0]
    ts, hs, X, Y, X0, Y0 = m1["burst + memory"]
    sc = 1e6  # exaggerate final displacement for display (h0 = 1e-6 -> displacement shown at h0 = 1)
    a.plot(np.append(X0, X0[0]), np.append(Y0, Y0[0]), "o-", color=MUTED, ms=4, lw=1, label="before")
    Xf, Yf = X0 + sc * (X - X0), Y0 + sc * (Y - Y0)
    a.plot(np.append(Xf, Xf[0]), np.append(Yf, Yf[0]), "o-", color=S2, ms=4, lw=1.2, label="after (scaled to h0 = 1)")
    a.set_aspect("equal")
    a.set_title("M1: ring of free masses, permanently deformed")
    a.legend(fontsize=8, loc="center")

    a = ax[0, 1]
    t, res, h_ej = m2
    a.plot(t, res[1e-2], color=S2, label="neutrino memory, α = 1e-2")
    a.plot(t, res[1e-3], color=S1, label="neutrino memory, α = 1e-3")
    a.axhline(h_ej, color=MUTED, ls="--", lw=1)
    a.text(14.5, h_ej * 1.08, "ejecta (rough)", ha="right", fontsize=8, color=INK_2)
    a.set_yscale("log")
    a.set_ylim(1e-23, 1e-19)
    a.set_xlabel("time after core bounce (s)")
    a.set_ylabel("memory strain at 10 kpc")
    a.set_title("M2: a Galactic supernova's permanent strain")
    a.legend(fontsize=8, loc="lower right")

    a = ax[1, 1]
    rows, h_smbh = m3
    names = [r[0].replace(" (inspiral in band)", "\n(inspiral)").replace(", edge-on", "\nedge-on") for r in rows] + ["SMBH pair\n100 Mpc"]
    vals = [r[1] for r in rows] + [h_smbh]
    cols = [S1] * len(rows) + [S2]
    a.bar(range(len(vals)), vals, color=cols)
    a.set_yscale("log")
    a.set_xticks(range(len(vals)))
    a.set_xticklabels(names, fontsize=7.5)
    a.set_ylabel("memory Δh")
    a.set_title("M2-M3: size of the permanent strain")
    for i, v in enumerate(vals):
        a.text(i, v * 1.6, f"{v:.0e}", ha="center", fontsize=8)
    a.set_ylim(1e-24, 1e-12)

    a = ax[0, 2]
    out, track = m4
    tt, Y = track
    a.plot(Y[0], Y[1], color=S1, lw=0.8)
    a.plot([Y[0][0]], [Y[1][0]], "o", color=MUTED, ms=5)
    a.plot([Y[0][-1]], [Y[1][-1]], "o", color=S2, ms=5)
    a.set_xlabel("x (m)")
    a.set_ylabel("z (m)")
    a.set_title("M4: water particle under a passing packet\n(grey: start, orange: end)")
    a = ax[1, 2]
    for z, col in ((0.0, S1), (-1.0, S3)):
        aa = [o[0] for o in out if o[1] == z]
        dx = [o[2] for o in out if o[1] == z]
        th = [o[3] for o in out if o[1] == z]
        a.loglog(aa, dx, "o", color=col, label=f"simulated drift, depth {abs(z):.0f} m")
        a.loglog(aa, th, "-", color=col, lw=1, alpha=0.7)
    a.set_xlabel("wave amplitude a0 (m)")
    a.set_ylabel("permanent drift (m)")
    a.set_title("M4: drift ∝ amplitude² (∝ wave energy), like memory")
    a.legend(fontsize=8)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    plt.close(fig)


def main():
    t0 = time.time()
    p = Report(NAME)
    style(plt)
    rng = np.random.default_rng(125)
    m1 = m1_test_masses(p)
    m2 = m2_supernova(p)
    m3 = m3_mergers(p)
    m4 = m4_stokes(p)
    m5 = m5_history(p, rng)
    make_fig(m1, m2, m3, m4, m5)
    p.section("Summary")
    p("  Yes: a passing disturbance leaves a permanent imprint on the substrate (GR's memory effect, established theory).  It is a change of")
    p("  distances, second order in the wave and set by the energy that passed, like the Stokes drift of water.  Size: ~1e-21 to 1e-20 for a")
    p("  Galactic supernova, ~1e-22 for GW150914, ~3e-16 accumulated over cosmic history (rough).  Not yet measured; deci-Hz")
    p("  detectors (supernova), stacked LIGO events (~100), 3G detectors / LISA (single mergers) should see it.")
    p("  No: the imprint is not a flow that keeps driving motion; free bodies end at rest, only displaced (velocity memory = 0 here).")
    p(f"\n(run time {time.time() - t0:.0f} s)")
    p.save()


if __name__ == "__main__":
    main()
