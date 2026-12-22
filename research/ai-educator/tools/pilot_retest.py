# -*- coding: utf-8 -*-
"""Step 4.3: re-test of a subset of the owner's pilot labels (intra-rater check).

Design (fixed here before any re-test question is asked):
  - every pilot pair below score 0.875 that the owner labelled "same" (9 pairs),
  - plus 3 pairs drawn at random (seed 20261216) from the pairs below 0.875
    that the owner labelled "different",
  - shuffled with the same seed, IDs R01..R12,
  - shown with the two items in the opposite order from the first round,
  - no scores, no first-round answer, no mark of which group a pair is from.
The first-round file out/pilot-pairs.csv is never changed by this script.

Commands:
  draw                      write out/pilot-retest.csv (refuses if answers exist)
  show                      print the unanswered re-test pairs (no scores)
  answer RID same|different|unsure
  compare                   first answer against re-test answer

Run: python3 -I research/ai-educator/tools/pilot_retest.py <command>
Standard library only. No network.
"""
import csv
import datetime
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "out")
PILOT = os.path.join(OUT, "pilot-pairs.csv")
ITEMS = os.path.join(OUT, "pilot-items-th.csv")
RETEST = os.path.join(OUT, "pilot-retest.csv")
SEED = 20261216
CUT = 0.875
N_DIFFERENT = 3
FIELDS = ["retest_id", "pilot_id", "shown_first", "shown_second", "retest_answer", "answered"]


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(rows):
    with open(RETEST, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def draw():
    if os.path.exists(RETEST) and any(r["retest_answer"] for r in read(RETEST)):
        sys.exit("pilot-retest.csv already holds answers; not overwritten")
    pilot = read(PILOT)
    below = [r for r in pilot if float(r["score"]) < CUT]
    same = sorted(r["pilot_id"] for r in below if r["owner_answer"] == "same")
    diff = sorted(r["pilot_id"] for r in below if r["owner_answer"] == "different")
    rng = random.Random(SEED)
    chosen = same + rng.sample(diff, N_DIFFERENT)
    rng.shuffle(chosen)
    by_id = {r["pilot_id"]: r for r in pilot}
    rows = []
    for i, pid in enumerate(chosen, 1):
        p = by_id[pid]
        rows.append({"retest_id": "R%02d" % i, "pilot_id": pid,
                     "shown_first": p["item_b"], "shown_second": p["item_a"],
                     "retest_answer": "", "answered": ""})
    write(rows)
    print("drew %d pairs: %d first labelled same, %d first labelled different (of %d)" % (
        len(rows), len(same), N_DIFFERENT, len(diff)))


def show():
    items = {r["item_id"]: r for r in read(ITEMS)}
    for r in read(RETEST):
        if r["retest_answer"]:
            continue
        print("== " + r["retest_id"])
        for key in ("shown_first", "shown_second"):
            it = items[r[key]]
            print("  " + " | ".join([it["framework_id"], it["group_th"], it["name_th"],
                                     it["name_orig"], it["gloss_th"]]))


def answer(rid, value):
    if value not in ("same", "different", "unsure"):
        sys.exit("answer must be same, different or unsure")
    rows = read(RETEST)
    hit = [r for r in rows if r["retest_id"] == rid]
    if not hit:
        sys.exit("unknown id " + rid)
    if hit[0]["retest_answer"]:
        sys.exit(rid + " already answered; not overwritten")
    hit[0]["retest_answer"] = value
    hit[0]["answered"] = datetime.datetime.now().astimezone().strftime("%Y-%m-%dT%H:%M:%S%z")
    write(rows)
    print("%s = %s | answered %d of %d" % (rid, value, sum(1 for r in rows if r["retest_answer"]), len(rows)))


def compare():
    pilot = {r["pilot_id"]: r for r in read(PILOT)}
    rows = read(RETEST)
    if any(not r["retest_answer"] for r in rows):
        sys.exit("re-test not complete")
    agree = 0
    print("retest | pilot | score | band | first | retest | agree")
    for r in sorted(rows, key=lambda r: -float(pilot[r["pilot_id"]]["score"])):
        p = pilot[r["pilot_id"]]
        ok = p["owner_answer"] == r["retest_answer"]
        agree += ok
        print("%s | %s | %.4f | %s | %s | %s | %s" % (r["retest_id"], r["pilot_id"], float(p["score"]),
                                                      p["band"], p["owner_answer"], r["retest_answer"],
                                                      "yes" if ok else "NO"))
    print()
    print("agreement: %d of %d" % (agree, len(rows)))
    for first in ("same", "different"):
        sub = [r for r in rows if pilot[r["pilot_id"]]["owner_answer"] == first]
        kept = sum(1 for r in sub if r["retest_answer"] == first)
        print("first answer %s: %d pairs, %d kept, %d changed" % (first, len(sub), kept, len(sub) - kept))


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "draw":
        draw()
    elif cmd == "show":
        show()
    elif cmd == "answer" and len(sys.argv) == 4:
        answer(sys.argv[2], sys.argv[3])
    elif cmd == "compare":
        compare()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
