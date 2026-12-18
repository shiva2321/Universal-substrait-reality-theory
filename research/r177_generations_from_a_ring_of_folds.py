"""
r177 / E172 -- Can a QUANTUM ring of folds give the three generations' masses?

Setup (continues E70/E71). The hidden circle carries winding w = 6, so there are 3 walls
and 3 anti-walls, which repel each other to equal spacing (E71). A spin-1/2 wave of the
medium has one left-handed mode on each wall and one right-handed mode on each anti-wall
(Jackiw-Rebbi/Kaplan). Quantum tunnelling between neighbouring folds mixes them; a flux
(Aharonov-Bohm phase) theta through the hidden circle twists the boundary condition.
The 4D masses are the singular values of the lattice operator
    (D psi)_i = psi_{i+1} - psi_i + (1 - e^{-mu_i}) psi_i ,   psi_{N} = e^{i theta} psi_0
whose zero mode psi_{i+1} = e^{-mu_i} psi_i has an exact lattice index (sum mu_i = 0).

Parts
  A. Equal spacing (what E71's repulsion gives): 3 light masses for every theta.
     Exact sum rule from the Z3 symmetry: heaviest = sum of the other two.
  B. Test against the charged leptons (PDG 2024) and Koide's Q.
  C. What would it take? Least-uneven fold spacing that reproduces e, mu, tau (effective
     3x3 tunnelling model), then checked on the lattice.
  D. Count: number of light generations = w/2 (index theorem), for w = 2..10.

Run: python3 research/r177_generations_from_a_ring_of_folds.py   (about 20 s)
"""
import os
import sys
import warnings

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import m_e_MeV, m_mu_MeV, m_tau_MeV  # noqa: E402

warnings.filterwarnings("ignore", category=RuntimeWarning)
NAME = "r177_generations_from_a_ring_of_folds"
ME, MMU, MTAU = m_e_MeV[0], m_mu_MeV[0], m_tau_MeV[0]
DTAU = m_tau_MeV[1]


def lattice_masses(mu, theta, n=4):
    mu = np.asarray(mu, float) - np.mean(mu)
    N = mu.size
    D = np.diag(-np.exp(-mu)).astype(complex)        # -1 + (1 - e^-mu)
    D[np.arange(N - 1), np.arange(1, N)] = 1.0
    D[N - 1, 0] = np.exp(1j * theta)
    return np.sort(np.linalg.svd(D, compute_uv=False))[:n]


def cos_profile(N, M, w):
    y = np.arange(N)
    return M * np.cos(np.pi * w * (y + 0.5) / N)


def step_profile(gaps_sites, M, delta=1.0):
    """Folds at cumulative positions; sign alternates; tanh-smoothed over delta sites."""
    pos = np.r_[0, np.cumsum(gaps_sites)][:-1]
    N = int(round(np.sum(gaps_sites)))
    y = np.arange(N) + 0.5
    mu = np.empty(N)
    for i, yy in enumerate(y):
        d = (yy - pos) % N
        j = np.argmin(d)                        # last fold passed
        sgn = 1.0 if j % 2 == 0 else -1.0       # wall: - to +  ... alternating
        dist = min(d[j], N - d[(j + 1) % len(pos)] if True else 0)
        dn = ((pos[(j + 1) % len(pos)] - yy) % N)
        mu[i] = sgn * M * np.tanh(min(d[j], dn) / delta)
    return mu


def ring3(g, theta):
    t = np.exp(-np.asarray(g))
    A = np.array([[t[0], 0, t[5] * np.exp(1j * theta)], [t[1], t[2], 0], [0, t[3], t[4]]])
    return np.sort(np.linalg.svd(A, compute_uv=False))


