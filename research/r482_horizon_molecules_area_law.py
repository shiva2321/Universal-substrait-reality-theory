"""
r482 / E476 -- Retry: does a causal set have an AREA-law count of 'horizon' degrees of freedom?  (E472 first try failed.)

Flat sprinklings in a causal diamond, dimension d = 2, 3, 4, N = 200 ... 3200.  Null plane u = t - x1 = 0 splits the points into
E (u < 0, 'outside/past') and F (u > 0, 'future side').  Counts, fitted as N^alpha:
  M1  elements of E that are maximal in E (no later element of E)           -- the causal-set 'boundary' of E
  M2  links (a,b) with a in E maximal-in-E and b in F                        -- horizon molecules, boundary version
  M3  links (a,b) with a in E, b in F, and b minimal in F (no earlier element of F)  -- other side boundary version
  M4  naive: all links across the plane (E472, exponent > 1)
Area law of Dou and Sorkin: the molecule count scales as the horizon area times density^((d-2)/d), i.e. N^((d-2)/d) at fixed volume
(boundary elements of a smooth hypersurface alone scale as N^((d-1)/d)).  For a null plane in a finite diamond the area is fixed.
Run: python3 r482_horizon_molecules_area_law.py   (about 2 minutes)
"""
import math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
L = []
def P(s):
    print(s, flush=True); L.append(s)

def sprinkle(N, d, rng):
    pts = []; need = N
    while need > 0:
        mm = max(need * 8, 1000)
        t = rng.uniform(-0.5, 0.5, mm); x = rng.uniform(-0.5, 0.5, (mm, d - 1))
        ok = np.linalg.norm(x, axis=1) <= 0.5 - np.abs(t)
        pts.append(np.column_stack([t[ok], x[ok]])); need -= int(ok.sum())
    pts = np.vstack(pts)[:N]
    return pts[np.argsort(pts[:, 0])]

def counts(pts):
    t, x = pts[:, 0], pts[:, 1]
    dt = t[None, :] - t[:, None]
    dx2 = ((pts[None, :, 1:] - pts[:, None, 1:]) ** 2).sum(-1)
    R = (dt > 0) & (dt * dt > dx2)
    Rf = R.astype(np.float32)
    link = R & ((Rf @ Rf) == 0)
    u = t - x
    E = u < 0; F = u > 0
    RE = R & E[:, None] & E[None, :]
    maxE = E & ~RE.any(axis=1)                    # no later element of E
    RF = R & F[:, None] & F[None, :]
    minF = F & ~RF.any(axis=0)                    # no earlier element of F
    M1 = int(maxE.sum())
    M2 = int((link & maxE[:, None] & F[None, :]).sum())
    M3 = int((link & E[:, None] & minF[None, :]).sum())
    M4 = int((link & E[:, None] & F[None, :]).sum())
    M5 = int((link & maxE[:, None] & minF[None, :]).sum())
    return M1, M2, M3, M4, M5

rng = np.random.default_rng(482)
names = ["M1 max-in-E", "M2 link max-E -> F", "M3 link E -> min-F", "M4 all crossing links", "M5 link max-E -> min-F"]
P("Fitted exponent alpha in count ~ N^alpha (N = 200, 400, 800, 1600, 3200), flat diamond sprinklings, null plane u = t - x1 = 0")
P("area law (d-2)/d: d=2 -> 0, d=3 -> 0.333, d=4 -> 0.5;  hypersurface elements (d-1)/d: 0.5, 0.667, 0.75")
for d in (2, 3, 4):
    Ns = (200, 400, 800, 1600, 3200)
    data = np.zeros((len(Ns), 5))
    for i, N in enumerate(Ns):
        reps = 8 if N <= 800 else (4 if N == 1600 else 2)
        data[i] = np.mean([counts(sprinkle(N, d, rng)) for _ in range(reps)], axis=0)
    P(f"d = {d}:   counts at N = {Ns}")
    for k in range(5):
        a = np.polyfit(np.log(Ns), np.log(np.maximum(data[:, k], 1e-9)), 1)[0]
        P(f"    {names[k]:>24}: {', '.join(f'{v:9.1f}' for v in data[:, k])}   alpha = {a:.3f}")
open(os.path.join(HERE, "results", "r482_horizon_molecules_area_law.txt"), "w").write("\n".join(L) + "\n")
