"""
r324 / E319 -- Verdict on "mine chemistry and atomic data for clues about the electron": a ledger of every constraint (r315-r323)

What it does
  1. Re-computes the headline numbers of r315-r323 from the simplest formulas and checks them against the saved result
     files (a consistency check that the entries quote what the scripts printed).
  2. Builds the ledger: for each constraint, its size, who it hits (candidate A = rest frame, B = random spacetime, the
     electron-structure ideas, or nothing), and whether it was already known to the project.
  3. Counts the tuning bill of candidate A before and after this thread.
  4. Ranks the follow-up work.

Nothing new is computed physically here; this is bookkeeping with a numerical consistency check.
Typed inputs are labelled [typed]; numbers from the other scripts are read from research/results/ and labelled [file].

Run: python3 research/r324_chemistry_clues_verdict_and_ledger.py   (instant)
"""
import math
import os
import re
import sys

import numpy as np
from scipy import constants as sc

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r324_chemistry_clues_verdict_and_ledger"
R = Report(NAME)
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")


def read(stem):
    for f in os.listdir(RES):
        if f.startswith(stem):
            return open(os.path.join(RES, f), encoding="utf-8").read()
    raise FileNotFoundError(stem)


def first(pattern, text, cast=float, group=1):
    m = re.search(pattern, text)
    if not m:
        raise ValueError(f"pattern not found: {pattern}")
    return cast(m.group(group))


# ---------------------------------------------------------------------------------------------------------------------
R.section("A. Consistency check: recompute the headline numbers and compare with what the scripts saved")
# ---------------------------------------------------------------------------------------------------------------------
checks = []   # (label, recomputed, from file, tolerance relative)

# E313: A's leak versus the clock bound and the cosmic-ray bound
alpha = sc.alpha
leak = alpha / (6 * math.pi)
beta = 369.82e3 / sc.c
t318 = read("r318")
clock_bound = first(r"Best single bound: \|delta\| < ([0-9]\.[0-9]+e[+-][0-9]+)", t318)
leak_over_clock = first(r"The leak is ([0-9]\.[0-9]+e\+[0-9]+) times the clock bound", t318)
checks.append(("A's leak alpha/(6 pi)", leak, 3.9e-4, 0.02))
checks.append(("leak / clock bound", leak / clock_bound, leak_over_clock, 0.05))
checks.append(("CMB-frame beta", beta, 1.234e-3, 0.002))

# E316: spin-frame coupling
t321 = read("r321")
eps_file = first(r"eps < [0-9.e+-]+ / \([^)]*\) = ([0-9]\.[0-9]+e[+-][0-9]+)", t321)
me_gev = sc.physical_constants["electron mass energy equivalent in MeV"][0] * 1e-3
eps = 1.5e-31 / (me_gev * beta)
checks.append(("spin-frame eps < b~/(m_e beta)", eps, eps_file, 0.03))

# E314: dark-energy exponent
t319 = read("r319")
H0 = 6.89e-11
mu_dot = 4.4e-17
w_bound = mu_dot / (3 * H0 * 0.25)
w_file = first(r"p = 1/4 .*needs \|1\+w\| < ([0-9]\.[0-9]+e[+-][0-9]+) \(clock\)", t319)
checks.append(("|1+w| bound for p = 1/4 (clock)", w_bound, w_file, 0.03))
x_now = math.log(sc.physical_constants["Planck mass energy equivalent in GeV"][0] * 1e3 /
                 sc.physical_constants["electron mass energy equivalent in MeV"][0])
checks.append(("x = ln(M_P/m_e)", x_now, 51.53, 0.002))

# E317: window factor
t322 = read("r322")
MN = sc.physical_constants["neutron mass energy equivalent in MeV"][0]
MP = sc.physical_constants["proton mass energy equivalent in MeV"][0]
ME = sc.physical_constants["electron mass energy equivalent in MeV"][0]
hi = (MN - MP - 13.6e-6) / ME
lo = 30 * sc.k * 300 / sc.e / 13.605693
fac_file = first(r"a factor of ([0-9]+) in mass", t322)
checks.append(("chemistry window factor", hi / lo, fac_file, 0.03))

