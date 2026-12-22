# -*- coding: utf-8 -*-
"""Step 6: record the owner's structure decisions and show what is left.

The proposal files (out/proposals.csv, out/clusters.csv) are never edited.
Every ruling is appended to structure-decisions.csv (append-only log):
  seq, recorded_at, round, target, decision, detail, comment, asked_as, decided_by

  target    a cluster id (C001 ...) or a part of one (C002a, C002b after a split)
  decision  keep | rename | define | split | merge | separate | drop | place | defer
  detail    split: the parts as  a=ID;ID|b=ID;ID
            merge: the id it is merged into
            separate: the other unit; the owner ruled the two are not one skill
            rename: the accepted Thai name (English after " / " when given)
            define: the accepted one-sentence Thai definition
            place: core, or occupation codes joined by |
            (target source:ID with place = the occupation of a whole source whose
            items are "unassigned" in items.csv)
  rename, define and place describe a unit and leave its status as it is.
  A later row for the same target replaces an earlier one; both stay on file.

Commands
  decide TARGET DECISION [--detail ..] [--comment ..] [--round ..] [--asked ..]
  status                 counts of latest decisions and the targets without one
  show TARGET            the proposal, its items and its split/merge suggestions

Run: python3 -I research/ai-educator/tools/review.py status
Standard library only. No network.
"""
import argparse
import collections
import csv
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
LOG = os.path.join(ROOT, "structure-decisions.csv")
FIELDS = ["seq", "recorded_at", "round", "target", "decision", "detail", "comment", "asked_as", "decided_by"]
DECISIONS = ("keep", "rename", "define", "split", "merge", "separate", "drop", "place", "defer", "move")
ATTR = ("rename", "define", "place")


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def log_rows():
    return read(LOG) if os.path.exists(LOG) else []


def cmd_decide(a):
    if a.decision not in DECISIONS:
        sys.exit("decision must be one of " + ", ".join(DECISIONS))
    if a.decision in ("split", "merge", "separate", "rename", "define", "place", "move") and not a.detail:
        sys.exit(a.decision + " needs --detail")
    rows = log_rows()
    new = not os.path.exists(LOG)
    with open(LOG, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow({"seq": len(rows) + 1, "recorded_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                    "round": a.round, "target": a.target, "decision": a.decision, "detail": a.detail,
                    "comment": a.comment, "asked_as": a.asked, "decided_by": a.by})
    print("%d | %s | %s | %s" % (len(rows) + 1, a.target, a.decision, a.detail))


def latest():
    """latest structural decision and latest placement per target"""
    struct, place = collections.OrderedDict(), collections.OrderedDict()
    for r in log_rows():
        if r["decision"] == "separate":
            # as in structure.py: a later "separate" between a unit and the unit
            # it was merged into cancels that merge
            for t, d in ((r["target"], r["detail"]), (r["detail"], r["target"])):
                m = struct.get(t)
                if m is not None and m["decision"] == "merge" and m["detail"] == d:
                    del struct[t]
            continue
        if r["decision"] == "move":
            continue   # structure.py applies it; it is not a unit's status
        if r["decision"] == "place":
            place[r["target"]] = r
        elif r["decision"] not in ATTR:
            struct[r["target"]] = r
    return struct, place


def cmd_status(a):
    props = read(os.path.join(OUT, "proposals.csv"))
    struct, place = latest()
    print("rows in the decision log:", len(log_rows()))
    print("latest structural decisions:", dict(collections.Counter(r["decision"] for r in struct.values())))
    print("placements:", len(place))
    for label, sel in (("clusters with 2 or more items", [p for p in props if int(p["size"]) > 1]),
                       ("single-item clusters", [p for p in props if int(p["size"]) == 1])):
        todo = [p["cluster_id"] for p in sel if p["cluster_id"] not in struct]
        print("%s: %d | without a decision: %d %s" % (label, len(sel), len(todo), " ".join(todo[:40])))


def cmd_show(a):
    props = {r["cluster_id"]: r for r in read(os.path.join(OUT, "proposals.csv"))}
    items = {r["item_id"]: r for r in read(os.path.join(ROOT, "items.csv"))}
    p = props[a.target]
    print("%s | %s | %s" % (p["cluster_id"], p["name_th"], p["name_en"]))
    print("definition:", p["definition_th"])
    print("size %s | sources %s | independent %s | rule %s | occupations %s" % (
        p["size"], p["n_sources"], p["n_independent_sources"], p["default_rule"], p["occupations"]))
    for i in p["items"].split("|"):
        it = items[i]
        print("  %s | %s | %s | %s" % (i, it["occupation"], it["name_en"] or it["name_orig"], it["gloss_en"]))
    for k in ("split", "merge"):
        if p[k]:
            print(k + ":")
            for s in json.loads(p[k]):
                print("  ", json.dumps(s, ensure_ascii=False))
    if p["note_th"]:
        print("note:", p["note_th"])


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd")
    d = sub.add_parser("decide")
    d.add_argument("target")
    d.add_argument("decision")
    d.add_argument("--detail", default="")
    d.add_argument("--comment", default="")
    d.add_argument("--round", default="1")
    d.add_argument("--asked", default="chat dialog")
    d.add_argument("--by", default="owner")
    sub.add_parser("status")
    s = sub.add_parser("show")
    s.add_argument("target")
    a = ap.parse_args()
    {"decide": cmd_decide, "status": cmd_status, "show": cmd_show}.get(a.cmd, lambda _: ap.print_help())(a)


if __name__ == "__main__":
    main()
