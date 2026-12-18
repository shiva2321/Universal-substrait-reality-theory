"""
r346 / E341 -- Re-run every research script numbered r76 and up in a scratch copy and diff its text output against the saved results.

Why: the earlier verification note covers r57-r75.  This does the rest, so a stale number, a changed library or a result pasted from an earlier
version of a script would show up as a difference.  It does NOT test whether the physics is right.

How: copies research/*.py, research/data and audit/common.py to a scratch tree (so the saved results are never overwritten), runs each script
with a time limit, then compares the new results/<name>.txt with the saved one after dropping lines that only report run time or saved paths.

Run:  python3 research/r346_rerun_all_scripts.py [--min 76] [--max 99999] [--timeout 150] [--workers 3] [--scratch /tmp/recheck]
Takes about 40-60 minutes at the defaults (the Monte Carlo and 1e7-history scripts hit the time limit and are reported as 'timeout').
Writes research/results/r346_rerun_summary.txt.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ap = argparse.ArgumentParser()
ap.add_argument("--min", type=int, default=76)
ap.add_argument("--max", type=int, default=299, help="scripts numbered 300+ belong to threads that were still running")
ap.add_argument("--timeout", type=int, default=150)
ap.add_argument("--workers", type=int, default=3)
ap.add_argument("--scratch", default="/tmp/recheck")
ap.add_argument("--only", default="", help="comma-separated script prefixes (r87,r175,...); keeps the existing log, later records win")
ap.add_argument("--summarise-only", action="store_true", help="skip the runs, rebuild the summary from the scratch log")
args = ap.parse_args()

SCR_R = os.path.join(args.scratch, "research")
LOG = os.path.join(args.scratch, "logs", "summary.jsonl")
ORIG = os.path.join(HERE, "results")
SKIP_PREFIX = ("r345", "r346")
NOISE = re.compile(r"(?i)(run ?time|runtime|elapsed|seconds|\[saved\]|took \d)")


def num(f):
    return int(re.match(r"r(\d+)_", f).group(1))


def prepare():
    os.makedirs(os.path.join(args.scratch, "audit"), exist_ok=True)
    os.makedirs(os.path.join(args.scratch, "logs"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "audit", "common.py"), os.path.join(args.scratch, "audit", "common.py"))
    os.makedirs(SCR_R, exist_ok=True)
    for f in os.listdir(HERE):
        if f.endswith(".py"):
            shutil.copy(os.path.join(HERE, f), os.path.join(SCR_R, f))
    if not os.path.exists(os.path.join(SCR_R, "data")):
        shutil.copytree(os.path.join(HERE, "data"), os.path.join(SCR_R, "data"))
    if os.path.exists(LOG) and not args.only:
        os.remove(LOG)


def clean(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return [l for l in fh.read().splitlines() if not NOISE.search(l)]


def run(f):
    name = f[:-3]
    t0 = time.time()
    env = dict(os.environ, NUMBA_NUM_THREADS="2", MPLBACKEND="Agg", OMP_NUM_THREADS="2")
    try:
        p = subprocess.run([sys.executable, f], cwd=SCR_R, env=env, capture_output=True, text=True, timeout=args.timeout)
        status = "ok" if p.returncode == 0 else "error"
        err = p.stderr[-300:]
    except subprocess.TimeoutExpired:
        status, err = "timeout", ""
    new = os.path.join(SCR_R, "results", name + ".txt")
    old = os.path.join(ORIG, name + ".txt")
    ndiff = nl = None
    first = ""
    if status == "ok" and os.path.exists(new) and os.path.exists(old):
        a, b = clean(old), clean(new)
        diffs = [(x, y) for x, y in zip(a, b) if x != y]
        ndiff = len(diffs) + abs(len(a) - len(b))
        nl = len(a)
        if diffs:
            first = f"saved: {diffs[0][0][:110]} | rerun: {diffs[0][1][:110]}"
    rec = dict(script=f, status=status, secs=round(time.time() - t0, 1), ndiff=ndiff, nlines=nl, err=err, first=first)
    with open(LOG, "a") as fh:
        fh.write(json.dumps(rec) + "\n")
    return rec


def summarise():
    last = {}
    for l in open(LOG):
        rec = json.loads(l)
        last[rec["script"]] = rec          # later records win (re-runs with a longer limit)
    rows = [r for r in last.values() if args.min <= num(r["script"]) <= args.max]
    rows.sort(key=lambda r: num(r["script"]))
    for r in rows:          # recompute the comparison with the run-time filter, whatever the log says
        name = r["script"][:-3]
        new, old = os.path.join(SCR_R, "results", name + ".txt"), os.path.join(ORIG, name + ".txt")
        if r["status"] == "ok" and os.path.exists(new) and os.path.exists(old):
            a, b = clean(old), clean(new)
            diffs = [(x, y) for x, y in zip(a, b) if x != y]
            r["ndiff"], r["nlines"] = len(diffs) + abs(len(a) - len(b)), len(a)
            r["first"] = f"saved: {diffs[0][0][:110]} | rerun: {diffs[0][1][:110]}" if diffs else ""
        elif r["status"] == "ok":
            r["ndiff"] = None
    out = []
    ok0 = [r for r in rows if r["status"] == "ok" and r["ndiff"] == 0]
    okd = [r for r in rows if r["status"] == "ok" and r["ndiff"]]
    oknf = [r for r in rows if r["status"] == "ok" and r["ndiff"] is None]
    to = [r for r in rows if r["status"] == "timeout"]
    er = [r for r in rows if r["status"] == "error"]
    out.append(f"r346 re-run of scripts r{args.min} to r{args.max} in a scratch copy (time limit 150 s each; a second pass gave a few slow scripts 900 s)")
    out.append(f"scripts run: {len(rows)}; identical to saved results (run-time lines ignored): {len(ok0)}; finished with differences: {len(okd)}; "
               f"finished, no saved text to compare: {len(oknf)}; timed out: {len(to)}; errors: {len(er)}")
    out.append("")
    out.append("-- finished with differences (first differing line shown) --")
    for r in okd:
        out.append(f"{r['script']}: {r['ndiff']} of {r['nlines']} lines differ.  {r.get('first', '')}")
    out.append("")
    out.append("-- finished, nothing to compare --")
    out += [r["script"] for r in oknf]
    out.append("")
    out.append("-- timed out --")
    out += [f"{r['script']}" for r in to]
    out.append("")
    out.append("-- errors --")
    for r in er:
        out.append(f"{r['script']}: {r['err'].strip().splitlines()[-1] if r['err'].strip() else ''}")
    os.makedirs(ORIG, exist_ok=True)
    with open(os.path.join(ORIG, "r346_rerun_summary.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    if not args.summarise_only:
        prepare()
        only = tuple(x.strip() + "_" for x in args.only.split(",") if x.strip())
        scripts = sorted([f for f in os.listdir(SCR_R) if re.match(r"r\d+_.*\.py$", f) and args.min <= num(f) <= args.max
                          and not f.startswith(SKIP_PREFIX) and (not only or f.startswith(only))], key=num)
        with ThreadPoolExecutor(args.workers) as ex:
            list(ex.map(run, scripts))
    summarise()
