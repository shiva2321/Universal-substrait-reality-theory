"""
r328 / E323 -- The cosmological lithium problem against the medium picture (status December 2026).

Question: can anything the medium does during nucleosynthesis lower the predicted 7Li by the factor 3 that is
needed, without spoiling deuterium and helium-4?

Method: the published BBN power-law fits of Fields, Olive, Yeh & Young (arXiv:1912.01132, Eqs. 16-19; values retrieved
2026-12-14), valid for small to moderate changes of
        eta10 (baryon-to-photon), N_nu (expansion speed through radiation), G_N (expansion speed through gravity), tau_n.
No full BBN network is run here (an attempt to install and run a published code was refused by the environment; see
E323), so the sensitivities are the paper's and are accurate to a few per cent for changes of tens of per cent.

The medium's levers, as numbers:
  * texture-wave radiation (E210):           Delta N_eff <= 0.30                   (radiation-like, N_nu exponents)
  * B's Lambda ripple (E253-E255):           a share s of the energy budget at BBN (vacuum-like: H^2 -> H^2/(1-s));
                                              alpha = 0.01 gives s ~ 0.02; entered as a G factor 1/(1-s)
  * A's flow sector (E60): G_cos/G_N = 1/(1 + 3 c2/2), c2 up to 0.093 (crude), BBN D/H bound computed here
  * the neutron lifetime: beam 888.0 s vs bottle 879.4 s
  * what a lithium cure would need

Run: python3 research/r328_lithium_problem_levers.py   (a second; numpy, scipy, matplotlib)
"""
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r328_lithium_problem_levers"
R = Report(NAME)

# ---------------------------------------------------------------- Fields et al. fits (central rates fixed)
REF = dict(eta=6.129, N=3.0, G=1.0, tau=879.4)
BASE = dict(Yp=0.24696, DH=2.559e-5, He3=9.965e-6, Li=4.702e-10)
EXPO = dict(  # eta, N_nu, G_N, tau_n
    Yp=(0.039, 0.163, 0.357, 0.729),
    DH=(-1.597, 0.396, 0.952, 0.409),
    He3=(-0.583, 0.139, 0.335, 0.144),
    Li=(2.094, -0.280, -0.719, 0.434),
)
OBS = dict(Yp=(0.2449, 0.0040), DH=(2.55e-5, 0.03e-5), Li=(1.6e-10, 0.3e-10))
TH = dict(Yp=0.00018, DH=0.13e-5, Li=0.72e-10)      # theory errors from rates, Planck eta (paper Eqs. 22-25)


def pred(eta=REF["eta"], N=REF["N"], G=1.0, tau=REF["tau"]):
    out = {}
    for k, (a, b, c, d) in EXPO.items():
        out[k] = BASE[k] * (eta / REF["eta"]) ** a * (N / REF["N"]) ** b * G ** c * (tau / REF["tau"]) ** d
    return out


def sigmas(p):
    """Deviation from observation in sigma (observational and theory errors in quadrature)."""
    return {k: (p[k] - OBS[k][0]) / math.hypot(OBS[k][1], TH[k]) for k in OBS}


