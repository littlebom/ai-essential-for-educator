#!/usr/bin/env python3
"""Step 8: quality report numbers. No network. Changes no input file.

    python3 -I tools/quality.py

Reads out/skills.csv, out/ksa-items.csv, items.csv, evidence.csv, sources.csv and
quality-reference-coverage.csv (Claude's mapping of reference categories to skills).
Writes
  out/quality-traceability.csv   one row per check, with the count of failures
  out/quality-source-weight.csv  per source: items and citations, with shares
  out/quality-family-weight.csv  per source family
  out/quality-skill-sources.csv  per skill: sources behind it and the largest one's share
  out/quality-coverage.csv       the coverage mapping, checked against the skill list
Duplicates are a separate tool (ksa_dups.py) because they need embeddings.
"""
import collections
import csv
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import structure as st

ONE = {"INSAARD26", "UNESCO-T", "UNESCO-S"}


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, rows):
    dest = os.path.join(st.OUT, name)
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("wrote out/%s | rows %d | sha256 %s" % (name, len(rows), hashlib.sha256(open(dest, "rb").read()).hexdigest()))


def pct(a, b):
    return "%.1f" % (100.0 * a / b) if b else ""


def main():
    items, fam, props, names = st.tables()
    S = st.load()
    sources = {r["id"]: r for r in read(os.path.join(st.ROOT, "sources.csv"))}
    evidence = {r["evidence_id"]: r for r in read(os.path.join(st.ROOT, "evidence.csv"))}
    skills = read(os.path.join(st.OUT, "skills.csv"))
    ksa = read(os.path.join(st.OUT, "ksa-items.csv"))
    unit_items = {s["unit"]: set(s["items"].split("|")) for s in skills}
    in_structure = {i for ids in S["units"].values() for i in ids}
    in_frame = set().union(*unit_items.values())

    # 1 traceability
    T = collections.OrderedDict()
    ids = [r["ksa_id"] for r in ksa]
    T["statement ids used twice"] = len(ids) - len(set(ids))
    T["statements of a unit that is not a skill"] = sum(1 for r in ksa if r["unit"] not in unit_items)
    T["statements without a source item"] = sum(1 for r in ksa if not r["source_items"])
    T["source items cited that are not in items.csv"] = sum(
        1 for r in ksa for i in r["source_items"].split("|") if i and i not in items)
    T["source items cited that are not in the statement's skill"] = sum(
        1 for r in ksa for i in r["source_items"].split("|") if i and i not in unit_items.get(r["unit"], ()))
    T["quoted statements cited that are not in evidence.csv"] = sum(
        1 for r in ksa for e in r["evidence"].split("|") if e and e not in evidence)
    T["quoted statements cited whose item the statement does not cite"] = sum(
        1 for r in ksa for e in r["evidence"].split("|")
        if e and e in evidence and evidence[e]["item_id"] not in r["source_items"].split("|"))
    kinds = collections.defaultdict(collections.Counter)
    for r in ksa:
        kinds[r["unit"]][r["kind"]] += 1
    T["skills without statements"] = sum(1 for u in unit_items if u not in kinds)
    T["skills missing K, S or A"] = sum(1 for u in unit_items if any(kinds[u][k] == 0 for k in "KSA"))
    T["statements with empty Thai or English text"] = sum(1 for r in ksa if not r["text_th"].strip() or not r["text_en"].strip())
    T["source items of the framework with no locator in items.csv"] = sum(1 for i in in_frame if not items[i]["locator"].strip())
    T["quoted statements cited with no locator in evidence.csv"] = len(
        {e for r in ksa for e in r["evidence"].split("|") if e and not evidence[e]["locator"].strip()})
    write("quality-traceability.csv", [{"check": k, "failures": v} for k, v in T.items()])
    print("traceability: checks %d | checks with failures %d %s" % (
        len(T), sum(1 for v in T.values() if v), {k: v for k, v in T.items() if v}))
    cited = {i for r in ksa for i in r["source_items"].split("|")}
    print("statements %d | skills %d | framework items cited %d of %d | statements with a quoted statement %d" % (
        len(ksa), len(unit_items), len(cited & in_frame), len(in_frame), sum(1 for r in ksa if r["evidence"])))

    # 2 source weight
    def group(f):
        return "UNESCO-group" if f in ONE else f

    n_struct = collections.Counter(items[i]["framework_id"] for i in in_structure)
    n_frame = collections.Counter(items[i]["framework_id"] for i in in_frame)
    cites = collections.Counter()
    stm = collections.defaultdict(set)
    only = collections.Counter()
    for r in ksa:
        fws = {items[i]["framework_id"] for i in r["source_items"].split("|")}
        for i in r["source_items"].split("|"):
            cites[items[i]["framework_id"]] += 1
        for f in fws:
            stm[f].add(r["ksa_id"])
        if len({group(f) for f in fws}) == 1:
            only[sorted(fws)[0] if len(fws) == 1 else "UNESCO-group"] += 1
    skills_of = collections.defaultdict(set)
    for u, ids_ in unit_items.items():
        for i in ids_:
            skills_of[items[i]["framework_id"]].add(u)
    tot_c = sum(cites.values())
    rows = []
    for f in sorted(n_struct, key=lambda f: -n_frame[f]):
        rows.append({"source": f, "family": fam[f], "audience_label": "|".join(sorted({items[i]["occupation"] for i in in_structure if items[i]["framework_id"] == f})),
                     "verbatim_ok": sources[f]["verbatim_ok"].split(" ")[0],
                     "items_in_structure": n_struct[f], "items_in_framework": n_frame[f],
                     "share_of_framework_items_pct": pct(n_frame[f], len(in_frame)),
                     "skills_with_an_item": len(skills_of[f]),
                     "item_citations": cites[f], "share_of_citations_pct": pct(cites[f], tot_c),
                     "statements_citing": len(stm[f]), "share_of_statements_pct": pct(len(stm[f]), len(ksa))})
    write("quality-source-weight.csv", rows)
    top = rows[0]
    print("largest source by framework items: %s %s%% of items, %s%% of citations, cited by %s%% of statements" % (
        top["source"], top["share_of_framework_items_pct"], top["share_of_citations_pct"], top["share_of_statements_pct"]))
    print("statements resting on one independent source: %d of %d (%s%%) | by source: %s" % (
        sum(only.values()), len(ksa), pct(sum(only.values()), len(ksa)), only.most_common()))
    frows = []
    for fm in sorted(set(fam[f] for f in n_struct)):
        fs = [f for f in n_struct if fam[f] == fm]
        st_ = set().union(*[stm[f] for f in fs])
        frows.append({"family": fm, "sources": len(fs), "items_in_framework": sum(n_frame[f] for f in fs),
                      "share_of_framework_items_pct": pct(sum(n_frame[f] for f in fs), len(in_frame)),
                      "item_citations": sum(cites[f] for f in fs), "share_of_citations_pct": pct(sum(cites[f] for f in fs), tot_c),
                      "statements_citing": len(st_), "share_of_statements_pct": pct(len(st_), len(ksa))})
    write("quality-family-weight.csv", frows)
    print("families:", [(r["family"], r["sources"], r["share_of_framework_items_pct"], r["share_of_citations_pct"]) for r in frows])
    aud = collections.Counter()
    for i in in_frame:
        aud[items[i]["occupation"]] += 1
    print("framework items by audience label of the source:", dict(aud))
    region = collections.Counter(items[i]["lang"] for i in in_frame)
    print("framework items by language of the source item:", dict(region))

    # 3 per skill
    srows = []
    for s in skills:
        u = s["unit"]
        c = collections.Counter(group(items[i]["framework_id"]) for i in unit_items[u])
        cc = collections.Counter()
        for r in ksa:
            if r["unit"] == u:
                for i in r["source_items"].split("|"):
                    cc[group(items[i]["framework_id"])] += 1
        f1, n1 = cc.most_common(1)[0]
        srows.append({"unit": u, "name_th": s["name_th"], "place": s["place"], "n_items": len(unit_items[u]),
                      "independent_sources": len(c), "statements": sum(kinds[u].values()),
                      "largest_source_in_citations": f1, "its_share_of_citations_pct": pct(n1, sum(cc.values())),
                      "independent_sources_cited": len(cc),
                      "sources_not_cited": "|".join(sorted(set(c) - set(cc)))})
    write("quality-skill-sources.csv", srows)
    print("skills where one independent source gives over half of the citations: %d %s" % (
        sum(1 for r in srows if float(r["its_share_of_citations_pct"]) > 50),
        [(r["unit"], r["largest_source_in_citations"], r["its_share_of_citations_pct"]) for r in srows
         if float(r["its_share_of_citations_pct"]) > 50 and r["independent_sources"] > 1]))
    print("skills with an independent source that no statement cites: %d" % sum(1 for r in srows if r["sources_not_cited"]))

    # 4 coverage against the reference sources
    path = os.path.join(st.ROOT, "quality-reference-coverage.csv")
    cov = read(path)
    for r in cov:
        bad = [u for u in r["skills"].split(";") if u and u not in unit_items]
        if bad:
            sys.exit("coverage file names a unit that is not a skill: %s" % bad)
        if r["reference"] not in sources or not sources[r["reference"]]["role"].startswith("reference"):
            sys.exit("not a reference source: " + r["reference"])
        if r["coverage"] in ("partial", "none") and not r["note_th"]:
            sys.exit("a partial or missing category needs a note: " + r["category"])
    write("quality-coverage.csv", cov)
    refs = [r for r in sources.values() if r["role"].startswith("reference")]
    used = sorted({r["reference"] for r in cov})
    print("reference sources %d | with categories mapped %d %s | categories %d | coverage %s" % (
        len(refs), len(used), used, len(cov), dict(collections.Counter(r["coverage"] for r in cov))))
    print("by reference:", {u: dict(collections.Counter(r["coverage"] for r in cov if r["reference"] == u)) for u in used})
    hit = collections.Counter(u for r in cov for u in r["skills"].split(";") if u)
    print("skills that no reference category was mapped to: %d %s" % (
        sum(1 for u in unit_items if u not in hit), sorted(u for u in unit_items if u not in hit)))
    print("coverage file sha256", hashlib.sha256(open(path, "rb").read()).hexdigest())


if __name__ == "__main__":
    main()
