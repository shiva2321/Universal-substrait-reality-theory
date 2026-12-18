"""
r76 -- Folds, generations and charge for particles pinned between folds of the medium (entry E71).

Follow-up to r66/E61 (mass = trapped waves) and r75/E70 (light spin-1/2 particles = waves pinned between two
domain walls, m ~ M exp(-M L)).  Shivam chose "all 3" of:
  1. What makes the folds, why a pair does not annihilate, and what fixes their spacing L.
  2. Can electron, muon, tau be 1, 2, 3 windings (or any one-parameter law)?  Compare with measured ratios.
  3. How a pinned wave couples to light; is its charge forced to be equal for all particles?

Units hbar = c = 1; the fold field has mass 1.
Run: python3 research/r76_folds_generations_charge.py   (~1 min)
"""
import os
import sys

import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spla

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lab import Report, save_fig, style, S1, S2, S3, MUTED, INK_2  # noqa: E402

NAME = "r76_folds_generations_charge"
R = Report(NAME)
SY = np.array([[0, -1j], [1j, 0]], complex)
SZ = np.array([[1, 0], [0, -1]], complex)

# PDG 2024 charged-lepton masses (MeV) and 1-sigma
ME, MMU, MTAU = 0.51099895000, 105.6583755, 1776.86
S_MTAU = 0.12


def dirac_transverse(Mprof, a, wilson=1.0):
    n = len(Mprof)
    I = sps.identity(n, format="csr")
    fwd = sps.diags([np.ones(n - 1), [1.0]], [1, -(n - 1)], format="csr")
    bwd = fwd.T.tocsr()
    D = (fwd - bwd) / (2 * a)
    Lap = (fwd + bwd - 2 * I) / a ** 2
    mass = sps.diags(Mprof) - (wilson * a / 2) * Lap
    return (sps.kron(sps.csr_matrix(SY), -1j * D) + sps.kron(sps.csr_matrix(SZ), mass)).tocsc()


def lowest_modes(K, k=6):
    vals, vecs = spla.eigsh(K, k=k, sigma=0.0)
    o = np.argsort(np.abs(vals))
    return vals[o], vecs[:, o]


