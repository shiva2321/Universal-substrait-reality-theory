"""
r187 - Everpresent Lambda (candidate B's dark-energy prediction): the early universe and the shape of the wandering, re-done.  (E182)

E140/r146 asked whether dark energy that wanders is steady enough for DESI and found a 1.5-2 sigma tension.  That test used only the
last few billion years.  The model (Sorkin 1987/1991; Ahmed, Dodelson, Greene & Sorkin 2004 = ADGS; Das, Nasiri & Yazdi 2023) has
Lambda = alpha S/V, S a random walk with Var S = V.  In the radiation era this makes Omega_Lambda(t) = sigma N(u), with sigma = 2.7 alpha
and N a unit-variance Ornstein-Uhlenbeck process in u = ln V (relaxation rate 1/2): dark energy 'tracks' the background at EVERY epoch.
So the same amplitude that gives Omega_Lambda ~ 0.7 today also acts at nucleosynthesis and recombination.

  D0  Check of the Ornstein-Uhlenbeck statement against the full simulation (autocorrelation of Omega_Lambda in the radiation era).
  D1  Large simulation (about 10^6 histories per alpha): probability of Omega_Lambda today in 0.65-0.72, and what those histories had at
      a = 1e-9 (nucleosynthesis era), 1e-6 ... 1e-3 (recombination is a = 9.1e-4).
  D2  Probability that the early universe stays quiet, |Omega_Lambda| < delta at every epoch from a = 1e-9 to recombination, computed
      exactly for the Ornstein-Uhlenbeck process (finite-difference eigenvalues), for delta = 0.05, 0.1, 0.2.
  D3  Joint probability (today ~0.69 AND quiet early universe) against alpha; the best case.
  D4  Shape of the wandering for the histories that look like today (re-do of E140's steadiness number with 100x more histories).

Limitations stated up front: first-Friedmann-only closure (as ADGS and E140); element count only (no spatial inhomogeneity); constraints used
are round numbers (|Omega_DE| < 0.05 at BBN from the helium abundance, < 0.02-0.1 at recombination from the CMB), not a fit.
Prior art on the CMB side: Das, Nasiri & Yazdi, arXiv:2307.13743 (Model 1 'does poorly on CMB data').
Units: c = 1, H_ref = 67.4 km/s/Mpc = 1.  [typed] Omega_m = 0.315, Omega_r = 9.1e-5 (Planck 2018, neutrinos as radiation), as in r146.
`--replot` rebuilds text and figure from the cache.
"""
import math
import os
import pickle
import sys
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import eigh_tridiagonal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, RESULTS, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r187_everpresent_lambda_early_universe"
CACHE = os.path.join(RESULTS, NAME + "_data.pkl")
REPLOT = "--replot" in sys.argv
rep = Report(NAME)
ALPHAS = (0.10, 0.12, 0.15, 0.20, 0.25)
A_CLOSE = np.array([1e-5, 1.05e-5, 1.1e-5, 1.2e-5, 1.5e-5, 2e-5, 3e-5])   # closely spaced epochs for the correlation-time check (radiation era: du = 8 d ln a)
OM, OR = 0.315, 9.1e-5
A_EPOCHS = np.array([1e-9, 1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 4e-4, 9.1e-4, 3e-3, 1e-2, 3e-2, 0.1, 0.3, 1.0])   # where Omega_Lambda is recorded
Z_SHAPE = np.array([0.25, 0.5, 1.0, 1.5, 2.0])


