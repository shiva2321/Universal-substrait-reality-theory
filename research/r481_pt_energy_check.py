"""
r481 / E475 part 2 -- Is a flat 4D sprinkling even the LOWEST-ENERGY state of the action S4 + mu*N0?  And is the PT run equilibrated?
(1) energy per element of 4D sprinklings (measured) against the lowest energy found by parallel tempering at the same N, mu.
(2) the same PT run with 5x more sweeps.
Run: python3 r481_pt_energy_check.py   (about 5 minutes)
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r480_parallel_tempering_posets as m

HERE = os.path.dirname(os.path.abspath(__file__))
L = []
def P(s):
    print(s, flush=True); L.append(s)

def sprinkle_E(N, mu, d, rng, reps=3):
    es, s4s, n0s = [], [], []
    for _ in range(reps):
        pts = []
        need = N
        while need > 0:
            mm = max(need * 8, 1000)
            t = rng.uniform(-0.5, 0.5, mm); x = rng.uniform(-0.5, 0.5, (mm, d - 1))
            ok = np.linalg.norm(x, axis=1) <= 0.5 - np.abs(t)
            pts.append(np.column_stack([t[ok], x[ok]])); need -= int(ok.sum())
        pts = np.vstack(pts)[:N]; pts = pts[np.argsort(pts[:, 0])]
        dt = pts[None, :, 0] - pts[:, None, 0]
        dx2 = ((pts[None, :, 1:] - pts[:, None, 1:]) ** 2).sum(-1)
        R = (dt > 0) & (dt * dt > dx2)
        Cm = (R.astype(np.float32) @ R.astype(np.float32))
        H = [int(((Cm == k) & R).sum()) for k in range(4)]
        S4 = m.K4 * (N - H[0] + 9 * H[1] - 16 * H[2] + 8 * H[3])
        es.append((S4 + mu * H[0]) / N); s4s.append(S4 / N); n0s.append(H[0] / N)
    return np.mean(es), np.mean(s4s), np.mean(n0s)

rng = np.random.default_rng(5)
P("Energy per element E/N = S4/N + mu*N0/N.  4D sprinkling (measured) vs the lowest-T parallel-tempering state (T = 1.0).")
P("   N   mu | sprinkling E/N  (S4/N, N0/N) | PT T=1 E/N (r, height, N0/N)")
for N, mu, ns in ((48, 4.0, 4000), (96, 4.0, 3000), (160, 4.0, 1500), (256, 4.0, 700), (96, 1.0, 3000), (256, 1.0, 700)):
    es, s4, n0 = sprinkle_E(N, mu, 4, rng)
    args, acc, sw, dt = m.job((N, mu, ns))
    e_pt = acc[0, 3] + mu * acc[0, 2]
    # coldest-state energy; also best over all T
    best = min(acc[k, 3] + mu * acc[k, 2] for k in range(len(m.TS)))
    P(f"  {N:3d} {mu:4.1f} |  {es:8.2f}   ({s4:+.2f}, {n0:.2f})   |  {e_pt:8.2f}  (r {acc[0,0]:.3f}, h {acc[0,1]:.1f}, N0/N {acc[0,2]:.2f});  lowest over ladder {best:.2f}")
P("")
P("Equilibration check, N = 96, mu = 4: 3000 sweeps vs 20000 sweeps (r at T = 1.0, 2.1, 4.6; height)")
for ns in (3000, 20000):
    args, acc, sw, dt = m.job((96, 4.0, ns))
    ks = [0, 5, 9]
    P(f"  sweeps {ns:6d}: " + "   ".join(f"T={m.TS[k]:.1f}: r {acc[k,0]:.3f} h {acc[k,1]:.1f}" for k in ks) + f"   ({dt:.0f} s)")
open(os.path.join(HERE, "results", "r481_pt_energy_check.txt"), "w").write("\n".join(L) + "\n")
