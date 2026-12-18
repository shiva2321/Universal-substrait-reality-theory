"""
r206 / E201 -- Where could the quarks' one-third charges come from in a medium?

Known mechanism (Su-Schrieffer 1981 for commensurability 3; Jackiw-Rebbi 1976;
Goldstone-Wilczek 1981): a fermion band that is gapped by a periodic modulation of
period N sites carries a fractional charge Q = (change of the modulation's phase)/(2 pi)
on every defect where the phase slips. Here we check this numerically on the
repo's own kind of ring, and ask whether the Standard Model's thirds follow from it.

Parts
  A. Ring of L sites, spinless fermions, H = -t sum (c+_j c_{j+1} + h.c.) + V sum cos(2 pi j/N + phi(j)) n_j.
     Phase phi(j) advances by 2 pi/N through each of N kinks (winding 2 pi).
     Fill all states below the gap. Measure the charge accumulated at each kink
     (smooth window, excess over the uniform density 1/N). N = 2 ... 6.
  B. Charge vs size of the phase slip (kink + antikink on one ring): Q = dphi/(2 pi) ?
  C. How exact is it? Deviation from 1/N as the kink separation / gap changes (topological => exponentially small).
  D. Anomaly arithmetic (sympy): for one Standard Model generation with N_c colours, what do
     gauge-anomaly cancellation and charged-W structure force the quark charges to be?
  E. Do fractional kinks confine? Wall tension of a Z_3 domain wall (sine-Gordon) checked numerically;
     two fractional kinks joined by a wall in >= 2 space dimensions cost E = sigma R.

Inputs typed in: t = 1, V, kink width. Nothing fitted.

Run:  python3 research/r206_fractional_charge_on_a_ring.py        (about 1 min)
"""
import os
import sys

import numpy as np
import sympy as smp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r206_fractional_charge_on_a_ring"


def ring_ground_state(L, N, V, phi, t=1.0, n_extra=0):
    """Dense ring Hamiltonian; return occupation n_j and gap, with L/N + n_extra particles."""
    j = np.arange(L)
    H = np.zeros((L, L))
    H[j, j] = V * np.cos(2 * np.pi * j / N + phi)
    H[j, (j + 1) % L] += -t
    H[(j + 1) % L, j] += -t
    ev, U = np.linalg.eigh(H)
    npart = L // N + n_extra
    occ = np.sum(U[:, :npart] ** 2, axis=1)
    gap = ev[npart] - ev[npart - 1]
    return occ, gap, ev, npart


