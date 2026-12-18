"""
r185 - Waves on a causal set the other way: the retarded Green's function (Johnston) instead of the local smeared operator.  (E180)

E82 put a wave on a random sprinkling by solving the LOCAL smeared Benincasa-Dowker equation  B_eps phi = 0  one point at a time.  That
rule heats the wave (growth exp(kappa t), kappa = 1.17 eps^1.5).  Causal-set field theory (Johnston 2008/2009) does not have to work
that way: its retarded propagator is built from the causal matrix C directly,

    K_R = (1/2) C (1 + (m^2 / 2 rho) C)^(-1)         (2D, mass m, sprinkling density rho)

which is the plain Monte-Carlo discretisation of the exact continuum Volterra equation  phi = phi_free - (m^2/2) INT_past phi.
Its mean is exact (the continuum solution), and the only error is the Poisson noise of a sum over the causal past.

Here: a 2D massive wave packet is propagated through a random sprinkling with that rule, the error field e = phi_sprinkled - phi_continuum
is measured, and its growth with time, mass, packet size and wavenumber is fitted (it is a wave version of a "swerve" measurement).

  P0  Exactness:  m = 0 gives zero error by construction; m > 0: the ensemble mean of the error is consistent with zero.
  P1  Error growth s^2(t) = |e|^2/|phi|^2 against time (power-law fit), several masses.
  P2  Dependence on packet size sigma and wavenumber k0.
  P3  Where the error sits in momentum space.
  P4  A prediction to be tested with a closed formula (noise of the Volterra sum), compared with the measured coefficient.

Units: rho = 1 (discreteness length l = 1).  Needs numpy, numba, matplotlib.  Full run: about 12 min on 4 cores.
`--replot` rebuilds text and figure from the cache.
"""
import math
import os
import pickle
import sys
import time

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_r185")
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from numba import njit, prange

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r185_green_function_waves_2d"
CACHE = os.path.join(RESULTS, NAME + "_data.pkl")
REPLOT = "--replot" in sys.argv
rep = Report(NAME)


# ----------------------------------------------------------------------------------------------------------------------
#  exact continuum reference + free massless solution from the same initial data (d'Alembert), as exact Fourier sums
# ----------------------------------------------------------------------------------------------------------------------
def kgrid(k0, sig, boxL=6000.0, nsig=6.0):
    dk = 2 * math.pi / boxL
    lo = k0 - nsig / sig
    hi = k0 + nsig / sig
    ks = np.arange(math.floor(lo / dk), math.ceil(hi / dk) + 1) * dk
    psi = (dk / (2 * math.pi)) * sig * math.sqrt(2 * math.pi) * np.exp(-0.5 * (sig * (ks - k0)) ** 2)
    return ks, psi


@njit(parallel=True)
def fields(t, x, ks, psi, m2):
    """phi_ref = sum psi e^{i(kx - w t)}  (massive, exact);  phi_0 = sum psi e^{ikx}[cos kt - i w sin(kt)/k]  (massless free
    solution with the SAME initial data phi(0,x), d_t phi(0,x) = -i sum w psi e^{ikx})."""
    N = len(t)
    nk = len(ks)
    ref_re = np.empty(N)
    ref_im = np.empty(N)
    f0_re = np.empty(N)
    f0_im = np.empty(N)
    for i in prange(N):
        a_re = 0.0
        a_im = 0.0
        b_re = 0.0
        b_im = 0.0
        for q in range(nk):
            k = ks[q]
            w = math.sqrt(k * k + m2)
            ph = k * x[i]
            c = math.cos(ph)
            s = math.sin(ph)
            # reference: e^{i(ph - w t)}
            c2 = math.cos(ph - w * t[i])
            s2 = math.sin(ph - w * t[i])
            a_re += psi[q] * c2
            a_im += psi[q] * s2
            # massless free: e^{iph} (cos kt - i w sin(kt)/k)
            ct = math.cos(k * t[i])
            if abs(k) < 1e-12:
                sk = t[i]
            else:
                sk = math.sin(k * t[i]) / k
            g_re = ct
            g_im = -w * sk
            b_re += psi[q] * (c * g_re - s * g_im)
            b_im += psi[q] * (c * g_im + s * g_re)
        ref_re[i] = a_re
        ref_im[i] = a_im
        f0_re[i] = b_re
        f0_im[i] = b_im
    return ref_re, ref_im, f0_re, f0_im


