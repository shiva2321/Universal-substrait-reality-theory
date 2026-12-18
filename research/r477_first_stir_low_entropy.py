"""
r477 / E471 -- Does the medium's FIRST STIRRING give a low-entropy start and so the arrow of time?

Toy test in a reversible, nonlinear medium: the Fermi-Pasta-Ulam-beta chain (N coupled nonlinear springs, fixed ends,
exactly reversible dynamics, no friction, no noise).  'First stirring' = all the energy placed in ONE long-wavelength
mode (a single coherent push).  We measure the spectral entropy S = -sum w_k ln w_k (w_k = share of energy in harmonic
mode k) against its maximum ln N, and ask:
  1. Does S rise from ~0 toward ln N (an arrow) with NO friction, from nothing but the coherent start?
  2. How long does it take (thermalisation time tau) as the nonlinearity per mode (energy per particle eps) shrinks?
  3. Reverse all velocities at time t_turn and run on: does the entropy fall back (time-reversal), and how fast does a
     tiny error (1e-14 in one velocity) destroy that?
  4. Bit accounting: how much 'tuning' is a one-mode start, compared with the entropy of the Universe now?
Run: python3 r477_first_stir_low_entropy.py   (4 cores, about 4 minutes; needs numpy, numba)
"""
import math
import os
import time
from multiprocessing import Pool

import numpy as np
from numba import njit

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results", "r477_first_stir_low_entropy.txt")
LINES = []


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LINES.append(s)


@njit(cache=True)
def force(q, f, beta, N):
    # chain with fixed ends q_0 = q_{N+1} = 0 ; index 0..N-1 are the movable particles
    for i in range(N):
        ql = q[i - 1] if i > 0 else 0.0
        qr = q[i + 1] if i < N - 1 else 0.0
        dl = q[i] - ql
        dr = qr - q[i]
        f[i] = (dr - dl) + beta * (dr ** 3 - dl ** 3)


@njit(cache=True)
def mode_entropy(q, p, N, modes):
    # harmonic mode energies
    E = np.zeros(N)
    tot = 0.0
    for k in range(N):
        Q = 0.0
        Pk = 0.0
        for i in range(N):
            Q += modes[k, i] * q[i]
            Pk += modes[k, i] * p[i]
        w2 = 4.0 * math.sin(math.pi * (k + 1) / (2.0 * (N + 1))) ** 2
        E[k] = 0.5 * (Pk * Pk + w2 * Q * Q)
        tot += E[k]
    S = 0.0
    for k in range(N):
        w = E[k] / tot
        if w > 1e-300:
            S -= w * math.log(w)
    return S


