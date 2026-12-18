"""
r167 - The quantum leak: interactions turn grain-scale differences into speed differences.   (E160, part C)

r165 shows that, on geometry-consistent cells, every form field (scalar waves, light) has EXACTLY the same long-wave
speed at tree level.  r166 shows that matter made of those waves then shrinks and ticks slower by exactly gamma, so
classical moving observers cannot see the medium, up to (a/size)^2.  Does this survive QUANTUM interactions?

Collins, Perez, Sudarsky, Urrutia & Vucetich (PRL 93, 191301, 2004) argued: no.  If the substrate cuts off momenta in
its own rest frame (a regulator f(|k|/Lambda) acting on SPATIAL momentum only), a one-loop self-energy produces a
speed difference
          xi = g^2/(6 pi^2) [1 + 2 Int_0^inf x f'(x)^2 dx]          (their eq. A.2)
that does NOT shrink as Lambda -> infinity.
Our own normalisation (Gamma = 1/2 phi [p^2 + Sigma(p)] phi, L_int = g phi psibar psi):  c^2 = (1+Z_space)/(1+Z_time), so
          delta c / c = (Z_space - Z_time)/2,   and we find |Z_space - Z_time| = (g^2/(12 pi^2)) [1 + 2 I_f]
i.e. delta c / c = g^2 (1 + 2 I_f) / (24 pi^2).  Same Lambda-independence and same shape factor as Collins et al.;
the overall factor differs by convention (we use ours, which is the smaller and therefore conservative).

Here:
  (1) An independent numerical check of that statement in Euclidean Yukawa theory (massless scalar, fermion mass M,
      both fermion propagators multiplied by f(|k|/Lambda)), for four cutoff shapes and Lambda/M = 30 ... 1000.
      We compute Z_space - Z_time, the difference of the p_space^2 and p_time^2 coefficients of the self-energy.
  (2) The theorem-like consequence: since Int x f'^2 >= 0, xi >= g^2/(6 pi^2) for EVERY spatial cutoff shape.
      No choice of cell shape or smoothing can remove the leak.
  (3) A bounds table: what a spatial (rest-frame) substrate predicts, and what experiments allow.

Outputs: results/r167_quantum_leak_and_bounds.txt, figures/r167_quantum_leak_and_bounds_overview.png.  ~1-2 min.
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import integrate

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import ALPHA, INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r167_quantum_leak_and_bounds"
R = Report(NAME)

# cutoff shapes f(x), f'(x), f''(x)  and the exact Int_0^inf x f'(x)^2 dx
SHAPES = {
    "Gaussian exp(-x^2)": (lambda x: np.exp(-x * x), lambda x: -2 * x * np.exp(-x * x),
                           lambda x: (4 * x * x - 2) * np.exp(-x * x), 0.5),
    "exp(-x^4)": (lambda x: np.exp(-x ** 4), lambda x: -4 * x ** 3 * np.exp(-x ** 4),
                  lambda x: (16 * x ** 6 - 12 * x * x) * np.exp(-x ** 4), 1.0),
    "1/(1+x^2)^2": (lambda x: (1 + x * x) ** -2, lambda x: -4 * x * (1 + x * x) ** -3,
                    lambda x: (-4 * (1 + x * x) + 24 * x * x) * (1 + x * x) ** -4, None),
    "exp(-x^8)": (lambda x: np.exp(-x ** 8), lambda x: -8 * x ** 7 * np.exp(-x ** 8),
                  lambda x: (64 * x ** 14 - 56 * x ** 6) * np.exp(-x ** 8), None),
}


def I_shape(fp):
    return integrate.quad(lambda x: x * fp(x) ** 2, 0, np.inf, limit=400)[0]


def z_difference(shape, Lam, M=1.0, nk0=300, nr=300, nc=24):
    """(Z_space - Z_time)/g^2 for the Euclidean Yukawa fermion loop, both propagators regulated by f(|k_vec|/Lam).
       Sigma(p) = -4 g^2 Int d^4k/(2pi)^4 f(k) f(k+p) (M^2 - k.(k+p)) / (D(k) D(k+p)),  D = k^2 + M^2."""
    f, fp, fpp, _ = SHAPES[shape]
    # k0 >= 0 (integrand even in k0, factor 2 below) on log-spaced Gauss-Legendre pieces resolving k0 ~ M and k0 ~ Lam
    e0 = np.unique(np.r_[0, np.geomspace(1e-3 * M, 300 * Lam, 48)])
    xg, wg = np.polynomial.legendre.leggauss(max(4, nk0 // 48 + 4))
    k0 = np.concatenate([0.5 * (b - a) * xg + 0.5 * (b + a) for a, b in zip(e0[:-1], e0[1:])])
    wk0 = 2 * np.concatenate([0.5 * (b - a) * wg for a, b in zip(e0[:-1], e0[1:])])
    rmax = {"Gaussian exp(-x^2)": 7, "exp(-x^4)": 3, "exp(-x^8)": 2, "1/(1+x^2)^2": 200}[shape] * Lam
    # r grid: log-spaced Gauss-Legendre pieces to resolve both r ~ M and r ~ Lam
    edges = np.unique(np.r_[0, np.geomspace(1e-3 * M, rmax, 40)])
    xr, wr = np.polynomial.legendre.leggauss(nr // 40 + 4)
    r = np.concatenate([0.5 * (b - a) * xr + 0.5 * (b + a) for a, b in zip(edges[:-1], edges[1:])])
    w_r = np.concatenate([0.5 * (b - a) * wr for a, b in zip(edges[:-1], edges[1:])])
    c, wc = np.polynomial.legendre.leggauss(nc)          # cos(theta) of k_vec relative to the space direction p
    K0, Rr, C = np.meshgrid(k0, r, c, indexing="ij")
    W = wk0[:, None, None] * (w_r * r * r)[None, :, None] * wc[None, None, :] * 2 * np.pi
    k1 = Rr * C
    k2 = K0 * K0 + Rr * Rr
    D = k2 + M * M
    N0 = M * M - k2
    x = Rr / Lam
    F, Fp, Fpp = f(x), fp(x) / Lam, fpp(x) / Lam ** 2
    # time direction: only the denominators depend on p
    c_time = (-N0 / D ** 2 + 4 * N0 * K0 ** 2 / D ** 3 + 2 * K0 ** 2 / D ** 2) / D * F * F
    # space direction: denominators and the regulator of the second propagator
    A0 = N0 / D ** 2
    A1 = (-k1 / D - 2 * N0 * k1 / D ** 2) / D
    A2 = (-N0 / D ** 2 + 4 * N0 * k1 ** 2 / D ** 3 + 2 * k1 ** 2 / D ** 2) / D
    F1 = Fp * k1 / Rr
    F2 = Fp * (1 - k1 ** 2 / Rr ** 2) / (2 * Rr) + 0.5 * Fpp * k1 ** 2 / Rr ** 2
    c_space = F * (F * A2 + A1 * F1 + A0 * F2)
    dz = -4 * np.sum(W * (c_space - c_time)) / (2 * np.pi) ** 4
    return dz


def main():
    style(plt)
    R.section("r167  (1) Independent check of the Collins et al. leak: one fermion loop, cutoff on spatial momentum only")
    R("Quantity: (Z_space - Z_time)/g^2 = difference of the p_x^2 and p_0^2 coefficients of the scalar self-energy.")
    R("Lorentz invariance would make it exactly 0.  Collins et al. predict |.| = (1/(6 pi^2)) [1 + 2 I_f],  I_f = Int x f'(x)^2 dx,")
    R("independent of Lambda.  We report ratio = computed / [(1+2I_f)/(6 pi^2)]; a constant ratio confirms their shape law and")
    R("Lambda-independence.  (A constant of -1/2 is a normalisation/sign convention, see the docstring.)")
    lams = [30, 100, 300, 1000]
    table = {}
    for shp in SHAPES:
        I = SHAPES[shp][3] if SHAPES[shp][3] is not None else I_shape(SHAPES[shp][1])
        pred = (1 + 2 * I) / (6 * np.pi ** 2)
        vals = [z_difference(shp, L) for L in lams]
        table[shp] = (I, pred, vals)
        R(f"  {shp:20s} I_f = {I:.4f}  prediction {pred:.5f} | computed at Lambda/M = " +
          ", ".join(f"{L}: {v:+.5f}" for L, v in zip(lams, vals)) + "   ratios: " + ", ".join(f"{v/pred:+.4f}" for v in vals))
    R("")
    R("Reading: the computed difference does not shrink as Lambda grows (Lambda = 30 -> 1000 M), and its dependence on the")
    R("cutoff shape follows 1 + 2 I_f.  The leak is a property of having a preferred frame for the cutoff, not of its size.")

    R.section("(2) Lower bound for ANY spatial cutoff shape")
    R("Because I_f = Int x f'(x)^2 dx >= 0 for every shape (with f(0)=1, f(inf)=0):   |delta c / c| >= g^2 / (24 pi^2).")
    e2 = 4 * np.pi * ALPHA
    R(f"Electromagnetic-size coupling g^2 = e^2 = 4 pi alpha = {e2:.5f} (Yukawa stand-in for QED, order of magnitude):")
    R(f"      |delta c / c| >= {e2/(24*np.pi**2):.2e}   (= alpha / (6 pi))")
    R(f"Strong coupling at 2 GeV (alpha_s ~ 0.30): |delta c / c| >= {4*np.pi*0.30/(24*np.pi**2):.2e}")
    R("Gravity (the substrate itself couples to everything with strength E^2/E_Pl^2 at energy E): negligible at lab energies, but the")
    R("Standard-Model loops above are enough.")

    R.section("(3) Spatial rest-frame substrate: predictions vs. measurements")
    beta, a_lP = 0.05, 3.2      # beta: order of the measured r165 dispersion coefficient (see r165 results); a from Jacobson G (E59)
    EQG2 = 1 / (a_lP * np.sqrt(beta))
    rows = [
        ("tree-level species speed difference (k -> 0)", "0 exactly (r165 Hodge identities)", "< 1e-23 (Coleman-Glashow)", "passes"),
        ("rods / clocks leftovers for an electron moving at 370 km/s", f"~ (a/lambda_C)^2 v^2/c^2 ~ {(a_lP*1.616e-35/3.86e-13)**2*1.52e-6:.0e}",
         "Michelson-Morley 1e-18 (Nagel 2015)", "passes"),
        ("quadratic dispersion of light (E_QG,2)", f"~ {EQG2:.1f} E_Pl (beta ~ 0.05, a = 3.2 lP)", "> 6e-8 E_Pl (LHAASO GRB 221009A)", "passes by ~1e7"),
        ("photon vs matter speed from one loop (kappa_tr-like)", f">= alpha/(6 pi) = {ALPHA/(6*np.pi):.1e}", "< 6e-20 (Auger, Klinkhamer-Schreck 2008)",
         f"fails by {ALPHA/(6*np.pi)/6e-20:.0e}"),
        ("proton vs photon speed from one loop (QCD)", f">= alpha_s/(6 pi) ~ {0.30/(6*np.pi):.0e}", "< 1e-23 (Coleman-Glashow 1999)",
         f"fails by {0.30/(6*np.pi)/1e-23:.0e}"),
    ]
    for r in rows:
        R(f"  - {r[0]}\n      predicted: {r[1]}\n      allowed:   {r[2]}\n      verdict:   {r[3]}")
    R("")
    R("Michelson-Morley bridge (r166): an arm-direction asymmetry dT/T = (v/c)^2 (c_m - c)/c.  With v = 370 km/s (CMB frame)")
    R(f"and (c_m - c)/c = alpha/(6 pi) = 3.9e-4 this is {1.52e-6*3.9e-4:.1e}.  Modern resonators reach ~1e-18 in frequency (Nagel 2015), but that")
    R("number is a combination of photon and electron effects, and the older direct bound on the isotropic parameter is only |kappa_tr| < 2e-7")
    R("(Klinkhamer & Schreck 2008, quoted from their text).  So treat the resonator comparison as indicative.  The decisive bounds are the")
    R("cosmic-ray ones (6e-20 Auger, 1e-23 protons), which do not depend on how the cavity is read.")
    R(f"Fine tuning needed to hide the leak: photon vs electron {6e-20/(ALPHA/(6*np.pi)):.0e}, proton vs light {1e-23/(0.30/(6*np.pi)):.0e} (bare parameters must cancel the loop to these accuracies).")

    # ---------------------------------------------------------------- figure
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.3))
    for (shp, col, mk) in zip(["Gaussian exp(-x^2)", "exp(-x^4)", "exp(-x^8)", "1/(1+x^2)^2"], (S1, S2, S3, INK_2), "osD^"):
        I, pred, vals = table[shp]
        ax[0].semilogx(lams, np.abs(vals), mk + "-", color=col, label=f"{shp} (1+2I = {1+2*I:.2f})")
        ax[0].axhline(0.5 * pred, color=col, ls=":", lw=1)
    ax[0].axhline(1 / (12 * np.pi ** 2), color=MUTED, ls="--", lw=1, label="floor 1/(12 pi^2): any shape")
    ax[0].set_xlabel("cutoff Lambda / particle mass  (finer substrate ->)")
    ax[0].set_ylabel("|Z_space - Z_time| / g^2   (= 2 delta c / c / g^2)")
    ax[0].set_title("The loop leak does not shrink with finer grains")
    ax[0].set_ylim(0, 0.075)
    ax[0].legend(fontsize=7, ncol=2, loc="upper center")
    labels = ["rods / clocks\n(r166, e at 370 km/s)", "light dispersion\n(13 TeV, E_QG,2)", "loop: light vs\nelectrons (alpha)", "loop: proton vs\nlight (alpha_s)"]
    pred = [(a_lP * 1.616e-35 / 3.86e-13) ** 2 * 1.52e-6, 1.5 * (1.3e4 / (EQG2 * 1.22e19)) ** 2, ALPHA / (6 * np.pi), 0.30 / (6 * np.pi)]
    lim = [1e-18, 1.5 * (1.3e4 / (6e-8 * 1.22e19)) ** 2, 6e-20, 1e-23]
    ys = np.arange(len(labels))[::-1]
    for y, pr, li in zip(ys, pred, lim):
        ax[1].plot([np.log10(pr), np.log10(li)], [y, y], color=MUTED, lw=1)
    ax[1].plot(np.log10(pred), ys, "o", color=S1, ms=9, label="predicted by a spatial substrate")
    ax[1].plot(np.log10(lim), ys, "s", color=S2, ms=9, label="experimental limit")
    ax[1].set_yticks(ys)
    ax[1].set_yticklabels(labels, fontsize=8)
    ax[1].set_xlabel("log10 of fractional speed difference  (dot to the right of the square = ruled out)")
    ax[1].set_title("Classical effects pass; loop effects fail by 15-21 orders")
    ax[1].legend(fontsize=7, loc="lower left")
    ax[1].set_xlim(-55, 2)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    R.save()


if __name__ == "__main__":
    main()
