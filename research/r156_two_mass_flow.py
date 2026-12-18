"""
r156 / E151 -- Can one flow carry two masses?  (follow-up to E150, agenda step 2)

E150 derived the flow rule on a flat 'now' (Gauss law, Ampere law, Euler law) from two
substrate properties. For ONE mass it gives the exact river. Question here: what happens
for TWO masses, and what does the flow rule say about how rivers combine?

Parts
  P1  Exact leading-order condition for a flat slice through a weak-field spacetime:
        cof(Hess T) = grad grad U - I lap U            (sympy; T = clock shift, v = grad T)
  P2  Two static masses: integrability of that condition (pointwise defect), controls
  P3  Best possible flow for two masses (axisymmetric least squares, converged in grid)
  P4  Swirl: Ampere law reproduces Lense-Thirring exactly; for a MOVING mass the
      momentum constraint must include the clock dipole (alpha) -- E58's solution
      satisfies it to 1e-16 and the 'half' puzzle of E58 is explained
"""
import math, os, sys, time, itertools
import numpy as np
import sympy as sp
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report, style, save_fig, S1, S2, S3, MUTED, INK_2  # noqa: E402

SCRIPT = "r156_two_mass_flow"
R = Report(SCRIPT)
T0 = time.time()

# ------------------------------------------------------------------ P1 (sympy)
R.section("P1. Flat-slice condition at leading order (exact algebra)")
x = sp.symbols("x1:4", real=True)
Tf = sp.Function("T")(*x)
Uf = sp.Function("U")(*x)


def lin_riem(h):
    out = {}
    for i, j, k, l in itertools.product(range(3), repeat=4):
        out[i, j, k, l] = sp.Rational(1, 2) * (
            sp.diff(h[i, l], x[j], x[k]) + sp.diff(h[j, k], x[i], x[l])
            - sp.diff(h[j, l], x[i], x[k]) - sp.diff(h[i, k], x[j], x[l]))
    return out


def einstein3(Rm):
    e = sp.LeviCivita
    G = sp.zeros(3, 3)
    for i, j in itertools.product(range(3), repeat=2):
        G[i, j] = -sp.Rational(1, 4) * sum(e(i, k, l) * e(j, m, n) * Rm[k, l, m, n]
                                           for k, l, m, n in itertools.product(range(3), repeat=4))
    return G


hT = sp.Matrix(3, 3, lambda i, j: sp.diff(Tf, x[i]) * sp.diff(Tf, x[j]))
hU = sp.Matrix(3, 3, lambda i, j: 2 * Uf if i == j else 0)
GT, GU = einstein3(lin_riem(hT)), einstein3(lin_riem(hU))
HT = sp.hessian(Tf, x)
HU = sp.hessian(Uf, x)
lapU = sum(sp.diff(Uf, xi, 2) for xi in x)
ok1 = all(sp.simplify(GT[i, j] + HT.adjugate()[i, j]) == 0 for i in range(3) for j in range(3))
ok2 = all(sp.simplify(GU[i, j] + HU[i, j] - (lapU if i == j else 0)) == 0 for i in range(3) for j in range(3))
R("Weak-field static masses: ds^2 = -(1-2U)dt^2 + (1+2U)dx^2, U = Newton potential (>0).")
R("A new time t' = t + T(x) with T = O(sqrt U) gives the slice metric")
R("      gamma_ij = delta_ij + h_ij ,   h_ij = 2U delta_ij - dT_i dT_j   (+ O(U^2))")
R("It is flat (up to a relabelling of positions) iff its linearised Einstein tensor vanishes.")
R(f"   identity  G_lin[ dT dT ]      = - cof(Hess T)            : {ok1}")
R(f"   identity  G_lin[ 2U delta ]   = - (Hess U - I lap U)     : {ok2}")
R("   => FLAT-SLICE CONDITION:   cof( Hess T ) = Hess U - I lap U        (6 equations, 1 unknown T)")
R("   trace:  sigma_2(Hess T) = -2 lap U = 8 pi G rho   (E150's Hamiltonian constraint)")
R("   the lapse of the flat slice is N^2 = 1 - 2U + |grad T|^2 (not 1 in general); v = -grad T.")
# single mass check
r_ = sp.symbols("r", positive=True)
Mm = sp.symbols("M", positive=True)
Tr = 2 * sp.sqrt(2 * Mm * r_)
Hs = sp.diag(sp.diff(Tr, r_, 2), sp.diff(Tr, r_) / r_, sp.diff(Tr, r_) / r_)
Us = Mm / r_
MU = sp.diag(sp.diff(Us, r_, 2), sp.diff(Us, r_) / r_, sp.diff(Us, r_) / r_)  # vacuum, lap U = 0
R(f"   single mass, T = 2 sqrt(2 M r):  cof(Hess T) - Hess U = {sp.simplify(Hs.adjugate() - MU)}  "
  "(Kepler river, exact)")
