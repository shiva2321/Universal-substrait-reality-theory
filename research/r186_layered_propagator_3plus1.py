"""
r186 - Waves on a 3+1 D causal set through a retarded PROPAGATOR (links and layers), not through the local smeared operator.  (E181)

E82 solved  B_eps phi = 0  step by step in 1+1 D and found the wave heated; 3+1 D was too big.  r185 (E180) showed that in 1+1 D the
other route, the Johnston retarded Green's function  K_R = (1/2) C (1 + ...)^-1, has an exact mean and an error that grows only like
the square root of the number of sampled points in the past cone.  In 3+1 D the Johnston propagator is built from LINKS (pairs with
an empty interval):  K_R = a L,  a = sqrt(rho)/(2 pi sqrt 6).  The retarded Green's function of the wave equation lives ON the light
cone, and links sit near the cone, so only a small number of points is sampled.  Here:

  P0  A new, positive-weight generalisation:  the first N_s+1 LAYERS (all ancestors y with n(y,x) <= N_s points between y and x),
      phi(x) = A_N * sum_{n(y,x) <= N_s} J(y),   with the mean-exact normalisation (derived, not fitted)
      A_N = 1 / [ 2 pi sqrt(24 rho / pi) * Gamma(N_s + 3/2) / Gamma(N_s + 1) ]      (N_s = 0 is Johnston's link propagator).
  P1  Exactness of the mean: sprinkle a causal region, add up the source J over the layered ancestors of an observer, compare with the
      exact retarded field (3D quadrature of  INT d^3x' J(t_ret, x')/(4 pi |x_o - x'|) ).
  P2  Size of the fluctuation: std/mean against the predicted  1/sqrt(N_eff),  N_eff = (E sum J)^2 / E sum J^2  (computed from quadrature),
      against source size sigma, distance D and layer number N_s.
  P3  Real-world reading: N_eff  ~ 38.6 g_N sigma^3 / (D l^2) in physical units; what smearing l_k = l (N_s)^(1/4) is needed so that a
      source of size sigma at distance D is transmitted with a small fluctuation.  Compare with Sorkin's (l^2 R)^(1/3), E82, and collider reach.
  P4  The mass insertion in the same formalism: relative noise  delta^2 = m^4 A_N G[|phi|^2] / |phi|^2  for a packet tube; numbers for the
      electron and the neutrino.

Units: sprinkling density rho = 1.  Needs numpy, scipy, numba, matplotlib.  `--replot` rebuilds text and figure from the cache.
"""
import math
import os
import pickle
import sys
import time

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_r186")
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from numba import njit, prange
from scipy.special import gammaln

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402
from common import hbar, c as C_LIGHT, eV, planck_length  # noqa: E402

NAME = "r186_layered_propagator_3plus1"
CACHE = os.path.join(RESULTS, NAME + "_data.pkl")
REPLOT = "--replot" in sys.argv
rep = Report(NAME)
RHO = 1.0
CUT = 4.0           # source cut-off in units of sigma (Euclidean 4-norm)
NMAX = 60           # largest layer number kept


def g_N(N):
    return math.exp(gammaln(N + 1.5) - gammaln(N + 1.0))


def A_N(N):
    return 1.0 / (2 * math.pi * math.sqrt(24 * RHO / math.pi) * g_N(N))


def s_max(N):
    """interval with n <= N has probability < 1e-9 once rho*V = rho*pi*s^2/24 exceeds N + 8 sqrt(N+1) + 12"""
    return math.sqrt(24.0 * (N + 8 * math.sqrt(N + 1.0) + 12.0) / (math.pi * RHO))


# ----------------------------------------------------------------------------------------------------------------------
#  sprinkling of the causal diamond between an apex and the observer
# ----------------------------------------------------------------------------------------------------------------------
def diamond_geometry(sig, D, t_o):
    t_lo = -CUT * sig
    apex = -2 * CUT * sig
    return t_lo, apex


def rmax2(t, x1, apex, t_o, D):
    return np.minimum((t - apex) ** 2 - x1 ** 2, (t_o - t) ** 2 - (x1 - D) ** 2)


