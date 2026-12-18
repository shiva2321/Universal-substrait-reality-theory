"""
r288 / E283 -- How many 'natural principles' give u^2 = 2, and how surprising is that?  A census of families with one
dimensionless ratio, and a null built from random small algebraic families.

A principle for u^2 = 2 usually reads: 'u^2 = f(rho) for a ratio rho (spring ratio, defect depth over hopping, Poisson ratio ...), and
rho takes a natural value (1, 1/2, 2, ...)'.  Because f is algebraic with small integers, f(rho) = 2 at a NATURAL rho is not rare: u^2 = 2
is one low-height algebraic equation and its root is often a simple rational.  This script
  A. lists the families found in E280-E282 and a few from earlier entries (E263, E268), and what natural values give,
  B. builds a null: random families u^2 = c (a + b rho)^p / (d + e rho)^q with small integers, and measures how often one of five natural
     ratios {1/3, 1/2, 1, 2, 3} (or their negatives for the defect-type) gives EXACTLY the target 2 -- and the same for the targets 1, 3, 4,
  C. converts to bits: what a hit is worth against the 16-bit cost of u^2 = 2 as a bare input.

Run: python3 research/r288_principle_census_and_null.py     (about 20 s)
"""
import itertools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r288_principle_census_and_null"
R = Report(NAME)
rng = np.random.default_rng(288)
TOL = 1e-9


def xdef(r):                      # defect ring: ground state ratio x(V/t)
    return (r + 1 + math.sqrt((r + 1) ** 2 + 8)) / 4.0


# (name, entry, natural parameter values, function u^2(parameter))
FAMS = [
    ("zero-point cluster, rho = kappa/k0", "E281", [1 / 3, 1 / 2, 1, 2, 3], lambda r: 4 / math.sqrt(1 + 3 * r)),
    ("thermal cluster, rho = kappa/k0", "E281", [1 / 3, 1 / 2, 1, 2, 3], lambda r: 4 / (1 + 3 * r)),
    ("chiral one-quantum-each, rho = kappa/k0", "E281", [1 / 3, 1 / 2, 1, 2, 3], lambda r: 2 / math.sqrt(1 + 3 * r)),
    ("defect on 3-ring, V/t", "E282", [-3, -2, -1, -1 / 2, -1 / 3], lambda r: 4 * xdef(r) ** 2),
    ("elastic, equal vol/shape ENERGY, K/mu = 2/3 (nu = 0)", "E280", [1 / 3, 1 / 2, 2 / 3, 1, 2], lambda r: 3 * r),
    ("elastic, thermal 6-dof, K/mu", "E280", [1 / 3, 1 / 2, 2 / 3, 1, 2], lambda r: 15 * r),
    ("DeWitt/Horava kinetic null, lambda_K", "E280", [1 / 3, 1 / 2, 2 / 3, 1, 3 / 2], lambda r: 6 * r - 2),
    ("Gamma shape of the sqrt-masses, kappa (exponential = 1)", "E280", [1 / 2, 1, 2, 3, 4], lambda r: 2 / r),
    ("U(3) quartic, ratio B/C (x* = -B/(6C))", "E263", [-2, -3, -4, -5, -6], lambda r: 2 * (1 - (-r / 6)) / (-r / 6)),
    ("n-site tetrahedron K_{n+1} equal springs, n", "E281", [2, 3, 4, 5, 6], lambda n: 2 * (n - 1) / math.sqrt(1 + n * 1.0) * 1.0),
]
R.section("A. Census of families and what their natural values give for u^2 (target 2)")
hits = 0
for name, ent, nat, f in FAMS:
    vals = []
    for r in nat:
        try:
            vals.append(f(r))
        except Exception:
            vals.append(float("nan"))
    hit = [r for r, v in zip(nat, vals) if abs(v - 2) < TOL]
    hits += 1 if hit else 0
    R(f"  {name:62s} [{ent}]  u^2 at {nat}: {[round(v, 4) for v in vals]}   {'HIT at ' + str(hit) if hit else 'no hit'}")
R(f"  families with an exact hit at a natural value: {hits} of {len(FAMS)}")
R("  CAUTION: every family here was written down AFTER the target 2 was known, so the hit fraction is a biased count (a garden of forking paths).")
R("  The n-site row uses D/S = (n-1)/sqrt(1+n rho) with rho = 1 and u^2 = 2 D/S (it hits at n = 3).")