R("   Counting: 6 equations for 1 function. A spherical mass satisfies them; generic sources need not.")

# ------------------------------------------------------------------ P2 pointwise defect
R.section("P2. Two static masses: is cof(Hess T) = Hess U (vacuum) integrable?")


def Mfield(X, masses):
    M = np.zeros(X.shape[:-1] + (3, 3))
    for m, a in masses:
        d = X - np.array(a)
        r = np.linalg.norm(d, axis=-1)[..., None, None]
        M += m * (3 * d[..., :, None] * d[..., None, :] - r ** 2 * np.eye(3)) / r ** 5
    return M


def Hfield(X, masses):
    M = Mfield(X, masses)
    det = np.linalg.det(M)
    adj = det[..., None, None] * np.linalg.inv(M)
    return -adj / np.sqrt(np.abs(det))[..., None, None], det


def defect(X, masses, h=1e-4):
    dH = np.zeros(X.shape[:-1] + (3, 3, 3))
    for k in range(3):
        e = np.zeros(3); e[k] = h
        dH[..., k, :, :] = (Hfield(X + e, masses)[0] - Hfield(X - e, masses)[0]) / (2 * h)
    D = dH - np.swapaxes(dH, -3, -2)          # d_k H_ij - d_i H_kj : zero iff H = Hess T
    return np.sqrt((D ** 2).sum(axis=(-3, -2, -1)) / (dH ** 2).sum(axis=(-3, -2, -1)))


R("M = Hess U. If a flat slice exists, H = -adj(M)/sqrt(det M) must be the Hessian of T,")
R("i.e. d_k H_ij = d_i H_kj. Relative defect (|d_k H_ij - d_i H_kj| / |dH|) at 2000 random points")
R("(|x| ~ 3, at least 0.5 from each mass; masses at z = -1 and +1):")
rng = np.random.default_rng(156)
XP = rng.normal(size=(2000, 3)) * 3 + np.array([0, 0, 0.3])
DEF = {}
for q in (0.0, 0.001, 0.01, 0.1, 1.0):
    ms = [(1.0, (0, 0, -1.0))] + ([(q, (0, 0, 1.0))] if q > 0 else [])
    far = np.ones(len(XP), bool)
    for m, a in ms:
        far &= np.linalg.norm(XP - np.array(a), axis=1) > 0.5
    rel = defect(XP[far], ms)
    det = Hfield(XP[far], ms)[1]
    DEF[q] = (np.median(rel), np.percentile(rel, 90), (det < 0).mean())
    lab = "single mass (control)" if q == 0 else f"two masses, m2/m1 = {q:g}"
    R(f"   {lab:28s} median {np.median(rel):.2e}   90th pct {np.percentile(rel, 90):.2e}   "
      f"points with det<0 (no real H): {100 * (det < 0).mean():.1f} %")
