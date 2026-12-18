"""
r218 - Shivam's refined idea: matter (trapped energy) bumps and resonates in the medium, sends small waves that move matter,
       nearby bodies resonate and that gives gravity, and over time the lasting effects make the medium restless.
(note: research/E211_matter_waves_and_resonance_gravity.md, follow-up to E210)

The CMB is accepted as the relic of the Big Bang (that is what E210 found).  Three claims about what happens AFTER are tested:

  W   Waves made by moving matter: how much power do real bodies radiate into the medium (gravitational waves, Peters 1964), and how fast
      could such waves make matter move?  (A wave of strain h moves free masses at most ~ h c.)
  B   Resonance as gravity.  The classical hydrodynamic model of 'bodies that pulsate in a fluid and attract' is the secondary Bjerknes force.
      Derived and checked numerically here: it gives a 1/d^2 attraction, so it CAN mimic Newton.  Then the costs are computed:
        B1  the sign depends on phase: oscillators on either side of the driving frequency repel;
        B2  the 1/d^2 law holds only closer than a wavelength;
        B3  the pulsation radiates power P = G m^2 w^2 / c_s: how much of an object's gravity can resonance supply before the object
            radiates away its rest mass in the age of the Universe?
  L   Lasting effects: how much does the whole history of structure leave behind in the medium (stored field energy, memory)?
  S   Settling (Shivam's pond picture): constant disturbances keep water restless and it takes a while to calm once they stop.  Does the
      medium behave like a pond?  Friction (viscosity) bound from gravitational waves, the settling time set by expansion, and a small
      wave simulation of a closed damped 'pond', a closed frictionless box, and an open frictionless 'ocean'.

SI units.  Inputs typed by hand are marked [typed].
"""
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import G0, INK_2, MUTED, S1, S2, S3, Report, c, hbar, save_fig, style  # noqa: E402

NAME = "r218_matter_waves_and_resonance_gravity"
C0 = float(c)
HB = float(hbar)
MSUN = 1.98892e30
YR = 3.15576e7
MPC = 3.0856776e22
T_U = 13.797e9 * YR            # age of the Universe (CAMB, Planck 2018 parameters)
H0 = 67.36e3 / MPC
EV = 1.602176634e-19


# ----------------------------------------------------------------------------------------------------------------------
def peters_circ(m1, m2, a):
    return 32 / 5 * G0 ** 4 * (m1 * m2) ** 2 * (m1 + m2) / (C0 ** 5 * a ** 5)


def peters_ecc(m1, m2, a, e):
    f = (1 + 73 / 24 * e ** 2 + 37 / 96 * e ** 4) / (1 - e ** 2) ** 3.5
    return peters_circ(m1, m2, a) * f