# E310: alpha triangle
t315 = read("r315")
d = 137.035999206 - 137.035999046
sig = math.hypot(27e-9, 11e-9)
checks.append(("Rb - Cs in sigma", d / sig, first(r"Rb recoil \(P - Cs recoil \(B =\s+\+[0-9.e-]+\s+\+-\s+[0-9.e-]+\s+= \+([0-9.]+) sigma", t315), 0.01))

R("  {:42s} {:>12s} {:>12s} {:>8s}".format("quantity", "recomputed", "in file", "ok?"))
all_ok = True
for lab_, a, b, tol in checks:
    ok = abs(a - b) <= tol * abs(b)
    all_ok &= ok
    R("  {:42s} {:12.4g} {:12.4g} {:>8s}".format(lab_, a, b, "yes" if ok else "NO"))
R(f"  => all {len(checks)} headline numbers agree with the saved result files: {all_ok}")
# the cliffs claim in r320
t320 = read("r320")
m = re.search(r"measured at Z = (\[[0-9, ]+\]); this code at Z = (\[[0-9, ]+\])", t320)
R(f"  Periodic-table cliffs (r320): measured {m.group(1)}, code {m.group(2)}: identical = {m.group(1) == m.group(2)}")
assert all_ok and m.group(1) == m.group(2)

# ---------------------------------------------------------------------------------------------------------------------
R.section("B. The ledger: what each piece of chemistry/atomic data demands, and whom it affects")
# ---------------------------------------------------------------------------------------------------------------------
# columns: entry, constraint, size, hits (A / B / both / ideas / none), new to the project?, effect on the candidates
ledger = [
    ("E310", "alpha from Cs vs Rb recoil", "5.5 sigma apart; a_e(Cs alpha) 3.9 sigma off", "none", "known as lab discrepancy",
     "needs a species-dependent recoil effect of 6e-10: no medium mechanism; most likely an experimental systematic"),
    ("E311", "electron size from atomic spectra", "rms < 1.6e-16 m (H), 1.0e-15 m (U91+)", "ideas", "no (LEP 2.8e-19 m is 1000x tighter)",
     "bag (7.7e-13 m) and string loop (3.3e-13 m) excluded again, by 2e3-5e3 in radius; B's smearing window unchanged"),
    ("E312", "electron's speed limit vs light from chemistry", "|c_e/c - 1| < 3e-2 (Au, Hg); 1e-4 (U91+); 1.2e-7 (Si13+ g)", "A", "no (cosmic rays 6e-20)",
     "chemistry is 17-21 orders too blunt to test A's 1e-23; it only confirms one light cone to the percent"),
    ("E313", "atomic-clock Lorentz tests as rest-frame test", "|delta| < 3.7e-14 after the CMB-frame boost", "A", "no (cosmic rays 6e-20)",
     "agrees with E160 (leak 3.9e-4 is 1e10 x the bound) but does NOT beat cosmic rays; boost suppression beta^2 = 1.5e-6"),
    ("E314a", "m_e tied to dynamical dark energy", "p < 4.4e-17/(3 H0 |1+w|): p=1/4 needs |1+w| < 8.5e-7", "B, E190", "YES",
     "a dynamical Lambda (B's ripple, or DESI-like w0 -0.7..-0.9) cannot set a lepton mass: excluded by 4e3 (B ripple) to 5 orders"),
    ("E314b", "hidden loop of E70/E71 must be stable", "|d ln l| < 4.5e-9 over 7.5 Gyr (x = 51 amplifies)", "ideas (E71)", "YES",
     "a Hubble-light modulus is excluded by 8 orders; needs a stabilised loop (modulus mass >> H0), no chameleon response"),
    ("E315", "periodic table as an experiment", "exactly 2 degenerate internal states; algebraic exclusion; 3D 1/r", "ideas", "partly (E170)",
     "any extra electron label must be split by >> 10 eV or not occupiable; bag-sized overlap exclusion would be seen in Cu (9e-3 vs 4e-29)"),
    ("E316a", "electron roundness |d_e| < 4.1e-30 e cm", "centre of charge within 4.1e-32 m of the spin axis (1.5e-13 of 2.8e-19 m)", "ideas (E267)", "YES",
     "an axis-carrying defect must be CP-even by construction; the medium itself does not need to be CP-odd"),
    ("E316b", "spin-frame coupling b_mu = eps m_e u_mu", "eps < 2.4e-25 (O(1) mapping factors not tracked)", "A", "YES",
     "one more tuning for A (CPT-odd, dimension 3, nothing forbids it); B has no frame and no b_mu"),
    ("E316c", "extra Yukawa force at 0.1-1 nm (H2 D0)", "alpha_5 < 1e-12..2e-9 (1e-10 of EM)", "none", "no",
     "gravity-like couplings sit 29 orders below; EM-like flux channel already is QED"),
    ("E317", "chemistry window for m_e", "0.06 x < m_e < 2.53 x real: factor 44, exponent x within +-4%", "ideas (E70/E71)", "YES (framing)",
     "x ~ 51 does not need fine tuning; chemistry cannot explain why x ~ 51; lightest charged lepton must be < 1.29 MeV; says nothing about generations"),
    ("E318", "audit of the chemistry analogies", "dispersion 8e27-3e30 x gravity, C6/m^2 spread x408; ligand field needs cancellation 5e-3", "none", "YES",
     "of nine mappings: 1 constraint (Kramers/T-invariance), 2 structural matches (BO, bag), 4 fail a number, 2 irrelevant"),
]
R("  {:6s} {:50s} {:16s} {:s}".format("entry", "constraint", "hits", "new to the project?"))
for ent, what, size, hits, new, eff in ledger:
    R("  {:6s} {:50s} {:16s} {:s}".format(ent, what, hits, new))
    R(f"         size: {size}")
    R(f"         effect: {eff}")
