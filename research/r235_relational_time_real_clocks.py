"""
r235 (E230): Page-Wootters relational time with REAL (finite-resolution) clocks.

E23 / r17 already showed that a static total state (H_total Psi = 0) contains a
subsystem that sees ordinary Schroedinger evolution, with an ideal clock.  This script
asks the next question: what changes when the clock is not ideal, and is the change
anywhere near what experiments can see?

A. Ideal clock (recap, 64 levels, 3-level system): the total state is frozen, yet the
   conditioned system state follows exp(-iHt).
B. Coarse clock: the reading has a Gaussian resolution sigma.  The conditioned system
   state then dephases in its energy basis, rho_ab -> rho_ab exp(-w_ab^2 sigma^2 / 2)
   (Milburn 1991; Gambini-Porto-Pullin 2004).  Checked numerically on the explicit
   64-level model (clock states |t_n> and a Gaussian POVM).
C. Data: what does a measured coherence time say about extra "time noise" sigma_t?
   87Sr clock superpositions (gap 429 THz) kept Ramsey contrast with a 1/e time of
   3.4(4) s (Norcia et al., Science 366, 93 (2019); JILA tweezer array).  Compare with
   three models of the clock's own time noise: (i) Planck/holographic limit
   sigma_t = t_P^(2/3) T^(1/3) (Ng & van Dam), (ii) Salecker-Wigner clock of mass M,
   sigma_t^2 = hbar T /(M c^2), (iii) required size of the reference clock.

Units in A,B: hbar = 1.  Run: python3 r235_relational_time_real_clocks.py (a few seconds).
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report, save_fig, style, S1, S2, S3, MUTED, INK_2, hbar, c, planck_length, G0  # noqa: E402

rep = Report("r235_relational_time_real_clocks")


def build_state(D=64, w0=0.1, m=(0, 7, 19), psi0=None):
    """Physical state Psi = sum_a psi_a |E_a> (x) |k = -m_a> with H_C = w0 k (k = -D/2..D/2-1),
    H_S = diag(m_a w0).  Then (H_C + H_S) Psi = 0 exactly."""
    ks = np.arange(-D // 2, D // 2)
    Ea = w0 * np.array(m, dtype=float)
    n = len(m)
    if psi0 is None:
        psi0 = np.ones(n, dtype=complex) / np.sqrt(n)
    Psi = np.zeros((D, n), dtype=complex)   # [clock level, system level]
    for a in range(n):
        Psi[list(ks).index(-m[a]), a] = psi0[a]
    return ks, Ea, psi0, Psi


def time_states(ks, w0, D):
    """Discrete ideal time states |t_n> = sum_k exp(-i w0 k t_n)|k>/sqrt(D), t_n = 2 pi n/(w0 D)."""
    tn = 2 * np.pi * np.arange(D) / (w0 * D)
    T = np.exp(-1j * w0 * np.outer(tn, ks)) / np.sqrt(D)   # [n, k]
    return tn, T


def part_A():
    rep.section("A. Ideal clock, static universe (recap of E23): H_total Psi = 0 but the system evolves")
    D, w0 = 64, 0.1
    ks, Ea, psi0, Psi = build_state(D, w0)
    HC = np.kron(np.diag(w0 * ks), np.eye(3))
    HS = np.kron(np.eye(D), np.diag(Ea))
    constraint = np.linalg.norm((HC + HS) @ Psi.reshape(-1))
    rep(f"|(H_clock + H_system) Psi| = {constraint:.1e}   (the total state does not change)")
    tn, T = time_states(ks, w0, D)
    # relative state psi(t_n) = <t_n|_clock Psi
    psi_t = T.conj() @ Psi * np.sqrt(D)           # [n, a]  (norm: sqrt(D) so |psi|~1)
    # compare with exp(-i H_S t) psi0 up to the (known) global convention of the clock sign
    for sgn in (+1, -1):
        U = np.exp(-1j * sgn * np.outer(tn, Ea)) * psi0[None, :]
        fid = np.abs(np.sum(np.conj(U) * psi_t, axis=1)) ** 2 / (np.sum(np.abs(psi_t) ** 2, axis=1) * np.sum(np.abs(U) ** 2, axis=1))
        infid = 1 - fid.min()
        rep(f"clock runs {'forward' if sgn > 0 else 'backward'} (sign {sgn:+d}): max infidelity over {D} clock readings = {infid:.1e}")
    return dict(ks=ks, Ea=Ea, psi0=psi0, Psi=Psi, tn=tn, T=T, psi_t=psi_t, w0=w0, D=D)


def part_B(A):
    rep.section("B. Coarse clock: Gaussian reading resolution sigma -> dephasing exp(-w_ab^2 sigma^2/2)")
    ks, Ea, psi0, tn, T, w0, D = A["ks"], A["Ea"], A["psi0"], A["tn"], A["T"], A["w0"], A["D"]
    Psi = A["Psi"]
    period = 2 * np.pi / w0
    rep(f"clock period {period:.2f}, time-state spacing {period / D:.3f}; system level gaps (hbar=1): "
        f"{Ea[1] - Ea[0]:.2f}, {Ea[2] - Ea[1]:.2f}, {Ea[2] - Ea[0]:.2f}")
    rep(f"{'sigma':>7s} {'tau':>6s} {'max |rho_num - rho_theory|':>28s} {'coherence |rho_02|/|rho_02(0)|':>34s} {'predicted':>10s}")
    out = []
    for sigma in [1.0, 1.5, 2.0, 3.0]:
        for tau in [5.0, 20.0, 45.0]:
            # periodic Gaussian weights on the discrete reading grid
            dt = ((tn - tau + period / 2) % period) - period / 2
            g = np.exp(-0.5 * (dt / sigma) ** 2)
            g /= g.sum()
            psi_t = A["T"].conj() @ Psi * np.sqrt(D)
            rho = np.zeros((3, 3), dtype=complex)
            for n in range(D):
                v = psi_t[n]
                rho += g[n] * np.outer(v, v.conj())
            rho /= np.trace(rho).real
            # theory: rho_ab = psi_a psi_b* exp(-i (E_a - E_b)(-tau...)) exp(-w_ab^2 sigma^2/2); fix the sign by matching phases
            best_dev = 1e9
            for sgn in (+1, -1):
                ph = np.exp(-1j * sgn * Ea * tau)
                rho_th = np.outer(psi0 * ph, np.conj(psi0 * ph)) * np.exp(-0.5 * (Ea[:, None] - Ea[None, :]) ** 2 * sigma**2)
                best_dev = min(best_dev, np.max(np.abs(rho - rho_th)))
            coh = abs(rho[0, 2]) / abs(psi0[0] * np.conj(psi0[2]))
            pred = np.exp(-0.5 * (Ea[2] - Ea[0]) ** 2 * sigma**2)
            out.append((sigma, tau, best_dev, coh, pred))
            rep(f"{sigma:7.1f} {tau:6.1f} {best_dev:28.2e} {coh:34.4e} {pred:10.4e}")
    rep("(the numerical dephasing matches the Gaussian law; the small deviations come from the discrete reading grid)")
    return out


def part_C():
    rep.section("C. What the data say about extra time noise sigma_t (an intrinsic clock limit)")
    hb = hbar
    nu = 429.228e12                      # Hz, 87Sr 1S0-3P0 (CIPM recommended value 429 228 004 229 873 Hz)
    w = 2 * np.pi * nu                   # rad/s
    gap_eV = hb * w / 1.602176634e-19
    T = 3.4                              # s, 1/e Ramsey contrast time, Norcia et al. 2019 (tweezer array)
    rep(f"Sr clock transition: {nu / 1e12:.3f} THz, gap {gap_eV:.2f} eV (omega = {w:.3e} rad/s)")
    rep(f"observed: Ramsey contrast decays by 1/e after T = {T} s (all known technical noise included), "
        "so any extra intrinsic dephasing exp(-w^2 sigma_t^2/2) must satisfy it > 1/e at T:")
    sig_max = np.sqrt(2.0) / w
    rep(f"  bound on intrinsic time noise at T = {T} s:  sigma_t < {sig_max:.2e} s   ({sig_max / T:.1e} of T)")
    tP = np.sqrt(hb * G0 / c**5)
    sig_nd = tP ** (2 / 3) * T ** (1 / 3)
    rep(f"Planck time t_P = {tP:.3e} s")
    rep(f"(i)  holographic / Ng-van Dam clock limit  sigma_t = t_P^(2/3) T^(1/3) = {sig_nd:.2e} s "
        f"-> {sig_max / sig_nd:.1e} times below the bound")
    # Planck-only (random walk of Planck-size steps): sigma_t = sqrt(T t_P)
    sig_rw = np.sqrt(T * tP)
    rep(f"(ii) random walk of Planck-time steps  sigma_t = sqrt(T t_P) = {sig_rw:.2e} s "
        f"-> {sig_max / sig_rw:.1e} times below the bound")
    m_sr = 87 * 1.66053907e-27
    sig_sw = np.sqrt(hb * T / (m_sr * c**2))
    rep(f"(iii) Salecker-Wigner clock made of ONE Sr atom as the only reference: sigma_t = sqrt(hbar T/(M c^2)) = {sig_sw:.2e} s "
        f"-> {sig_sw / sig_max:.0f} times ABOVE the bound")
    rep("     (so a lone atom cannot be the only clock in the universe for this experiment; this is why a reference clock "
        "must be big)")
    # required reference-clock mass so that the extra dephasing is < 1 % : w^2 sigma^2/2 < 0.01
    for loss in [0.5, 0.01, 1e-6]:
        # exp(-w^2 sigma^2/2) = 1 - loss  ->  sigma^2 = -2 ln(1-loss)/w^2
        s2 = -2 * np.log(1 - loss) / w**2
        M = hb * T / (c**2 * s2)
        rep(f"  reference clock must weigh M > {M:.2e} kg  ({M / 1.66e-27:.1e} atomic mass units) "
            f"for the extra dephasing to be < {loss:g}")
    return dict(w=w, T=T, sig_max=sig_max, sig_nd=sig_nd, sig_rw=sig_rw, sig_sw=sig_sw, tP=tP)


def figure(A, Bout, Cd):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.3))
    a = ax[0]
    gap = A["Ea"][2] - A["Ea"][0]
    sg = np.linspace(0.8, 3.2, 100)
    a.plot(sg, np.exp(-0.5 * gap**2 * sg**2), color=MUTED, ls="--", label="theory exp(-w^2 sigma^2 / 2)")
    sig = sorted(set(b_[0] for b_ in Bout))
    a.plot(sig, [np.mean([b_[3] for b_ in Bout if b_[0] == s_]) for s_ in sig], "o", color=S1, label="explicit 64-level clock + system")
    a.set_yscale("log")
    a.set_xlabel("clock reading resolution sigma (hbar = 1)")
    a.set_ylabel("surviving coherence between levels 0 and 2")
    a.set_title("A coarse clock dephases the system")
    a.legend(loc="upper right", fontsize=8.5)
    b = ax[1]
    names = ["Planck-time random walk\nsqrt(T t_P)", "holographic limit\nt_P^(2/3) T^(1/3)", "one Sr atom as the\nonly reference clock"]
    vals = [Cd["sig_rw"], Cd["sig_nd"], Cd["sig_sw"]]
    ypos = [1, 2, 0]
    b.axvspan(np.log10(Cd["sig_max"]), -10, color="#f1d9d0", alpha=0.7)
    b.text(np.log10(Cd["sig_max"]) + 0.2, 2.5, "excluded by the data\n(Sr, T = 3.4 s)", fontsize=8.5, color=INK_2, va="top")
    for y, v in zip(ypos, vals):
        b.plot([np.log10(v)], [y], "o", color=S2 if v > Cd["sig_max"] else S1, markersize=9)
        b.text(np.log10(v) - 0.4, y, f"{v:.1e} s", va="center", ha="right", fontsize=8.5)
    b.set_yticks(ypos)
    b.set_yticklabels(names, fontsize=8.5)
    b.set_xlim(-36, -10)
    b.set_ylim(-0.7, 2.7)
    b.set_xlabel("log10 of time noise sigma_t at T = 3.4 s  [s]")
    b.set_title("Intrinsic time noise: models against the data bound")
    b.grid(axis="y", visible=False)
    plt.tight_layout()
    save_fig(fig, "r235_relational_time_real_clocks", "overview")
    plt.close(fig)


if __name__ == "__main__":
    A = part_A()
    Bout = part_B(A)
    Cd = part_C()
    figure(A, Bout, Cd)
    rep.save()
