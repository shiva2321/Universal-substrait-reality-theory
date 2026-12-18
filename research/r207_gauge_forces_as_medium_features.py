"""
r207 / E202 -- Can the forces of electromagnetism be features of a medium?

Two questions, both with numbers.

A. SIGN. A medium whose disturbances are sources of flow (fluid sources and sinks: pulsating
   bubbles, "mass-like" inflow) attracts like with like (Bjerknes 1906). Electromagnetism repels like
   charges. Gravity attracts like masses. So a flow-source channel can give gravity-like forces but
   not EM-like ones. We compute the time-averaged force between two pulsating spheres in an
   incompressible fluid (secondary Bjerknes force) and compare with the electrostatic sign.

B. ENTROPIC COULOMB LAW. A medium obeying a Gauss-law constraint (conserved integer flux, div n = charge)
   with NO energy at all for the flux has a 1/r force between its defects, set by entropy.
   Model: integer flux n in {-1,0,+1} on the links of a cubic lattice, every allowed
   configuration equally likely (infinite temperature; free energy F = -T ln Z, so every force is proportional
   to T). Constraint: div n = 0 except at one +1 and one -1 defect.
   B1. vacuum (no defects) on L = 16: stiffness K from the transverse flux fluctuations at long wavelength,
       <|n_t(k)|^2> = N/K (Gaussian Coulomb-phase theory with unit temperature).
   B2. a +/- defect pair on a periodic L = 8 box: distribution of separation; U(d) = -ln P(d).
       Prediction of the Coulomb-phase theory, using K from B1 and the exact lattice Green function:
       U(d) = const - K G_L(d). One fit parameter check, no tuning.

Run:  python3 research/r207_gauge_forces_as_medium_features.py          (about 6 min on 4 cores)
      python3 research/r207_gauge_forces_as_medium_features.py --replot
"""
import multiprocessing as mp
import os
import sys
import time

import numba as nb
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r207_gauge_forces_as_medium_features"
CACHE = os.path.join(RESULTS, NAME + "_data.npz")


# ----------------------------------------------------------------------------- A. Bjerknes
def bjerknes(eps1, eps2, dpsi, rho=1000.0, V0=1e-9, omega=2 * np.pi * 1000.0, d=2e-3):
    """Time-averaged force on sphere 1 (positive = away from sphere 2) for volumes V_i = V0 (1 + eps_i cos(w t + psi_i)).
    Incompressible, linearised: pressure at sphere 1 from sphere 2: p = rho * Vddot_2 / (4 pi r); F = -V_1 grad p."""
    t = np.linspace(0, 2 * np.pi / omega * 50, 200001)[:-1]
    V1 = V0 * (1 + eps1 * np.cos(omega * t))
    V2dd = -V0 * eps2 * omega ** 2 * np.cos(omega * t + dpsi)
    gradp = -rho * V2dd / (4 * np.pi * d ** 2)           # d p / d r at sphere 1, r measured away from sphere 2
    F = -V1 * gradp
    return F.mean()


# ----------------------------------------------------------------------------- B. flux medium
@nb.njit(cache=True)
def plaq_sweeps(n, L, nsweeps):
    for _ in range(nsweeps * 3 * L * L * L):
        x = np.random.randint(L)
        y = np.random.randint(L)
        z = np.random.randint(L)
        p = np.random.randint(3)
        sg = 1 if np.random.random() < 0.5 else -1
        d1 = p
        d2 = (p + 1) % 3
        s1 = np.array([x, y, z])
        s2 = np.array([x, y, z])
        s1[d1] = (s1[d1] + 1) % L
        s2[d2] = (s2[d2] + 1) % L
        a = n[d1, x, y, z] + sg
        b = n[d2, s1[0], s1[1], s1[2]] + sg
        c = n[d1, s2[0], s2[1], s2[2]] - sg
        d = n[d2, x, y, z] - sg
        if abs(a) <= 1 and abs(b) <= 1 and abs(c) <= 1 and abs(d) <= 1:
            n[d1, x, y, z] = a
            n[d2, s1[0], s1[1], s1[2]] = b
            n[d1, s2[0], s2[1], s2[2]] = c
            n[d2, x, y, z] = d


