# -*- coding: utf-8 -*-
"""Step 4.3: analyse the owner's pilot labels.

Reads out/pilot-pairs.csv (owner_answer = same | different | unsure) and prints
  1. the answers per score band,
  2. for each candidate threshold (the lower edge of each band): how many
     sampled pairs lie at or above it, the weighted precision, and a
     conservative lower bound,
  3. every pair sorted by score with its answer.
Writes out/pilot-analysis.csv (one row per candidate threshold).

Weighted precision at threshold t = sum over bands at or above t of
(pairs in band x share of "same" among the band's answered pairs) divided by
the sum of pairs in those bands. "unsure" answers are left out of the share.

Lower bound: for each band the lower end of the 95% Wilson interval of its
share of "same", then the same band-size weighting. This is conservative (it
takes every band at its lower end at once); it is reported next to the point
estimate, not instead of it.

With --drop-changed (owner's ruling of 2026-12-16): pairs whose answer in the
re-test (out/pilot-retest.csv) differs from the first answer are left out, and
the result goes to out/pilot-analysis-excl-changed.csv. out/pilot-pairs.csv and
out/pilot-analysis.csv (all first answers) are not touched by that run.

Run: python3 -I research/ai-educator/tools/pilot_analyze.py [--drop-changed]
Standard library only. No network.
"""
import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "out")
PILOT = os.path.join(OUT, "pilot-pairs.csv")
RETEST = os.path.join(OUT, "pilot-retest.csv")
RESULT = os.path.join(OUT, "pilot-analysis.csv")
RESULT_DROP = os.path.join(OUT, "pilot-analysis-excl-changed.csv")
Z = 1.959964


def wilson_low(k, n):
    if n == 0:
        return 0.0
    p = k / n
    den = 1 + Z * Z / n
    centre = p + Z * Z / (2 * n)
    half = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n))
    return max(0.0, (centre - half) / den)


def main():
    with open(PILOT, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    missing = [r["pilot_id"] for r in rows if r["owner_answer"] not in ("same", "different", "unsure")]
    if missing:
        sys.exit("unanswered pairs: " + ", ".join(missing))

    result = RESULT
    if sys.argv[1:] == ["--drop-changed"]:
        with open(RETEST, encoding="utf-8", newline="") as f:
            retest = {r["pilot_id"]: r["retest_answer"] for r in csv.DictReader(f)}
        if any(a not in ("same", "different", "unsure") for a in retest.values()):
            sys.exit("re-test is not complete")
        first = {r["pilot_id"]: r["owner_answer"] for r in rows}
        changed = sorted(p for p, a in retest.items() if first[p] != a)
        rows = [r for r in rows if r["pilot_id"] not in changed]
        result = RESULT_DROP
        print("dropped (answer changed in re-test):", ", ".join(changed), "| pairs left:", len(rows))
    elif sys.argv[1:]:
        sys.exit("usage: pilot_analyze.py [--drop-changed]")

    bands = {}
    for r in rows:
        b = bands.setdefault(r["band"], {"lo": float(r["band"].split("-")[0]),
                                         "pairs": int(r["band_pairs"]),
                                         "same": 0, "different": 0, "unsure": 0})
        b[r["owner_answer"]] += 1
    order = sorted(bands, key=lambda k: bands[k]["lo"])

    print("answers:", {a: sum(bands[k][a] for k in order) for a in ("same", "different", "unsure")})
    print()
    print("band | pairs in band | sampled | same | different | unsure | share same | Wilson low | est. same pairs in band")
    for k in order:
        b = bands[k]
        n = b["same"] + b["different"]
        share = b["same"] / n if n else float("nan")
        print("%s | %d | %d | %d | %d | %d | %.3f | %.3f | %.0f" % (
            k, b["pairs"], n + b["unsure"], b["same"], b["different"], b["unsure"],
            share, wilson_low(b["same"], n), b["pairs"] * share if n else float("nan")))

    print()
    print("threshold | pairs at or above | sampled at or above | same | weighted precision | weighted Wilson low | unweighted share")
    out_rows = []
    for k in order:
        t = bands[k]["lo"]
        sel = [bands[j] for j in order if bands[j]["lo"] >= t]
        pop = sum(b["pairs"] for b in sel)
        n = sum(b["same"] + b["different"] for b in sel)
        same = sum(b["same"] for b in sel)
        wp = sum(b["pairs"] * b["same"] / (b["same"] + b["different"]) for b in sel if b["same"] + b["different"]) / pop
        wl = sum(b["pairs"] * wilson_low(b["same"], b["same"] + b["different"]) for b in sel) / pop
        print("%.3f | %d | %d | %d | %.3f | %.3f | %.3f" % (t, pop, n, same, wp, wl, same / n if n else float("nan")))
        out_rows.append({"threshold": "%.3f" % t, "pairs_at_or_above": pop, "sampled_at_or_above": n,
                         "same": same, "weighted_precision": "%.4f" % wp,
                         "weighted_wilson_low": "%.4f" % wl,
                         "passes_rule": "yes" if (wp >= 0.9 and n >= 5) else "no"})
    with open(result, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0]))
        w.writeheader()
        w.writerows(out_rows)

    print()
    print("pairs by score (high to low):")
    for r in sorted(rows, key=lambda r: -float(r["score"])):
        print("%s | %.4f | %s | %s | %s | %s" % (r["pilot_id"], float(r["score"]), r["band"],
                                                 r["owner_answer"], r["framework_a"], r["framework_b"]))
    print()
    print("wrote", os.path.relpath(result, os.path.dirname(os.path.dirname(HERE))))


if __name__ == "__main__":
    main()
