"""
r239 (E234): Time as counting (version B).  How noisy is a clock that counts?

In a causal set (points random in spacetime, version B of the medium) proper time between
two events is the number of elements in the longest chain joining them (Myrheim, Brightwell
& Gregory 1991).  Time is then literally "how many events happened in between", a relational
measure.  E25/r19 checked the mean (twin paradox, 2D) and the 2D noise law (Baik-Deift-
Johansson).  New here: the noise in 3 and 4 dimensions, and what it means for real clocks.

Measured: N points uniform in a causal diamond (Alexandrov interval) of proper time T in
d = 2, 3, 4; L = longest chain (elements strictly between the two end events).
  <L> = c_d N^(1/d),      sigma_L = k_d N^(chi_d)
so the relative noise of the counted time is  sigma_L/<L> ~ N^(-(1/d - chi_d)).
Extrapolated (a guess; 40+ orders in N) to the 4D interval of a 1 s clock at Planck density
and compared with the best measured clock stability.

Run: python3 r239_counting_clock_noise.py   (about 10-15 minutes on 4 cores; numba)
Cache: results/r239_counting_clock_noise_data.npz  (use --replot to skip the run)
"""
import os
import sys
import time as _time
import numpy as np
import numba as nb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import Report, save_fig, style, S1, S2, S3, MUTED, hbar, c, G0  # noqa: E402

rep = Report("r239_counting_clock_noise")
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "results", "r239_counting_clock_noise_data.npz")


@nb.njit(cache=True)
def lis_2d(u, v):
    """Longest chain in 2D = longest increasing subsequence of v after sorting by u (patience sorting)."""
    order = np.argsort(u)
    tails = np.empty(len(u), dtype=np.float64)
    size = 0
    for k in range(len(u)):
        x = v[order[k]]
        lo, hi = 0, size
        while lo < hi:
            mid = (lo + hi) // 2
            if tails[mid] < x:
                lo = mid + 1
            else:
                hi = mid
        tails[lo] = x
        if lo == size:
            size += 1
    return size


@nb.njit(cache=True)
def chain_nd(t, x):
    """Longest chain of points (t sorted ascending, x: (N, d-1)); i precedes j if t_j - t_i > |x_j - x_i|."""
    n = len(t)
    L = np.zeros(n, dtype=np.int64)
    best_all = 0
    for i in range(n):
        best = 0
        ti = t[i]
        for j in range(i):
            dt = ti - t[j]
            s = 0.0
            for k in range(x.shape[1]):
                dd = x[i, k] - x[j, k]
                s += dd * dd
            if dt * dt > s:
                if L[j] > best:
                    best = L[j]
        L[i] = best + 1
        if L[i] > best_all:
            best_all = L[i]
    return best_all


@nb.njit(parallel=True, cache=True)
def sample_many(d, N, nsamp, seed):
    out = np.empty(nsamp, dtype=np.int64)
    for s in nb.prange(nsamp):
        np.random.seed(seed + s)
        if d == 2:
            # unit square in light-cone coordinates: the diamond with the two end events at opposite corners
            u = np.random.random(N)
            v = np.random.random(N)
            out[s] = lis_2d(u, v)
        else:
            t = np.empty(N)
            x = np.empty((N, d - 1))
            k = 0
            while k < N:
                tt = np.random.random() - 0.5
                r2 = 0.0
                ok = True
                xs = np.empty(d - 1)
                for m in range(d - 1):
                    xs[m] = np.random.random() - 0.5
                    r2 += xs[m] * xs[m]
                # diamond: |t| + |x| < 1/2  (end events at t = -1/2 and +1/2 at x = 0)
                if abs(tt) + np.sqrt(r2) < 0.5:
                    t[k] = tt
                    for m in range(d - 1):
                        x[k, m] = xs[m]
                    k += 1
            idx = np.argsort(t)
            t = t[idx]
            x = x[idx]
            out[s] = chain_nd(t, x)
    return out


