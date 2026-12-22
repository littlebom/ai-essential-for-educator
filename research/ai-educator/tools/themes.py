#!/usr/bin/env python3
"""Stage B of round 3: check Claude's theme proposals for the remaining single items.

    python3 -I tools/themes.py check     validate structure-theme-proposals.csv against the
                                         current structure, compute support and score ranges,
                                         draw the option order, write out/theme-proposals-check.csv
    python3 -I tools/themes.py show G    print one group with its items (and its destination)

The proposals are Claude's reading of item names and glosses. They do not come from the
0.875 threshold; the score columns show how far below it each group sits.
"""
import csv
import hashlib
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import structure as st

SEED_B = 2026121604
SRC = os.path.join(st.ROOT, "structure-theme-proposals.csv")


def scores():
    d = {}
    with open(os.path.join(st.OUT, "pairs.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            d[frozenset((r["item_a"], r["item_b"]))] = float(r["score"])
    return d


def rng_stats(pairs, sc):
    vals = [sc[frozenset(p)] for p in pairs if frozenset(p) in sc]
    missing = len(pairs) - len(vals)
    if not vals:
        return 0, missing, "", "", 0
    return len(vals), missing, "%.3f" % min(vals), "%.3f" % max(vals), sum(1 for v in vals if v >= st.THRESHOLD)


def rows():
    with open(SRC, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def cmd_check(args):
    items, fam, props, names = st.tables()
    S = st.load()
    U = S["units"]
    sc = scores()
    rnd = random.Random(SEED_B)
    seen = {}
    out = []
    problems = []
    for r in rows():
        units = [u for u in r["units"].split(";") if u]
        for u in units:
            if u not in U:
                problems.append("%s: %s is not a current unit" % (r["group"], u))
            elif len(U[u]) != 1:
                problems.append("%s: %s is not a single item" % (r["group"], u))
            if u in seen:
                problems.append("%s: %s already in %s" % (r["group"], u, seen[u]))
            seen[u] = r["group"]
        for u in [x for x in r["less_sure_units"].split(";") if x]:
            if u not in units:
                problems.append("%s: less_sure unit %s not in group" % (r["group"], u))
        ids = [U[u][0] for u in units if u in U]
        if r["kind"] == "join_unit":
            dest = r["destination"]
            if dest not in U or len(U[dest]) < 2:
                problems.append("%s: destination %s is not a multi-item unit" % (r["group"], dest))
                continue
            dest_ids = U[dest]
            pairs = [(a, b) for a in ids for b in dest_ids]
            before = st.support(dest_ids, items, fam)[1]
            after_ids = dest_ids + ids
        else:
            if r["destination"]:
                problems.append("%s: new_unit with a destination" % r["group"])
            pairs = [(a, b) for k, a in enumerate(ids) for b in ids[k + 1:]]
            before = ""
            after_ids = ids
        n, missing, lo, hi, at = rng_stats(pairs, sc)
        fw, indep, fams, occ = st.support(after_ids, items, fam)
        order = ["accept", "reject"]
        rnd.shuffle(order)
        out.append({
            "group": r["group"], "block": r["block"], "kind": r["kind"], "destination": r["destination"],
            "units": r["units"], "item_ids": ";".join(ids),
            "frameworks": ";".join(sorted({items[i]["framework_id"] for i in ids})),
            "n_items_proposed": len(ids), "size_if_accepted": len(after_ids),
            "independent_sources_before": before, "independent_sources_if_accepted": indep,
            "occupations_if_accepted": st.occ_text(occ),
            "scored_pairs": n, "pairs_without_score": missing, "score_min": lo, "score_max": hi,
            "pairs_at_threshold": at, "option_order": "|".join(order + ["skip"]),
        })
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print("  ", p)
        sys.exit(1)
    dest = os.path.join(st.OUT, "theme-proposals-check.csv")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    singles = [u for u in U if len(U[u]) == 1]
    print("groups: %d | new_unit %d | join_unit %d" % (
        len(out), sum(1 for o in out if o["kind"] == "new_unit"), sum(1 for o in out if o["kind"] == "join_unit")))
    print("single items now: %d | in a proposed group: %d | not in any group: %d" % (
        len(singles), len(seen), len(singles) - len(seen)))
    for o in out:
        print("%-4s %-9s %-5s n=%d size=%d ind %s->%s | pairs %d (no score %d) min %s max %s at>=thr %d | %s" % (
            o["group"], o["kind"], o["destination"] or "-", o["n_items_proposed"], o["size_if_accepted"],
            o["independent_sources_before"] or "-", o["independent_sources_if_accepted"],
            o["scored_pairs"], o["pairs_without_score"], o["score_min"], o["score_max"],
            o["pairs_at_threshold"], o["option_order"]))
    print("not grouped:", " ".join(sorted(u for u in singles if u not in seen)))
    for path in (SRC, dest):
        print(os.path.relpath(path, st.ROOT), "| sha256", hashlib.sha256(open(path, "rb").read()).hexdigest())


def cmd_show(args):
    items, fam, props, names = st.tables()
    S = st.load()
    U = S["units"]
    for r in rows():
        if r["group"] != args[0]:
            continue
        print(r["group"], r["kind"], r["destination"], "|", r["working_name_th"])
        for u in r["units"].split(";"):
            i = U[u][0]
            print("  %s %s occ %s | %s | %s" % (u, i, items[i]["occupation"], items[i]["name_en"], items[i]["gloss_en"]))
        if r["destination"]:
            d = r["destination"]
            print("  destination %s | %s | items %d" % (d, st.unit_name(S, d, props, names)[0], len(U[d])))
            for i in U[d]:
                print("     %s occ %s | %s" % (i, items[i]["occupation"], items[i]["name_en"]))


ANS = os.path.join(st.OUT, "theme-answers.csv")
ANS_FIELDS = ["seq", "recorded_at", "group", "kind", "destination", "option_order", "answer",
              "excluded_units", "units_merged", "decision_rows", "note"]


def cmd_record(args):
    """record GROUP ANSWER [--without U1;U2] [--note TEXT] [--by WHO] [--asked TEXT]
    ANSWER: accept | accept_without | reject | skip"""
    import subprocess
    import time
    group, answer = args[0], args[1]
    without, note = [], ""
    if "--without" in args:
        without = [u for u in args[args.index("--without") + 1].split(";") if u]
    if "--note" in args:
        note = args[args.index("--note") + 1]
    by, asked_override = "owner", ""
    if "--by" in args:
        by = args[args.index("--by") + 1]
    if "--asked" in args:
        asked_override = args[args.index("--asked") + 1]
    if answer not in ("accept", "accept_without", "reject", "skip"):
        sys.exit("answer must be accept, accept_without, reject or skip")
    if (answer == "accept_without") != bool(without):
        sys.exit("--without goes with accept_without only")
    r = [x for x in rows() if x["group"] == group]
    if not r:
        sys.exit("no such group")
    r = r[0]
    chk = {x["group"]: x for x in csv.DictReader(open(os.path.join(st.OUT, "theme-proposals-check.csv"), encoding="utf-8"))}
    order = chk[group]["option_order"]
    old = list(csv.DictReader(open(ANS, encoding="utf-8"))) if os.path.exists(ANS) else []
    if any(x["group"] == group and x["answer"] != "skip" for x in old):
        sys.exit("group already answered")
    units = r["units"].split(";")
    for u in without:
        if u not in units:
            sys.exit("%s is not in %s" % (u, group))
    kept = [u for u in units if u not in without]
    review = os.path.join(st.HERE, "review.py")
    asked = "chat dialog round 3 stage B group %s (Claude's theme proposal, not from the threshold), no recommendation in the question, option order %s" % (group, order)
    if asked_override:
        asked = asked_override
    done = []

    def decide(target, decision, detail, comment):
        out = subprocess.run([sys.executable, "-I", review, "decide", target, decision, "--detail", detail,
                              "--round", "3B", "--asked", asked, "--comment", comment, "--by", by],
                             check=True, stdout=subprocess.PIPE, universal_newlines=True).stdout.strip()
        print(out)
        done.append(out.split(" | ")[0])

    merged = []
    if answer in ("accept", "accept_without"):
        if r["kind"] == "new_unit":
            if len(kept) < 2:
                sys.exit("a new unit needs two items")
            for u in kept[1:]:
                decide(u, "merge", kept[0], "theme %s: new unit %s" % (group, kept[0]))
                merged.append(u)
            merged.insert(0, kept[0])
        else:
            for u in kept:
                decide(u, "merge", r["destination"], "theme %s" % group)
                merged.append(u)
            for u in without:
                decide(u, "separate", r["destination"], "theme %s: owner left this item out" % group)
    elif answer == "reject" and r["kind"] == "join_unit":
        for u in units:
            decide(u, "separate", r["destination"], "theme %s: owner rejected" % group)
    new_file = not os.path.exists(ANS)
    with open(ANS, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ANS_FIELDS)
        if new_file:
            w.writeheader()
        w.writerow({"seq": len(old) + 1, "recorded_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "group": group,
                    "kind": r["kind"], "destination": r["destination"], "option_order": order, "answer": answer,
                    "excluded_units": ";".join(without), "units_merged": ";".join(merged),
                    "decision_rows": ";".join(done), "note": note})
    print("%s | %s | merged %s | left out %s" % (group, answer, ";".join(merged) or "-", ";".join(without) or "-"))


if __name__ == "__main__":
    cmds = {"check": cmd_check, "show": cmd_show, "record": cmd_record}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print(__doc__)
    else:
        cmds[sys.argv[1]](sys.argv[2:])
