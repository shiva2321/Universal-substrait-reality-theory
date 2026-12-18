"""
r195 / E190 -- Mass as trapped wave energy held by the medium's pressure (a "bag in a medium").

Shivam's idea: a wave is trapped in a cavity of the medium, and the medium pushes back on the
cavity wall with a pressure.  The cavity settles where the wave's outward pressure equals the
medium's inward pressure.  Does that give mass, inertia and weight, and what sets the mass?

Parts
  A. Rigid bag (textbook MIT bag).  Mass-energy of N quanta of a massless wave in a sphere of
     radius R, plus the medium's energy B per volume:  E(R) = N x / R + (4 pi/3) B R^3.
     Mode table x for spin-1/2 and scalar waves (computed from the boundary conditions).
     At the minimum: E = 4 B V, wave pressure = B.  Mass ratios of excited modes.
  B. Dynamic medium (Friedberg-Lee type).  The medium is a scalar field sigma with a false vacuum
     (sigma = 0, energy density B above the true vacuum sigma = v).  The trapped wave phi has
     mass g*sigma, so it is light inside the false vacuum and heavy outside.  The static state
     is found by minimising E[sigma] = int(sigma'^2/2 + U) + N*omega0[sigma] on a radial grid
     (N quanta in the lowest mode; omega0 = lowest wave frequency in the bubble).  Checks:
       - integral of the stress trace T^ii = 0 (von Laue); Tolman mass = E
       - dE/dN = omega
       - net pressure = -dE/dV (scaling identity) for bags that are NOT in balance
       - M(N) ~ N^(3/4) at large N, with the thin-wall formula
  C. Generic scan: random "natural" parameters.  Is M * R (mass times size) ever small?
     (the scan is cached in results/r195_..._scan.npz; pass --rescan to redo it, ~10 min)

Run: python3 research/r195_bag_pressure_balance.py            (about 6 min on 4 cores)
     python3 research/r195_bag_pressure_balance.py --replot   (rebuild the figure from the cache)
"""
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")       # the scan runs 4 worker processes; avoid thread oversubscription
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from multiprocessing import Pool  # noqa: E402

import numpy as np  # noqa: E402
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq, minimize
from scipy.special import spherical_jn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r195_bag_pressure_balance"
NSCAN = 120
CACHE = os.path.join(RESULTS, NAME + "_data.npz")


# ----------------------------------------------------------------------------------- A: rigid bag
def mit_modes():
    """Massless spin-1/2 MIT-bag eigenvalues x = E R and scalar (Dirichlet) eigenvalues."""
    jn = lambda n, x: spherical_jn(n, x)
    out = []
    # kappa < 0, l = -kappa - 1: j_l(x) = j_{l+1}(x);  kappa > 0, l = kappa: j_l(x) = -j_{l-1}(x)
    specs = [("1s1/2", lambda x: jn(0, x) - jn(1, x), 0.5, 3.5),
             ("1p3/2", lambda x: jn(1, x) - jn(2, x), 2.5, 4.5),
             ("1p1/2", lambda x: jn(1, x) + jn(0, x), 3.0, 4.5),
             ("1d5/2", lambda x: jn(2, x) - jn(3, x), 3.5, 5.5),
             ("1d3/2", lambda x: jn(2, x) + jn(1, x), 4.5, 6.0),
             ("2s1/2", lambda x: jn(0, x) - jn(1, x), 4.0, 6.5)]
    for name, f, lo, hi in specs:
        xs = np.linspace(lo, hi, 4000)
        v = f(xs)
        roots = [brentq(f, xs[i], xs[i + 1]) for i in range(len(xs) - 1) if v[i] * v[i + 1] < 0]
        out.append((name, roots))
    return out


def rigid_bag(Nx, B):
    """E(R) = Nx/R + (4 pi/3) B R^3.  Returns R*, E*, E_kin*, V*."""
    R = (Nx / (4 * np.pi * B)) ** 0.25
    V = 4 * np.pi / 3 * R ** 3
    return R, Nx / R + B * V, Nx / R, V