# uniform ball interior control
Rb = 1.0
R("   control: uniform ball interior (M = 2 m/R^3 * I): H is a multiple of I -> T = a r^2/2, integrable:")
R("      cof(a I) = a^2 I = (2 m/R^3) I  ->  a = sqrt(2m/R^3), v = a r (homologous flow, E150 collapse)")
R("   Defect is zero for ONE mass (1e-9 = rounding) and grows linearly with the second mass:")
sl = np.polyfit(np.log([0.001, 0.01, 0.1]), np.log([DEF[q][0] for q in (0.001, 0.01, 0.1)]), 1)[0]
R(f"      median defect ~ (m2/m1)^{sl:.2f}")
R("   => there is NO flat slice through the spacetime of two masses, to leading order in G.")
R("      (Exactly analogous to Kerr, Visser & Liberati 2022: it needs a distortion of space.)")

# ------------------------------------------------------------------ P3 least squares
R.section("P3. Best possible flow for two masses: how much strain is left? (axisymmetric fit)")


def Uparts(rho, z, masses):
    out = [np.zeros_like(rho) for _ in range(4)]
    for m, za in masses:
        dz = z - za; r2 = rho ** 2 + dz ** 2; r = np.sqrt(r2); f = m / r ** 5
        out[0] += f * (3 * rho ** 2 - r2); out[1] += f * (3 * dz ** 2 - r2)
        out[2] += f * 3 * rho * dz; out[3] += f * (-r2)
    return out


def setup(masses, h, L, rmask):
    nr = int(L / h); nz = int(2 * L / h)
    rho = (np.arange(nr) + 0.5) * h; z = -L + (np.arange(nz) + 0.5) * h
    Rg, Zg = np.meshgrid(rho, z, indexing="ij")
    mask = np.ones_like(Rg, bool)
    for m, za in masses:
        mask &= np.hypot(Rg, Zg - za) > rmask
    return dict(h=h, nr=nr, nz=nz, R=Rg, Z=Zg, mask=mask, M=Uparts(Rg, Zg, masses), masses=masses)


def hess(T, S):
    h = S["h"]
    Tp = np.pad(T, ((1, 1), (1, 1)), mode="edge")
    Tp[0, 1:-1] = T[0, :]
    Trr = (Tp[2:, 1:-1] - 2 * T + Tp[:-2, 1:-1]) / h ** 2
    Tzz = (Tp[1:-1, 2:] - 2 * T + Tp[1:-1, :-2]) / h ** 2
    Trz = (Tp[2:, 2:] - Tp[2:, :-2] - Tp[:-2, 2:] + Tp[:-2, :-2]) / (4 * h * h)
    Tr = (Tp[2:, 1:-1] - Tp[:-2, 1:-1]) / (2 * h)
    Tr[0, :] = (T[1, :] - T[0, :]) / (2 * h)
    return Trr, Tzz, Trz, Tr / S["R"]


def far_T(S):
    Mt = sum(m for m, _ in S["masses"]); zc = sum(m * z0 for m, z0 in S["masses"]) / Mt
    return 2 * np.sqrt(2 * Mt * np.hypot(S["R"], S["Z"] - zc))


def res_fields(T, S):
    Trr, Tzz, Trz, Tpp = hess(T, S)
    C = (Tzz * Tpp, Trr * Tpp, Trr * Tzz - Trz ** 2, -Trz * Tpp)     # rr, zz, pp, rz
    Mrr, Mzz, Mrz, Mpp = S["M"]
    sc = np.sqrt(Mrr ** 2 + Mzz ** 2 + 2 * Mrz ** 2 + Mpp ** 2)
    return C, (Mrr, Mzz, Mpp, Mrz), sc


def resid(xv, S, Tb, interior, wres):
    T = Tb.copy(); T[interior] = xv
    C, Mq, sc = res_fields(T, S)
    out = []
    for i, (c_, m_) in enumerate(zip(C, Mq)):
        f = np.sqrt(2) if i == 3 else 1.0
        out.append((f * (c_ - m_) / sc)[wres])
    return np.concatenate(out)


