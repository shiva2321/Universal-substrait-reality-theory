# E510: three lepton families from edge modes (r515)

Question: can one protected edge mode, with three layer counts / boundaries, give e, mu, tau?

Setup: edge-mode mass m = M0 exp(-L/xi) (checked on a Kitaev chain: E0 falls exponentially, xi = 1.4 at mu=1, 3.4 at mu=1.5). Lepton exponents differ by 5.33160 and 2.82243, ratio 1.88901 +- 0.00003 (tau error dominates).

Result:
- Three integer layer counts with one shared xi need the ratio to be a/b with small integers. No pair with a+b <= 200 matches within 3 sigma. Closest is 17:9, which misses by 3.5 sigma (same as E435/E438).
- Chance check: a random ratio gets an integer fit 0.3% (a+b<=20), 1.3% (<=40), 6% (<=100) of the time. So even a hit at large counts would mean little.
- Inputs: xi (or M0/xi), plus three layer counts = 4-5 numbers for 3 masses. More inputs than outputs. Koide is not extra: it follows from the two ratios (E436 correction).
- Verdict: the edge mode explains why ONE lepton is light (e^-51 from ~37 sites), not why there are three or their ratios. Families as layers = labels, no prediction. No A/B split.

Files: r515_edge_families.py, r515_output.txt. Not done: coupled multi-wall chains with level repulsion (could give non-integer spacing), 3D version.