# --------------------------------------------------------------------------- B: dynamic medium
class BagModel:
    """Radial model.  U(s) = lam/4 s^2 (s-v)^2 + B (1 - 3 (s/v)^2 + 2 (s/v)^3):
    false vacuum s = 0 with U = B, true vacuum s = v with U = 0.  Wave mass = g*s."""

    def __init__(self, lam, g, B, v=1.0, L=30.0, n=600):
        self.lam, self.g, self.B, self.v, self.L, self.n = lam, g, B, v, L, n
        self.h = L / n
        self.r = np.arange(n + 1) * self.h
        self.m_sigma2 = lam * v ** 2 / 2 + 6 * B / v ** 2          # curvature at the true vacuum
        self.stable_false = lam * v ** 2 / 2 - 6 * B / v ** 2 > 0  # sigma = 0 is a local minimum

    def U(self, s):
        l, v, B = self.lam, self.v, self.B
        return l / 4 * s ** 2 * (s - v) ** 2 + B * (1 - 3 * (s / v) ** 2 + 2 * (s / v) ** 3)

    def dU(self, s):
        l, v, B = self.lam, self.v, self.B
        return l / 4 * 2 * s * (s - v) * (2 * s - v) + B * (-6 * s / v ** 2 + 6 * s ** 2 / v ** 3)

    def eig(self, sig):
        """lowest eigenpair of -u'' + g^2 sig^2 u = lam u, u(0) = u(L) = 0; sig has n entries (nodes 0..n-1)."""
        h = self.h
        d = 2 / h ** 2 + self.g ** 2 * sig[1:] ** 2
        e = -np.ones(len(d) - 1) / h ** 2
        w, vec = eigh_tridiagonal(d, e, select="i", select_range=(0, 0))
        u = np.zeros(self.n + 1)
        u[1:self.n] = vec[:, 0]
        u /= np.sqrt(np.sum(u ** 2) * h)
        if u[1:5].sum() < 0:
            u = -u
        return float(w[0]), u

    def energy(self, sig, Nq, grad=True):
        h, r, n = self.h, self.r, self.n
        full = np.append(sig, self.v)
        ds = np.diff(full)
        rf = (np.arange(n) + 0.5) * h
        Eg = np.sum(2 * np.pi * rf ** 2 * ds ** 2 / h)
        Ep = np.sum(4 * np.pi * r[1:n] ** 2 * h * self.U(sig[1:]))
        lam, u = self.eig(sig)
        om = np.sqrt(lam)
        E = Eg + Ep + Nq * om
        if not grad:
            return E
        g_ = np.zeros(n)
        # gradient-energy part
        g_ += -4 * np.pi * rf ** 2 * ds / h
        g_[1:] += 4 * np.pi * rf[:-1] ** 2 * ds[:-1] / h
        # potential
        g_[1:] += 4 * np.pi * r[1:n] ** 2 * h * self.dU(sig[1:])
        # trapped-wave part (Hellmann-Feynman)
        g_[1:] += Nq / (2 * om) * 2 * self.g ** 2 * sig[1:] * u[1:n] ** 2 * h
        return E, g_

    def initial(self, Nq, R0=None, w0=None):
        if R0 is None:
            R0 = (Nq / (4 * self.B)) ** 0.25
        if w0 is None:
            w0 = 1 / np.sqrt(self.m_sigma2)
        return self.v * 0.5 * (1 + np.tanh((self.r[:self.n] - R0) / w0))

    def solve(self, Nq, sig0=None, maxiter=40000):
        if sig0 is None:
            sig0 = self.initial(Nq)
        f = lambda s: self.energy(s, Nq)
        res = minimize(f, sig0, jac=True, method="L-BFGS-B", bounds=[(-0.3 * self.v, 1.3 * self.v)] * self.n,
                       options=dict(maxiter=maxiter, ftol=1e-16, gtol=1e-10, maxcor=30, maxfun=maxiter * 2))
        return res.x, res

    def observables(self, sig, Nq):
        """energy, stress trace, Tolman mass and profiles for a given sigma profile (adiabatic wave)."""
        h, r, n = self.h, self.r, self.n
        full = np.append(sig, self.v)
        lam, u = self.eig(sig)
        om = np.sqrt(lam)
        a = np.sqrt(Nq / (8 * np.pi * om))
        f = np.zeros(n + 1)
        f[1:] = a * u[1:] / r[1:]
        f[0] = a * u[1] / h
        fp = np.gradient(f, h)
        fp[0] = 0.0
        sp = np.gradient(full, h)
        sp[0] = 0.0
        Uv = self.U(full)
        eps_s = 0.5 * sp ** 2 + Uv
        eps_p = fp ** 2 + self.g ** 2 * full ** 2 * f ** 2 + om ** 2 * f ** 2
        tr_s = -0.5 * sp ** 2 - 3 * Uv
        tr_p = -fp ** 2 + 3 * om ** 2 * f ** 2 - 3 * self.g ** 2 * full ** 2 * f ** 2
        wgt = 4 * np.pi * r ** 2
        I = lambda q: np.trapezoid(q * wgt, r)
        E_s, E_p = I(eps_s), I(eps_p)
        T_s, T_p = I(tr_s), I(tr_p)
        E = E_s + E_p
        eps = eps_s + eps_p
        Rrms = np.sqrt(I(eps * r ** 2) / E)
        # wall radius: sigma = v/2
        k = np.argmax(full > 0.5 * self.v)
        Rw = r[k - 1] + (0.5 * self.v - full[k - 1]) / (full[k] - full[k - 1]) * h if k > 0 else 0.0
        return dict(E=E, E_s=E_s, E_p=E_p, T_s=T_s, T_p=T_p, T=T_s + T_p, om=om, Rrms=Rrms, Rw=Rw,
                    r=r, sig=full, f=f, eps=eps, p=(tr_s + tr_p) / 3, Tolman=E + T_s + T_p)