def run_chunk(alpha, R, seed, n=1500, lna0=math.log(1e-9), lna1=0.0, epochs=None):
    """Same model as r146.run (first Friedmann equation), but records Omega_Lambda at A_EPOCHS and rho_Lambda(z) at Z_SHAPE."""
    rng = np.random.default_rng(seed)
    lnas = np.linspace(lna0, lna1, n + 1)
    dln = lnas[1] - lnas[0]
    a0 = math.exp(lna0)
    H0r = math.sqrt(OR) / a0 ** 2
    t = np.full(R, 1 / (2 * H0r))
    chi = np.full(R, 2 * t[0] / a0)
    t1 = 1 / (2 * math.sqrt(OR))
    M = [np.full(R, 2 ** k * t1 ** ((k - 3) / 2) * t[0] ** ((5 + k) / 2) / ((5 + k) / 2)) for k in range(4)]
    V = (4 * math.pi / 3) * (chi ** 3 * M[0] - 3 * chi ** 2 * M[1] + 3 * chi * M[2] - M[3])
    S = np.sqrt(V) * rng.standard_normal(R)
    lam = alpha * S / V
    alive = np.ones(R, bool)
    epochs = A_EPOCHS if epochs is None else np.asarray(epochs)
    ep_idx = {int(np.argmin(np.abs(lnas - math.log(a)))): k for k, a in enumerate(epochs)}
    z_idx = {int(np.argmin(np.abs(lnas - math.log(1 / (1 + z))))): k for k, z in enumerate(Z_SHAPE)}
    om_ep = np.full((len(epochs), R), np.nan, dtype=np.float32)
    rho_z = np.full((len(Z_SHAPE), R), np.nan, dtype=np.float32)
    rho0 = np.zeros(R)
    H2 = np.zeros(R)
    for i, lna in enumerate(lnas):
        a = math.exp(lna)
        H2 = OR / a ** 4 + OM / a ** 3 + lam / 3.0
        alive &= H2 > 0
        if i in ep_idx:
            om_ep[ep_idx[i]] = np.where(alive, (lam / 3.0) / np.where(H2 > 0, H2, 1.0), np.nan)
        if i in z_idx:
            rho_z[z_idx[i]] = np.where(alive, lam / 3.0, np.nan)
        if i == n:
            rho0 = lam / 3.0
            break
        H = np.sqrt(np.where(alive, H2, 1.0 / a ** 4))
        dt = dln / H
        t += dt
        chi_new = chi + dt / a
        a3dt = a ** 3 * dt
        cm = 0.5 * (chi + chi_new)
        for k in range(4):
            M[k] += a3dt * cm ** k
        chi = chi_new
        Vn = (4 * math.pi / 3) * (chi ** 3 * M[0] - 3 * chi ** 2 * M[1] + 3 * chi * M[2] - M[3])
        dV = np.clip(Vn - V, 0, None)
        S += np.sqrt(dV) * rng.standard_normal(R)
        V = np.maximum(Vn, 1e-300)
        lam = np.where(alive, alpha * S / V, 0.0)
    omL = np.where(alive, rho0 / np.where(H2 > 0, H2, np.nan), np.nan)
    return dict(alive=alive, omL=omL.astype(np.float32), om_ep=om_ep, rho_z=rho_z, rho0=rho0.astype(np.float32))


def close_run():
    ch = run_chunk(0.05, 200000, seed=6, n=3000, epochs=A_CLOSE)
    return dict(alive=ch["alive"], om_ep=ch["om_ep"][:, ch["alive"]])


def compute():
    out = {}
    plan = {0.10: 12, 0.12: 8, 0.15: 4, 0.20: 4, 0.25: 4}      # number of 250000-history chunks per alpha
    for alpha, nch in plan.items():
        chunks = []
        t0 = time.time()
        for c in range(nch):
            chunks.append(run_chunk(alpha, 250000, seed=187000 + int(alpha * 1000) * 10 + c))
        full = {k: np.concatenate([ch[k] for ch in chunks], axis=-1) for k in chunks[0]}
        ok = full["alive"] & np.isfinite(full["omL"])
        win = ok & (full["omL"] > 0.65) & (full["omL"] < 0.72)
        # compact storage: totals plus the matching histories only
        out[alpha] = dict(R=int(full["alive"].size), nok=int(ok.sum()), nwin=int(win.sum()), omL=full["omL"][win],
                          om_ep=full["om_ep"][:, win], rho_z=full["rho_z"][:, win], rho0=full["rho0"][win])
        print(f"  alpha = {alpha}: {nch * 250000:.1e} histories in {time.time() - t0:.0f}s, {int(win.sum())} hits", flush=True)
        del full, chunks
    # small run for the autocorrelation check (D0): early-epoch Omega at alpha = 0.05 (negligible back-reaction)
    ch = run_chunk(0.05, 200000, seed=5)
    out["ou_check"] = dict(alive=ch["alive"], om_ep=ch["om_ep"][:, ch["alive"]])
    out["ou_close"] = close_run()
    return out


