"""
r478 / E472 -- Can the medium's memory give a black-hole Page curve (information comes back out)?

Three computed pieces.
  A. Page curve for a unitary evaporator (exact Page formula) and the Page time for 4D photon-like Hawking emission
     (S_rad / |dS_BH| = c, c = 4/3 black body, 1.48 Page's grey-body value):  t_Page / t_evap = 1 - (c/(1+c))^(3/2).
     Control for 'what any unitary medium must reproduce'.
  B. Memory capacity: what does 'the medium remembers' give you?  If the medium stores the Hawking partners, the radiation
     returns information only if (i) the memory's capacity is no larger than S_BH (else the Page peak is higher than S_BH/2
     and the curve turns over later) and (ii) it is released before the hole is gone.  Capacity of (a) a volume medium with one
     bit per grain, (b) a causal set: an attempt to measure the area law of links across a null plane on flat sprinklings
     (it FAILS: Lorentzian links are non-local, exponents > 1).
  C. The only 'memory' the repository's medium has been shown to keep is gravitational-wave memory (E120): a permanent
     displacement of order h ~ 1e-22. Its information capacity vs S_BH.
Run: python3 r478_black_hole_information_memory.py  (about 1 min; numpy, scipy)
"""
import math
import os

import numpy as np
from scipy.special import digamma

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results", "r478_black_hole_information_memory.txt")
LINES = []


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LINES.append(s)


def page_entropy(m, n):
    """Page (1993) average entanglement entropy of an m-dim subsystem of a random pure state on m*n (m <= n), nats."""
    if m > n:
        m, n = n, m
    return digamma(m * n + 1) - digamma(n + 1) - (m - 1) / (2.0 * n)


def sprinkle(N, d, rng):
    pts = []
    need = N
    while need > 0:
        mm = max(need * 8, 1000)
        t = rng.uniform(-0.5, 0.5, mm)
        x = rng.uniform(-0.5, 0.5, (mm, d - 1))
        ok = np.linalg.norm(x, axis=1) <= 0.5 - np.abs(t)
        pts.append(np.column_stack([t[ok], x[ok]]))
        need -= int(ok.sum())
    pts = np.vstack(pts)[:N]
    return pts[np.argsort(pts[:, 0])]


def links_crossing_null_plane(pts):
    dt = pts[None, :, 0] - pts[:, None, 0]
    dx2 = ((pts[None, :, 1:] - pts[:, None, 1:]) ** 2).sum(-1)
    R = (dt > 0) & (dt * dt > dx2)
    Rf = R.astype(np.float32)
    C = Rf @ Rf
    L = R & (C == 0)
    t, x = pts[:, 0], pts[:, 1]
    u = t - x                                 # null coordinate t - x1
    below = u < 0
    above = u > 0
    cross_all = L & below[:, None] & above[None, :]
    # restricted (Dou-Sorkin-like): a in the exterior wedge (x > |t|), b in the future wedge behind the horizon (t > |x|)
    ext = x > np.abs(t)
    fut = t > np.abs(x)
    cross_mol = L & ext[:, None] & fut[None, :]
    return int(cross_mol.sum()), int(cross_all.sum())


