"""
r155 / E150 -- Derive the medium's own flow rule (agenda step 2 of 4).

Question (Shivam, via coordinator): the flow law of the medium has so far been GR's
Hamiltonian constraint, borrowed. Derive it (and the unexplained negative "volume"
term of E65) from properties of the substrate itself, or prove where that fails.

Strategy: classify substrates by two yes/no properties and derive what each forces.
  S-relabel : the medium's energy has no memory of which element is where
              (no reference shape / reference volume)          -> flow = constraint
  T-relabel : the medium has no preferred "now"; each element's clock may be
              relabelled freely (light cone c)                  -> lambda = 1, xi = 1
Then: write the resulting flow law in pure fluid language and check it on exact
collapse in 3D, plus drift and elastic-space simulations.

Parts
  P1  spatial relabelling -> momentum constraint; elastic memory -> massive/extra modes
  P2  time relabelling (linearised, sympy) -> lambda = 1 and lapse coupling = A c^2;
      "clock multiplies the cell energy" -> c_gw = c
  P3  4-scalar substrate action (Bianchi I minisuperspace) -> K.K - K^2, lambda = 1
  P4  flat-'now' flow law in fluid form (sympy identities):
        Gauss law     div F = 8 pi G rho + |w|^2/4,  F = (v div v - (v.grad) v)/2
        Euler law     D S/Dt + theta S = 4 pi G rho I  (free-falling clocks, dust)
                      => Dv/Dt = -grad P,  lap P = 4 pi G rho exactly
        Kepler river exists on flat 'now' iff lambda = 1 (theorem)
  P5  3D grid check on exact inhomogeneous collapse (LTB): Gauss law, Euler law,
      flux through cubes = enclosed mass, horizon formation
  P6  constraint drift: lambda = 1 keeps the constraints for ANY clock choice;
      lambda != 1 only for one special clock (a physical "now")
  P7  elastic memory: LIGO graviton-mass bound -> shear stiffness of space
  P8  negative volume term from links: b = -a/5 exactly; random-link lambda_eff
"""
import math
import os
import sys
import time

import numpy as np
import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report, style, save_fig, S1, S2, S3, MUTED, INK_2, G0, c, hbar  # noqa: E402

SCRIPT = "r155_medium_flow_rule"
R = Report(SCRIPT)
T0 = time.time()
RNG = np.random.default_rng(155)

# ----------------------------------------------------------------------------------
# Linearised Fourier machinery: fields ~ exp(i(k z - w t)), k along z
# fields: h11 h22 h33 h12 h13 h23 n1 n2 n3 phi
# ----------------------------------------------------------------------------------
w, k = sp.symbols("omega k", positive=True)
A, lam, C, D, mu, B, cc = sp.symbols("A lambda C D mu B c", real=True)
FIELDS = ["h11", "h22", "h33", "h12", "h13", "h23", "n1", "n2", "n3", "phi"]
NF = len(FIELDS)
IDX = {f: i for i, f in enumerate(FIELDS)}


def hidx(i, j):
    i, j = min(i, j), max(i, j)
    return IDX[f"h{i+1}{j+1}"]


def vec(**coef):
    v = sp.zeros(NF, 1)
    for f, a in coef.items():
        v[IDX[f]] += a
    return v


DT = -sp.I * w                 # d/dt
DX = [0, 0, sp.I * k]          # d/dx, d/dy, d/dz


def h_vec(i, j):
    v = sp.zeros(NF, 1)
    v[hidx(i, j)] = 1
    return v


def dh(kk, i, j):
    return DX[kk] * h_vec(i, j)


def herm(u, v_):
    """quadratic form for the real Lagrangian term  Re(u^* v)"""
    return (u.conjugate() * v_.T + v_.conjugate() * u.T) / 2


def K_vec(i, j):
    """K_ij = (dot h_ij - d_i n_j - d_j n_i)/2  as a linear form"""
    v = DT * h_vec(i, j)
    v[IDX[f"n{j+1}"]] -= DX[i]
    v[IDX[f"n{i+1}"]] -= DX[j]
    return v / 2


def trace_h():
    return h_vec(0, 0) + h_vec(1, 1) + h_vec(2, 2)


def R1_vec():
    """linearised 3-curvature R1 = d_i d_j h_ij - lap h"""
    v = sp.zeros(NF, 1)
    for i in range(3):
        for j in range(3):
            v += DX[i] * DX[j] * h_vec(i, j)
    lap = sum(DX[i] ** 2 for i in range(3))
    return v - lap * trace_h()


def quad_kinetic(lam_):
    M = sp.zeros(NF, NF)
    Kt = sp.zeros(NF, 1)
    for i in range(3):
        for j in range(3):
            M += herm(K_vec(i, j), K_vec(i, j))
        Kt += K_vec(i, i)
    M -= lam_ * herm(Kt, Kt)
    return M


def quad_V2():
    """(sqrt(g) R)^(2) up to total derivatives (Fierz-Pauli spatial part)"""
    M = sp.zeros(NF, NF)
    for kk in range(3):
        for i in range(3):
            for j in range(3):
                M += -sp.Rational(1, 4) * herm(dh(kk, i, j), dh(kk, i, j))
    # + 1/2 d_i h_ij d_k h_kj
    for j in range(3):
        u = sum((dh(i, i, j) for i in range(3)), sp.zeros(NF, 1))
        M += sp.Rational(1, 2) * herm(u, u)
    # - 1/2 d_i h_ij d_j h
    for i in range(3):
        for j in range(3):
            M += -sp.Rational(1, 2) * herm(dh(i, i, j), DX[j] * trace_h())
    # + 1/4 d_i h d_i h
    for i in range(3):
        M += sp.Rational(1, 4) * herm(DX[i] * trace_h(), DX[i] * trace_h())
    return M


def quad_lapse(Cc):
    phi = vec(phi=1)
    return Cc * herm(phi, R1_vec())


def quad_elastic(mu_, B_):
    """shear memory mu (traceless strain) + bulk memory B (trace), strain = h/2"""
    M = sp.zeros(NF, NF)
    for i in range(3):
        for j in range(3):
            M += -(mu_ / 4) * herm(h_vec(i, j), h_vec(i, j))
    M += (mu_ / 12) * herm(trace_h(), trace_h())
    M += -(B_ / 8) * herm(trace_h(), trace_h())
    return M


