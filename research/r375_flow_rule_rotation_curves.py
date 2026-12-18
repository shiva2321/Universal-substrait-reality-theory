"""r375: does the medium's flow rule (= GR, weak field Newton) explain galaxy rotation curves?
Data: SPARC (Lelli+2016) rotmod files + Table1 (public mirrors, two identical copies on GitHub).
Run:  python3 -I r375_flow_rule_rotation_curves.py <data_dir> <out_dir>
No free number is tuned to rescue the flow rule; every fitted number is reported as a fit, and
every 'theory' number comes from a typed-in formula with a stated H0 range.
"""
import sys, os, glob, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

data, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
KPC = 3.0857e19; C = 2.998e8; G = 6.674e-11; MSUN = 1.989e30
YD, YB = 0.5, 0.7                     # fixed 3.6um mass-to-light (McGaugh+2016)
log = open(os.path.join(out, "r375_results.txt"), "w")
def P(*a):
    s = " ".join(str(x) for x in a); print(s); log.write(s + "\n")

# ---------- table ----------
tab = {}
for ln in open(os.path.join(data, "SPARC_Lelli2016c.mrt")).read().splitlines()[98:]:
    t = ln.split()
    if len(t) < 18: continue
    tab[t[0]] = dict(inc=float(t[5]), Q=int(t[-2]))
# ---------- curves ----------
gal = {}
for f in sorted(glob.glob(os.path.join(data, "rotmod", "*_rotmod.dat"))):
    n = os.path.basename(f).replace("_rotmod.dat", "")
    a = np.loadtxt(f, comments="#")
    if a.ndim != 2 or n not in tab: continue
    gal[n] = dict(R=a[:, 0], V=a[:, 1], e=a[:, 2], Vg=a[:, 3], Vd=a[:, 4], Vb=a[:, 5], **tab[n])
P("galaxies loaded:", len(gal))
# McGaugh-style cuts: Q<3, inclination>=30, point error <10% of V
sel = {n: g for n, g in gal.items() if g["Q"] < 3 and g["inc"] >= 30}
P("after Q<3, inc>=30:", len(sel))
def gbar_of(g, yd=YD, yb=YB):
    return (g["Vg"] * np.abs(g["Vg"]) + yd * g["Vd"] ** 2 + yb * g["Vb"] ** 2) * 1e6 / (g["R"] * KPC)
def gobs_of(g): return (g["V"] * 1e3) ** 2 / (g["R"] * KPC)
rows = []   # name, R, gobs, gbar, errdex
for n, g in sel.items():
    gb, go = gbar_of(g), gobs_of(g)
    ok = (g["e"] / g["V"] < 0.10) & (gb > 0) & (g["V"] > 0)
    for i in np.where(ok)[0]:
        rows.append((n, g["R"][i], go[i], gb[i], g["e"][i] / g["V"][i] / math.log(10) * 2))
names = np.array([r[0] for r in rows]); Rk = np.array([r[1] for r in rows])
go = np.array([r[2] for r in rows]); gb = np.array([r[3] for r in rows]); ed = np.array([r[4] for r in rows])
P("galaxies/points kept:", len(set(names)), len(go), " (McGaugh+2016: 153 / 2693)")
lgo, lgb = np.log10(go), np.log10(gb)

# ================= T1: flow rule alone (Newton from baryons) =================
P("\n=== T1: flow rule alone = Newton from visible matter ===")
res = lgo - lgb
P("fixed Y (0.5 disk, 0.7 bulge): rms(log gobs - log gbar) = %.3f dex; median ratio gobs/gbar = %.2f" % (res.std(), 10 ** np.median(res)))
for lo, hi in [(-13, -11.5), (-11.5, -11), (-11, -10.5), (-10.5, -10), (-10, -9)]:
    m = (lgb >= lo) & (lgb < hi)
    if m.sum(): P("  g_bar in [1e%.1f,1e%.1f): N=%4d  median gobs/gbar = %6.2f" % (lo, hi, m.sum(), 10 ** np.median(res[m])))
