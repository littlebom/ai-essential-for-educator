#!/usr/bin/env python3
"""Merge C003b (field research on AI use in education) into the core skill C019.

    python3 -I tools/research_merge.py propose
        -> research-merge-proposal.csv and docs/methodology/ai-educator/stage-i-research-merge-sheet.md
    python3 -I tools/research_merge.py apply --reply "<owner's words>"

The owner ruled the merge on 2026-12-16 ("รวมเข้าแกนร่วม"), against Claude's recommendation
to keep two skills, after giving C003b the name that C019 already has. `propose` writes the
plan per statement (all seven move unchanged; none is cut, because no statement of C019 or
of another core skill says the same thing) and a definition for C019; it refuses to
overwrite. `apply` writes round 8I to structure-decisions.csv (merge, define), keeps the
statements as they were in out/ksa-items-r4.csv, gives the moved statements ids in C019
with revision "moved", adds rows to out/ksa-revision.csv and replaces C003b by C019 in
quality-reference-coverage.csv. It refuses to run twice or on changed files. Run afterwards:
skills.py table, ksa_view.py, quality.py and the views.
"""
import argparse
import collections
import csv
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import occ_merge_proposal as omp
import review

ROOT, DOCS, OCC = omp.ROOT, omp.DOCS, omp.OCC
OUT = os.path.join(ROOT, "out")
CSV = os.path.join(ROOT, "research-merge-proposal.csv")
SHEET = os.path.join(DOCS, "stage-i-research-merge-sheet.md")
KSA = os.path.join(OUT, "ksa-items.csv")
KEEP = os.path.join(OUT, "ksa-items-r4.csv")
REV = os.path.join(OUT, "ksa-revision.csv")
COV = os.path.join(ROOT, "quality-reference-coverage.csv")
FROM, TO, ROUND, KEY = "C003b", "C019", "8I", "R1"
BY, DAY = "claude-fable-5-2", "2026-12-16"
DEFINE = ("ใช้เครื่องมือ AI สนับสนุนงานวิจัย ตั้งแต่การกำหนดหัวข้อและออกแบบการวิจัย การทบทวนวรรณกรรม จนถึงการวิเคราะห์ข้อมูลและตีความผล "
          "และทำวิจัยเรื่องการใช้ AI ในการศึกษาเพื่อหาจุดที่ควรปรับปรุง ร่วมกับเพื่อนร่วมวิชาชีพและผู้เชี่ยวชาญ")
OWNER_RULING = "รวมเข้าแกนร่วม"


def write(path, rows, fields):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def load():
    skills = {s["unit"]: s for s in omp.read(os.path.join(OUT, "skills.csv"))}
    return skills, omp.read(KSA)


def per_occ(skills, ksa, merged):
    units = [u for u in skills if not (merged and u == FROM)]
    unit_of = lambda r: TO if merged and r["unit"] == FROM else r["unit"]
    return {o: (sum(1 for u in units if o in omp.occs(skills[u])), sum(1 for r in ksa if o in omp.occs(skills[unit_of(r)]))) for o in OCC}


