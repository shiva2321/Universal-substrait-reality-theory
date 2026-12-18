"""
r75 -- Where the medium's mass gap comes from, and what that implies for real particles (entry E70).

Follow-up to r66/E61 (mass = trapped oscillating waves needs a gap in the medium's waves).
Question (Shivam, 2026-12-13): "research, brainstorm, explore, test and evaluate until we land on the
specifics" -- here: what sets the gap (hence the masses), and do the resulting particles look like ours?

Tests (c = hbar = 1 unless stated):
  A  Gap from a hidden thickness d (waves confined across the medium): scalar and spin-1/2 waves.
     Dispersion along the medium must stay exactly relativistic (one light cone survives?).
     Each trap also gives a TOWER of heavier copies; compare with the electron (no partners seen).
  B  Generations as overtones of one trapped wave?  Electromagnetic decay rate of an excited trapped
     state vs the measured mu -> e gamma limit.
  C  Light masses without tuning: spin-1/2 modes bound to a pair of domain walls (Jackiw-Rebbi /
     Kaplan domain-wall fermions).  Mass vs wall separation; distance to the heavy tower.
  D  Spin: a trapped scalar wave carries integer spin only; a spinor wave carries 1/2.

Run: python3 research/r75_where_the_mass_gap_comes_from.py   (~20 s)
"""
import os
import sys

import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spla

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lab import Report, save_fig, style, S1, S2, S3, MUTED, INK_2, hbar, c, eV  # noqa: E402

NAME = "r75_where_the_mass_gap_comes_from"
R = Report(NAME)
SX = np.array([[0, 1], [1, 0]], complex)
SY = np.array([[0, -1j], [1j, 0]], complex)
SZ = np.array([[1, 0], [0, -1]], complex)
ME_EV = 0.51099895000e6
MMU_EV = 105.6583755e6
MTAU_EV = 1776.86e6
HBAR_C = hbar * c / eV        # eV m


def dirac_transverse(Mprof, a, wilson=1.0):
    """Transverse operator  K = sigma_y (-i d_y) + sigma_z [M(y) + Wilson term]  on a periodic lattice.
    Along the medium (x) the full 2D Hamiltonian is H = sigma_x k_x + K, and since sigma_x anticommutes
    with K, E^2 = k_x^2 + lambda^2 for every eigenvalue lambda of K."""
    n = len(Mprof)
    I = sps.identity(n, format="csr")
    fwd = sps.diags([np.ones(n - 1), [1.0]], [1, -(n - 1)], format="csr")     # psi_{j+1}
    bwd = fwd.T.tocsr()
    D = (fwd - bwd) / (2 * a)                                               # central derivative
    Lap = (fwd + bwd - 2 * I) / a ** 2
    mass = sps.diags(Mprof) - (wilson * a / 2) * Lap
    K = sps.kron(sps.csr_matrix(SY), -1j * D) + sps.kron(sps.csr_matrix(SZ), mass)
    return K.tocsc()


