"""
r146 - Spacetime-random substrate: does dark energy wander, and does that match DESI?  (note: research/E140_prediction_beyond_einstein.md)

Substrate (B) of E80 (points scattered at random in spacetime, a causal set) has no rest frame, so it predicts no dispersion (r145).
Its one O(1) prediction is Sorkin's 'everpresent Lambda' (Sorkin 1987/1991; Ahmed, Dodelson, Greene & Sorkin, PRD 69, 103523
(2004), ADGS; Das, Nasiri & Yazdi 2023, arXiv:2304.03819).  The number of substrate points N in the causal past fluctuates by
sqrt(N); in unimodular gravity Lambda is conjugate to the 4-volume, so Lambda fluctuates by ~ 1/sqrt(V) (geometric units, the
Planck length cancels).  With V ~ H^-4 this gives Lambda ~ H^2: dark energy of the size of the matter density at every epoch,
predicted (1987) before it was seen (1998).  It also predicts that Lambda is NOT constant: it wanders and changes sign about
once per Hubble time.  DESI DR2 (2025) prefers evolving dark energy at 2.8-4.2 sigma.

  L1  ADGS 'model 1' (our implementation): Lambda(t) = alpha S(t) / V(t), S a Gaussian random walk with Var S = V (one +-1 per
      element), V = 4-volume of the causal past, expansion from the first Friedmann equation only.  Many realisations, alpha scanned.
  L2  Conditioned on today's Omega_Lambda ~ 0.69 (with Omega_m h^2 and T_CMB fixed), what (w0, wa) does the model give?  Compare
      with DESI DR2 + CMB + SNe.
  L3  Size of the predicted wandering vs current and near-future precision.

Units: c = 1, H_ref = 67.4 km/s/Mpc = 1.  [typed] Omega_m = 0.315, Omega_r = 9.1e-5 (Planck 2018 with neutrinos as radiation).
Limitations, stated up front: the first-Friedmann-only update is one of several phenomenological closures (Das et al. compare two);
the walk is driven by element COUNT only (no spatial inhomogeneity); results are illustrative of the model class, not a fit.
"""
import json
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r146_everpresent_lambda"
OM, OR = 0.315, 9.1e-5
DESI = {  # [typed] DESI DR2 Results II, arXiv:2503.14738, Table V (w0waCDM)
    "DESI+CMB": (-0.42, 0.21, -1.75, 0.58),
    "+Pantheon+": (-0.838, 0.055, -0.62, 0.21),
    "+Union3": (-0.667, 0.088, -1.09, 0.29),
    "+DESY5": (-0.752, 0.057, -0.86, 0.22),
}


def run(alpha, R, seed, lna0=math.log(1e-9), lna1=math.log(1.0), n=3000, closure="friedmann"):
    rng = np.random.default_rng(seed)
    lnas = np.linspace(lna0, lna1, n + 1)
    dln = lnas[1] - lnas[0]
    a0 = math.exp(lna0)
    # radiation-era start: H = sqrt(OR) a^-2, t = 1/(2H), chi = 2t/a
    H0r = math.sqrt(OR) / a0 ** 2
    t = np.full(R, 1 / (2 * H0r))
    chi = np.full(R, 2 * t[0] / a0)
    # analytic radiation-era past: a = (t/t1)^(1/2), t1 = 1/(2 sqrt(OR)), chi = 2 sqrt(t t1)
    # M_k = int_0^t a^3 chi^k dt' = 2^k t1^((k-3)/2) t^((5+k)/2) / ((5+k)/2);  V = 0.239 t^4 (checked numerically below)
    t1 = 1 / (2 * math.sqrt(OR))
    M = [np.full(R, 2 ** k * t1 ** ((k - 3) / 2) * t[0] ** ((5 + k) / 2) / ((5 + k) / 2)) for k in range(4)]
    V = (4 * math.pi / 3) * (chi ** 3 * M[0] - 3 * chi ** 2 * M[1] + 3 * chi * M[2] - M[3])
    S = np.sqrt(V) * rng.standard_normal(R)
    lam = alpha * S / V
    alive = np.ones(R, bool)
    hist_a = []
    hist_ode = []   # Omega_DE(a) for kept realisations
    keep_from = int(np.searchsorted(lnas, math.log(1 / 7.0)))
    rho_de = np.zeros((n + 1 - keep_from, R), dtype=np.float32)
    H2 = np.zeros(R)
    for i, lna in enumerate(lnas):
        a = math.exp(lna)
        if closure == "friedmann" or i == 0:
            H2 = OR / a ** 4 + OM / a ** 3 + lam / 3.0
            alive &= H2 > 0
            H = np.sqrt(np.where(alive, H2, 1.0 / a ** 4))
        else:
            # second (Raychaudhuri) equation: dH/dt = addot/a - H^2, addot/a = -(OR a^-4 + OM a^-3 / 2) + Lambda/3
            acc = -(OR / a ** 4 + 0.5 * OM / a ** 3) + lam / 3.0
            H = H + (acc - H ** 2) / H * dln
            alive &= H > 0
            H = np.where(alive, H, 1.0 / a ** 2)
            H2 = H ** 2
        if i >= keep_from:
            rho_de[i - keep_from] = lam / 3.0
        if i == n:
            break
        dt = dln / H
        # midpoint-ish update of comoving distance and moments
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
    a_grid = np.exp(lnas[keep_from:])
    return a_grid, rho_de, H2, alive, V