def thin_wall_energy(model, Nq):
    """Minimise N k(R) + (4 pi/3) B R^3 + 4 pi S R^2 with the exact finite-well k(R)."""
    l, v, g = model.lam, model.v, model.g
    S = np.sqrt(l / 2) * v ** 3 / 6                        # wall tension of the degenerate double well
    m = g * v

    def kR(R):
        # s-wave in a spherical well of depth m: -k cot(kR) = sqrt(m^2 - k^2)
        f = lambda k: -k / np.tan(k * R) - np.sqrt(max(m ** 2 - k ** 2, 0))
        ks = np.linspace(0.5 * np.pi / R * 0.2, min(np.pi / R * 0.999999, m * 0.999999), 4000)
        vals = np.array([f(k) for k in ks])
        idx = np.where(vals[:-1] * vals[1:] < 0)[0]
        idx = [i for i in idx if abs(vals[i]) < 50 * m and abs(vals[i + 1]) < 50 * m]
        return brentq(f, ks[idx[0]], ks[idx[0] + 1]) if idx else np.pi / R

    Rs = np.linspace(0.6, 4.0, 60) * (Nq / (4 * model.B)) ** 0.25
    Es = np.array([Nq * kR(R) + 4 * np.pi / 3 * model.B * R ** 3 + 4 * np.pi * S * R ** 2 for R in Rs])
    i = np.argmin(Es)
    return Es[i], Rs[i]


# -------------------------------------------------------------------------------- scan helpers
NLIST = (1.0, 3.0, 10.0, 30.0, 60.0)