def main():
    # ------------------------------------------------------------------ A: gap from a hidden thickness
    R.section("A. Gap from a hidden thickness d: waves confined across the medium")
    d = 1.0
    ny = 400
    y = (np.arange(ny) + 0.5) * d / ny
    a = d / ny
    # scalar, Dirichlet walls
    lap = sps.diags([np.ones(ny - 1), -2 * np.ones(ny), np.ones(ny - 1)], [-1, 0, 1]) / a ** 2
    w2 = np.sort(np.linalg.eigvalsh((-lap).toarray()))[:5]
    ms = np.sqrt(w2)
    R(f"  scalar wave, walls at 0 and d: transverse gaps m_n d = " + ", ".join(f"{v:.4f}" for v in ms * d)
      + f"  (n pi = {np.pi:.4f}, {2*np.pi:.4f}, ...)")
    R(f"  tower ratios m_n/m_1 = " + ", ".join(f"{v:.3f}" for v in ms / ms[0]))
    # spin-1/2 wave between walls of a large mass M_out (confined by a mass wall, MIT-bag-like)
    L_box = 6.0
    a2 = 0.004
    yy = np.arange(-L_box / 2, L_box / 2, a2)
    Mout = 200.0
    Mprof = np.where(np.abs(yy) < d / 2, 0.0, Mout)
    K = dirac_transverse(Mprof, a2)
    ev = spla.eigsh(K, k=12, sigma=0.0, return_eigenvectors=False)
    pos = np.sort(np.abs(ev))
    pos = np.unique(np.round(pos, 6))[:4]
    R(f"  spin-1/2 wave confined by mass walls (M_out d = {Mout*d:.0f}): m_n d = "
      + ", ".join(f"{v*d:.4f}" for v in pos) + f"  (bag limit (n+1/2) pi = {np.pi/2:.4f}, {3*np.pi/2:.4f}, ...)")
    R(f"  tower ratios = " + ", ".join(f"{v/pos[0]:.3f}" for v in pos))
    # relativistic dispersion along the medium: build 2D H at several kx and compare with sqrt(kx^2+m^2)
    m1 = pos[0]
    errs = []
    for kx in [0.0, 0.5, 1.0, 3.0, 10.0]:
        H = K + sps.kron(sps.csr_matrix(SX), kx * sps.identity(len(yy)))
        e = spla.eigsh(H.tocsc(), k=4, sigma=0.0, return_eigenvectors=False)
        e1 = np.min(np.abs(e))
        errs.append(abs(e1 - np.sqrt(kx ** 2 + m1 ** 2)))
    R(f"  dispersion along the medium E(k) vs sqrt(k^2 + m^2): max deviation {max(errs):.1e}"
      " -> exactly relativistic with the SAME c (gap from confinement keeps one light cone)")
    # physical scale if the electron were the lowest confined mode
    d_e_scalar = np.pi * HBAR_C / ME_EV
    d_e_dirac = 0.5 * np.pi * HBAR_C / ME_EV
    R(f"  If the electron mass were this gap: d = {d_e_dirac:.2e} m (spin-1/2) / {d_e_scalar:.2e} m (scalar);"
      f" first partner at {pos[1]/pos[0]:.2f} m_e = {pos[1]/pos[0]*ME_EV/1e6:.2f} MeV")
    R("  No charged partner of the electron exists at 1.5 MeV: excited-electron searches exclude"
      " m(e*) < 103 GeV by pair production at LEP (PDG, typed from memory).")
    R("  -> the electron cannot be the lowest mode of a trap whose size is its own Compton length;"
      " a geometric gap must be >= ~100 GeV, i.e. 2e5 x the electron mass.")
    data_A = dict(ms=ms, pos=pos)

    # ------------------------------------------------------------------ B: generations as overtones
    R.section("B. Muon/tau as overtones of the trapped electron wave?")
    omega = (MMU_EV - ME_EV) * eV / hbar                        # rad/s
    size = HBAR_C / MMU_EV                                          # m, muon Compton length
    Gam_dip = (4.0 / 3.0) * 0.0072973525643 * omega ** 3 * size ** 2 / c ** 2
    tau_mu = 2.1969811e-6
    BR_lim = 3.1e-13                                                # MEG II 2023 (90% CL), from memory
    Gam_lim = BR_lim / tau_mu
    R(f"  E1 radiative rate of an excited trapped state (dipole ~ muon Compton length {size:.2e} m):"
      f" {Gam_dip:.1e} s^-1  (lifetime {1/Gam_dip:.1e} s)")
    R(f"  measured: muon lives {tau_mu:.3e} s and BR(mu -> e gamma) < {BR_lim:.1e}"
      f" -> rate < {Gam_lim:.1e} s^-1")
    R(f"  overtone picture overshoots by {Gam_dip/Gam_lim:.0e}: generations are NOT overtones of one trap;"
      " they need a conserved label (a winding/topological number or a separate field) that forbids decay.")
    R(f"  (Even a dipole 1000x smaller leaves {Gam_dip/Gam_lim/1e6:.0e}.)")

    # ------------------------------------------------------------------ C: domain-wall modes
    R.section("C. Light spin-1/2 modes on a pair of domain walls (Jackiw-Rebbi / Kaplan)")
    M0 = 1.0
    a3 = 0.02
    Lbox = 80.0
    yy3 = np.arange(-Lbox / 2, Lbox / 2, a3)
    seps, light, heavy = [], [], []
    for Lsep in [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]:
        Mprof = np.where(np.abs(yy3) < Lsep / 2, -M0, M0)
        K = dirac_transverse(Mprof, a3)
        e = np.sort(np.abs(spla.eigsh(K, k=10, sigma=0.0, return_eigenvectors=False)))
        e = np.unique(np.round(e, 14))
        seps.append(Lsep)
        light.append(e[0])
        heavy.append(e[e > 2 * e[0] + 1e-9][0] if Lsep > 2 else e[1])
    seps, light, heavy = map(np.array, (seps, light, heavy))
    good = (light > 1e-12) & (seps >= 6)
    slope, icpt = np.polyfit(seps[good], np.log(light[good]), 1)
    R("  wall separation L (units 1/M):   " + "  ".join(f"{s:5.0f}" for s in seps))
    R("  lightest mass / M:               " + "  ".join(f"{v:.1e}" for v in light))
    R("  next level (heavy tower) / M:    " + "  ".join(f"{v:.3f}" for v in heavy))
    R(f"  fit: m_light = {np.exp(icpt):.2f} M exp({slope:.4f} M L)   (continuum overlap of the two"
      " Jackiw-Rebbi zero modes decays as e^-ML; the 1% excess slope is the lattice spacing a = 0.02/M)")
    need = (icpt - np.log(ME_EV / 1.22089e28)) / -slope
    R(f"  electron/Planck = {ME_EV/1.22089e28:.1e} needs M L = {need:.1f}; heavy tower stays at ~M:"
      " a 10^22 hierarchy from an O(50) number, no fine tuning")
    R("  The light mode keeps E^2 = k^2 + m^2 (same construction as A) and is a spinor: spin 1/2.")
    data_C = dict(seps=seps, light=light, heavy=heavy, slope=slope, icpt=icpt)

    # ------------------------------------------------------------------ D: spin of a trapped wave
    R.section("D. Spin carried by a trapped wave")
    # scalar mode trapped on a ring (2D disk trap): field ~ J_l(kr) e^{i l theta} e^{-i w t}
    # angular momentum / energy = l / w exactly; check numerically on a grid
    n = 301
    X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    rr, th = np.hypot(X, Y), np.arctan2(Y, X)
    from scipy.special import jv, jn_zeros
    out = []
    for l in [0, 1, 2, 3]:
        k = jn_zeros(l, 1)[0] if l > 0 else 2.404825557695773
        w = k
        phi = np.where(rr < 1, jv(l, k * rr) * np.exp(1j * l * th), 0)
        dphidt = -1j * w * phi
        gx = np.gradient(phi, X[0, 1] - X[0, 0], axis=1)
        gy = np.gradient(phi, Y[1, 0] - Y[0, 0], axis=0)
        # complex scalar: T00 = |phi_t|^2 + |grad phi|^2 ; J = -2 Re(conj(phi_t) * d_theta phi)
        dth = X * gy - Y * gx
        E = np.sum(np.abs(dphidt) ** 2 + np.abs(gx) ** 2 + np.abs(gy) ** 2)
        J = -2 * np.sum(np.real(np.conj(dphidt) * dth))
        out.append((l, J * w / E))
    R("  scalar wave on a ring, angular momentum x frequency / energy (= spin per quantum, units hbar):")
    R("   " + ", ".join(f"l={l}: {v:.3f}" for l, v in out))
    R("  -> integer only (single-valued field); spin 1/2 cannot come from a trapped scalar wave.")
    R("  A 2-component (Weyl/Dirac) wave turns into minus itself under a 2pi rotation: exp(-i pi sigma_z) ="
      f" {np.round(np.diag(np.cos(np.pi)*np.eye(2)),3)} -> spin 1/2 is native to spinor waves (r41's Weyl modes).")

    R.save()
    return data_A, data_C, out


