"""
r437 / E432 -- Three generations as the medium's three sound polarisations (1 longitudinal + 2 transverse).

Tests:
 1. Isotropic solid: only TWO distinct speeds (T twice).  What Poisson ratio / K/G does a ratio 207 or 3477 need?
 2. Cubic crystal (C11, C12, C44), generic direction: THREE distinct speeds.  Monte Carlo over stable crystals and
    directions: fraction that reproduce speed^s ratios (s = 1, 2) 207 and 3477 (5 %), and the Koide Q of the three.
 3. The structural points (not computed): acoustic phonons are Goldstone modes (mass 0); three speeds = three light
    cones; polarisations carry spin 1/0, not 1/2.
Run: python3 research/r437_three_sound_modes.py  (about 30 s; numpy)
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report
R = Report("r437_three_sound_modes")

R.section("1. Isotropic solid: c_L^2/c_T^2 = (K + 4G/3)/G = 2(1-nu)/(1-2nu); only two distinct speeds")
for ratio in (2.0, 207.0, 3477.0):
    for s in (1, 2):
        r2 = ratio ** (2.0 / s)        # (c_L/c_T)^2 when mass ~ c^s and mass ratio = ratio
        KG = (r2 - 4.0 / 3.0)
        # nu from K/G: nu = (3K - 2G)/(2(3K+G))
        K_over_G = KG
        nu = (3 * K_over_G - 2) / (2 * (3 * K_over_G + 1))
        R(f"mass ratio {ratio:7.0f} with mass ~ c^{s}: (c_L/c_T)^2 = {r2:.4g}, K/G = {K_over_G:.4g}, Poisson ratio nu = {nu:.8f}")
R("So an isotropic medium gives ONE ratio (L:T), never three masses; 207 needs K/G~4e4 for s=1 (near incompressible), and the third lepton has no mode left.")

R.section("2. Cubic crystal, generic direction: three distinct speeds")
rng = np.random.default_rng(7)
def christoffel(C11, C12, C44, n):
    x, y, z = n
    G = np.zeros((3, 3))
    G[0, 0] = C11 * x * x + C44 * (y * y + z * z)
    G[1, 1] = C11 * y * y + C44 * (x * x + z * z)
    G[2, 2] = C11 * z * z + C44 * (x * x + y * y)
    G[0, 1] = G[1, 0] = (C12 + C44) * x * y
    G[0, 2] = G[2, 0] = (C12 + C44) * x * z
    G[1, 2] = G[2, 1] = (C12 + C44) * y * z
    return G
def koide_Q(m):
    m = np.asarray(m, float); return m.sum() / (np.sqrt(m).sum()) ** 2
N = 200000
tot = {1: 0, 2: 0}; hit = {1: 0, 2: 0}; hitQ = {1: 0, 2: 0}; maxratio = []
need_tune = []
for _ in range(N):
    # stable cubic: C11 > |C12|, C11 + 2 C12 > 0, C44 > 0. Draw log-uniform scales within stability.
    C11 = 1.0
    C12 = rng.uniform(-0.5, 1.0) * C11 * rng.choice([1.0, 0.999, 0.99])
    C44 = math.exp(rng.uniform(math.log(1e-4), math.log(3.0)))
    if not (C11 > abs(C12) and C11 + 2 * C12 > 0): continue
    v = rng.normal(size=3); n = v / np.linalg.norm(v)
    ev = np.sort(np.linalg.eigvalsh(christoffel(C11, C12, C44, n)))
    if ev[0] <= 0: continue
    c = np.sqrt(ev)
    maxratio.append(c[2] / c[0])
    for s in (1, 2):
        m = c ** s; tot[s] += 1
        r21, r31 = m[1] / m[0], m[2] / m[0]
        if abs(math.log(r21 / 206.768)) < 0.05 and abs(math.log(r31 / 3477.15)) < 0.05:
            hit[s] += 1
            if abs(koide_Q(m) / (2 / 3) - 1) < 1e-3: hitQ[s] += 1
maxratio = np.array(maxratio)
R(f"{len(maxratio)} stable random cubic crystals/directions; largest speed ratio found {maxratio.max():.0f}; "
  f"fraction with c_max/c_min > 3477: {np.mean(maxratio>3477):.2e}, > 59 (s=2 needs (c ratio)^2=3477): {np.mean(maxratio>59):.2e}")
for s in (1, 2):
    R(f"mass ~ c^{s}: reproduce BOTH 207 and 3477 within 5 %: {hit[s]}/{tot[s]} = {hit[s]/max(tot[s],1):.2e}; also Koide within 1e-3: {hitQ[s]}")
R("Two near-instability tunings (C44 -> 0 and C11 - C12 or C11+2C12 -> 0) are needed for 207 and 3477 at once; each costs the ratio itself, i.e.")
R(f"about log2(207)+log2(3477) = {math.log2(206.768)+math.log2(3477.15):.1f} bits of tuning, plus a direction that is generic.")
R("With C11, C12/C11, C44/C11 and two direction angles (5 free numbers) and only 3 targets (207, 3477, Koide) the fit is trivially possible: no prediction.")

R.section("3. Structural checks (no computation needed)")
R("Acoustic phonons are Goldstone modes of broken translation: omega = c k, rest energy 0.  A solid's three sound branches are massless.")
R("A mass needs a gap (optical branch, or a Higgs-like pinning), and the gaps are set by something other than the elastic constants.")
R("Three distinct speeds = three light cones.  GW170817: |c_gw - c_light|/c < ~1e-15; E=mc^2 needs one cone (E80); chemistry gives 3 % at the loosest.")
R("Polarisations of sound are spin 0 (L) and spin 1-like (T), not spin 1/2; elastic or solid space is already on the ruled-out list (section 7 of THEORY_CURRENT).")
R.save()