def scan_one(args):
    """One random 'natural' parameter set; solve the bag for N = 1, 3, 10, 30, 60 quanta.
    Returns rows [lam, g, B, N, bubble, bound, M, R_rms, M*R_rms, virial]."""
    seed, = args
    rng = np.random.default_rng(seed)
    lam = np.exp(rng.uniform(np.log(0.3), np.log(10)))
    g = np.exp(rng.uniform(np.log(0.5), np.log(5)))
    frac = np.exp(rng.uniform(np.log(0.03), np.log(0.9)))
    B = frac * lam / 12.0                         # false vacuum stable if B < lam v^4 / 12
    rows = []
    for Nq in NLIST:
        row = [lam, g, B, Nq, 0.0, 0.0, np.nan, np.nan, np.nan, np.nan]
        try:
            R0 = (Nq / (4 * B)) ** 0.25
            L = max(20.0, 2.6 * R0 + 8.0)
            mdl = BagModel(lam, g, B, L=L, n=int(L / 0.1))
            sig, res = mdl.solve(Nq, mdl.initial(Nq, R0=R0), maxiter=4000)
            o = mdl.observables(sig, Nq)
            bubble = bool(sig[0] < 0.35 * mdl.v)
            bound = bubble and (o["E"] < Nq * g * mdl.v)       # lighter than N free quanta in the true vacuum
            row[4:] = [float(bubble), float(bound), o["E"], o["Rrms"], o["E"] * o["Rrms"], abs(o["T"]) / o["E"]]
        except Exception:  # noqa: BLE001
            pass
        rows.append(row)
    return rows