def main():
    P("=" * 78)
    P("A. Page curve of a unitary evaporator")
    P("=" * 78)
    n_qubits = 40
    peak = max(page_entropy(2 ** k if k < 30 else 1, 1) for k in range(1))  # placeholder
    # exact Page entropy for radiation of k qubits out of n total (use large-dimension asymptotics for k > 25)
    def S_page_bits(k, n):
        m, nn = k, n - k
        if m > nn:
            m, nn = nn, m
        if m <= 24:
            return page_entropy(2.0 ** m, 2.0 ** nn) / math.log(2)
        return m - 2.0 ** (m - nn - 1) / math.log(2)
    P("   total qubits n = 40; radiated k:  S_rad (bits, Page)  vs  Hawking (thermal, no return) = k")
    for k in (5, 10, 15, 19, 20, 21, 25, 30, 35, 40):
        P(f"   k = {k:2d}: Page {S_page_bits(k, n_qubits):6.2f} bits,  no-return {float(k):5.1f}")
    for c, name in ((4.0 / 3.0, "black body"), (1.48, "Page 1976 photon grey-body")):
        x = 1.0 - (c / (1.0 + c)) ** 1.5
        P(f"   Page time / evaporation time for S_rad = {c:.2f} |dS_BH| ({name}): {x:.3f}")
    P("   (the turn-over comes when HALF the Bekenstein-Hawking entropy is gone, i.e. 0.7 of the mass left: M_Page/M0 = %.3f)" % ((1 - 0.54) ** (1 / 3)))
    P("")
    P("=" * 78)
    P("B. How much can the medium remember?  capacity vs the black hole's entropy (solar-mass hole)")
    P("=" * 78)
    G = 6.674e-11; c_ = 2.998e8; hbar = 1.0546e-34; Msun = 1.989e30; lP = 1.616e-35
    Rs = 2 * G * Msun / c_ ** 2
    S_BH = math.pi * (Rs / lP) ** 2          # A/(4 lP^2) = pi Rs^2 / lP^2 nats
    vol = 4.0 / 3.0 * math.pi * Rs ** 3 / lP ** 3
    P(f"   Schwarzschild radius {Rs:.3e} m;  S_BH = {S_BH:.2e} nats ({S_BH/math.log(2):.2e} bits)")
    P(f"   volume medium, one bit per Planck volume inside the hole: {vol:.2e} bits = {vol/(S_BH/math.log(2)):.1e} x S_BH")
    P("   A hidden volume-law memory that big would raise the Page peak to its own size: the radiation entropy would keep")
    P("   RISING to ~S_rad,total = 1.5 S_BH and not turn over by the end of the evaporation: no Page curve (information in")
    P("   the memory, not in the radiation) unless the extra memory is NOT scrambled with the horizon.")
    P("   Measured area-law check for a causal set: links that cross a null plane, flat sprinklings (diamond), mean of reps:")
    rng = np.random.default_rng(481)
    res = {}
    for d in (2, 3, 4):
        xs, ys = [], []
        for N in (200, 400, 800, 1600):
            reps = 6 if N < 1600 else 3
            v2 = [links_crossing_null_plane(sprinkle(N, d, rng)) for _ in range(reps)]
            v = [q[0] for q in v2]; va = [q[1] for q in v2]
            xs.append(math.log(N)); ys.append(math.log(max(np.mean(v), 1e-9)))
            P(f"      d={d} N={N:5d}: exterior->future-wedge links {np.mean(v):9.1f}   (all links crossing the plane {np.mean(va):9.1f})")
        sl = np.polyfit(xs, ys, 1)[0]
        res[d] = sl
        P(f"      d={d}: exterior->behind links ~ N^{sl:.3f}   (Dou-Sorkin area law would give (d-2)/d = {(d-2)/d:.3f})")
    P("   RESULT: the naive link counts grow FASTER than N (exponents above 1): Lorentzian links are not local (a link can be")
    P("   arbitrarily long along a null direction), so a plain 'links across the horizon' count is not an area law.  The")
    P("   Dou-Sorkin 'horizon molecule' count needs an extra restriction that I did NOT reproduce.  So an area-law capacity")
    P("   for B is a literature claim here, NOT confirmed by this check [not delivered].  A medium with one degree of freedom")
    P("   per grain has volume capacity unless a holographic limit is added; neither A nor B has one proved.")
    P("")
    P("=" * 78)
    P("C. What memory has the medium actually been shown to keep?")
    P("=" * 78)
    P("   E120: a gravitational-wave burst leaves a permanent strain step dh ~ 5e-23 (GW150914) -- classical, a few numbers per")
    P("   event.  Information capacity of that record: bits ~ ln(range/resolution) per mode ~ tens, against S_BH ~ 1e77 bits.")
    P(f"   one 30-solar-mass merger: S_BH ~ {(30**2)*S_BH/math.log(2):.1e} bits; GW memory 'signal' carries <~ 100 bits.")
    P("   So the memory the medium is KNOWN to have is 1e75 times too small to be the Page curve's carrier; it records that a")
    P("   thing happened, not what fell in.  A Page curve needs the medium to be a unitary quantum system (as any quantum")
    P("   gravity), not extra 'memory' on top of GR.")
    P("")
    open(OUT, "w").write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
