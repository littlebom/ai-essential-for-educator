#!/usr/bin/env python3
"""Apply the owner's answer to the core-merge sheet (stage-g-core-merge-sheet.md).

    python3 -I tools/core_merge_apply.py --reply "<owner's words>"

The owner accepted the sheet as proposed (2026-12-16). This writes, in order:
  1 structure-decisions.csv  round 8M: one `merge` row per absorbed skill, and a `define` row
                             for each target whose definition the sheet proposed to change
  2 out/ksa-items-r2.csv     the statements as they were before this change (kept)
  3 out/ksa-items.csv        statements marked `move` get an id in the target skill and
                             revision "moved"; statements marked `cut` are taken out
  4 out/ksa-revision.csv     one row per moved or cut statement, with the reason
  5 quality-reference-coverage.csv  the ids of absorbed skills replaced by their targets
Run afterwards: skills.py table, ksa_view.py, quality.py and the views.
Refuses to run twice, when the sheet or the proposal file is not the one the owner was
shown, or when a statement is not as it was when the proposal was written.
"""
import argparse
import collections
import csv
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import core_merge_proposal as cmp_
import review

ROOT = cmp_.ROOT
OUT = os.path.join(ROOT, "out")
ROUND = "8M"
SHOWN = {cmp_.CSV: "f14367c82c62daef149f311d10da9348476a5116f4d0b3b7ee2b3722fff97261",
         cmp_.SHEET: "b4139fb2418e80ca89e15221ffc4a2a25eee5ec26126b7808ff1a6b4f8d240e5"}
