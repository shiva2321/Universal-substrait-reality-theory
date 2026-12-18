"""
r197 / E192 -- Which kind of medium can supply the confining pressure?

Two readings of "the medium presses on the trapped energy":
  (V) Vacuum-like: the medium has two states (phases); the interior state has energy density B above
      the exterior one.  The medium's stress tensor is T = -rho g (Lorentz invariant, rho + p = 0),
      like the false-vacuum bag of E190.  There is no preferred frame.
  (F) Fluid: the medium outside is a fluid with density rho and pressure P > 0 at rest in some frame
      (rho + P = w > 0, the enthalpy density), pressing on an otherwise empty cavity.
A cavity moving through a fluid drags fluid along (added mass) and floats (buoyancy).  Here these are
computed, and what they do to inertia, weight and the equivalence principle is bounded.

Parts
  A. Added mass of a sphere in ideal fluid: numerical axisymmetric potential flow (finite volume) against
     the exact 1/2 rho V.
  B. Energy bookkeeping and pressure balance for (V) and (F): M = E_wave + (rho_in - rho_out) V,
     P_out - P_in = E_wave/(3V).  Inertia M_i = M + (3/2) w V, weight M, so m_g/m_i = 1/(1 + 1.5 kappa),
     kappa = w V / M.
  C. Equivalence-principle bound (MICROSCOPE).

Run: python3 research/r197_which_medium_can_push.py   (about 30 s)
"""
import os
import sys

import numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r197_which_medium_can_push"


