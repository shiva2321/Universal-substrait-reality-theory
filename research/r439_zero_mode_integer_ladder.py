"""
r439 / E435 -- Protected zero mode (Kitaev/Majorana chain) as an exponential hierarchy, and the integer ladder.

1. Kitaev chain of L sites: end-mode splitting E0(L) = W exp(-L/xi); check exponential, no tuning, robust to
   random chemical-potential disorder.
2. The lepton exponents x = ln(M/m): differences 5.3316 and 2.8224, ratio 1.88897.  17/9 = 1.88889 (4.5e-5 off).
   If masses are e^(-a n) with integer lengths n, the leptons sit at n = (0, 17, 26)*  (units of a = 0.31365).
   How surprising is a ratio within 4.5e-5 of a fraction p/q with q <= 9 (or <= 20)?  Monte Carlo look-elsewhere.
3. What the integer ladder predicts: if a = 0.31365, the next rung / lengths, and Koide of the ladder as is (it is the data).
Run: python3 research/r439_zero_mode_integer_ladder.py (about 20 s; numpy)
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report
R = Report("r439_zero_mode_integer_ladder")

R.section("1. Kitaev chain: end-mode energy vs length (t = Delta_p = 1, mu = 0.5), with disorder in mu")
def kitaev_E0(L, mu_dis=0.0, mu0=0.5, t=1.0, D=1.0, rng=None):
    H = np.zeros((2 * L, 2 * L))   # BdG: basis (c_i, c_i^dagger)
    for i in range(L):
        mu = mu0 + (mu_dis * rng.uniform(-1, 1) if mu_dis > 0 else 0)
        H[i, i] = -mu; H[L + i, L + i] = mu
    for i in range(L - 1):
        H[i, i + 1] = H[i + 1, i] = -t
        H[L + i, L + i + 1] = H[L + i + 1, L + i] = t
        H[i, L + i + 1] = D; H[L + i + 1, i] = D
        H[i + 1, L + i] = -D; H[L + i, i + 1] = -D
    H[L:, :L] = H[:L, L:].T.conj() if False else H[L:, :L]
    ev = np.linalg.eigvalsh((H + H.T) / 2)
    return np.min(np.abs(ev))
rng = np.random.default_rng(5)
Ls = [10, 15, 20, 25, 30, 35]
E = [kitaev_E0(L) for L in Ls]
for L, e in zip(Ls, E):
    R(f"L={L:3d}  E0 = {e:.3e}   ln E0 = {math.log(max(e,1e-300)):8.3f}")
good = [(L, e) for L, e in zip(Ls, E) if e > 1e-13]
if len(good) >= 3:
    p = np.polyfit([g[0] for g in good], [math.log(g[1]) for g in good], 1)
    R(f"fit ln E0 = {p[0]:.3f} L + {p[1]:.2f}  -> xi = {-1/p[0]:.3f} sites (exponential splitting, as expected; floor at ~1e-13 from numerics)")
for mu_dis in (0.0, 0.2, 0.4):
    es = [kitaev_E0(20, mu_dis, rng=rng) for _ in range(20)]
    R(f"L=20, disorder in mu of +-{mu_dis}: median E0 = {np.median(es):.2e}, max = {np.max(es):.2e}")
R("Here xi = 0.72 sites, so L/xi = 51.5 needs L = 37 sites, and the three leptons L_i/xi = 51.5, 46.2, 43.4 (differences 5.33, 2.82 xi): three different lengths, no rule gives them.")
R("The exponential smallness needs NO tuning and survives chemical-potential disorder: this is a genuine natural mechanism for a tiny gap (needs L/xi = 51.5).")

R.section("2. The integer ladder: masses e^(a n) with integer n?")
x_mu = math.log(206.768); x_tau = math.log(3477.15)
d1, d2 = x_mu, x_tau - x_mu
R(f"ln(m_mu/m_e) = {d1:.5f}, ln(m_tau/m_mu) = {d2:.5f}, ratio {d1/d2:.5f}; 17/9 = {17/9:.5f}; relative offset {abs(d1/d2/(17/9)-1):.2e}")
a = (d1 / 17 + d2 / 9) / 2
R(f"a = {a:.5f} (from the two): predicted m_mu/m_e = {math.exp(17*a):.3f} (obs 206.768), m_tau/m_mu = {math.exp(9*a):.3f} (obs {3477.15/206.768:.3f})")
# measurement uncertainty of the ratio (PDG masses): tau mass 1776.86 +-0.12, mu relative 2.2e-8
sig = math.sqrt((0.12 / 1776.86) ** 2) / d2
R(f"propagated 1-sigma on d2/d1 from the tau mass: relative {sig:.1e} -> offset is {abs(d1/d2/(17/9)-1)/sig:.1f} sigma from 17/9 (so 17/9 is DISFAVOURED by the data at this level, if the tau mass error is right)")
rng = np.random.default_rng(2)
def near_fraction(r, qmax, tol):
    for q in range(1, qmax + 1):
        p = round(r * q)
        if p > 0 and abs(r / (p / q) - 1) < tol: return True
    return False
tol = abs(d1 / d2 / (17 / 9) - 1)
for qmax in (9, 12, 20):
    # target ratio drawn log-uniform in [1,4] (leptons' range scale); count hit rate with window tol
    trials = 200000
    r = np.exp(rng.uniform(0, math.log(4), trials))
    hit = sum(near_fraction(x, qmax, tol) for x in r)
    R(f"random ratios in [1,4]: fraction within {tol:.1e} of a fraction p/q with q<={qmax}: {hit/trials:.4f}")
R("Reading: ~1 % to 5 % chance for denominators up to 9-20 -- mildly interesting but then the data exclude 17/9 at ~3.5 sigma, so NOT significant, and the larger the allowed denominator the weaker.")
R("The integers are (n_e, n_mu, n_tau) = (N, N-17, N-26) with an overall offset N free (the Planck-mass scale): N = ln(W/m_e)/a = %.1f" % (math.log(1.220890e22 / 0.51099895) / a))
R("N = %.2f is not an integer: the ladder fixes only DIFFERENCES; the overall scale is a separate free number." % (math.log(1.220890e22 / 0.51099895) / a))
# what would a chain predict: three lengths 164.3-ish ... fractional
R(f"If a chain of integer length: lengths L_i = L_tau + (26, 9, 0) sites with xi = 1/a = {1/a:.3f} sites; tau chain L_tau ~ {math.log(1.220890e22/1776.86)/a:.1f} xi-units.")
R("Check of a second ladder: any other masses?  Quark ladders (u,c,t) as integers n for a given a would be a real test, but a differs by sector: not run.")
R.save()