def propose(a):
    if os.path.exists(CSV):
        sys.exit("research-merge-proposal.csv exists: the proposal is frozen once the owner has been asked")
    skills, ksa = load()
    src, tgt = skills[FROM], skills[TO]
    if tgt["place"] != "core" or src["place"] == "core":
        sys.exit("expected a skill outside core and a core target")
    mine = [r for r in ksa if r["unit"] == FROM]
    rows = [{"proposal": KEY, "from_unit": FROM, "to_unit": TO, "ksa_id": r["ksa_id"], "kind": r["kind"], "inferred": r["inferred"],
             "text_th": r["text_th"], "source_items": r["source_items"], "action": "move", "same_as": "",
             "proposed_by": BY, "proposed_at": DAY} for r in mine]
    if set(src["items"].split("|")) - {i for r in mine for i in r["source_items"].split("|")}:
        sys.exit("a source item of %s is cited by no statement" % FROM)
    write(CSV, rows, list(rows[0].keys()))
    n_tgt = sum(1 for r in ksa if r["unit"] == TO)
    core_st = sum(1 for r in ksa if skills[r["unit"]]["place"] == "core")
    now, after = per_occ(skills, ksa, False), per_occ(skills, ksa, True)
    items_after = len(set(tgt["items"].split("|")) | set(src["items"].split("|")))
    indep_after = len(omp.indep(tgt["sources"].split("|")) | omp.indep(src["sources"].split("|")))
    one_src = [u for u, s in skills.items() if s["n_independent_sources"] == "1"]
    L = ["# ใบรายข้อความ: รวมทักษะการวิจัยของนักการศึกษาเข้าทักษะแกนร่วม \"%s\"" % tgt["name_th"], "",
         "สร้างด้วย `tools/research_merge.py propose` เมื่อ 2026-12-16 ยังไม่ได้นำไปใช้", "",
         "**ที่มา:** เจ้าของงานให้ทักษะ %s (%s) ใช้ชื่อ \"%s\" ซึ่งเป็นชื่อของทักษะแกนร่วม %s อยู่แล้ว Claude ถามว่าให้คงแยกและใช้ชื่ออื่น (ที่ Claude แนะนำ) "
         "หรือให้รวมเข้าแกนร่วม เจ้าของงานตอบ \"%s\" ใบนี้แสดงว่าการรวมจะทำอะไรกับข้อความแต่ละข้อ" % (FROM, src["name_th"], tgt["name_th"], TO, OWNER_RULING), "",
         "**วิธีตอบ:** \"ตามที่เสนอ\" หรือระบุข้อที่เห็นต่าง เช่น \"C003b-S03 ให้ตัด\" หรือ \"นิยามใช้ว่า ...\"", "",
         "## สิ่งที่จะเกิดขึ้น", "",
         "| | ตอนนี้ | หลังรวม |", "|---|---|---|",
         "| ทักษะทั้งกรอบ | %d | %d |" % (len(skills), len(skills) - 1),
         "| ทักษะแกนร่วม | %d | %d |" % ((sum(1 for s in skills.values() if s["place"] == "core"),) * 2),
         "| ทักษะเฉพาะ | %d | %d |" % (sum(1 for s in skills.values() if s["place"] != "core"), sum(1 for s in skills.values() if s["place"] != "core") - 1),
         "| ข้อความทั้งกรอบ | %d | %d |" % (len(ksa), len(ksa)),
         "| ข้อความของแกนร่วม | %d | %d |" % (core_st, core_st + len(mine)),
         "| ข้อความของ \"%s\" | %d | %d |" % (tgt["name_th"], n_tgt, n_tgt + len(mine)),
         "| รายการต้นทางของ \"%s\" | %s | %d |" % (tgt["name_th"], tgt["n_items"], items_after),
         "| แหล่งอิสระของ \"%s\" | %s | %d |" % (tgt["name_th"], tgt["n_independent_sources"], indep_after),
         "| ทักษะที่มีแหล่งอิสระแหล่งเดียว | %d | %d |" % (len(one_src), len(one_src) - (1 if FROM in one_src else 0))]
    for o, th in OCC.items():
        L.append("| %s: ทักษะ / ข้อความ | %d / %d | %d / %d |" % ((th,) + now[o] + after[o]))
    L += ["",
          "- **ชื่อของทักษะหลังรวม:** %s (ไม่เปลี่ยน)" % tgt["name_th"],
          "- **นิยามตอนนี้:** %s" % tgt["definition_th"],
          "- **นิยามที่เสนอหลังรวม:** %s" % DEFINE,
          "- **ข้อความทั้ง %d ข้อย้ายด้วยถ้อยคำเดิม ไม่มีข้อใดตัด** เพราะไม่มีข้อความของ \"%s\" หรือของทักษะแกนร่วมอื่นที่พูดเรื่องเดียวกัน: "
          "ข้อของ %s ว่าด้วยการวิจัย*เรื่อง*การใช้ AI ส่วนข้อของ %s ว่าด้วยการใช้ AI *ทำ*งานวิจัย" % (len(mine), tgt["name_th"], FROM, TO),
          "", "## ข้อที่ควรรู้", "",
          "- เนื้อหาของ %s มาจากแหล่งของครู (%s) และเขียนในบริบทครู (\"ร่วมกับเพื่อนครู\" \"ในชั้นเรียน\") หลังรวมจะเป็นแกนร่วมของทุกอาชีพ "
          "รวมถึงนักวิชาการศึกษา ผู้บริหาร อาจารย์มหาวิทยาลัย และบัณฑิต ใบนี้ไม่ได้เสนอแก้ถ้อยคำ" % (FROM, src["sources"].replace("|", ", ")),
          "- ชื่อ \"%s\" ไม่ครอบคลุมส่วนที่เป็นการวิจัยเรื่องการใช้ AI ซึ่งนิยามที่เสนอเพิ่มเข้ามา" % tgt["name_th"],
          "- ข้อที่ย้าย %d จาก %d ข้อเป็นข้ออนุมาน" % (sum(1 for r in mine if r["inferred"] == "yes"), len(mine)),
          "- การรวมนี้เป็นคำตัดสินของเจ้าของงานที่ต่างจากคำแนะนำของ Claude (คงแยก ใช้ชื่ออื่น)",
          "", "## ข้อความของทักษะที่จะถูกรวม", "",
          "| ข้อความ | ประเภท | ข้อความ | ข้อเสนอ |", "|---|---|---|---|"]
    for r in mine:
        L.append("| %s | %s%s | %s | **ย้าย** |" % (r["ksa_id"], omp.KIND[r["kind"]], " (อนุมาน)" if r["inferred"] == "yes" else "", r["text_th"]))
    L += ["", "## ข้อความของทักษะปลายทางตอนนี้ (ไม่เปลี่ยน)", "", "| ข้อความ | ประเภท | ข้อความ |", "|---|---|---|"]
    for r in ksa:
        if r["unit"] == TO:
            L.append("| %s | %s%s | %s |" % (r["ksa_id"], omp.KIND[r["kind"]], " (อนุมาน)" if r["inferred"] == "yes" else "", r["text_th"]))
    L.append("")
    with open(SHEET, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print("statements of %s: %d | move %d cut 0 | inferred %d" % (FROM, len(mine), len(mine), sum(1 for r in mine if r["inferred"] == "yes")))
    print("target statements %d -> %d | items %s -> %d | independent sources %s -> %d | one-source skills %d -> %d" % (
        n_tgt, n_tgt + len(mine), tgt["n_items"], items_after, tgt["n_independent_sources"], indep_after, len(one_src), len(one_src) - (1 if FROM in one_src else 0)))
    print("skills %d -> %d | statements %d -> %d | core statements %d -> %d" % (len(skills), len(skills) - 1, len(ksa), len(ksa), core_st, core_st + len(mine)))
    print("per occupation skills/statements now %s | after %s" % (now, after))
    for p in (CSV, SHEET):
        print("wrote %s | sha256 %s" % (os.path.basename(p), omp.sha(p)))


def apply(a):
    if not a.csv_sha or not a.sheet_sha:
        sys.exit("give --csv-sha and --sheet-sha: the hashes of the files the owner was shown")
    if omp.sha(CSV) != a.csv_sha or omp.sha(SHEET) != a.sheet_sha:
        sys.exit("not the files the owner was shown")
    if any(r["round"] == ROUND for r in review.log_rows()) or os.path.exists(KEEP):
        sys.exit("round %s was already applied" % ROUND)
    skills, ksa = load()
    prop = omp.read(CSV)
    fields = list(ksa[0].keys())
    by_id = {r["ksa_id"]: r for r in ksa}
    for p in prop:
        r = by_id.get(p["ksa_id"])
        if r is None or r["text_th"] != p["text_th"] or r["source_items"] != p["source_items"]:
            sys.exit("%s is not as it was when the proposal was written" % p["ksa_id"])
    if {r["ksa_id"] for r in ksa if r["unit"] == FROM} != {p["ksa_id"] for p in prop} or any(p["action"] != "move" for p in prop):
        sys.exit("the proposal does not cover the statements of %s exactly, or is not all `move`" % FROM)
    asked = ("เจ้าของงานให้ %s ใช้ชื่อของ %s; Claude ถามว่าคงแยกและใช้ชื่ออื่น หรือรวมเข้าแกนร่วม เจ้าของงานตอบ \"%s\"; "
             "ใบรายข้อความ stage-i-research-merge-sheet.md (sha256 %s...) เจ้าของงานตอบ \"%s\"" % (FROM, TO, OWNER_RULING, a.sheet_sha[:8], a.reply))

    def put(target, decision, detail, comment):
        review.cmd_decide(argparse.Namespace(target=target, decision=decision, detail=detail, comment=comment, round=ROUND, by="owner", asked=asked))

    put(FROM, "merge", TO,
        "รวมหลังขั้นที่ 6 ปิดแล้ว ตามคำตัดสินของเจ้าของงาน ซึ่งต่างจากคำแนะนำของ Claude (คงแยก เพราะ %s คือการวิจัยเรื่องการใช้ AI ส่วน %s คือการใช้ AI ทำงานวิจัย); "
        "เจ้าของงานไม่ได้ให้เหตุผลเป็นถ้อยคำ แต่ได้ให้ทักษะนี้ใช้ชื่อเดียวกับ %s; ชื่อทักษะที่ถูกรวม: %s; การจัดวางเดิม: %s; รายการต้นทาง %s รายการย้ายตามไป; ข้อความ %d ข้อ ย้ายทั้งหมด" % (
            FROM, TO, TO, skills[FROM]["name_th"], skills[FROM]["place"], skills[FROM]["n_items"], len(prop)))
    put(TO, "define", DEFINE, "ร่างโดย Claude ให้ครอบคลุมเนื้อหาที่รวมเข้ามาจาก %s; นิยามก่อนหน้า: %s" % (FROM, skills[TO]["definition_th"]))

    shutil.copyfile(KSA, KEEP)
    nxt = collections.Counter()
    for r in ksa:
        if r["unit"] == TO:
            nxt[r["kind"]] = max(nxt[r["kind"]], int(r["ksa_id"].split("-")[1][1:]))
    new_id, moved = {}, collections.defaultdict(list)
    for p in prop:
        nxt[p["kind"]] += 1
        new_id[p["ksa_id"]] = "%s-%s%02d" % (TO, p["kind"], nxt[p["kind"]])
        moved[p["kind"]].append(p["ksa_id"])
    last = {r["kind"]: i for i, r in enumerate(ksa) if r["unit"] == TO}
    out = []
    for i, r in enumerate(ksa):
        if r["unit"] == FROM:
            continue
        out.append(r)
        if r["unit"] == TO and last[r["kind"]] == i:
            for old in moved.pop(r["kind"], []):
                n = dict(by_id[old])
                n.update(ksa_id=new_id[old], unit=TO, revision=(n["revision"] + "+moved") if n["revision"] else "moved", revised_by=BY)
                out.append(n)
    if moved:
        sys.exit("no place found for moved statements of kind %s" % sorted(moved))
    for r in out:
        if r["mirror_of"] in new_id:
            r["mirror_of"] = new_id[r["mirror_of"]]
    if len({r["ksa_id"] for r in out}) != len(out) or len(out) != len(ksa):
        sys.exit("statement ids or count are wrong after the move")
    rev = omp.read(REV)
    rfields = list(rev[0].keys())
    n = max(int(r["row"]) for r in rev)
    rev_new = []
    for p in prop:
        r = by_id[p["ksa_id"]]
        n += 1
        base = {"row": n, "group": "%s (รวมทักษะการวิจัย: %s รวมเข้า %s)" % (KEY, FROM, TO), "ksa_id": p["ksa_id"], "action": "moved",
                "before_th": r["text_th"], "before_en": r["text_en"], "before_source_items": r["source_items"],
                "after_th": r["text_th"], "after_en": r["text_en"], "after_source_items": r["source_items"],
                "reason_th": "ทักษะ %s ถูกรวมเข้า %s ตามคำตัดสินของเจ้าของงาน; ข้อความย้ายด้วยถ้อยคำเดิม รหัสใหม่ %s" % (FROM, TO, new_id[p["ksa_id"]]),
                "drafted_by": BY, "decided_by": "owner", "owner_words": a.reply, "decided_at": DAY}
        rev_new.append({k: base.get(k, "") for k in rfields})
    write(KSA, out, fields)
    write(REV, rev + rev_new, rfields)
    cov = omp.read(COV)
    changed = 0
    for r in cov:
        ids = [x for x in r["skills"].split(";") if x]
        new = []
        for x in ids:
            x = TO if x == FROM else x
            if x not in new:
                new.append(x)
        if new != ids:
            r["skills"] = ";".join(new)
            changed += 1
    write(COV, cov, list(cov[0].keys()))
    print("statements %d -> %d | moved %d | new ids: %s" % (len(ksa), len(out), len(new_id), ", ".join("%s>%s" % kv for kv in new_id.items())))
    print("revision rows added %d (rows now %d) | coverage rows changed %d" % (len(rev_new), len(rev) + len(rev_new), changed))
    for p in (review.LOG, KEEP, KSA, REV, COV):
        print("%s | sha256 %s" % (os.path.basename(p), omp.sha(p)))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("propose").set_defaults(fn=propose)
    p = sub.add_parser("apply")
    p.add_argument("--reply", required=True)
    p.add_argument("--csv-sha", default="")
    p.add_argument("--sheet-sha", default="")
    p.set_defaults(fn=apply)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
