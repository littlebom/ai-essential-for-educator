# -*- coding: utf-8 -*-
"""Step 6: the structure as it stands after the owner's decisions so far.

Reads out/clusters.csv, out/proposals.csv, structure-decisions.csv,
structure-working-names.csv, sources.csv, items.csv, out/pairs.csv,
out/pilot-pairs.csv, out/pilot-retest.csv. Nothing here decides anything:
it applies the logged decisions and counts.

Commands
  units        apply split / merge; write out/structure-units.csv
  candidates   pairs of units that might be merged; write
               out/merge-candidates.csv. A pair is listed when (1) at least
               one pair of their items scores >= the clustering threshold, or
               (2) the owner labelled a pair of their items "same" in the
               pilot, or (3) the model suggested the merge, or its note says
               the two are close (MODEL_NOTE_PAIRS, read by Claude).
  queue        round 2: the candidates the owner is asked about, in order;
               write out/merge-queue.csv. Asked: both units have 2 or more
               items, the two are not parts of one cluster the owner split,
               and (links >= ASK_MIN_LINKS, or an owner "same" pilot pair, or
               a model remark). The queue is rebuilt after every answer, so a
               merge changes which pairs are left.
  pair A B     what is shown to the owner for one pair (no scores)

Run: python3 -I research/ai-educator/tools/structure.py units
Standard library only. No network.
"""
import collections
import csv
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
THRESHOLD = 0.875                                  # 03-clustering.md, owner's choice
ONE_SOURCE = {"INSAARD26", "UNESCO-T", "UNESCO-S"}  # 03-clustering.md, ruling 3
OCC = ["core", "1", "2", "4", "5", "6"]
ASK_MIN_LINKS = 5
BATCH = 4
# pairs the model's note_th calls close, read by Claude on 2026-12-16 and
# mapped to the parts the note means (05-structure-review.md, round 2)
MODEL_NOTE_PAIRS = [("C010b", "C002a"), ("C011b", "C008a"), ("C013a", "C017"),
                    ("C090", "C024"), ("C090", "C054"), ("C092", "C056")]


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load():
    members = collections.OrderedDict()
    for r in read(os.path.join(OUT, "clusters.csv")):
        members.setdefault(r["cluster_id"], []).append(r["item_id"])
    path = os.path.join(ROOT, "structure-decisions.csv")
    latest, separate = collections.OrderedDict(), []
    # move: the owner takes named items out of the units they sit in and puts them in the
    # target unit, which may be new. target = the unit; detail = ITEM=FROM_UNIT;ITEM=FROM_UNIT
    moves = []
    # rename, define and place describe a unit; they do not change the structure or a unit's status
    attr = {k: collections.OrderedDict() for k in ATTR}
    for r in (read(path) if os.path.exists(path) else []):
        if r["decision"] == "separate":
            separate.append((r["target"], r["detail"], int(r["seq"])))
            # a later "separate" between a unit and the unit it was merged into
            # cancels that merge (the latest ruling stands); nothing else is undone
            for t, d in ((r["target"], r["detail"]), (r["detail"], r["target"])):
                m = latest.get(t)
                if m is not None and m["decision"] == "merge" and m["detail"] == d:
                    del latest[t]
        elif r["decision"] == "move":
            moves.append(r)
        elif r["decision"] in ATTR:
            attr[r["decision"]][r["target"]] = r
        else:
            latest[r["target"]] = r
    out, origin = collections.OrderedDict(), {}
    for cid, items in members.items():
        d = latest.get(cid)
        if d and d["decision"] == "split":
            seen = []
            for part in d["detail"].split("|"):
                key, ids = part.split("=")
                ids = ids.split(";")
                out[cid + key] = ids
                origin[cid + key] = cid
                seen += ids
            if sorted(seen) != sorted(items):
                sys.exit("split of %s does not cover its items exactly" % cid)
        else:
            out[cid] = list(items)
            origin[cid] = cid
    status = {u: "open" for u in out}
    dest = {t: d["detail"] for t, d in latest.items() if d["decision"] == "merge"}

    def final(x):
        seen = set()
        while x in dest:
            if x in seen:
                sys.exit("merge loop at %s" % x)
            seen.add(x)
            x = dest[x]
        return x

    last_merge = collections.Counter()
    parts = {u: [u] for u in out}
    for t, d in latest.items():
        if d["decision"] == "merge":
            f = final(t)
            if t not in out or f not in out or t == f:
                sys.exit("merge names an unknown unit: %s -> %s" % (t, d["detail"]))
            out[f] += out.pop(t)
            parts[f] += parts.pop(t)
            status.pop(t)
            last_merge[f] = max(last_merge[f], int(d["seq"]))
        elif d["decision"] in ("keep", "rename", "drop", "defer") and t in out:
            status[t] = d["decision"]
    moved = collections.OrderedDict()
    for r in moves:
        new = r["target"]
        for pair in r["detail"].split(";"):
            item, src = pair.split("=")
            if src not in out or item not in out[src]:
                sys.exit("move: %s is not in %s" % (item, src))
            out[src].remove(item)
            out.setdefault(new, []).append(item)
            moved[item] = (src, new, int(r["seq"]))
        origin.setdefault(new, new)
        parts.setdefault(new, [new])
        status.setdefault(new, "open")
        d = latest.get(new)
        if d and d["decision"] in ("keep", "rename", "drop", "defer"):
            status[new] = d["decision"]
    return {"units": out, "origin": origin, "status": status, "final": final, "moved": moved,
            "last_merge": last_merge, "separate": separate, "parts": parts, "attr": attr}