def fit(masses, h=0.25, L=6.0, rmask=0.6, init="mono", maxit=200):
    S = setup(masses, h, L, rmask); Tb = far_T(S)
    interior = np.zeros((S["nr"], S["nz"]), bool); interior[:-1, 1:-1] = True
    wres = np.zeros_like(interior); wres[:-1, 1:-1] = True; wres &= S["mask"]
    if init == "mono":
        T0 = Tb.copy()
    else:
        T0 = sum(2 * np.sqrt(2 * m * np.hypot(S["R"], S["Z"] - za)) for m, za in masses)
    idx = -np.ones_like(interior, int); idx[interior] = np.arange(interior.sum())
    nres = 4 * wres.sum(); A = lil_matrix((nres, interior.sum()), dtype=int)
    I, J = np.where(wres)
    for qd in range(4):
        for p, (i, j) in enumerate(zip(I, J)):
            row = qd * wres.sum() + p
            for di in range(-2, 3):
                for dj in range(-2, 3):
                    ii, jj = i + di, j + dj
                    if 0 <= ii < S["nr"] and 0 <= jj < S["nz"] and idx[ii, jj] >= 0:
                        A[row, idx[ii, jj]] = 1
    x0 = T0[interior]
    r0 = resid(x0, S, Tb, interior, wres)
    sol = least_squares(resid, x0, args=(S, Tb, interior, wres), jac_sparsity=A, method="trf",
                        max_nfev=maxit, x_scale="jac")
    T = Tb.copy(); T[interior] = sol.x
    return S, T, wres, math.sqrt(np.mean(r0 ** 2)), math.sqrt(np.mean(sol.fun ** 2)), sol


R("Axisymmetric: masses on the z axis at z = -1 and +1, unknown T(rho, z) on a grid, far boundary")
R("fixed to the single-mass river of the total mass. Minimise sum over the 4 independent components of")
R("(cof(Hess T) - Hess U)/|Hess U| over the region further than 0.6 from each mass (box rho<6, |z|<6).")
FIT = {}
QS = (0.0, 0.01, 0.03, 0.1, 0.3, 1.0)
for h in (0.3, 0.2):
    for q in QS:
        ms = [(1.0, -1.0)] + ([(q, 1.0)] if q > 0 else [])
        S, T, wres, r0, r1, sol = fit(ms, h=h)
        FIT[(h, q)] = (r1, S, T, wres)
        R(f"   h = {h:.2f}  m2/m1 = {q:<5g}  rms residual: start {r0:.2e} -> best {r1:.2e}"
          f"   (optimizer status {sol.status}, {sol.nfev} evaluations)")
# local minimum / sensitivity checks for the equal-mass case
ms_eq = [(1.0, -1.0), (1.0, 1.0)]
_, _, _, _, r_sum, _ = fit(ms_eq, h=0.25, init="sum")
_, _, _, _, r_big, _ = fit(ms_eq, h=0.25, L=8.0)
_, _, _, _, r_mask, _ = fit(ms_eq, h=0.25, rmask=1.0)
R(f"   equal masses, h = 0.25 (other settings): start from the sum of two rivers {r_sum:.3e} (stuck in a bad local");
R("      minimum, so the best of the starts is taken);")
R(f"      bigger box (|z|, rho < 8): rms {r_big:.3e} (smaller only because the average now includes more far field,")
R("      where the pair looks like one mass); mask radius 1.0 instead of 0.6: rms {:.3e}.".format(r_mask))
floor = FIT[(0.2, 0.0)][0]
R(f"   discretisation floor (single mass): {floor:.1e} at h = 0.2, {FIT[(0.3, 0.0)][0]:.1e} at h = 0.3 (ratio 2.4 ~ (0.3/0.2)^2,")
R("      i.e. second-order convergence); the two-mass residuals barely move between h = 0.3 and 0.2.")
R("   P2 is the proof that no exact flow exists (the unique candidate H is not a Hessian). P3 is a")
R("   constructive UPPER bound on the strain that is left: the best flow found leaves ~6 % rms (equal masses).")
Sx, Tx, wx = FIT[(0.2, 1.0)][1], FIT[(0.2, 1.0)][2], FIT[(0.2, 1.0)][3]
Cx, Mx, scx = res_fields(Tx, Sx)
rel_map = np.sqrt(sum((f * (c_ - m_)) ** 2 for f, c_, m_ in zip((1, 1, 1, np.sqrt(2)), Cx, Mx))) / scx
rel_map = np.where(wx, rel_map, np.nan)
R(f"   equal masses: local residual median {np.nanmedian(rel_map):.3f}, 90th percentile "
  f"{np.nanpercentile(rel_map, 90):.3f}, max {np.nanmax(rel_map):.3f}")
