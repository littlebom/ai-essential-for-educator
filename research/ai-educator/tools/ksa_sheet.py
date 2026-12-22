#!/usr/bin/env python3
"""Step 7: a readable copy of the drafted K/S/A statements, with simple counts.

    python3 -I tools/ksa_sheet.py     -> out/ksa-draft.md

Reads out/ksa-items.csv and out/ksa-skills.csv (written by draft_ksa.py collect) and
out/skills.csv. Changes nothing. The counts printed here are for the method record;
the quality report (Step 8) is a separate step.
"""
import collections
import csv
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import structure as st

OCC_TH = {"core": "แกนร่วม", "1": "นักวิชาการศึกษา", "2": "นักการศึกษา", "4": "ผู้บริหาร",
          "5": "อาจารย์", "6": "บัณฑิต"}
KIND_TH = {"K": "ความรู้ (K)", "S": "ทักษะ (S)", "A": "ทัศนคติ (A)"}
ORDER = ["core", "1|4", "4", "4|5", "2|5|6", "2", "1|2", "2|6", "6"]


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def place_th(p):
    return " + ".join(OCC_TH[x] for x in p.split("|"))


def cell(t):
    return t.replace("|", "/").replace("\n", " ")


def main():
    skills = read(os.path.join(st.OUT, "skills.csv"))
    rows = read(os.path.join(st.OUT, "ksa-items.csv"))
    per = {r["unit"]: r for r in read(os.path.join(st.OUT, "ksa-skills.csv"))}
    by_unit = collections.OrderedDict()
    for r in rows:
        by_unit.setdefault(r["unit"], []).append(r)
    kinds = collections.Counter(r["kind"] for r in rows)
    inferred = collections.Counter(r["kind"] for r in rows if r["inferred"] == "yes")
    no_ev = collections.Counter(r["kind"] for r in rows if not r["evidence"])
    L = []
    w = L.append
    w("# ร่างรายการ K/S/A: AI Essential for Educator")
    w("")
    w("สร้างด้วย `tools/ksa_sheet.py` จาก `out/ksa-items.csv`")
    w("")
    w("**สถานะ: ร่างของโมเดล (%s) ยังไม่ได้ทบทวนโดยเจ้าของงาน ยังไม่ผ่านรายงานคุณภาพ (ขั้นที่ 8) และยังไม่ผ่านผู้เชี่ยวชาญ**" % (
        rows[0]["model"] if rows else ""))
    w("")
    w("- ทุกข้ออ้างรหัสรายการต้นทางของทักษะนั้น รหัสอยู่ใน `out/ksa-items.csv`")
    w("- \"อนุมาน\" คือข้อที่โมเดลระบุว่ารายการต้นทางบอกเป็นนัยแต่ไม่ได้เขียนไว้ตรง ๆ")
    w("")
    w("## ตัวเลขรวม")
    w("")
    w("| | K | S | A | รวม |")
    w("|---|---|---|---|---|")
    w("| จำนวนข้อ | %d | %d | %d | %d |" % (kinds["K"], kinds["S"], kinds["A"], len(rows)))
    w("| ข้อที่โมเดลระบุว่าอนุมาน | %d | %d | %d | %d |" % (inferred["K"], inferred["S"], inferred["A"], sum(inferred.values())))
    w("| ข้อที่ไม่ได้อ้างข้อความย่อยของแหล่ง | %d | %d | %d | %d |" % (no_ev["K"], no_ev["S"], no_ev["A"], sum(no_ev.values())))
    w("")
    w("ทักษะที่มีร่าง: %d จาก %d" % (len(by_unit), len(skills)))
    w("")
    k = 0
    for p in ORDER + sorted({s["place"] for s in skills} - set(ORDER)):
        sel = [s for s in skills if s["place"] == p]
        if not sel:
            continue
        w("## %s (%d ทักษะ)" % (place_th(p), len(sel)))
        w("")
        for s in sel:
            k += 1
            u = s["unit"]
            w("### %d. %s (%s)" % (k, s["name_th"], u))
            w("")
            w("**คำนิยาม:** " + cell(s["definition_th"]))
            w("")
            if u not in by_unit:
                w("ยังไม่มีร่าง")
                w("")
                continue
            m = per[u]
            w("รายการต้นทาง %s ข้อ | ถูกอ้าง %s ข้อ%s" % (
                m["n_source_items"], m["source_items_cited"],
                (" | ไม่มีข้อใดอ้าง: " + m["source_items_not_cited"].replace("|", ", ")) if m["source_items_not_cited"] else ""))
            w("")
            w("| รหัส | ชนิด | ข้อความ | รายการต้นทางที่อ้าง | อนุมาน |")
            w("|---|---|---|---|---|")
            for r in by_unit[u]:
                w("| %s | %s | %s | %d | %s |" % (r["ksa_id"], r["kind"], cell(r["text_th"]),
                                               len(r["source_items"].split("|")), "ใช่" if r["inferred"] == "yes" else ""))
            w("")
            if m["note_th"]:
                w("หมายเหตุของโมเดล: " + cell(m["note_th"]))
                w("")
    dest = os.path.join(st.OUT, "ksa-draft.md")
    with open(dest, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    n_items = sum(int(m["n_source_items"]) for m in per.values())
    cited = sum(int(m["source_items_cited"]) for m in per.values())
    words = sorted(len(r["text_en"].split()) for r in rows)
    print("skills with a draft %d of %d | statements %d | by kind %s" % (len(by_unit), len(skills), len(rows), dict(kinds)))
    print("per skill, statements: smallest %d, largest %d" % (
        min(len(v) for v in by_unit.values()), max(len(v) for v in by_unit.values())))
    print("inferred %s | without a quoted statement %s" % (dict(inferred), dict(no_ev)))
    print("source items cited %d of %d | skills with an item no statement cites: %d" % (
        cited, n_items, sum(1 for m in per.values() if m["source_items_not_cited"])))
    print("statements citing a quoted statement of an item they do not cite: %d" % sum(1 for r in rows if r["evidence_of_an_item_not_cited"]))
    print("English text over 25 words: %d (longest %d) | Thai text without Latin 'AI': %d | Thai text with 'เอไอ' or 'ปัญญาประดิษฐ์': %d" % (
        sum(1 for x in words if x > 25), words[-1], sum(1 for r in rows if "AI" not in r["text_th"]),
        sum(1 for r in rows if "เอไอ" in r["text_th"] or "ปัญญาประดิษฐ์" in r["text_th"])))
    dup = [t for t, n in collections.Counter(r["text_th"] for r in rows).items() if n > 1]
    print("identical Thai statements used more than once: %d" % len(dup))
    print("skills with a model note: %d | attempts over 1: %s" % (
        sum(1 for m in per.values() if m["note_th"]), [(m["unit"], m["attempts"]) for m in per.values() if int(m["attempts"]) > 1]))
    print("wrote out/ksa-draft.md | lines", len(L), "| sha256", hashlib.sha256(open(dest, "rb").read()).hexdigest())


if __name__ == "__main__":
    main()