def block_modes(M, basis):
    """number of propagating modes in a helicity block: deg_w(det)/2"""
    T = sp.Matrix.hstack(*basis)
    Mb = sp.simplify(T.H * M * T)
    det = sp.factor(sp.simplify(Mb.det()))
    if det == 0:
        return None, det
    deg = sp.degree(sp.expand(det), w)
    return deg // 2, det


# helicity bases (k along z)
TENSOR = [vec(h12=1)]                                    # x2 polarisations
VECTOR = [vec(h13=1), vec(n1=1)]                         # x2 (13 and 23)
VECTOR_GF = [vec(n1=1)]                                  # spatial gauge h13 = 0
SCALAR = [vec(h11=1, h22=1), vec(h33=1), vec(n3=1), vec(phi=1)]
SCALAR_GF = [vec(h11=1, h22=1), vec(n3=1), vec(phi=1)]   # spatial gauge h33 = 0
SCALAR_GF2 = [vec(h11=1, h22=1), vec(phi=1)]             # + time gauge n3 = 0


def count_case(name, lam_, C_, D_, mu_, B_, lapse=True, flow=True):
    M = quad_kinetic(lam_) + D_ * quad_V2() + quad_elastic(mu_, B_)
    if lapse:
        M += quad_lapse(C_)
    keep = [i for i, f in enumerate(FIELDS)
            if (lapse or f != "phi") and (flow or not f.startswith("n"))]

    def restrict(bas):
        return [b for b in bas if any(b[i] != 0 for i in keep)]

    out = {}
    for lab_, bases, mult in [("tensor", [TENSOR], 2),
                              ("vector", [VECTOR, VECTOR_GF], 2),
                              ("scalar", [SCALAR, SCALAR_GF, SCALAR_GF2], 1)]:
        res = None
        for bas in bases:
            bas = restrict(bas)
            if not bas:
                res = (0, sp.Integer(1))
                break
            n, det = block_modes(M, bas)
            if n is not None:
                res = (n, det)
                break
        out[lab_] = (mult * res[0], res[1])
    return out


# ==================================================================================
R.section("P1. Spatial relabelling symmetry -> the flow is a constraint field")
# ==================================================================================
z1, z2, z3 = sp.symbols("zeta1 zeta2 zeta3")
xi0 = sp.symbols("xi0")


def gauge_spatial(zeta):
    """delta h_ij = d_i z_j + d_j z_i, delta n_i = dot z_i  (as a field vector)"""
    d = sp.zeros(NF, 1)
    for i in range(3):
        for j in range(i, 3):
            d[hidx(i, j)] = DX[i] * zeta[j] + DX[j] * zeta[i]
        d[IDX[f"n{i+1}"]] = DT * zeta[i]
    return d


def gauge_time(xi, cval):
    """delta phi = dot xi, delta n_i = -c^2 d_i xi  (flat background: delta h = 0)"""
    d = sp.zeros(NF, 1)
    d[IDX["phi"]] = DT * xi
    for i in range(3):
        d[IDX[f"n{i+1}"]] = -cval ** 2 * DX[i] * xi
    return d


def variation(M, dvec):
    """dS = 2 Re(f^H M d): return the coefficient vector M d (must vanish for all f)"""
    return sp.simplify(M * dvec)


zeta = [z1, z2, z3]
dS = gauge_spatial(zeta)
ok_kin = variation(quad_kinetic(lam), dS) == sp.zeros(NF, 1)
ok_V2 = variation(quad_V2(), dS) == sp.zeros(NF, 1)
ok_lapse = variation(quad_lapse(C), dS) == sp.zeros(NF, 1)
var_el = variation(quad_elastic(mu, B), dS)
R("Variation under spatial relabelling  dh = d z + d z, dn = dz/dt  (k along z):")
R(f"  kinetic (K.K - lambda K^2) invariant for every lambda : {ok_kin}")
R(f"  curvature energy (sqrt g R)^(2) invariant              : {ok_V2}")
R(f"  clock coupling phi R1 invariant                         : {ok_lapse}")
nz = [sp.factor(e) for e in var_el if e != 0]
R(f"  elastic memory (mu, B) invariant                        : {len(nz) == 0}")
R(f"     non-zero pieces of its variation: {nz[:3]}")
R("  => an energy with no memory of where each element sits (no reference shape")
R("     or reference volume) is exactly what makes the flow n_i a pure constraint:")
R("     dS/dn_i = -2A d_j(K_ij - lambda delta_ij K)   (Noether's second theorem).")
R("     A medium that remembers its shape (an elastic solid) or its volume (a")
R("     fluid whose elements are counted) breaks it.")

R("")
R("Mode count by helicity (k along z; number of propagating wave modes):")
cases = [
    ("GR-like: no memory, local clocks, lambda=1, C=D=A=1", 1, 1, 1, 0, 0, True, True),
    ("shear memory (elastic solid) mu>0", 1, 1, 1, mu, 0, True, True),
    ("volume memory (counted fluid) B>0", 1, 1, 1, 0, B, True, True),
    ("shear + volume memory", 1, 1, 1, mu, B, True, True),
    ("no memory, lambda != 1 (preferred now)", lam, 1, 1, 0, 0, True, True),
    ("no memory, lambda=1, clocks tick together (no lapse)", 1, 1, 1, 0, 0, False, True),
]
MODE_TABLE = []
for (nm, l_, C_, D_, mu_, B_, lapse, flow) in cases:
    out = count_case(nm, l_, C_, D_, mu_, B_, lapse, flow)
    tot = sum(v[0] for v in out.values())
    R(f"  {nm:58s} tensor {out['tensor'][0]}  vector {out['vector'][0]}  "
      f"scalar {out['scalar'][0]}   total {tot}")
    R(f"      tensor det: {out['tensor'][1]}")
    if out['scalar'][0] or nm.startswith("no memory, lambda !="):
        R(f"      scalar det: {out['scalar'][1]}")
    MODE_TABLE.append((nm, out['tensor'][0], out['vector'][0], out['scalar'][0], tot))