def w_waves(p):
    p.section("W. WAVES MADE BY MOVING MATTER: how much does matter radiate into the medium, and how fast could that move matter?")
    p("Gravitational waves are the medium's texture waves (E56, E60).  Power from two bodies in orbit (Peters 1964): P = (32/5) G^4 (m1 m2)^2 (m1+m2) / (c^5 a^5) x f(e).")
    sysl = []
    P = peters_circ(5.972e24, MSUN, 1.496e11)
    sysl.append(("Earth around the Sun", P))
    P = peters_circ(1.898e27, MSUN, 7.785e11)
    sysl.append(("Jupiter around the Sun", P))
    # Hulse-Taylor
    Pb = 27906.98
    mtot = (1.4398 + 1.3886) * MSUN
    a = (G0 * mtot * Pb ** 2 / (4 * math.pi ** 2)) ** (1 / 3)
    P_ht = peters_ecc(1.4398 * MSUN, 1.3886 * MSUN, a, 0.6171334)
    sysl.append(("Hulse-Taylor binary pulsar", P_ht))
    # merger peak: GW150914 ~ 3.6e49 W [typed, LVK 2016]
    sysl.append(("GW150914 merger (peak) [typed]", 3.6e49))
    for nm, P in sysl:
        p(f"   {nm:36s}  P = {P:10.3e} W")
    p(f"   (for scale: the Sun's light is 3.8e26 W.  Hulse-Taylor: P = {P_ht:.2e} W; the measured orbital decay matches GR to 0.2%, E53.)")
    p("   Ordinary bumping and orbiting matter radiates almost nothing into the medium; only compact mergers do (and only for seconds).")
    p("   Total from all events: Omega_gw ~ 1e-9 (LIGO band, expected) to 8e-9 (nanohertz, measured), E210.")
    p("")
    p("How fast can such waves make matter move?  Free masses in a wave of strain h change their separation by h L / 2.  For separations smaller than the wavelength the")
    p("relative speed is ~ pi h f L, for larger ones it cannot exceed ~ h c.  So v <~ h c.")
    f = np.logspace(-18.5, -8, 80)
    om_max = 5.6e-6 * 0.3 / 0.6736 ** 2                    # BBN / N_eff ceiling on all GWs present at BBN (E210) [typed]
    hc = np.sqrt(1.5 * om_max) * H0 / (math.pi * f)
    v_ceiling = hc * C0 / 1e3                               # km/s
    p("   Speed ceiling v <= h_c c from the BBN bound Omega_gw < 3.7e-6 (the most any gravitational waves present at BBN can carry), by frequency:")
    for fi in (1e-18, 1e-17, 1e-15, 1e-12, 1e-9):
        h = math.sqrt(1.5 * om_max) * H0 / (math.pi * fi)
        p(f"      f = {fi:7.0e} Hz:  h_c <= {h:.1e}  ->  v <= {h*C0/1e3:.2e} km/s")
    f370 = math.sqrt(1.5 * om_max) * H0 / (math.pi * 1.234e-3)
    p(f"   The ceiling only reaches the observed 370 km/s (h = 1.2e-3) at f <~ {f370:.1e} Hz, i.e. waves as long as the Universe's own age, where the CMB tensor limit r < 0.036")
    r, As = 0.036, 2.1e-9                                    # [typed] BICEP/Keck + Planck 2021, 95%
    h_cmb = math.sqrt(r * As)
    p(f"   CMB B-mode limit r < {r} [typed]: tensor amplitude sqrt(r A_s) = {h_cmb:.1e} -> v <= {h_cmb*C0/1e3:.1f} km/s at those scales [rough].")
    h_pta = 1.3e-14
    p(f"   Measured nanohertz background (rms h = {h_pta:.1e}, E210): v <= {h_pta*C0:.1e} m/s.")
    p("==> Waves from matter exist, are measured, and move matter by at most a few km/s even at the largest allowed amplitudes (nanohertz: 4e-6 m/s).  They cannot be the 370 km/s.")
    return f, v_ceiling, h_cmb * C0 / 1e3