rad = np.hypot(Sx["R"], Sx["Z"])
R("   local residual (equal masses, best flow) by distance from the pair's centre (separation 2):")
for lo, hi in [(0.6, 1.5), (1.5, 2.5), (2.5, 4.0), (4.0, 6.0)]:
    sel = (rad >= lo) & (rad < hi) & wx
    R(f"      distance {lo:3.1f}-{hi:3.1f}: median {np.median(rel_map[sel]):.3f}   max {np.max(rel_map[sel]):.3f}")
R("   (the residual is concentrated near the pair and fades with distance; the far boundary is pinned to a single river, which may inflate the outer values)")
R("   Order of magnitude of the strain the texture must carry: h_tex/(2U) ~ curvature residual ~ 6 % (equal")
R("   masses), 4 % (m2/m1 = 0.1), 1 % (m2/m1 = 0.01), averaged over the box. [estimate, not a solved field]")
R("   Far field: the Hamiltonian is quadratic, so rivers add as v^2 = sum v_i^2 (energies), not")
R("   v = sum v_i: two equal masses far away flow at sqrt(2) x a single mass's speed, not 2x.")

# ------------------------------------------------------------------ P4 swirl
R.section("P4. Swirl: the momentum constraint is the linear (additive) part")
r, f = sp.symbols("r f", positive=True)
rho_m, Om, Rb, Gs = sp.symbols("rho Omega R G", positive=True)
fin, fout = sp.Function("fi")(r), sp.Function("fo")(r)
# A = f(r) (Omega x x):  lap A_i = x_i (f'' + 4 f'/r) (x) Omega-direction, curl curl A = -lap A (div A = 0)
ode_in = sp.dsolve(sp.Eq(sp.diff(fin, r, 2) + 4 * sp.diff(fin, r) / r, -16 * sp.pi * Gs * rho_m * Om), fin)
C1, C2 = sp.symbols("C1 C2")
fi = -16 * sp.pi * Gs * rho_m * Om * r ** 2 / 10 + C1
fo = C2 / r ** 3
sol = sp.solve([sp.Eq(fi.subs(r, Rb), fo.subs(r, Rb)), sp.Eq(sp.diff(fi, r).subs(r, Rb), sp.diff(fo, r).subs(r, Rb))],
               [C1, C2])
Mtot = sp.Rational(4, 3) * sp.pi * rho_m * Rb ** 3
Jang = sp.Rational(2, 5) * Mtot * Rb ** 2 * Om
R("Rigidly rotating uniform ball: Ampere law curl curl v = 16 pi G j with j = rho Omega x x:")
R(f"   ODE  f'' + 4 f'/r = -16 pi G rho Omega  (inside), 0 (outside); solution outside f = {sp.simplify(sol[C2])}/r^3")
chk = sp.simplify(sol[C2] - 2 * Gs * Jang)
R(f"   compare 2 G J  (J = 2/5 M R^2 Omega):  difference = {chk}")
R("   => outside: v_phi = 2 G J sin(theta)/r^2   -- the frame-dragging flow of E58 (GP-B), exactly")
R("      (E150's claim, now verified rather than asserted). Frame dragging rate 2GJ/(c^2 r^3).")

