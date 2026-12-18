"""
r268 / E263 -- Can a flavour symmetry (or a symmetric potential) put the mass-root vector on Koide's cone?

Setting.  The three light states have mass roots v_i = sqrt(m_i) in the family basis.  Koide's Q = sum v^2/(sum v)^2
is 1/3 at (1,1,1), 1/2 at (1,1,0), 1 at (1,0,0): the first two are symmetric points of the cube group, and Koide's
2/3 (the cone at 45 degrees from (1,1,1)) is not.  Tested here:

  A. Isolated symmetric directions of the cube group O_h (signed permutations: contains S3, A4, S4, Z3) and of the
     icosahedral group A5 (all axes computed from the vertex set): their Q.  Nearest value to 2/3.
  B. Random symmetric potentials (degree <= 6, 8 and 12) on the sphere |v| = 1 (O_h invariants e2 = sum v_i^2 v_j^2,
     e3 = (v1 v2 v3)^2): where do their minima sit?  Density of Q at 2/3 and the chance to land within the measured
     precision.
  C. Is Brannen's phase 2/9 rad a symmetry angle?  (A topologically quantised flux is a rational multiple of pi.)
  D. The "equipartition" (singlet/octet Casimir) statement of the koide_anomaly package, as a potential: a perfect
     square of a quadratic form; how tuned is it relative to a generic U(3)-invariant quartic?

Run: python3 research/r268_symmetric_vacuum_alignment.py    (about 30 s)
"""
import itertools
import math
import os
import sys
from fractions import Fraction

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r268_symmetric_vacuum_alignment"
PHI = (1 + math.sqrt(5)) / 2


def Qv(v):
    v = np.abs(np.asarray(v, float))
    return (v ** 2).sum(axis=-1) / (v.sum(axis=-1)) ** 2


def icosa_axes():
    verts = []
    for s1 in (1, -1):
        for s2 in (1, -1):
            for perm in range(3):
                v = np.zeros(3)
                v[(perm + 1) % 3] = s1 * 1.0
                v[(perm + 2) % 3] = s2 * PHI
                verts.append(v)
    verts = np.array(verts)
    n = len(verts)
    adj = [(i, j) for i in range(n) for j in range(i + 1, n) if abs(np.linalg.norm(verts[i] - verts[j]) - 2.0) < 1e-9]
    faces = [(i, j, k) for i in range(n) for j in range(i + 1, n) for k in range(j + 1, n)
             if (i, j) in adj and (j, k) in adj and (i, k) in adj]
    five = verts
    three = np.array([verts[list(f)].mean(axis=0) for f in faces])
    two = np.array([(verts[i] + verts[j]) / 2 for i, j in adj])
    return n, len(adj), len(faces), five, three, two