# generous: per-galaxy free disk Y in [0.05, 3] (physically ~0.2-0.8) minimising chi2 in V
def chi2_gal(g, yd, yb):
    Vm2 = g["Vg"] * np.abs(g["Vg"]) + yd * g["Vd"] ** 2 + yb * g["Vb"] ** 2
    Vm = np.sqrt(np.clip(Vm2, 0, None))
    return np.sum(((g["V"] - Vm) / np.maximum(g["e"], 2.0)) ** 2)
good = 0; ytab = []; chis = []
for n, g in sel.items():
    best = min(((chi2_gal(g, yd, 1.4 * yd), yd) for yd in np.linspace(0.05, 3.0, 60)))
    chis.append(best[0] / len(g["R"])); ytab.append(best[1]); good += best[0] / len(g["R"]) < 2
P("per-galaxy best-fit Newton, Y_disk free up to 3 (no halo): chi2/N median = %.1f; galaxies with chi2/N<2: %d of %d; median Y_best = %.2f; fraction with Y_best>0.8: %.2f" %
  (np.median(chis), good, len(sel), np.median(ytab), np.mean(np.array(ytab) > 0.8)))
# GR corrections to Newton
vmax = max(g["V"].max() for g in sel.values()) * 1e3
P("GR weak-field size: (v/c)^2 up to %.1e; the flow-shear part is the same order. Needed enhancement is 2-10x at the edge." % (vmax / C) ** 2)

# ================= T2: the radial acceleration relation =================
P("\n=== T2: radial acceleration relation (RAR) ===")
def rar(gb_, gd): return gb_ / (1 - np.exp(-np.sqrt(gb_ / gd)))
grid = np.logspace(-10.6, -9.4, 241)
sc = [np.std(lgo - np.log10(rar(gb, g0))) for g0 in grid]
g0 = grid[int(np.argmin(sc))]
P("one-parameter fit (McGaugh form): g_dagger = %.2e m/s^2, scatter %.3f dex (observational errors alone ~%.3f dex)" % (g0, min(sc), np.sqrt(np.mean(ed ** 2))))
# bootstrap by galaxy
rng = np.random.default_rng(1); un = np.array(sorted(set(names))); bs = []
for _ in range(200):
    pick = rng.choice(un, len(un)); idx = np.concatenate([np.where(names == p)[0] for p in pick])
    bs.append(grid[int(np.argmin([np.std(lgo[idx] - np.log10(rar(gb[idx], x))) for x in grid[::4]])) * 4])
P("  galaxy-bootstrap 68%%: %.2e .. %.2e  (distance, inclination and Y_disk systematics add ~20%%, McGaugh+2016)" % tuple(np.percentile(bs, [16, 84])))
Hs = {"67.4 (Planck)": 67.4, "73.0 (SH0ES)": 73.0}
for k, H in Hs.items():
    H_s = H * 1e3 / (1e3 * KPC)
    P("  c*H0/2pi at H0=%s = %.2e ; c*H0/6 = %.2e ; fitted g_dagger / (cH0/2pi) = %.2f" % (k, C * H_s / (2 * math.pi), C * H_s / 6, g0 / (C * H_s / (2 * math.pi))))