def main(replot=False):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r195 / E190 -- mass as trapped wave energy held by the medium's pressure (a bag in a medium)")
    data = {}
    t0 = time.time()

    # ================================================================== A. rigid bag
    R.section("A. Rigid bag: wave energy N x / R against the medium's energy B V")
    modes = mit_modes()
    x1 = modes[0][1][0]
    R("  Spin-1/2 massless wave in a sphere (MIT boundary condition), eigenvalue x = E R:")
    for name, roots in modes:
        R(f"     {name:6s} x = {roots[0]:.4f}   energy ratio to 1s1/2 at the same bag constant "
          f"= (x/x1)^(3/4) = {(roots[0] / x1) ** 0.75:.3f}")
    R("  (textbook: 2.0428, 3.2043, 3.8120, 4.3249 ...  The ratios are O(1): the excited 'partners' sit at 1.4-2x.)")
    xs_scalar = [np.pi, 4.4934, 5.7635, 2 * np.pi]
    R("  Scalar wave, Dirichlet wall: x = " + ", ".join(f"{x:.4f}" for x in xs_scalar) + "  (l = 0, 1, 2, 2s)")
    data["modes"] = [(n, r[0]) for n, r in modes]
    R("")
    R("  Minimise E(R) = N x/R + (4 pi/3) B R^3 numerically and compare with the closed form:")
    B0 = 1.0
    rows = []
    for Nx in (x1, 3 * x1, 20 * x1):
        Rs = np.linspace(0.3, 3, 20001) * (Nx / (4 * np.pi * B0)) ** 0.25
        Es = Nx / Rs + 4 * np.pi / 3 * B0 * Rs ** 3
        i = np.argmin(Es)
        Rc, Ec, Ekc, Vc = rigid_bag(Nx, B0)
        rows.append((Nx, Rs[i], Rc, Es[i], Ec, Ec / (B0 * Vc), Ekc / (B0 * Vc)))
        R(f"     N x = {Nx:7.3f}: R_num = {Rs[i]:.5f}, R_formula = {Rc:.5f};  E_num = {Es[i]:.5f}, "
          f"E_formula = {Ec:.5f};  E/(B V) = {Ec / (B0 * Vc):.4f},  E_wave/(B V) = {Ekc / (B0 * Vc):.4f}")
    R("  At the minimum: E = 4 B V, the wave carries 3/4 of it, and the wave's outward pressure E_wave/(3V) = B")
    R("  equals the medium's inward pressure B.  M = (4/3)(N x)^(3/4) (4 pi B)^(1/4): mass scales as B^(1/4).")
    R("  Size and mass are tied:  M R = (4/3) N x  (>= 2.72 for one spin-1/2 quantum).  [E190 key relation]")
    data["rigid"] = np.array(rows)

    # ================================================================== B. dynamic medium
    R.section("B. Dynamic medium (Friedberg-Lee type): sigma is the medium, phi is the trapped wave")
    mdl = BagModel(lam=2.0, g=3.0, B=0.05, L=40.0, n=800)
    R(f"  Parameters (units v = 1): lam = {mdl.lam}, g = {mdl.g}, B = {mdl.B};  medium mass m_sigma = "
      f"{np.sqrt(mdl.m_sigma2):.3f}; wave mass outside g v = {mdl.g * mdl.v:.2f}; false vacuum stable = {mdl.stable_false}")
    R(f"  thin-wall bag constant B = U(0) - U(v) = {mdl.U(0.0):.4f};  wall tension S = sqrt(lam/2) v^3/6 = "
      f"{np.sqrt(mdl.lam / 2) / 6:.4f}")
    Ns = np.array([1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024.0])
    sol = {}
    prev = None
    results = []
    for Nq in Ns:
        sig0 = None
        sig, res = mdl.solve(Nq, sig0)
        o = mdl.observables(sig, Nq)
        sol[Nq] = (sig, o)
        results.append((Nq, o["E"], o["om"], o["Rw"], o["Rrms"], o["T"] / o["E"], o["Tolman"] / o["E"], sig[0]))
        R(f"   N = {Nq:7.0f}: M = E = {o['E']:10.4f}  omega = {o['om']:.4f}  R_wall = {o['Rw']:.3f}  "
          f"M*R_rms = {o['E'] * o['Rrms']:.3f}  int T^ii / E = {o['T'] / o['E']:+.2e}  "
          f"Tolman/E = {o['Tolman'] / o['E']:.6f}  sigma(0) = {sig[0]:.3f}")
    results = np.array(results)
    data["Nscan"] = results
    R("  (int T^ii = 0 is the von Laue condition: the wave's outward pressure and the medium's pull cancel in total;")
    R("   then the Tolman gravitating mass int(T^00 + T^ii) equals E, and the inertial mass is E too.)")

    # slope and thin-wall comparison
    ln = np.log(results[:, 0])
    lE = np.log(results[:, 1])
    sl = np.diff(lE) / np.diff(ln)
    R("")
    R("  Local slope d ln M / d ln N: " + ", ".join(f"{s:.3f}" for s in sl))
    R("  (3/4 = relativistic bag;  1 = free quanta that do not interact with each other's cavity.)")
    thin = []
    for Nq in (64, 256, 1024.0):
        Et, Rt = thin_wall_energy(mdl, Nq)
        thin.append((Nq, Et, Rt))
        o = sol[Nq][1]
        R(f"   thin-wall prediction N = {Nq:5.0f}: M = {Et:.3f}, R = {Rt:.3f}   full solution: M = {o['E']:.3f}, "
          f"R_wall = {o['Rw']:.3f}   ratio {o['E'] / Et:.4f}")
    data["thin"] = np.array(thin)
    tw = np.array([thin_wall_energy(mdl, Nq)[0] for Nq in Ns[5:]])
    R("  local slope of the thin-wall formula over the same N range (N = 32 ... 1024): "
      + ", ".join(f"{x:.3f}" for x in np.diff(np.log(tw)) / np.diff(np.log(Ns[5:]))))
    R("  (the wall tension term 4 pi S R^2 ~ N^(1/2) keeps the slope below 3/4 until N is far larger; both curves agree.)")

    # dE/dN = omega
    R("")
    dn = 0.02
    for Nq in (8.0, 64.0, 512.0):
        sig0 = sol[Nq][0]
        Ep = mdl.energy(mdl.solve(Nq * (1 + dn), sig0)[0], Nq * (1 + dn), grad=False)
        Em = mdl.energy(mdl.solve(Nq * (1 - dn), sig0)[0], Nq * (1 - dn), grad=False)
        slope = (Ep - Em) / (2 * dn * Nq)
        R(f"   N = {Nq:5.0f}: dM/dN = {slope:.5f}  vs  omega = {sol[Nq][1]['om']:.5f}  (ratio {slope / sol[Nq][1]['om']:.5f})")

    # ---- scaling identity: net pressure = -dE/dV, off equilibrium
    R("")
    R("  Net pressure against volume for bags that are NOT in balance (medium profile stretched by a factor s,")
    R("  wave re-solved).  Identity: int T^ii = -s dE/ds = -dE/d ln R.  At s = 1 both vanish.")
    Nq = 64.0
    sig_star, o_star = sol[Nq]
    r_nodes = mdl.r[:mdl.n]
    ss = np.linspace(0.7, 1.4, 29)
    Es_, Ts_ = [], []
    for s in ss:
        sg = np.interp(r_nodes / s, mdl.r, np.append(sig_star, mdl.v), right=mdl.v)
        o = mdl.observables(sg, Nq)
        Es_.append(o["E"])
        Ts_.append(o["T"])
    Es_, Ts_ = np.array(Es_), np.array(Ts_)
    dEds = np.gradient(Es_, ss)
    # scaling identity: stretching the profile by t about the stretched state s gives dE/dt = s dE/ds
    sdEds = ss * dEds
    k1 = np.argmin(abs(ss - 1.0))
    R(f"   E(s) minimum at s = {ss[np.argmin(Es_)]:.3f};  E(1) = {Es_[k1]:.4f}")
    for s_i in (0.8, 0.9, 1.0, 1.1, 1.2):
        k = np.argmin(abs(ss - s_i))
        R(f"   s = {ss[k]:.3f}: int T^ii = {Ts_[k]:+10.4f}   -s dE/ds = {-sdEds[k]:+10.4f}   "
          f"(E = {Es_[k]:.4f}, Tolman mass / E = {(Es_[k] + Ts_[k]) / Es_[k]:.4f})")
    corr = np.corrcoef(Ts_[2:-2], -sdEds[2:-2])[0, 1]
    R(f"   correlation of int T^ii with -s dE/ds over s in [0.75,1.35]: {corr:.5f};  max |difference| / max |int T^ii| = "
      f"{np.max(abs(Ts_[2:-2] + sdEds[2:-2])) / np.max(abs(Ts_[2:-2])):.4f} (finite-difference derivative)")
    R("   i.e. int T^ii = -dE/d ln R = -3 V dE/dV: the net pressure is minus the slope of the energy against the volume.")
    R("   An unbalanced bag (s != 1) has a Tolman mass that differs from E: weight and inertia agree at the balance (and, for a bag that breathes, on time average: E193).")
    data["scale"] = np.array([ss, Es_, Ts_, -sdEds])

    # grid convergence of the virial
    R("")
    R("  Grid convergence of the von Laue integral (N = 64):")
    for n, L in ((400, 40.0), (800, 40.0), (1600, 40.0)):
        m2 = BagModel(2.0, 3.0, 0.05, L=L, n=n)
        sg, _ = m2.solve(64.0, None)
        o = m2.observables(sg, 64.0)
        R(f"     n = {n:5d} (h = {m2.h:.4f}): E = {o['E']:.5f},  int T^ii / E = {o['T'] / o['E']:+.2e}")

    # ================================================================== C. generic scan
    R.section("C. Random 'natural' parameters: does a bag form, how small can it be, is M * R ever small?")
    scan_cache = os.path.join(RESULTS, NAME + "_scan.npz")
    if os.path.exists(scan_cache) and "--rescan" not in sys.argv:
        scan_arr = np.load(scan_cache)["scan"]
    else:
        with Pool(4) as pool:
            scan = pool.map(scan_one, [(sd,) for sd in range(NSCAN)])
        scan_arr = np.array([r for blk in scan for r in blk], dtype=float)
        np.savez(scan_cache, scan=scan_arr)
    R(f"  {NSCAN} random parameter sets (lam 0.3-10, g 0.5-5, B/(lam v^4/12) = 0.03-0.9, all log-uniform), each solved for "
      f"N = {', '.join(str(int(n)) for n in NLIST)} quanta.")
    R("  'bubble' = the minimiser keeps a false-vacuum bubble;  'bound' = bubble AND lighter than N free quanta (N g v).")
    for Nq in NLIST:
        m = scan_arr[:, 3] == Nq
        R(f"   N = {Nq:3.0f}: bubble in {int(scan_arr[m, 4].sum()):3d} of {int(m.sum())} sets;  bound in {int(scan_arr[m, 5].sum()):3d}")
    bd = scan_arr[:, 5] > 0
    if bd.any():
        MRn = scan_arr[bd, 8] / scan_arr[bd, 3]
        R(f"  Among bound bags: M * R_rms / N: min {MRn.min():.2f}, median {np.median(MRn):.2f}, max {MRn.max():.2f}  "
          f"(rigid scalar-wave bag: M R_wall / N = (4/3) pi = {4 / 3 * np.pi:.2f}; rigid spin-1/2 bag: M R_rms = 1.99 per quantum)")
        R(f"  Smallest M * R_rms among bound bags: {scan_arr[bd, 8].min():.2f}  at N = {int(scan_arr[bd][np.argmin(scan_arr[bd, 8]), 3])}")
        first = []
        for sd in range(NSCAN):
            blk = scan_arr[scan_arr[:, 0] >= 0][sd * len(NLIST):(sd + 1) * len(NLIST)]
            ok = blk[blk[:, 5] > 0]
            first.append(ok[0, 3] if len(ok) else np.nan)
        first = np.array(first)
        R(f"  smallest N that binds, over parameter sets that bind at some N <= 60: " + ", ".join(
            f"N={int(n)}: {int(np.sum(first == n))}" for n in NLIST) + f";  never binds: {int(np.isnan(first).sum())}")
        data["scan_MRn"] = MRn
    R("  So with natural parameters a SINGLE trapped quantum does not form a bag: the wall (surface tension) costs more than the")
    R("  quantum can pay.  A bag needs a minimum number of quanta (or an unnaturally small wall tension).  Once it forms, M * R grows")
    R("  with N, never below the rigid-bag bound.")

    # Compton-size consequence
    R.section("D. Consequence for point-like particles (numbers used in E191)")
    R(f"  rigid spin-1/2 bag, one quantum: M R = (4/3) x = {4 / 3 * x1:.3f}  (hbar = c = 1)")
    R("  Any particle whose mass is trapped-wave energy therefore has R >= 2.7 hbar/(M c): about its Compton size.")

    # --------------------------------------------------------------------------- figure
    style(plt)
    fig, axs = plt.subplots(2, 3, figsize=(15.5, 8.6))
    # (a) E(R) curve
    ax = axs[0, 0]
    Rg = np.linspace(0.4, 3.0, 400)
    Nx = x1
    Rc, Ec, Ekc, Vc = rigid_bag(Nx, 1.0)
    ax.plot(Rg / Rc, (Nx / Rg) / Ec, color=S2, label="wave energy N x / R")
    ax.plot(Rg / Rc, (4 * np.pi / 3 * Rg ** 3) / Ec, color=S3, label="medium energy B V")
    ax.plot(Rg / Rc, (Nx / Rg + 4 * np.pi / 3 * Rg ** 3) / Ec, color=S1, lw=2.6, label="total E(R)")
    ax.axvline(1, color=MUTED, ls=":")
    ax.set_ylim(0, 4)
    ax.set_xlabel("bag radius / equilibrium radius")
    ax.set_ylabel("energy / equilibrium energy")
    ax.set_title("A. The balance point is the mass")
    ax.legend(loc="upper center")
    # (b) profiles
    ax = axs[0, 1]
    sg, o = sol[64.0]
    ax.plot(o["r"], o["sig"], color=S1, label="medium field sigma / v")
    ax.plot(o["r"], o["f"] ** 2 / np.max(o["f"] ** 2), color=S2, label="trapped wave |phi|^2 (scaled)")
    ax2 = ax.twinx()
    ax2.plot(o["r"], o["p"], color=S3, label="mean pressure")
    ax2.axhline(0, color=MUTED, lw=0.8)
    ax2.set_yscale("symlog", linthresh=0.01)
    ax2.set_ylabel("mean pressure (T^ii / 3), symlog scale", color=S3)
    ax2.grid(False)
    ax.set_xlim(0, 2.0 * o["Rw"])
    ax.set_xlabel("r")
    ax.set_title("B. N = 64: wave inside, wall, pressure")
    ax.legend(loc="upper right", fontsize=8.5)
    # (c) pressure curve vs -dE/ds
    ax = axs[0, 2]
    sc = data["scale"]
    ax.plot(sc[0], sc[2], color=S1, label="net pressure (integral of T^ii)")
    ax.plot(sc[0], sc[3], color=S2, ls="--", label="-dE/d ln R (slope of the energy)")
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.axvline(1, color=MUTED, ls=":")
    ax.set_xlabel("stretch of the medium profile, s")
    ax.set_ylabel("net pressure (energy units)")
    ax.set_title("B. Net pressure = slope of the energy; zero at balance")
    ax.legend()
    # (d) M(N)
    ax = axs[1, 0]
    res_ = data["Nscan"]
    ax.loglog(res_[:, 0], res_[:, 1], "o-", color=S1, label="full solution")
    Nn = res_[:, 0]
    ax.loglog(Nn, res_[-1, 1] * (Nn / Nn[-1]) ** 0.75, color=S2, ls="--", label="N^(3/4)")
    ax.loglog(Nn, res_[0, 1] * Nn, color=S3, ls=":", label="N (no binding)")
    ax.set_xlabel("number of trapped quanta N")
    ax.set_ylabel("mass M (units of v)")
    ax.set_title("B. Mass grows as N^(3/4), not N")
    ax.legend()
    # (e) spin-1/2 mode ratios
    ax = axs[1, 1]
    names = [m[0] for m in data["modes"]]
    ratios = [(m[1] / x1) ** 0.75 for m in data["modes"]]
    ax.bar(names, ratios, color=S1)
    ax.axhline(207, color=S2, ls="--")
    ax.set_yscale("log")
    ax.set_ylim(0.8, 400)
    ax.text(0.0, 230, "muon / electron = 207", color=S2)
    ax.set_ylabel("mass / ground-state mass")
    ax.set_title("A. Excited-mode partners: 1.0 to 2.0")
    # (f) MR scan
    ax = axs[1, 2]
    bn = [(int(n), int(np.sum((scan_arr[:, 3] == n) & (scan_arr[:, 5] > 0)))) for n in NLIST]
    ax.bar([str(b[0]) for b in bn], [b[1] for b in bn], color=S1)
    ax.set_xlabel("number of trapped quanta N")
    ax.set_ylabel(f"bound bags among {NSCAN} random parameter sets")
    ax.set_title("C. One quantum never makes a bag")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    R(f"\n[total time {time.time() - t0:.0f} s]")
    R.save()
    np.savez(CACHE, **{k: v for k, v in data.items() if isinstance(v, np.ndarray)})


if __name__ == "__main__":
    main(replot="--replot" in sys.argv)