ATTR = ("rename", "define", "place")


def source_occupations():
    """owner rulings on the occupation of a whole source: place rows with target source:ID"""
    path = os.path.join(ROOT, "structure-decisions.csv")
    return {r["target"][7:]: r["detail"] for r in (read(path) if os.path.exists(path) else [])
            if r["decision"] == "place" and r["target"].startswith("source:")}


def tables():
    items = {r["item_id"]: r for r in read(os.path.join(ROOT, "items.csv"))}
    # items.csv is not edited: a source-level ruling replaces "unassigned" when the tables are read
    ruled = source_occupations()
    for r in items.values():
        if r["occupation"] == "unassigned" and r["framework_id"] in ruled:
            r["occupation"] = ruled[r["framework_id"]]
    fam = {r["id"]: r["family"] for r in read(os.path.join(ROOT, "sources.csv"))}
    props = {r["cluster_id"]: r for r in read(os.path.join(OUT, "proposals.csv"))}
    names = {r["unit"]: r for r in read(os.path.join(ROOT, "structure-working-names.csv"))}
    return items, fam, props, names


def support(ids, items, fam):
    fw = sorted({items[i]["framework_id"] for i in ids})
    indep = {("UNESCO-group" if f in ONE_SOURCE else f) for f in fw}
    occ = collections.Counter()
    for i in ids:
        for o in items[i]["occupation"].split(";"):
            occ[o] += 1
    return fw, len(indep), sorted({fam[f] for f in fw}), occ


def unit_name(S, uid, props, names):
    if uid in names:
        return names[uid]["working_name_th"], names[uid]["written_by"]
    if S["origin"][uid] not in props:
        # a unit the owner made with "move" has no model proposal: its name is the accepted one
        r = S["attr"]["rename"].get(uid)
        return (r["detail"], r["decided_by"]) if r else (uid, "")
    p = props[S["origin"][uid]]
    return p["name_th"], p["model"]


def occ_text(occ):
    return "|".join("%s:%d" % (o, occ[o]) for o in OCC + ["unassigned"] if occ[o])


def cmd_units(args):
    items, fam, props, names = tables()
    S = load()
    rows = []
    for uid, ids in S["units"].items():
        fw, indep, fams, occ = support(ids, items, fam)
        name, by = unit_name(S, uid, props, names)
        rows.append([uid, S["origin"][uid], "+".join(S["parts"][uid]), S["status"][uid], name, by, len(ids),
                     len(fw), indep, "accept" if indep >= 2 else "consider", "|".join(fams), occ_text(occ),
                     "|".join(fw), "|".join(ids)])
    dest = os.path.join(OUT, "structure-units.csv")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["unit", "from_cluster", "made_of", "status", "name_th", "name_by", "size", "n_sources",
                    "n_independent_sources", "default_rule", "families", "occupations", "sources", "items"])
        w.writerows(rows)
    multi = [r for r in rows if r[6] > 1]
    print("units:", len(rows), "| with 2 or more items:", len(multi), "| single-item:", len(rows) - len(multi),
          "| items:", sum(r[6] for r in rows))
    print("default rule, all units:", dict(collections.Counter(r[9] for r in rows)))
    print("default rule, units with 2 or more items:", dict(collections.Counter(r[9] for r in multi)))
    print("sizes of units with 2 or more items:", sorted((r[6] for r in multi), reverse=True))
    for r in rows:
        if len(S["parts"][r[0]]) > 1:
            print("  merged %s = %s | %s | items %d | independent %d | %s" % (r[0], r[2], r[4], r[6], r[8], r[11]))
    print("wrote out/structure-units.csv | sha256", hashlib.sha256(open(dest, "rb").read()).hexdigest())