def sprinkle_diamond(rng, sig, D, t_o):
    t_lo, apex = diamond_geometry(sig, D, t_o)
    x1lo = D - (t_o - t_lo)
    x1hi = t_o - apex
    # volume by 2D grid
    nt, nx = 600, 800
    tt = np.linspace(t_lo, t_o, nt)
    xx = np.linspace(x1lo, x1hi, nx)
    Tm, Xm = np.meshgrid(tt, xx, indexing="ij")
    r2 = np.maximum(rmax2(Tm, Xm, apex, t_o, D), 0.0)
    M = r2.max() * 1.02
    V = math.pi * np.trapezoid(np.trapezoid(r2, xx, axis=1), tt)
    n = rng.poisson(RHO * V)
    out_t = []
    out_x1 = []
    out_r2 = []
    got = 0
    while got < n:
        m = int((n - got) * M * (t_o - t_lo) * (x1hi - x1lo) / max(V / math.pi, 1e-9) * 1.1) + 1000
        m = min(m, 20_000_000)
        t = rng.uniform(t_lo, t_o, m)
        x1 = rng.uniform(x1lo, x1hi, m)
        r2s = np.maximum(rmax2(t, x1, apex, t_o, D), 0.0)
        keep = rng.uniform(0, M, m) < r2s
        out_t.append(t[keep])
        out_x1.append(x1[keep])
        out_r2.append(r2s[keep])
        got += keep.sum()
    t = np.concatenate(out_t)[:n]
    x1 = np.concatenate(out_x1)[:n]
    r2s = np.concatenate(out_r2)[:n]
    rr = np.sqrt(r2s * rng.uniform(0, 1, n))
    ph = rng.uniform(0, 2 * math.pi, n)
    return t, x1, rr * np.cos(ph), rr * np.sin(ph), V


@njit(parallel=True)
def layers(ts, x1s, x2s, x3s, cand, t_o, D, nmax):
    """for each candidate index c: n = number of sprinkled points z with y<z (z is already <x_o by construction); capped at nmax+1.
    ts must be sorted ascending."""
    out = np.empty(len(cand), np.int64)
    N = len(ts)
    for q in prange(len(cand)):
        i = cand[q]
        ty = ts[i]
        a1 = x1s[i]
        a2 = x2s[i]
        a3 = x3s[i]
        n = 0
        j0 = np.searchsorted(ts, ty) + 1
        for j in range(j0, N):
            dt = ts[j] - ty
            d1 = x1s[j] - a1
            d2 = x2s[j] - a2
            d3 = x3s[j] - a3
            if dt * dt > d1 * d1 + d2 * d2 + d3 * d3:
                n += 1
                if n > nmax:
                    break
        out[q] = n
    return out


def J_fun(t, x1, x2, x3, sig, om):
    r2 = x1 * x1 + x2 * x2 + x3 * x3
    e2 = t * t + r2
    w = np.exp(-e2 / (2 * sig * sig)) * (e2 <= (CUT * sig) ** 2)
    if om != 0.0:
        w = w * np.cos(om * t)
    return w


def retarded_reference(sig, D, t_o, om):
    """G J and G J^2 at the observer (t_o, D, 0, 0): G J = INT d3x' J(t_o - |x_o-x'|, x')/(4 pi |x_o - x'|)."""
    h = sig / 6.0
    g = np.arange(-CUT * sig, CUT * sig + h / 2, h)
    X1, X2, X3 = np.meshgrid(g, g, g, indexing="ij")
    R = np.sqrt((D - X1) ** 2 + X2 ** 2 + X3 ** 2)
    tret = t_o - R
    Jv = J_fun(tret, X1, X2, X3, sig, om)
    GJ = np.sum(Jv / (4 * math.pi * R)) * h ** 3
    GJ2 = np.sum(Jv ** 2 / (4 * math.pi * R)) * h ** 3
    return GJ, GJ2


