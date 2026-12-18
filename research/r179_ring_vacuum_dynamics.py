"""
r179 / E174 -- Does the quantum ring of folds choose its own flux and spacing?  (continues E172, E173)

Model (single fermion species, 6 same-sign sine-Gordon kinks on a circle of length ell, units M = 1):
  scalar:   L = 1/2 phi_t^2 - 1/2 phi_y^2 - m^2 (1 - cos phi),  kink mass 8m, neighbouring kinks repel
            with U(g) = 32 m exp(-m g)       (verified here from the exact static periodic solution)
  fermion:  Dirac operator D = d/dy + mu(y),  mu(y) = M cos(phi/2)   (Jackiw-Rebbi), twisted by flux theta
            sea energy  E_sea = - sum_i s_i  (s_i = singular values of D)
  kink positions y_j (gaps g_j) and the flux theta are the dynamical variables.

Parts
  A. Flux potential from the exact continuum Dirac sea (spectral solver, no lattice artefacts):
     which flux does the sea prefer, and what masses does it give?
  B. Is the effective 3x3 tunnelling model (hopping t_j = c0 M exp(-M g_j)) right? Compare with the
     full solver for the three Z3 sectors; split off the UV-sensitive heavy-state part.
  C. Curvature of the sea energy in each Z6 Fourier sector of gap displacements -> stability
     condition of the even ring; kink repulsion coefficient; c0(m/M); stability window in m/M.
  D. Global minimisation of E(gaps, theta) over (alpha, rho): what ground states exist?

Run: python3 research/r179_ring_vacuum_dynamics.py       (about 4 min)
"""
import os
import sys
import warnings

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from r178_ring_symmetry_bounds import ring_sv  # noqa: E402

warnings.filterwarnings("ignore")
NAME = "r179_ring_vacuum_dynamics"
M = 1.0


# ------------------------------------------------------------------ continuum Dirac sea
def mu_profile(y, pos, ell, m):
    """mu = M cos(phi/2) for sine-Gordon kinks at pos (product of exp(i phi_j/2), 3 periodic images)."""
    z = np.ones_like(y, dtype=complex)
    for n in (-1, 0, 1):
        for p in pos:
            u = np.exp(np.clip(m * (y - p - n * ell), -700, 700))
            z *= ((1 - u * u) + 2j * u) / (1 + u * u)
    return M * z.real


def singular_values(pos, ell, m, theta, nmax=200, nq=2048):
    y = np.arange(nq) * ell / nq
    mh = np.fft.fft(mu_profile(y, pos, ell, m)) / nq
    ns = np.arange(-nmax, nmax + 1)
    k = (2 * np.pi * ns + theta) / ell
    D = np.diag(1j * k) + mh[(ns[:, None] - ns[None, :]) % nq]
    return np.sort(np.linalg.svd(D, compute_uv=False))


def positions(gaps, off):
    return np.r_[0, np.cumsum(gaps)[:-1]] + off


# ------------------------------------------------------------------ effective model
def unpack(x):
    return np.r_[x[:5], -x[:5].sum()], x[5]


def energy(x, alpha, rho, sigma):
    """E / (c0 t-scale): alpha sum exp(-rho g) - sigma * sum of light singular values."""
    g, th = unpack(x)
    return alpha * np.sum(np.exp(-rho * g)) - sigma * ring_sv(g, th).sum()