def main():
    out = {}
    # ======================================================================== 1a: no topology
    R.section("1a. Folds without topology: a fold-antifold pair (phi^4 kink + antikink) attracts and annihilates")
    dx, dt, L = 0.05, 0.025, 60.0
    x = np.arange(-L, L + dx / 2, dx)
    n = len(x)
    sp = np.zeros(n)
    m = np.abs(x) > L - 15
    sp[m] = 0.5 * ((np.abs(x[m]) - (L - 15)) / 15) ** 2
    dV = lambda p: 0.5 * p * (p * p - 1)          # V = (phi^2-1)^2/8, fold-field mass 1
    ann = []
    for s in [4, 6, 8, 10, 12, 14]:
        p = np.tanh((x + s / 2) / 2) - np.tanh((x - s / 2) / 2) - 1
        v = np.zeros(n)

        def acc(p, v):
            a = np.zeros(n)
            a[1:-1] = (p[2:] - 2 * p[1:-1] + p[:-2]) / dx ** 2
            return a - dV(p) - sp * v
        a = acc(p, v)
        t, i0, tc = 0.0, n // 2, None
        while t < 6000:
            vh = v + 0.5 * dt * a
            p = p + dt * vh
            a = acc(p, vh)
            v = vh + 0.5 * dt * a
            t += dt
            if p[i0] < 0:
                tc = t
                break
        ann.append((s, tc if tc else np.nan))
        R(f"  initial fold spacing {s:2d}: annihilated at t = {tc:8.1f}" if tc else f"  spacing {s}: alive at 6000")
    ann = np.array(ann)
    ok = np.isfinite(ann[:, 1]) & (ann[:, 0] >= 6)
    sl = np.polyfit(ann[ok, 0], np.log(ann[ok, 1]), 1)[0]
    R(f"  collapse time grows as exp({sl:.3f} s)  (attraction ~ e^-s: t ~ e^(s/2) expected)")
    R("  -> two facing folds with nothing protecting them fall together; the pinned particle would vanish.")
    out["ann"] = ann

    # ======================================================================== 1b: winding on a hidden circle
    R.section("1b. Folds protected by a winding on a hidden circle (sine-Gordon field winding twice)")
    # phi(y + l) = phi(y) + 2 pi * 2 ; write phi = 4 pi y / l + chi, chi periodic; gradient flow d_tau phi = phi'' - sin phi
    ell = 16.0
    dy = 0.1
    y = np.arange(0, ell, dy)
    ny = len(y)

    # build directly from positions: phi = sum over the two kinks of their profile, unwrapped
    def init(p1, p2):
        ph = 4 * np.arctan(np.exp(y - p1)) + 4 * np.arctan(np.exp(y - p2))
        return ph - 4 * np.pi * y / ell        # chi (approximately periodic when kinks are away from the ends)

    chi = init(5.0, 8.0)                      # spacing 3 of a possible 8
    lin = 4 * np.pi * y / ell
    dtau = 0.2 * dy ** 2
    traj = []
    for k in range(int(3000 / dtau) + 1):
        ph = chi + lin
        if k % int(20 / dtau) == 0:
            c = np.where(np.diff(np.floor((ph - np.pi) / (2 * np.pi))) != 0)[0]
            pos = y[c] + dy / 2
            if len(pos) == 2:
                d = (pos[1] - pos[0]) % ell
                traj.append((k * dtau, min(d, ell - d)))
        lap = (np.roll(chi, -1) - 2 * chi + np.roll(chi, 1)) / dy ** 2
        chi = chi + dtau * (lap - np.sin(ph))
    traj = np.array(traj)
    R(f"  start spacing {traj[0,1]:.2f} -> {traj[-1,1]:.3f} after flow time 3000 (half circumference = {ell/2:.2f})")
    R("  the two folds repel each other and settle evenly spaced; they cannot annihilate (the winding 2 is conserved)")
    out["traj"] = traj
    phi_eq = chi + lin

    # light pinned fermion between the two protected folds: fermion mass profile M cos(phi/2)
    R("  pinned spin-1/2 wave with mass profile M cos(phi/2) (sign flips at each fold):")
    rows = []
    for Mf in [1.0, 2.0]:
        for ell2 in [8.0, 12.0, 16.0, 20.0, 24.0]:
            a = 0.02
            yy = np.arange(0, ell2, a)
            # equilibrium: two SG kinks at l/4 and 3l/4 (by symmetry; checked by the flow above)
            ph = 4 * np.arctan(np.exp(yy - ell2 / 4)) + 4 * np.arctan(np.exp(yy - 3 * ell2 / 4))
            ph += 4 * np.arctan(np.exp(yy - ell2 / 4 + ell2)) - 2 * np.pi + 4 * np.arctan(np.exp(yy - 3 * ell2 / 4 - ell2))
            K = dirac_transverse(Mf * np.cos(ph / 2), a)
            vals, _ = lowest_modes(K, 4)
            rows.append((Mf, ell2, abs(vals[0])))
    rows = np.array(rows)
    fits = {}
    for Mf in [1.0, 2.0]:
        r = rows[rows[:, 0] == Mf]
        sel = r[:, 2] > 1e-13
        s_, c_ = np.polyfit(r[sel, 1], np.log(r[sel, 2]), 1)
        fits[Mf] = (s_, c_)
        R(f"   M = {Mf}: m_light at l = " + ", ".join(f"{l:.0f}: {v:.2e}" for _, l, v in r)
          + f"  -> m ~ exp({s_:.3f} l)  (vs -M/2 = {-Mf/2:.2f} from two overlaps across l/2)")
    s2, c2 = fits[2.0]
    lneed = (np.log(ME / 1.22089e22) - c2) / s2
    R(f"  electron/Planck = {ME/1.22089e22:.2e}: with M = 2 (fold-field units) needs l = {lneed:.0f};"
      " the spacing is l/2, fixed by the circle's size and the winding, not tuned dynamically")
    R("  -> what remains open is the size of the hidden circle (the same open problem as Kaluza-Klein radius"
      " stabilisation; Goldberger-Wise 1999 do it with a second field)")
    out["rows"] = rows
    out["fits"] = fits

    # ======================================================================== 2: generations
    R.section("2. Generations as windings (or any one-parameter law): fit mu/e, predict tau/e")
    rmu, rtau = MMU / ME, MTAU / ME
    srtau = rtau * S_MTAU / MTAU
    laws = []
    # (name, prediction for tau/e after fixing the one parameter on mu/e)
    laws.append(("winding momentum / KK: m_n ~ n", 3.0, 2.0))
    laws.append(("spin-1/2 tower: m_n ~ 2n-1", 5.0, 3.0))
    p = np.log(rmu) / np.log(2)
    laws.append((f"power law m_n ~ n^p (p = {p:.2f})", 3 ** p, rmu))
    laws.append(("geometric m_n ~ e^(a n)", rmu ** 2, rmu))
    laws.append(("folds l/n apart: m_n ~ e^(-a/n)", rmu ** (4 / 3), rmu))
    laws.append(("m_n ~ e^(-a/n^2)", rmu ** (32 / 27), rmu))
    laws.append(("vortex-like m_n ~ n^2", 9.0, 4.0))
    R(f"  measured: m_mu/m_e = {rmu:.4f}, m_tau/m_e = {rtau:.2f} +- {srtau:.2f} (PDG 2024)")
    for name, pt, pm in laws:
        R(f"  {name:38s}: mu/e = {pm:9.2f}  tau/e = {pt:10.1f}  ->  tau off by {(pt-rtau)/srtau:+.1e} sigma")
    R(f"  {len(laws)} laws tried (look-elsewhere: every one already fails by > 1e3 sigma, so no correction is needed)")
    R("  -> no single winding/excitation number reproduces the lepton masses; a winding can serve as the")
    R("     protected LABEL of a generation, but the mass of each generation needs its own input.")
    # what the inputs would be in the pinned picture: m_i = M e^{-c_i M s}
    lnP = np.log(1.22089e22)
    cs = [np.log(1.22089e22 / mm) for mm in (ME, MMU, MTAU)]
    R("  In the pinned picture the masses are m_i = M_P e^(-x_i); x_e, x_mu, x_tau = "
      + ", ".join(f"{c:.2f}" for c in cs) + f"  (ratios 1 : {cs[1]/cs[0]:.3f} : {cs[2]/cs[0]:.3f})")
    R("  -> the whole lepton hierarchy is a 16 % spread in an exponent (Arkani-Hamed-Schmaltz split fermions);"
      " natural, but these are 3 inputs, not predictions.")
    out["laws"] = laws
    out["rtau"] = (rtau, srtau, rmu)

    # ======================================================================== 3: charge
    R.section("3. Charge: how a pinned wave couples to light, and why every charge comes out equal")
    ell3, a3 = 16.0, 0.02
    yy = np.arange(0, ell3, a3)
    N3 = len(yy)
    rng = np.random.default_rng(7)
    # a lumpy medium along the hidden direction: permittivity f(y) > 0 varies by a factor ~3
    f = np.exp(0.6 * np.convolve(rng.standard_normal(N3), np.ones(80) / np.sqrt(80), mode="same"))
    fh = 0.5 * (f + np.roll(f, -1))
    Lop = (sps.diags(fh, 0) + sps.diags(np.roll(fh, 1), 0) - sps.diags(fh[:-1], 1) - sps.diags(fh[:-1], -1)).tolil()
    Lop[0, N3 - 1] = -fh[-1]
    Lop[N3 - 1, 0] = -fh[-1]
    Lop = (Lop / a3 ** 2).tocsc()
    # gauge wave: -d(f d chi) = mu^2 chi ; lowest mode must be mu = 0 with chi = const (gauge invariance)
    w, v = spla.eigsh(Lop, k=3, sigma=-1e-6)
    chi0 = v[:, np.argmin(w)]
    chi0 = chi0 / np.mean(chi0)
    R(f"  gauge wave in a lumpy medium (f varies {f.min():.2f}..{f.max():.2f}): lowest mu^2 = {np.min(w):.1e},"
      f" profile flat to {np.ptp(chi0):.1e}")
    # pinned fermions at several places with several widths: their charge = overlap with chi0
    q = []
    for c0, wd in [(3.0, 0.3), (7.0, 1.0), (11.0, 0.5), (14.0, 2.0)]:
        dens = np.exp(-((yy - c0) / wd) ** 2)
        dens /= dens.sum()
        q.append(np.sum(dens * chi0))
    q = np.array(q)
    R(f"  charges of 4 particles pinned at different places/widths: max |q_i/q_1 - 1| = {np.max(np.abs(q/q[0]-1)):.1e}")
    # break gauge invariance: add a small local 'mass' term for the mediator near y = 8
    devs = []
    for eps in [1e-6, 1e-5, 1e-4, 1e-3, 1e-2]:
        Vloc = eps * np.exp(-((yy - 8.0) / 1.0) ** 2)
        w2, v2 = spla.eigsh(Lop + sps.diags(Vloc), k=2, sigma=-1e-6)
        ch = v2[:, np.argmin(w2)]
        ch = ch / np.mean(ch)
        qq = []
        for c0, wd in [(3.0, 0.3), (7.0, 1.0)]:
            dens = np.exp(-((yy - c0) / wd) ** 2)
            dens /= dens.sum()
            qq.append(np.sum(dens * ch))
        devs.append((eps, abs(qq[1] / qq[0] - 1), np.sqrt(abs(np.min(w2)))))
    devs = np.array(devs)
    kfit = np.polyfit(np.log(devs[:, 0]), np.log(devs[:, 1]), 1)
    R("  non-gauge mediator (local mass term eps): charge difference between two pinned particles = "
      + ", ".join(f"{e:.0e}: {d:.1e}" for e, d, _ in devs))
    R(f"  difference ~ eps^{kfit[0]:.2f}; measured neutrality |q_e + q_p| / e < 1e-21 (Bressi et al. 2011)")
    ratio = devs[2, 1] / devs[2, 0]
    R(f"  -> eps < {1e-21/ratio:.0e} in these units: the light wave must be an exact gauge wave of the medium;"
      " its zero mode is then flat and every pinned particle gets the same unit of charge")
    R("  A compact gauge direction also quantises charge (single-valued phase e^{iq theta}): integer multiples only;"
      " quark thirds need an extra structure (open).")
    out["devs"] = devs
    out["chi0"] = (yy, chi0, f)
    R.save()
    return out