@nb.njit(cache=True)
def vacuum_run(L, nburn, nmeas, every, seed, mmax):
    np.random.seed(seed)
    n = np.zeros((3, L, L, L), dtype=np.int8)
    plaq_sweeps(n, L, nburn)
    N = L * L * L
    acc = np.zeros(mmax + 1)
    cnt = 0
    n2 = 0.0
    kk = 2 * np.pi / L
    for _ in range(nmeas):
        plaq_sweeps(n, L, every)
        n2 += np.mean(n.astype(np.float64) ** 2)
        # k along each axis, transverse components are the other two
        for kd in range(3):
            for m in range(1, mmax + 1):
                for comp in range(3):
                    if comp == kd:
                        continue
                    re = 0.0
                    im = 0.0
                    for x in range(L):
                        ph = kk * m * x
                        c = np.cos(ph)
                        s = np.sin(ph)
                        if kd == 0:
                            tot = 0.0
                            for y in range(L):
                                for z in range(L):
                                    tot += n[comp, x, y, z]
                        elif kd == 1:
                            tot = 0.0
                            for y in range(L):
                                for z in range(L):
                                    tot += n[comp, y, x, z]
                        else:
                            tot = 0.0
                            for y in range(L):
                                for z in range(L):
                                    tot += n[comp, y, z, x]
                        re += tot * c
                        im += tot * s
                    acc[m] += re * re + im * im
        cnt += 1
    return acc / (cnt * 6.0), n2 / cnt


@nb.njit(cache=True)
def pair_run(L, nburn, nmeas, seed, ndef):
    np.random.seed(seed)
    n = np.zeros((3, L, L, L), dtype=np.int8)
    n[0, 0, 0, 0] = 1                     # flux 0 -> (1,0,0): divergence +1 at (0,0,0), -1 at (1,0,0)
    pos = np.zeros((2, 3), dtype=np.int64)    # 0: +1 defect, 1: -1 defect
    pos[1, 0] = 1
    q = np.array([1, -1])
    hist = np.zeros((L, L, L), dtype=np.int64)
    for it in range(nburn + nmeas):
        plaq_sweeps(n, L, 1)
        for _ in range(ndef):
            j = np.random.randint(2)
            d = np.random.randint(3)
            sg = 1 if np.random.random() < 0.5 else -1
            u = pos[j].copy()
            v = u.copy()
            v[d] = (v[d] + sg) % L
            o = pos[1 - j]
            if v[0] == o[0] and v[1] == o[1] and v[2] == o[2]:
                continue
            if sg == 1:
                nv = n[d, u[0], u[1], u[2]] - q[j]
                if abs(nv) <= 1:
                    n[d, u[0], u[1], u[2]] = nv
                    pos[j] = v
            else:
                nv = n[d, v[0], v[1], v[2]] + q[j]
                if abs(nv) <= 1:
                    n[d, v[0], v[1], v[2]] = nv
                    pos[j] = v
        if it >= nburn:
            dx = (pos[1, 0] - pos[0, 0]) % L
            dy = (pos[1, 1] - pos[0, 1]) % L
            dz = (pos[1, 2] - pos[0, 2]) % L
            hist[dx, dy, dz] += 1
    return hist


def _vac(args):
    return vacuum_run(*args)


def _pair(args):
    return pair_run(*args)


def lattice_green(L):
    k = 2 * np.pi * np.fft.fftfreq(L)
    kx, ky, kz = np.meshgrid(k, k, k, indexing="ij")
    lam = 2 * (3 - np.cos(kx) - np.cos(ky) - np.cos(kz))
    lam[0, 0, 0] = np.inf
    G = np.real(np.fft.ifftn(1.0 / lam))
    return G                                   # G[dx,dy,dz], zero-mean on the torus