KSA = os.path.join(OUT, "ksa-items.csv")
KEEP = os.path.join(OUT, "ksa-items-r2.csv")
REV = os.path.join(OUT, "ksa-revision.csv")
COV = os.path.join(ROOT, "quality-reference-coverage.csv")
BY = "claude-fable-5-2"
DAY = "2026-12-16"


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(path, rows, fields):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reply", required=True)
    a = ap.parse_args()
    for path, want in SHOWN.items():
        if sha(path) != want:
            sys.exit("not the file the owner was shown: " + os.path.basename(path))
    if any(r["round"] == ROUND for r in review.log_rows()) or os.path.exists(KEEP):
        sys.exit("round %s was already applied" % ROUND)
    prop = read(cmp_.CSV)
    ksa = read(KSA)
    fields = list(ksa[0].keys())
    by_id = {r["ksa_id"]: r for r in ksa}
    skills = {s["unit"]: s for s in read(os.path.join(OUT, "skills.csv"))}
    gone = {m["from"]: m["to"] for m in cmp_.M.values()}
    for p in prop:
        r = by_id.get(p["ksa_id"])
        if r is None or r["text_th"] != p["text_th"] or r["source_items"] != p["source_items"]:
            sys.exit("%s is not as it was when the proposal was written" % p["ksa_id"])
    if {r["ksa_id"] for r in ksa if r["unit"] in gone} != {p["ksa_id"] for p in prop}:
        sys.exit("the proposal does not cover the statements of the absorbed skills exactly")

    # 1 structure decisions
    asked = "ใบเสนอ stage-g-core-merge-sheet.md (sha256 %s...) ข้อ %%s; เจ้าของงานตอบ \"%s\"" % (SHOWN[cmp_.SHEET][:8], a.reply)
    for key, m in cmp_.M.items():
        mine = [p for p in prop if p["proposal"] == key]
        nm = sum(1 for p in mine if p["action"] == "move")
        review.cmd_decide(argparse.Namespace(
            target=m["from"], decision="merge", detail=m["to"], round=ROUND, by="owner", asked=asked % key,
            comment="รวมหลังขั้นที่ 6 ปิดแล้ว ตามการวิเคราะห์ความซ้ำซ้อนของข้อความ K/S/A (ข้อเสนอของ Claude เจ้าของงานรับ): %s; ชื่อทักษะที่ถูกรวม: %s; "
                    "รายการต้นทาง %s รายการย้ายตามไป; ข้อความ %d ข้อ ย้าย %d ตัด %d" % (
                        m["why"], skills[m["from"]]["name_th"], skills[m["from"]]["n_items"], len(mine), nm, len(mine) - nm)))
        if m["define"]:
            review.cmd_decide(argparse.Namespace(
                target=m["to"], decision="define", detail=m["define"], round=ROUND, by="owner", asked=asked % key,
                comment="ร่างโดย Claude ให้ครอบคลุมเนื้อหาที่รวมเข้ามาจาก %s; นิยามก่อนหน้า: %s" % (m["from"], skills[m["to"]]["definition_th"])))

    # 2-4 statements
    shutil.copyfile(KSA, KEEP)
    action = {p["ksa_id"]: p for p in prop}
    nxt = collections.Counter()
    for r in ksa:
        if r["unit"] not in gone:
            u, k = r["unit"], r["kind"]
            nxt[(u, k)] = max(nxt[(u, k)], int(r["ksa_id"].split("-")[1][1:]))
    new_id, moved = {}, collections.defaultdict(list)
    for p in prop:
        if p["action"] == "move":
            k = (p["to_unit"], p["kind"])
            nxt[k] += 1
            new_id[p["ksa_id"]] = "%s-%s%02d" % (p["to_unit"], p["kind"], nxt[k])
            moved[k].append(p["ksa_id"])
    last = {}
    for i, r in enumerate(ksa):
        if r["unit"] not in gone:
            last[(r["unit"], r["kind"])] = i
    out, rev_new = [], []
    for i, r in enumerate(ksa):
        if r["unit"] not in gone:
            out.append(r)
            k = (r["unit"], r["kind"])
            if last[k] == i:
                for old in moved.pop(k, []):
                    n = dict(by_id[old])
                    n.update(ksa_id=new_id[old], unit=r["unit"], revision=(n["revision"] + "+moved") if n["revision"] else "moved", revised_by=BY)
                    out.append(n)
    if moved:
        sys.exit("no place found for moved statements of %s" % sorted(moved))
    cleared = []
    for r in out:
        ref = r["mirror_of"]
        if ref in action:
            r["mirror_of"] = new_id.get(ref, "")
            if not r["mirror_of"]:
                cleared.append((r["ksa_id"], ref))
    if len({r["ksa_id"] for r in out}) != len(out):
        sys.exit("a statement id would be used twice")
    rev = read(REV)
    rfields = list(rev[0].keys())
    n = max(int(r["row"]) for r in rev)
    for p in prop:
        r = by_id[p["ksa_id"]]
        n += 1
        m = cmp_.M[p["proposal"]]
        base = {"row": n, "group": "%s (ใบเสนอการรวมทักษะแกนร่วม: %s รวมเข้า %s)" % (p["proposal"], m["from"], m["to"]), "ksa_id": p["ksa_id"],
                "before_th": r["text_th"], "before_en": r["text_en"], "before_source_items": r["source_items"],
                "drafted_by": BY, "decided_by": "owner", "owner_words": a.reply, "decided_at": DAY}
        if p["action"] == "move":
            base.update(action="moved", after_th=r["text_th"], after_en=r["text_en"], after_source_items=r["source_items"],
                        reason_th="ทักษะ %s ถูกรวมเข้า %s; ข้อความย้ายด้วยถ้อยคำเดิม รหัสใหม่ %s" % (m["from"], m["to"], new_id[p["ksa_id"]]))
        else:
            base.update(action="cut", after_th="", after_en="", after_source_items="",
                        reason_th="ทักษะ %s ถูกรวมเข้า %s; มีข้อความที่พูดเรื่องเดียวกันอยู่แล้ว: %s%s (%s); การอ้างอิงของข้อนี้ไม่ได้ย้ายไปให้ข้อความนั้น" % (
                            m["from"], m["to"], p["same_as"], "" if p["same_as_in_target"] == "yes" else " ซึ่งอยู่ในทักษะอื่น", p["same_as_text_th"]))
        rev_new.append({k: base.get(k, "") for k in rfields})
    write(KSA, out, fields)
    write(REV, rev + rev_new, rfields)

    # 5 Claude's coverage mapping names skills by id
    cov = read(COV)
    changed = 0
    for r in cov:
        ids = [x for x in r["skills"].split(";") if x]
        new = []
        for x in ids:
            x = gone.get(x, x)
            if x not in new:
                new.append(x)
        if new != ids:
            r["skills"] = ";".join(new)
            changed += 1
    write(COV, cov, list(cov[0].keys()))

    print("statements before %d | moved %d | cut %d | after %d" % (len(ksa), len(new_id), len(prop) - len(new_id), len(out)))
    print("new ids: %s" % ", ".join("%s>%s" % kv for kv in new_id.items()))
    print("mirror_of cleared because the mirrored statement was cut: %s" % cleared)
    print("revision rows added %d (rows now %d) | coverage rows changed %d" % (len(rev_new), len(rev) + len(rev_new), changed))
    for p in (review.LOG, KEEP, KSA, REV, COV):
        print("%s | sha256 %s" % (os.path.basename(p), sha(p)))


if __name__ == "__main__":
    main()