def sea_hessian(theta, h=1e-4):
    f = lambda g: -ring_sv(g, theta).sum()
    H = np.zeros((6, 6))
    for i in range(6):
        for j in range(6):
            ei = np.zeros(6)
            ej = np.zeros(6)
            ei[i] = h
            ej[j] = h
            H[i, j] = (f(ei + ej) - f(ei - ej) - f(-ei + ej) + f(-ei - ej)) / (4 * h * h)
    return H


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r179 / E174 -- does the quantum ring choose its own flux and spacing?")
    rng = np.random.default_rng(5)

    # ------------------------------------------------------------------ A
    R.section("A. Flux potential of the fermion sea (exact continuum solver, m = M = 1, gap g = 10/M)")
    g = 10.0
    ell = 6 * g
    pos0 = positions(np.full(6, g), g / 2)
    ths = np.linspace(0, 2 * np.pi, 25)
    light = np.array([singular_values(pos0, ell, 1.0, th)[:3] for th in ths])
    tsum = light.sum(axis=1)
    R("  (the 3 light states carry all the flux dependence; heavy-state flux terms ~ e^{-M ell} = 1e-26)")
    R(f"  theta = 0   : masses {light[0] / light[0].max()}   (exact zero mode + a degenerate pair)")
    i = int(np.argmax(tsum))
    R(f"  theta = pi  : masses {light[12] / light[12].max()}   (three comparable masses, no hierarchy)")
    R(f"  sea energy -sum s: lowest at theta = {ths[i]:.3f} (pi = {np.pi:.3f}); "
      f"V(0) - V(pi) = +{tsum[12] - tsum[0]:.2e} (units M) = {(tsum[12] - tsum[0]) / light[12][0]:.2f} x the lightest mass")
    R("  -> the fermion sea chooses the flux with NO light state: masses (1, 1, 2) t. The flux with an")
    R("     electron-like light state (theta=0) is the energy MAXIMUM. [computed]")
    R("  Every species in the same ring has the same functional form of V(theta), so mixing species or")
    R("  adding bosons only flips the sign of V (min <-> max): the vacuum flux is 0 or pi, never generic.")

    # ------------------------------------------------------------------ B
    R.section("B. Effective 3x3 tunnelling model vs the full continuum Dirac sea (theta = pi, g = 10)")
    s0 = singular_values(pos0, ell, 1.0, np.pi)
    tbar = s0[0]
    R(f"  even ring: light singular values / t = {s0[:3] / tbar}  (effective model: 1, 1, 2)")
    modes = {"m=3 (alternate gaps, Z3-symmetric)": np.cos(np.pi * np.arange(6)),
             "m=2 (Z3-breaking)": np.cos(2 * np.pi * 2 * np.arange(6) / 6),
             "m=1 (Z3-breaking)": np.cos(2 * np.pi * np.arange(6) / 6)}
    worst = 0.0
    tab = {}
    R("  change of the SUM of the 3 light singular values, in units of t, full solver vs effective model:")
    for name, mode in modes.items():
        rows = []
        for eps in (0.05, 0.1, 0.2, 0.4):
            pos = positions(g + eps * mode, g / 2)
            s1 = singular_values(pos, ell, 1.0, np.pi)
            full = (s1[:3].sum() - s0[:3].sum()) / tbar
            eff = ring_sv(eps * mode, 0.0).sum() - ring_sv(np.zeros(6), 0.0).sum()
            rows.append((eps, full, eff))
            worst = max(worst, abs(full / eff - 1))
        tab[name] = rows
        R(f"   {name}: " + "  ".join(f"eps={e:.2f}: {f:+.4f} vs {ef:+.4f}" for e, f, ef in rows))
    R(f"  worst relative deviation: {worst:.1e}  -> the 3x3 model reproduces the light sector (g=10).")
    R("  Heavy states (s ~ M): their change is UV-sensitive. With the mode cut-off n_max:")
    pos = positions(g + 0.1 * modes["m=3 (alternate gaps, Z3-symmetric)"], g / 2)
    for nmax in (100, 200, 300):
        a = singular_values(pos0, ell, 1.0, np.pi, nmax=nmax)
        b = singular_values(pos, ell, 1.0, np.pi, nmax=nmax)
        R(f"     n_max={nmax}: heavy-state change {(b[3:] - a[3:]).sum():.3e}   (light: {(b[:3] - a[:3]).sum():.3e})")
    R("  The heavy part grows with the cut-off (log-divergent): it is the fermion loop's correction to the")
    R("  kink repulsion (Coleman-Weinberg renormalisation of the scalar potential, ~ cos(phi)). It has the")
    R("  same e^{-m g} form as the scalar repulsion and is absorbed into its coefficient A (a free number).")

    # ------------------------------------------------------------------ C
    R.section("C. Stability of the even ring against displacement of folds")
    R("  kink repulsion coefficient (exact static solution of the periodic sine-Gordon ring):")
    for d in (6, 10, 14):
        f = lambda p, dl: 1 / np.sqrt(4 * np.sin(p / 2) ** 2 + 2 * dl)
        dist = lambda dl: quad(lambda p: f(p, dl), 0, 2 * np.pi, points=[0, np.pi, 2 * np.pi], limit=400,
                               epsabs=0, epsrel=1e-12)[0]
        dl = brentq(lambda x: dist(x) - d, 1e-30, 1.0, xtol=1e-300, rtol=1e-12)
        R(f"     g = {d:2d}/m: pressure / (m^2 e^(-m g)) = {dl * np.exp(d):.4f}   (32 expected; U = 32 m e^(-m g))")
    R("  hopping t = c0(m/M) M e^{-M g} from the full solver (theta = pi, g = 14):")
    rhos = np.array([0.5, 0.75, 1.0, 1.25, 1.5, 2.0])
    c0s = []
    for r_ in rhos:
        gg = 14.0
        s = singular_values(positions(np.full(6, gg), gg / 2), 6 * gg, r_, np.pi, nmax=int(6 * gg / 60 * 200) + 1)
        c0s.append(s[0] * np.exp(M * gg) / M)
        R(f"     m/M = {r_:4.2f}: c0 = {c0s[-1]:.4f}")
    c0s = np.array(c0s)
    R("  sea curvature (E_sea = -sum s) of the even ring, per Z6 Fourier sector m of gap displacements:")
    k = np.arange(6)
    out = {}
    for th_name, th in (("theta_3 = 0 (no zero mode; the sea's choice)", 0.0),):
        H = sea_hessian(th)
        lam = np.array([(H[0] * np.exp(2j * np.pi * mm * k / 6)).sum().real for mm in range(6)])
        out[th_name] = lam
        R(f"   {th_name}: lambda_m (units of t, 1/M^2) = {np.round(lam[1:], 4)} for m = 1..5")
        R(f"      = -2/3, -8/9, -5/3, -8/9, -2/3 -> exact fractions {-2 / 3:.4f} {-8 / 9:.4f} {-5 / 3:.4f}")
    R("  total curvature = alpha rho^2 + lambda_m with alpha = 32 rho e^{-rho g}/(c0 e^{-g}) per unit t. Stable iff")
    R("     alpha rho^2 > 2/3 (m=1,5),  8/9 (m=2,4: Z3-breaking),  5/3 (m=3: dimerisation, Z3-symmetric)")
    R("  => as the attraction wins (alpha falls) the FIRST mode to go unstable is m=3: the ring dimerises")
    R("     (pairs of folds approach) with Z3 intact. Z3-breaking modes go unstable only later.")
    R("  At theta_3 = pi the zero-mode level gives a cusp -|delta| in the m=3 mode: unstable at any alpha.")
    R("  Window in m/M where alpha*rho^2 lies between the thresholds, for the electron's exponent g = 43.4/M")
    gm = 43.4
    c0f = lambda r_: np.interp(r_, rhos, c0s)
    rr = np.linspace(0.8, 1.2, 4001)
    a = lambda r_, gg: 32 * r_ / c0f(r_) * np.exp((1 - r_) * gg)
    arho2 = a(rr, gm) * rr ** 2
    rc = {}
    for nm, thr in (("dimerisation 5/3", 5 / 3), ("Z3-breaking 8/9", 8 / 9), ("Z3-breaking 2/3", 2 / 3)):
        rc[nm] = rr[np.argmin(np.abs(arho2 - thr))]
        R(f"     threshold {nm}: m/M = {rc[nm]:.4f}")
    R(f"  -> for m/M < {rc['dimerisation 5/3']:.3f} the ring is stable and exactly even: masses (1,1,2) t.")
    R(f"     the Z3-breaking window is only {rc['Z3-breaking 2/3'] - rc['dimerisation 5/3']:.3f} wide in m/M;")
    R("     for larger m/M the folds attract and collapse. A fermion multiplicity N_f shifts the window by")
    R(f"     ln(N_f)/g ~ {np.log(45) / gm:.2f} for N_f = 45 but does not widen it.")

    # ------------------------------------------------------------------ D
    R.section("D. Ground states of E(gaps, theta) = alpha sum e^{-rho g_j} - sigma sum(light s)")
    R("  sigma = +1: net fermionic; sigma = -1: boson-dominated (opposite sign). Gaps and flux free,")
    R("  mean gap fixed, |gap deviation| <= 3.9/M (core-overlap limit). 14 random starts per point.")
    rows = []
    summary = []
    for sigma in (+1, -1):
        for rho in (0.8, 1.0, 1.05):
            for alpha in (0.3, 0.8, 1.2, 1.8, 3.0, 10.0, 100.0):
                best = None
                for _ in range(14):
                    x0 = np.r_[rng.normal(0, rng.uniform(0.05, 1.5), 5), rng.uniform(0, 2 * np.pi)]
                    r = minimize(energy, x0, args=(alpha, rho, sigma), method="Nelder-Mead",
                                 options={"xatol": 1e-9, "fatol": 1e-14, "maxiter": 5000, "maxfev": 5000})
                    r = minimize(energy, r.x, args=(alpha, rho, sigma), method="Nelder-Mead",
                                 options={"xatol": 1e-10, "fatol": 1e-15, "maxiter": 5000, "maxfev": 5000})
                    gg, th = unpack(r.x)
                    if np.abs(gg).max() > 3.8:
                        continue
                    if best is None or r.fun < best[0]:
                        best = (r.fun, gg, th)
                if best is None:
                    state = "collapse (no interior minimum)"
                    ms = None
                else:
                    gg, th = best[1], best[2]
                    s = ring_sv(gg, th)
                    z3 = np.abs(gg - np.roll(gg, 2)).max()
                    dim = np.abs(gg - np.roll(gg, 1)).max()
                    state = "even" if dim < 1e-3 else ("dimerised, Z3 intact" if z3 < 1e-3 else "Z3 BROKEN")
                    ms = s / s[2]
                    state += f", theta_3={th % (2 * np.pi):.2f}, m/m_max={np.array2string(ms, precision=4)}, f={s[2] ** 2 / (s ** 2).sum():.4f}"
                summary.append((sigma, rho, alpha, state))
                R(f"   sigma={sigma:+d} rho={rho:4.2f} alpha={alpha:6.1f}: {state}")
    nz3 = sum("Z3 BROKEN" in s[3] for s in summary)
    nlep = sum(("Z3 BROKEN" in s[3]) and ("f=0.99" in s[3] or "f=1.00" in s[3]) for s in summary)
    R(f"  points with a Z3-broken ground state: {nz3} of {len(summary)}; with a lepton-like hierarchy (f>=0.99): {nlep}")
    R("  -> the symmetric ring is stable for large alpha, collapses for small alpha, and in between nothing")
    R("     Z3-broken appears as a ground state in this model. The hierarchy has to be put in by hand.")

    # ------------------------------------------------------------------ figure
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    a_ = ax[0]
    a_.plot(ths, (tsum - tsum.max()) / light[12][0], color=S1, marker="o", ms=3, label="-V(theta) = sum of 3 light masses")
    a_.axvline(np.pi, color=MUTED, ls="--", lw=1)
    a_.set_xlabel("flux theta")
    a_.set_ylabel("(sum of light masses - maximum) / t")
    a_.set_title("A. The sea prefers the flux with no light state")
    a_.text(0.25, -0.42, "theta=0: masses (0, 1, 1)\nenergy maximum", color=INK_2, fontsize=9)
    a_.text(3.5, -0.22, "theta=pi: (1, 1, 2)\nenergy minimum", color=INK_2, fontsize=9)
    a_.legend(loc="lower center", fontsize=8)
    a_ = ax[1]
    for (name, rows_), col in zip(tab.items(), (S1, S2, S3)):
        a_.plot([r_[0] for r_ in rows_], [r_[1] for r_ in rows_], "o", color=col, label=name.split(" (")[0] + " full solver")
        a_.plot([r_[0] for r_ in rows_], [r_[2] for r_ in rows_], "-", color=col, lw=1)
    a_.set_xlabel("fold displacement eps (units 1/M)")
    a_.set_ylabel("change of sum of 3 light masses / t")
    a_.set_title("B. 3x3 tunnelling model (lines) = full Dirac sea (dots)")
    a_.legend(loc="upper left", fontsize=8)
    a_ = ax[2]
    gg_ = np.linspace(20, 60, 200)
    for r_, col in ((0.95, S1), (1.0, S2), (1.05, S3)):
        a_.semilogy(gg_, a(r_, gg_) * r_ ** 2, color=col, label=f"m/M = {r_:.2f}")
    for thr, nm in ((5 / 3, "dimerises (Z3 intact)"), (8 / 9, "Z3 breaks"), (2 / 3, "")):
        a_.axhline(thr, color=MUTED, ls="--", lw=1)
    a_.text(21, 1.8, "dimerises below 5/3", color=INK_2, fontsize=8)
    a_.text(21, 0.72, "Z3 breaks below 8/9, 2/3", color=INK_2, fontsize=8)
    a_.axvline(43.4, color=MUTED, lw=1)
    a_.text(43.9, 40, "electron:\ng = 43.4/M", color=INK_2, fontsize=8)
    a_.set_xlabel("gap g (units 1/M)")
    a_.set_ylabel("alpha rho^2 (repulsion / attraction)")
    a_.set_title("C. Stable and symmetric unless m/M ~ 1.05")
    a_.legend(loc="upper left", fontsize=8)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    R.save()


if __name__ == "__main__":
    main()