@njit(cache=True)
def evolve(q, p, beta, N, dt, nsteps, sample_every, modes, out_S, flip_at, kick_at):
    f = np.zeros(N)
    force(q, f, beta, N)
    idx = 0
    for s in range(nsteps):
        if s == flip_at:
            for i in range(N):
                p[i] = -p[i]
        if s == kick_at:
            p[N // 2] += 1e-14
        for i in range(N):
            p[i] += 0.5 * dt * f[i]
            q[i] += dt * p[i]
        force(q, f, beta, N)
        for i in range(N):
            p[i] += 0.5 * dt * f[i]
        if s % sample_every == 0 and idx < out_S.shape[0]:
            out_S[idx] = mode_entropy(q, p, N, modes)
            idx += 1
    return idx


def make_modes(N):
    k = np.arange(1, N + 1)[:, None]
    i = np.arange(1, N + 1)[None, :]
    return np.sqrt(2.0 / (N + 1)) * np.sin(np.pi * k * i / (N + 1))


def run(args):
    N, eps, beta, nsteps, flip_at, kick_at = args
    modes = make_modes(N)
    # all energy in mode 1: q_i = A * modes[0,i], zero velocity ;  E = N*eps = 0.5*w1^2*A^2
    w1sq = 4.0 * math.sin(math.pi / (2.0 * (N + 1))) ** 2
    A = math.sqrt(2.0 * N * eps / w1sq)
    q = A * modes[0].copy()
    p = np.zeros(N)
    dt = 0.05
    ns = 4000
    se = max(1, nsteps // ns)
    S = np.full(ns, np.nan)
    evolve(q, p, beta, N, dt, nsteps, se, modes, S, flip_at, kick_at)
    return args, S, se * dt


def t_cross(S, dtS, frac, Smax):
    ok = np.where(S >= frac * Smax)[0]
    # require it to stay above for the rest of its first 5% window: first crossing is enough
    return ok[0] * dtS if len(ok) else float("nan")


def main():
    t0 = time.time()
    N = 32
    Smax = math.log(N)
    beta = 1.0
    P("=" * 78)
    P(f"FPUT-beta chain, N = {N}, beta = {beta}; all energy in mode 1 at t = 0; spectral entropy S / ln N")
    P("=" * 78)
    P(" 1/2. Entropy rise from a one-mode start (no friction, exactly reversible dynamics):")
    P("   eps (energy/particle) | S/Smax at t=0 | first time S>0.5 Smax | first time S>0.8 Smax | S/Smax at end (T)")
    epss = [0.3, 0.1, 0.03, 0.01]
    nst = {0.3: 4_000_000, 0.1: 20_000_000, 0.03: 60_000_000, 0.01: 100_000_000}
    jobs = [(N, e, beta, nst[e], -1, -1) for e in epss]
    with Pool(4) as pool:
        res = pool.map(run, jobs)
    taus = {}
    for (N_, e, b, ns, fa, ka), S, dtS in res:
        t5 = t_cross(S, dtS, 0.5, Smax); t8 = t_cross(S, dtS, 0.8, Smax)
        taus[e] = t8
        P(f"   {e:7.3f}               | {S[0]/Smax:6.3f}        | {t5:12.0f}          | {t8:12.0f}          | {np.nanmean(S[-200:])/Smax:5.2f}  (T = {ns*0.05:.2e})")
    good = [(e, taus[e]) for e in epss if not math.isnan(taus[e])]
    if len(good) >= 3:
        x = np.log([g[0] for g in good]); y = np.log([g[1] for g in good])
        sl = np.polyfit(x, y, 1)[0]
        P(f"   fit  tau(S>0.8) ~ eps^{sl:.2f}   (from {len(good)} points; the published FPUT law is steeper at small eps, roughly eps^-2 to eps^-3)")
    else:
        P("   fewer than 3 energies thermalised within the run: the weakly nonlinear medium keeps its stir")
    # 3. reversal
    P("")
    P(" 3. Time reversal (eps = 0.3): run to t_turn, flip all velocities, run the same time again.  S/Smax at 2*t_turn")
    P("    (0 = full return to the one-mode start).  Exact arithmetic would return to 0 at every t_turn; roundoff does not:")
    P("    t_turn   S/Smax at turn   S/Smax at 2 t_turn")
    turns = [2000, 6000, 20000, 60000, 200000]
    jobs = [(N, 0.3, beta, 2 * ns, ns, -1) for ns in turns]
    with Pool(4) as pool:
        res = pool.map(run, jobs)
    for ns, ((N_, e, b, nss, fa, ka), S, dtS) in zip(turns, res):
        i_turn = int(len(S) / 2)
        P(f"    {ns*0.05:7.0f}   {S[i_turn-1]/Smax:10.3f}      {S[-1]/Smax:10.3f}")
    # 4. accounting
    P("")
    P(" 4. Bit accounting for the stir (typed inputs, orders of magnitude):")
    Nmodes = (1.6e26 / 1.6e-35) ** 3   # (Hubble radius / Planck length)^3 modes, one per Planck volume
    P(f"   modes available up to the grain scale, ~ (R_H/l_P)^3 = {Nmodes:.1e};  S_max ~ N ln2 ~ 1e{math.log10(Nmodes*0.69):.0f}")
    P("   one coherent mode holds S ~ 0 (a few bits); a matched-filter count for a smooth initial state: Penrose's own")
    P("   estimate of the smooth-start volume is 1 / 10^(10^123)  -- a medium whose relaxed state is flat and whose first")
    P("   stir is a long-wavelength push makes 'smooth' the START, not a guess; the stir's existence is the input.")
    P("   Entropy of the Universe now 3e104 k_B against a maximum ~2.6e122 (Egan & Lineweaver 2010): ratio 1e-18 -- the")
    P("   claim to explain is S_start/S_max ~ 1e-18 or less, not exactly zero.")
    P(f"runtime {time.time() - t0:.0f} s")
    open(OUT, "w").write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
