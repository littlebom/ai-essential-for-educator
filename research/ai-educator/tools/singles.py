#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Step 6 round 3: single-item units.

  stage-a   singles that reach the asking rule of round 2 (an item pair at the
            threshold with another unit, an owner 'same' pilot pair, or a model
            merge / note). Writes out/singles-stage-a.csv: one question per
            single (or per pair of singles), the destinations offered, the
            option order and the batch. Order of questions and of options is
            drawn with a fixed seed.
  stage-b   singles that are still single-item units after the decisions on
            file, by occupation. Writes out/singles-stage-b.csv.

Nothing here decides anything: decisions go to structure-decisions.csv through
review.py.
"""
import collections
import csv
import hashlib
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import structure as st  # noqa: E402

SEED_A = 2026121603
MAX_DEST = 3
BATCH = 4


def stage_a_questions(S):
    u = S["units"]
    cand = [r for r in st.candidate_rows(S) if r["size_a"] == 1 or r["size_b"] == 1]
    to_multi, to_single = collections.defaultdict(list), collections.defaultdict(list)
    for r in cand:
        if S["origin"][r["unit_a"]] == S["origin"][r["unit_b"]]:
            continue  # two parts of a cluster the owner split in round 1: not asked, as in round 2
        for s, o, so in ((r["unit_a"], r["unit_b"], r["size_b"]), (r["unit_b"], r["unit_a"], r["size_a"])):
            if len(u[s]) != 1:
                continue
            (to_multi if so > 1 else to_single)[s].append((o, r))
    qs = []
    for s in sorted(to_multi):
        ranked = sorted(to_multi[s], key=lambda x: (-len(x[1]["owner"]), -x[1]["links"], -(x[1]["max"] or 0)))
        qs.append({"kind": "single_to_unit", "single": s, "other_single": "",
                   "shown": [o for o, _ in ranked[:MAX_DEST]], "omitted": [o for o, _ in ranked[MAX_DEST:]],
                   "rows": dict(ranked),
                   "single_candidates": sorted(o for o, _ in to_single.get(s, []))})
    done = set()
    for s in sorted(to_single):
        for o, r in to_single[s]:
            if s in to_multi or o in to_multi or (o, s) in done:
                continue
            done.add((s, o))
            qs.append({"kind": "two_singles", "single": s, "other_single": o, "shown": [], "omitted": [],
                       "rows": {o: r}, "single_candidates": [o]})
    return qs


def cmd_stage_a(args):
    S = st.load()
    items, fam, props, names = st.tables()
    u = S["units"]
    qs = stage_a_questions(S)
    rng = random.Random(SEED_A)
    rng.shuffle(qs)
    for q in qs:
        opts = (["merge:" + d for d in q["shown"]] if q["kind"] == "single_to_unit" else ["merge_two"]) + ["keep_single"]
        rng.shuffle(opts)
        q["options"] = opts + ["skip"]
    batches, left = [], qs[:]
    while left:
        batch, used, rest = [], set(), []
        for q in left:
            units = {q["single"], q["other_single"]} | set(q["shown"])
            units.discard("")
            if len(batch) < BATCH and not units & used:
                batch.append(q)
                used |= units
            else:
                rest.append(q)
        batches.append(batch)
        left = rest
    dest = os.path.join(st.OUT, "singles-stage-a.csv")
    n = 0
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["question", "batch", "kind", "single", "item_id", "framework_id", "occupation", "other_single",
                    "destinations_shown", "destinations_omitted", "links_per_destination", "owner_same_pilot_pairs",
                    "model", "sources_in_both_per_destination", "single_candidates", "option_order"])
        for b, batch in enumerate(batches, 1):
            for q in batch:
                n += 1
                q["id"] = "S%02d" % n
                i = u[q["single"]][0]
                keys = q["shown"] or [q["other_single"]]
                w.writerow([q["id"], b, q["kind"], q["single"], i, items[i]["framework_id"], items[i]["occupation"],
                            q["other_single"], "|".join(q["shown"]), "|".join(q["omitted"]),
                            "|".join("%s=%d" % (d, q["rows"][d]["links"]) for d in keys),
                            "|".join("%s=%s" % (d, "+".join(q["rows"][d]["owner"])) for d in keys if q["rows"][d]["owner"]),
                            "|".join("%s=%s" % (d, "+".join(q["rows"][d]["model"])) for d in keys if q["rows"][d]["model"]),
                            "|".join("%s=%s" % (d, "+".join(q["rows"][d]["both"])) for d in keys if q["rows"][d]["both"]),
                            "|".join(q["single_candidates"]), " | ".join(q["options"])])
                print("%s batch %d | %s %s (%s, %s) %s | shown %s | omitted %s | options %s" % (
                    q["id"], b, q["single"], i, items[i]["framework_id"], items[i]["occupation"],
                    ("+ " + q["other_single"]) if q["other_single"] else "", " ".join(q["shown"]) or "-",
                    " ".join(q["omitted"]) or "-", " | ".join(q["options"])))
    singles = {q["single"] for q in qs} | {q["other_single"] for q in qs if q["other_single"]}
    print("questions: %d | singles covered: %d | batches: %s" % (len(qs), len(singles), [len(b) for b in batches]))
    print("wrote out/singles-stage-a.csv | sha256", hashlib.sha256(open(dest, "rb").read()).hexdigest())


def cmd_stage_b(args):
    S = st.load()
    items, fam, props, names = st.tables()
    u = S["units"]
    dest = os.path.join(st.OUT, "singles-stage-b.csv")
    rows = []
    for uid, ids in u.items():
        if len(ids) != 1:
            continue
        it = items[ids[0]]
        rows.append([it["occupation"], it["framework_id"], uid, ids[0], it["name_en"], it["gloss_en"],
                     S["status"].get(uid, "open")])
    rows.sort()
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["occupation", "framework_id", "unit", "item_id", "name_en", "gloss_en", "status"])
        w.writerows(rows)
    print("single-item units:", len(rows), dict(collections.Counter(r[0] for r in rows)))
    print("by status:", dict(collections.Counter(r[6] for r in rows)))
    print("wrote out/singles-stage-b.csv | sha256", hashlib.sha256(open(dest, "rb").read()).hexdigest())


def main():
    cmds = {"stage-a": cmd_stage_a, "stage-b": cmd_stage_b}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        sys.exit(__doc__)
    cmds[sys.argv[1]](sys.argv[2:])


if __name__ == "__main__":
    main()