# ----------------------------------------------------------------------------------------------------------------------
def b_resonance(p):
    p.section("B. RESONANCE AS GRAVITY: the classical model (secondary Bjerknes force), derived, checked, and costed")
    p("Model: a body that pulsates in volume, V(t) = V0 + a cos(w t + phi), in a fluid of density rho.  Close to it (distance d << wavelength) the fluid is effectively")
    p("incompressible; the pressure it makes is p = rho (d^2V/dt^2) / (4 pi d), so a second body of volume V2(t) feels F = - V2(t) grad p = + V2 rho V1'' / (4 pi d^2) (outward).")
    p("Time-averaged:   <F> = - rho a1 a2 w^2 cos(phi1 - phi2) / (8 pi d^2)      (negative = toward the other body).")
    # numeric check of the average
    rho, d, w = 1.0e3, 2.0, 5.0
    a1, a2, V0 = 0.03, 0.05, 1.0
    out = []
    for dphi in (0.0, math.pi / 2, math.pi):
        T = 2 * math.pi / w
        t = np.linspace(0, 50 * T, 2_000_001)
        V1pp = -a1 * w ** 2 * np.cos(w * t)
        V2 = V0 + a2 * np.cos(w * t + dphi)
        F = V2 * rho * V1pp / (4 * math.pi * d ** 2)
        num = F[:-1].mean()
        th = -rho * a1 * a2 * w ** 2 * math.cos(dphi) / (8 * math.pi * d ** 2)
        out.append((dphi, num, th))
        p(f"   check, phase difference {math.degrees(dphi):5.0f} deg:  numerical average {num:+.6e}   formula {th:+.6e}")
    p(f"   The instantaneous first-order push (the V0 term) oscillates with an amplitude V0/a2 = {V0/a2:.0f} times the steady attraction: the bodies are also shaken.")
    p("   So a pair of in-phase pulsating bodies attract with a 1/d^2 law, strength rho a1 a2 w^2 / 8 pi.  Setting a_i = kappa m_i (volume amplitude proportional to mass)")
    p("   gives exactly Newton:  G = rho kappa^2 w^2 / (8 pi).   This is the Bjerknes hydrodynamic analogue of gravity (1900s), and the reason 'resonance gravity' deserves a test.")

    p("")
    p("B1. The sign depends on phase.  Two oscillators with natural frequencies w1 < w2 driven at w (damped, zeta = 0.05): phase of each relative to the driver, then cos(dphi).")
    ws = np.logspace(-1, 1.2, 400)
    w1, w2, z = 1.0, 3.0, 0.05
    def phase(wn):
        return np.arctan2(2 * z * wn * ws, wn ** 2 - ws ** 2)
    cosd = np.cos(phase(w1) - phase(w2))
    for wv in (0.4, 1.7, 8.0):
        i = np.argmin(abs(ws - wv))
        p(f"   driven at w = {ws[i]:4.1f}  (natural: {w1}, {w2}):  cos(dphi) = {cosd[i]:+.2f}  ->  {'ATTRACT' if cosd[i] > 0 else 'REPEL'}")
    p("   Driven between their two natural frequencies, one is above resonance and the other below: they move in opposite phase and REPEL.")
    p("   For a population of matter with natural frequencies on both sides of the drive, a fraction q above and 1-q below, the average attraction is (2q-1)^2 of full strength:")
    for q in (0.0, 0.1, 0.25, 0.5):
        p(f"      q = {q:4.2f}:  net attraction {(2*q-1)**2:.2f} of full")
    p("   Real matter resonates from ~1e-15 rad/s (galaxy orbits) through 1e-2 (stars, planets), 1e13 (solids), 1e16 (atoms) to 1e21 (nuclei) [typed, order of magnitude].")
    p("   Universal attraction therefore needs the driving frequency below ALL of them (quasi-static) or above ALL of them.  A driver 'in the middle' makes gravity partly repulsive.")

    p("")
    p("B2. Range.  The 1/d^2 form holds only for d << lambda = 2 pi c_s / w.  Beyond that the force oscillates in sign with distance.  Gravity is 1/d^2 from 5e-5 m [typed, Lee+ 2020]")
    p("    to planetary distances (3e12 m) and, with dark matter in the fit, galaxies (1e21 m).  So w <~ 2 pi c / d_max:")
    for nm, dmax in (("planetary (30 AU)", 4.5e12), ("a galaxy (10 kpc)", 3.1e20), ("a cluster (3 Mpc)", 9.3e22)):
        p(f"      {nm:20s} d_max = {dmax:.1e} m  ->  w <= {2*math.pi*C0/dmax:.1e} rad/s")

    p("")
    p("B3. The cost.  The pulsation radiates sound (here: waves in the medium).  A monopole of volume amplitude a radiates P = rho a^2 w^4 / (8 pi c_s).")
    p("    With a = kappa m and G = rho kappa^2 w^2 / (8 pi) this is  P = G m^2 w^2 / c_s,   independent of rho and kappa.")
    p("    Fraction of the rest mass radiated per second:  Gamma = P / (m c^2) = G m w^2 / c^3  (for c_s = c; a slower medium is worse).")
    p("    If resonance supplies only a fraction f of an object's gravity, its loss is f Gamma.  Requiring f Gamma t_U < 1 gives f_max = 1/(Gamma t_U).")
    objs = [
        ("electron, at its Compton frequency", 9.1093837e-31, 9.1093837e-31 * C0 ** 2 / HB),
        ("proton, at its Compton frequency", 1.67262192e-27, 1.67262192e-27 * C0 ** 2 / HB),
        ("neutron star 1.4 Msun, 2 kHz mode [typed]", 1.4 * MSUN, 2 * math.pi * 2000.0),
        ("Sun, 5-minute p-modes [typed]", MSUN, 2 * math.pi / 300.0),
        ("Earth, 54-minute seismic mode [typed]", 5.972e24, 2 * math.pi / 3240.0),
        ("Milky Way, orbital (8 kpc, 220 km/s) [typed]", 1e12 * MSUN, 2.2e5 / 2.5e20),
    ]
    rows = []
    p("      object                                        m (kg)      w (rad/s)    Gamma (1/s)   1/Gamma         Gamma*t_U     max fraction of its gravity")
    for nm, m, wv in objs:
        Gam = G0 * m * wv ** 2 / C0 ** 3
        tl = 1 / Gam
        fmax = min(1.0, 1 / (Gam * T_U))
        rows.append((nm, m, wv, Gam, fmax))
        tls = f"{tl/YR:.1e} yr" if tl > YR else f"{tl:.1e} s"
        p(f"      {nm:44s} {m:9.2e}   {wv:9.2e}   {Gam:10.2e}   {tls:>11s}   {Gam*T_U:10.2e}   {fmax:10.2e}")
    m_max = (HB ** 2 / (G0 * C0 * T_U)) ** (1 / 3)
    p(f"    Compton-frequency pulsation (w = m c^2 / hbar) survives the age of the Universe only for m < (hbar^2 / G c t_U)^(1/3) = {m_max:.2e} kg = {m_max*C0**2/EV/1e6:.0f} MeV/c^2.")
    p("    The electron passes (0.511 MeV).  The proton and neutron (938 MeV) fail by a factor (938/62)^3 ~ 3500, and every heavier particle fails faster.")
    p("    Compton wavelength of the proton is 1.3e-15 m: the 1/d^2 form would hold only inside a femtometre.")
    p("==> Resonance can mimic Newton's law, but only (i) with the whole of matter on one side of the drive frequency, (ii) with w so low that the force stays 1/d^2 out to the")
    p("    distances where gravity is tested (w <~ 1e-3 rad/s at 30 AU), and (iii) with each object radiating away less than its rest mass in 13.8 Gyr, which fails for the Sun")
    p("    (it would lose its mass-energy in ~15 years at its p-mode frequency) and for neutron stars (milliseconds).  Real objects' own resonances can supply at most 1e-9 (Sun),")
    p("    ~4e-2 (Earth) of their gravity.  Resonance is not the source of gravity.  The static version (w -> 0) is the sink/source picture already tested in E55.  [model estimate]")
    return rows, ws, cosd