PLAN = {
    2: ([100, 316, 1000, 3162, 10000, 31623, 100000], [4000, 4000, 3000, 2000, 1000, 500, 300]),
    3: ([100, 316, 1000, 3162, 10000, 20000, 50000, 100000], [1500, 800, 600, 400, 200, 120, 80, 48]),
    4: ([100, 316, 1000, 3162, 10000, 20000, 50000, 100000], [1500, 800, 600, 400, 200, 120, 80, 48]),
}


def run():
    data = {}
    for d, (Ns, ns) in PLAN.items():
        for N, k in zip(Ns, ns):
            t0 = _time.time()
            L = sample_many(d, N, k, 1000 * d + N)
            data[f"d{d}_N{N}"] = L
            print(f"d={d} N={N:7d}  samples={k:5d}  <L>={L.mean():10.2f}  std={L.std(ddof=1):8.3f}  ({_time.time() - t0:.0f} s)", flush=True)
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    np.savez(CACHE, **data)
    return data


def analyse(data, plan):
    rep.section("Counted proper time (longest chain) in a causal diamond: mean and noise against N")
    stats = {}
    for d, (Ns, ns) in plan.items():
        rows = []
        for N in Ns:
            L = data[f"d{d}_N{N}"].astype(float)
            rows.append((N, L.mean(), L.std(ddof=1), len(L)))
        rows = np.array(rows)
        stats[d] = rows
        rep("")
        rep(f"d = {d}:")
        rep(f"{'N':>8s} {'<L>':>10s} {'<L>/N^(1/d)':>12s} {'std L':>9s} {'std/<L>':>10s} {'samples':>8s}")
        for N, m, s, k in rows:
            rep(f"{N:8.0f} {m:10.2f} {m / N ** (1.0 / d):12.4f} {s:9.3f} {s / m:10.4f} {k:8.0f}")
    rep.section("Exponents (log-log fits over the last five N values)")
    fits = {}
    for d, rows in stats.items():
        N, m, s = rows[:, 0], rows[:, 1], rows[:, 2]
        sel = slice(-5, None)
        a1 = np.polyfit(np.log(N[sel]), np.log(m[sel]), 1)[0]
        a2 = np.polyfit(np.log(N[sel]), np.log(s[sel]), 1)[0]
        # jackknife-ish error: refit dropping each point
        sl = []
        idx = np.arange(len(N))[sel]
        for drop in idx:
            keep = [i for i in idx if i != drop]
            sl.append(np.polyfit(np.log(N[keep]), np.log(s[keep]), 1)[0])
        err = np.std(sl) * np.sqrt(len(sl) - 1) if len(sl) > 2 else float("nan")
        fits[d] = (a1, a2, err)
        rep(f"d = {d}:  <L> ~ N^{a1:.4f} (1/d = {1.0 / d:.4f});   sigma_L ~ N^{a2:.3f} +- {err:.3f};   "
            f"relative noise ~ N^(-{1.0 / d - a2:.3f})")
    rep("(2D: the exact exponent is 1/6 = 0.1667, from Baik-Deift-Johansson; <L> -> 2 sqrt(N) and std -> 0.9018 N^(1/6).)")
    n2 = stats[2]
    rep(f"2D check at N = {n2[-1, 0]:.0f}: <L>/(2 sqrt N) = {n2[-1, 1] / (2 * np.sqrt(n2[-1, 0])):.4f}, std/N^(1/6) = {n2[-1, 2] / n2[-1, 0] ** (1 / 6):.4f} (BDJ limit 0.9018)")
    return stats, fits