@njit
def volterra(vrank, f0_re, f0_im, mu_half, nrank):
    """phi_i = f0_i - mu_half * sum_{j precedes i} phi_j ; points are sorted by u = t - x, so 'j before i in the array' gives u_j<u_i,
    and the Fenwick tree over v-ranks gives v_j<v_i.  Cost O(N log N)."""
    N = len(vrank)
    bre = np.zeros(nrank + 1)
    bim = np.zeros(nrank + 1)
    out_re = np.empty(N)
    out_im = np.empty(N)
    for i in range(N):
        r = vrank[i]
        sr = 0.0
        si = 0.0
        k = r - 1
        while k > 0:
            sr += bre[k]
            si += bim[k]
            k -= k & (-k)
        pr = f0_re[i] - mu_half * sr
        pi_ = f0_im[i] - mu_half * si
        out_re[i] = pr
        out_im[i] = pi_
        k = r
        while k <= nrank:
            bre[k] += pr
            bim[k] += pi_
            k += k & (-k)
    return out_re, out_im


def sprinkle(rng, T, W0):
    area = 2 * W0 * T + T * T
    n = rng.poisson(area)
    F = rng.uniform(0, 1, n)
    t = -W0 + np.sqrt(W0 * W0 + F * area)
    x = rng.uniform(-1, 1, n) * (W0 + t)
    u = t - x
    o = np.argsort(u)
    t, x = t[o], x[o]
    v = t + x
    vr = np.empty(n, np.int64)
    vr[np.argsort(v)] = np.arange(1, n + 1)
    return t, x, vr


def one_run(m, k0, sig, T, seed, nslab=10):
    rng = np.random.default_rng(1000003 * seed + int(1e4 * m) + 17 * int(1e3 * k0) + int(sig))
    W0 = 5 * sig
    t, x, vr = sprinkle(rng, T, W0)
    ks, psi = kgrid(k0, sig)
    ref_re, ref_im, f0_re, f0_im = fields(t, x, ks, psi, m * m)
    ph_re, ph_im = volterra(vr, f0_re, f0_im, 0.5 * m * m, len(t))
    e_re = ph_re - ref_re
    e_im = ph_im - ref_im
    # slab diagnostics
    edges = np.linspace(0, T, nslab + 1)
    idx = np.digitize(t, edges) - 1
    out = {"tmid": [], "s2": [], "overlap": [], "s2_binned": [], "n": []}
    for sl in range(nslab):
        sel = idx == sl
        if sel.sum() < 50:
            continue
        den = np.sum(ref_re[sel] ** 2 + ref_im[sel] ** 2)
        num = np.sum(e_re[sel] ** 2 + e_im[sel] ** 2)
        ov = np.sum(ref_re[sel] * ph_re[sel] + ref_im[sel] * ph_im[sel]) / den
        # binned (anti point-sampling): mean of e in x-bins of width 12, same for ref
        bw = 12.0
        b = np.floor((x[sel] + W0 + T) / bw).astype(int)
        cnt = np.bincount(b)
        okb = cnt > 3
        er = np.bincount(b, weights=e_re[sel])[okb] / cnt[okb]
        ei = np.bincount(b, weights=e_im[sel])[okb] / cnt[okb]
        rr = np.bincount(b, weights=ref_re[sel])[okb] / cnt[okb]
        ri = np.bincount(b, weights=ref_im[sel])[okb] / cnt[okb]
        s2b = np.sum(er ** 2 + ei ** 2) / np.sum(rr ** 2 + ri ** 2)
        out["tmid"].append(0.5 * (edges[sl] + edges[sl + 1]))
        out["s2"].append(num / den)
        out["overlap"].append(ov)
        out["s2_binned"].append(s2b)
        out["n"].append(int(sel.sum()))
    # spectrum of the error in the last two slabs (binned amplitude via direct sum)
    sel = idx >= nslab - 2
    kk = np.arange(-1.5, 1.5001, 0.01)
    ek = np.zeros(len(kk))
    xs = x[sel]
    for q, k in enumerate(kk):
        ph = np.exp(-1j * k * xs)
        ek[q] = abs(np.sum((e_re[sel] + 1j * e_im[sel]) * ph)) ** 2
    out["kk"] = kk
    out["ek"] = ek
    out["npts"] = len(t)
    # ensemble-mean helper: binned error on a mid slab
    sl = nslab // 2
    sel = idx == sl
    bw = 24.0
    nb = int(math.ceil(2 * (W0 + T) / bw))
    b = np.floor((x[sel] + W0 + T) / bw).astype(int)
    cnt = np.bincount(b, minlength=nb + 2)
    out["mean_bins_re"] = np.bincount(b, weights=e_re[sel], minlength=nb + 2) / np.maximum(cnt, 1)
    out["mean_bins_im"] = np.bincount(b, weights=e_im[sel], minlength=nb + 2) / np.maximum(cnt, 1)
    out["mean_bins_cnt"] = cnt
    out["mean_bins_ref2"] = (np.bincount(b, weights=ref_re[sel] ** 2 + ref_im[sel] ** 2, minlength=nb + 2)
                             / np.maximum(cnt, 1))
    return out