# ----------------------------------------------------------------------------------------------------------------------
def l_lasting(p):
    p.section("L. LASTING EFFECTS: what does the whole history of structure leave in the medium?")
    rho_c = 3 * H0 ** 2 / (8 * math.pi * G0)
    om_m = 0.3153
    u_cmb = 4.175e-14
    p("Static part: the gravitational field of all matter is the medium's 'bent' state.  Its energy density is of order rho_m v^2 (virial), with v ~ 370 km/s:")
    u_pot = om_m * rho_c * (3.7e5) ** 2
    p(f"   u ~ {u_pot:.1e} J/m^3 = {100*u_pot/u_cmb:.1f}% of the CMB energy, and {u_pot/(om_m*rho_c*C0**2):.1e} of the matter's rest-mass energy.")
    p("   This is the permanent dent of structure.  It is real, and it does not 'restlessly move'; it is set by the matter present now (constraint fields, E54).")
    p("Dynamic part: texture waves.  Measured (E210): strain 1.3e-14 over 2-100 nHz, Omega_gw = 8e-9.  Accumulated memory (E120): ~1e-16, 24 micrometres of Earth-Sun distance.")
    p("Pressure of matter on the medium is real and is already in the theory: the clock-rate equation is sourced by rho + 3p/c^2 (E54), and it sets the Buchdahl limit.  It is a static")
    p("effect, not a wave.")