def pilot_same():
    pilot = {r["pilot_id"]: r for r in read(os.path.join(OUT, "pilot-pairs.csv"))}
    changed = {r["pilot_id"] for r in read(os.path.join(OUT, "pilot-retest.csv"))
               if r["retest_answer"] != pilot[r["pilot_id"]]["owner_answer"]}
    return [r for pid, r in pilot.items() if r["owner_answer"] == "same" and pid not in changed]


def candidate_rows(S):
    items, fam, props, names = tables()
    u = S["units"]
    of = {i: uid for uid, ids in u.items() for i in ids}
    links, allsc = collections.defaultdict(list), collections.defaultdict(list)
    for r in read(os.path.join(OUT, "pairs.csv")):
        a, b = of[r["item_a"]], of[r["item_b"]]
        if a == b:
            continue
        key = tuple(sorted((a, b)))
        s = float(r["score"])
        allsc[key].append(s)
        if s >= THRESHOLD:
            links[key].append((s, r["item_a"], r["item_b"]))
    owner = collections.defaultdict(list)
    for r in pilot_same():
        if of[r["item_a"]] != of[r["item_b"]]:
            owner[tuple(sorted((of[r["item_a"]], of[r["item_b"]])))].append(r["pilot_id"])
    model = collections.defaultdict(list)
    mentioned = [(cid, m["cluster_id"], "model_merge") for cid, p in props.items()
                 for m in (json.loads(p["merge"]) if p["merge"] else [])]
    mentioned += [(a, b, "model_note") for a, b in MODEL_NOTE_PAIRS]
    for a, b, kind in mentioned:
        a, b = S["final"](a), S["final"](b)
        if a != b:
            model[tuple(sorted((a, b)))].append(kind)
    rows = []
    for key in sorted(set(links) | set(owner) | set(model)):
        a, b = key
        sc = allsc.get(key, [])
        rows.append({"unit_a": a, "name_a": unit_name(S, a, props, names)[0], "size_a": len(u[a]),
                     "unit_b": b, "name_b": unit_name(S, b, props, names)[0], "size_b": len(u[b]),
                     "links": len(links.get(key, [])), "max": max(sc) if sc else None,
                     "mean": sum(sc) / len(sc) if sc else None, "owner": sorted(owner.get(key, [])),
                     "model": sorted(set(model.get(key, []))),
                     "both": sorted({items[i]["framework_id"] for i in u[a]} & {items[i]["framework_id"] for i in u[b]})})
    rows.sort(key=lambda r: (-(r["size_a"] > 1 and r["size_b"] > 1), -r["links"], r["unit_a"], r["unit_b"]))
    return rows


def fmt(x):
    return "" if x is None else "%.4f" % x


def cmd_candidates(args):
    S = load()
    rows = candidate_rows(S)
    dest = os.path.join(OUT, "merge-candidates.csv")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["unit_a", "name_a", "size_a", "unit_b", "name_b", "size_b", "links_at_threshold",
                    "max_score", "mean_score", "owner_same_pilot_pairs", "model", "sources_in_both"])
        for r in rows:
            w.writerow([r["unit_a"], r["name_a"], r["size_a"], r["unit_b"], r["name_b"], r["size_b"], r["links"],
                        fmt(r["max"]), fmt(r["mean"]), "|".join(r["owner"]), "|".join(r["model"]), "|".join(r["both"])])
    kind = lambda r: ("multi-multi" if r["size_a"] > 1 and r["size_b"] > 1 else
                      "single-single" if r["size_a"] == 1 and r["size_b"] == 1 else "multi-single")
    print("candidate pairs:", len(rows), dict(collections.Counter(kind(r) for r in rows)))
    print("with links at threshold:", sum(1 for r in rows if r["links"]), "| with an owner 'same' pair:",
          sum(1 for r in rows if r["owner"]), "| from the model:", sum(1 for r in rows if r["model"]))
    print("wrote out/merge-candidates.csv | sha256", hashlib.sha256(open(dest, "rb").read()).hexdigest())


