"""
r260 - How well do the 'early-free' variants of Lambda (noise suppressed or switched on late) do at the late data test?   (E253)

In r257 the variants whose noise is small early (noise gain a^2, collapsed fraction, switched on at z = 32 or 330) pass the early universe with probability 0.4 to 0.9,
and they pass the lenient '30 % steady' rule at up to 1.6e-4, but no history in 5e6 passed the supernova + DESI BAO test (Delta chi^2 < 4 against the best flat LCDM).
This script gives that late test its own large sample (3e7 histories per variant, started from the stage-1 survivors) and reports the Delta chi^2 distribution.

Standalone: python3 r260_early_free_variants_data_test.py [--n 30000000]
"""
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lam_bench as lb  # noqa: E402
import late_data as ld  # noqa: E402
import r257_lambda_variants as r7  # noqa: E402
from lab import RESULTS, Report  # noqa: E402

NAME = "r260_early_free_variants_data_test"
rep = Report(NAME)
NLATE = int(float(sys.argv[sys.argv.index("--n") + 1])) if "--n" in sys.argv else 30_000_000
CASES = [("pow2", 0.7), ("collapsed", 0.7), ("step3e-2", 0.264), ("step3e-3", 0.264)]


def late(v, alpha, states, nlate, seed):
    idxs = lb.late_index_sets(r7.BG, r7.A_S)
    gain = r7.gain_array(v["gain"])[idxs["k_s"]:]
    reps = max(int(nlate // len(states)), 1)
    per_chunk = max(int(400_000 // reps), 1)
    chis = []
    n = alive_n = today_n = sh30 = 0
    for s0 in range(0, len(states), per_chunk):
        st = np.ascontiguousarray(states[s0:s0 + per_chunk, 1:])
        m = len(st) * reps
        curve = np.zeros((m, r7.NCUR), dtype=np.float32)
        today = np.zeros(m, dtype=np.float32)
        alive = np.zeros(m, dtype=np.float32)
        med = np.zeros((m, 2), dtype=np.float32)
        lb.late_curve_run(len(st), reps, seed + s0, alpha, r7.LNA[idxs["k_s"]], r7.BG["dln"], idxs["nsteps"], st, r7.NCUR, curve, today, alive, gain, v["lam0"],
                          idxs["im0"], idxs["im1"], med)
        hit = (alive > 0) & (today > 0.65) & (today < 0.72)
        n += m
        today_n += int(hit.sum())
        if hit.any():
            rc = curve[hit]
            ratio = rc[:, r7.JZ] / rc[:, -1:]
            sh30 += int(np.all(np.abs(ratio - 1) < 0.3, axis=1).sum())
            chis.append(ld.score_curves(rc, r7.AG, r7.REF["chi"]))
    return n, today_n, sh30, (np.concatenate(chis) if chis else np.array([]))


def main():
    rep.section("Late data test for the early-free variants (3e7 histories each, started from stage-1 survivors)")
    rep(f"  reference: best flat LCDM chi^2 = {r7.REF['chi']:.1f}; Delta chi^2 = chi^2(history) - that (SN + BAO shape, H0, r_d, M marginalised).")
    rep(f"  {'variant':>10s} {'alpha':>6s} {'histories':>10s} {'P(today)':>9s} {'P(30%)':>9s} {'median':>7s} {'min':>6s} {'P(<4)':>9s} {'P(<9)':>9s} {'P(<25)':>9s} {'P(<100)':>9s}  (per history)")
    t0 = time.time()
    for key, alpha in CASES:
        v = next(x for x in r7.VARIANTS if x["key"] == key)
        done, smask, states = r7.stage1(v, alpha, 4_000_000, seed=int(alpha * 1e4) + 17)
        n, today_n, sh30, chis = late(v, alpha, states, NLATE, seed=1234)
        k = lambda x: int((chis < x).sum()) if len(chis) else 0
        med = float(np.median(chis)) if len(chis) else float("nan")
        mn = float(chis.min()) if len(chis) else float("nan")
        rep(f"  {key:>10s} {alpha:6.3f} {n:10.1e} {today_n / n:9.2e} {sh30 / n:9.2e} {med:7.0f} {mn:6.1f} {k(4) / n:9.1e}({k(4)}) {k(9) / n:9.1e}({k(9)}) {k(25) / n:9.1e}({k(25)}) {k(100) / n:9.1e}({k(100)})   [{time.time() - t0:.0f}s]")
        print(f"  {key} alpha={alpha}: hits today {today_n}, d4 {k(4)} ({time.time() - t0:.0f}s)", flush=True)
    rep.save()


if __name__ == "__main__":
    main()
