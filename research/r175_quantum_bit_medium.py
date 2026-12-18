"""
r175 / E170 -- A quantum medium made of bits: what particles does it give,
do they share one light cone, and does it fix mass ratios without tuning?

Medium: a ring of L quantum bits (spin-1/2 sites), nearest-neighbour coupling J,
transverse field h, longitudinal field g:
    H = -J sum Z_i Z_{i+1} - h sum X_i - g sum Z_i          (periodic ring)

Parts
  A. g = 0: the full many-body spectrum equals that of FREE FERMIONS (Jordan-Wigner).
     A medium of bosonic bits has fermion particles. Exact diagonalisation (ED)
     of all 2^L states vs. the free-fermion formula.
  B. The particle mass is the gap 2|h - J|: a small mass needs h tuned to J.
  C. At h = J with g != 0 (Zamolodchikov 1989): the particle masses come in
     fixed ratios (E8), m2/m1 = golden ratio. ED in the k=0 sector up to L=24,
     extrapolated to the continuum (m1 -> 0). No parameter is fitted.
  D. Do particles 1 and 2 share one speed? E(k)^2 = m^2 + c^2 k^2 for both.

Run:  python3 research/r175_quantum_bit_medium.py          (about 7 min, 4 cores)
      python3 research/r175_quantum_bit_medium.py --replot (uses the cached npz)
"""
import itertools
import os
import sys
import time

import numba as nb
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import FIGURES, INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r175_quantum_bit_medium"
CACHE = os.path.join(RESULTS, NAME + "_data.npz")
GOLD = (1 + 5 ** 0.5) / 2
M3_E8 = 2 * np.cos(np.pi / 30)          # m3/m1 = 1.98904 (Zamolodchikov)


# ----------------------------------------------------------------------------- ED
@nb.njit(cache=True)
def _rot(s, L):
    return (s >> 1) | ((s & 1) << (L - 1))


@nb.njit(cache=True)
def _rep(s, L):
    r = s
    t = s
    l = 0
    for j in range(1, L):
        t = _rot(t, L)
        if t < r:
            r = t
            l = j
    return r, l


@nb.njit(cache=True)
def _reps(L, k):
    out = np.empty(2 ** L, dtype=np.int64)
    per = np.empty(2 ** L, dtype=np.int64)
    n = 0
    for s in range(2 ** L):
        t = s
        ok = True
        R = L
        for j in range(1, L + 1):
            t = _rot(t, L)
            if t < s:
                ok = False
                break
            if t == s:
                R = j
                break
        if ok and (k * R) % L == 0:
            out[n] = s
            per[n] = R
            n += 1
    return out[:n], per[:n]


@nb.njit(cache=True)
def _build(L, k, J, h, g, reps, per):
    N = reps.size
    rows = np.empty(N * (L + 1), np.int64)
    cols = np.empty(N * (L + 1), np.int64)
    vals = np.empty(N * (L + 1), np.complex128)
    m = 0
    kk = 2 * np.pi * k / L
    for a in range(N):
        s = reps[a]
        d = 0.0
        for i in range(L):
            zi = 1 - 2 * ((s >> i) & 1)
            zj = 1 - 2 * ((s >> ((i + 1) % L)) & 1)
            d += -J * zi * zj - g * zi
        rows[m] = a
        cols[m] = a
        vals[m] = d
        m += 1
        for i in range(L):
            r, l = _rep(s ^ (1 << i), L)
            b = np.searchsorted(reps, r)
            if b < N and reps[b] == r:
                rows[m] = b
                cols[m] = a
                vals[m] = -h * np.exp(1j * kk * l) * np.sqrt(per[a] / per[b])
                m += 1
    return rows[:m], cols[:m], vals[:m]


def levels(L, k, J, h, g, nev=6):
    """Lowest nev energies of the ring in momentum sector 2*pi*k/L."""
    reps, per = _reps(L, k)
    r, c, v = _build(L, k, J, h, g, reps, per)
    if k == 0 or 2 * k == L:
        v = v.real
    H = sp.csr_matrix((v, (r, c)), shape=(reps.size, reps.size))
    if reps.size < 600:
        return np.sort(np.linalg.eigvalsh(H.toarray()))[:nev]
    return np.sort(sla.eigsh(H, k=nev, which="SA", return_eigenvectors=False, tol=1e-12))