# ----------------------------------------------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------------------------------------------
def pond_sim(case, T=6000.0, L=1000, seed=7):
    """1D waves u_tt = u_xx - gamma(x) u_t + random kicks.  case: 'closed_damped', 'closed_free', 'open'."""
    rng = np.random.default_rng(seed)
    dt, dx = 0.5, 1.0
    x = np.arange(L) * dx
    u = np.zeros(L)
    v = np.zeros(L)
    gam = np.zeros(L)
    if case == "closed_damped":
        gam[:] = 2e-3
    if case == "open":
        w = 150
        ramp = np.linspace(1, 0, w) ** 2
        gam[:w] = 0.05 * ramp
        gam[-w:] = 0.05 * ramp[::-1]
    nsteps = int(T / dt)
    E = np.zeros(nsteps)
    inj = np.zeros(nsteps)
    kick_p = 0.2                                      # probability per step of a kick
    prof_x = np.arange(-15, 16)
    prof = np.exp(-(prof_x / 5.0) ** 2)
    for n in range(nsteps):
        if rng.random() < kick_p:
            x0 = rng.integers(250, L - 250)           # kicks in the middle 50%
            amp = rng.normal()
            sl = slice(x0 - 15, x0 + 16)
            v[sl] += amp * prof
            inj[n] = 0.5 * amp ** 2 * np.sum(prof ** 2) * dx
        uxx = (np.roll(u, -1) - 2 * u + np.roll(u, 1)) / dx ** 2
        if case == "open":
            uxx[0] = uxx[-1] = 0.0
        v += dt * (uxx - gam * v)
        u += dt * v
        ux = (np.roll(u, -1) - u) / dx
        E[n] = np.sum(0.5 * v ** 2 + 0.5 * ux ** 2) * dx
    t = np.arange(nsteps) * dt
    return t, E, np.cumsum(inj)


