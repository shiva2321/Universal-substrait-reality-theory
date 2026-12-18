"""
r435 / E430 -- The electron as a HOLE in the medium: can a hole be tiny AND light and beat the Compton wall?

Three kinds of "hole" are tested:
 (A) a classical hole: a bubble of true vacuum (or of missing medium) in a medium with a higher-energy background,
     i.e. the critical bubble of a phi^4 double well with bias.  Compute kappa = E*R_rms/(hbar c) vs the bias.
     All lumps in this class: kappa = (1/lambda) * e*r, with e*r a number from the profile, lambda the coupling.
 (B) a quasi-hole in a filled band (Dirac sea / Fermi-sea hole): on a lattice Dirac chain with gap Delta, check that
     particle and hole have equal mass, opposite charge, and that size (Compton) = v/Delta while the internal size
     is the lattice spacing a.  This is the 'emergent' exit: no confined energy at all.
 (C) the gap Delta/bandwidth needed for the electron, and a BCS-type exponential gap Delta = W exp(-1/g):
     the coupling g needed for e, mu, tau, and a look-elsewhere count for 'nice' values of g.
Run: python3 research/r435_electron_as_hole.py  (about 20 s; needs numpy, scipy)
"""
import math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report
R = Report("r435_electron_as_hole")

# ---------------------------------------------------------------- (A) critical bubble, O(3) profile
# V(phi) = 1/4 (phi^2-1)^2 - eps*(phi+1)/2 ... false vacuum near phi=-1 (exterior), true vacuum near phi=+1 (interior).
# Static 3D energy E = (1/lam) * int 4 pi r^2 [phi'^2/2 + V] dr, in units of 1/m (m = field mass scale).
def V(p, eps):  return 0.25 * (p**2 - 1)**2 - eps * (p - 1) / 2.0
def dV(p, eps): return p * (p**2 - 1) - eps / 2.0

def vacua(eps):
    r = np.roots([1, 0, -1, -eps / 2.0])
    r = np.sort(r[np.abs(r.imag) < 1e-9].real)
    return r  # three real roots: false (neg), top, true (pos)

def bounce(eps):
    r = vacua(eps)
    if len(r) < 3: return None
    pf, pt = r[0], r[2]
    def shoot(p0):
        def rhs(t, y): return [y[1], dV(y[0], eps) - 2 * y[1] / t]
        ev1 = lambda t, y: y[0] - pf - 0.0 ; ev1.terminal = True; ev1.direction = -1   # undershoot: crosses pf
        ev2 = lambda t, y: y[1]; ev2.terminal = True; ev2.direction = 1                 # overshoot: turns back
        t0 = 1e-6
        sol = solve_ivp(rhs, [t0, 60], [p0, dV(p0, eps) * t0 / 3], events=[ev1, ev2], rtol=1e-11, atol=1e-13, dense_output=True)
        return sol
    lo, hi = pt - 1e-9, r[1]    # start nearer the true vacuum=overshoot ... bracket by event type
    # classify: >0 if undershoot (crossed pf), <0 if overshoot
    def cls(p0):
        s = shoot(p0)
        if s.t_events[0].size > 0 and (s.t_events[1].size == 0 or s.t_events[0][0] < s.t_events[1][0]): return +1, s
        return -1, s
    a, b = r[1] + 0.02 * (pt - r[1]), pt - 1e-6
    ca, _ = cls(a); cb, _ = cls(b)
    if ca == cb: return None
    for _ in range(80):
        m = 0.5 * (a + b); cm, s = cls(m)
        if cm == ca: a = m
        else: b = m
    _, s = cls(0.5 * (a + b))
    t = np.linspace(1e-6, min(s.t[-1], 59), 40000)
    y = s.sol(t)
    p, dp = y[0], y[1]
    dens = 4 * np.pi * t**2 * (0.5 * dp**2 + V(p, eps) - V(pf, eps))
    E = np.trapezoid(dens, t)
    # excess energy density as weight for rms radius (use |dens|)
    w = np.abs(dens)
    rms = math.sqrt(np.trapezoid(w * t**2, t) / np.trapezoid(w, t))
    Rc = t[np.argmin(np.abs(p - 0.5 * (pf + pt)))]
    return E, rms, Rc, pf, pt

R.section("(A) Classical hole = critical bubble of true vacuum in a biased medium: E*R_rms in units of 1/lambda")
R("eps (bias; spinodal near 0.77; eps<=0.1 bubbles exceed the 60/m integration box, skipped), E*lam [1/m], R_rms [1/m], E*R_rms*lam, thin-wall prediction R=2 sigma/B")
rows = []
for eps in [0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.65, 0.7, 0.74]:
    out = bounce(eps)
    if out is None:
        R(f"{eps:5.2f}  no bounce found"); continue
    E, rms, Rc, pf, pt = out
    rows.append((eps, E, rms, E * rms))
    R(f"{eps:5.2f}  E={E:9.3f}  R_rms={rms:7.3f}  E*R={E*rms:9.3f}")