R("  Measured: exactly two tensor polarisations (GW170817 etc.) -> only the")
R("  no-memory, local-clock substrate passes without tuning.")
R("  Memory does NOT add wave modes here (the flow and clocks stay auxiliary), but")
R("  shear memory gives the tensor waves a mass: w^2 = k^2 + mu (bounded in P7).")
R("  lambda != 1: scalar determinant has no w -> no linear mode, strongly coupled (E60).")
R("  Clocks that tick together (no local lapse): an extra scalar mode w^2 = 0 (E60).")

R("")
R("Static field of a mass (w = 0). Matter couples as -rho* (1 + phi), rho* = rest")
R("mass per coordinate volume (fixed by the matter itself). phi = clock-rate")
R("(Newton) potential; a = transverse space stretch (light bending); the k_i k_j part")
R("of h is a coordinate effect for test bodies.")
rho_s = sp.symbols("rho")


def static_field(lam_, mu_, B_):
    M = (quad_kinetic(lam_) + quad_V2() + quad_lapse(1) + quad_elastic(mu_, B_)).subs(w, 0)
    bas = [vec(h11=1, h22=1), vec(h33=1), vec(n3=1), vec(phi=1)]
    T = sp.Matrix.hstack(*bas)
    Mb = sp.simplify(T.H * M * T)
    J = T.T * vec(phi=-rho_s)
    for keep in ([0, 1, 3], [0, 3]):
        Mk = Mb.extract(keep, keep)
        if sp.simplify(Mk.det()) != 0:
            f = Mk.LUsolve(-J.extract(keep, [0]) / 2)
            out = dict(zip(keep, [sp.factor(sp.simplify(x)) for x in f]))
            return out.get(0), out.get(3)


STATIC = {}
for nm, args in [("GR-like", (1, 0, 0)), ("shear memory", (1, mu, 0)),
                 ("volume memory", (1, 0, B)), ("shear + volume memory", (1, mu, B))]:
    a_st, phi_st = static_field(*args)
    STATIC[nm] = (a_st, phi_st)
    R(f"  {nm:22s} a = {a_st},   phi = {phi_st}")
R("  => shear alone or volume alone: Newton's pull and light bending unchanged.")
R("     Both together: phi gains + 9 B mu rho / (4 k^4 (3B + 4 mu)) -- a potential")
R("     growing ~ r at distances beyond the graviton Compton length (P7: > 3 pc),")
R("     i.e. a correction ~ (r / 3 pc)^2 < 1e-8 inside the solar system.")

# ==================================================================================
R.section("P2. Time relabelling ('no preferred now') -> lambda = 1 and c_gw = c")
# ==================================================================================
dT = gauge_time(xi0, cc)
Mfull = A * quad_kinetic(lam) + C * quad_lapse(1) + D * quad_V2()
var_t = variation(Mfull, dT)
conds = sorted({sp.factor(e) for e in var_t if sp.simplify(e) != 0}, key=str)
R("Variation of  A(K.K - lambda K^2) + C phi R1 + D V2  under")
R("   delta phi = d xi/dt,  delta n_i = -c^2 d_i xi   (relabelling of each clock):")
for e in conds:
    R(f"   must vanish:  {e}")
sol = sp.solve([sp.numer(sp.together(e)) for e in conds], [lam, C], dict=True)
R(f"   => unique solution: {sol}")
R("   lambda = 1 exactly, and the clock coupling C = A c^2.")
R("If each element's clock rate multiplies that element's whole energy (lapse")
R("multiplies the energy density, H = int N(...)), the same functional gives the")
R("phi R1 term and the quadratic curvature energy, so D = C. Then the tensor wave")
R("speed^2 = D/A = c^2: gravitational waves travel on the same light cone as the")
R("clocks that may be relabelled.")
cgw2 = sp.simplify((D / A).subs(D, C).subs(sol[0]))
R(f"   c_gw^2 = D/A = {cgw2}")

# ==================================================================================
R.section("P3. A substrate whose action is a spacetime scalar gives lambda = 1 (Bianchi I)")
# ==================================================================================
t = sp.symbols("t")
N = sp.Function("N")(t)
a1, a2, a3 = [sp.Function(f"a{i}")(t) for i in (1, 2, 3)]
xs = sp.symbols("x y z")
coords = (t,) + xs
g = sp.diag(-N ** 2, a1 ** 2, a2 ** 2, a3 ** 2)
ginv = g.inv()


def christoffel(g, ginv, X):
    n = len(X)
    return [[[sum(ginv[a, d] * (sp.diff(g[d, b], X[cidx]) + sp.diff(g[d, cidx], X[b])
                                - sp.diff(g[b, cidx], X[d])) for d in range(n)) / 2
              for cidx in range(n)] for b in range(n)] for a in range(n)]


Gm = christoffel(g, ginv, coords)


def ricci_scalar():
    n = 4
    Rs = 0
    for b in range(n):
        for d in range(n):
            Rbd = 0
            for a in range(n):
                Rbd += sp.diff(Gm[a][b][d], coords[a]) - sp.diff(Gm[a][b][a], coords[d])
                for e in range(n):
                    Rbd += Gm[a][a][e] * Gm[e][b][d] - Gm[a][d][e] * Gm[e][b][a]
            Rs += ginv[b, d] * Rbd
    return sp.simplify(Rs)


Rs = ricci_scalar()
sqrtg = N * a1 * a2 * a3
Kd = [sp.diff(ai, t) / (N * ai) for ai in (a1, a2, a3)]   # K^i_i = adot_i/(N a_i)
KK = sum(x ** 2 for x in Kd)
Ktr = sum(Kd)
lam_s = sp.symbols("lambda_s")
# remove the total time derivative  d/dt( 2 sqrt(gamma) K )
td = sp.diff(2 * a1 * a2 * a3 * Ktr, t)
resid = sp.simplify(sqrtg * Rs - (sqrtg * (KK - lam_s * Ktr ** 2) + td))
lam_fit = sp.solve(sp.simplify(resid), lam_s)
R("sqrt(-g) R for  ds^2 = -N^2 dt^2 + a1^2 dx^2 + a2^2 dy^2 + a3^2 dz^2 equals")
R("   N sqrt(gamma)(K.K - lambda K^2) + d/dt(2 sqrt(gamma) K)   with lambda =", lam_fit)
chk = sp.simplify(resid.subs(lam_s, 1))
R(f"   residual at lambda = 1 (general N(t), a_i(t)): {chk}")
R("A substrate defined without any slicing (points random in spacetime, E80) can")
R("only build a spacetime scalar; its 3+1 form then has lambda = 1 automatically.")

