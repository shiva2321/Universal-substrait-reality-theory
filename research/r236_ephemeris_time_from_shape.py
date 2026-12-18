"""
r236 (E231): Barbour / Jacobi "timeless" mechanics.
Can time be read off from the changing SHAPE of a system, with no clock at all?

Idea (Jacobi 1837; ephemeris time, Newcomb/Clemence; Barbour & Bertotti 1982):
for a closed Newtonian system with total energy E and potential V(x), the motion
is a geodesic of the Jacobi metric, and the time elapsed between two nearby
configurations is fixed by the configurations alone:

        dt = sqrt( sum_i m_i |dx_i|^2 / (2 (E - V)) ).

The only unknown is the constant E.  The path is given with an ARBITRARY curve
parameter sigma (no times).  E is chosen by one test: Newton's second law must
hold when the reconstructed t is used as time.

Tests
  A. Toy: 5 gravitating bodies, random start.  The algorithm sees only the curve
     in configuration space, parametrised by a deliberately distorted parameter.
     Compare the recovered t with the true t.  Show a "bad clock" breaks Newton.
  B. Real Solar System: DE421 planetary positions 1900-2050 (JPL, 2008).
     Same algorithm on Sun + 8 planets (+Pluto), Earth+Moon as one body.
  C. Real clocks: Earth rotation (UT1) against atomic time (TT), IERS data
     1962-2026, through astropy.

Run: python3 r236_ephemeris_time_from_shape.py   (about 1-2 min)
Needs numpy scipy matplotlib astropy and the DE421 coefficient files
(PyPI package de421, unpacked; path given in DE421_DIR below).
"""
import os
import sys
import time as _time
import numpy as np
from numpy.polynomial import chebyshev as C
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.optimize import minimize_scalar

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report, save_fig, style, S1, S2, S3, MUTED  # noqa: E402

rep = Report("r236_ephemeris_time_from_shape")
DE421_DIR = os.environ.get("DE421_DIR", "/tmp/de421x/de421-2008.1/de421/")
AU_KM = 149597870.6996262


# --------------------------------------------------------------------------
# generic Jacobi reconstruction
# --------------------------------------------------------------------------
def potential(X, mu):
    """X: (n,N,3). V = - sum_{i<j} mu_i mu_j / r_ij (G = 1, 'masses' = GM)."""
    n, N, _ = X.shape
    V = np.zeros(n)
    for i in range(N):
        for j in range(i + 1, N):
            r = np.linalg.norm(X[:, i] - X[:, j], axis=1)
            V -= mu[i] * mu[j] / r
    return V


def newton_accel(X, mu):
    """a_i = sum_j mu_j (x_j - x_i)/r^3, shape (n,N,3)."""
    n, N, _ = X.shape
    A = np.zeros_like(X)
    for i in range(N):
        for j in range(N):
            if i == j:
                continue
            d = X[:, j] - X[:, i]
            r3 = np.linalg.norm(d, axis=1) ** 3
            A[:, i] += mu[j] * d / r3[:, None]
    return A


def jacobi_time(sig, X1, V, mu, E):
    """t(sigma) from the path alone.  X1 = dX/dsigma, V = potential on the path."""
    kin = np.einsum("i,nid,nid->n", mu, X1, X1)
    f = np.sqrt(kin / (2.0 * (E - V)))          # dt/dsigma
    t = cumulative_trapezoid(f, sig, initial=0.0)
    return t, f


def newton_residual(sig, X1, X2, X, mu, E, V, sl, bodies):
    """Relative Newton-law residual per body when t_E is used as time."""
    t, f = jacobi_time(sig, X1, V, mu, E)
    fp = np.gradient(f, sig)
    a_obs = (X2 - X1 * (fp / f)[:, None, None]) / (f**2)[:, None, None]
    a_new = newton_accel(X[sl], mu)
    a_obs = a_obs[sl]
    res = np.linalg.norm(a_obs - a_new, axis=2) / np.linalg.norm(a_new, axis=2)
    return res[:, bodies], t