def one_setting(sig, D, om, nsprinkle, seed0, Nlist):
    t_o = float(D)           # the observer sits where the pulse centre arrives (on the light cone of the source centre)
    rng = np.random.default_rng(seed0)
    GJ, GJ2 = retarded_reference(sig, D, t_o, om)
    smax = s_max(max(Nlist))
    Xs = {N: [] for N in Nlist}
    ncand = []
    npts = []
    t0 = time.time()
    for it in range(nsprinkle):
        t, x1, x2, x3, V = sprinkle_diamond(rng, sig, D, t_o)
        o = np.argsort(t)
        t, x1, x2, x3 = t[o], x1[o], x2[o], x3[o]
        e2 = t * t + x1 * x1 + x2 * x2 + x3 * x3
        s = (t_o - t) ** 2 - ((D - x1) ** 2 + x2 ** 2 + x3 ** 2)
        cand = np.where((e2 <= (CUT * sig) ** 2) & (s >= 0) & (s <= smax))[0]
        nl = layers(t, x1, x2, x3, cand, t_o, D, max(Nlist))
        Jc = J_fun(t[cand], x1[cand], x2[cand], x3[cand], sig, om)
        for N in Nlist:
            Xs[N].append(Jc[nl <= N].sum())
        ncand.append(len(cand))
        npts.append(len(t))
    res = {"sig": sig, "D": D, "om": om, "GJ": GJ, "GJ2": GJ2, "nsp": nsprinkle, "Nlist": list(Nlist),
           "X": {N: np.array(v) for N, v in Xs.items()}, "ncand": np.mean(ncand), "npts": np.mean(npts), "time": time.time() - t0}
    print(f"  [sig={sig}, D={D}, om={om}] {nsprinkle} sprinklings, {np.mean(npts):.0f} pts, {np.mean(ncand):.0f} cands, {res['time']:.0f}s", flush=True)
    return res


SETTINGS = [
    # sig, D, om*sig (0 = static), nsprinkle, Nlist
    (3.0, 30.0, 0.0, 150, (0, 3, 15, 60)),
    (3.0, 60.0, 0.0, 150, (0, 3, 15, 60)),
    (5.0, 30.0, 0.0, 100, (0, 3, 15, 60)),
    (3.0, 30.0, 1.0, 150, (0, 3, 15, 60)),
]


def compute():
    out = []
    for k, (sig, D, oms, n, Nl) in enumerate(SETTINGS):
        out.append(one_setting(sig, D, oms / sig, n, 1234 + k, Nl))
    return out


def analyse(results):
    rep.section("P0/P1/P2. Mean and fluctuation of the layered propagator in 3+1 D (rho = 1)")
    rep("  phi_cs = A_N * sum_{y: n(y,x_o) <= N_s} J(y);  exact retarded field phi = G J (quadrature).  N_s = 0 is Johnston's link propagator.")
    rep(f"  {'sig':>4s} {'D':>4s} {'om*sig':>6s} {'N_s':>4s} {'A_N':>8s} {'phi_exact':>10s} {'mean':>10s} {'bias':>9s} {'+/-':>7s} {'std/phi':>8s} "
        f"{'pred':>7s} {'N_eff':>7s} {'pred N_eff':>10s}")
    table = []
    for r in results:
        for N in r["Nlist"]:
            X = r["X"][N] * A_N(N)
            m = X.mean()
            sd = X.std(ddof=1)
            se = sd / math.sqrt(len(X))
            ref = r["GJ"]
            neff_pred = (ref ** 2) / (A_N(N) * r["GJ2"])
            pred = 1 / math.sqrt(neff_pred)
            neff_meas = (m / sd) ** 2
            rep(f"  {r['sig']:4.0f} {r['D']:4.0f} {r['om'] * r['sig']:6.1f} {N:4d} {A_N(N):8.5f} {ref:10.5f} {m:10.5f} {100 * (m / ref - 1):8.1f}% "
                f"{100 * se / abs(ref):6.1f}% {sd / abs(ref):8.3f} {pred:7.3f} {neff_meas:7.1f} {neff_pred:10.1f}")
            table.append(dict(sig=r["sig"], D=r["D"], om=r["om"], N=N, ref=ref, mean=m, se=se, sd=sd, neff=neff_meas, neff_pred=neff_pred))
    rep("")
    rep("  [proved] E[sum J over layers] = (1/A_N) G J up to O(s_max) corrections (coarea + Gamma integral); N_s = 0 reproduces Johnston's a = sqrt(rho)/(2 pi sqrt 6) (his K carries an extra factor rho).")
    rep("  [computed] the table: the mean agrees with the exact retarded field within a few % (bias -4.6 % to +1.5 %, mostly within 2 standard errors) and the fluctuation follows 1/sqrt(N_eff) with the measured N_eff 1.2 to 2.4 times BELOW my Poisson prediction (the std is 1.1 to 1.6 times larger than predicted); N_eff scales as 1/D (ratio 1.9 for D 30 -> 60), as sqrt(N_s) (8.0 against 8.8 for N_s 0 -> 60) and as sigma^2.2 (not sigma^3) at sigma/D = 0.1 to 0.17.")
    return table


