"""
r339 / E334 -- Where could a gauge group come from in a medium of local quantum degrees of freedom?

The parton (slave-particle) construction is how known quantum media get emergent gauge fields: a site holds n_f 'flavour' states
(the medium's own local degrees of freedom: n_f = 2 for a qubit, 3 for a qutrit) written with n_c copies of fermions
f_{a,alpha}; the physical symmetry acts on the flavour index a, and the construction has a REDUNDANCY (the gauge group) acting on
whatever the flavour symmetry leaves alone.  Here the gauge algebra is computed as the centraliser of su(n_f) in so(2 n_f n_c) (all
fermion bilinears, including pairing terms), for a grid of (n_f, n_c), and checked in the Fock space.

Part A  gauge algebra versus (n_f, n_c): dimension, centre, derived part, rank.
Part B  Fock-space check: the gauge-singlet states are the physical ones (qubit -> spin-1/2; n_f = n_c = 3 -> the decuplet).
Part C  the Z6 rule of the Standard Model matter, and what a Z3 lock would have to be.

Run:  python3 research/r339_gauge_groups_from_parton_counts.py      (about 1 minute)
"""
import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r339_gauge_groups_from_parton_counts"


def su_basis(n):
    """anti-Hermitian basis of su(n)"""
    B = []
    for i in range(n):
        for j in range(i + 1, n):
            m = np.zeros((n, n), complex); m[i, j] = 1; m[j, i] = -1; B.append(m)
            m = np.zeros((n, n), complex); m[i, j] = 1j; m[j, i] = 1j; B.append(m)
    for k in range(1, n):
        d = np.zeros(n, complex); d[:k] = 1j; d[k] = -1j * k
        B.append(np.diag(d) / np.sqrt(k * (k + 1)))
    return B


def real_rep(u):
    """2M x 2M real matrix of an M x M complex matrix acting on (Re, Im) parts"""
    A, B = u.real, u.imag
    return np.block([[A, -B], [B, A]])


def antisym_basis(N):
    out = []
    for i in range(N):
        for j in range(i + 1, N):
            m = np.zeros((N, N)); m[i, j] = 1; m[j, i] = -1; out.append(m)
    return out


def nullspace(Mat, tol=1e-9):
    u, s, vh = np.linalg.svd(Mat, full_matrices=True)
    rank = int((s > tol * s.max()).sum())
    return vh[rank:].T


def commutant(nf, nc):
    M = nf * nc
    N = 2 * M
    T = [real_rep(np.kron(t, np.eye(nc))) for t in su_basis(nf)]
    basis = antisym_basis(N)
    # linear map from coefficients of X to the stacked commutators
    cols = []
    for X in basis:
        cols.append(np.concatenate([(X @ t - t @ X).ravel() for t in T]))
    Mat = np.array(cols).T
    ns = nullspace(Mat)
    gens = [sum(c * b for c, b in zip(ns[:, k], basis)) for k in range(ns.shape[1])]
    return gens, N


def algebra_data(gens, N):
    d = len(gens)
    if d == 0:
        return 0, 0, 0, 0
    G = np.array([g.ravel() for g in gens])                # d x N^2
    # structure: commutators span the derived algebra; centre = elements commuting with all
    comm = []
    for a in range(d):
        for b in range(a + 1, d):
            comm.append((gens[a] @ gens[b] - gens[b] @ gens[a]).ravel())
    if comm:
        C = np.array(comm)
        s = np.linalg.svd(C, compute_uv=False)
        der = int((s > 1e-9 * max(s.max(), 1e-12)).sum())
    else:
        der = 0
    # centre dimension: kernel of ad on span
    rows = []
    for a in range(d):
        for b in range(d):
            pass
    # coefficients c with sum_c c_a [g_a, g_b] = 0 for all b
    A = np.zeros((d * N * N, d))
    for a in range(d):
        for b in range(d):
            A[b * N * N:(b + 1) * N * N, a] = (gens[a] @ gens[b] - gens[b] @ gens[a]).ravel()
    s = np.linalg.svd(A, compute_uv=False)
    centre = d - int((s > 1e-9 * max(s.max(), 1e-12)).sum())
    # rank: dimension of the centraliser (inside g) of a generic element
    rng = np.random.default_rng(0)
    x = sum(rng.normal() * g for g in gens)
    A2 = np.array([(x @ g - g @ x).ravel() for g in gens]).T
    s2 = np.linalg.svd(A2, compute_uv=False)
    rank = d - int((s2 > 1e-9 * max(s2.max(), 1e-12)).sum())
    return d, centre, der, rank