R.section("B. Null: random small algebraic families, exact hits at a natural ratio")
NAT = [1 / 3, 1 / 2, 1, 2, 3]
coefs = [0, 1, 2, 3]
cs = [1, 2, 3, 4, 6]
ps = [0.5, 1, 2]
qs = [0, 0.5, 1]
total = 0
hit_by_target = {1: 0, 2: 0, 3: 0, 4: 0, 6: 0}
any_integer = 0
for a_, b_, d_, e_ in itertools.product(coefs, coefs, coefs, coefs):
    if b_ == 0 and e_ == 0:
        continue
    for c_, p_, q_ in itertools.product(cs, ps, qs):
        ok = True
        vals = []
        for r in NAT:
            num = a_ + b_ * r
            den = d_ + e_ * r
            if num <= 0 or den <= 0:
                ok = False
                break
            vals.append(c_ * num ** p_ / den ** q_)
        if not ok:
            continue
        total += 1
        got = False
        for T in hit_by_target:
            if any(abs(v - T) < TOL for v in vals):
                hit_by_target[T] += 1
                got = True
        any_integer += got
R(f"  {total} random families (c (a + b rho)^p / (d + e rho)^q, a,b,d,e in 0..3, c in {{1,2,3,4,6}}, p in {{1/2,1,2}}, q in {{0,1/2,1}}), natural rho in {{1/3,1/2,1,2,3}}")
for T, h in hit_by_target.items():
    R(f"   probability that a family hits u^2 = {T} exactly at some natural rho: {h / total * 100:5.2f} %")
R(f"   any of the integer targets 1,2,3,4,6: {any_integer / total * 100:5.2f} %")
p2 = hit_by_target[2] / total
R(f"  so a family with ONE natural ratio hits the target 2 at about {p2 * 100:.1f} % by algebra alone.")
for k in (5, 10, 20, 30):
    R(f"   with k = {k:2d} independently chosen families: P(at least one hit) = {(1 - (1 - p2) ** k) * 100:5.1f} %")

R.section("C. What a hit is worth, in bits")
width = 2 * 1.5e-5
span = 4.0
bits_input = -math.log2(width / span)
R(f"  u^2 = 2 as a bare input: window {width:.1e} out of a range of {span}: {bits_input:.1f} bits (E260 quotes ~16 after choosing the family of relations)")
R(f"  a principle with one natural ratio replaces it by: pick the family (log2 of ~{len(FAMS)} to 30 = {math.log2(len(FAMS)):.1f}-{math.log2(30):.1f} bits)")
R(f"     + pick the natural value (log2 5 = {math.log2(5):.1f} bits) + the unproved steps (ensemble -> triple, exactness 1e-5) = about 6-8 bits")
R(f"  net gain: about {bits_input - 8:.0f} to {bits_input - 6:.0f} bits IF the family is real.  But the family count is a look-elsewhere factor that")
R(f"  I cannot bound, and the null above says hits at natural ratios are generic ({p2 * 100:.1f} % per family), so a hit is weak evidence by itself.")
pk = 1 - (1 - p2) ** len(FAMS)
R(f"  evidence carried by the hits: under the null (u^2 = 2 is just an input) the chance of finding at least one hit in {len(FAMS)} searched families is {pk * 100:.0f} %;")
R(f"  if a principle existed the chance would be ~100 %.  Likelihood ratio {1 / pk:.2f} = {math.log2(1 / pk):.1f} bits: finding that a natural family hits 2 adds only that much")
R("  to what the 1e-5 coincidence itself already says (E260: something forces u^2 = 2, or luck at ~1e-5).  The hits are suggestions of where to look,")
R("  and no one of them is made more likely than the others by the search.")
R("  A principle is credible only with a SECOND prediction that the bare input does not give.  Candidates checked in E280-E282:")
R("   - the phase delta (E282: the ring needs flux ~1.000 rad and V = -0.126 t, no natural value),")
R("   - the tau mass (the same 1776.969 MeV as plain Koide: no discrimination),")
R("   - neutrino or quark triples (E264: they need other ratios).  None.")
R.save()

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

style(plt)
fig, ax = plt.subplots(figsize=(6.6, 4.2))
ts = list(hit_by_target)
ax.bar([str(t) for t in ts], [hit_by_target[t] / total * 100 for t in ts], color=[S2 if t == 2 else MUTED for t in ts])
ax.set_xlabel("target value of u^2")
ax.set_ylabel("% of random small algebraic families\nthat hit it exactly at a natural ratio")
ax.set_title("A hit at a natural ratio is generic, 2 is not special")
save_fig(fig, NAME, "overview")