def koide(m):
    m = np.asarray(m, float)
    return m.sum() / np.sqrt(m).sum() ** 2


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r177 / E172 -- three generations from a quantum ring of folds?")

    R.section("A. Evenly spaced folds (winding 6): masses vs flux theta")
    N, M = 300, 0.3
    mu = cos_profile(N, M, 6)
    thetas = np.linspace(0, 2 * np.pi, 121)
    ms = np.array([lattice_masses(mu, th) for th in thetas])
    light = ms[:, :3]
    rule = np.abs(light[:, 2] - light[:, 1] - light[:, 0]) / light[:, 2]
    R(f"  lattice N={N}, M={M}/site, fold spacing {N / 6:.0f} sites")
    R(f"  light masses (theta=0):   {light[0]}   next level {ms[0, 3]:.3e}")
    R(f"  light masses (theta=pi):  {light[60]}")
    R(f"  sum rule  m_heavy = m_1 + m_2  holds to max relative {rule.max():.1e} over 121 theta values")
    R("  (3x3 model: M = t (1 + e^{i(theta+2 pi k)/3}...) circulant -> |cos| triple with")
    R("   cos x - cos(x+60deg) + cos(x+120deg) = 0: one mass is always the sum of the other two)")
    R("  gap to the 4th level: factor " + f"{ms[0, 3] / light[0, 2]:.1e}" + " -> exactly 3 light states")

    R.section("B. Test against the charged leptons")
    pred_tau = ME + MMU
    R(f"  sum rule predicts m_tau = m_e + m_mu = {pred_tau:.4f} MeV;  measured {MTAU} +- {DTAU}")
    R(f"  miss = {(pred_tau - MTAU) / DTAU:.0f} sigma -> RULED OUT (any theta, any spacing scale)")
    Q = np.array([koide(l) for l in light[1:]])
    Ql = koide([ME, MMU, MTAU])
    R(f"  Koide Q = sum m / (sum sqrt m)^2 for the ring: range {Q.min():.4f} .. {Q.max():.4f} over theta")
    R(f"  leptons: Q = {Ql:.6f} (2/3 = {2 / 3:.6f}); the even ring can never reach it")
    R("  -> the evenly spaced quantum ring gives 3 generations but the wrong mass pattern:")
    R("     two of the three are always close (degenerate at theta=0 and pi), the leptons are not.")

    R.section("C. What it would take: least-uneven spacing that gives e, mu, tau")
    target = np.log([ME / MTAU, MMU / MTAU])

    def solve(theta_fixed):
        rng = np.random.default_rng(1)
        best = None
        if theta_fixed is None:
            unpack = lambda p: (p[:6], p[6])
        else:
            unpack = lambda p: (p, theta_fixed)

        def resid(p):
            sv = ring3(*unpack(p))
            return np.log(np.maximum(sv[:2], 1e-300) / sv[2]) - target
        for _ in range(300):
            p0 = rng.normal(10, 2, 6)
            if theta_fixed is None:
                p0 = np.r_[p0, rng.uniform(0, 2 * np.pi)]
            r = minimize(lambda p: np.var(unpack(p)[0]), p0, constraints=[{"type": "eq", "fun": resid}],
                         method="SLSQP", options={"maxiter": 500, "ftol": 1e-12})
            if r.success and np.abs(resid(r.x)).max() < 1e-6 and (best is None or r.fun < best.fun):
                best = r
        g, th = unpack(best.x)
        return np.array(g), th % (2 * np.pi)

    def sensitivity(g, th):
        base = np.log(ring3(g, th))
        out = []
        for j in range(6):
            gg = g.copy()
            gg[j] += 1e-4
            out.append((np.log(ring3(gg, th)) - base) / 1e-4)
        return np.abs(np.array(out)[:, 0]).max()

    R("  effective model: hoppings t_j = e^{-M g_j} around the ring of 6 gaps g_j (units 1/M), flux theta.")
    R("  Minimise the spread of the gaps subject to m_e/m_tau and m_mu/m_tau exact (300 random starts).")
    R("  Tuning measure: max_j |d ln m_e / d g_j| (O(1) = natural; >> 1 = a cancellation).")
    sols = {}
    for tag, thf in (("free flux", None), ("flux fixed pi/2", np.pi / 2)):
        g, th = solve(thf)
        dg = g - g.mean()
        sols[tag] = (g, th, dg)
        R(f"  [{tag}] theta = {th:.4f}; gap deviations {np.round(dg, 2)} /M; rms {dg.std():.2f}/M,"
          f" largest {np.abs(dg).max():.2f}/M; tuning {sensitivity(g, th):.1f}")
    R("  The free-flux optimum sits at theta = pi, where an exact massless state exists; its electron")
    R("  is light only through a cancellation (tuning ~44). The pi/2 solution has no cancellation")
    R("  (tuning ~0.7) and needs gaps uneven by up to ~3.8 decay lengths.")
    R("  only gap DIFFERENCES matter for the ratios; the mean gap sets the overall scale.")
    g, th, dg = sols["flux fixed pi/2"]
    R(f"  with the electron/Planck scale the mean gap is ~50/M, so the folds must sit up to"
      f" {100 * np.abs(dg).max() / 50:.0f}% off even spacing")
    Ml = 0.25
    gs = np.round((g - g.min() + 8.0) / Ml).astype(int)       # shift mean; ratios unaffected
    sl = lattice_masses(step_profile(gs, Ml), th)
    R(f"  lattice check of the pi/2 solution (M={Ml}/site, gaps {gs.tolist()} sites):")
    R(f"     m/m_3 = {np.array2string(sl[:3] / sl[2], precision=5)};  target "
      f"{np.array2string(np.array([ME / MTAU, MMU / MTAU, 1]), precision=5)}")
    R(f"     m_mu/m_e lattice {sl[1] / sl[0]:.0f} vs 206.77;  m_tau/m_mu {sl[2] / sl[1]:.1f} vs 16.82")
    R("     (agrees to ~30%: gaps rounded to whole sites, smooth walls change the prefactors)")
    R("  -> possible, but it needs 6 fold positions + 1 flux = 7 medium inputs for 2 ratios and a")
    R("     scale; and something must hold the folds UNEVEN against their mutual repulsion (E71).")
    R("     No prediction; the 'why' moves to what pins the folds.")

    R.section("D. How many light generations? = half the winding (index)")
    counts = []
    for w in (2, 4, 6, 8, 10):
        s = lattice_masses(cos_profile(60 * w, 0.3, w), 1.0, n=w)
        nl = int(np.sum(s < 1e-2 * s.max()))
        counts.append((w, nl))
        R(f"  winding {w:2d}: light states {nl} (largest light {s[nl - 1]:.1e}, next {s[nl] if nl < len(s) else np.nan:.1e})")
    R("  -> three generations <=> winding 6. The count is topological (protected) but chosen,")
    R("     not derived: nothing here prefers 6 over 2 or 10.")

    # figure
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    a = ax[0]
    for k, col in zip(range(3), (S1, S2, S3)):
        a.plot(thetas, light[:, k] / light[:, 2].max(), color=col, label=f"light state {k + 1}")
    a.set_xlabel("flux through hidden circle, theta (rad)")
    a.set_ylabel("mass / largest light mass")
    a.set_title("A. Even ring: 3 light states; heaviest = sum of others")
    a.legend(loc="center right")
    a = ax[1]
    labels = ["e", "mu", "tau"]
    lept = np.array([ME, MMU, MTAU]) / MTAU
    a.semilogy([0, 1, 2], lept, "o", color=S2, ms=8, label="leptons (PDG)")
    for th_i, mk in ((15, "s"), (60, "^")):
        a.semilogy([0, 1, 2], light[th_i] / light[th_i, 2], mk + "--", color=S1, ms=7,
                   label=f"even ring, theta={thetas[th_i]:.2f}")
    a.semilogy([0, 1, 2], sl[:3] / sl[2], "D:", color=S3, ms=6, label="uneven ring (7 inputs), lattice")
    a.set_xticks([0, 1, 2], labels)
    a.set_ylabel("mass / heaviest")
    a.set_title("B-C. Even ring misses the lepton pattern")
    a.legend(loc="lower right", fontsize=8)
    a = ax[2]
    a.bar(range(6), dg, color=S1)
    a.axhline(0, color=MUTED, lw=1)
    a.set_xticks(range(6), [f"gap {i + 1}" for i in range(6)])
    a.set_ylabel("gap - mean gap (units of 1/M)")
    a.set_title("C. Least-uneven fold spacing for e, mu, tau (flux pi/2)")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    R.save()


if __name__ == "__main__":
    main()