# ----------------------------------------------------------------------------- Fock space check
def fock_ops(M):
    """Jordan-Wigner annihilation operators for M modes (dense, 2^M)"""
    I = np.eye(2); Z = np.diag([1.0, -1.0]); a = np.array([[0, 1], [0, 0]], float)
    ops = []
    for k in range(M):
        mats = [Z] * k + [a] + [I] * (M - k - 1)
        m = mats[0]
        for x in mats[1:]:
            m = np.kron(m, x)
        ops.append(m)
    return ops


def singlet_dim(nf, nc, n_particles, gauge="su_nc"):
    """number of states with n particles that are annihilated by every su(n_c) gauge generator (sum over flavours of f^dag t f)"""
    M = nf * nc
    ops = fock_ops(M)
    idx = lambda a, al: a * nc + al
    dim = 2 ** M
    num = sum(o.T @ o for o in ops)
    sel = np.where(np.round(np.diag(num)).astype(int) == n_particles)[0]
    gens = []
    for t in su_basis(nc):
        G = np.zeros((dim, dim), complex)
        for a in range(nf):
            for al in range(nc):
                for be in range(nc):
                    if abs(t[al, be]) > 0:
                        G += t[al, be] * (ops[idx(a, al)].T @ ops[idx(a, be)])
        gens.append(G[np.ix_(sel, sel)])
    if not gens:
        return len(sel)
    big = np.vstack(gens)
    s = np.linalg.svd(big, compute_uv=False)
    return len(sel) - int((s > 1e-9).sum()), len(sel)