def plot(d):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    style(plt)
    fig, ax = plt.subplots(1, 4, figsize=(19, 4.6))

    a = ax[0]
    ann = d["ann"]
    a.semilogy(ann[:, 0], ann[:, 1], "o-", color=S2, label="fold + antifold, no winding: collapse time")
    tr = d["traj"]
    a2 = a.twinx()
    a2.plot(tr[:, 0] / 250, tr[:, 1], color=S1, label="two folds with winding 2 (spacing)")
    a2.axhline(8, color=MUTED, ls="--", lw=1)
    a2.set_ylabel("spacing of protected folds", color=S1)
    a2.spines["right"].set_visible(True)
    a.set_xlabel("initial spacing (orange)  /  flow time ÷ 250 (blue)")
    a.set_ylabel("time until the pair annihilates", color=S2)
    a.set_title("Unprotected folds annihilate;\nwound folds spread to half the circle")
    a.grid(False)
    h1, l1 = a.get_legend_handles_labels()
    h2, l2 = a2.get_legend_handles_labels()
    a.legend(h1 + h2, l1 + l2, fontsize=7.5, loc="lower right")

    a = ax[1]
    rows = d["rows"]
    for Mf, col in [(1.0, S1), (2.0, S2)]:
        r = rows[rows[:, 0] == Mf]
        a.semilogy(r[:, 1], r[:, 2], "o", color=col, label=f"pinned wave, M = {Mf:.0f}")
        s_, c_ = d["fits"][Mf]
        ls = np.linspace(8, 24, 20)
        a.semilogy(ls, np.exp(c_ + s_ * ls), "--", color=MUTED, lw=1)
    a.set_xlabel("circumference of the hidden circle  l")
    a.set_ylabel("lightest pinned mass")
    a.set_title("Mass set by the circle's size:\nm ∝ exp(−M l/2)")
    a.legend(fontsize=8, loc="lower left")

    a = ax[2]
    rtau, srtau, rmu = d["rtau"]
    names = [l[0].split(":")[0].split(" (")[0] for l in d["laws"]]
    preds = [l[1] for l in d["laws"]]
    yv = np.arange(len(preds))
    a.barh(yv, preds, color=S1)
    a.axvline(rtau, color=S2, lw=2)
    a.text(rtau * 1.15, len(preds) - 0.6, "measured τ/e = 3477", color=S2, fontsize=8)
    a.set_xscale("log")
    a.set_yticks(yv)
    a.set_yticklabels(names, fontsize=8)
    a.set_xlabel("predicted m_τ / m_e (one parameter fitted to μ/e)")
    a.set_title("One-number generation laws\nall miss the tau")

    a = ax[3]
    dv = d["devs"]
    a.loglog(dv[:, 0], dv[:, 1], "o-", color=S1, label="non-gauge mediator")
    a.axhline(1e-21, color=S2, ls="--", lw=1.2)
    a.text(1.2e-6, 3e-21, "measured neutrality bound 10⁻²¹", color=S2, fontsize=8)
    a.set_xlabel("size of the non-gauge term ε")
    a.set_ylabel("charge difference of two pinned particles")
    a.set_title("Equal charges need light to be\nan exact gauge wave (gauge: 0 difference)")
    a.legend(fontsize=8, loc="center right")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    plot(main())
