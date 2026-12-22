#!/usr/bin/env python3
"""Step 6: accepted names, definitions and placement of the skills in the framework.

    python3 -I tools/skills.py record-sheet --reply TEXT
        one-off: the owner accepted the review sheet stage-c-names-placement-sheet.md
        as drafted. Writes, for each skill of structure-names-draft.csv, a rename, a define
        and a place row to structure-decisions.csv (round 6N), then the ruling on the
        occupation of DP24. Refuses to run twice, or when the sheet, the draft or the check
        file is not the one the owner was shown.
    python3 -I tools/skills.py table
        -> out/skills.csv, derived from the decision log only (latest row per skill),
        with the result of the written placement rules R1 to R4 beside the accepted placement.

Later changes by the owner go through review.py decide (rename / define / place, a later
row replaces an earlier one), followed by `skills.py table`.
"""
import argparse
import collections
import csv
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import review
import structure as st

OCC = ["1", "2", "4", "5", "6"]
OCC_TH = {"core": "แกนร่วม", "1": "นักวิชาการศึกษา", "2": "นักการศึกษา", "4": "ผู้บริหาร",
          "5": "อาจารย์", "6": "บัณฑิต", "unassigned": "ยังไม่กำหนด"}
ROUND = "6N"
DOCS = os.path.join(os.path.dirname(os.path.dirname(st.ROOT)), "docs", "methodology", "ai-educator")
SHEET = os.path.join(DOCS, "stage-c-names-placement-sheet.md")
DRAFT = os.path.join(st.ROOT, "structure-names-draft.csv")
CHECK = os.path.join(st.OUT, "names-placement-check.csv")
# the files as they were when the owner answered
SHOWN = {SHEET: "d3dbf1da5262e844c8ed23e73ec5f9eccc6d81fb4a3562202d2e57430feb42cf",
         DRAFT: "29b232508b7b74be04a2579e676a6b108018dd6db503eb26f5ba338953f6bda9",
         CHECK: "dbecd2c17e5d1d7f69c3ac02dbf835bd7985474e437e6864e074e51a9f166205"}
# Claude's reading for R4: is the unit tied to classroom teaching?
TEACHING = {"C013a": False, "C036": True, "C008a": True}


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def place_th(p):
    return " + ".join(OCC_TH[x] for x in p.split("|"))


def frame_units(S):
    U, status = S["units"], S["status"]
    return [u for u in U if status[u] != "drop" and (len(U[u]) > 1 or status[u] == "keep")]


def by_rule(ids, items):
    c = collections.Counter()
    for i in ids:
        for o in items[i]["occupation"].split(";"):
            c[o] += 1
    present = [o for o in OCC if c[o]]
    if c["core"]:
        return "core", "R1", c
    if len(present) >= 3:
        return "|".join(present), "R2", c
    return "|".join(present) or "unassigned", "R3", c


def cmd_record(a):
    for path, want in SHOWN.items():
        if sha(path) != want:
            sys.exit("not the file the owner was shown: " + os.path.basename(path))
    if any(r["round"] == ROUND for r in review.log_rows()):
        sys.exit("round %s is already in the decision log" % ROUND)
    S = st.load()
    draft = read(DRAFT)
    check = {r["unit"]: r for r in read(CHECK)}
    if sorted(r["unit"] for r in draft) != sorted(frame_units(S)):
        sys.exit("the draft does not cover the framework units exactly")
    asked = ("review sheet stage-c-names-placement-sheet.md (sha256 %s...) with Claude's draft name, definition and "
             "recommended placement on every row, read in a file, one reply; the owner replied: %s" % (
                 SHOWN[SHEET][:8], a.reply))

    def put(target, decision, detail, comment):
        review.cmd_decide(argparse.Namespace(target=target, decision=decision, detail=detail, comment=comment,
                                             round=ROUND, asked=asked, by="owner"))

    for r in draft:
        u, c = r["unit"], check[r["unit"]]
        same = c["name_before"] == r["name_th"]
        put(u, "rename", r["name_th"],
            "ร่างโดย Claude; " + ("ชื่อเดิมคงไว้" if same else "ชื่อก่อนหน้า: " + c["name_before"]))
        put(u, "define", r["definition_th"], "ร่างโดย Claude จากชื่อและคำอธิบายย่อของรายการต้นทาง")
        rule = "%s (%s)" % (place_th(c["place_by_rule"]), c["rule"])
        if c["differs_from_rule"] == "yes":
            comment = "ต่างจากกฎที่เขียนไว้ ซึ่งให้ %s; เหตุผล (ร่างโดย Claude เจ้าของงานรับ): %s" % (rule, r["place_reason_th"])
        else:
            comment = "ตรงกับกฎที่เขียนไว้: " + rule
        put(u, "place", r["place_recommended"], comment)
    put("source:DP24", "place", "core",
        "อาชีพของแหล่ง DP24 ซึ่งรายการเป็น unassigned ใน items.csv: กำหนดเป็นแกนร่วมตามคำแนะนำของ Claude "
        "(ผู้ใช้ตาม sources.csv: PK-12 learners, educators, leaders); items.csv ไม่ถูกแก้ เครื่องมืออ่านคำตัดสินนี้จากบันทึก")
    print("rows in the decision log:", len(review.log_rows()), "| sha256", sha(review.LOG))