# ==================================================================================
R.section("P4. The flow rule in fluid language (flat 'now'), and the Kepler theorem")
# ==================================================================================
X, Y, Z = sp.symbols("x y z", real=True)
v = [sp.Function(f"v{i}")(X, Y, Z) for i in range(3)]
Xv = (X, Y, Z)
dv = sp.Matrix(3, 3, lambda i, j: sp.diff(v[j], Xv[i]))       # dv[i,j] = d_i v_j
S = (dv + dv.T) / 2
theta = sum(dv[i, i] for i in range(3))
om = [sp.diff(v[2], Y) - sp.diff(v[1], Z), sp.diff(v[0], Z) - sp.diff(v[2], X),
      sp.diff(v[1], X) - sp.diff(v[0], Y)]
sig2 = (theta ** 2 - sum(S[i, j] ** 2 for i in range(3) for j in range(3))) / 2
F = [(v[i] * theta - sum(v[j] * dv[j, i] for j in range(3))) / 2 for i in range(3)]
divF = sum(sp.diff(F[i], Xv[i]) for i in range(3))
id1 = sp.simplify(sp.expand(divF - sig2 - sum(o ** 2 for o in om) / 4))
R("Hamiltonian constraint on a flat 'now' (gamma = delta, K_ij = -S_ij,")
R("S = symmetric part of grad v):   (theta^2 - S:S) = 16 pi G rho")
R("   i.e.  sigma_2(S) = 8 pi G rho   (sum of pairwise products of principal strain rates)")
R(f"   identity  div F - sigma_2(S) - |w|^2/4 = {id1}")
R("   with F = [ v (div v) - (v.grad) v ] / 2.  So the flow rule is a GAUSS LAW:")
R("       div F = 8 pi G rho + |w|^2 / 4")
R("   flux of F through any closed surface = 8 pi G x (enclosed mass) (+ swirl energy)")

lamv = sp.symbols("lambda", real=True)
mom = [sum(sp.diff(S[i, j], Xv[j]) for j in range(3)) - lamv * sp.diff(theta, Xv[i])
       for i in range(3)]
curl_om = [sp.diff(om[2], Y) - sp.diff(om[1], Z), sp.diff(om[0], Z) - sp.diff(om[2], X),
           sp.diff(om[1], X) - sp.diff(om[0], Y)]
id2 = [sp.simplify(sp.expand(mom[i] - ((1 - lamv) * sp.diff(theta, Xv[i]) - curl_om[i] / 2)))
       for i in range(3)]
R("")
R("Momentum constraint d_j(K_ij - lambda delta_ij K) = -8 pi G j_i on a flat 'now':")
R(f"   identity  d_j(S_ij - lambda d_ij theta) = (1-lambda) grad(theta) - curl(w)/2 : residual {id2}")
R("   lambda = 1:  curl w = 16 pi G j   (Ampere law: swirl is dragged by moving")
R("                matter; reproduces E58's frame dragging s_phi = 2GJ sin(th)/r^2)")
R("   lambda != 1, vacuum, no swirl:  grad(div v) = 0  -> the flow must be")
R("                incompressible, which cannot carry a mass's gravity (below).")

r_ = sp.symbols("r", positive=True)
vr = sp.Function("v")(r_)
Srr, Stt = sp.diff(vr, r_), vr / r_
th_r = Srr + 2 * Stt
mom_r = sp.diff(Srr - lamv * th_r, r_) + 2 * (Srr - Stt) / r_
R("")
R("Radial flow v(r) r_hat, flat 'now':")
R(f"   momentum constraint = {sp.factor(sp.simplify(mom_r))}")
sol_m = sp.dsolve(sp.Eq(sp.diff(vr, r_, 2) + 2 * sp.diff(vr, r_) / r_ - 2 * vr / r_ ** 2, 0))
R(f"   for lambda != 1 its solutions: {sol_m}")
a_, b_ = sp.symbols("a b", real=True)
vt = a_ * r_ + b_ / r_ ** 2
Ham = sp.simplify((lamv * (sp.diff(vt, r_) + 2 * vt / r_) ** 2
                   - (sp.diff(vt, r_) ** 2 + 2 * (vt / r_) ** 2)))
R(f"   Hamiltonian (lambda K^2 - K.K) on that family = {sp.expand(Ham)}  (must be 16 pi G rho)")
R("   vacuum outside a mass -> b = 0 and a^2(9 lambda - 3) = 0 -> no inflow at all.")
vk = -sp.sqrt(2 * sp.Symbol("M", positive=True) / r_)
R(f"   Kepler river v = -sqrt(2GM/r): momentum residual = "
  f"{sp.factor(sp.simplify(mom_r.subs(vr, vk).doit()))}")
R("THEOREM: a medium flowing through flat space can carry a mass's gravity (the")
R("Kepler river r v^2 = 2GM) if and only if lambda = 1. With lambda != 1 the only")
R("flat-'now' flows are uniform cosmic expansion. 'Gravity is flow' therefore")
R("REQUIRES the exact negative volume coefficient, i.e. time-relabelling symmetry.")
R("(With lambda != 1 a mass's field still exists, but as a medium at rest in")
R(" curved space, K_ij = 0 -- not as a flow.)")