def free_fermion_spectrum(L, J, h):
    """All 2^L energies from Jordan-Wigner fermions (NS sector even, R sector odd)."""
    out = []
    for shift, parity in ((0.5, 0), (0.0, 1)):
        ks = 2 * np.pi * (np.arange(L) + shift) / L
        eps = 2 * np.sqrt(J ** 2 + h ** 2 - 2 * J * h * np.cos(ks))
        if shift == 0.0:
            eps[0] = 2 * (h - J)
        E0 = -0.5 * eps.sum()
        for occ in itertools.product((0, 1), repeat=L):
            if sum(occ) % 2 == parity:
                out.append(E0 + np.dot(occ, eps))
    return np.sort(out)


# ------------------------------------------------------------------------ compute
def compute():
    d = {}
    t0 = time.time()
    # A: full spectrum vs free fermions
    LA = 10
    for tag, h in (("ord", 0.7), ("dis", 1.3)):
        ed = np.sort(np.concatenate([levels(LA, k, 1.0, h, 0.0, nev=4000) for k in range(LA)]))
        d["A_ed_" + tag] = ed
        d["A_ff_" + tag] = free_fermion_spectrum(LA, 1.0, h)
    # B: gap vs h from ED (L=16, k=0 and k=0 odd sector -> just lowest excitation overall)
    hs = np.linspace(0.6, 1.4, 17)
    LB = 16
    gapB = []
    for h in hs:
        e0 = levels(LB, 0, 1.0, h, 0.0, nev=3)
        e1 = levels(LB, 1, 1.0, h, 0.0, nev=1)
        # lowest particle-like excitation: k=0 second level in disordered phase;
        # in the ordered phase the k=0 doublet is the two vacua, the particle is above it
        gapB.append((e0, e1))
    d["B_h"] = hs
    d["B_e0"] = np.array([x[0] for x in gapB])
    d["B_e1"] = np.array([x[1][0] for x in gapB])
    d["B_L"] = LB
    # C: E8 ratios
    gs = np.array([0.15, 0.2, 0.25, 0.3, 0.4])
    for L in (22, 24):
        gaps = []
        for g in gs:
            e = levels(L, 0, 1.0, 1.0, g, nev=4)
            gaps.append(e[1:] - e[0])
            print(f"  C  L={L} g={g}: gaps {np.round(e[1:] - e[0], 6)}  ({time.time() - t0:.0f}s)", flush=True)
        d[f"C_gaps_L{L}"] = np.array(gaps)
    d["C_g"] = gs
    # D: dispersion at k = 0..4 for two g values, L=22
    LD = 22
    for g in (0.15, 0.3):
        Es = []
        for k in range(0, 5):
            e = levels(LD, k, 1.0, 1.0, g, nev=3)
            Es.append(e)
            print(f"  D  g={g} k={k}: {np.round(e, 6)}  ({time.time() - t0:.0f}s)", flush=True)
        d[f"D_E_g{g}"] = np.array(Es)
    d["D_L"] = LD
    np.savez(CACHE, **d)
    return dict(np.load(CACHE))