n_new = sum(1 for r_ in ledger if r_[4].startswith("YES"))
R(f"  {len(ledger)} ledger lines; {n_new} carry a constraint or framing the project did not have; none reverses an earlier verdict.")

# ---------------------------------------------------------------------------------------------------------------------
R.section("C. Candidate A's tuning bill before and after this thread (orders of magnitude between natural size and bound)")
# ---------------------------------------------------------------------------------------------------------------------
cosmic = 6.0e-20     # [file r318 / E160]
need = 1.0e-23       # protons vs light [E80/E160]
bills = [
    ("species speeds equal, electron vs light (cosmic rays, 6e-20)", leak, cosmic, "E160 (before)"),
    ("species speeds equal, proton vs light (1e-23)", leak, need, "E80/E160 (before)"),
    ("spin-frame coupling eps, natural size = leak alpha/(6 pi)", leak, eps, "this thread (E316)"),
    ("spin-frame coupling eps, natural size = 1 (CPT-odd dim-3, nothing forbids it)", 1.0, eps, "this thread (E316)"),
]
for what, nat, bound, src in bills:
    R(f"  {what:78s} natural {nat:8.1e}, bound {bound:8.1e}: {math.log10(nat/bound):5.1f} orders   [{src}]")
R("  Caveat: the three rest-frame couplings are one family (a rest frame leaking into the electron sector); a symmetry that kills one may kill all.  The spin-frame bound")
R("  has O(1) mapping factors untracked.  The honest statement: A's cost list gains a third entry of the same kind, B's does not; no new number separates A from B.")
R("  B's side: E314a says B's Lambda ripple cannot set masses (p < 6.4e-5), which agrees with E255 (B's Lambda is an input like A's).  Not a new cost, a closed door.")

