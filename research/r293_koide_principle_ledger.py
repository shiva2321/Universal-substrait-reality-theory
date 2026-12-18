"""
r293 / E288 -- Final ledger of the Koide-principle search (E280-E287): what each route costs in bits, what it predicts, and what it leaves open.

Inputs are the results of r285-r292 (typed in below with the entry that produced them) and E260's look-elsewhere numbers.  bits = -log2(chance).
Nothing new is computed except the arithmetic; the point is to put every route on one scale and to say plainly which ones move the tuning and which ones remove it.

Run: python3 research/r293_koide_principle_ledger.py     (instant)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r293_koide_principle_ledger"
R = Report(NAME)


def bits(p):
    return -math.log2(p)


R.section("0. The prize: what a principle would have to explain")
p_koide = 1.1e-5                  # E260: chance a random mass triple lands within the measured precision of Q = 2/3
p_joint = 6e-8                    # E260: Koide and Brannen phase ~2/9 together
R(f"  u^2 = 2 to the measured precision: chance {p_koide:.1e} = {bits(p_koide):.1f} bits (E260).")
R(f"  Koide and a 'nice' phase together: {p_joint:.0e} = {bits(p_joint):.1f} bits, so the phase alone costs about {bits(p_joint) - bits(p_koide):.1f} bits more.")
R("  A route is worth something only if it removes bits without adding as many elsewhere AND predicts something that was not put in.")

R.section("1. The routes, one by one")
rows = []


def add(tag, name, gives, cost_note, bits_cost, bits_gain, predicts, verdict):
    rows.append((tag, name, gives, cost_note, bits_cost, bits_gain, predicts, verdict))


# E280
add("E280", "ten faces of u^2=2", "nothing new: ten statements of one equation", "none", 0.0, 0.0, "nothing", "restatement; shows every face is 'two quantities weigh equally' (singlet = doublet)")
# E281
p_ens = 2.3e-6
add("E281", "equal springs (zero-point / thermal)", "u^2 = 4/sqrt(1+3 rho) = 2 at rho = 1 (equal springs, tetrahedron)", "ensemble average only; single samples hit the window with chance 2.3e-6", bits(p_ens), 0.0, "none (democratic; phase free)", "gives Koide on average, not per sample: does not explain one triple")
# E282
add("E282", "point defect on a 3-ring", "u^2 = 2 at V/t = -1 exactly", "needs |V/t + 1| < 1.1e-5 unless a principle sets V = -t", 16.0, 0.0, "none (flux and delta are one-to-one)", "moves the tuning into V/t; 'depth = hopping' is natural but unexplained")
# E283
add("E283", "census of 10 principle families", "8 of 10 hit u^2=2 at a natural parameter", "null: 12% per family, 73% for >= 1 of 10", 0.5, 0.0, "none", "likelihood ratio 1.37 (0.5 bit): hits are suggestions, not evidence")
# E284-E285
add("E284-5", "Sumino family bosons (one loop)", "keeps Koide at the pole if alpha_F = 4 alpha at each M_ii", "tree-level u^2=2 still input; alpha_F window 0.44% (2-6 bits, E273) + running 1.3 bits", 16.0 + 4.0 + 1.3, 0.0, "heavy bosons 3-200 TeV; lightest near contact bounds", "protects a given u^2=2 from QED; does not produce it; repo coupling was wrong (1.5 alpha, correct 4 alpha)")
# E286
p_phase = 0.012
add("E286", "Sumino's vacuum on the protection surface", "delta to 1.3%, m_mu to 1.5%, m_e to 16%", "surface is assumed by hand; V does not select it (V lower by x2290 elsewhere)", 16.0, bits(p_phase), "delta (conditional)", "an approximate by-product of u^2=2, not a derivation of it")
# E287
add("E287", "Koide's own potential (V = F(N) + kappa q^2)", "exact minimum on the cone (40/40 starts)", "needs eps/kappa < 1.5e-5; scalar loops need kappa < 1e-6; gauge loops 1e-3 per e-fold", 16.0, 0.0, "none (phase flat)", "moves the tuning into a coupling relation that loops destroy")

hdr = f"  {'entry':7s}{'route':44s}{'cost (bits)':>12s}{'gain (bits)':>12s}   predicts"
R(hdr)
for tag, name, gives, cost_note, bc, bg, pred, verdict in rows:
    R(f"  {tag:7s}{name:44s}{bc:12.1f}{bg:12.1f}   {pred}")
R("")
for tag, name, gives, cost_note, bc, bg, pred, verdict in rows:
    R(f"  {tag}: {gives}.")
    R(f"         cost: {cost_note}.   Verdict: {verdict}.")

R.section("2. Net bit accounting")
bare = bits(p_koide)
R(f"  Bare input u^2 = 2: {bare:.1f} bits.")
fam = (3.3, 4.9)
nat = 2.3
unproved = 1.0
R(f"  A principle of the E283 type (choose a family {fam[0]}-{fam[1]} bits, a natural value {nat} bits, one unproved step ~{unproved:.0f} bit) would cost about {fam[0] + nat + unproved:.1f}-{fam[1] + nat + unproved:.1f} bits,")
R(f"  i.e. it would remove {bare - (fam[1] + nat + unproved):.1f}-{bare - (fam[0] + nat + unproved):.1f} bits of tuning -- IF the family is real.  The null test says finding such a family is {73:d}% likely by chance (E283), so the evidence for any one family is 0.5 bit.")
R("  The two routes that go all the way to a dynamical statement (Sumino, Koide's potential) do not remove the tuning: the first needs u^2 = 2 at tree level, the second needs a relation among")
R("  couplings (eps/kappa < 1.5e-5) that loops do not preserve.  The routes that are natural (equal springs, defect depth = hopping) give u^2 = 2 only as a mean or at a chosen coupling.")
R("  The phase delta ~ 2/9 is untouched by every route except Sumino's vacuum (1.3% conditional on the surface); in every other route it is a separate input of ~7.5 bits.")

R.section("3. Ranked next steps")
R("  1. Precise m_tau: the u^2 = 2 prediction is 1776.969 MeV (PDG 1776.93 +- 0.09); +-0.01 would test exactness to 6e-6 (E260).  A deviation would kill every exact route at once.")
R("  2. A supersymmetric or otherwise protected family sector: the only way to keep a potential relation like eps = 0 under loops (E287 C2); Sumino's review points at it, untested here.")
R("  3. A derivation of 'depth = hopping' (V = -t) or of equal springs from the grain rules, with the phase from a flux: the only natural-looking route that could also give delta.")
R("  4. Do not spend more time on: new 'faces' of u^2 = 2 (E280), ensemble/thermal arguments (E281), scalar-only potentials (E263, E287).")
R.save()

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, ax = plt.subplots(figsize=(8.2, 4.4))
labs = [r[0] for r in rows]
x = np.arange(len(rows))
ax.bar(x - 0.2, [r[4] for r in rows], 0.4, color=S1, label="tuning left (bits)")
ax.bar(x + 0.2, [r[5] for r in rows], 0.4, color=S2, label="second quantity predicted (bits)")
ax.axhline(bare, color=MUTED, ls="--")
ax.text(len(rows) - 0.5, bare + 0.4, "bare u^2 = 2 (16.5 bits)", ha="right", fontsize=8, color=INK_2)
ax.set_xticks(x)
ax.set_xticklabels(labs, fontsize=8)
ax.set_ylabel("bits")
ax.set_title("No route removes the tuning of u^2 = 2")
ax.legend(fontsize=8)
save_fig(fig, NAME, "overview")