# ================= T3: zero-parameter formulas (nothing fitted) =================
P("\n=== T3: formulas with NO fitted number (a0 typed in from theory) ===")
def newton(gb_): return gb_
def mond(a0): return lambda gb_: rar(gb_, a0)
def verl(a0): return lambda gb_: gb_ + np.sqrt(a0 * gb_ / 6)   # simple local form of Verlinde's apparent dark matter, g_D=sqrt(a0 g_B/6)
H1, H2 = 67.4e3 / (1e3 * KPC), 73.0e3 / (1e3 * KPC)
cands = [("Newton / flow rule alone", newton),
         ("McGaugh RAR, a0=cH0/2pi, H0=67.4", mond(C * H1 / (2 * math.pi))),
         ("McGaugh RAR, a0=cH0/2pi, H0=73.0", mond(C * H2 / (2 * math.pi))),
         ("Verlinde-like g_b+sqrt(cH0 g_b/6), H0=67.4", verl(C * H1)),
         ("Verlinde-like, H0=73.0", verl(C * H2)),
         ("McGaugh RAR, a0 = fitted g_dagger (1 free number)", mond(g0))]
for nm, f in cands:
    r = lgo - np.log10(f(gb)); P("  %-52s mean offset %+6.3f dex   scatter %.3f dex" % (nm, r.mean(), r.std()))

# look-elsewhere census for the coefficient
vals = {}
for n in range(1, 13):
    for pw, nmz in [(-1, "pi^-1"), (0, ""), (1, "pi")]:
        for sq in (1, 0.5):
            vals["(1/%d)*pi^%d, power %.1f" % (n, pw, sq)] = (1.0 / n) * math.pi ** pw
for n in range(1, 13):
    for pw in (-1, 0, 1):
        vals["(1/(2*%d))*pi^%d" % (n, pw)] = 1.0 / (2 * n) * math.pi ** pw
# ratio the data want
Hmid = 70.2e3 / (1e3 * KPC)
want = g0 / (C * Hmid)
hit = [k for k, v in vals.items() if abs(math.log(v / want)) < 0.2]   # +-20% = systematic error of g_dagger
P("\nlook-elsewhere: data want a0/(cH0) = %.3f (+-20%%, H0=70.2). Simple coefficients of the form (1/n)pi^m, 1/(2n)pi^m, n<=12, m in -1..1 (%d candidates) inside +-20%%: %d  -> %s" % (want, len(vals), len(hit), sorted(set(hit))[:12]))
P("  so landing on 1/2pi or 1/6 is NOT a precision match: about %.0f%% of such coefficients would do equally well" % (100 * len(set(round(v, 6) for k, v in vals.items() if k in hit)) / len(set(round(v, 6) for v in vals.values()))))

# ================= T4: radius or acceleration? (fixed-length non-local flow) =================
P("\n=== T4: does the extra pull depend on radius (a fixed-length medium effect) or on acceleration? ===")
# non-parametric: best binned enhancement f(x), x = log r or log g_bar, fitted on half the galaxies, tested on the other half
def binned_fit(x, y, edges):
    idx = np.digitize(x, edges); med = {i: np.median(y[idx == i]) for i in np.unique(idx)}
    return med
def apply(med, x, edges, default):
    idx = np.digitize(x, edges); return np.array([med.get(i, default) for i in idx])