# Euler form (free-falling clocks alpha = 1, dust)
R("")
R("Evolution on a flat 'now' with free-falling clocks (lapse 1, dust), from ADM:")
R("   dK/dt = -DDalpha + alpha(R_ij - 2KK + K K_ij) - 8piG alpha(S_ij - g(S-rho)/2) + L_beta K")
R("   with beta = -v, K = -S, irrotational flow:")
R("       D S_ij/Dt + theta S_ij = 4 pi G rho delta_ij")
R("   Compare Euler's equation for the velocity gradient, D S/Dt = -S.S - Hess(P):")
R("       Hess(P) = theta S - S.S - 4 pi G rho I ,  trace: lap P = 2 sigma_2 - 12 pi G rho")
R("       = 16 pi G rho - 12 pi G rho = 4 pi G rho   -> Newton's potential, exactly.")
# spherical sympy check of the Euler form on LTB (marginally bound)
tt, rr = sp.symbols("t r", positive=True)
m = sp.Function("m")(tt, rr)
v_ltb = -sp.sqrt(2 * m / rr)
rho_ltb = sp.diff(m, rr) / (4 * sp.pi * rr ** 2)
# mass conservation for dust carried by v:  dm/dt + v dm/dr = 0
sub_mt = {sp.diff(m, tt): -v_ltb * sp.diff(m, rr)}
Srr_l = sp.diff(v_ltb, rr)
Stt_l = v_ltb / rr
th_l = Srr_l + 2 * Stt_l
Gauss_res = sp.simplify((2 * Srr_l * Stt_l + Stt_l ** 2) - 8 * sp.pi * rho_ltb)
Erad = sp.diff(Srr_l, tt) + v_ltb * sp.diff(Srr_l, rr) + th_l * Srr_l - 4 * sp.pi * rho_ltb
Etan = sp.diff(Stt_l, tt) + v_ltb * sp.diff(Stt_l, rr) + th_l * Stt_l - 4 * sp.pi * rho_ltb
mt2 = sp.diff(-v_ltb * sp.diff(m, rr), rr)   # d/dr of dm/dt
sub2 = {sp.diff(m, tt, rr): mt2, sp.diff(m, rr, tt): mt2}
Erad_s = sp.simplify(Erad.subs(sub2).subs(sub_mt))
Etan_s = sp.simplify(Etan.subs(sub2).subs(sub_mt))
R("   exact check on inhomogeneous marginally-bound dust collapse (LTB), G = c = 1,")
R("   v = -sqrt(2 m(t,r)/r), dm/dt + v dm/dr = 0:")
R(f"     Gauss law residual        : {Gauss_res}")
R(f"     Euler law radial residual : {Erad_s}")
R(f"     Euler law tangential resid: {Etan_s}")

# ==================================================================================
R.section("P5. 3D grid check on exact inhomogeneous collapse (Cartesian, no symmetry used)")
# ==================================================================================
# G = c = 1, total mass M = 1, initial radius R0 = 10. Profile rho0(r) ~ (1 - r^2/R0^2)^2 + core.
M_tot, R0 = 1.0, 10.0
r0 = np.linspace(1e-4, R0, 4000)
prof = (1 - (r0 / R0) ** 2) ** 2 * (1 + 3 * np.exp(-(r0 / 3.0) ** 2))
mr = np.concatenate([[0], np.cumsum(0.5 * (prof[1:] * r0[1:] ** 2 + prof[:-1] * r0[:-1] ** 2)
                                    * np.diff(r0))])
mr *= M_tot / mr[-1]


def shells_at(tq):
    """marginally bound LTB: R(t)^(3/2) = r0^(3/2) - (3/2) sqrt(2 m) t"""
    base = r0 ** 1.5 - 1.5 * np.sqrt(2 * mr) * tq
    ok = base > 0
    Rt = np.where(ok, np.clip(base, 1e-30, None) ** (2 / 3), 0.0)
    return Rt, ok


t_crunch_center = (r0[1] ** 1.5) / (1.5 * math.sqrt(2 * mr[1]))
t_crunch_edge = R0 ** 1.5 / (1.5 * math.sqrt(2 * M_tot))
R(f"Initial radius {R0}, mass {M_tot} (G=c=1, so 2GM = 2). Shell-crossing-free profile.")
R(f"   centre reaches zero size at t = {t_crunch_center:.3f}; edge at t = {t_crunch_edge:.3f}")


def v_of_R(Rq, tq):
    Rt, ok = shells_at(tq)
    Rt, mm = Rt[ok], mr[ok]
    o = np.argsort(Rt)
    Rt, mm = Rt[o], mm[o]
    m_at = np.interp(Rq, Rt, mm, left=0.0, right=M_tot)
    return -np.sqrt(2 * m_at / np.maximum(Rq, 1e-12)), m_at


def rho_of_R(Rq, tq):
    Rt, ok = shells_at(tq)
    Rt, mm = Rt[ok], mr[ok]
    o = np.argsort(Rt)
    Rt, mm = Rt[o], mm[o]
    dm = np.gradient(mm, Rt)
    return np.interp(Rq, Rt, dm, left=0.0, right=0.0) / (4 * np.pi * np.maximum(Rq, 1e-12) ** 2)


def grid_check(n, tq, L=16.0):
    x = (np.arange(n) - (n - 1) / 2) * (2 * L / n)
    h = x[1] - x[0]
    Xg, Yg, Zg = np.meshgrid(x, x, x, indexing="ij")
    Rg = np.sqrt(Xg ** 2 + Yg ** 2 + Zg ** 2)
    vmag, _ = v_of_R(Rg, tq)
    V = [vmag * Xg / Rg, vmag * Yg / Rg, vmag * Zg / Rg]

    def d(f, ax):   # 4th-order central differences
        return (-np.roll(f, -2, ax) + 8 * np.roll(f, -1, ax) - 8 * np.roll(f, 1, ax)
                + np.roll(f, 2, ax)) / (12 * h)

    G_ = [[d(V[j], i) for j in range(3)] for i in range(3)]   # G_[i][j] = d_i v_j
    th = G_[0][0] + G_[1][1] + G_[2][2]
    Fv = [0.5 * (V[i] * th - sum(V[j] * G_[j][i] for j in range(3))) for i in range(3)]
    divF = sum(d(Fv[i], i) for i in range(3))
    rho = rho_of_R(Rg, tq)
    # tidal / Euler check: lap P = 2 sigma2 - 12 pi rho should equal 4 pi rho
    Ssq = sum((0.5 * (G_[i][j] + G_[j][i])) ** 2 for i in range(3) for j in range(3))
    lapP = (th ** 2 - Ssq) - 12 * np.pi * rho
    # dust region away from the grid edge, centre, and the non-smooth surface
    Rt, ok = shells_at(tq)
    Rsurf = Rt[ok].max() if ok.any() else 0
    mask = (Rg > 4 * h) & (Rg < min(L - 4 * h, 0.85 * Rsurf))
    scale = 8 * np.pi * np.abs(rho[mask]).max()
    e1 = np.abs(divF[mask] - 8 * np.pi * rho[mask]).max() / scale
    e2 = np.abs(lapP[mask] - 4 * np.pi * rho[mask]).max() / (4 * np.pi * np.abs(rho[mask]).max())
    # flux through cubes (non-spherical surfaces): Gauss law -> 8 pi * enclosed mass
    flux = []
    wts = np.ones(n)
    for half in [3.0, 5.0, 7.0, 9.0, 12.0]:
        i0 = np.argmin(np.abs(x + half)); i1 = np.argmin(np.abs(x - half))
        sl = slice(i0, i1 + 1)
        wt = np.ones(i1 - i0 + 1); wt[0] = wt[-1] = 0.5     # trapezoid weights
        W2 = np.outer(wt, wt) * h * h
        fx = ((Fv[0][i1, sl, sl] - Fv[0][i0, sl, sl]) * W2).sum()
        fy = ((Fv[1][sl, i1, sl] - Fv[1][sl, i0, sl]) * W2).sum()
        fz = ((Fv[2][sl, sl, i1] - Fv[2][sl, sl, i0]) * W2).sum()
        W3 = np.einsum("i,j,k->ijk", wt, wt, wt) * h ** 3
        menc = (rho[sl, sl, sl] * W3).sum()
        flux.append((x[i1], fx + fy + fz, 8 * np.pi * menc))
    return e1, e2, flux, h