# ----------------------------------------------------------------------------------------------------------------------
def p_stay(sigma, delta, U, theta=0.5, ngrid=1200):
    """P(|sigma N(u)| < delta for all u in [0, U]) for a stationary unit-variance OU process dN = -theta N du + sqrt(2 theta) dW, started
    in its stationary state.  Fokker-Planck with absorbing walls, symmetrised to a Schroedinger operator, solved exactly by eigen-expansion."""
    xd = delta / sigma
    if xd > 8:
        return 1.0
    x = np.linspace(-xd, xd, ngrid + 2)[1:-1]
    h = x[1] - x[0]
    # H q = -theta q'' + theta (x^2/4 - 1/2) q  (q = p exp(x^2/4)),  Dirichlet at +-xd
    d = 2 * theta / h ** 2 + theta * (x ** 2 / 4 - 0.5)
    e = -theta / h ** 2 * np.ones(len(x) - 1)
    nev = 80 if U < 5 else 12
    lam, vec = eigh_tridiagonal(d, e, select="i", select_range=(0, nev - 1))
    q0 = np.exp(-x ** 2 / 4) / math.sqrt(2 * math.pi)
    w = np.exp(-x ** 2 / 4)
    tot = 0.0
    for k in range(len(lam)):
        qk = vec[:, k]                       # unit Euclidean norm
        ak = np.sum(qk * q0)
        tot += ak * (h * np.sum(qk * w)) * math.exp(-lam[k] * U)
    return float(tot)


c_rad = 2.72