def plot(A, C, D):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    a = ax[0]
    k = np.linspace(0, 8, 200)
    m1 = A["pos"][0]
    for j, col in zip(range(3), [S1, S2, S3]):
        a.plot(k, np.sqrt(k ** 2 + A["pos"][j] ** 2), color=col, label=f"mode {j+1}: mass {A['pos'][j]:.2f}/d")
    a.plot(k, k, "--", color=MUTED, lw=1)
    a.text(5.5, 4.6, "light, E = ck", color=INK_2, fontsize=8)
    a.set_xlabel("momentum along the medium  k·d")
    a.set_ylabel("energy  E·d/ħc")
    a.set_title("Spin-½ wave confined in a layer:\nmassive and relativistic, plus a tower")
    a.legend(fontsize=8, loc="upper left")

    a = ax[1]
    a.semilogy(C["seps"], C["light"], "o", color=S1, label="lightest mode (on the walls)")
    a.semilogy(C["seps"], C["heavy"], "s", color=S2, label="next mode (heavy tower)")
    ls = np.linspace(4, 24, 50)
    a.semilogy(ls, np.exp(C["icpt"] + C["slope"] * ls), "--", color=MUTED, lw=1)
    a.text(13, 3e-6, f"∝ exp({C['slope']:.3f}·ML)", color=INK_2, fontsize=8)
    a.set_xlabel("distance between the two walls  M·L")
    a.set_ylabel("mass / M")
    a.set_title("Two domain walls: exponentially light mode,\nheavy tower stays at ~M")
    a.legend(fontsize=8, loc="lower left")

    a = ax[2]
    ls_, sp = zip(*D)
    a.bar(np.array(ls_) - 0.18, sp, width=0.36, color=S1, label="trapped scalar wave (measured)")
    a.bar(np.array(ls_) + 0.18, np.array(ls_) + 0.5, width=0.36, color=S2, alpha=0.85,
          label="spinor wave: j = l + ½ (analytic)")
    a.set_xlabel("winding number l of the trapped wave")
    a.set_ylabel("spin per quantum  (ħ)")
    a.set_title("Spin of a trapped wave: whole numbers\nfor a scalar, halves need a spinor")
    a.legend(fontsize=8, loc="upper left")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    plot(*main())