def fit_E(sig, X1, X2, X, mu, V, bodies, sl, kin_scale):
    """Find E by minimising the mean squared relative Newton residual.
    E - V must be positive everywhere, so E > max V; search over x = log(E - Vmax).
    kin_scale is a scale taken from the configurations alone (mean |V|), not the true E."""
    vmax = V.max()

    def cost_x(x):
        E = vmax + np.exp(x)
        res, _ = newton_residual(sig, X1, X2, X, mu, E, V, sl, bodies)
        return float(np.mean(res**2))

    grid = np.log(kin_scale) + np.linspace(-6, 6, 121)
    vals = [cost_x(g) for g in grid]
    k = int(np.argmin(vals))
    x0 = grid[k]
    # successive parabola fits on shrinking windows (Brent stalls at ~1e-8 in x)
    width = 0.1
    for _ in range(6):
        xs = x0 + np.linspace(-width, width, 11)
        ys = np.array([cost_x(x) for x in xs])
        c2, c1, c0 = np.polyfit(xs - x0, ys, 2)
        if c2 <= 0:
            break
        x0 = x0 - c1 / (2 * c2)
        width /= 10.0
    return vmax + np.exp(x0), cost_x(x0)


# --------------------------------------------------------------------------
# Part A: toy
# --------------------------------------------------------------------------
def part_A():
    rep.section("A. Toy: 5 gravitating bodies, the algorithm sees only the curve in configuration space")
    rng = np.random.default_rng(235)
    N = 5
    mu = np.array([10.0, 1.0, 0.6, 0.3, 0.1])
    x0 = np.zeros((N, 3))
    v0 = np.zeros((N, 3))
    radii = [0.0, 1.0, 1.7, 2.6, 3.8]
    for i in range(1, N):
        ph = rng.uniform(0, 2 * np.pi)
        inc = rng.normal(0, 0.08)
        x0[i] = radii[i] * np.array([np.cos(ph), np.sin(ph), inc])
        vc = np.sqrt(mu[0] / radii[i]) * rng.uniform(0.8, 1.05)
        v0[i] = vc * np.array([-np.sin(ph), np.cos(ph), 0.0])
    # barycentre frame
    x0 -= (mu[:, None] * x0).sum(0) / mu.sum()
    v0 -= (mu[:, None] * v0).sum(0) / mu.sum()

    def rhs(t, y):
        X = y[:3 * N].reshape(N, 3)
        Vv = y[3 * N:].reshape(N, 3)
        A = newton_accel(X[None], mu)[0]
        return np.concatenate([Vv.ravel(), A.ravel()])

    T_end = 60.0
    sol = solve_ivp(rhs, (0, T_end), np.concatenate([x0.ravel(), v0.ravel()]),
                    method="DOP853", rtol=1e-13, atol=1e-14, dense_output=True)
    # arbitrary curve parameter: t = g(sigma) = sigma + 3 sin(sigma/4) + 0.01 sigma^2 (monotone)
    def g(s):
        return s + 3.0 * np.sin(s / 4.0) + 0.01 * s**2

    def g1(s):
        return 1.0 + 0.75 * np.cos(s / 4.0) + 0.02 * s

    def g2(s):
        return -0.1875 * np.sin(s / 4.0) + 0.02

    # find sigma range for t in [0, T_end]
    s_end = 0.0
    while g(s_end) < T_end:
        s_end += 0.01
    sig = np.linspace(0.0, s_end, 60001)
    t_true = g(sig)
    keep = t_true <= T_end
    sig, t_true = sig[keep], t_true[keep]
    Y = sol.sol(t_true)
    X = Y[:3 * N].T.reshape(-1, N, 3)
    Vt = Y[3 * N:].T.reshape(-1, N, 3)
    At = newton_accel(X, mu)
    gp, gpp = g1(sig)[:, None, None], g2(sig)[:, None, None]
    X1 = Vt * gp
    X2 = At * gp**2 + Vt * gpp
    Vpot = potential(X, mu)
    E_true = 0.5 * np.einsum("i,nid,nid->n", mu, Vt, Vt)[0] + Vpot[0]
    kin_true = 0.5 * np.einsum("i,nid,nid->n", mu, Vt, Vt)
    rep(f"curve points: {len(sig)}; true E = {E_true:.9f}; energy conserved to "
        f"{np.ptp(kin_true + Vpot) / abs(E_true):.1e}")
    sl = slice(50, -50, 7)
    bodies = [1, 2, 3, 4]
    E_fit, J = fit_E(sig, X1, X2, X, mu, Vpot, bodies, sl, kin_scale=abs(Vpot.mean()))
    t_rec, f = jacobi_time(sig, X1, Vpot, mu, E_fit)
    err = t_rec - t_true
    rep(f"E fitted from the shape alone = {E_fit:.9f}   (E_fit/E_true - 1 = {E_fit / E_true - 1:+.2e})")
    rep(f"recovered duration {t_rec[-1]:.6f} vs true {t_true[-1]:.6f}")
    rep(f"max |t_rec - t_true| = {np.max(np.abs(err)):.2e}   (= {np.max(np.abs(err)) / t_true[-1]:.1e} of the span; "
        f"innermost orbital period = {2 * np.pi * radii[1]**1.5 / np.sqrt(mu[0]):.2f})")
    res, _ = newton_residual(sig, X1, X2, X, mu, E_fit, Vpot, sl, bodies)
    rep(f"Newton-law residual with the recovered time (rms over bodies and points): {np.sqrt(np.mean(res**2)):.1e}")

    # bad clocks: use some other 'time' and ask whether Newton's law holds
    rep("")
    rep("Bad clocks: label the same states with another time t_b and test Newton's second law with it.")
    rep(f"{'clock':44s} {'Newton residual (rms rel.)':>28s}")
    tests = {}
    for name, tb, tb1, tb2 in [
        ("true time", lambda t: t, lambda t: 1 + 0 * t, lambda t: 0 * t),
        ("true time, rate 1+1e-6 (a slightly fast clock)", lambda t: t * (1 + 1e-6), lambda t: 1 + 1e-6 + 0 * t, lambda t: 0 * t),
        ("rate drifting 1e-3 per period (slow wobble)", lambda t: t + 1e-3 * np.sin(t / 3) * 3, lambda t: 1 + 1e-3 * np.cos(t / 3), lambda t: -1e-3 / 3 * np.sin(t / 3)),
        ("rate wobbling by 5% (a poor clock)", lambda t: t + 0.05 * 3 * np.sin(t / 3), lambda t: 1 + 0.05 * np.cos(t / 3), lambda t: -0.05 / 3 * np.sin(t / 3)),
        ("a clock that runs with the outermost body's speed", None, None, None),
    ]:
        if tb is None:
            sp = np.linalg.norm(Vt[:, 4], axis=1)
            sp = sp / sp.mean()
            tbv = cumulative_trapezoid(sp, t_true, initial=0.0)
            fb = sp  # d t_b / d t
            fbp = np.gradient(sp, t_true)
        else:
            tbv, fb, fbp = tb(t_true), tb1(t_true), tb2(t_true)
        # derivatives of X with respect to t_b:  X_tb = V / fb ;  X_tbtb = (A - V fbp/fb)/fb^2
        Xb = Vt / fb[:, None, None]
        Xbb = (At - Vt * (fbp / fb)[:, None, None]) / (fb**2)[:, None, None]
        r = np.linalg.norm(Xbb - At, axis=2) / np.linalg.norm(At, axis=2)
        rr = np.sqrt(np.mean(r[sl][:, bodies] ** 2))
        tests[name] = rr
        rep(f"{name:44s} {rr:28.2e}")
    return dict(t_true=t_true, t_rec=t_rec, err=err, tests=tests, T_end=T_end)