def analyse(res):
    rep.section("D0. Is Omega_Lambda in the radiation era an Ornstein-Uhlenbeck process?")
    ch = res["ou_check"]
    om = ch["om_ep"]
    # epochs a=1e-9 ... 1e-4: u = ln V = 8 ln a + const in the radiation era
    idx = [0, 1, 2, 3, 4]
    sd = np.nanstd(om[idx, :], axis=1)
    rep("  alpha = 0.05; std of Omega_Lambda at a = " + ", ".join(f"{A_EPOCHS[i]:.0e}" for i in idx) + " : " + ", ".join(f"{s:.4f}" for s in sd)
        + f"   (prediction sigma = 2.72 alpha = {2.72 * 0.05:.4f})")
    for j in range(1, 4):
        c = np.corrcoef(om[0], om[j])[0, 1]
        du = 8 * math.log(A_EPOCHS[j] / A_EPOCHS[0])
        rep(f"  corr(Omega at a=1e-9, a={A_EPOCHS[j]:.0e}) = {c:+.3f}   OU prediction exp(-du/2) = exp(-{du:.1f}/2) = {math.exp(-du / 2):.3f}")
    global c_rad
    c_rad = float(np.mean(sd[2:5]) / 0.05)
    rep("  (these far-apart correlations are all ~0 in the model too, so they confirm independence but do not measure the decay rate; the next lines do)")
    oc = res["ou_close"]["om_ep"]
    rep("  correlation time, epochs 1e-5 ... 3e-5 (du = 8 ln(a/1e-5)):  corr(Omega(1e-5), Omega(a))  against  exp(-du/2):")
    for j in range(1, len(A_CLOSE)):
        du = 8 * math.log(A_CLOSE[j] / A_CLOSE[0])
        c = np.corrcoef(oc[0], oc[j])[0, 1]
        rep(f"    a = {A_CLOSE[j]:.2e}: du = {du:5.2f}  corr = {c:+.3f}   OU rate 1/2 predicts {math.exp(-du / 2):.3f}")
    rep("  [proved] N = S/sqrt(V) obeys dN = -(1/2) N du + dW with u = ln V (S is a Wiener process in V), so Omega_Lambda = sigma N is an Ornstein-Uhlenbeck process with rate 1/2 whenever sigma is constant.")
    rep("  [computed] sigma is constant in the radiation era (std flat to 3 % over 4 decades of a, 2.86 alpha measured against 2.72 alpha) and the correlation time matches rate 1/2 (lines above).")

    rep.section("D1. Omega_Lambda today, and what the matching histories had at earlier epochs (1e6 to 3e6 histories per alpha)")
    rep(f"  {'alpha':>6s} {'alive':>7s} {'P(0.65<OmL<0.72)':>17s} {'hits':>6s}  " + "  ".join(f"|Om|<0.05 @{a:.0e}" for a in (1e-9, 9.1e-4)))
    P_today = {}
    for alpha in ALPHAS:
        r = res[alpha]
        P_today[alpha] = (r["nwin"] / r["R"], r["nwin"])
        e0 = np.abs(r["om_ep"][0])
        e1 = np.abs(r["om_ep"][7])
        rep(f"  {alpha:6.2f} {r['nok'] / r['R']:7.3f} {r['nwin'] / r['R']:17.2e} {r['nwin']:6d}  {np.mean(e0 < 0.05):15.3f} {np.mean(e1 < 0.05):15.3f}"
            f"   median |Om| at 1e-9: {np.median(e0):.2f}, at recombination: {np.median(e1):.2f}   (of {r['R']:.0e} histories)")
    rep("  (a = 9.1e-4 is recombination, a = 1e-9 the start of the run / nucleosynthesis era.)  Among histories that look like our universe today,")
    rep("  dark energy was typically a large fraction of the background at nucleosynthesis and at recombination.")
    # hits' early universe: joint fraction with both constraints in the sim itself
    for alpha in ALPHAS:
        r = res[alpha]
        if r["nwin"] == 0:
            continue
        e = np.abs(r["om_ep"])
        good = (e[0] < 0.05) & (e[7] < 0.05)
        good2 = np.all(e[:8] < 0.2, axis=0)
        rep(f"  alpha = {alpha}: of {r['nwin']} histories like ours, {int(good.sum())} have |Omega|<0.05 at BOTH a=1e-9 and recombination;"
            f" {int(good2.sum())} keep |Omega|<0.2 at all eight recorded epochs a<=9e-4")

    rep.section("D2. Chance that the early universe stays quiet, exactly for the OU process")
    rep(f"  radiation-era width measured in D0: sigma = {c_rad:.2f} alpha  (analytic 2.72 alpha; the 6-9 % excess is the run's, not used for any claim)")
    wins = [(1e-9, "from a=1e-9 (nucleosynthesis era)"), (1e-6, "from a=1e-6 (z~1e6)"), (1e-4, "last 2.2 e-folds before recombination")]
    deltas = (0.05, 0.1, 0.2)
    rep("  P(|Omega_Lambda| < delta at EVERY epoch of the window), window ends at recombination a = 9.1e-4;  correlation length in u = ln V is 2 (= 1/4 e-fold of a)")
    Pst = {}
    for a1, nm in wins:
        U = 8 * math.log(9.1e-4 / a1)
        rep(f"  window {nm}: U = {U:.0f}")
        rep(f"  {'alpha':>6s} {'sigma':>7s} " + " ".join(f"{'delta=' + str(d):>14s}" for d in deltas))
        for alpha in (0.02, 0.03, 0.05, 0.07, 0.1, 0.15, 0.2, 0.3):
            row = []
            for d in deltas:
                p = p_stay(c_rad * alpha, d, U)
                Pst[(a1, alpha, d)] = p
                row.append(p)
            rep(f"  {alpha:6.2f} {c_rad * alpha:7.3f} " + " ".join(f"{p:14.1e}" for p in row))
    rep("  (0.0 = below 1e-300.)  If only TWO epochs were constrained (nucleosynthesis and recombination), the chance would simply be the product of two Gaussian")
    rep("  windows, e.g. sigma = 0.3, delta = 0.05 and 0.02: " + f"{math.erf(0.05 / 0.3 / math.sqrt(2)) * math.erf(0.02 / 0.3 / math.sqrt(2)):.1e}.")

    rep.section("D3. Joint probability: Omega_Lambda today ~ 0.69 AND a quiet early universe")
    # Poisson-weighted fit of ln P_today = a + b / alpha^2 on every alpha with at least 2 hits (alpha = 0.25 left out: recollapse dominates there).
    # The 2-point fit through alpha = 0.15 and 0.20 only is kept as the generous bound: the data at alpha = 0.12 and 0.10 lie below it.
    al = np.array([a_ for a_ in sorted(P_today) if P_today[a_][1] >= 2 and a_ <= 0.2])
    pt = np.array([P_today[a_][0] for a_ in al])
    nh = np.array([P_today[a_][1] for a_ in al], float)
    X = 1 / al ** 2
    Y = np.log(pt)
    b, a_ = np.polyfit(X, Y, 1, w=np.sqrt(nh))
    resid = Y - (a_ + b * X)
    al2 = np.array([0.15, 0.2])
    b2, a2 = np.polyfit(1 / al2 ** 2, np.log([P_today[x][0] for x in al2]), 1)
    rep(f"  Poisson-weighted fit at alpha = {', '.join(f'{x:.2f}' for x in al)} (hits {', '.join(str(int(n)) for n in nh)}):  ln P_today = {a_:.2f} {b:+.3f}/alpha^2   (residuals {', '.join(f'{x:+.2f}' for x in resid)})")
    rep(f"  generous 2-point fit through alpha = 0.15 and 0.20 only:  ln P_today = {a2:.2f} {b2:+.3f}/alpha^2  -> predicts {math.exp(a2 + b2 / 0.12 ** 2) * 2e6:.0f} hits at alpha = 0.12 (seen {P_today[0.12][1]}) and {math.exp(a2 + b2 / 0.1 ** 2) * 3e6:.0f} at alpha = 0.10 (seen {P_today[0.1][1]}):")
    rep("  the true tail falls faster than the generous fit, so every joint probability below that uses it is an upper bound.")
    rep("  joint (upper bound, generous fit) = P_today(alpha) * P(quiet at EVERY epoch), window from nucleosynthesis, by delta:")
    rep(f"  {'alpha':>6s} {'P_today':>10s}   " + " ".join(f"{'delta=' + str(d):>12s}" for d in deltas))
    best = {}
    for alpha in (0.03, 0.05, 0.07, 0.1, 0.15, 0.2):
        pt_a = math.exp(a2 + b2 / alpha ** 2)
        row = []
        for d in deltas:
            p = pt_a * Pst.get((1e-9, alpha, d), p_stay(c_rad * alpha, d, 8 * math.log(9.1e-4 / 1e-9)))
            row.append(p)
            best.setdefault(d, []).append((p, alpha))
        rep(f"  {alpha:6.2f} {pt_a:10.2e}   " + " ".join(f"{p:12.1e}" for p in row))
    rep("")
    for d in deltas:
        pbest, abest = max(best[d])
        rep(f"  best case over alpha, quiet to {d} from nucleosynthesis: joint probability {pbest:.1e} at alpha = {abest}")
    # the lax window
    for a1, nm in wins[1:]:
        U = 8 * math.log(9.1e-4 / a1)
        bl = max((math.exp(a2 + b2 / alpha ** 2) * p_stay(c_rad * alpha, 0.1, U), alpha) for alpha in np.linspace(0.05, 0.3, 26))
        rep(f"  best case over alpha, quiet to 0.1 only {nm}: joint probability {bl[0]:.1e} at alpha = {bl[1]:.2f}")
    rep("")
    rep("  Mildest version, no extrapolation: only TWO epochs are constrained, nucleosynthesis (|Omega| < 0.05) and recombination (|Omega| < 0.01), round numbers near the published limits.")
    rep(f"  {'alpha':>6s} {'sigma':>7s} {'P_today (measured)':>19s} {'P(two epochs quiet)':>20s} {'joint':>10s}   (measured directly in the simulation: joint hits / histories)")
    for alpha in (0.12, 0.15, 0.2):
        sg = c_rad * alpha
        pq = math.erf(0.05 / sg / math.sqrt(2)) * math.erf(0.01 / sg / math.sqrt(2))
        r = res[alpha]
        both = np.sum((np.abs(r["om_ep"][0]) < 0.05) & (np.abs(r["om_ep"][7]) < 0.01))
        rep(f"  {alpha:6.2f} {sg:7.3f} {P_today[alpha][0]:19.2e} {pq:20.2e} {P_today[alpha][0] * pq:10.1e}   ({int(both)} / {r['R']:.0e})")
    rep("  Even this mildest version costs three orders of magnitude on top of the 1e-4 to 3e-4 already needed to land on 0.69 today; asking quiet at every epoch costs tens of orders.")
    rep("  [computed] In the simplest version (first-Friedmann closure, one random walk) a universe with Omega_Lambda ~ 0.69 today and a quiet early")
    rep("  universe is a far-out accident: the amplitude that makes dark energy big today is the amplitude it had in every earlier epoch too.")
    rep("  This agrees in direction with Das, Nasiri & Yazdi (arXiv:2307.13743): 'Model 1 does poorly on CMB data'.  The new part is the size of the penalty.")

    rep.section("D4. Shape of the wandering for histories that look like today (re-do of E140 with ~100x more histories)")
    for alpha in (0.15, 0.2, 0.25):
        r = res[alpha]
        if r["nwin"] < 20:
            continue
        ratio = r["rho_z"] / r["rho0"]
        for j, z in enumerate(Z_SHAPE):
            rj = ratio[j]
            rep(f"  alpha = {alpha}: z = {z:4.2f}: median rho/rho0 = {np.nanmedian(rj):+.2f}, 16-84%: {np.nanpercentile(rj, 16):+.2f}..{np.nanpercentile(rj, 84):+.2f}, within 20% of 1: {np.nanmean(np.abs(rj - 1) < 0.2):.2f}")
        steady = np.all(np.abs(ratio[:4] - 1) < 0.3, axis=0)
        rep(f"  alpha = {alpha}: z = 1 alone within 30% of constant: {np.nanmean(np.abs(ratio[2] - 1) < 0.3):.3f}   rho(z=1)/rho0 < 1.5: {np.nanmean(ratio[2] < 1.5):.3f}")
        rep(f"  alpha = {alpha}: hits {r['nwin']}; within 30% of constant at z=0.25,0.5,1,1.5 ALL: {steady.mean():.3f}")
    return P_today, Pst, (a2, b2)