def clock_estimate(stats, fits):
    rep.section("What this would mean for a real clock (extrapolation, a guess)")
    tP = np.sqrt(hbar * G0 / c**5)
    tau = 1.0
    # 4D interval of proper time tau at Planck density rho = 1 / (c t_P)^4 : N = (pi/24) (tau / tP)^4
    N4 = (np.pi / 24.0) * (tau / tP) ** 4
    rep(f"Planck time {tP:.3e} s.  A 4D interval of {tau:g} s at one element per Planck 4-volume holds N = {N4:.2e} elements;")
    rep(f"the counted time is ~ c_4 N^(1/4) = {fits_c4(stats) * N4 ** 0.25:.2e} steps")
    bound = 4.8e-17     # Oelker et al., Nature Photonics 13, 714 (2019): fractional instability 4.8e-17 at 1 s, two Sr clocks
    rep(f"best measured clock stability at 1 s: {bound:.1e} (Oelker et al. 2019)")
    rows = []
    for d in (3, 4):
        a1, a2, err = fits[d]
        gam = 1.0 / d - a2
        # relative noise at N4 relative to the noise at the largest simulated N
        Nsim = stats[d][-1, 0]
        rel_sim = stats[d][-1, 2] / stats[d][-1, 1]
        rel = rel_sim * (N4 / Nsim) ** (-gam)
        rows.append((d, gam, rel))
        rep(f"d = {d}: measured relative-noise exponent {gam:.3f}; extrapolated relative noise of a 1 s count at Planck density = {rel:.1e}")
    g4 = rows[-1][1]
    need = np.log(bound) / np.log(N4)       # exponent that would just reach the bound
    rep(f"the clock bound would be reached by an exponent of {-need:.3f}; the 4D measured exponent is {g4:.3f}")
    rep("so, if the 4D noise exponent measured at N <= 2e4 held for 170 more orders, the counted time of a 1 s clock would be")
    rep(f"stable to {rows[-1][2]:.1e}: " + ("below" if rows[-1][2] < bound else "ABOVE") + f" the {bound:.0e} clock bound.")
    # sensitivity table
    rep("")
    rep("Sensitivity: relative noise of a 1 s count against the assumed exponent gamma (rel. noise ~ N^-gamma, rel(N=1e4) = 0.05 as measured in 4D):")
    for gam in [0.05, 0.08, 0.095, 0.12, 0.15, 0.20, 0.25]:
        rep(f"  gamma = {gam:.3f}: {0.05 * (N4 / 1e4) ** (-gam):.1e}")
    return N4, rows, bound, need


def fits_c4(stats):
    N, m = stats[4][:, 0], stats[4][:, 1]
    return float(np.mean((m / N ** 0.25)[-3:]))


def figure(stats, fits, N4, rows, bound):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.4))
    a = ax[0]
    cols = {2: S1, 3: S2, 4: S3}
    for d, rows_d in stats.items():
        a.loglog(rows_d[:, 0], rows_d[:, 2] / rows_d[:, 1], "o-", color=cols[d], label=f"d = {d}")
    a.set_xlabel("number of elements N in the interval")
    a.set_ylabel("relative noise of the counted time, std L / <L>")
    a.set_title("A counting clock gets quieter as more is counted")
    a.legend(loc="lower left")
    b = ax[1]
    Nline = np.logspace(2, np.log10(N4) + 1, 200)
    for d in (3, 4):
        a1, a2, err = fits[d]
        gam = 1.0 / d - a2
        rel0 = stats[d][-1, 2] / stats[d][-1, 1]
        N0 = stats[d][-1, 0]
        b.loglog(Nline, rel0 * (Nline / N0) ** (-gam), color=cols[d], ls="--", lw=1.4, label=f"d = {d}: extrapolated, exponent -{gam:.2f}")
    b.axhline(bound, color=MUTED, lw=1.2)
    b.text(1.5e2, bound * 1.5, "best clock stability at 1 s (Sr, 4.8e-17)", fontsize=8.5, color=MUTED)
    b.axvline(N4, color=MUTED, ls=":", lw=1.0)
    b.text(N4 * 0.6, 3e-2, "1 s at Planck density", rotation=90, fontsize=8.5, color=MUTED, ha="right", va="top")
    b.set_xlabel("N")
    b.set_ylabel("relative noise")
    b.set_title("Extrapolation to a 1 s clock (a guess, 170 orders)")
    b.legend(loc="lower left", fontsize=8.5)
    plt.tight_layout()
    save_fig(fig, "r239_counting_clock_noise", "overview")
    plt.close(fig)


if __name__ == "__main__":
    if "--replot" in sys.argv and os.path.exists(CACHE):
        data = dict(np.load(CACHE))
    else:
        data = run()
    stats, fits = analyse(data, PLAN)
    N4, rows, bound, need = clock_estimate(stats, fits)
    figure(stats, fits, N4, rows, bound)
    rep.save()