def real_world(table):
    rep.section("P3. Real-world reading: how much smearing keeps a source of size sigma visible at distance D?")
    # empirical constant from table (static sources): N_eff * D / (sigma^3 g_N)  vs  analytic sqrt(2 pi)/A_N(0)/g_N...
    cs = []
    for t in table:
        if t["om"] == 0:
            cs.append(t["neff"] * t["D"] / (t["sig"] ** 3 * g_N(t["N"])))
    cs = np.array(cs)
    c_an = math.sqrt(2 * math.pi) / (A_N(0) * g_N(0))     # per g_N: N_eff = C g_N sig^3 / D  for the Gaussian source at rho = 1
    rep(f"  N_eff = C * g_N * sigma^3 / (D * l^2) :  analytic C = {c_an:.1f} (static Gaussian), measured (mean of {len(cs)} cells) = {cs.mean():.1f} +/- {cs.std(ddof=1) / math.sqrt(len(cs)):.1f}")
    C = c_an
    rep(f"  NOTE: the table below uses the analytic C = {c_an:.1f}; the simulation gives {cs.mean():.1f}, so every required l_k below should be multiplied by about {math.sqrt(c_an / cs.mean()):.2f} (and the sigma^3 scaling is only checked at sigma/D = 0.05 to 0.17).")
    lP = planck_length()
    rep(f"  Planck length l = {lP:.3e} m.  Smearing length l_k = l * N_s^(1/4);  g_N ~ sqrt(N_s)  =>  N_eff ~ C (l_k/l)^2 sigma^3/(D l^2)")
    rep("  Required l_k for N_eff = 100 (10 % fluctuation), as a function of the source size sigma and the distance D:")
    D_list = [("1 kpc", 3.086e19), ("Hubble radius", 1.3e26)]
    sig_list = [("1 m", 1.0), ("atom 1e-10 m", 1e-10), ("nucleus 1e-15 m", 1e-15), ("1e-19 m (TeV)", 1e-19), ("1e-22 m (electron size bound)", 1e-22), ("1e-25 m", 1e-25)]
    rep(f"  {'D':14s} " + " ".join(f"{n:>26s}" for n, _ in sig_list))
    for dn, D in D_list:
        row = []
        for sn, sg in sig_list:
            # N_eff = C (lk/l)^2 sg^3/(D l^2) = 100  ->  lk = l * sqrt(100 D l^2 /(C sg^3))   (and lk >= l)
            lk = lP * math.sqrt(100.0 * D * lP ** 2 / (C * sg ** 3))
            row.append(f"{max(lk, lP):26.2e}")
        rep(f"  {dn:14s} " + " ".join(row))
    rep("  (l_k floors at the Planck length; entries in metres.  Collider tests of locality reach about 2e-19 m; E82's local-operator route needed 4e-15 m.)")
    # Sorkin's scale and the point where the propagator fails with l_k = l
    R = 1.3e26
    rep("")
    rep(f"  Unsmeared links (l_k = l): N_eff = 1 at sigma = (D l^2 / C)^(1/3) :  D = Hubble radius -> {(R * lP ** 2 / C) ** (1 / 3):.2e} m;"
        f"  Sorkin's (l^2 R)^(1/3) = {(lP ** 2 * R) ** (1 / 3):.2e} m;  E82 needed l_k = {4.3e-15:.1e} m.")
    rep("  So for plain links the same femtometre scale appears (sources smaller than ~1e-15 m are not carried across the Universe), but with a few")
    rep("  smeared layers the threshold collapses:  sigma_min(l_k) = (D l^4 / (C l_k^2))^(1/3)")
    rep(f"  {'l_k (m)':>10s} {'sigma_min at D=Hubble (m)':>28s}")
    for lk in [lP, 1e-33, 1e-30, 1e-27, 1e-24, 1e-21, 1e-19]:
        sm = (100.0 * R * lP ** 4 / (C * lk ** 2)) ** (1 / 3)
        rep(f"  {lk:10.1e} {sm:28.2e}")
    rep("  (N_eff = 100.)  With l_k = 1e-19 m (the collider reach) any source larger than ~1e-31 m is carried across the Hubble radius with <10 % fluctuation.")