# ------------------------------------------------------------------------ analyse
def analyse(d, R):
    R.section("A. A medium of quantum bits has fermion particles (Jordan-Wigner, exact)")
    for tag, h in (("ord", 0.7), ("dis", 1.3)):
        ed, ff = d["A_ed_" + tag], d["A_ff_" + tag]
        R(f"  h/J = {h}: {ed.size} ED levels vs {ff.size} free-fermion levels, max |diff| = "
          f"{np.abs(ed - ff).max():.1e}")
    R("  -> every one of the 2^10 levels is a sum of single-fermion energies with each momentum")
    R("     used at most once (Pauli exclusion). Bits (bosonic, local) -> fermion particles.")
    R("     [established: Jordan-Wigner 1928, Lieb-Schultz-Mattis 1961, Pfeuty 1970; confirmed here]")

    R.section("B. The particle mass is the gap 2|h-J| (lattice units): small masses need tuning")
    hs = d["B_h"]
    gap_ff = 2 * np.abs(hs - 1.0)
    R("   h/J    ED k=0 gap (L=16)   free-fermion 2|h-J|   (disordered side, single particle at rest)")
    for i, h in enumerate(hs):
        if h < 1.0 - 1e-9 or i % 2:
            continue
        e0 = d["B_e0"][i]
        R(f"  {h:5.2f}   {e0[1] - e0[0]:10.5f}        {gap_ff[i]:8.5f}")
    R("  (agree away from h=J; at h=J the finite ring has the 1/L critical gap instead of 0.")
    R("   On the ordered side the particles are kinks, made in pairs on a ring; same mass 2|h-J|.)")
    R("  -> to get m/M_lattice = 4.2e-23 (electron/Planck) this medium needs |h-J|/J ~ 2e-23:")
    R("     a tuned medium. A quantum medium does not make small masses by itself.")

    R.section("C. Fixed mass ratios with no fitting: Ising chain at h=J in a field g (E8)")
    gs = d["C_g"]
    g22, g24 = d["C_gaps_L22"], d["C_gaps_L24"]
    R("   g      m1       m2/m1(L=22)  m2/m1(L=24)   m3/m1(L=24)")
    for i, g in enumerate(gs):
        R(f"  {g:4.2f}  {g24[i, 0]:7.4f}   {g22[i, 1] / g22[i, 0]:9.5f}    {g24[i, 1] / g24[i, 0]:9.5f}"
          f"     {g24[i, 2] / g24[i, 0]:9.5f}")
    m1 = g24[:, 0]
    r2 = g24[:, 1] / m1
    r3 = g24[:, 2] / m1
    x = m1 ** 2
    fits = {}
    for deg in (1, 2):
        p2 = np.polyfit(x, r2, deg)
        p3 = np.polyfit(x[:-1], r3[:-1], 1) if deg == 1 else np.polyfit(x, r3, 2)
        fits[deg] = (np.polyval(p2, 0.0), np.polyval(p3, 0.0))
    r2_0 = fits[1][0]
    r2_err = abs(fits[1][0] - fits[2][0])
    r3_0 = fits[1][1]
    r3_err = abs(fits[1][1] - fits[2][1])
    R(f"  continuum extrapolation (m1^2 -> 0, linear vs quadratic spread as error):")
    R(f"    m2/m1 = {r2_0:.4f} +- {r2_err:.4f}   E8 prediction (golden ratio) {GOLD:.4f}"
      f"   diff {(r2_0 - GOLD) / max(r2_err, 1e-4):+.1f} sigma")
    R(f"    m3/m1 = {r3_0:.4f} +- {r3_err:.4f}   E8 prediction 2cos(pi/30)      {M3_E8:.4f}"
      f"   diff {(r3_0 - M3_E8) / max(r3_err, 1e-4):+.1f} sigma")
    R("  (m3 at L=24 still moves by ~3e-3 between L=22 and 24 at g=0.15; its error is the larger one)")
    sl = np.polyfit(np.log(gs[:3]), np.log(m1[:3]), 1)[0]
    R(f"  m1 vs g: local slope d ln m1 / d ln g = {sl:.3f} at g=0.15-0.25 (scaling limit 8/15 = 0.533;")
    R("           lattice corrections at these g make it smaller)")
    R("  [measured] Coldea et al., Science 327, 177 (2010), CoNb2O6: the two lowest masses approach")
    R("           the golden ratio near the critical field (neutron scattering).")
    R("  -> A quantum medium CAN fix mass ratios with zero adjustable numbers: they follow from the")
    R("     medium's symmetry at its critical point. But the ratios are O(1) (1.618, 1.989, 2.405,")
    R("     ...). The leptons need 206.8 and 3477: no critical-point spectrum gives such gaps.")

    R.section("D. Do the medium's particles share one speed? (one light cone)")
    LD = int(d["D_L"])
    out = {}
    for g in (0.15, 0.3):
        E = d[f"D_E_g{g}"]
        E0 = E[0, 0]
        m1, m2 = E[0, 1] - E0, E[0, 2] - E0
        ks = 2 * np.pi * np.arange(5) / LD
        q2 = (2 * np.sin(ks / 2)) ** 2
        e1 = E[1:, 0] - E0
        e2 = E[1:, 1] - E0
        c1 = np.sqrt((e1 ** 2 - m1 ** 2) / q2[1:])
        c2 = np.sqrt((e2 ** 2 - m2 ** 2) / q2[1:])
        out[g] = (m1, m2, q2, e1, e2, c1, c2)
        R(f"  g={g}: m1={m1:.4f} m2={m2:.4f} (lattice units; light speed of the critical chain = 2J)")
        for j in range(4):
            R(f"     k={j + 1}*2pi/{LD}: c1={c1[j]:.4f}  c2={c2[j]:.4f}  c2/c1-1={c2[j] / c1[j] - 1:+.4f}")
    dev = {g: np.abs(out[g][6][0] / out[g][5][0] - 1) for g in out}
    R(f"  speed mismatch at the smallest k: {dev[0.15]:.4f} (m1={out[0.15][0]:.2f})  vs "
      f"{dev[0.3]:.4f} (m1={out[0.3][0]:.2f})")
    pw = np.log(dev[0.3] / dev[0.15]) / np.log(out[0.3][0] / out[0.15][0])
    R(f"  mismatch ~ m1^{pw:.1f} between these two points (two points only: a trend, not a fit).")
    R(f"  If that trend held down to m/M ~ 1e-22 the mismatch would be ~1e{int(np.floor(pw * -22))}.")
    R("  -> both particles move with the same limiting speed 2J to a few per cent, and the mismatch")
    R("     shrinks as the masses get smaller than the lattice scale: one light cone EMERGES for")
    R("     all particles that are excitations of one critical medium (as in E80's requirement).")
    R("     [established: emergent Lorentz invariance at quantum critical points]")
    return dict(r2=r2, r3=r3, x=x, r2_0=r2_0, r2_err=r2_err, r3_0=r3_0, r3_err=r3_err, disp=out)