T_SNAP = [0.0, 0.5 * t_crunch_center, 0.9 * t_crunch_center]
GRID = {}
for tq in T_SNAP:
    for n in (64, 96, 128):
        e1, e2, flux, h = grid_check(n, tq)
        GRID[(tq, n)] = (e1, e2, flux, h)
        R(f"   t = {tq:6.2f}  N = {n:3d}^3 (h = {h:.3f}):  Gauss-law max rel. error {e1:.2e};"
          f"  Newton-trace (lap P = 4 pi G rho) error {e2:.2e}")
R("   Flux of F through cubes (half-width s) vs 8 pi G x enclosed mass, N = 128:")
for tq in T_SNAP:
    for (s_, fl, me) in GRID[(tq, 128)][2]:
        R(f"     t = {tq:6.2f}  s = {s_:5.2f}  flux = {fl:8.4f}   8 pi M_enc = {me:8.4f}"
          f"   ratio {fl / me if me else float('nan'):.4f}")
# convergence order of Gauss law
for tq in T_SNAP:
    e64, e128 = GRID[(tq, 64)][0], GRID[(tq, 128)][0]
    R(f"   convergence order at t = {tq:.2f}: {math.log(e64 / e128, 2):.2f}")

# horizon: where |v| = c (=1) -> R = 2 m(R)
t_h = np.linspace(0, 0.999 * t_crunch_edge, 400)
hor = []
for tq in t_h:
    Rt, ok = shells_at(tq)
    Rt_, mm = Rt[ok], mr[ok]
    o = np.argsort(Rt_)
    Rt_, mm = Rt_[o], mm[o]
    inside = Rt_ < 2 * mm
    hor.append(Rt_[inside].max() if inside.any() else np.nan)
hor = np.array(hor)
first = np.argmax(~np.isnan(hor)) if np.any(~np.isnan(hor)) else None
if first is not None:
    R(f"   flow first exceeds light speed (horizon forms) at t = {t_h[first]:.3f}"
      f" at R = {hor[first]:.3f}; final horizon R -> 2GM = {np.nanmax(hor):.3f}")

# ==================================================================================
R.section("P6. Path independence: constraints kept for ANY clock choice only if lambda = 1")
# ==================================================================================
# linearised ADM on a 3D periodic box, shift = 0 gauge, lapse phi(x,t) chosen at will.
# variables in Fourier space: h_ij, P_ij = A(K_ij - lambda delta K). A = C = D = 1 (c = 1).
n6 = 12
kk1 = 2 * np.pi * np.fft.fftfreq(n6, d=1.0 / n6) / n6
KX, KY, KZ = np.meshgrid(kk1, kk1, kk1, indexing="ij")
KV = np.stack([KX, KY, KZ])
K2 = (KV ** 2).sum(0)
K2s = np.where(K2 == 0, 1, K2)
I3 = np.eye(3)


def sym(Mx):
    return 0.5 * (Mx + np.swapaxes(Mx, 0, 1))


def tt_project(Mx):
    P = I3[:, :, None, None, None] - KV[:, None] * KV[None, :] / K2s
    P[:, :, K2 == 0] = 0
    out = np.einsum("ik...,jl...,kl...->ij...", P, P, Mx)
    tr = np.einsum("ij...,ij...->...", P, Mx)
    return out - 0.5 * P * tr


def rand_field(shape):
    f = RNG.normal(size=shape) + 1j * RNG.normal(size=shape)
    return f * np.exp(-K2 / 0.8)


def dV2(hh):
    """-(delta/delta h) of the curvature energy: minus linearised spatial Einstein tensor"""
    # Fourier: d_i -> i k_i.  G1_ij = linearised Einstein tensor of h (3D)
    kk = KV
    tr = np.einsum("ii...->...", hh)
    kh = np.einsum("k...,kj...->j...", kk, hh)        # k_k h_kj
    kkh = np.einsum("i...,i...->...", kk, kh)          # k_i k_j h_ij
    Rij = 0.5 * (-(kk[:, None] * kh[None, :]) - (kk[None, :] * kh[:, None])
                 + K2 * hh + kk[:, None] * kk[None, :] * tr)
    Rs = -kkh + K2 * tr     # R1 = d_i d_j h_ij - lap h
    return -(Rij - 0.5 * I3[:, :, None, None, None] * Rs)