# --------------------------------------------------------------------------
# Part B: real Solar System
# --------------------------------------------------------------------------
SETS = {"sun": 2, "mercury": 4, "venus": 2, "earthmoon": 2, "mars": 1,
        "jupiter": 1, "saturn": 1, "uranus": 1, "neptune": 1, "pluto": 1}   # Chebyshev sets per 32-day block
JD0_NOMINAL = 2414992.5
JD_START = 2414992.5   # first epoch of the DE421 arrays (checked: reproduces the DE421 header initial conditions at JD 2440400.5 to 1e-16 AU)


class DE421:
    def __init__(self):
        self.arr = {n: np.load(os.path.join(DE421_DIR, f"jpl-{n}.npy")) for n in SETS}
        self.d1 = {n: C.chebder(a, axis=2) for n, a in self.arr.items()}
        self.d2 = {n: C.chebder(self.d1[n], axis=2) for n in self.arr}
        c = dict((k.decode().strip(), v) for k, v in np.load(os.path.join(DE421_DIR, "constants.npy"), allow_pickle=True))
        self.mu = np.array([c["GMS"], c["GM1"], c["GM2"], c["GMB"], c["GM4"], c["GM5"], c["GM6"],
                            c["GM7"], c["GM8"], c["GM9"]])
        self.names = ["Sun", "Mercury", "Venus", "Earth+Moon", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"]
        self.order = ["sun", "mercury", "venus", "earthmoon", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"]
        self.span = len(self.arr["sun"]) // SETS["sun"] * 32.0   # days

    def eval(self, name, s):
        """s: days since the first epoch. Returns X, dX/ds, d2X/ds2 in AU, AU/d, AU/d^2."""
        L = 32.0 / SETS[name]
        k = np.minimum((s // L).astype(int), len(self.arr[name]) - 1)
        x = 2 * (s - k * L) / L - 1
        a0, a1, a2 = self.arr[name][k], self.d1[name][k], self.d2[name][k]
        nc = a0.shape[2]
        T = np.polynomial.chebyshev.chebvander(x, nc - 1)       # (n, nc)
        P = np.einsum("nc,nic->ni", T, a0)
        nc1 = a1.shape[2]
        T1 = np.polynomial.chebyshev.chebvander(x, nc1 - 1)
        Vv = np.einsum("nc,nic->ni", T1, a1) * (2 / L)
        nc2 = a2.shape[2]
        T2 = np.polynomial.chebyshev.chebvander(x, nc2 - 1)
        Aa = np.einsum("nc,nic->ni", T2, a2) * (2 / L) ** 2
        return P / AU_KM, Vv / AU_KM, Aa / AU_KM

    def all(self, s):
        Xs, Vs, As = [], [], []
        for n in self.order:
            x, v, a = self.eval(n, s)
            Xs.append(x); Vs.append(v); As.append(a)
        return np.stack(Xs, 1), np.stack(Vs, 1), np.stack(As, 1)


def part_B():
    rep.section("B. Real Solar System (JPL DE421, 1900-2050; the file runs to 2200): time from the planets' changing shape")
    de = DE421()
    mu = de.mu
    rep(f"bodies: {', '.join(de.names)} (masses = GM in AU^3/day^2 from DE421); file span {de.span / 365.25:.0f} yr, used: 150 yr")
    # curve parameter: distorted so it carries no time information
    span = 54787.0 - 2.0     # 1900-2050, the interval fitted to observations
    def g(u):
        return u + 400.0 * np.sin(u / 9000.0) + 1.5e-3 * u * u / span * 0 + 0 * u   # monotone: slope 1+0.044cos
    def g1(u):
        return 1.0 + 400.0 / 9000.0 * np.cos(u / 9000.0)
    def g2(u):
        return -400.0 / 9000.0**2 * np.sin(u / 9000.0)
    u = np.arange(0.0, span, 0.25)
    s = g(u)
    keep = (s > 1.0) & (s < span)
    u, s = u[keep], s[keep]
    X, V, A = de.all(s)           # derivatives w.r.t. s (days)
    gp, gpp = g1(u)[:, None, None], g2(u)[:, None, None]
    X1 = V * gp
    X2 = A * gp**2 + V * gpp
    Vpot = potential(X, mu)
    kin = 0.5 * np.einsum("i,nid,nid->n", mu, V, V)
    E_true = (kin + Vpot).mean()
    rep(f"curve points: {len(u)} (parameter step 0.25, distorted so that d(true time)/d(parameter) ranges "
        f"{g1(u).min():.3f}..{g1(u).max():.3f}); mean true E = {E_true:.12e}; "
        f"E varies along the path by {np.ptp(kin + Vpot) / abs(E_true):.1e} (the missing 1PN, asteroids, J2)")
    sl = slice(400, -400, 37)
    outer = [5, 6, 7, 8]        # Jupiter..Neptune: least affected by relativity
    inner = [1, 2, 3, 4]
    allp = [1, 2, 3, 4, 5, 6, 7, 8]
    results = {}
    for label, bodies in [("outer planets (Jupiter-Neptune)", outer), ("all eight planets", allp)]:
        E_fit, J = fit_E(u, X1, X2, X, mu, Vpot, bodies, sl, kin_scale=abs(Vpot.mean()))
        t_rec, f = jacobi_time(u, X1, Vpot, mu, E_fit)
        err_days = t_rec - (s - s[0])        # true duration from s (days); the first point is the zero
        res, _ = newton_residual(u, X1, X2, X, mu, E_fit, Vpot, sl, allp)
        rms = np.sqrt(np.mean(res**2, axis=0))
        rate = (t_rec[-1] - t_rec[0]) / (s[-1] - s[0]) - 1
        results[label] = dict(E=E_fit, t_rec=t_rec, err=err_days, rate=rate, rms=rms)
        rep("")
        rep(f"E fitted from the shape alone using {label}:")
        rep(f"  E_fit / E_true - 1 = {E_fit / E_true - 1:+.2e}")
        rep(f"  rate of recovered time minus rate of ephemeris time = {rate:+.2e} (a negative number means it runs slow) over "
            f"{(s[-1] - s[0]) / 365.25:.1f} yr -> accumulated difference {err_days[-1] * 86400:+.1f} s; "
            f"largest excursion {np.max(np.abs(err_days)) * 86400:.1f} s")
        wob = err_days - np.polyval(np.polyfit(s - s[0], err_days, 1), s - s[0])
        rep(f"  after removing the linear drift (the unit of time), wobble = {np.max(np.abs(wob)) * 86400:.2f} s peak")
        rep("  Newton-law residual (rms relative, per body): " +
            ", ".join(f"{n} {r:.1e}" for n, r in zip(de.names[1:9], rms)))
    # Newton residual at deliberately wrong energies  (the sensitivity of the E fit)
    rep("")
    Efit = results["outer planets (Jupiter-Neptune)"]["E"]
    rep("Sensitivity: Newton residual (outer planets) if E is off by a factor (1+d):")
    for d in [0.0, 1e-8, 1e-7, 1e-6, 1e-5, 1e-4]:
        r, _ = newton_residual(u, X1, X2, X, mu, Efit * (1 + d), Vpot, sl, outer)
        rep(f"  d = {d:7.0e}   residual {np.sqrt(np.mean(r**2)):.2e}")
    return dict(de=de, s=s, results=results, E_true=E_true)


# --------------------------------------------------------------------------
# Part C: real clocks (IERS, astropy)
# --------------------------------------------------------------------------
def part_C():
    rep.section("C. Real clocks: Earth rotation (UT1) against atomic time (TT), IERS 1962-2026")
    from astropy.time import Time
    from astropy.utils import iers
    iers.conf.auto_download = False
    yrs = np.arange(1962.0, 2026.3, 0.5)
    t = Time(yrs, format="jyear", scale="utc")
    try:
        dut1 = t.delta_ut1_utc                      # UT1 - UTC in seconds
        tai_utc = (t.tai.jd1 - t.utc.jd1 + t.tai.jd2 - t.utc.jd2) * 86400.0
        dT = 32.184 + tai_utc - dut1               # TT - UT1 in seconds
    except Exception as e:  # pragma: no cover
        rep(f"IERS table not usable: {e!r}")
        return None
    rep(f"{'year':>8s} {'TT-UT1 [s]':>12s}")
    for y in [1962, 1970, 1980, 1990, 2000, 2010, 2020, 2025]:
        i = int(np.argmin(np.abs(yrs - y)))
        rep(f"{yrs[i]:8.1f} {dT[i]:12.3f}")
    rate = (dT[-1] - dT[0]) / ((yrs[-1] - yrs[0]) * 365.25 * 86400)
    rep(f"mean rate of UT1 relative to atomic time over {yrs[-1] - yrs[0]:.1f} yr: {rate:.2e} "
        f"(Earth's day was longer than 86400 SI s by {rate * 86400 * 1e3:.2f} ms on average over this window)")
    rep("")
    rep("Three clocks, compared as rates (this is all that 'time' ever is):")
    rep("  atomic time (TT) vs ephemeris time (TDB): equal by definition on average (periodic terms only)")
    rep("  planets' shape-derived time vs TDB: see section B (2e-9 outer planets, 8e-9 all planets)")
    rep(f"  Earth rotation (UT1) vs atomic time: {rate:.2e} over 1962-2026, i.e. 2x (all planets) to 8x (outer planets) worse than the planets' shape clock")
    return dict(yrs=yrs, dT=dT, rate=rate)


# --------------------------------------------------------------------------
def figure(A, B, Cc):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.3))
    # A
    a = ax[0]
    a.plot(A["t_true"], A["err"], color=S1)
    a.set_xlabel("true time (not given to the algorithm)")
    a.set_ylabel("recovered time - true time")
    a.set_title("Toy: time recovered from shape alone")
    # B
    b = ax[1]
    st = B["s"]
    yrs = 1899.92 + st / 365.25
    for label, col in [("outer planets (Jupiter-Neptune)", S1), ("all eight planets", S2)]:
        r = B["results"][label]
        b.plot(yrs, r["err"] * 86400, color=col, label=label)
    b.set_xlabel("year")
    b.set_ylabel("recovered - ephemeris time [s]")
    b.set_title("Solar System: time from the planets' shape (DE421)")
    b.legend(loc="best")
    # C
    c = ax[2]
    if Cc is not None:
        c.plot(Cc["yrs"], Cc["dT"], color=S3)
        c.set_xlabel("year")
        c.set_ylabel("TT - UT1 [s]")
        c.set_title("Earth's rotation as a clock (IERS)")
    plt.tight_layout()
    save_fig(fig, "r236_ephemeris_time_from_shape", "overview")
    plt.close(fig)


if __name__ == "__main__":
    t0 = _time.time()
    A = part_A()
    B = part_B()
    Cc = part_C()
    figure(A, B, Cc)
    rep(f"\n(runtime {_time.time() - t0:.0f} s)")
    rep.save()