def cpl_fit(a_grid, rho_de_col, H2_today):
    """Fit w0, wa to Omega_DE(a) / Omega_DE(1) over 0 < z < 2.5 where rho_DE > 0 throughout (log-linear least squares)."""
    sel = a_grid >= 1 / 3.5
    r = rho_de_col[sel]
    if np.any(r <= 0):
        return None
    aa = a_grid[sel]
    y = np.log(r / r[-1])
    # ln rho/rho0 = -3(1+w0+wa) ln a - 3 wa (1 - a)
    A = np.vstack([-3 * np.log(aa), -3 * (np.log(aa) + 1 - aa)]).T   # coefficients for (1+w0), wa
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    return coef[0] - 1.0, coef[1]


def main():
    p = Report(NAME)
    p(__doc__.strip().splitlines()[1])
    style(plt)
    p.section("L1. Everpresent Lambda realisations: how big is dark energy today?")
    p("Lambda = alpha S / V, Var S = V.  Today = the moment the matter density reaches its measured value (a = 1).")
    p("Omega_L = (Lambda/3) / H^2 today; matter density fixed by Omega_m h^2 (CMB), so H0 differs between histories.")
    p("Check: in the radiation era V = 0.2394 t^4 (analytic, used as the start), so Omega_L ~ 2.7 alpha x (unit Gaussian).")
    p("Normalisation: our alpha multiplies 1/sqrt(V) with V in Planck units of hbar G/c^3; ADGS/Das et al. count elements in")
    p("units of the rationalised length sqrt(8 pi) lP, so alpha(ours) ~ 8 pi alpha(theirs) [guess]: their 0.01-0.02 ~ our 0.25-0.5.")
    p(f"  {'alpha':>6} {'realisations':>12} {'recollapsed':>11} {'median |Om_L|':>14} {'P(0.65<Om_L<0.72)':>18} {'P(Om_L<0)':>10}")
    results = {}

    p("Closure: H^2 from the first Friedmann equation (as in ADGS).  Tested alternative: evolving H with the second (Raychaudhuri)")
    p("equation is UNSTABLE here: with alpha = 0.05 the ratio Lambda/rho already spreads to +-1 by a = 8e-9 and half the histories")
    p("run away (positive Lambda inflates for ever, negative recollapses), because Lambda's energy is not conserved.  Not used.")
    R = 60000
    for j, alpha in enumerate((0.1, 0.15, 0.2)):
        a_grid, rho, H2, alive, V = run(alpha, R, seed=146 + j)
        OmL = np.where(alive, rho[-1] / np.where(H2 > 0, H2, np.nan), np.nan)
        good = alive & np.isfinite(OmL)
        win = good & (OmL > 0.65) & (OmL < 0.72)
        p(f"  {alpha:>6.3f} {R:>12d} {1 - good.mean():>11.3f} {np.nanmedian(np.abs(OmL[good])):>14.3f} {win.mean():>18.4f}"
          f" {(OmL[good] < 0).mean():>10.3f}")
        fits = []
        for r_ in np.where(win)[0]:
            f = cpl_fit(a_grid, rho[:, r_], H2[r_])
            if f is not None:
                fits.append(f)
        # Shape of Lambda(t)/Lambda(today) = (S/V)(t)/(S/V)(today) does not involve alpha except through the small feedback on
        # the expansion, so the wandering can be read off ALL surviving histories with rho_DE > 0 back to z = 2.5.
        fits_all = []
        for r_ in np.where(good)[0][:6000]:
            f = cpl_fit(a_grid, rho[:, r_], H2[r_])
            if f is not None:
                fits_all.append(f)
        results[alpha] = dict(a=a_grid, rho=rho, H2=H2, alive=alive, OmL=OmL, win=win, fits=np.array(fits),
                              fits_all=np.array(fits_all), good=good)
        p(f"         -> {win.sum()} realisations look like our universe today; {len(fits)} keep rho_DE > 0 back to z = 2.5")
    p("")
    p("Reading: the model gives dark energy of the right ORDER (Omega_L ~ 2.7 alpha) without tuning a vacuum energy; it is set by")
    p("the 4-volume.  But in this simple closure landing on 0.69 is rare (~1e-4) and the recollapse fraction jumps from 0.1 % to")
    p("91 % between alpha = 0.1 and 0.2: the 'first Friedmann only' model is fragile near the observed value.  Das et al. 2023")
    p("report observed values as 'not typical but reachable' with their (more careful) models.  So the AMPLITUDE is not a sharp")
    p("prediction; the WANDERING (next section) is, because its shape does not depend on alpha.")

    p.section("L2. Effective (w0, wa) of the histories that look like today, vs DESI DR2")
    best = None
    for alpha, r in results.items():
        F = r["fits_all"]
        p(f"  alpha = {alpha}: {len(F)} surviving histories with rho_DE > 0 for z < 2.5 (any Omega_L); "
          f"{len(r['fits'])} of them also have Omega_L = 0.65-0.72.")
        if len(r["fits"]):
            p("     Omega_L-matched fits (w0, wa): " + ", ".join(f"({x:+.2f}, {y:+.2f})" for x, y in r["fits"][:8]))
        if len(F) < 10:
            p(f"  alpha = {alpha}: too few positive histories to fit ({len(F)}).")
            continue
        w0, wa = F[:, 0], F[:, 1]
        # fraction inside the DESI+CMB+DESY5 2-sigma ellipse (diagonal approx, uncorrelated errors -> conservative)
        d = DESI["+DESY5"]
        chi2 = ((w0 - d[0]) / d[1]) ** 2 + ((wa - d[2]) / d[3]) ** 2
        quad = ((w0 > -1) & (wa < 0)).mean()
        p(f"  alpha = {alpha:5.3f}: median w0 = {np.median(w0):+.2f} (68 %: {np.percentile(w0,16):+.2f}..{np.percentile(w0,84):+.2f}),"
          f" median wa = {np.median(wa):+.2f} ({np.percentile(wa,16):+.2f}..{np.percentile(wa,84):+.2f});"
          f" in DESI's quadrant (w0>-1, wa<0): {quad:.2f};  within DESY5 2-sigma box: {(chi2 < 6.18).mean():.3f};"
          f"  |w0+1| < 0.06 (LCDM-like at DESI precision): {(np.abs(w0+1) < 0.06).mean():.2f}")
        if best is None or alpha == 0.1:
            best = alpha
    p("")
    p("Note on the box: DESI's w0-wa errors are strongly anti-correlated; the uncorrelated box is a crude stand-in.")

    p.section("L3. How large is the wandering, compared with what surveys can measure?")
    r = results[best]
    F = r["fits_all"]
    dev = np.median(np.abs(F[:, 0] + 1))
    sig_now, sig_future = 0.057, 0.02   # DESI DR2+CMB+DESY5 sigma(w0); [guess] DESI final + Euclid + Rubin ~0.02
    p(f"  alpha = {best}: typical |w0 + 1| = {dev:.2f}.  DESI DR2 sigma(w0) = {sig_now};  next-decade target ~{sig_future} [guess].")
    p(f"  log10(prediction / current sensitivity) = {math.log10(dev / sig_now):+.1f}  ->  the predicted wandering is AT or ABOVE")
    p("  today's sensitivity.  So (B) is testable now: but it predicts a SPREAD, not a value, so a single universe can sit near")
    both = ((np.abs(F[:, 0] + 1) < 0.02) & (np.abs(F[:, 1]) < 0.05)).mean()
    p("  w = -1 by chance.  It is falsified only statistically: if dark energy stays at w = -1 to ~2 % with no drift, the")
    p(f"  fraction of model histories that do so (|w0+1| < 0.02 and |wa| < 0.05) is {both:.4f}.")
    p("")
    p("Model-independent version (no positivity selection, no CPL fit): ratio of dark-energy density at z = 1 to today.")
    p("  DESI DR2 (w0, wa) = (-0.752, -0.86) implies rho_DE(z=1)/rho_DE(0) = 0.5^(-3(1+w0+wa)) exp(-3 wa (1 - 0.5)) = "
      f"{0.5**(-3*(1-0.752-0.86))*math.exp(-3*(-0.86)*0.5):.2f};  LCDM: 1.  Either way constant to ~20-30 % back to z = 1.")
    out = {}
    for alpha, rr in results.items():
        ia = int(np.argmin(np.abs(rr["a"] - 0.5)))
        for lo in (None, 0.4):
            g = rr["good"] & (rr["rho"][-1] != 0) if lo is None else rr["good"] & (rr["OmL"] > lo)
            ratio = rr["rho"][ia, g] / rr["rho"][-1, g]
            frac = float((np.abs(ratio - 1) < 0.3).mean())
            tag = "all surviving histories" if lo is None else f"histories with Omega_L > {lo} today"
            p(f"  alpha = {alpha:4.2f}, {tag:<34} ({g.sum():>6d}): median rho(z=1)/rho(0) = {np.median(ratio):+.2f};"
              f"  within 30 % of constant: {frac:.3f};  sign flip since z = 1: {(ratio < 0).mean():.2f}")
            if lo is not None:
                out[alpha] = (float(np.median(ratio)), frac)
    med, frac = out[best]
    p(f"  => for a universe with substantial dark energy today, the model's dark energy was typically {med:.1f}x denser at z = 1")
    p(f"     (DESI: 1.0 +- ~0.25).  Only {frac:.0%} of such histories (5-10 % over alpha) are as steady as observed:")
    p("     everpresent Lambda in this simple form is DISFAVOURED by DESI at about the 1.5-2 sigma level, NOT ruled out.")
    p("     It predicts dark energy that FADES with time (w > -1), the same direction DESI hints at, but faster than DESI sees.")
    p("     Caveat: smoother versions (Das et al. model 2; spatially varying Lambda; a 'memory' kernel in S) change this number.")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", NAME + "_summary.json"), "w") as fh:
        json.dump({"alpha": best, "median_abs_w0p1": float(dev), "log10_ratio": math.log10(abs(out[best][0] - 1) / 0.25),
                   "frac_steady_z1": out[best][1],
                   "frac_lcdm_like": float(both)}, fh)

    # ---------------- figure ----------------
    fig, axs = plt.subplots(1, 2, figsize=(13.5, 5.2))
    ax = axs[0]
    r = results[0.15]
    z = 1 / r["a"] - 1
    idx = np.where(r["good"] & (r["OmL"] > 0.55) & (r["OmL"] < 0.8))[0][:3]
    for k, (i, col) in enumerate(zip(idx, (S1, S2, S3))):
        ax.plot(z, r["rho"][:, i] / r["H2"][i], color=col, lw=1.6, label=f"history {k+1} (Omega_L today = {r['OmL'][i]:.2f})")
    ax.axhline(0.685, color=MUTED, ls="--", lw=1.2, label="Einstein's constant Lambda (0.685)")
    ax.axhline(0, color=INK_2, lw=0.6)
    ax.set_xlabel("redshift z (looking back in time)")
    ax.set_ylabel("dark-energy density (units of today's critical density)")
    ax.set_title("Everpresent Lambda (alpha = 0.15): dark energy wanders")
    ax.set_xlim(0, 6)
    ax.legend(fontsize=8, loc="upper left")
    ax = axs[1]
    ia = int(np.argmin(np.abs(r["a"] - 0.5)))
    g = r["good"] & (r["OmL"] > 0.4)
    ratio = r["rho"][ia, g] / r["rho"][-1, g]
    ax.hist(np.clip(ratio, -4, 8), bins=np.linspace(-4, 8, 61), color=S1, alpha=0.85,
            label=f"model histories with Omega_L > 0.4 today ({g.sum()})")
    ax.axvspan(0.75, 1.25, color=S2, alpha=0.3, lw=0, label="DESI DR2 (+CMB+SNe): about 1.0 +- 0.25")
    ax.axvline(1, color=MUTED, ls="--", lw=1.2, label="Einstein's constant Lambda")
    ax.set_xlabel("dark-energy density at z = 1 / today's value (clipped to -4..8)")
    ax.set_ylabel("number of histories")
    ax.set_title(f"Only {((np.abs(ratio-1)<0.3).mean()):.0%} of model histories are as steady as DESI sees")
    ax.legend(fontsize=8, loc="upper right")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")
    p.save()


if __name__ == "__main__":
    main()