def evolve(lam_val, lapse_mode, T=6.0, dt=0.01):
    # initial data satisfying both constraints: TT + spatial-gauge h, TT + scalar K
    h = tt_project(sym(rand_field((3, 3, n6, n6, n6))))
    zeta = rand_field((3, n6, n6, n6))
    h = h + 1j * (KV[:, None] * zeta[None, :] + KV[None, :] * zeta[:, None])
    chi = rand_field((n6, n6, n6))
    psi = (1 - lam_val) / (3 * lam_val - 1) * (-K2) * chi
    Kx = tt_project(sym(rand_field((3, 3, n6, n6, n6)))) \
        - KV[:, None] * KV[None, :] * chi + I3[:, :, None, None, None] * psi
    trK = np.einsum("ii...->...", Kx)
    P = Kx - lam_val * I3[:, :, None, None, None] * trK
    phis = [rand_field((n6, n6, n6)) for _ in range(3)]
    freqs = [0.7, 1.3, 2.1]

    def lapse(t_, hh, PP):
        if lapse_mode == "zero":
            return np.zeros((n6, n6, n6), complex)
        if lapse_mode == "random":
            return sum(p * math.sin(f_ * t_ + 0.3 * i) for i, (p, f_) in enumerate(zip(phis, freqs)))
        raise ValueError(lapse_mode)

    def rhs(t_, hh, PP):
        phi = lapse(t_, hh, PP)
        trP = np.einsum("ii...->...", PP)
        Kq = PP + lam_val / (1 - 3 * lam_val) * I3[:, :, None, None, None] * trP
        dh = 2 * Kq
        dP = (-KV[:, None] * KV[None, :] + K2 * I3[:, :, None, None, None]) * phi + dV2(hh)
        return dh, dP

    def constraints(hh, PP):
        trh = np.einsum("ii...->...", hh)
        R1 = -np.einsum("i...,j...,ij...->...", KV, KV, hh) + K2 * trh
        Mi = np.einsum("j...,ij...->i...", KV, PP)
        return np.abs(R1).max(), np.abs(Mi).max()

    out = []
    tcur = 0.0
    nsteps = int(T / dt)
    for s in range(nsteps + 1):
        if s % 10 == 0:
            out.append((tcur,) + constraints(h, P))
        k1 = rhs(tcur, h, P)
        k2 = rhs(tcur + dt / 2, h + dt / 2 * k1[0], P + dt / 2 * k1[1])
        k3 = rhs(tcur + dt / 2, h + dt / 2 * k2[0], P + dt / 2 * k2[1])
        k4 = rhs(tcur + dt, h + dt * k3[0], P + dt * k3[1])
        h = h + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        P = P + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        tcur += dt
    return np.array(out)


# sanity of dV2: spatial gauge mode must be force-free, and R1 must not be sourced
DRIFT = {}
for lam_val in (1.0, 1.05, 0.9):
    for mode in ("zero", "random"):
        arr = evolve(lam_val, mode)
        DRIFT[(lam_val, mode)] = arr
        R(f"   lambda = {lam_val:4.2f}, clock choice = {mode:6s}: max |R1| over t in [0,6]"
          f" = {arr[:, 1].max():.2e}  (start {arr[0, 1]:.1e});  max momentum-constraint"
          f" = {arr[:, 2].max():.2e}")
R("   lambda = 1: the lapse ('now') can be chosen at will and the constraints stay")
R("   satisfied -> the evolution does not depend on how the medium is sliced.")
R("   lambda != 1: they drift for every generic clock choice; keeping them needs the")
R("   lapse to obey an extra equation, i.e. a physical, preferred 'now'.")

# ==================================================================================
R.section("P7. Elastic memory of space: graviton mass bound -> shear stiffness of space")
# ==================================================================================
# TT action (c^4/64 pi G)[hdot^2/c^2 - (grad h)^2] - (mu/4) h^2  ->  (m_g c/hbar)^2 = 16 pi G mu/c^4
eV_J = 1.602176634e-19
mg_eV = 1.27e-23                     # LVK GWTC-3 tests of GR, 90% upper bound
mgc2 = mg_eV * eV_J
mu_max = mgc2 ** 2 * c ** 2 / (16 * math.pi * G0 * hbar ** 2)
P_planck = c ** 7 / (hbar * G0 ** 2)
R(f"   LIGO-Virgo-KAGRA (GWTC-3): m_g < {mg_eV:.2e} eV/c^2")
R(f"   => shear modulus of space mu < {mu_max:.2e} Pa")
R(f"      Planck pressure c^7/(hbar G^2) = {P_planck:.2e} Pa ; ratio mu/P_Planck < {mu_max / P_planck:.1e}")
STIFF = [("Planck pressure", P_planck), ("diamond (shear)", 5.3e11), ("steel (shear)", 7.9e10),
         ("space, max allowed", mu_max), ("rubber", 6e5)]
for nm, val in STIFF:
    R(f"      {nm:22s} {val:.2e} Pa")
R("   A Planck-scale solid would have mu ~ P_Planck; space must be at least 10^104")
R("   times less rigid -- no shape memory at all, as P1 requires.")
# volume memory: scalar graviton (from P1 count) -> treat as a Yukawa scalar
R("   Volume memory (a counted fluid, B > 0): adds the scalar mode found in P1. Its")
R("   bound depends on how it couples to matter; not pursued here.")

# ==================================================================================
R.section("P8. The negative volume term from links (E65): b = -a/5 exactly")
# ==================================================================================
aL, bL = sp.symbols("a b", real=True)
# <(nKn)^2> = (K^2 + 2 K.K)/15  (E65).  a<..> + b K^2 = (2a/15) K.K + (a/15 + b) K^2
lam_eff = sp.simplify(-(aL / 15 + bL) / (2 * aL / 15))
bsol = sp.solve(sp.Eq(lam_eff, 1), bL)
R(f"   link term a<(n.K.n)^2> + volume term b K^2 has lambda_eff = {lam_eff}")
R(f"   time relabelling (lambda = 1) => b = {bsol[0]}   (E65's 15/2 and -3/2 are this ratio)")
R("   So the volume term must be NEGATIVE and exactly one fifth of the link coefficient.")
R("   It is a kinetic (rate) term, not a compression energy: the medium's volume")
R("   change plays the role of its clock (York time), just as -E^2 sits in a particle's")
R("   mass shell -E^2 + p^2 + m^2 = 0 because of reparametrising its proper time.")