R.section("0. Where the problem stands (typed from the sources in E323)")
p0 = pred()
s0 = sigmas(p0)
R(f"  prediction at Planck eta (6.129e-10), N_nu = 3, tau_n = 879.4 s:  Yp = {p0['Yp']:.5f}, D/H = {p0['DH'] * 1e5:.3f}e-5, 3He/H = {p0['He3'] * 1e6:.2f}e-6, 7Li/H = {p0['Li'] * 1e10:.2f}e-10")
R(f"  observed:                                                          Yp = {OBS['Yp'][0]} +- {OBS['Yp'][1]}, D/H = {OBS['DH'][0] * 1e5:.2f}e-5 +- 0.03, 7Li/H = {OBS['Li'][0] * 1e10:.1f}e-10 +- 0.3")
R(f"  deviation (obs + rate errors in quadrature): Yp {s0['Yp']:+.1f}, D/H {s0['DH']:+.1f}, 7Li {s0['Li']:+.1f} sigma")
R(f"  lithium over-prediction factor: {p0['Li'] / OBS['Li'][0]:.2f}  (with the 1.3-1.6e-10 range quoted by the 2026 paper: {p0['Li'] / 1.6e-10:.1f}-{p0['Li'] / 1.3e-10:.1f})")
R("  Recent nuclear and stellar status (arXiv:2601.12438, retrieved 2026-12-14): the network is 'well established'; first-principles")
R("  7Be weak rates are 2.5-10x LOWER than earlier estimates and cannot cure it; 7Be(n,p) and 7Be(d,p) were measured (n_TOF, LUNA) with no cure;")
R("  the standard suspects are stellar depletion in the old halo stars or new physics.")

R.section("1. The medium's levers (7Li change, D/H change, Yp change)")
R(f"  {'lever':58s} {'7Li':>8s} {'D/H':>8s} {'Yp':>8s}  {'D/H sigma':>9s}")
rows = [
    ("texture-wave gas at its maximum, Delta N_eff = +0.30 (E210)", dict(N=3.30)),
    ("B ripple alpha=0.01, share +0.02 at BBN (G x 1/(1-s))", dict(G=1 / (1 - 0.02))),
    ("B ripple alpha=0.01, share -0.02", dict(G=1 / (1 + 0.02))),
    ("A aether c2 = 0.013 (G_cos/G_N = 0.981)", dict(G=1 / (1 + 1.5 * 0.013))),
    ("A aether c2 = 0.05 (G_cos/G_N = 0.930)", dict(G=1 / (1 + 1.5 * 0.05))),
    ("A aether c2 = 0.093 (E60 crude BBN limit, 0.878)", dict(G=1 / (1 + 1.5 * 0.093))),
    ("neutron lifetime 888.0 s instead of 879.4 s", dict(tau=888.0)),
]
for label, kw in rows:
    p = pred(**kw)
    s = sigmas(p)
    R(f"  {label:58s} {p['Li'] / p0['Li'] - 1:+8.1%} {p['DH'] / p0['DH'] - 1:+8.1%} {p['Yp'] / p0['Yp'] - 1:+8.2%}  {s['DH']:+9.1f}")
R("  Every lever that lowers 7Li moves D/H the other way; the best of them lowers 7Li by a few per cent. Needed: -66 %.")

R.section("2. What a cure would need, one knob at a time (everything else at the standard value)")
target = OBS["Li"][0]
cure = {}
for name, fn, lo, hi in (
    ("G_N factor (expansion speed through gravity)", lambda x: pred(G=x), 0.3, 40.0),
    ("N_nu (radiation)", lambda x: pred(N=x), 0.3, 800.0),
    ("eta10 (baryon density)", lambda x: pred(eta=x), 2.0, 6.5),
    ("tau_n (seconds)", lambda x: pred(tau=x), 100.0, 880.0),
):
    f = lambda x: fn(x)["Li"] - target
    try:
        x = brentq(f, lo, hi)
    except ValueError:
        R(f"  {name}: no solution in range")
        continue
    p = fn(x)
    s = sigmas(p)
    cure[name] = (x, p, s)
    R(f"  {name:48s} = {x:8.3f}   ->  D/H = {p['DH'] * 1e5:7.3f}e-5 ({s['DH']:+.0f} sigma), Yp = {p['Yp']:.4f} ({s['Yp']:+.1f} sigma)")
R("  Note: the fits are power laws and only reliable for changes of tens of per cent; the large-change rows are indicative of the")
R("  direction (they are far from observation in D/H or Yp), not exact numbers.")