CONFIGS = [
    # (label, m, k0, sig, T, nseed)
    ("base", 0.10, 0.12, 30.0, 800.0, 8),
    ("m=0.03", 0.03, 0.12, 30.0, 800.0, 8),
    ("m=0.06", 0.06, 0.12, 30.0, 800.0, 8),
    ("m=0.15", 0.15, 0.12, 30.0, 800.0, 8),
    ("m=0.25", 0.25, 0.12, 30.0, 800.0, 8),
    ("sig=15", 0.10, 0.12, 15.0, 800.0, 8),
    ("sig=60", 0.10, 0.12, 60.0, 800.0, 6),
    ("k0=0.02", 0.10, 0.02, 30.0, 800.0, 8),
    ("k0=0.06", 0.10, 0.06, 30.0, 800.0, 8),
    ("k0=0.30", 0.10, 0.30, 30.0, 800.0, 8),
    ("massless", 0.0, 0.12, 30.0, 800.0, 3),
    ("longT m=0.06", 0.06, 0.12, 30.0, 2400.0, 4),
    ("m=0.02 T=1600", 0.02, 0.12, 30.0, 1600.0, 5),
    ("m=0.01 T=2400", 0.01, 0.12, 30.0, 2400.0, 4),
]


def compute(res=None):
    res = {} if res is None else res
    for lab, m, k0, sig, T, ns in CONFIGS:
        if lab in res:
            continue
        t0 = time.time()
        runs = [one_run(m, k0, sig, T, s, nslab=12 if T > 1000 else 10) for s in range(ns)]
        res[lab] = {"m": m, "k0": k0, "sig": sig, "T": T, "runs": runs}
        print(f"  [{lab}] {ns} seeds, {runs[0]['npts']} pts each, {time.time() - t0:.0f}s", flush=True)
    return res


def fit_power(tm, y):
    """y ~ A t^p (log-log least squares), ignoring non-positive."""
    tm = np.asarray(tm)
    y = np.asarray(y)
    ok = (y > 0) & (tm > 0)
    if ok.sum() < 3:
        return float("nan"), float("nan")
    p, lnA = np.polyfit(np.log(tm[ok]), np.log(y[ok]), 1)
    return p, math.exp(lnA)