# finite random-link cells: lambda_eff scatter
NL = [6, 12, 24, 48, 96, 192, 384, 768]
LAM_STATS = []
for nl in NL:
    lams = []
    for trial in range(200):
        nvec = RNG.normal(size=(nl, 3))
        nvec /= np.linalg.norm(nvec, axis=1, keepdims=True)
        # fit kinetic(K) = alpha K.K + beta K^2 over random symmetric K
        rows, rhs_ = [], []
        for _ in range(30):
            Km = RNG.normal(size=(3, 3)); Km = 0.5 * (Km + Km.T)
            link = (15 / 2) * np.mean(np.einsum("ni,ij,nj->n", nvec, Km, nvec) ** 2)
            vol = -1.5 * np.trace(Km) ** 2
            rows.append([np.sum(Km * Km), np.trace(Km) ** 2]); rhs_.append(link + vol)
        coef, *_ = np.linalg.lstsq(np.array(rows), np.array(rhs_), rcond=None)
        lams.append(-coef[1] / coef[0])
    lams = np.array(lams)
    LAM_STATS.append((nl, lams.mean(), lams.std()))
    R(f"   N = {nl:4d} random links per cell: lambda_eff = {lams.mean():.4f} +/- {lams.std():.4f}")
slope = np.polyfit(np.log([s[0] for s in LAM_STATS]), np.log([s[2] for s in LAM_STATS]), 1)
R(f"   scatter ~ N^{slope[0]:.2f}  (cell-to-cell; averages out over many cells)")
R("   BBN: G_cosmo/G_N = 2/(3 lambda - 1) within 1/8  ->  0.926 < lambda < 1.095")

R("")
R(f"[runtime {time.time() - T0:.1f} s]")
R.save()

# ==================================================================================
# Figures
# ==================================================================================
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
style(plt)

fig, ax = plt.subplots(2, 3, figsize=(15, 9))

# (a) collapse: flow speed profiles and horizon
a0 = ax[0, 0]
Rq = np.linspace(0.05, 16, 600)
for tq, col, lab_ in zip(T_SNAP, (S1, S2, S3), ("start", "half-way", "late")):
    vv, _ = v_of_R(Rq, tq)
    a0.plot(Rq, -vv, color=col, label=f"{lab_} (t = {tq:.1f})")
a0.axhline(1, color=MUTED, ls="--", lw=1)
a0.text(15.8, 1.03, "light speed", ha="right", va="bottom", color=INK_2, fontsize=8)
a0.set_xlabel("distance from centre R (GM/c² units)")
a0.set_ylabel("inflow speed |v| / c")
a0.set_title("Collapsing cloud: the medium's inflow")
a0.legend(loc="upper right", fontsize=8)
a0.set_ylim(0, 1.6)

# (b) Gauss law: flux through cubes vs 8 pi M_enc
a1 = ax[0, 1]
for tq, col, mk in zip(T_SNAP, (S1, S2, S3), ("o", "s", "^")):
    fl = GRID[(tq, 128)][2]
    a1.plot([f[2] for f in fl], [f[1] for f in fl], mk, color=col, ms=7,
            label=f"t = {tq:.1f}")
lim = max(f[2] for tq in T_SNAP for f in GRID[(tq, 128)][2]) * 1.08
a1.plot([0, lim], [0, lim], color=MUTED, ls="--", lw=1)
a1.set_xlabel("8πG × mass inside the cube")
a1.set_ylabel("flux of F through the cube")
a1.set_title("Flow rule is a Gauss law (cubes, 3D grid)")
a1.legend(loc="upper left", fontsize=8)

# (c) grid convergence of Gauss + Newton-trace
a2 = ax[0, 2]
ns = [64, 96, 128]
for tq, col in zip(T_SNAP, (S1, S2, S3)):
    a2.loglog([GRID[(tq, n)][3] for n in ns], [GRID[(tq, n)][0] for n in ns], "o-",
              color=col, label=f"t = {tq:.1f}")
a2.set_xlabel("grid spacing h")
a2.set_ylabel("max relative error of div F = 8πGρ")
a2.set_title("3D check of the Gauss law converges")
a2.legend(loc="upper left", fontsize=8)

# (d) constraint drift
a3 = ax[1, 0]
for (lam_val, col) in zip((1.0, 1.05, 0.9), (S1, S2, S3)):
    arr = DRIFT[(lam_val, "random")]
    a3.semilogy(arr[:, 0], np.maximum(arr[:, 1], 1e-17), color=col,
                label=f"λ = {lam_val:g}")
a3.set_xlabel("time")
a3.set_ylabel("max |Hamiltonian constraint|")
a3.set_title("Arbitrary 'now': constraint kept only at λ = 1")
a3.legend(loc="center right", fontsize=8)

# (e) BBN band for lambda + link scatter
a4 = ax[1, 1]
lgrid = np.linspace(0.8, 1.3, 400)
a4.plot(lgrid, 2 / (3 * lgrid - 1), color=S1, label="G_cosmo / G_N = 2/(3λ−1)")
a4.axhspan(7 / 8, 9 / 8, color=S3, alpha=0.15, label="nucleosynthesis allowed")
a4.axvline(1, color=MUTED, ls="--", lw=1)
a4.text(1.005, 1.32, "λ = 1: forced by\nno preferred 'now'", fontsize=8, color=INK_2, va="top")
a4.set_xlabel("volume-term coefficient λ")
a4.set_ylabel("cosmic / local strength of gravity")
a4.set_title("A preferred 'now' would let λ drift")
a4.set_ylim(0.6, 1.4)
a4.legend(loc="lower left", fontsize=8)

# (f) stiffness bar chart
a5 = ax[1, 2]
names = [s[0] for s in STIFF][::-1]
vals = [s[1] for s in STIFF][::-1]
cols = [S2 if "space" in n_ else MUTED for n_ in names]
a5.barh(range(len(vals)), np.log10(vals), color=cols)
a5.set_yticks(range(len(vals)))
a5.set_yticklabels(names)
a5.set_xlabel("log10 shear stiffness (Pa)")
a5.set_title("Space must be softer than steel (LIGO)")
for i_, v_ in enumerate(vals):
    a5.text(np.log10(v_) + 1, i_, f"{v_:.0e}", va="center", fontsize=8, color=INK_2)
a5.set_xlim(0, 125)

fig.suptitle("E150: the medium's own flow rule — what substrate symmetries force", fontsize=13,
             fontweight="bold")
fig.tight_layout()
save_fig(fig, SCRIPT, "overview")
print(f"[done {time.time() - T0:.1f} s]")