def s_settling(p):
    p.section("S. SETTLING: is the medium like a pond?  (constant disturbances keep it restless; after they stop it takes a while to calm)")
    p("In a pond the calming comes from (a) friction (viscosity) and (b) walls that hold the energy in until friction removes it.  Three questions for the medium.")
    p("")
    p("S1. How much friction can the medium have?  Shear viscosity eta damps gravitational waves at the rate Gamma = 16 pi G eta / c^2 (Hawking 1966), whatever their wavelength.")
    p("      material           eta (Pa s) [typed]      damping time 1/Gamma         x age of the Universe")
    for nm, eta in (("air", 1.8e-5), ("water", 1.0e-3), ("honey", 10.0), ("pitch", 2.3e8), ("Earth's mantle", 1e21)):
        Gam = 16 * math.pi * G0 * eta / C0 ** 2
        t = 1 / Gam
        p(f"      {nm:16s} {eta:10.1e}            {t/YR:12.2e} yr            {t/T_U:10.2e}")
    eta_age = C0 ** 2 / (16 * math.pi * G0 * T_U)
    p(f"    A medium as thick as {eta_age:.1e} Pa s (tar) would damp gravitational waves in the age of the Universe.")
    T170817 = 40.7 * MPC / C0
    eta_max = 0.15 * C0 ** 2 / (16 * math.pi * G0 * T170817)
    p(f"    GW170817 came 40 Mpc ({T170817/YR/1e6:.0f} Myr) with its amplitude-derived distance matching the optical one to ~10-15% [typed] -> Gamma T < ~0.15 ->")
    p(f"    eta < ~{eta_max:.0e} Pa s.  So space's shear viscosity is at most tar-like, and may be zero.  A medium with water's viscosity (1e-3) would take 1e11 ages to calm.")
    s_planck = 1.380649e-23 / ((HB * G0 / C0 ** 3) ** 1.5)       # k_B / l_P^3, one degree of freedom per Planck volume [rough]
    eta_kss = HB / (4 * math.pi) * s_planck / 1.380649e-23
    p(f"    If the medium were an ordinary strongly coupled fluid with one degree of freedom per Planck volume, the KSS value eta = hbar s / (4 pi k_B) would be {eta_kss:.0e} Pa s,")
    p(f"    which is {eta_kss/eta_max:.0e} times above the bound.  So the texture cannot be an ordinary normal fluid: for its waves it must be frictionless (superfluid-like, T = 0).  [rough]")
    p("")
    p("S2. If there is no friction, what calms the medium?  Nothing calms it.  Waves keep going; they only thin out.  Open space has no walls, and the expansion stretches")
    p("    each graviton's energy by 1/(1+z).  Energy still present today from a source that has been steady: u0 = S_c integral a dt (steady per comoving volume).")
    def Hs(a):
        return H0 * math.sqrt(0.3153 / a ** 3 + 0.6847)
    from scipy.integrate import quad
    tau_c = quad(lambda a: 1 / Hs(a), 1e-6, 1.0)[0]
    tau_p = quad(lambda a: a ** 3 / Hs(a), 1e-6, 1.0)[0]
    p(f"    effective memory time (source constant per comoving volume): {tau_c/YR/1e9:.1f} Gyr = {tau_c/T_U:.2f} x age;  (constant per proper volume): {tau_p/YR/1e9:.1f} Gyr = {tau_p/T_U:.2f} x age.")
    p("    So the medium behaves like a frictionless ocean with no shore: it remembers about half the age of the Universe's worth of its sources, the limit being the expansion,")
    p("    not friction.  The accumulated record is the measured background (E210).  A pond would hold S/gamma; this holds ~S x 0.3-0.6 t_U.")
    p("")
    p("S3. Rain on three ponds, simulated (1D wave equation with the same random kicks; energy against time, arbitrary units):")
    res = {}
    for case, lab in (("closed_damped", "closed pond with friction"), ("closed_free", "closed box, no friction"), ("open", "open ocean, no friction")):
        t, E, cum = pond_sim(case)
        res[case] = (t, E, cum)
        i1, i2 = len(t) // 3, 2 * len(t) // 3
        p(f"      {lab:28s}: energy at t = {t[i1]:.0f}: {E[i1]:8.2f};  t = {t[i2]:.0f}: {E[i2]:8.2f};  t = {t[-1]:.0f}: {E[-1]:8.2f}   (energy injected so far {cum[-1]:8.1f})")
    # after the kicks stop: continue with no kicks from the final state is not stored; give analytic settling times
    p("      Closed pond with friction: plateau at S/gamma, calms with e-fold time 1/gamma = 500.   Closed frictionless box: grows without limit (nothing removes the energy).")
    p("      Open ocean: plateau at S L/c, then each ripple simply leaves.  The Universe is the open, frictionless case with the extra thinning from expansion.")
    return res