R.section("3. A's aether coupling from deuterium")
cs = np.linspace(0, 0.12, 1201)
chi = []
for c2 in cs:
    p = pred(G=1 / (1 + 1.5 * c2))
    s = sigmas(p)
    chi.append(s["DH"] ** 2 + s["Yp"] ** 2)
chi = np.array(chi)
chi0 = chi[0]
ok = cs[chi - chi.min() < 3.84]
R(f"  chi2(D/H, Yp) at c2 = 0: {chi0:.2f}; 95 % (delta chi2 < 3.84) allowed c2 up to {ok.max():.3f}  (E60's crude bound was 0.093)")
TH_save = TH["DH"]
TH["DH"] = 0.026e-5      # a 1 % rate error
chi1 = []
for c2 in cs:
    s_ = sigmas(pred(G=1 / (1 + 1.5 * c2)))
    chi1.append(s_["DH"] ** 2 + s_["Yp"] ** 2)
chi1 = np.array(chi1)
ok1 = cs[chi1 - chi1.min() < 3.84]
TH["DH"] = TH_save
R(f"  D/H dominates. If the D/H rate error were 1 % instead of 5 %, the 95 % bound would tighten to c2 <= {ok1.max():.3f}.")

R.section("4. What the medium says about the lithium problem")
R("  No lever of the medium is of the right sign and size. The texture-wave gas, B's ripple and A's flow sector each change 7Li by")
R("  at most -3 % to +10 % and D/H by the opposite amount. A cure needs a G_N or N_nu change that wrecks D/H by tens of sigma.")
R("  The medium has no mechanism for varying nuclear rates or constants during BBN (E190: masses scale as B^(1/4), a vacuum constant).")
R("  So: no help, no harm; the lithium problem stays with stellar depletion or nuclear/atomic physics.")
R.save()

# ---------------------------------------------------------------- figure
import matplotlib.pyplot as plt  # noqa: E402
style(plt)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 4.2))
labels = ["texture\ngas\n+0.30", "B ripple\n+2 %", "B ripple\n-2 %", "A aether\nc2=0.05", "A aether\nc2=0.093", "tau_n\n888 s"]
kws = [dict(N=3.30), dict(G=1 / 0.98), dict(G=1 / 1.02), dict(G=1 / 1.075), dict(G=1 / (1 + 1.5 * 0.093)), dict(tau=888.0)]
li = [pred(**k)["Li"] / p0["Li"] - 1 for k in kws]
dh = [pred(**k)["DH"] / p0["DH"] - 1 for k in kws]
x = np.arange(len(kws))
a1.bar(x - 0.2, np.array(li) * 100, 0.4, color=S1, label="7Li")
a1.bar(x + 0.2, np.array(dh) * 100, 0.4, color=S2, label="D/H")
a1.axhline(0, color=MUTED)
a1.axhline(-66, color=S3, ls="--")
a1.text(len(kws) - 0.6, -63, "needed: -66 %", color=S3, ha="right", fontsize=9)
a1.set_xticks(x)
a1.set_xticklabels(labels, fontsize=8)
a1.set_ylabel("change of the BBN prediction (%)")
a1.set_ylim(-75, 25)
a1.legend()
a1.set_title("E323: the medium's levers move 7Li by a few %")
G = np.linspace(0.5, 3, 200)
a2.plot(G, [pred(G=g)["Li"] * 1e10 for g in G], color=S1, label="7Li/H (1e-10)")
a2.axhline(1.6, color=S1, ls=":")
a2b = a2.twinx()
a2b.plot(G, [pred(G=g)["DH"] * 1e5 for g in G], color=S2, label="D/H (1e-5)")
a2b.axhspan(2.52, 2.58, color=S2, alpha=0.3)
a2.set_xlabel("expansion-speed factor G / G_N")
a2.set_ylabel("7Li/H (1e-10)", color=S1)
a2b.set_ylabel("D/H (1e-5)", color=S2)
a2.set_title("A cure through G ruins deuterium")
save_fig(fig, NAME, "overview")
