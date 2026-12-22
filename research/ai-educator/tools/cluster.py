# -*- coding: utf-8 -*-
"""Step 4.5: merge cross-source pairs at or above a score threshold into clusters.

Method (docs/methodology/ai-educator/03-clustering.md, 4.5):
  - pairs from out/pairs.csv with score >= --threshold count as "same";
  - merge from the highest score down;
  - a merge is refused when the merged cluster would hold
      (a) two items of the same source (framework_id), or
      (b) a pair the owner labelled "different" in the pilot
          (out/pilot-pairs.csv; pairs whose answer changed in the re-test,
          out/pilot-retest.csv, are not used: owner's ruling of 2026-12-16);
  - pilot pairs the owner labelled "same" below the threshold are NOT merged
    (owner chose the threshold path on 2026-12-16); they are listed in the
    report so that Step 6 can see them;
  - items left alone stay in the output as clusters of one item;
  - items in cluster-exclusions.csv are not clustered and not written.

Rulings of section 4.6 are passed as options, so that the command line in the
run log states them:
  --one-item-by-name FRAMEWORK   items of this source that share a name are
                                 treated as one item (they start in one
                                 cluster and do not break rule (a))
  --allow-same-name FRAMEWORK    items of this source that share a name may
                                 end up in one cluster when their own pairs
                                 lead there, but do not start together
  --count-as-one A+B[+C]         these sources count as one source in
                                 support.csv (they may still share a cluster)

Outputs (only with --write; without it the script prints the summary only):
  out/clusters.csv   cluster_id, size, item_id, framework_id, occupation,
                     name, mean_score_in_cluster, links_at_threshold
  out/support.csv    cluster_id, size, n_sources, n_independent_sources,
                     n_families, families, occupations, sources, items
  out/clusters-run.json   the parameters and counts of this run
An existing set of outputs is first copied to out/archive/<timestamp>/.
Manual changes: cluster-overrides.csv (action = separate | join, item_a,
item_b, reason, decided_by, date), applied as extra cannot-link / must-link.

Run: python3 -I research/ai-educator/tools/cluster.py --threshold 0.875 [...]
Standard library only. No network.
"""
import argparse
import collections
import csv
import hashlib
import json
import os
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threshold", type=float, required=True)
    ap.add_argument("--one-item-by-name", action="append", default=[])
    ap.add_argument("--allow-same-name", action="append", default=[])
    ap.add_argument("--count-as-one", action="append", default=[])
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--where", action="append", default=[], help="print the cluster of this item_id")
    a = ap.parse_args()

    items = {r["item_id"]: r for r in read(os.path.join(ROOT, "items.csv"))}
    excluded = set(r["item_id"] for r in read(os.path.join(ROOT, "cluster-exclusions.csv")))
    family = {r["id"]: r["family"] for r in read(os.path.join(ROOT, "sources.csv"))}
    pairs = read(os.path.join(OUT, "pairs.csv"))
    score = {}
    for r in pairs:
        score[frozenset((r["item_a"], r["item_b"]))] = float(r["score"])
    ids = sorted(i for i in items if i not in excluded)
    in_pairs = set()
    for k in score:
        in_pairs |= k
    if set(ids) != in_pairs:
        sys.exit("items to cluster (%d) differ from items in pairs.csv (%d)" % (len(ids), len(in_pairs)))

    def name(i):
        return items[i]["name_en"] or items[i]["name_orig"]

    # rule (a): one "source key" per source in a cluster
    def skey(i):
        fw = items[i]["framework_id"]
        by_name = fw in a.one_item_by_name or fw in a.allow_same_name
        return (fw, name(i)) if by_name else (fw, i)

    indep = {}
    for spec in a.count_as_one:
        members = spec.split("+")
        for m in members:
            if m not in family:
                sys.exit("unknown source in --count-as-one: " + m)
            indep[m] = "+".join(sorted(members))

    # owner labels
    cannot = set()
    same_below = []
    changed = set()
    retest_path = os.path.join(OUT, "pilot-retest.csv")
    pilot = read(os.path.join(OUT, "pilot-pairs.csv"))
    if os.path.exists(retest_path):
        first = {r["pilot_id"]: r["owner_answer"] for r in pilot}
        changed = set(r["pilot_id"] for r in read(retest_path) if r["retest_answer"] != first[r["pilot_id"]])
    for r in pilot:
        if r["pilot_id"] in changed:
            continue
        k = frozenset((r["item_a"], r["item_b"]))
        if r["owner_answer"] == "different":
            cannot.add(k)
        elif r["owner_answer"] == "same" and float(r["score"]) < a.threshold:
            same_below.append(r)
    must = []
    ov_path = os.path.join(ROOT, "cluster-overrides.csv")
    n_over = 0
    if os.path.exists(ov_path):
        for r in read(ov_path):
            n_over += 1
            k = frozenset((r["item_a"], r["item_b"]))
            if r["action"] == "separate":
                cannot.add(k)
            elif r["action"] == "join":
                must.append(k)
            else:
                sys.exit("unknown action in cluster-overrides.csv: " + r["action"])

    parent = {i: i for i in ids}
    members = {i: [i] for i in ids}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx == ry:
            return
        if len(members[rx]) < len(members[ry]):
            rx, ry = ry, rx
        parent[ry] = rx
        members[rx].extend(members.pop(ry))

    def blocked(x, y):
        """reason a merge of the clusters of x and y is refused, or None"""
        mx, my = members[find(x)], members[find(y)]
        keys = {}
        for i in mx:
            keys.setdefault(items[i]["framework_id"], set()).add(skey(i))
        for i in my:
            fw = items[i]["framework_id"]
            if fw in keys and skey(i) not in keys[fw]:
                return "same_source"
        for i in mx:
            for j in my:
                if frozenset((i, j)) in cannot:
                    return "owner_different"
        return None

    # 4.6 ruling 1: same-name items of the named sources start as one item
    by_key = collections.defaultdict(list)
    for i in ids:
        if items[i]["framework_id"] in a.one_item_by_name:
            by_key[skey(i)].append(i)
    pre_units = 0
    for k, v in by_key.items():
        if len(v) > 1:
            pre_units += 1
            for i in v[1:]:
                union(v[0], i)
    for k in must:
        x, y = tuple(k)
        union(x, y)

    cand = sorted(((s, tuple(sorted(k))) for k, s in score.items() if s >= a.threshold),
                  key=lambda t: (-t[0], t[1]))
    refused = collections.Counter()
    merged = already = 0
    for s, (x, y) in cand:
        if find(x) == find(y):
            already += 1
            continue
        why = blocked(x, y)
        if why:
            refused[why] += 1
            continue
        union(x, y)
        merged += 1

    clusters = sorted(members.values(), key=lambda m: (-len(m), min(m)))
    cid = {}
    for n, m in enumerate(clusters, 1):
        for i in m:
            cid[i] = "C%03d" % n
    multi = [m for m in clusters if len(m) > 1]
    touched = set()
    for s, (x, y) in cand:
        touched.add(x)
        touched.add(y)

    def indep_sources(m):
        return sorted(set(indep.get(items[i]["framework_id"], items[i]["framework_id"]) for i in m))

    summary = collections.OrderedDict([
        ("threshold", a.threshold),
        ("one_item_by_name", sorted(a.one_item_by_name)),
        ("allow_same_name", sorted(a.allow_same_name)),
        ("count_as_one", sorted(set(indep.values()))),
        ("items_clustered", len(ids)),
        ("items_excluded", len(excluded)),
        ("pairs_at_or_above_threshold", len(cand)),
        ("items_in_those_pairs", len(touched)),
        ("same_name_groups_started_as_one", pre_units),
        ("overrides_read", n_over),
        ("pilot_pairs_left_out_changed_in_retest", sorted(changed)),
        ("owner_different_pairs_used_as_cannot_link", len(cannot)),
        ("merges_done", merged),
        ("pairs_already_in_one_cluster", already),
        ("merges_refused_same_source", refused["same_source"]),
        ("merges_refused_owner_different", refused["owner_different"]),
        ("clusters_total", len(clusters)),
        ("clusters_with_2_or_more_items", len(multi)),
        ("items_in_those_clusters", sum(len(m) for m in multi)),
        ("single_item_clusters", len(clusters) - len(multi)),
        ("largest_cluster", len(clusters[0])),
        ("clusters_where_count_as_one_lowers_the_source_count",
         sum(1 for m in multi if len(indep_sources(m)) < len(set(items[i]["framework_id"] for i in m)))),
        ("clusters_with_1_independent_source", sum(1 for m in multi if len(indep_sources(m)) == 1)),
        ("clusters_with_2_independent_sources", sum(1 for m in multi if len(indep_sources(m)) == 2)),
        ("clusters_with_3_or_more_independent_sources", sum(1 for m in multi if len(indep_sources(m)) >= 3)),
    ])
    for k, v in summary.items():
        print("%s: %s" % (k, v))
    print("cluster sizes:", dict(sorted(collections.Counter(len(m) for m in clusters).items(), reverse=True)))
    print()
    print("owner-labelled 'same' pilot pairs below the threshold (not merged by rule):")
    for r in same_below:
        print("  %s | %.4f | %s (%s) | %s (%s) | %s" % (
            r["pilot_id"], float(r["score"]), r["item_a"], cid[r["item_a"]], r["item_b"], cid[r["item_b"]],
            "in one cluster" if cid[r["item_a"]] == cid[r["item_b"]] else "in different clusters"))

    for i in a.where:
        m = members[find(i)]
        print()
        print("%s is in %s (%d items):" % (i, cid[i], len(m)))
        for j in sorted(m):
            print("  %s | %s | %s | %s" % (j, items[j]["framework_id"], items[j]["occupation"], name(j)))

    if not a.write:
        print()
        print("summary only: nothing written (add --write)")
        return

    targets = [os.path.join(OUT, n) for n in ("clusters.csv", "support.csv", "clusters-run.json")]
    old = [p for p in targets if os.path.exists(p)]
    if old:
        arch = os.path.join(OUT, "archive", time.strftime("%Y%m%dT%H%M%S"))
        os.makedirs(arch)
        for p in old:
            shutil.copy2(p, arch)
        print("archived previous outputs to", os.path.relpath(arch, os.path.dirname(ROOT)))

    link_count = collections.Counter()
    for s, (x, y) in cand:
        if cid[x] == cid[y]:
            link_count[x] += 1
            link_count[y] += 1
    with open(targets[0], "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cluster_id", "size", "item_id", "framework_id", "occupation", "name",
                    "mean_score_in_cluster", "links_at_threshold"])
        for m in clusters:
            for i in sorted(m):
                sc = [score[frozenset((i, j))] for j in m if j != i and frozenset((i, j)) in score]
                w.writerow([cid[i], len(m), i, items[i]["framework_id"], items[i]["occupation"], name(i),
                            "%.4f" % (sum(sc) / len(sc)) if sc else "", link_count[i]])
    with open(targets[1], "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cluster_id", "size", "n_sources", "n_independent_sources", "n_families", "families",
                    "occupations", "sources", "items"])
        for m in clusters:
            fws = sorted(set(items[i]["framework_id"] for i in m))
            fams = sorted(set(family[x] for x in fws))
            occ = collections.Counter()
            for i in m:
                for o in items[i]["occupation"].replace(";", "|").split("|"):
                    occ[o.strip()] += 1
            w.writerow([cid[m[0]], len(m), len(fws), len(indep_sources(m)), len(fams), "|".join(fams),
                        "|".join("%s:%d" % kv for kv in sorted(occ.items())), "|".join(fws),
                        "|".join(sorted(m))])
    summary["command"] = " ".join(sys.argv[1:])
    summary["inputs_sha256"] = {
        "out/pairs.csv": sha(os.path.join(OUT, "pairs.csv")),
        "out/pilot-pairs.csv": sha(os.path.join(OUT, "pilot-pairs.csv")),
        "items.csv": sha(os.path.join(ROOT, "items.csv")),
        "cluster-exclusions.csv": sha(os.path.join(ROOT, "cluster-exclusions.csv")),
    }
    with open(targets[2], "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print()
    for p in targets:
        print("wrote %s | sha256 %s" % (os.path.relpath(p, os.path.dirname(ROOT)), sha(p)))


if __name__ == "__main__":
    main()