def main():
    import matplotlib.pyplot as plt
    style(plt)
    rep = Report(NAME)
    rep.section("r339 / E334  Where could a gauge group come from?  Parton counts of a medium's local degrees of freedom")

    rep("A. gauge algebra = centraliser of the flavour su(n_f) inside so(2 n_f n_c)  (all fermion bilinears, pairing terms included)")
    rep("   n_f = number of local states of the medium (2: qubit, 3: qutrit...), n_c = number of parton copies")
    rep("   n_f  n_c   dim(gauge)   centre   derived   rank    reading")
    table = {}
    for nf in (2, 3, 4):
        for nc in (1, 2, 3, 4):
            if nf * nc > 12:
                continue
            gens, N = commutant(nf, nc)
            d, cen, der, rk = algebra_data(gens, N)
            if nf == 2:
                pred = nc * (2 * nc + 1)
                read = "sp(%d) (dim %d)%s" % (2 * nc, pred, "  = su(2)" if nc == 1 else "")
                ok = d == pred
            else:
                pred = nc * nc
                read = "u(%d) = su(%d) + u(1) (dim %d)" % (nc, nc, pred)
                ok = d == pred
            table[(nf, nc)] = (d, cen, der, rk)
            rep("   %d    %d      %4d        %3d      %4d      %3d    %s%s" % (nf, nc, d, cen, der, rk, read, "" if ok else "   <-- unexpected"))
    rep("   -> n_f = 2 (a qubit, or any pseudo-real doublet): the particle-hole/pairing singlet adds to the number operator and the gauge group")
    rep("      is symplectic, SU(2) for one parton copy.  n_f >= 3: no pairing singlet exists and the gauge group is U(n_c), i.e. SU(n_c) x U(1).")
    rep("      So the TYPE of group follows from the medium's local states (n_f), and the RANK from an integer, the number of copies n_c.")

    rep("")
    rep("B. Fock-space check: the physical states are the gauge singlets")
    # n_f = 2, n_c = 1: the qubit.  Gauge SU(2) here is the pairing SU(2); check via the number operator: singlets are the half-filled states
    M = 2
    ops = fock_ops(M)
    num = sum(o.T @ o for o in ops)
    sing = [k for k in range(4) if round(num[k, k]) == 1]
    rep("   qubit (n_f = 2, n_c = 1), 4 Fock states: states annihilated by the gauge SU(2) = {n = 1}: %d states -> the spin-1/2 doublet" % len(sing))
    d3, tot3 = singlet_dim(3, 3, 3)
    rep("   n_f = 3, n_c = 3, three particles (84 states): su(3)_colour singlets = %d  -> the flavour decuplet (10) of three coloured fermions" % d3)
    d3b, tot3b = singlet_dim(3, 3, 1)
    rep("   n_f = 3, n_c = 3, one particle (9 states): su(3)_colour singlets = %d (a single coloured fermion cannot be a singlet)" % d3b)
    d2, tot2 = singlet_dim(2, 3, 3)
    rep("   n_f = 2, n_c = 3, three particles (20 states): su(3)_colour singlets = %d  -> flavour-spin 4 (a spin-3/2 'baryon')" % d2)
    rep("   -> the colour-singlet rule makes the three-fermion states carry a definite flavour pattern, as hadrons do.")

    rep("")
    rep("C. the Z6 rule of Standard Model matter (exact, enumerated)")
    # left-handed Weyl multiplets: (colour triality t, SU(2) duality d, hypercharge 6Y)
    sm = {"Q_L (3,2)_{1/6}": (1, 1, 1), "u^c (3bar,1)_{-2/3}": (2, 0, -4), "d^c (3bar,1)_{1/3}": (2, 0, 2),
          "L (1,2)_{-1/2}": (0, 1, -3), "e^c (1,1)_{1}": (0, 0, 6), "H (1,2)_{1/2}": (0, 1, 3)}
    ok = True
    for name, (t, dd, y6) in sm.items():
        pred = (4 * t + 3 * dd) % 6
        good = (y6 % 6) == pred
        ok &= good
        rep("   %-22s triality t = %d, duality d = %d, 6Y = %3d : 4t + 3d = %d mod 6, 6Y mod 6 = %d  %s" % (name, t, dd, y6, pred, y6 % 6, "ok" if good else "FAILS"))
    rep("   rule: 6Y = 4t + 3d (mod 6) holds for every multiplet (including the Higgs) -> the group acting faithfully is (SU(3) x SU(2) x U(1))/Z6.")
    rep("   consequence (exact): the electric charge Q = T3 + Y is Q = 2t/3 (mod 1) for every field, so the thirds ARE the")
    rep("   colour triality.  Check over the 5 matter multiplets and their members:")
    bad = 0
    for name, (t, dd, y6) in sm.items():
        if name.startswith("H"):
            continue
        for t3 in ([0.5, -0.5] if dd else [0.0]):
            Q = t3 + y6 / 6
            frac = (Q - 2 * t / 3) % 1
            if min(frac, 1 - frac) > 1e-9:
                bad += 1
    rep("   members with Q != 2t/3 mod 1: %d" % bad)
    rep("   -> a Z3 lock on the medium's fold ring (E201) that is the colour triality would give thirds AND colour confinement together; the number 3 is")
    rep("      still typed in (n_c = 3).  The 'Z6' (Z3 x Z2) also matches the ring of 6 folds of E172, a count coincidence of small integers (about 1-2 bits).")
    rep("")
    rep("SUMMARY (computed here)")
    rep("   * A medium of qubits gives SU(2) (or its symplectic cousins), a medium of three-state sites gives U(n_c): the type of group is fixed by the local")
    rep("     states, the rank by the number of parton copies (an integer input: 3 for colour).")
    rep("   * In 3+1 D the group is only a redundancy; whether it becomes a dynamical, deconfined force depends on the medium's phase (not computed here):")
    rep("     U(1) can deconfine (Coulomb phase, E202, r340); SU(2) and SU(3) with weak couplings confine below their own scale (r336 C) unless a condensate")
    rep("     breaks them (the weak group is that case).")
    rep("   * Chirality (the weak force acts only on left-handed fermions) is not produced by any of this; lattice media have fermion doubling (Nielsen-Ninomiya).")
    rep.save()

    fig, ax = plt.subplots(1, 1, figsize=(6.5, 4.2))
    for nf, c in ((2, S1), (3, S2), (4, S3)):
        xs = [nc for (a, nc) in table if a == nf]
        ys = [table[(nf, nc)][0] for nc in xs]
        ax.plot(xs, ys, "o-", color=c, label="$n_f$ = %d" % nf)
    ax.set_xlabel("number of parton copies $n_c$"); ax.set_ylabel("dimension of the gauge algebra")
    ax.set_title("Qubit sites: symplectic; three or more states: U($n_c$)")
    ax.legend(fontsize=8)
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