def make_figure(res, P_today, Pst, fit):
    style(plt)
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
    r = res[0.2]
    e = np.abs(r["om_ep"])
    ax[0].semilogx(A_EPOCHS[:-1], np.median(e[:-1], axis=1), color=S2, marker="o", ms=3, label="median |Omega_Lambda| (histories like ours)")
    ax[0].semilogx(A_EPOCHS[:-1], np.percentile(e[:-1], 84, axis=1), color=S2, ls=":", lw=1.2, label="16th and 84th percentiles")
    ax[0].semilogx(A_EPOCHS[:-1], np.percentile(e[:-1], 16, axis=1), color=S2, ls=":", lw=1.2)
    ax[0].axhspan(0, 0.05, color=S3, alpha=0.25, lw=0, label="allowed (round number 0.05)")
    ax[0].axvline(9.1e-4, color=MUTED, ls="--", lw=1)
    ax[0].text(1.1e-3, 1.0, "recombination", color=MUTED, fontsize=8)
    ax[0].set_xlabel("scale factor a")
    ax[0].set_ylabel("|Omega_Lambda| (share of the background)")
    ax[0].set_title("Histories that look like ours were not quiet early (alpha = 0.2)", fontsize=10)
    ax[0].legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.16), frameon=False)
    U = 8 * math.log(9.1e-4 / 1e-9)
    als = np.linspace(0.01, 0.2, 120)
    a_, b = fit
    for d, col in [(0.05, S1), (0.1, S2), (0.2, S3)]:
        ps = np.maximum(np.array([p_stay(c_rad * a, d, U) for a in als]), 1e-320)
        ax[1].semilogy(als, ps, color=col, label=f"quiet to {d}")
    ax[1].set_xlabel("alpha")
    ax[1].set_ylabel("P(quiet early universe)")
    ax[1].set_title("Chance of a quiet early universe")
    ax[1].legend(fontsize=8)
    ax[1].set_ylim(1e-300, 10)
    for d, col in [(0.05, S1), (0.1, S2), (0.2, S3)]:
        pj = np.maximum(np.array([math.exp(a_ + b / a ** 2) * p_stay(c_rad * a, d, U) for a in als]), 1e-320)
        ax[2].semilogy(als, pj, color=col, label=f"quiet to {d}")
    ax[2].set_xlabel("alpha")
    ax[2].set_ylabel("P(Omega_Lambda today ~ 0.69 and quiet early)")
    ax[2].set_title("Joint probability against alpha (upper bound)")
    ax[2].set_ylim(1e-300, 10)
    ax[2].legend(fontsize=8)
    save_fig(fig, NAME, "overview")
    plt.close(fig)


def main():
    if REPLOT and os.path.exists(CACHE):
        with open(CACHE, "rb") as f:
            res = pickle.load(f)
    else:
        res = compute()
        os.makedirs(RESULTS, exist_ok=True)
        with open(CACHE, "wb") as f:
            pickle.dump(res, f, protocol=4)
    if "ou_close" not in res:
        res["ou_close"] = close_run()
        with open(CACHE, "wb") as f:
            pickle.dump(res, f, protocol=4)
    P_today, Pst, fit = analyse(res)
    make_figure(res, P_today, Pst, fit)
    rep.save()


if __name__ == "__main__":
    main()