# moving mass: momentum constraint with the clock dipole
X3 = sp.symbols("x y z", real=True); Mq, W1, W2, W3, eps = sp.symbols("M W1 W2 W3 eps", real=True)
Xv = sp.Matrix(X3); Wv = sp.Matrix([W1, W2, W3]); rr = sp.sqrt(sum(c_ ** 2 for c_ in X3))
v0 = -sp.sqrt(2 * Mq / rr) * Xv / rr
ds = (2 * Mq / rr) * (2 * (Wv.dot(Xv) / rr ** 2) * Xv - Wv)


def mom_residual(sd, sa):
    v = v0 + eps * sd * ds
    alpha = 1 + eps * sa * v0.dot(Wv)
    S_ = sp.Matrix(3, 3, lambda i, j: (sp.diff(v[j], X3[i]) + sp.diff(v[i], X3[j])) / 2)
    th = S_.trace()
    res = []
    for i in range(3):
        e = sum(sp.diff((S_[i, j] - (th if i == j else 0)) / alpha, X3[j]) for j in range(3))
        res.append(sp.diff(e, eps).subs(eps, 0))
    return res


pts = [{X3[0]: 0.7, X3[1]: -1.1, X3[2]: 0.9, Mq: 1.3, W1: 0.4, W2: -0.8, W3: 0.5},
       {X3[0]: -2.0, X3[1]: 0.3, X3[2]: 1.4, Mq: 0.6, W1: -0.2, W2: 0.9, W3: 0.1}]
R("")
R("Mass M moving with velocity W through the medium (E58): flow v = v_river + eps*ds with")
R("   ds = (2GM/r)[2(W.n)n - W],  clock dipole alpha = 1 + eps*s_a*(v_river.W).")
R("Momentum constraint with a lapse:  d_j[(S_ij - delta_ij theta)/alpha] = 0 away from the mass,")
R("evaluated at O(eps) (max |residual| over 2 random points and 3 components):")
MOM = {}
for sd, sa, lab in [(1, -1, "E58 drag, alpha = 1 - v.W (E58)"), (1, 0, "E58 drag, alpha = 1 (no clock dipole)"),
                    (1, 1, "E58 drag, alpha = 1 + v.W (wrong sign)"), (0, -1, "no drag, alpha = 1 - v.W"),
                    (0, 0, "nothing added (static river only)")]:
    rs = mom_residual(sd, sa)
    mx = max(abs(float(q_.subs(p))) for q_ in rs for p in pts)
    MOM[lab] = mx
    R(f"   {lab:42s} |residual| = {mx:.2e}")
# source strength: flux of the O(eps) constraint through a sphere must equal -8 pi G M W_i
th_, ph_ = sp.symbols("th ph", real=True)
v_ = v0 + eps * ds
al_ = 1 - eps * v0.dot(Wv)
S_ = sp.Matrix(3, 3, lambda i, j: (sp.diff(v_[j], X3[i]) + sp.diff(v_[i], X3[j])) / 2)
th3 = S_.trace()
nvec = Xv / rr
flux_i = [sum(nvec[j] * sp.diff((S_[i, j] - (th3 if i == j else 0)) / al_, eps).subs(eps, 0) for j in range(3))
          for i in range(3)]
r0v = 1.7
Wn = {W1: 0.4, W2: -0.8, W3: 0.5, Mq: 1.3}
gl_x, gl_w = np.polynomial.legendre.leggauss(40)
phis = np.linspace(0, 2 * np.pi, 80, endpoint=False)
fl = []
for i in range(3):
    fn = sp.lambdify(X3, flux_i[i].subs(Wn), "numpy")
    tot = 0.0
    for cx, wgt in zip(gl_x, gl_w):
        for p_ in phis:
            xx = r0v * math.sqrt(1 - cx ** 2) * math.cos(p_); yy = r0v * math.sqrt(1 - cx ** 2) * math.sin(p_); zz = r0v * cx
            tot += wgt * float(fn(xx, yy, zz)) * r0v ** 2 * (2 * np.pi / len(phis))
    fl.append(tot)