def plot(d, res):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(2, 2, figsize=(11.5, 8.6))
    a = ax[0, 0]
    ed, ff = d["A_ed_dis"], d["A_ff_dis"]
    a.plot(ff, ed, "o", ms=2.5, color=S1, label="h/J = 1.3")
    ed, ff = d["A_ed_ord"], d["A_ff_ord"]
    a.plot(ff, ed, "o", ms=2.5, color=S2, label="h/J = 0.7")
    lo, hi = min(ff.min(), ed.min()), max(ff.max(), ed.max())
    a.plot([lo, hi], [lo, hi], "--", color=MUTED, lw=1)
    a.set_xlabel("free-fermion energy (Jordan-Wigner formula)")
    a.set_ylabel("exact energy of the 10-bit ring")
    a.set_title("A. All 1024 levels of a bit medium = free fermions")
    a.legend(loc="upper left")
    a = ax[0, 1]
    hs = np.linspace(0.6, 1.4, 400)
    a.plot(hs, 2 * np.abs(hs - 1), color=S1, label="particle mass 2|h-J|")
    a.axvline(1.0, color=MUTED, ls="--", lw=1)
    a.set_xlabel("transverse field h/J")
    a.set_ylabel("particle mass (units of J)")
    a.set_title("B. Mass = distance from the critical point")
    a.text(1.02, 0.55, "small mass\nonly if h = J\n(tuning)", color=INK_2, fontsize=9)
    a.legend(loc="upper center")
    a = ax[1, 0]
    x = res["x"]
    a.plot(x, res["r2"], "o", color=S1, label="m2/m1 (L=24)")
    a.plot(x, res["r3"], "s", color=S2, label="m3/m1 (L=24)")
    xx = np.linspace(0, x.max(), 50)
    a.plot(xx, np.polyval(np.polyfit(x, res["r2"], 1), xx), "-", color=S1, lw=1)
    a.plot(xx, np.polyval(np.polyfit(x[:-1], res["r3"][:-1], 1), xx), "-", color=S2, lw=1)
    a.axhline(GOLD, color=MUTED, ls="--", lw=1)
    a.axhline(M3_E8, color=MUTED, ls="--", lw=1)
    a.text(0.2, GOLD + 0.025, "golden ratio 1.618 (E8)", color=INK_2, fontsize=9)
    a.text(0.2, M3_E8 + 0.025, "2cos(pi/30) = 1.989 (E8)", color=INK_2, fontsize=9)
    a.set_xlim(0, x.max() * 1.05)
    a.set_ylim(1.5, 2.12)
    a.set_xlabel("m1^2 (lattice units; 0 = continuum)")
    a.set_ylabel("mass ratio")
    a.set_title("C. Mass ratios fixed by the medium, no fitting")
    a.legend(loc="center right")
    a = ax[1, 1]
    m1, m2, q2, e1, e2, c1, c2 = res["disp"][0.15]
    a.plot(np.r_[0, q2[1:]], np.r_[m1, e1] ** 2 - m1 ** 2, "o-", color=S1, label=f"particle 1 (m={m1:.2f})")
    a.plot(np.r_[0, q2[1:]], np.r_[m2, e2] ** 2 - m2 ** 2, "s-", color=S2, label=f"particle 2 (m={m2:.2f})")
    a.plot(q2, 4 * q2, "--", color=MUTED, lw=1, label="c = 2J")
    a.set_xlabel("(lattice momentum)^2")
    a.set_ylabel("E^2 - m^2")
    a.set_title("D. Both particles share one limiting speed")
    a.legend(loc="upper left")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


def main():
    R = Report(NAME)
    R("r175 / E170 -- quantum bit medium: fermions, one light cone, fixed mass ratios")
    if "--replot" in sys.argv and os.path.exists(CACHE):
        d = dict(np.load(CACHE))
    else:
        d = compute()
    res = analyse(d, R)
    plot(d, res)
    R.save()


if __name__ == "__main__":
    main()
