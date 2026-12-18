"""
r436 / E431 -- Mass as a PHASE LAG between a standing wave and the medium's ticks; families as mode-locking ratios.

Model: sine circle map theta_{n+1} = theta_n + Omega - (K/2 pi) sin(2 pi theta_n)  (K = coupling of wave to ticks,
Omega = frequency ratio wave/tick).  Rotation number p/q locks on an interval ("Arnold tongue") of width w_{p/q}(K).
Tests:
 1. tongue widths vs K and q (numerical): do they shrink geometrically with q (w ~ K^q)?
 2. If mass_i ~ w_i^s, can ANY three tongues give m_mu/m_e = 206.768, m_tau/m_e = 3477.15?
    Free parameters: K and the exponent s; the third condition (Koide Q) is then the only check.
 3. Null: the same test on random log-width triples.
Run: python3 research/r436_phase_lag_mode_locking.py  (about 1-2 min; numpy)
"""
import math, os, sys, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report
R = Report("r436_phase_lag_mode_locking")


TH = np.linspace(0, 1, 801)


def gap_extrema(Om, K, p, q):
    th = TH.copy()
    for _ in range(q):
        th = th + Om - K / (2 * math.pi) * np.sin(2 * math.pi * th)
    d = th - TH - p
    return d.min(), d.max()


def tongue_width(p, q, K):
    """Width of {Omega : F^q(theta) - theta - p has a zero}.  The tongue is not centred on p/q, so scan first."""
    c = p / q
    scan = np.linspace(c - 0.45 / q, c + 0.45 / q, 6001)
    ok = np.array([(lambda e: e[0] <= 0 <= e[1])(gap_extrema(Om, K, p, q)) for Om in scan])
    if not ok.any():
        return 0.0
    i0 = int(np.argmax(ok)); i1 = len(ok) - 1 - int(np.argmax(ok[::-1]))
    step = scan[1] - scan[0]
    def edge(a, b, inside_is_b):
        for _ in range(40):
            m = 0.5 * (a + b)
            e = gap_extrema(m, K, p, q)
            if (e[0] <= 0 <= e[1]) == inside_is_b: b = m
            else: a = m
        return b if inside_is_b else a
    left = edge(scan[max(i0 - 1, 0)], scan[i0], True)
    right = edge(scan[i1], scan[min(i1 + 1, len(scan) - 1)], False)
    return right - left + 0.0 * step


R.section("1. Tongue widths of the sine circle map (rotation number 1/q), edges from the q-fold map")
tg = [(1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8)]
Kg = np.array([0.1, 0.2, 0.3, 0.5, 0.8, 1.0])
tab = {t: np.array([tongue_width(t[0], t[1], K) for K in Kg]) for t in tg}
R("K    " + "  ".join(f"{p}/{q}".rjust(10) for p, q in tg))
for j, K in enumerate(Kg):
    R(f"{K:3.1f}  " + "  ".join(f"{tab[t][j]:10.3e}" for t in tg))
R("successive width ratios w(1/q)/w(1/(q+1)) at K=0.5:  " +
  ", ".join("%.1f" % (tab[tg[i]][3] / tab[tg[i + 1]][3]) for i in range(len(tg) - 1)))
R("-> a geometric ladder: each step in q divides the width by a roughly constant factor of order 1/K.")


def koide_Q(m):
    m = np.asarray(m, float)
    return m.sum() / (np.sqrt(m).sum()) ** 2


target = np.array([1.0, 206.768, 3477.15])
R.section("2. Can three tongues be 1 : 207 : 3477?  mass = width^s, K and s free, Koide as the only check")
R(f"Real leptons: Q = {koide_Q(target):.6f} (2/3 = 0.666667)")


def w(t, K):
    y = np.log(np.maximum(tab[t], 1e-30))
    return math.exp(np.interp(math.log(K), np.log(Kg), y))


fits = []
total = 0
for combo in itertools.permutations(tg, 3):
    for K in np.exp(np.linspace(math.log(0.3), math.log(0.8), 40)):
        ws = np.array([w(t, K) for t in combo])
        if (ws < 1e-7).any():
            continue
        l = np.log(ws / ws[0])
        if abs(l[1]) < 1e-6:
            continue
        total += 1
        s = math.log(206.768) / l[1]
        r3 = math.exp(max(min(s * l[2], 600), -600))
        if r3 > 0 and abs(math.log(r3 / 3477.15)) < 0.05:
            fits.append((combo, K, s, r3, koide_Q(np.exp(s * l))))
R(f"{total} (ordered triple, K) trials; {len(fits)} reproduce the muon ratio (by choosing s) AND the tau ratio within 5 %.")
inQ = [f for f in fits if abs(f[4] / (2 / 3) - 1) < 1e-3]
R(f"   of these, Koide Q within 1e-3 of 2/3: {len(inQ)}   (1e-3 window; the real value is within 1.5e-5)")
for f in fits[:4]:
    R("   example", f[0], "K=%.2f s=%.2f tau-ratio=%.0f Q=%.4f" % (f[1], f[2], f[3], f[4]))
Qs = np.array([f[4] for f in fits]) if fits else np.array([])
if len(Qs):
    R(f"   Q range among fits: {Qs.min():.3f} .. {Qs.max():.3f}")
R("(s is free, so each triple fits two numbers with two parameters: the picture predicts nothing from the muon and tau ratios; only Koide tests it.)")

R.section("3. Null: random log-width triples, same two-step test")
rng = np.random.default_rng(3)
trials = 200000
cnt = cntQ = 0
for _ in range(trials):
    lw = np.sort(rng.normal(0, 2.0, 3))
    s = math.log(206.768) / (lw[1] - lw[0])
    r3 = math.exp(min(s * (lw[2] - lw[0]), 600))
    if abs(math.log(r3 / 3477.15)) < 0.05:
        cnt += 1
        if abs(koide_Q(np.exp(s * (lw - lw[0]))) / (2 / 3) - 1) < 1e-3:
            cntQ += 1
R(f"random log-width triples: tau within 5 % after the muon fit: {cnt}/{trials}; also Koide within 1e-3: {cntQ}")
R("")
step = [math.log(tab[tg[i]][3] / tab[tg[i + 1]][3]) for i in range(len(tg) - 1)]
R("ln-width steps per unit q at K=0.5: " + ", ".join("%.2f" % x for x in step) + "  (roughly equal, slowly SHRINKING with q)")
R("Order tongues by width (heaviest = widest). The ladder step between the two HEAVIER tongues (1/2->1/3) is 1.53, between the two LIGHTER (1/3->1/4) 1.24: heavy-pair step / light-pair step = 1.2.")
R("The leptons need ln(tau/mu)=2.82 (heavy pair) and ln(mu/e)=5.33 (light pair): heavy/light = 0.53. The ladder has the OPPOSITE sign of curvature, so no consecutive tongues work; only a skip-ladder like (1/6, 1/5, 1/2) fits, by hand-picking.")
R.save()