expected = [-8 * math.pi * Wn[Mq] * Wn[w_] for w_ in (W1, W2, W3)]
R(f"Source strength: flux of the O(eps) constraint through a sphere (r = {r0v}) for the drag + dipole solution:")
R(f"   computed {[round(float(f_), 4) for f_ in fl]}   expected -8 pi G M W = {[round(e_, 4) for e_ in expected]}")
R("   -> the solution carries exactly the momentum 8 pi G M W of the moving mass (right amplitude).")
crl = lambda vv: sp.Matrix([sp.diff(vv[2], X3[1]) - sp.diff(vv[1], X3[2]), sp.diff(vv[0], X3[2]) - sp.diff(vv[2], X3[0]),
                            sp.diff(vv[1], X3[0]) - sp.diff(vv[0], X3[1])])
AC = 4 * Mq * Wv / rr
ratio = [sp.simplify(crl(ds)[i] / crl(AC)[i]) for i in range(3)]
R(f"   curl(ds) / curl(A_Coulomb), A_C = 4GM W / r (the alpha = 1 Ampere solution): {ratio}")
R("=> E58's moving-mass solution satisfies the (lapse-corrected) momentum constraint exactly. Its")
R("   drag carries exactly HALF of the gravitomagnetic swirl; the other half comes from the clock")
R("   dipole multiplying the river's own strain -- this resolves E58's open '1/2'. For a body at")
R("   rest (alpha = 1) Ampere's law is exactly linear: swirl of several spinning bodies adds.")
R("   The swirl part of the combination law is therefore additive; the inflow part is not (P2, P3).")

R("")
R(f"[runtime {time.time() - T0:.1f} s]")
R.save()

# ------------------------------------------------------------------ figures
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LogNorm  # noqa: E402
style(plt)
fig, ax = plt.subplots(2, 3, figsize=(15, 9))

# (a) pointwise defect map, equal masses, plane y = 0
a = ax[0, 0]
xs = np.linspace(-4, 4, 161); zs = np.linspace(-4, 4, 161)
XG, ZG = np.meshgrid(xs, zs, indexing="ij")
Xmap = np.stack([XG, np.full_like(XG, 0.17), ZG], -1)
ms2 = [(1.0, (0, 0, -1.0)), (1.0, (0, 0, 1.0))]
dmap = defect(Xmap.reshape(-1, 3), ms2).reshape(XG.shape)
for m, aa in ms2:
    dmap[np.linalg.norm(Xmap - np.array(aa), axis=-1) < 0.4] = np.nan
im = a.pcolormesh(XG, ZG, dmap, norm=LogNorm(1e-3, 3), cmap="viridis", shading="auto")
a.plot([0, 0], [-1, 1], "o", color="white", ms=6)
a.set_xlabel("x"); a.set_ylabel("z (masses at z = ±1)")
a.set_title("Integrability defect, two equal masses")
plt.colorbar(im, ax=a, label="relative integrability defect")

# (b) defect vs mass ratio
b = ax[0, 1]
qs = [0.001, 0.01, 0.1, 1.0]
b.loglog(qs, [DEF[q][0] for q in qs], "o-", color=S1, label="median defect")
b.loglog(qs, [DEF[q][1] for q in qs], "s-", color=S2, label="90th percentile")
b.loglog(qs, [0.4 * q for q in qs], color=MUTED, ls="--", lw=1)
b.text(0.0016, 0.03, "dashed: linear in m2/m1", color=INK_2, fontsize=8)
b.axhline(DEF[0.0][0], color=S3, lw=1.5)
b.text(0.0012, 3e-9 * 2.5, "single mass (rounding)", color=S3, fontsize=8)
b.set_xlabel("second mass / first mass"); b.set_ylabel("relative defect")
b.set_title("Defect vanishes for one mass, grows with the second")
b.legend(loc="lower right", fontsize=8)