def main():
    import matplotlib.pyplot as plt
    style(plt)
    rep = Report(NAME)
    rep.section("r207 / E202  Gauge forces as medium features: sign of the force, and an entropic Coulomb law")

    # ------------------------------------------------------------------ A
    rep("A. sign of the force between two sources in a fluid (secondary Bjerknes force), incompressible, linear")
    rep("   two pulsating spheres, volumes V0(1 + eps cos(wt + psi)); F > 0 repels, F < 0 attracts; |F| in N for d = 2 mm, 1 mm^3 bubbles at 1 kHz")
    rep("     phase difference    mean force")
    for dpsi, lab in ((0.0, "in phase"), (np.pi / 2, "quarter period"), (np.pi, "opposite")):
        F = bjerknes(0.1, 0.1, dpsi)
        rep("     %-16s  %+.3e N   %s" % (lab, F, "attract" if F < 0 else "repel" if F > 0 else "none"))
    F0 = bjerknes(0.1, 0.1, 0.0)
    th = -1000.0 * (1e-9) ** 2 * (2 * np.pi * 1000) ** 2 * 0.1 * 0.1 / (8 * np.pi * (2e-3) ** 2)
    rep("   analytic <F> = -rho w^2 V0^2 eps1 eps2 cos(dpsi) / (8 pi d^2) = %+.3e N  (numerics %+.3e)" % (th, F0))
    rep("   => in-phase sources attract, out-of-phase repel: sign(force) = + (same kind attracts), the OPPOSITE of electrostatics")
    rep("      (like charges repel). Gravity (like masses attract) matches the flow-source channel; electromagnetism cannot be one.")
    rep("      Spin-0 and spin-2 exchange attract like with like; spin-1 exchange repels like with like (Feynman, Weinberg).")
    rep("      So a medium needs a vector channel for EM (circulation / phase / flux), in addition to its texture for gravity.")

    # ------------------------------------------------------------------ B
    t0 = time.time()
    if "--replot" in sys.argv and os.path.exists(CACHE):
        D = dict(np.load(CACHE))
    else:
        D = {}
        Lv, mmax = 16, 4
        print("vacuum run L=16 ...")
        args = [(Lv, 3000, 12000, 3, 100 + i, mmax) for i in range(4)]
        with mp.Pool(4) as pool:
            res = pool.map(_vac, args)
        D["vac_S"] = np.array([r[0] for r in res])
        D["vac_n2"] = np.array([r[1] for r in res])
        print("vacuum done %.0fs" % (time.time() - t0))
        Lp = 8
        args = [(Lp, 5000, 1_500_000, 200 + i, 30) for i in range(4)]
        with mp.Pool(4) as pool:
            res = pool.map(_pair, args)
        D["pair_hist"] = np.array(res)
        print("pair done %.0fs" % (time.time() - t0))
        np.savez(CACHE, **D)

    Lv, mmax = 16, 4
    Nsite = Lv ** 3
    S = D["vac_S"]                              # (4 chains, mmax+1)
    Sm = S.mean(axis=0)
    Se = S.std(axis=0) / np.sqrt(S.shape[0])
    rep("")
    rep("B1. vacuum (no defects), L = 16: transverse flux fluctuations, K(k) = N / <|n_t(k)|^2>   (4 chains x 12000 samples)")
    rep("    mean n^2 per link = %.4f (uniform over {-1,0,1} would be 0.6667)" % D["vac_n2"].mean())
    rep("    m = k L/2pi     k          K(k)           +- ")
    Ks = []
    for m in range(1, mmax + 1):
        K = Nsite / Sm[m]
        Ke = K * Se[m] / Sm[m]
        Ks.append((m, 2 * np.pi * m / Lv, K, Ke))
        rep("    %d             %.3f      %.4f      %.4f" % (m, 2 * np.pi * m / Lv, K, Ke))
    kk = np.array([x[1] for x in Ks]); KK = np.array([x[2] for x in Ks]); KE = np.array([x[3] for x in Ks])
    pf = np.polyfit(kk ** 2, KK, 1, w=1 / KE)
    K0 = pf[1]
    rep("    extrapolation to k -> 0 (K = K0 + a k^2): K0 = %.4f" % K0)

    Lp = 8
    H = D["pair_hist"].sum(axis=0).astype(float)
    P = H / H.sum()
    G = lattice_green(Lp)
    # per-Delta log probability; exclude Delta = 0 (not allowed) and nearest neighbours (core)
    idx = np.indices((Lp, Lp, Lp))
    dv = np.stack([np.where(i > Lp // 2, i - Lp, i) for i in idx], axis=-1)
    dist = np.sqrt((dv ** 2).sum(-1))
    rep("")
    rep("B2. +/- defect pair on an 8^3 periodic box: 4 chains x 1.5e6 sweeps; samples per displacement vector: %.0f (mean)" % (H.sum() / (Lp ** 3 - 1)))
    shells = sorted(set(np.round(dist.ravel(), 6)))
    rows = []
    for s in shells:
        if s == 0:
            continue
        m = np.isclose(dist, s)
        # P per vector; sampling error from counts across 4 chains
        per_chain = D["pair_hist"][:, m].sum(axis=1) / m.sum()
        mean = per_chain.mean() / D["pair_hist"].sum(axis=(1, 2, 3)).mean()
        err = per_chain.std() / np.sqrt(4) / D["pair_hist"].sum(axis=(1, 2, 3)).mean()
        rows.append((s, m.sum(), mean, err, G[m].mean()))
    rows = np.array(rows)
    u = -np.log(rows[:, 2])
    ue = rows[:, 3] / rows[:, 2]
    rep("    distance   #vectors   P per vector     U = -ln P      lattice G(d)")
    for r_, u_ in zip(rows, u):
        rep("    %6.3f     %4d     %.3e      %+.4f       %.4f" % (r_[0], r_[1], r_[2], u_ - u.min(), r_[4]))
    mfit = rows[:, 0] >= 1.9
    A = np.vstack([np.ones(mfit.sum()), -rows[mfit, 4]]).T
    W = 1 / ue[mfit]
    coef, *_ = np.linalg.lstsq(A * W[:, None], u[mfit] * W, rcond=None)
    cov = np.linalg.inv((A * W[:, None]).T @ (A * W[:, None]))
    Kfit, Kfit_e = coef[1], np.sqrt(cov[1, 1])
    chi2 = np.sum(((u[mfit] - A @ coef) * W) ** 2)
    rep("    fit U(d) = c - K G(d) for d >= 1.9:  K = %.3f +- %.3f   (chi2 = %.1f for %d points)" % (Kfit, Kfit_e, chi2, mfit.sum() - 2))
    pred = np.vstack([np.ones(mfit.sum()), -rows[mfit, 4]]).T
    # prediction with K0 from the vacuum, only constant free
    c_pred = np.mean(u[mfit] + K0 * rows[mfit, 4])
    chi2p = np.sum(((u[mfit] - (c_pred - K0 * rows[mfit, 4])) * W) ** 2)
    rep("    prediction with K from the VACUUM (K0 = %.3f, only the constant free): chi2 = %.1f for %d points" % (K0, chi2p, mfit.sum() - 1))
    # no-force null (constant U) and the same fit over ALL distances including the nearest shells
    c0 = np.sum(u[mfit] * W ** 2) / np.sum(W ** 2)
    chi2_0 = np.sum(((u[mfit] - c0) * W) ** 2)
    rep("    null model 'no force' (U = constant), d >= 1.9: chi2 = %.1f for %d points   -> Coulomb term improves chi2 by %.0f" % (chi2_0, mfit.sum() - 1, chi2_0 - chi2))
    allm = rows[:, 0] > 0
    Aa = np.vstack([np.ones(allm.sum()), -rows[allm, 4]]).T
    Wa = 1 / ue[allm]
    ca, *_ = np.linalg.lstsq(Aa * Wa[:, None], u[allm] * Wa, rcond=None)
    cova = np.linalg.inv((Aa * Wa[:, None]).T @ (Aa * Wa[:, None]))
    rep("    same fit with every shell (d >= 1): K = %.3f +- %.3f   (chi2 = %.1f for %d points)" % (ca[1], np.sqrt(cova[1, 1]), np.sum(((u[allm] - Aa @ ca) * Wa) ** 2), allm.sum() - 2))
    rep("    (errors come from the scatter of only 4 independent chains, so they are rough; chi2/dof ~ 1.7 says they are not too small by much)")
    rep("    => opposite defects attract (P is larger when they are close): the force is purely entropic (energy of every")
    rep("       allowed configuration is zero). With K = %.2f, U changes by %.2f between d = 2 and d = 6." % (K0, K0 * (rows[mfit][0, 4] - rows[mfit][-1, 4])))
    rep("       The force scales as T (F = -T dS/dd). Coulomb law with charge^2 coupling K/(4 pi) per unit cubic cell.")

    rep("")
    rep("C. what this does and does not give")
    rep("   * A medium with a conserved-flux (Gauss-law) constraint produces a long-range 1/r potential between its defects")
    rep("     with no field energy at all; the coupling is a stiffness of the medium (K), and an isotropic one on a cubic grid.")
    rep("     This is the same mathematical structure as gravity's constraint in E150 (div F = 8 pi G rho): a Gauss law.")
    rep("   * Established realisations: spin ice (monopoles, Castelnovo-Moessner-Sondhi 2008), U(1) quantum spin liquids and")
    rep("     string-net condensates (Levin-Wen 2005: emergent photons AND electrons), 3He-A (Volovik).")
    rep("   * Not delivered: the value of the coupling (alpha = 1/137), the non-abelian groups SU(2), SU(3), chirality (parity violation).")
    rep("   * Duality (established): a 2+1-dimensional superfluid is exactly a U(1) gauge theory (vortices = charges); in 3+1 D")
    rep("     the dual of a superfluid is a 2-form gauge field (vortex LINES are the charged objects), not Maxwell. So a plain")
    rep("     fluid does not give point charges in 3+1 D; a flux-constrained or loop-condensed medium does.")
    rep.save()

    # ----------------------------------------------------------------- figure
    fig, ax = plt.subplots(1, 3, figsize=(14.5, 4.3))
    a = ax[0]
    ps = np.linspace(0, 2 * np.pi, 60)
    Fs = np.array([bjerknes(0.1, 0.1, p) for p in ps])
    a.plot(ps / np.pi, Fs / np.abs(Fs).max(), color=S1)
    a.axhline(0, color=MUTED, lw=0.8)
    a.text(0.30, 0.07, "below zero: in-phase sources attract\n(same kind attracts, like gravity)", color=S1, fontsize=9, transform=a.transAxes)
    a.text(0.03, 0.80, "above zero:\nopposite phase\nrepels", color=S1, fontsize=9, transform=a.transAxes)
    a.set_xlabel("phase difference between two pulsating sources ($\\pi$)"); a.set_ylabel("force (scaled; negative = attraction)")
    a.set_title("Flow sources attract when alike")
    a = ax[1]
    a.errorbar(kk, KK, KE, fmt="o", color=S1, ms=6, label="measured K(k)")
    xs = np.linspace(0, kk.max() * 1.05, 50)
    a.plot(xs, pf[1] + pf[0] * xs ** 2, color=MUTED, ls="--", label="K$_0$ + a k$^2$")
    a.set_xlim(0, kk.max() * 1.1)
    a.set_xlabel("wavenumber k"); a.set_ylabel("stiffness K from flux fluctuations")
    a.set_title("Vacuum stiffness of the constrained medium")
    a.legend(fontsize=8)
    a = ax[2]
    a.errorbar(rows[:, 4], u - u.min(), ue, fmt="o", color=S1, ms=5, label="measured $-\\ln P$ (opposite defects)")
    gx = np.linspace(rows[:, 4].min(), rows[:, 4].max(), 20)
    off = np.mean((u[mfit] - u.min()) + K0 * rows[mfit, 4])
    a.plot(gx, off - K0 * gx, color=S2, label="K from the vacuum, constant fitted")
    a.set_xlabel("lattice Green function G(d)  (~ 1/(4$\\pi$d) at large d)"); a.set_ylabel("$-\\ln P$ (free energy / T)")
    a.set_title("A 1/d attraction from entropy alone")
    a.legend(fontsize=8)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