def make_figure(vcurve, rows, ws, cosd, res):
    f, vceil, vcmb = vcurve
    style(plt)
    fig, ax = plt.subplots(2, 2, figsize=(13, 9.4))
    a = ax[0, 0]
    a.semilogx(ws, cosd, color=S1)
    a.axhline(0, color=MUTED, ls="--", lw=1.2)
    a.axvline(1.0, color=MUTED, ls=":", lw=1.2)
    a.axvline(3.0, color=MUTED, ls=":", lw=1.2)
    a.text(0.62, -0.3, "natural\nfrequency 1", fontsize=8.5, color=INK_2, ha="center")
    a.text(4.6, -0.3, "natural\nfrequency 3", fontsize=8.5, color=INK_2, ha="center")
    a.text(0.13, 0.55, "attract", color=S3, fontsize=10)
    a.text(1.6, 0.55, "repel", color=S2, fontsize=10)
    a.text(5.0, 0.55, "attract", color=S3, fontsize=10)
    a.set_xlabel("driving frequency (units of the lower natural frequency)")
    a.set_ylabel("cos(phase difference): +1 attract, -1 repel")
    a.set_title("A. Two resonating bodies: the sign follows the phase")
    b = ax[0, 1]
    names = [r[0].split(",")[0].replace(" 1.4 Msun", "") for r in rows]
    fm = [max(r[4], 1e-23) for r in rows]
    y = np.arange(len(rows))
    b.barh(y, fm, color=S2, height=0.6)
    b.set_xscale("log")
    b.set_yticks(y)
    b.set_yticklabels(names, fontsize=8.5)
    b.axvline(1.0, color=S1, lw=2)
    b.text(1.25, y[-1] + 0.45, "all of gravity", color=S1, fontsize=9)
    b.set_xlim(1e-23, 20)
    b.set_xlabel("largest fraction of its gravity resonance can supply\n(without radiating away its mass in 13.8 Gyr)")
    b.set_title("B. The radiation bill of resonance gravity")
    c_ = ax[1, 0]
    c_.loglog(f, vceil, color=S1, label="ceiling from the BBN bound on all waves")
    c_.axhline(370, color=S2, lw=2)
    c_.text(3e-9, 600, "observed: 370 km/s", color=S2, fontsize=9)
    c_.axhline(vcmb, color=S3, ls="--", lw=1.5)
    c_.text(1e-14, vcmb * 1.3, f"CMB B-mode limit, horizon scales: {vcmb:.1f} km/s", color=S3, fontsize=8.5)
    c_.plot([1e-9], [1.3e-14 * C0 / 1e3], marker="o", color=INK_2, ms=7)
    c_.annotate("measured\nnanohertz background", (1e-9, 1.3e-14 * C0 / 1e3), xytext=(3e-12, 1e-7), fontsize=8.5, color=INK_2, arrowprops=dict(arrowstyle="-", color=MUTED))
    c_.set_xlabel("wave frequency (Hz)")
    c_.set_ylabel("most speed waves can give matter, v <~ h c  (km/s)")
    c_.set_ylim(1e-9, 1e4)
    c_.legend(loc="upper right", fontsize=8.5)
    c_.set_title("C. Speed that waves from matter can give matter")
    d = ax[1, 1]
    cols = {"closed_damped": S1, "closed_free": S2, "open": S3}
    labs = {"closed_damped": "closed pond with friction", "closed_free": "closed box, no friction", "open": "open ocean, no friction"}
    for k in ("closed_free", "closed_damped", "open"):
        t, E, cum = res[k]
        d.plot(t, E, color=cols[k], label=labs[k], ls="--" if k == "open" else "-", lw=2.0 if k != "open" else 1.6)
    d.set_xlabel("time (arbitrary units; a wave crosses the box in 1000)")
    d.set_ylabel("wave energy in the water (arbitrary units)")
    d.legend(loc="upper left", fontsize=8.5)
    d.set_title("D. Constant rain on three kinds of water")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    plt.close(fig)


def main():
    p = Report(NAME)
    p("r218 - matter's waves, resonance as gravity, lasting effects.  Inputs typed by hand are marked [typed].")
    vcurve = w_waves(p)
    rows, ws, cosd = b_resonance(p)
    l_lasting(p)
    res = s_settling(p)
    p.section("SUMMARY")
    p("W: bodies radiate almost nothing (Earth 196 W; only mergers matter); waves move matter by at most a few km/s (CMB limit) and 4e-6 m/s (measured nanohertz).")
    p("B: resonance can mimic 1/d^2 (secondary Bjerknes force) but the sign follows the phase, the law holds only inside a wavelength, and the radiation bill kills it: the Sun would lose")
    p("   its mass-energy in ~15 years; resonance can supply at most ~1e-9 of the Sun's gravity.")
    p("L: the lasting effect of structure is a static dent (a percent of the CMB's energy density) plus a tiny wave record (strain 1e-14, memory 1e-16).")
    p("S: the medium cannot be pond-like: friction is at most tar-like (eta < ~1e9 Pa s, water-like friction would take 1e11 ages to calm) and probably zero; nothing calms it, waves only thin out with expansion.")
    p("   It behaves as a frictionless open ocean that remembers ~0.3-0.6 of the age of the Universe of its sources, so persistence is real but the amount is what E210 measured.")
    make_figure(vcurve, rows, ws, cosd, res)
    p.save()


if __name__ == "__main__":
    main()