def queue_rows(S):
    out = []
    for r in candidate_rows(S):
        a, b = r["unit_a"], r["unit_b"]
        if r["size_a"] < 2 or r["size_b"] < 2:
            continue
        if not (r["links"] >= ASK_MIN_LINKS or r["owner"] or r["model"]):
            continue
        state = "open"
        if S["origin"][a] == S["origin"][b]:
            state = "not_asked_parts_of_one_split"
        for x, y, seq in S["separate"]:
            if {S["final"](x), S["final"](y)} == {a, b}:
                fresh = seq > S["last_merge"][a] and seq > S["last_merge"][b]
                # an answer given before a later merge into either unit is carried forward,
                # not asked again; it is listed so that the owner can reopen it
                state = "separate" if fresh else "separate_before_a_later_merge"
        r["state"] = state
        out.append(r)
    return out


def cmd_queue(args):
    S = load()
    rows = queue_rows(S)
    dest = os.path.join(OUT, "merge-queue.csv")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["unit_a", "name_a", "size_a", "unit_b", "name_b", "size_b", "links_at_threshold",
                    "owner_same_pilot_pairs", "model", "sources_in_both", "state"])
        for r in rows:
            w.writerow([r["unit_a"], r["name_a"], r["size_a"], r["unit_b"], r["name_b"], r["size_b"], r["links"],
                        "|".join(r["owner"]), "|".join(r["model"]), "|".join(r["both"]), r["state"]])
    print("in the queue:", len(rows), dict(collections.Counter(r["state"] for r in rows)))
    batch, used = [], set()
    for r in rows:
        if r["state"].startswith("open"):
            print("  %s %s (%d) ~ %s (%d) | links %d | owner %s | model %s" % (
                r["state"], r["unit_a"], r["size_a"], r["unit_b"], r["size_b"], r["links"],
                "|".join(r["owner"]) or "-", "|".join(r["model"]) or "-"))
            if len(batch) < BATCH and not {r["unit_a"], r["unit_b"]} & used:
                batch.append(r)
                used |= {r["unit_a"], r["unit_b"]}
    print("next batch (no unit twice):", " ; ".join("%s %s" % (r["unit_a"], r["unit_b"]) for r in batch))
    print("wrote out/merge-queue.csv | sha256", hashlib.sha256(open(dest, "rb").read()).hexdigest())


def cmd_pair(args):
    items, fam, props, names = tables()
    S = load()
    a, b = args[0], args[1]
    for uid in (a, b):
        ids = S["units"][uid]
        fw, indep, fams, occ = support(ids, items, fam)
        print("%s | %s | items %d | independent sources %d | %s" % (
            uid, unit_name(S, uid, props, names)[0], len(ids), indep, occ_text(occ)))
        for i in ids:
            print("   %s | %s | %s" % (i, items[i]["name_en"] or items[i]["name_orig"], items[i]["gloss_en"][:150]))
    fa = {items[i]["framework_id"] for i in S["units"][a]}
    fb = {items[i]["framework_id"] for i in S["units"][b]}
    print("sources with items in both:", " ".join(sorted(fa & fb)) or "-")
    fw, indep, fams, occ = support(S["units"][a] + S["units"][b], items, fam)
    print("if merged: items %d | independent sources %d" % (len(S["units"][a]) + len(S["units"][b]), indep))
    of = {i: uid for uid, ids in S["units"].items() for i in ids}
    for r in pilot_same():
        if {of[r["item_a"]], of[r["item_b"]]} == {a, b}:
            print("owner pilot 'same': %s | %s ~ %s" % (r["pilot_id"], items[r["item_a"]]["name_en"], items[r["item_b"]]["name_en"]))


if __name__ == "__main__":
    cmds = {"units": cmd_units, "candidates": cmd_candidates, "queue": cmd_queue, "pair": cmd_pair}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print(__doc__)
    else:
        cmds[sys.argv[1]](sys.argv[2:])