def cmd_table(a):
    items, fam, props, names = st.tables()
    S = st.load()
    U, A = S["units"], S["attr"]
    frame = sorted(frame_units(S), key=lambda u: (-len(U[u]), u))
    rows, missing = [], []
    for u in frame:
        if any(u not in A[k] for k in st.ATTR):
            missing.append(u)
            continue
        place = A["place"][u]["detail"]
        if any(x not in OCC_TH or x == "unassigned" for x in place.split("|")):
            sys.exit("bad placement for %s: %s" % (u, place))
        rule, basis, c = by_rule(U[u], items)
        r4 = ""
        if rule != "core" and len(U[u]) > 1 and c["2"] and not c["1"]:
            if u not in TEACHING:
                sys.exit("R4 needs a reading for " + u)
            r4 = "teaching" if TEACHING[u] else "propose_officers"
        fw, indep, fams, occ = st.support(U[u], items, fam)
        rows.append({
            "unit": u, "name_th": A["rename"][u]["detail"], "definition_th": A["define"][u]["detail"],
            "place": place, "place_th": place_th(place), "n_items": len(U[u]), "n_sources": len(fw),
            "n_independent_sources": indep, "occupations_of_items": st.occ_text(occ) or "",
            "core_items": c["core"], "place_by_rule": rule, "rule": basis, "r4": r4,
            "differs_from_rule": "yes" if place != rule else "no",
            "made_of": "+".join(S["parts"][u]), "sources": "|".join(fw), "items": "|".join(U[u]),
            "name_seq": A["rename"][u]["seq"], "define_seq": A["define"][u]["seq"], "place_seq": A["place"][u]["seq"],
            "decided_by": "|".join(sorted({A[k][u]["decided_by"] for k in st.ATTR})),
        })
    if missing:
        sys.exit("skills without a name, a definition or a placement: " + " ".join(missing))
    stale = sorted(t for k in st.ATTR for t in A[k] if t not in frame and not t.startswith("source:"))
    dup = [n for n, k in collections.Counter(r["name_th"] for r in rows).items() if k > 1]
    dest = os.path.join(st.OUT, "skills.csv")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    core = [r for r in rows if r["place"] == "core"]
    print("skills %d | named, defined and placed %d | names used twice %d | rows for units no longer in the framework %s" % (
        len(frame), len(rows), len(dup), stale))
    print("by placement:", dict(collections.Counter(r["place"] for r in rows)))
    print("core %d | outside core %d | per occupation outside core: %s" % (
        len(core), len(rows) - len(core), {o: sum(1 for r in rows if o in r["place"].split("|")) for o in OCC}))
    print("by rule now:", dict(collections.Counter(r["rule"] for r in rows)),
          "| placement differs from the rule:", [(r["unit"], r["place_by_rule"], r["place"]) for r in rows if r["differs_from_rule"] == "yes"])
    print("r4:", [(r["unit"], r["r4"]) for r in rows if r["r4"]])
    print("core skills whose items all come from core sources:", [r["unit"] for r in core if r["core_items"] == r["n_items"]])
    print("items in the framework %d | in core skills %d | independent sources: 2 or more %d, one %d" % (
        sum(r["n_items"] for r in rows), sum(r["n_items"] for r in core),
        sum(1 for r in rows if r["n_independent_sources"] >= 2), sum(1 for r in rows if r["n_independent_sources"] < 2)))
    print("source occupations ruled:", st.source_occupations(),
          "| items still unassigned:", sum(1 for r in items.values() if r["occupation"] == "unassigned"))
    print("wrote out/skills.csv | sha256", sha(dest))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("record-sheet")
    r.add_argument("--reply", required=True)
    r.set_defaults(fn=cmd_record)
    t = sub.add_parser("table")
    t.set_defaults(fn=cmd_table)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