out_r, out_g, out_rg = [], [], []
for rep in range(200):
    rng = np.random.default_rng(rep); half = set(rng.choice(un, len(un) // 2, replace=False))
    tr = np.array([n in half for n in names]); te = ~tr
    er = np.linspace(np.log10(Rk.min()), np.log10(Rk.max()), 13); eg = np.linspace(lgb.min(), lgb.max(), 13)
    mr = binned_fit(np.log10(Rk[tr]), res[tr], er); mg = binned_fit(lgb[tr], res[tr], eg)
    pr = apply(mr, np.log10(Rk[te]), er, np.median(res[tr])); pg = apply(mg, lgb[te], eg, np.median(res[tr]))
    out_r.append(np.std(res[te] - pr)); out_g.append(np.std(res[te] - pg))
P("held-out scatter of log(gobs/gbar) after removing the best function of radius alone: %.3f dex; best function of g_bar alone: %.3f dex (no correction: %.3f)" % (np.mean(out_r), np.mean(out_g), res.std()))

# ================= T5: DF2 =================
P("\n=== T5: NGC1052-DF2 (flow rule alone should work here) ===")
Mst = 2e8 * MSUN; r12 = 2.9e3 * KPC / 1e3 * 1e3
r12 = 2.9 * KPC
sN = math.sqrt(G * 0.5 * Mst / (4 * r12))    # Wolf: M(<r1/2)=4 sigma^2 r1/2/G, stars hold half the mass inside r1/2
P("Newtonian sigma from stars only (M*=2e8, r1/2=2.9 kpc): %.1f km/s ; observed ~8-14 km/s depending on the globular-cluster sample (literature) ; MOND isolated ~20, with external field 13.4 (+4.8/-3.7) (Famaey+2018)" % (sN / 1e3))
a0 = 1.2e-10
P("deep-MOND isolated sigma_iso = (4/81 G M a0)^(1/4)*... -> %.1f km/s (check of the 20 km/s quoted)" % ((4 / 81 * G * Mst * a0) ** 0.25 / 1e3 * math.sqrt(1)))
P("typical SPARC dwarf of similar baryon mass: what Newton gives vs. observed at the edge:")
mm = {}
for n, g in sel.items():
    i = len(g["R"]) - 1; gbi = gbar_of(g)[i]
    if gbi > 0 and g["V"][i] > 0 and gbi < 3e-11: mm[n] = (g["V"][i], math.sqrt(gbi * g["R"][i] * KPC) / 1e3)
P("  low-acceleration outer points (g_bar<3e-11): N=%d, median Vobs/Vnewton = %.2f, 10th-90th percentile %.2f - %.2f" %
  (len(mm), np.median([v[0] / v[1] for v in mm.values()]), *np.percentile([v[0] / v[1] for v in mm.values()], [10, 90])))

# ================= T6: acceleration from the cosmological terms =================
P("\n=== T6: can the cosmic expansion/Lambda itself push a galaxy edge? (B's grain effects, any Lambda) ===")
for r in (10, 30, 100):
    aL = (H1 ** 2 * 0.69) * r * KPC    # Lambda/3 * r (c^2 cancels)
    P("  r=%3d kpc: Lambda acceleration c^2*Lambda*r/3 = %.1e m/s^2 = %.1e of a0" % (r, aL, aL / 1.2e-10))
# ---------- figures ----------
fig, ax = plt.subplots(1, 3, figsize=(16, 4.8))
ax[0].plot(lgb, lgo, ".", ms=2, alpha=.3, color="#44a")
xs = np.linspace(-13, -8.5, 200); ax[0].plot(xs, xs, "r-", lw=2, label="flow rule alone: g_obs=g_bar")
ax[0].plot(xs, np.log10(rar(10 ** xs, g0)), "k--", label="1-parameter RAR g†=%.1e" % g0)
ax[0].plot(xs, np.log10(rar(10 ** xs, C * H1 / 2 / math.pi)), "g:", label="cH0/2π (not fitted)")
ax[0].set_xlabel("log g_bar  (visible matter, m/s²)"); ax[0].set_ylabel("log g_obs"); ax[0].legend(fontsize=8); ax[0].set_title("SPARC: %d points, %d galaxies" % (len(go), len(un)))
ax[1].plot(lgb, res, ".", ms=2, alpha=.3, color="#44a"); ax[1].axhline(0, color="r"); ax[1].set_xlabel("log g_bar"); ax[1].set_ylabel("log(g_obs/g_bar)"); ax[1].set_title("pull the flow rule lacks")
ax[2].plot(np.log10(Rk), res, ".", ms=2, alpha=.3, color="#a44"); ax[2].set_xlabel("log r (kpc)"); ax[2].set_ylabel("log(g_obs/g_bar)"); ax[2].set_title("same, against radius: a smear")
plt.tight_layout(); plt.savefig(os.path.join(out, "r375_rotation_curves.png"), dpi=110)
log.close()