# ---------------------------------------------------------------------------------------------------------------------
R.section("D. What chemistry gave, in order of use, and the ranked follow-ups")
# ---------------------------------------------------------------------------------------------------------------------
R("  Gave something usable (3): (1) m_e cannot track a dynamical dark energy and E70/E71's loop must be stabilised to 1e-9 (E314); (2) a third rest-frame coupling for A (E316);")
R("  (3) the electron's degrees of freedom are fixed to 2 states + algebraic exclusion + CP-even axis (E315, E316).")
R("  Confirmed the old wall without moving it: electron size (E311), speed limit (E312), clocks (E313), forces (E316c), mass window (E317).")
R("  Gave nothing: the alpha triangle (E310) and the analogy list (E318: dispersion, ligand field, superexchange, polaron, rings fail or repeat known results).")
R("  Chemistry does NOT explain: why x = 51, why 1:207:3477, why 3 colours, Lambda.  It is an after-the-fact consistency check of QED, not a source of a mechanism.")
ranked = [
    ("1", "Pin down the spin-frame bound with the proper SME mapping (Kostelecky-Russell tables, comagnetometer limits) and estimate the loop-level b_mu a rest frame must leak", "cheap, closes the O(1) caveat, could harden or soften A's third cost"),
    ("2", "3+1 D massive/interacting propagator test of B (already the top item of the project)", "decides whether B has a dynamics, not a chemistry question"),
    ("3", "UHE photon / proton fraction at 1e19.5-1e20 eV (AugerPrime, GRAND): external data", "the one test in reach that can decide; it can only kill A (E340), chemistry cannot help"),
    ("4", "E71 hidden loop: what stabilising modulus (mass, coupling) is needed, and does it spoil a Newtonian fifth-force or chameleon bound", "follows from E314b; only worth it if the E70/E71 route is kept"),
    ("5", "Wait for a third alpha(recoil) determination or a Cs re-analysis", "no medium work; the 5.5 sigma gap is an experiment question"),
]
for k, what, why in ranked:
    R(f"  {k}. {what}")
    R(f"     why: {why}")

# ---------------------------------------------------------------------------------------------------------------------
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

style(plt)
fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.8), gridspec_kw={"width_ratios": [1.15, 1]})
# left: limits on the electron/light speed difference, with A's leak
lim = [
    ("A's natural leak alpha/6pi (E160)", leak, S2),
    ("chemistry: Au, Hg (E312)", 3e-2, S1),
    ("U91+ binding (E312)", 1e-4, S1),
    ("H 2P fine structure [typed] (E312)", 1e-5, S1),
    ("Si13+ g (E312)", 1.2e-7, S1),
    ("collider, Cherenkov (known)", 1.2e-11, MUTED),
    ("atomic clocks, boosted (E313)", clock_bound, S1),
    ("UHE photons (E160)", cosmic, MUTED),
    ("needed for protons (E80)", need, S2),
]
lim = sorted(lim, key=lambda t: -t[1])
y = np.arange(len(lim))
ax[0].scatter([math.log10(t[1]) for t in lim], y, c=[t[2] for t in lim], s=70, zorder=3)
for yy, t in zip(y, lim):
    ax[0].plot([-26, math.log10(t[1])], [yy, yy], color=t[2], alpha=0.25, lw=3, zorder=2)
ax[0].set_yticks(y)
ax[0].set_yticklabels([t[0] for t in lim], fontsize=8.5)
ax[0].invert_yaxis()
ax[0].set_xlim(-26, 0)
ax[0].set_xlabel("log10 of the largest allowed |c_electron / c_light - 1|   (blue = this thread)")
ax[0].set_title("Chemistry and atoms are 6 to 18 orders blunter than cosmic rays")
# right: tuning bill of A
labels = ["species speeds,\nelectron vs light", "species speeds,\nproton vs light", "spin-frame eps\n(natural = leak)", "spin-frame eps\n(natural = 1)"]
vals = [math.log10(b[1] / b[2]) for b in bills]
cols = [MUTED, MUTED, S1, S1]
ax[1].bar(range(4), vals, color=cols)
for i, v in enumerate(vals):
    ax[1].text(i, v + 0.4, f"{v:.1f}", ha="center", fontsize=9, color=INK_2)
ax[1].set_xticks(range(4))
ax[1].set_xticklabels(labels, fontsize=8.5)
ax[1].set_ylabel("orders of magnitude of tuning")
ax[1].set_title("Candidate A's bill: one more entry of the same kind")
ax[1].set_ylim(0, max(vals) * 1.15)
fig.tight_layout()
save_fig(fig, NAME, "overview")
R.save()
