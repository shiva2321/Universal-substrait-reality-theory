"""
r261 - Constant Lambda_0 plus the everpresent noise: early limits and late data together, against the noise coupling alpha.   (E253)

Lambda = Lambda_0 + alpha S / V with Lambda_0 chosen for Omega_L = 0.685 without noise (lam0 = 2.056 in units H_ref^2).  Lambda_0 is an INPUT here.
Early (stage 1, exact full feedback, 4e6 histories per alpha): the L1, L1b, L2, L3 probabilities of r255.  Late (stage 2 from the stage-1 survivors, 1e6 histories):
Omega_L today in 0.65-0.72, SN + DESI BAO Delta chi^2 < 4 against the best flat LCDM, z < 50 limit.

Standalone: python3 r261_const_plus_noise.py
"""
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lam_bench as lb  # noqa: E402
import r257_lambda_variants as r7  # noqa: E402
from lab import Report  # noqa: E402

NAME = "r261_const_plus_noise"
rep = Report(NAME)
ALPHAS = (0.0005, 0.001, 0.002, 0.004, 0.008, 0.016, 0.03)


def main():
    v = dict(key="const", desc="constant Lambda_0 + noise", gain=("one",), lam0=r7.LAM0_STD, notch=None)
    rep.section("Constant Lambda_0 + alpha S / V: early limits (stage 1) and late data test (stage 2), against alpha")
    rep(f"  {'alpha':>7s} {'L1':>9s} {'L1b':>9s} {'L2':>9s} {'L3':>9s} | {'today':>8s} {'dchi<4':>9s} {'z<50':>8s} | {'joint L1':>9s} {'joint L1b':>9s} {'joint L2':>9s}   (joint = early level x P(dchi2 < 4 and z<50))")
    t0 = time.time()
    for a in ALPHAS:
        done, smask, states = r7.stage1(v, a, 4_000_000, seed=int(a * 1e5) + 5)
        L = [r7.level_prob(dict(smask=smask, done=done), nm) for nm in lb.LEVELS]
        c = r7.stage2(v, a, states, 1_000_000, seed=77)
        n = c["n"]
        p_d = c["d4e"] / n
        rep(f"  {a:7.4f} {L[0]:9.2e} {L[1]:9.2e} {L[2]:9.2e} {L[3]:9.2e} | {c['today'] / n:8.2e} {c['d4'] / n:9.2e} {c['ede3'] / max(c['today'], 1):8.2e} | {L[0] * p_d:9.2e} {L[1] * p_d:9.2e} {L[2] * p_d:9.2e}   [{time.time() - t0:.0f}s]")
        print(f"  alpha={a}: done {time.time() - t0:.0f}s", flush=True)
    rep("  'z<50' column = fraction of the histories with Omega_L today in range that also pass the |Omega| < 2 % limit for z = 9-49.")
    rep.save()


if __name__ == "__main__":
    main()
