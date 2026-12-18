"""
r441 / E438 -- (1) Out-of-sample test of the lepton ladder a = 0.3136 on the quark masses; (2) a topological-insulator slab:
gap ~ exp(-t/xi) with the slab thickness t (the cheap 'Weyl slab' stand-in).

(1) Lepton ln-differences are 17a and 9a (a = 0.31361).  Do quark ln mass ratios lie near integer multiples of a?
    Masses (MSbar running at their own scale for c, b, t; 2 GeV for u, d, s) are TYPED from memory (PDG 2024, rounded):
    u 2.16 MeV (+0.49 -0.26), d 4.67 (+0.48 -0.17), s 93.4 (+8.6 -3.4), c 1270 (+-20), b 4180 (+30 -20), t 162500 (+-2100) [MeV].
    For each pair, distance of ln(m_i/m_j)/a to the nearest integer in units of rung, with the log-error; compare
    with the same count when a is replaced by random values in [0.2, 0.5] (the lepton ladder had one free a).
(2) Wilson-Dirac slab (4-band TI model), kx=ky=0: lowest |E| vs number of layers N.
Run: python3 research/r441_quark_ladder_and_slab.py (about 10 s; numpy)
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report
R = Report("r441_quark_ladder_and_slab")

a_lep = (math.log(206.768) / 17 + math.log(3477.15 / 206.768) / 9) / 2
R.section("1. Quark masses on the lepton rung a = %.5f ?" % a_lep)
q = {"u": (2.16, 0.37), "d": (4.67, 0.33), "s": (93.4, 6.0), "c": (1270.0, 20.0), "b": (4180.0, 25.0), "t": (162500.0, 2100.0)}
names = list(q)
def lnerr(n): m, s = q[n]; return s / m
pairs = []
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        ni, nj = names[i], names[j]
        d = math.log(q[nj][0] / q[ni][0])
        err = math.hypot(lnerr(ni), lnerr(nj))
        pairs.append((ni + nj, d, err))
def score(a):
    """number of pairs whose ln-ratio is within 1 sigma of an integer multiple of a (only pairs with sigma < a/4)"""
    n = tot = 0
    for _, d, err in pairs:
        if err > a / 4: continue
        tot += 1
        k = d / a
        if abs(k - round(k)) * a < max(err, 1e-9): n += 1
    return n, tot
for (nm, d, err) in pairs:
    k = d / a_lep
    R(f"{nm}: ln ratio {d:7.3f} = {k:6.2f} rungs;  frac distance {abs(k-round(k)):.2f} rung;  1-sigma {err/a_lep:.3f} rung" + ("   <- informative" if err < a_lep / 4 else ""))
n0, t0 = score(a_lep)
R(f"pairs informative (sigma < a/4): {t0}; within 1 sigma of an integer rung at the lepton a: {n0}")
rng = np.random.default_rng(1)
cnt = [score(x)[0] for x in rng.uniform(0.2, 0.5, 4000)]
R(f"same count for random a in [0.2,0.5]: mean {np.mean(cnt):.2f}, P(>= {n0}) = {np.mean(np.array(cnt) >= n0):.2f}")
R("Reading: only a few quark pairs are informative (c, b, t have 1-2 % masses; u, d, s are too uncertain). Chance level is the comparison.")
R("The quarks use their own scale/definition ambiguity (MSbar vs pole shifts ln m by 0.05-0.3 = 0.2-1 rung), so even a 'hit' would be weak.")

R.section("2. Topological-insulator slab: surface-state hybridisation gap vs thickness (kx=ky=0)")
def slab_gap(N, M=1.0, B=1.0, A=1.0):
    # layer Hamiltonian: h0 = (M - 2B) sz*? use model H(k)= A(sx ... ) with kz along the stack, open boundary:
    # H = (M + 2B(cos kz-1)... ) tau_z + A sin kz tau_x  at kx=ky=0 (a 2-band effective chain). Surface states appear for 0<M<4B.
    s0 = np.eye(2); sz = np.diag([1.0, -1.0]); sx = np.array([[0, 1.0], [1.0, 0]]); sy = np.array([[0, -1j], [1j, 0]])
    onsite = (M - 2 * B) * sz
    hop = -(B) * sz + (A / (2j)) * sx * (-1)        # hopping i -> i+1 from  -B cos kz tau_z + A sin kz tau_x
    H = np.zeros((2 * N, 2 * N), complex)
    for i in range(N):
        H[2*i:2*i+2, 2*i:2*i+2] = onsite
        if i < N - 1:
            H[2*i:2*i+2, 2*i+2:2*i+4] = hop
            H[2*i+2:2*i+4, 2*i:2*i+2] = hop.conj().T
    ev = np.linalg.eigvalsh(H)
    return np.min(np.abs(ev))
Ns = [4, 6, 8, 10, 12, 14, 16, 20, 24]
gs = [slab_gap(N, M=1.0) for N in Ns]
for N, g in zip(Ns, gs):
    R(f"N={N:3d} layers: lowest |E| = {g:.3e}  ln = {math.log(max(g,1e-300)):8.3f}")
good = [(N, g) for N, g in zip(Ns, gs) if g > 1e-12]
p = np.polyfit([x[0] for x in good], [math.log(x[1]) for x in good], 1)
R(f"fit: ln gap = {p[0]:.3f} N + {p[1]:.2f}  -> xi = {-1/p[0]:.3f} layers")
xi = -1 / p[0]
R(f"electron-size gap e^-51.5 needs N = {51.5*xi:.0f} layers, muon {46.2*xi:.0f}, tau {43.4*xi:.0f}: three slab thicknesses (differences {5.33*xi:.1f} and {2.82*xi:.1f} layers)")
R("With integer layers the spacing in ln m is xi^-1 per layer: lepton differences are integer layers only if 5.332 xi and 2.822 xi are integers (xi = %.2f here)." % xi)
R("Reading: a slab gap is the same exponential protection as the Kitaev chain (E435), with the same open question: why three thicknesses.")
R.save()