def uniq_Q(vs):
    out = {}
    for v in vs:
        v = np.asarray(v, float)
        v = v / np.linalg.norm(v)
        out[round(float(Qv(v)), 6)] = out.get(round(float(Qv(v)), 6), 0) + 1
    return out


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r268 / E263 -- flavour symmetry and vacuum alignment: which Q can a symmetry give?")
    rng = np.random.default_rng(268)

    # ------------------------------------------------------------------ A
    R.section("A. Isolated symmetric directions and their Koide Q")
    # cube group O_h = 48 signed permutations; rotation axes of its 24 rotations
    axes = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            Mx = np.zeros((3, 3))
            for i in range(3):
                Mx[i, perm[i]] = signs[i]
            if np.linalg.det(Mx) > 0 and not np.allclose(Mx, np.eye(3)):
                w, V = np.linalg.eig(Mx)
                for k in range(3):
                    if abs(w[k] - 1) < 1e-9:
                        axes.append(np.real(V[:, k]))
    qo = uniq_Q(axes)
    R("  cube group (signed permutations; contains S3, A4, S4, Z3): rotation-axis directions and Q = sum v^2/(sum |v|)^2")
    for q, c in sorted(qo.items()):
        R(f"      Q = {q:.6f}  ({Fraction(q).limit_denominator(12)})")
    n, ne, nf, five, three, two = icosa_axes()
    R(f"  icosahedral group A5 (vertices {n}, edges {ne}, faces {nf}); axes in the standard Cartesian frame:")
    for name, vs in (("5-fold (vertices)", five), ("3-fold (face centres)", three), ("2-fold (edge midpoints)", two)):
        q = uniq_Q(vs)
        R(f"      {name:24s}: " + ", ".join(f"Q = {k:.6f}" for k in sorted(q)))
    allq = sorted(set(list(qo) + [k for vs in (five, three, two) for k in uniq_Q(vs)]))
    near = min(allq, key=lambda x: abs(x - 2 / 3))
    R(f"  nearest symmetric value to 2/3: Q = {near:.6f}  (miss {abs(near - 2 / 3):.3f} = {abs(near - 2 / 3) / 5.1e-6:,.0f} x the measurement precision)")
    R("  => Koide's cone is not an axis of any of these groups.  (Only in the cube group with a 2-fold symmetry (a,a,b) is a")
    R("     whole LINE of directions fixed; a symmetric point along that line would still need a second condition.)")

    # ------------------------------------------------------------------ B
    R.section("B. Random O_h-symmetric potentials: where do the minima fall?")
    R("  On the unit sphere the O_h invariants are generated by e2 = sum_{i<j} v_i^2 v_j^2 (degree 4) and e3 = (v1 v2 v3)^2 (degree 6)")
    R("  (degree 6 sum v^6 is a combination of 1, e2, e3).  A polynomial potential of degree <= 6 is LINEAR in (e2, e3).")
    ng = 130
    th = np.linspace(0, math.pi / 2, ng)
    ph = np.linspace(0, math.pi / 2, ng)
    T, Pp = np.meshgrid(th, ph, indexing="ij")
    X = (np.sin(T) * np.cos(Pp)).ravel()
    Y = (np.sin(T) * np.sin(Pp)).ravel()
    Z = np.cos(T).ravel()
    V = np.stack([X, Y, Z], axis=1)
    e2 = X ** 2 * Y ** 2 + X ** 2 * Z ** 2 + Y ** 2 * Z ** 2
    e3 = (X * Y * Z) ** 2
    Qg = Qv(V)
    classes = {
        "degree <= 6   : a e2 + b e3": [e2, e3],
        "degree <= 8   : + c e2^2": [e2, e3, e2 ** 2],
        "degree <= 12  : + e2^3, e2 e3, e3^2": [e2, e3, e2 ** 2, e2 ** 3, e2 * e3, e3 ** 2],
    }
    ncp = 20_000
    Qmins = {}
    for name, basis in classes.items():
        B_ = np.stack(basis, axis=0)           # nb x npts
        co = rng.normal(size=(ncp, B_.shape[0]))
        Qm = np.empty(ncp)
        for s0 in range(0, ncp, 1000):
            Vang = co[s0:s0 + 1000] @ B_
            Qm[s0:s0 + 1000] = Qg[np.argmin(Vang, axis=1)]
        Qmins[name] = Qm
        at = [np.mean(np.abs(Qm - q) < 0.01) for q in (1 / 3, 0.5, 1.0)]
        interior = 1 - sum(at)
        inb = (Qm > 0.64) & (Qm < 0.69)
        dens = np.mean(inb) / 0.05
        R(f"    {name}: minimum at Q = 1/3: {at[0]:.3f}, 1/2: {at[1]:.3f}, 1: {at[2]:.3f}, generic direction: {interior:.3f};"
          f" density of Q near 2/3: {dens:.2f}/unit -> P(within 5.1e-6) ~ {dens * 1.02e-5:.1e}")
    R("  Result 1: for potentials up to degree 6 (V linear in e2, e3) the minimum was a symmetric point (Q = 1/3, 1/2 or 1) in all")
    R("            20,000 random couplings, never a generic direction (computed on a 130 x 130 grid of the octant; a linear")
    R("            functional of (e2, e3) finds only corner points of the image of the sphere).")
    R("  Result 2: only at degree >= 8 do generic directions appear, and then Q is spread over (1/3, 1) by the couplings, with")
    R("            a smooth density: the chance to land within the measured precision of 2/3 is ~1e-5, as for a random triple.")
    R("            A symmetric potential gives a direction through its couplings, not through the symmetry.")

    # ------------------------------------------------------------------ C
    R.section("C. Is the Brannen phase delta = 2/9 rad a symmetry angle?")
    d = 2 / 9
    best = []
    for q in range(1, 61):
        for p in range(0, q + 1):
            val = p * math.pi / q
            if val > 0:
                best.append((abs(val - d) / d, p, q))
    best.sort()
    seen = set()
    k = 0
    for e, p, q in best:
        fr = Fraction(p, q)
        if fr in seen:
            continue
        seen.add(fr)
        k += 1
        R(f"    delta ~ {fr} pi = {float(fr) * math.pi:.6f}: relative miss {e:.2e}   (denominator {fr.denominator})")
        if k >= 5:
            break
    R(f"    Required precision on delta (E175): 6e-6 / 0.2222 = {6e-6 / d:.1e} relative.")
    R("    Rational multiples of pi with denominator <= 60 miss delta by at least 1e-3 relative: a topological (Z_N) flux is not")
    R("    the origin of delta = 2/9; 2/9 rad would need to be a dimensionless number of the medium, not an angle of its symmetry.")

    # ------------------------------------------------------------------ D
    R.section("D. 'Equipartition' as a potential: how tuned is it?")
    R("    Q = 2/3  <=>  x = y, x = (Tr Phi)^2/3 (singlet norm^2) and y = Tr Phi_8^2 (octet norm^2) of the root matrix Phi.")
    R("    A general U(3) quartic: V4 = A (Tr Phi^2)^2 + B (Tr Phi)^2 Tr Phi^2 + C (Tr Phi)^4.  At fixed Tr Phi^2 = 1 this is")
    R("    A + 3B x + 9C x^2, minimum at x* = -B/(6C) (C > 0).  Koide (x* = 1/2) needs  B = -3C  exactly;  the perfect square")
    R("    lambda ((4/3)(Tr Phi)^2 - Tr Phi^2)^2 has (A, B, C) = (1, -4/3, 4/9) and does it by construction.")
    a, b, c = rng.normal(size=(3, 200_000))
    x_star = -b / (6 * np.abs(c))
    ok = (x_star > 0) & (x_star < 1)
    f_oct = 1 - x_star[ok]
    Qr = 1 / 3 + (2 / 3) * f_oct
    R(f"    random (B, C) with C > 0: interior minima in {np.mean(ok) * 100:.0f} % of cases; density of Q near 2/3: "
      f"{np.mean(np.abs(Qr - 2 / 3) < 0.01) / 0.02 * np.mean(ok):.2f} per unit Q; P(within 5.1e-6) ~ {np.mean(np.abs(Qr - 2 / 3) < 0.01) / 0.02 * np.mean(ok) * 1.02e-5:.1e}")
    R("    So 'equipartition' is one relation B = -3C among couplings that U(3) does not relate; it is not forced.")

    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].hist(Qmins["degree <= 12  : + e2^3, e2 e3, e3^2"], bins=60, color=S1)
    ax[0].axvline(2 / 3, color=S2, ls="--")
    ax[0].set_xlabel("Q at the minimum of a random O_h-symmetric potential (degree <= 12)")
    ax[0].set_ylabel("count")
    ax[0].set_title("symmetry gives atoms at 1/3, 1/2, 1\n and a smooth continuum (orange: Koide)")
    ax[1].bar([str(Fraction(q).limit_denominator(12)) for q in sorted(qo)], [qo[q] for q in sorted(qo)], color=S3)
    ax[1].set_ylabel("rotation axes of the cube group")
    ax[1].set_xlabel("Q of the axis")
    ax[1].set_title("no axis has Q = 2/3")
    save_fig(fig, NAME, "overview")
    R.save()


if __name__ == "__main__":
    main()