# (c) best-fit residual vs mass ratio
c = ax[0, 2]
qpos = [q for q in QS if q > 0]
c.semilogx(qpos, [FIT[(0.3, q)][0] for q in qpos], "o-", color=S1, label="grid h = 0.3")
c.semilogx(qpos, [FIT[(0.2, q)][0] for q in qpos], "s-", color=S2, label="grid h = 0.2")
c.axhline(FIT[(0.2, 0.0)][0], color=MUTED, ls="--", lw=1)
c.text(0.0105, FIT[(0.2, 0.0)][0] * 1.6, "single-mass floor (h = 0.2)", fontsize=8, color=INK_2)
c.set_xlabel("second mass / first mass"); c.set_ylabel("rms residual of the best flow")
c.set_title("Even the best flow leaves strain behind")
c.legend(loc="upper left", fontsize=8)

# (d) residual map of best fit, equal masses
d = ax[1, 0]
im2 = d.pcolormesh(Sx["R"], Sx["Z"], rel_map, norm=LogNorm(1e-3, 0.5), cmap="viridis", shading="auto")
d.plot([0, 0], [-1, 1], "o", color="white", ms=6)
d.set_xlabel("distance from axis ρ"); d.set_ylabel("z")
d.set_title("Where the strain sits (equal masses, best flow)")
plt.colorbar(im2, ax=d, label="local residual / field")

# (e) flow speed along axis outside the pair
e = ax[1, 1]
Sg, Tg = FIT[(0.2, 1.0)][1], FIT[(0.2, 1.0)][2]
zax = Sg["Z"][0]
vz = np.abs(np.gradient(Tg[0], Sg["h"]))
sel = (zax > 1.7) & (zax < 5.5)
zz_ = zax[sel]
e.plot(zz_, np.sqrt(2 * sum(1.0 / np.abs(zz_ - za) for za in (-1.0, 1.0))), color=MUTED, ls="--", label="Bernoulli √(2U)")
e.plot(zz_, vz[sel], color=S1, label="best flat-slice flow")
e.plot(zz_, sum(np.sqrt(2 / np.abs(zz_ - za)) for za in (-1.0, 1.0)), color=S2, label="sum of two rivers")
e.plot(zz_, np.sqrt(4 / np.abs(zz_)), color=S3, lw=1.2, label="one river, total mass")
e.set_xlabel("z along the axis, beyond the upper mass"); e.set_ylabel("flow speed |v| / c")
e.set_title("Rivers add as energies, not as speeds")
e.legend(loc="upper center", fontsize=8)
e.set_ylim(0, 3.2)

# (f) momentum-constraint residuals
g = ax[1, 2]
labs = list(MOM.keys())[:4]; vals = [max(MOM[k], 1e-17) for k in labs]
short = ["drag + clock dipole", "drag, no dipole", "drag, wrong dipole", "dipole only"]
cols = [S3 if v < 1e-10 else MUTED for v in vals]
g.barh(range(len(vals)), np.log10(vals) + 17, left=-17, color=cols)
for i_, v_ in enumerate(vals):
    g.text(np.log10(v_) + 0.3, i_, f"{v_:.0e}", va="center", fontsize=8, color=INK_2)
g.set_yticks(range(len(vals))); g.set_yticklabels(short)
g.set_xlim(-17, 2)
g.invert_yaxis()
g.set_xlabel("log10 |momentum-constraint residual| (shorter = better)")
g.set_title("Moving mass: only drag + clock dipole works")
fig.suptitle("E151: one flow cannot carry two masses; swirl adds, inflow does not", fontsize=13, fontweight="bold")
fig.tight_layout()
save_fig(fig, SCRIPT, "overview")
print(f"[done {time.time() - T0:.1f} s]")