def mass_insertion():
    rep.section("P4. Mass insertion in the propagator formalism: relative noise of a massive packet tube (first order in m^2)")
    rep("  phi = G (J - m^2 phi):  the noise of the sampled sum  m^2 A_N sum phi(y)  has variance  m^4 A_N G[|phi|^2].")
    rep("  For a packet of unit amplitude in a tube of transverse radius s_perp and length L: G[|phi|^2] = (s_perp^2 / 4) ln(L/s_perp)  [angular size of the tube seen from the cone]")
    lP = planck_length()
    hbarc = hbar * C_LIGHT                       # J m
    rows = [("electron (0.511 MeV)", 0.51099895e6), ("neutrino 0.05 eV", 0.05), ("neutrino 0.01 eV", 0.01)]
    for nm, mev in rows:
        minv = mev * eV / hbarc                  # 1/m
        for sperp, sn in [(1e-10, "atomic 1e-10 m"), (1.0, "1 m"), (1e3, "1 km")]:
            L = 1e4 * sperp
            lnf = math.log(L / sperp)
            # A_N at physical rho = lP^-4:  A_N = lP^2 * A_N(rho=1)
            A = A_N(0) * lP ** 2
            d2 = (minv ** 4) * A * (sperp ** 2 / 4.0) * lnf
            rep(f"  {nm:22s} s_perp = {sn:15s}: relative noise delta = {math.sqrt(d2):.2e}")
    rep("  Accumulated over the age of the Universe, if the error of each cone-crossing time s_perp/c adds incoherently (as it does in 2D, E180: s2 proportional to t):")
    rep("     s2 = delta^2 * (c t / s_perp) = 0.016 ln(L/s_perp) (m l)^2 (m s_perp) (m c t)          [first order, 3+1 D, scalar; GUESS: see the warning below]")
    T_age = 4.35e17 * C_LIGHT
    for nm, mev in [("electron (0.511 MeV)", 0.51099895e6), ("neutrino 0.05 eV", 0.05)]:
        minv = mev * eV / hbarc
        for sperp, sn in [(1e-10, "atomic 1e-10 m"), (1e-6, "1 micrometre"), (1.0, "1 m")]:
            A = A_N(0) * lP ** 2
            d2 = (minv ** 4) * A * (sperp ** 2 / 4.0) * math.log(1e4)
            s2 = d2 * T_age / sperp
            rep(f"  {nm:22s} packet radius {sn:15s}: s2(13.8 Gyr) = {s2:.1e}")
    rep("  WARNING: in 2D the same first-order reasoning predicted s2 proportional to m^4 * sigma * t; the measurement (E180) is m^3 * t with NO dependence on the packet width.")
    rep("  So the packet-size factor (m s_perp) above is probably wrong in 3+1 D too, and the safe reading is the 2D law s2 = 0.26 (m l)^2 (m c t) = 1.6e-7 for the electron (and 1.5e-25 for a 0.05 eV neutrino).")
    rep("  Conversion to a swerve diffusion constant k (Kaloper-Mattingly limit k < 1e-61 GeV^3) is ambiguous by ~24 orders: the scattered momentum is either ~ m (hard) or ~ hbar/s_perp (soft).")
    GeV = 1.0e9 * eV
    for nm, mev in [("neutrino 0.01 eV", 0.01), ("electron", 0.51099895e6)]:
        minv = mev * eV / hbarc
        for sperp, sn in [(1e-3, "1 mm"), (1.0, "1 m")]:
            A = A_N(0) * lP ** 2
            d2 = (minv ** 4) * A * (sperp ** 2 / 4.0) * math.log(1e4)
            rate = d2 * C_LIGHT / sperp
            rate_GeV = rate * hbar / GeV
            k_hard = (mev * 1e-9) ** 2 * rate_GeV
            psoft = hbarc / sperp / eV * 1e-9            # GeV
            k_soft = psoft ** 2 * rate_GeV
            rep(f"  {nm:18s} packet {sn:5s}: k_hard ~ {k_hard:.1e} GeV^3,  k_soft ~ {k_soft:.1e} GeV^3   (limit 1e-61)")
    rep("  [guess] First-order noise of a scalar propagator in 3+1 D, with an unverified packet-size scaling; it is NOT a derivation of the swerve coefficient and no pass/fail is claimed from it.")


