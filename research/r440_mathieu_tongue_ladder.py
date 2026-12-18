"""
r440 / E436 -- Tongue ladder from a REAL wave equation: parametric resonance (Mathieu / Hill) tongues.

A mode of the medium driven by the medium's ticks obeys y'' + (a - 2 q cos 2x) y = 0.  Instability tongues sit at
a = n^2; tongue n has width W_n(q) = a_n(q) - b_n(q) ~ q^n / (2^(2n-2) ((n-1)!)^2) * 2 for small q.
Unlike the circle map (E431) the steps between neighbouring tongues GROW with n (factorials), which is the right
direction for the leptons (small step between the heavy pair, big step between the light pair, needed ratio 0.53).
Tests: (1) exact widths from scipy.special mathieu_a / mathieu_b; (2) for each triple of tongues (n1,n2,n3) and each q,
require step ratio = ln(d2)/ln(d1) = 0.5294; mass ~ width^s fixes s from the muon ratio; then tau ratio is predicted,
and Koide Q is a second check; (3) null: how often random monotone width ladders pass the same.
Run: python3 research/r440_mathieu_tongue_ladder.py (about 1 min; numpy, scipy)
"""
import math, os, sys, itertools
import numpy as np
from scipy.special import mathieu_a, mathieu_b
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report
R = Report("r440_mathieu_tongue_ladder")

def width(n, q):
    return mathieu_a(n, q) - mathieu_b(n, q)

def koide_Q(m):
    m = np.asarray(m, float); return m.sum() / np.sqrt(m).sum() ** 2

R.section("1. Tongue widths (exact) and the ladder steps")
for q in (0.2, 0.5, 1.0, 2.0):
    ws = [width(n, q) for n in range(1, 8)]
    st = [math.log(ws[i] / ws[i + 1]) for i in range(6)]
    R(f"q={q}: widths n=1..7: " + " ".join(f"{w:.2e}" for w in ws))
    R("      ln steps n->n+1:   " + " ".join(f"{s:.2f}" for s in st) + "   (they GROW with n)")

R.section("2. Triples: step ratio matched by choosing q; s from the muon; tau ratio and Koide predicted")
d1, d2 = math.log(206.768), math.log(3477.15 / 206.768)
R(f"needed: ln(mu/e) = {d1:.4f}, ln(tau/mu) = {d2:.4f}: heavy-pair step / light-pair step = {d2/d1:.4f}")
qs = np.exp(np.linspace(math.log(0.02), math.log(6.0), 600))
res = []
for n_tau, n_mu, n_e in itertools.combinations(range(1, 9), 3):
    # heaviest = widest tongue = lowest n.  n_tau < n_mu < n_e
    for q in qs:
        w3, w2, w1 = width(n_tau, q), width(n_mu, q), width(n_e, q)
        if min(w3, w2, w1) <= 1e-10: continue   # a_n - b_n below ~1e-10 is lost to cancellation (a_n ~ n^2)
        L21 = math.log(w2 / w1); L32 = math.log(w3 / w2)   # ln w_mu - ln w_e, ln w_tau - ln w_mu
        if L21 <= 0 or L32 <= 0: continue
        ratio = L32 / L21
        res.append((n_tau, n_mu, n_e, q, ratio, L21))
res = np.array(res)
R(f"{len(res)} (triple, q) samples; step ratio range {res[:,4].min():.3f} .. {res[:,4].max():.3f}")
target = d2 / d1
hits = []
for trip in sorted(set(map(tuple, res[:, :3].astype(int)))):
    m = (res[:, 0] == trip[0]) & (res[:, 1] == trip[1]) & (res[:, 2] == trip[2])
    sub = res[m]
    if len(sub) < 2: continue
    r = sub[:, 4]
    for i in range(len(sub) - 1):
        if (r[i] - target) * (r[i + 1] - target) <= 0:
            # linear interpolation in log q
            f = (target - r[i]) / (r[i + 1] - r[i])
            q = math.exp(math.log(sub[i, 3]) * (1 - f) + math.log(sub[i + 1, 3]) * f)
            w = [width(trip[0], q), width(trip[1], q), width(trip[2], q)]
            if min(w) <= 1e-10 or w[1] <= w[2]: continue
            s = d1 / math.log(w[1] / w[2])
            mt = np.array([w[0] ** s, w[1] ** s, w[2] ** s])
            mt = mt / mt[2]
            hits.append((trip, q, s, koide_Q(mt)))
            break
R(f"triples (n_tau<n_mu<n_e) where some q gives the right step ratio: {len(hits)}")
R("NOTE: q fixes the step ratio and s fixes the muon ratio, so the tau ratio AND Koide's Q are then equal to the data's by construction")
R("(Q = 0.66666 for every hit, offset ~1e-5 = the data's own). Koide is therefore NOT a check here; the only checks are whether q and s come out natural.")
for h in sorted(hits, key=lambda h: h[2]):
    R(f"   n=({h[0][0]},{h[0][1]},{h[0][2]})  q={h[1]:.3f}  s={h[2]:.3f}")
ss = np.array([h[2] for h in hits])
nat = [(h[0], h[1], h[2]) for h in hits if min(abs(h[2] - 0.5), abs(h[2] - 1), abs(h[2] - 2)) < 0.03]
R(f"hits with s within 0.03 of 1/2, 1 or 2: {len(nat)} -> " + "; ".join(f"n={tuple(int(v) for v in x[0])} q={x[1]:.2f} s={x[2]:.3f}" for x in nat))
rng = np.random.default_rng(4)
trials = 100000; ok = 0
lo, hi = math.log(ss.min()), math.log(ss.max())
for _ in range(trials):
    d = np.exp(rng.uniform(lo, hi, len(ss)))
    if (np.minimum(np.minimum(abs(d - 0.5), abs(d - 1)), abs(d - 2)) < 0.03).any(): ok += 1
R(f"null: {len(ss)} random exponents spread over the same range have at least one within 0.03 of 1/2, 1, 2 in {ok/trials:.2f} of trials")
R("Reading: a tongue ladder from a real wave equation has the RIGHT curvature (steps grow with n) and fits the two ratios with 2 knobs (q, s) for 8 triples,")
R("but with 2 knobs for 2 numbers it predicts nothing; a 'natural' s appears about as often as chance. Needs a rule for q, s and the triple (n_tau, n_mu, n_e).")
R.save()