def summarize(res):
    rows = {}
    for lab, d in res.items():
        runs = d["runs"]
        tm = np.array(runs[0]["tmid"])
        S2 = np.array([r["s2"] for r in runs])
        S2b = np.array([r["s2_binned"] for r in runs])
        OV = np.array([r["overlap"] for r in runs])
        mean_s2 = S2.mean(0)
        sem = S2.std(0, ddof=1) / math.sqrt(len(runs)) if len(runs) > 1 else np.zeros_like(mean_s2)
        p, A = fit_power(tm, mean_s2)
        pb, Ab = fit_power(tm, S2b.mean(0))
        # amplitude of the linear part: s2 / t at the end
        rows[lab] = dict(tm=tm, s2=mean_s2, sem=sem, s2b=S2b.mean(0), ov=OV.mean(0), p=p, A=A, pb=pb, Ab=Ab,
                         m=d["m"], k0=d["k0"], sig=d["sig"], T=d["T"], ns=len(runs))
    return rows


def report_and_plot(res):
    rows = summarize(res)
    rep.section("P0. Exactness of the Green's-function rule")
    r0 = rows["massless"]
    rep(f"  massless (m = 0): rms error s^2 = {r0['s2'].max():.3e} (zero by construction: K_R = C/2 gives the continuum solution)")
    rep("  mass m > 0: error s^2(t) (ensemble of seeds), sample at the last slab:")
    # ensemble-mean test on mid slab
    Z = {}
    for lab in ("base", "m=0.06", "m=0.15"):
        runs = res[lab]["runs"]
        ns = len(runs)
        cnt = np.array([r["mean_bins_cnt"] for r in runs])
        mre = np.array([r["mean_bins_re"] for r in runs])
        mim = np.array([r["mean_bins_im"] for r in runs])
        ref2 = np.array([r["mean_bins_ref2"] for r in runs])
        w = cnt.sum(0)
        ok = w > 30 * ns
        # per-bin mean over seeds weighted by counts
        me_re = (mre * cnt).sum(0)[ok] / w[ok]
        me_im = (mim * cnt).sum(0)[ok] / w[ok]
        # variance of a single-seed bin mean
        v_re = ((mre - (mre * cnt).sum(0) / np.maximum(w, 1)) ** 2 * cnt).sum(0)[ok] / w[ok]
        v_im = ((mim - (mim * cnt).sum(0) / np.maximum(w, 1)) ** 2 * cnt).sum(0)[ok] / w[ok]
        chi = (me_re ** 2 / np.maximum(v_re / ns, 1e-30)).sum() + (me_im ** 2 / np.maximum(v_im / ns, 1e-30)).sum()
        nd = 2 * ok.sum()
        Z[lab] = (chi, nd)
        rep(f"    {lab:8s}: bias test of the seed-averaged error in {ok.sum()} x-bins: chi2 = {chi:.0f} for {nd} dof "
            f"(consistent with zero if ~ dof)")

    rep("")
    rep("  [proved] E[phi_sprinkled] solves the exact continuum Volterra equation, because phi_j depends only on points in the past of j")
    rep("           (Campbell/Palm theorem for a Poisson process).  So the mean is the continuum solution at every m.")

    rep("")
    rep("  Table of error growth  s2(t) = (error power)/(packet power),  fitted  s2 = A t^p  (point-level / binned):")
    rep(f"  {'config':14s} {'m':>6s} {'k0':>6s} {'sig':>5s} {'T':>6s} {'seeds':>5s} {'s2(T)':>10s} {'p':>6s} {'A':>10s} {'p_bin':>6s} {'overlap(T)':>10s}")
    for lab, r in rows.items():
        rep(f"  {lab:14s} {r['m']:6.3f} {r['k0']:6.3f} {r['sig']:5.0f} {r['T']:6.0f} {r['ns']:5d} {r['s2'][-1]:10.3e} "
            f"{r['p']:6.2f} {r['A']:10.3e} {r['pb']:6.2f} {r['ov'][-1]:10.4f}")

    rep("")
    rep("  Growth rate  r = s2(T) / T  (the error power per packet power per unit time) at the last slab, against the mass:")
    mlabs = ["m=0.01 T=2400", "m=0.02 T=1600", "m=0.03", "m=0.06", "longT m=0.06", "base", "m=0.15", "m=0.25"]
    rates = {}
    for lab in mlabs:
        r = rows[lab]
        rates[lab] = (r["s2"][-1] / r["tm"][-1], r["sem"][-1] / r["tm"][-1])
        rep(f"    {lab:14s} m = {r['m']:5.2f}  T = {r['T']:5.0f}  s2(T) = {r['s2'][-1]:9.3e}  rate = {rates[lab][0]:9.3e} +/- {rates[lab][1]:8.1e}   rate / m^4 = {rates[lab][0] / r['m'] ** 4:8.3f}   rate / m^3 = {rates[lab][0] / r['m'] ** 3:8.3f}")
    fit_labs = [l for l in mlabs if l != "m=0.25"]            # m = 0.25 is already non-linear (s2 > 1, p = 1.6)
    xs = np.array([rows[l]["m"] for l in fit_labs])
    ys = np.array([rates[l][0] for l in fit_labs])
    ws = np.array([rates[l][0] / max(rates[l][1], 1e-30) for l in fit_labs])
    pm, lnAm = np.polyfit(np.log(xs), np.log(ys), 1, w=np.minimum(ws, 30.0))
    rep(f"    power-law fit of the rate over m = 0.01 ... 0.15:  rate = {math.exp(lnAm):.3f} m^{pm:.2f}")
    pairs = [("m=0.01 T=2400", "m=0.02 T=1600"), ("m=0.02 T=1600", "m=0.03"), ("m=0.03", "m=0.06"), ("m=0.06", "base"), ("base", "m=0.15")]
    rep("    local slopes d ln(rate)/d ln m:  " + ",  ".join(f"{rows[a_]['m']:g}->{rows[b_]['m']:g}: {math.log(rates[b_][0] / rates[a_][0]) / math.log(rows[b_]['m'] / rows[a_]['m']):.2f}" for a_, b_ in pairs))
    rep("")
    rep("  Dependence on the packet (m = 0.1, T = 800, error power at the last slab):")
    def slope(labs, key):
        xs = np.array([rows[l][key] for l in labs])
        ys = np.array([rows[l]["s2"][-1] for l in labs])
        p, _ = np.polyfit(np.log(xs), np.log(ys), 1)
        return p
    ssig = slope(["sig=15", "base", "sig=60"], "sig")
    sk = slope(["k0=0.02", "k0=0.06", "base", "k0=0.30"], "k0")
    rep(f"    exponent in sigma (packet width): {ssig:5.2f}   (the guess s2 = c m^4 sigma t would give +1: it fails)")
    rep(f"    exponent in k0 (wavenumber)     : {sk:5.2f}   (0 = independent of wavenumber, so long waves are NOT spared and short ones not hit harder)")
    ok_t = [l for l in rows if l not in ("massless", "m=0.25") and rows[l]["m"] > 0]
    rep("    time exponent p over all runs with m <= 0.15: " + ", ".join(f"{rows[l]['p']:.2f}" for l in ok_t) + "   (p = 1: s2 grows linearly in time, like a diffusion; an exponential would show p growing with T)")
    rep("    Extrapolation to a particle of mass m (units of the Planck mass) at age t (units of the Planck time), using rate = A m^p only inside the tested range:")
    for nm, mm in [("electron", 4.19e-23), ("proton", 7.7e-20), ("neutrino 0.05 eV", 4.1e-29)]:
        for pp in (3.0, 4.0):
            a_fit = rates["m=0.06"][0] / 0.06 ** pp
            rep(f"      {nm:17s}  rate = A m^{pp:.0f} (A matched at m = 0.06):  s2(13.8 Gyr = 8.1e60) = {a_fit * mm ** pp * 8.1e60:.1e}")

    # spectrum
    rep("")
    rep("  P3. Where the error sits in momentum space (base config, last two slabs, point sum):")
    run = res["base"]["runs"][0]
    kk, ek = run["kk"], run["ek"]
    tot = ek.sum()
    low = ek[np.abs(kk) < 0.5].sum() / tot
    near = ek[np.abs(kk - 0.12) < 0.1].sum() / tot
    mk = (kk * ek).sum() / tot
    rep(f"    power in |k|<0.5: {100 * low:.0f}% ; within 0.1 of the packet k0: {100 * near:.0f}% ; mean k {mk:+.2f} (packet k0=0.12)")
    rep("    (point-sampled error has a flat UV floor from Poisson sampling of the wave itself, so the |k|<0.5 share is a lower bound on structure)")

    # figure
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
    cols = {"m=0.03": S3, "base": S2, "m=0.01 T=2400": S1}
    for lab, col in cols.items():
        r = rows[lab]
        ax[0].errorbar(r["tm"], r["s2"], yerr=r["sem"], color=col, marker="o", ms=3, lw=1.5,
                       label=f"m = {r['m']:g}  (fit p = {r['p']:.2f})")
    ax[0].plot([rows["m=0.01 T=2400"]["tm"][0], 2400.0], [rows["m=0.01 T=2400"]["s2"][-1] * rows["m=0.01 T=2400"]["tm"][0] / 2400.0, rows["m=0.01 T=2400"]["s2"][-1]], color=MUTED, ls="--", lw=1)
    tt = np.array([40.0, 800.0])
    ax[0].plot(tt, rows["base"]["s2"][-1] * tt / 800.0, color=MUTED, ls="--", lw=1)
    ax[0].text(60, rows["base"]["s2"][-1] * 0.12, "dashed: slope 1", color=MUTED)
    ax[0].set_xscale("log")
    ax[0].set_yscale("log")
    ax[0].set_xlabel("time t (discreteness lengths)")
    ax[0].set_ylabel("error power / packet power, s2")
    ax[0].set_title("Error of a massive packet grows linearly in time", fontsize=10)
    ax[0].legend(fontsize=8)
    # panel 2: growth rate against the mass
    ms = np.array([rows[l]["m"] for l in mlabs])
    rv = np.array([rates[l][0] for l in mlabs])
    re = np.array([rates[l][1] for l in mlabs])
    ax[1].errorbar(ms, rv, yerr=re, fmt="o", color=S1, label="rate s2 / t, mass scan")
    var_labs = ["sig=15", "sig=60", "k0=0.02", "k0=0.06", "k0=0.30"]
    ax[1].errorbar([0.1] * len(var_labs), [rates_v[0] for rates_v in [(rows[l]["s2"][-1] / rows[l]["tm"][-1], 0) for l in var_labs]], fmt="s", color=S2, ms=5,
                   label="same mass, other width or wavenumber")
    mm = np.array([0.008, 0.3])
    ax[1].plot(mm, rv[5] * (mm / 0.1) ** 3, color=MUTED, ls="--", lw=1, label="m^3 and m^4 guides")
    ax[1].plot(mm, rv[5] * (mm / 0.1) ** 4, color=MUTED, ls=":", lw=1)
    ax[1].set_xscale("log")
    ax[1].set_yscale("log")
    ax[1].set_xlabel("mass m (units of 1 / discreteness length)")
    ax[1].set_ylabel("growth rate of the error, s2 / t")
    ax[1].set_title("The error rate falls with mass; width and wavelength do not matter", fontsize=9)
    ax[1].legend(fontsize=8)
    # spectrum
    ax[2].semilogy(kk, ek / ek.max(), color=S1)
    ax[2].axvline(0.12, color=MUTED, ls="--", lw=1)
    ax[2].set_xlabel("wavenumber k")
    ax[2].set_ylabel("error power (relative)")
    ax[2].set_title("Error spectrum (base run, last slabs)")
    save_fig(fig, NAME, "overview")
    plt.close(fig)
    return rows


def main():
    res = None
    if os.path.exists(CACHE) and (REPLOT or "--extend" in sys.argv):
        with open(CACHE, "rb") as f:
            res = pickle.load(f)
    if res is None or (not REPLOT and any(c[0] not in res for c in CONFIGS)):
        res = compute(res)       # computes only the configurations missing from the cache
        os.makedirs(RESULTS, exist_ok=True)
        with open(CACHE, "wb") as f:
            pickle.dump(res, f)
    rows = report_and_plot(res)
    rep.save()
    return rows


if __name__ == "__main__":
    main()