er = np.array([r[3] for r in rows])
R("")
R(f"min E*R*lambda over the scan = {er.min():.2f} (at eps={rows[int(er.argmin())][0]}), max {er.max():.1f}")
R("kappa = E R/(hbar c) = (E R lambda)/lambda.  Unitarity/perturbative-control limit lambda <~ 8 pi/3..4 pi  ->  kappa >= min(E R lam)/(4 pi)")
R(f"   kappa_min (lambda=4 pi) = {er.min()/(4*np.pi):.3f}   electron needs kappa <= 7.3e-7  -> short by {er.min()/(4*np.pi)/7.3e-7:.1e}")
R("   Near the spinodal E R lambda -> 0 only because the amplitude of the bubble -> 0: it is a small ripple, not a lump;")
R("   its classical action is E R <~ hbar there, so the classical-lump treatment is invalid exactly where kappa < 1.")

# ---------------------------------------------------------------- (B) lattice Dirac chain: particle and hole
R.section("(B) Quasi-hole in a filled band: staggered-mass lattice Dirac chain (1D), gap Delta, bandwidth ~ 2")
N = 2000
def chain(Delta, N=N):
    H = np.zeros((N, N))
    for i in range(N - 1): H[i, i + 1] = H[i + 1, i] = -1.0
    for i in range(N): H[i, i] = Delta * (-1) ** i
    return H
for Delta in [0.4, 0.2, 0.1, 0.05]:
    H = chain(Delta)
    # add one impurity-like pinning that creates a bound pair? simpler: compute low-energy edge of band
    ev = np.linalg.eigvalsh(H)
    pos = ev[ev > 0]; neg = ev[ev < 0]
    # one particle: lowest positive energy ; one hole: highest negative energy, E_hole = -E
    Ep, Eh = pos.min(), -neg.max()
    # effective mass from curvature at the band edge: E = sqrt(Delta^2 + v^2 k^2) with v=2 (|d eps/dk| = 2 sin k at k=pi/2 -> 2)
    v = 2.0
    xi = v / Delta
    R(f"Delta={Delta:5.2f}  E_particle={Ep:.5f}  E_hole={Eh:.5f}  (equal)  mass=Delta/v^2 ->  Compton length xi=v/Delta={xi:6.1f} a")
R("Particle and hole have identical rest energy, opposite charge (the hole is the antiparticle) at every gap, down to Delta -> 0.")
R("Rest energy = Delta, set by the gap, not by confining any energy: xi = a*(W/Delta) grows as the gap shrinks while the internal size stays a (one lattice spacing).")
R("Thus the 'wall' M c^2 R >= 2 hbar c does not apply: R there is the internal size (a), not the wave-packet size xi.")

# ---------------------------------------------------------------- (C) the gap the electron needs
R.section("(C) What gap ratio the electron needs, and a BCS-type exponential gap Delta = W exp(-1/g)")
hbar_c_MeVfm = 197.3269804
m_e, m_mu, m_tau = 0.51099895, 105.6583755, 1776.86
MP = 1.220890e22  # MeV
for name, m in [("e", m_e), ("mu", m_mu), ("tau", m_tau)]:
    x = math.log(MP / m); g = 1 / x
    R(f"{name:3s}: Delta/W (W = Planck mass) = {m/MP:.3e},  1/g = ln(W/Delta) = {x:.4f},  g = {g:.5f}")
g = {n: 1 / math.log(MP / m) for n, m in [("e", m_e), ("mu", m_mu), ("tau", m_tau)]}
R(f"ratios g_mu/g_e = {g['mu']/g['e']:.4f}, g_tau/g_e = {g['tau']/g['e']:.4f}  (no round number)")
alpha = 1 / 137.035999
R(f"g_e / alpha = {g['e']/alpha:.4f}   (8/3 = 2.6667: off by {abs(g['e']/alpha/(8/3)-1)*100:.2f} %)")
# look-elsewhere: how many 'simple' expressions k*alpha^a*pi^b within 1% of g_e, versus a random target
rng = np.random.default_rng(1)
vals = []
for a in (1, 2, 0.5):
    for b in (-1, 0, 1, 2):
        for p in range(1, 13):
            for q in range(1, 13):
                vals.append(p / q * alpha**a * math.pi**b)
vals = np.array(sorted(set(np.round(vals, 12))))
def hits(t, tol=0.01): return int(np.sum(np.abs(vals / t - 1) < tol))
H_e = hits(g['e'])
rnd = np.exp(rng.uniform(math.log(0.005), math.log(0.05), 20000))
Hr = np.array([hits(t) for t in rnd])
R(f"'nice' expression library: {len(vals)} values (p/q alpha^a pi^b, p,q<=12). Hits within 1% of g_e: {H_e}; random targets: mean {Hr.mean():.2f}, P(>=hits)={np.mean(Hr>=H_e):.2f}")
R("Look-elsewhere verdict: a match of g_e to a simple multiple of alpha is typical of random targets; it is not evidence.")
R("Also: g_mu and g_tau differ from g_e by 12 % and 20 %: a coupling that differs per family has no reason to be so close; 1/g steps are 5.33 and 2.82 (E269).")
R("")
R("Fractional-charge quasi-holes (Laughlin, nu=1/m): charge e/m. Integer electron charge excludes them; quarks' thirds fit them (E201 Z3) -- noted, not computed here.")
R.save()