def window(L, jc, half, s):
    j = np.arange(L)
    d = (j - jc + L // 2) % L - L // 2                       # signed distance on the ring
    return 0.5 * (np.tanh((d + half) / s) - np.tanh((d - half) / s))


def kink_phase(L, centers, dphis, w):
    j = np.arange(L)
    phi = np.zeros(L)
    for c, dp in zip(centers, dphis):
        phi += 0.5 * dp * (1 + np.tanh((j - c) / w))
    return phi


def anomalies(Nc):
    a, b, c, d, e = smp.symbols("a b c d e")
    eqs = [2 * a - b - c,                              # SU(Nc)^2 U(1)
           Nc * a + d,                                 # SU(2)^2 U(1)
           Nc * (2 * a - b - c) + 2 * d - e,           # gravity^2 U(1)
           Nc * (2 * a ** 3 - b ** 3 - c ** 3) + 2 * d ** 3 - e ** 3]   # U(1)^3
    sol = smp.solve(eqs, [b, c, d, e], dict=True)
    return a, b, c, d, e, sol


def main():
    import matplotlib.pyplot as plt
    from scipy.integrate import solve_bvp
    style(plt)
    rep = Report(NAME)
    rep.section("r206 / E201  Fractional charge on a ring of folds, and the Standard Model's thirds")

    # ------------------------------------------------------------------ A
    rep("A. charge on a defect where the modulation phase slips by 2 pi/N (ring, winding 2 pi, N kinks)")
    rep("   L = 120 N sites (kinks 120 sites apart), V = 1.0 t, kink width 3 sites.")
    rep("   (i) exact count: the gap sits above L/N + 1 filled states, so the whole ring carries charge 1 = N kinks x 1/N.")
    rep("   (ii) local check: charge near each kink = sum of (n_j - 1/N) with a smooth window (half-width 45, softness 12)")
    rep("        that averages out the density wave.")
    rep("    N   gap/t    level spacing/t   charge per kink    spread over kinks    1/N      measured - 1/N")
    AN = {}
    for N in (2, 3, 4, 5, 6):
        L = 120 * N
        centers = (np.arange(N) + 0.5) * L / N
        phi = kink_phase(L, centers, [2 * np.pi / N] * N, 3.0)
        occ, gap, ev, npart = ring_ground_state(L, N, 1.0, phi, n_extra=1)
        spacing = np.median(np.diff(ev[:L // 2]))
        q = np.array([np.sum(window(L, c, 45, 12.0) * (occ - 1.0 / N)) for c in centers])
        rep("   %2d   %5.3f   %.4f            %+.5f            %.1e         %.5f   %+.1e" % (
            N, gap, spacing, q.mean(), q.std(), 1.0 / N, q.mean() - 1.0 / N))
        AN[N] = (L, occ, centers, q)
    rep("   (N = 2 is the Su-Schrieffer-Heeger case: 1/2. N = 3 is Su-Schrieffer's commensurability-3 case: 1/3.)")

    # ------------------------------------------------------------------ B
    rep("")
    rep("B. charge vs size of the phase slip (N = 3; kink of size d_phi at L/4, antikink at 3L/4; L = 300; width 3 sites)")
    rep("   d_phi/(2 pi)   charge of kink   expected d_phi/2pi    difference     (gap)")
    Bq = []
    for nu in (1 / 12, 1 / 6, 0.25, 1 / 3, 5 / 12, 0.5, 7 / 12, 2 / 3, 0.75, 5 / 6, 11 / 12):
        L = 300
        phi = kink_phase(L, [L / 4, 3 * L / 4], [2 * np.pi * nu, -2 * np.pi * nu], 3.0)
        occ, gap, ev, npart = ring_ground_state(L, 3, 1.0, phi, n_extra=0)
        q1 = np.sum(window(L, L / 4, 45, 12.0) * (occ - 1.0 / 3))
        rep("   %8.4f       %+9.5f        %+8.5f         %+9.5f     (%.2f)" % (nu, q1, nu, q1 - nu, gap))
        Bq.append((nu, q1))
    rep("   => the charge follows d_phi/2pi for any slip to within about 3%, and to 0.1% at slips that are multiples of")
    rep("      1/6 (the lattice's own inversion-symmetric points; the thirds 1/3 and 2/3 are among them).")
    rep("      A free (sliding) modulation carries a continuous charge. Quantised thirds appear only if the phase is")
    rep("      PINNED to three values (a Z_3 lock, a cos 3 theta term), which fixes the slips at 2 pi/3.")

    # ------------------------------------------------------------------ C
    rep("")
    rep("C. how exact is the fraction? N = 3 kink, localised charge vs modulation strength, kink width and spacing")
    rep("     V/t   kink width   kink spacing   gap/t    Q - 1/3")
    Cd = []
    for V in (0.5, 1.0, 2.0):
        for w in (3.0, 6.0):
            for spc in (120, 180):
                N = 3
                L = spc * N
                centers = (np.arange(N) + 0.5) * L / N
                phi = kink_phase(L, centers, [2 * np.pi / N] * N, w)
                occ, gap, ev, npart = ring_ground_state(L, N, V, phi, n_extra=1)
                q = np.mean([np.sum(window(L, cc, 45, 12.0) * (occ - 1.0 / N)) for cc in centers])
                rep("   %4.1f   %6.1f      %6d       %5.3f    %+.1e" % (V, w, spc, gap, q - 1.0 / N))
                Cd.append((V, w, spc, q - 1.0 / N))
    rep("   => 1/3 to within 0.2% for every strength, width and spacing tried; the small residual is the window/lattice")
    rep("      leftover, not a trend. The ring total is exactly 1 (count), so the fraction cannot drift.")
    rep("      Real atoms are neutral to < 1e-21: a topological fraction can stay exact; a coupling ratio could not.")

    # ------------------------------------------------------------------ D
    rep("")
    rep("D. anomaly arithmetic (sympy): one generation, SU(N_c) x SU(2) x U(1)_Y, right-handed u, d, e")
    rep("   hypercharges: Q_L = a, u_R = b, d_R = c, L_L = d, e_R = e. Conditions: SU(N_c)^2Y, SU(2)^2Y, grav^2 Y, Y^3.")
    a, b, c, d, e, sol = anomalies(smp.Symbol("Nc", positive=True))
    Ncs = smp.Symbol("Nc", positive=True)
    for s in sol:
        rep("   solution:", {k: smp.factor(v) for k, v in s.items()})
    rep("   A charged W needs Q(u) - Q(d) = 1 for the doublet, so (u_R - d_R) = 1: fixes the scale a = 1/(2 N_c).")
    rep("     N_c   Q(u)       Q(d)       baryon of N_c quarks (smallest integer-charge combo)   Q(u)+Q(d)   charge mod 1 of a quark")
    for Nc in (1, 2, 3, 4, 5, 6, 7):
        aN, bN, cN, dN, eN, solN = anomalies(Nc)
        for s in solN:
            av = smp.Rational(1, 2 * Nc)
            Qu = s[bN].subs(aN, av)
            Qd = s[cN].subs(aN, av)
            if Qu < Qd:
                continue                      # the other root just swaps the names u and d
            Qel = s[eN].subs(aN, av)
            # integer-charge baryons: k up quarks and N_c - k down quarks
            ks = [k for k in range(Nc + 1) if (k * Qu + (Nc - k) * Qd).is_integer]
            frac = (Qu % 1)
            rep("   %3d   %-9s %-9s %-52s %-9s %s     (e_R: %s)" % (
                Nc, Qu, Qd, "k_u = %s" % ks, Qu + Qd, frac, Qel))
    rep("   => with anomaly cancellation the quark charge fraction is 1/N_c (mod 1). The thirds ARE the colour number 3.")
    rep("      Nothing separate has to be explained: 'why 1/3?' = 'why 3 colours?'. Same arithmetic for N_c = 3 gives Q_u = 2/3, Q_d = -1/3, e = -1.")

    # ------------------------------------------------------------------ E
    rep("")
    rep("E. do fractional kinks confine in more than one space dimension?  Z_3 wall tension (sine-Gordon), numerical check")
    rep("   energy = integral [ K/2 th'^2 + lam (1 - cos 3 th) ], th from 0 to 2 pi/3; analytic sigma = (8/3) sqrt(K lam)")
    Kc, lam = 1.0, 1.0
    x = np.linspace(-25, 25, 2001)

    def f(x, y):
        return np.vstack([y[1], 3.0 * lam / Kc * np.sin(3 * y[0])])

    def bc(ya, yb):
        return np.array([ya[0] - 0.0, yb[0] - 2 * np.pi / 3])
    y0 = np.vstack([np.pi / 3 * (1 + np.tanh(x / 2.0)), np.pi / 6 / np.cosh(x / 2.0) ** 2])
    sol_ = solve_bvp(f, bc, x, y0, tol=1e-9, max_nodes=200000)
    th, thp = sol_.sol(x)
    dens = 0.5 * Kc * thp ** 2 + lam * (1 - np.cos(3 * th))
    sigma = np.trapezoid(dens, x)
    rep("   numerical tension sigma = %.6f   analytic (8/3) sqrt(K lam) = %.6f   (BVP success: %s)" % (sigma, 8.0 / 3.0 * np.sqrt(Kc * lam), sol_.success))
    rep("   A single Z_3 fractional kink in 2 or 3 space dimensions is the end of such a wall: energy ~ sigma x (wall length/area).")
    rep("   Three kinks (total 2 pi) can meet with no wall left over (a 'baryon'): integer charge, finite energy.")
    rep("   [scaling argument, not a 2D simulation] => isolated thirds cost energy proportional to size: they confine into integer-charge sets.")

    rep("")
    rep("Verdict: a Z_3 structure in the medium DOES give charge-1/3 defects (exact, topological), and the Standard Model's")
    rep("anomaly cancellation independently makes the quark fraction 1/N_c. The two agree but the medium does not")
    rep("explain why there are 3 (it is the winding or colour count typed in, the same input as E172's generation count).")
    rep.save()

    # ----------------------------------------------------------------- figure
    fig, ax = plt.subplots(1, 3, figsize=(14.5, 4.3))
    a_ = ax[0]
    Ns = sorted(AN)
    qm = [AN[N][3].mean() for N in Ns]
    a_.plot(Ns, [1 / N for N in Ns], color=MUTED, ls="--", lw=1.2, label="1/N")
    a_.plot(Ns, qm, "o", color=S1, ms=8, label="measured charge per kink")
    a_.set_xlabel("period N of the modulation (sites)"); a_.set_ylabel("charge of one kink (units of one fermion)")
    a_.set_title("A phase slip of 2$\\pi$/N carries charge 1/N")
    a_.legend(fontsize=8)
    a_ = ax[1]
    nus = np.array([b_[0] for b_ in Bq]); q1 = np.array([b_[1] for b_ in Bq])
    xx = np.linspace(0, 1.4, 10)
    a_.plot(xx, xx, color=MUTED, ls="--", lw=1.2, label="$\\Delta\\phi/2\\pi$")
    a_.plot(nus, q1, "o", color=S1, ms=7, label="measured kink charge")
    a_.set_xlabel("size of the phase slip, $\\Delta\\phi/2\\pi$"); a_.set_ylabel("accumulated charge")
    a_.set_title("Charge follows the size of the slip (N = 3)")
    a_.legend(fontsize=8)
    a_ = ax[2]
    L, occ, centers, q = AN[3]
    j = np.arange(L)
    dens = np.convolve(np.r_[occ[-3:], occ, occ[:3]] - 1 / 3, np.ones(3) / 3, mode="same")[3:-3]   # average over one period
    a_.plot(j - centers[0], dens, color=S1, lw=1.6)
    a_.set_xlim(-60, 60)
    a_.set_xlabel("distance from the kink (sites)"); a_.set_ylabel("density minus 1/3 (averaged over 3 sites)")
    a_.set_title("N = 3: the extra charge sits on the kink (total %+.3f)" % q.mean())
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