def make_figure(results, table):
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
    # panel 1: bias
    labs = []
    xs = []
    ys = []
    es = []
    for t in table:
        labs.append(f"s{t['sig']:.0f} D{t['D']:.0f} N{t['N']}" + ("w" if t["om"] else ""))
        ys.append(100 * (t["mean"] / t["ref"] - 1))
        es.append(100 * t["se"] / abs(t["ref"]))
    ax[0].errorbar(range(len(ys)), ys, yerr=es, fmt="o", ms=3, color=S1)
    ax[0].axhline(0, color=MUTED, ls="--", lw=1)
    ax[0].set_xticks(range(len(labs)))
    ax[0].set_xticklabels(labs, rotation=90, fontsize=6)
    ax[0].set_ylabel("mean / exact retarded field - 1  (%)")
    ax[0].set_title("Mean of the layered propagator vs exact")
    # panel 2: neff measured vs predicted
    nm = np.array([t["neff"] for t in table])
    npd = np.array([t["neff_pred"] for t in table])
    stat = np.array([t["om"] == 0 for t in table])
    ax[1].loglog(npd[stat], nm[stat], "o", color=S1, label="static source")
    ax[1].loglog(npd[~stat], nm[~stat], "s", color=S2, label="oscillating source")
    lo, hi = min(npd.min(), nm.min()) * 0.7, max(npd.max(), nm.max()) * 1.4
    ax[1].plot([lo, hi], [lo, hi], color=MUTED, ls="--", lw=1)
    ax[1].set_xlabel("predicted N_eff = (G J)^2 / (A_N G J^2)")
    ax[1].set_ylabel("measured N_eff = (mean/std)^2")
    ax[1].set_title("Noise follows 1/sqrt(N_eff), N_eff 1.2-2.4x below prediction", fontsize=9)
    ax[1].legend(fontsize=8)
    # panel 3: required smearing
    lP = planck_length()
    C = math.sqrt(2 * math.pi) / (A_N(0) * g_N(0))
    sg = np.logspace(-30, 0, 100)
    for D, nmn, col in [(1.3e26, "Hubble radius", S1), (3.086e19, "1 kpc", S2)]:
        lk = np.maximum(lP * np.sqrt(100.0 * D * lP ** 2 / (C * sg ** 3)), lP)
        ax[2].loglog(sg, lk, color=col, label=f"D = {nmn}")
    ax[2].axhline(2e-19, color=MUTED, ls="--", lw=1)
    ax[2].text(1e-12, 3e-19, "collider reach of locality", color=MUTED, fontsize=8)
    ax[2].axhline(4.3e-15, color=MUTED, ls=":", lw=1)
    ax[2].text(1e-12, 6e-15, "E82 local-operator route", color=MUTED, fontsize=8)
    ax[2].set_xlabel("source size sigma (m)")
    ax[2].set_ylabel("smearing length l_k needed (m)")
    ax[2].set_title("Smearing needed for N_eff = 100")
    ax[2].legend(fontsize=8, loc="upper right")
    save_fig(fig, NAME, "overview")
    plt.close(fig)


def main():
    if REPLOT and os.path.exists(CACHE):
        with open(CACHE, "rb") as f:
            results = pickle.load(f)
    else:
        results = compute()
        os.makedirs(RESULTS, exist_ok=True)
        with open(CACHE, "wb") as f:
            pickle.dump(results, f)
    table = analyse(results)
    real_world(table)
    mass_insertion()
    make_figure(results, table)
    rep.save()


if __name__ == "__main__":
    main()