def added_mass(nr=220, nth=160, rmax=150.0):
    """Sphere of radius 1 moving at U = 1 in an ideal incompressible fluid (rho = 1).  Solve Laplace's equation for
    the velocity potential on an axisymmetric (r, theta) finite-volume grid (radial grid geometric); phi = 0 at rmax.
    Returns (M_added / (rho V), exact 1/2)."""
    r_f = np.exp(np.linspace(0.0, np.log(rmax), nr + 1))
    r_c = 0.5 * (r_f[1:] + r_f[:-1])
    th_f = np.linspace(0.0, np.pi, nth + 1)
    th_c = 0.5 * (th_f[1:] + th_f[:-1])
    dth = th_f[1] - th_f[0]
    dcos = np.cos(th_f[:-1]) - np.cos(th_f[1:])             # cell solid-angle factor / 2 pi
    n = nr * nth
    A = lil_matrix((n, n))
    b = np.zeros(n)
    idx = lambda i, j: i * nth + j
    for i in range(nr):
        for j in range(nth):
            k = idx(i, j)
            a_out = 2 * np.pi * r_f[i + 1] ** 2 * dcos[j]
            a_in = 2 * np.pi * r_f[i] ** 2 * dcos[j]
            diag = 0.0
            if i < nr - 1:
                c = a_out / (r_c[i + 1] - r_c[i])
                A[k, idx(i + 1, j)] += c
                diag -= c
            else:
                diag -= a_out / (r_f[nr] - r_c[i])             # phi = 0 at the outer face
            if i > 0:
                c = a_in / (r_c[i] - r_c[i - 1])
                A[k, idx(i - 1, j)] += c
                diag -= c
            else:
                b[k] += a_in * np.cos(th_c[j])                  # outward flux through r = 1 is -a_in U cos(theta)
            # polar faces (cones): area pi sin(theta_f) (r_out^2 - r_in^2), gradient (1/r_c) dphi/dtheta
            ar = np.pi * (r_f[i + 1] ** 2 - r_f[i] ** 2)
            if j < nth - 1:
                c = ar * np.sin(th_f[j + 1]) / (r_c[i] * dth)
                A[k, idx(i, j + 1)] += c
                diag -= c
            if j > 0:
                c = ar * np.sin(th_f[j]) / (r_c[i] * dth)
                A[k, idx(i, j - 1)] += c
                diag -= c
            A[k, k] += diag
    phi = spsolve(A.tocsr(), b).reshape(nr, nth)
    # phi on the sphere: first cell value moved back to r = 1 with the known slope dphi/dr = cos(theta)
    phi_s = phi[0, :] - (r_c[0] - 1.0) * np.cos(th_c)
    dS = 2 * np.pi * dcos
    m_added = -np.sum(phi_s * np.cos(th_c) * dS)               # M_added / rho, U = 1  (KE = oint-based)
    return m_added / (4 * np.pi / 3), 0.5


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r197 / E192 -- which kind of medium can supply the confining pressure?")

    R.section("A. A cavity in a fluid carries fluid with it: added mass (ideal fluid, sphere)")
    res = []
    for nr, nth in ((80, 60), (160, 120), (240, 180)):
        am, ex = added_mass(nr, nth)
        res.append((nr, nth, am))
        R(f"   grid {nr}x{nth}: M_added / (rho V) = {am:.4f}   (exact 0.5)")
    R("   textbook (Lamb): M_added = (1/2) rho V for a sphere.  In a relativistic fluid rho is replaced by the enthalpy density w = rho + P.")
    R("   Consequence for a bubble of contents-mass m_c in a fluid of density rho (no rest-frame ambiguity at low speed):")
    R("     inertia = m_c + (1/2) rho V,  weight = (m_c - rho V) g.  An empty bubble (m_c = 0) accelerates upward at 2 g: the textbook")
    R("     result (checked: weight / inertia = -rho V / (rho V / 2) = -2).")

    R.section("B. Energy bookkeeping: vacuum-like medium (V) against a fluid (F)")
    R("  Object energy relative to the background: M = E_w + (rho_in - rho_out) V.  Pressure balance: P_out - P_in = E_w/(3V).")
    R("  (V) false-vacuum bag: rho_in - rho_out = B, P_out - P_in = B, w_out = 0  ->  E_w = 3 B V, M = 4 B V   (this is E190).")
    R("  (F) fluid outside, empty cavity (rho_in = P_in = 0): E_w = 3 P V, M = (3 P - rho) V, needs rho < 3 P to be a positive mass.")
    R("      enthalpy w = rho + P.  kappa = w V / M = (rho + P)/(3 P - rho).  Inertia = M (1 + 1.5 kappa), weight = M.")
    R("      m_g / m_i = 1 / (1 + 1.5 kappa).")
    R("")
    R("   fluid type (rho/P)        kappa = w V/M    m_g/m_i")
    rows = []
    for name, rp in (("rho << P (limit; minimum kappa)", 0.0), ("radiation (rho = 3 P)", 3.0 - 1e-9),
                     ("stiff (rho = P)", 1.0), ("soft (rho = P/2)", 0.5), ("rho = 2 P", 2.0)):
        kap = (rp + 1.0) / (3.0 - rp)
        rows.append((name, rp, kap, 1 / (1 + 1.5 * kap)))
    for name, rp, kap, ratio in rows:
        if kap > 1e6:
            R(f"   {name:30s} {'-> infinity':>12s}   (mass M -> 0: the cavity is a pure buoyant void)")
        else:
            R(f"   {name:30s} {kap:12.3f}    {ratio:.3f}")
    R("   Smallest possible kappa for a fluid is 1/3 (at rho/P -> 0): inertia exceeds weight by at least 50 %.")
    R("   (V): w = 0 so kappa = 0 and m_g = m_i exactly, as E190 verified numerically (Tolman mass / E = 1.0003).")
    R("   A cavity in a medium at rest 'pressing' with a positive-pressure fluid cannot have inertia = E/c^2 and weight = E/c^2")
    R("   at the same time; a vacuum-like medium (rho + P = 0, no rest frame) can.")

    R.section("C. Equivalence-principle bound")
    R("  Suppose a fraction f_nb of an object's energy is NOT held in bags of this medium (nuclear binding energy, field energy,")
    R("  electron-sector energy), so it has kappa_nb = 0, and the rest is bags with kappa.  Then")
    R("     m_g/m_i = 1 - 1.5 kappa (1 - f_nb) + ...   and two bodies with different f_nb differ by Delta eta ~ 1.5 kappa Delta f_nb.")
    R("  A universal kappa (same for all bags) only rescales G; it is the composition dependence that is measured.")
    R("  MICROSCOPE (Touboul et al. 2022): eta(Ti, Pt) = [-1.5 +- 2.3 (stat) +- 1.5 (syst)] x 10^-15.  Nuclear binding energy per mass")
    R("  differs between Ti and Pt by Delta f ~ 1e-3 (8.7 vs 7.9 MeV per nucleon over 931 MeV, plus Coulomb and other pieces).")
    dfs = (1e-3, 1e-4)
    for df in dfs:
        kmax = 2.3e-15 * 2 / (1.5 * df)
        R(f"   Delta f_nb = {df:.0e}:  kappa <= {kmax:.1e}  (2 sigma statistical)")
    R("  Compare the fluid minimum kappa = 1/3: the fluid reading fails by ~1e12-1e13.  A vacuum-like medium has kappa = 0.")
    R("  Equivalently the enthalpy density of the pressing medium must satisfy |rho + P| < ~1e-12 B: its stress tensor must be")
    R("  proportional to the metric to 12 digits, i.e. Lorentz invariant.  [scaling estimate; assumes binding energy lives outside the bags]")

    R.section("D. Where this leaves versions A and B")
    R("  A (spatial substrate with a rest frame): a substrate with a rest frame generically has rho + P != 0 in that frame, so a")
    R("     pressure supplied by it is of type (F): disfavoured by ~12 orders unless its enthalpy density is tuned to 1e-12 of B")
    R("     (that is, unless it behaves as a Lorentz-invariant vacuum, which a rest-frame substrate does not).  A would need a second,")
    R("     Lorentz-invariant sector for the bag pressure, and then the matter would not be made of the substrate's own waves (E80).")
    R("  B (random in spacetime): no preferred frame, vacuum energy is the natural pressure: type (V) is allowed.")
    R("     Cost: the cut-off noise acts on the bag too (E82 heating); not tested here.")
    R("  So Shivam's pressure idea is best stated as: the medium has states of different energy density (phases), and the cost of making a")
    R("  region of the higher state is the pressure that holds trapped waves.  It is not a hydrostatic pressure of a fluid at rest.")

    style(plt)
    fig, axs = plt.subplots(1, 3, figsize=(15.5, 4.6))
    ax = axs[0]
    ax.plot([r[0] * r[1] for r in res], [r[2] for r in res], "o-", color=S1)
    ax.axhline(0.5, color=S2, ls="--", label="exact 1/2")
    ax.set_xscale("log")
    ax.set_xlabel("grid points")
    ax.set_ylabel("added mass / (rho V)")
    ax.set_title("A. Numerical added mass of a sphere")
    ax.set_ylim(0.3, 0.6)
    ax.legend()
    ax = axs[1]
    rp = np.linspace(0, 2.8, 200)
    kap = (rp + 1) / (3 - rp)
    ax.plot(rp, 1 / (1 + 1.5 * kap), color=S1, lw=2.4, label="fluid outside (F)")
    ax.axhline(1.0, color=S3, lw=2.4, label="vacuum-like outside (V)")
    ax.set_xlabel("rho / P of the medium")
    ax.set_ylabel("weight / inertia of the cavity")
    ax.set_ylim(0, 1.1)
    ax.set_title("B. Only a vacuum-like medium keeps weight = inertia")
    ax.legend(loc="lower left")
    ax = axs[2]
    kk = np.logspace(-16, 0, 100)
    for df, col in ((1e-3, S1), (1e-4, S2)):
        ax.loglog(kk, 1.5 * kk * df, color=col, label=f"predicted |eta|, composition spread {df:.0e}")
    ax.axhline(2.3e-15, color=MUTED, ls="--", label="MICROSCOPE 1 sigma")
    ax.axvline(1 / 3, color=S3, ls=":")
    ax.text(0.35, 1e-14, "fluid minimum", color=S3, rotation=90, va="bottom")
    ax.set_xlabel("kappa = (rho + P) V / M")
    ax.set_ylabel("composition-dependent acceleration |eta|")
    ax.set_title("C. Equivalence principle needs kappa < 1e-12")
    ax.legend(fontsize=8, loc="lower right")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    R.save()


if __name__ == "__main__":
    main()
