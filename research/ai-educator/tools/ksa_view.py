#!/usr/bin/env python3
"""After the revision: a readable copy of the K/S/A statements and a view per occupation.

    python3 -I tools/ksa_view.py   -> out/ksa-revised.md, out/ksa-by-occupation.csv

Reads out/ksa-items.csv (the revised file, with the columns revision and mirror_of)
and out/skills.csv. Changes nothing. An occupation's skills are the core skills plus
the skills whose accepted placement names that occupation.
"""
import collections
import csv
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "out")
OCC = ["1", "2", "4", "5", "6"]
OCC_TH = {"core": "แกนร่วม", "1": "นักวิชาการศึกษา", "2": "นักการศึกษา (รวมครูผู้สอน)", "4": "ผู้บริหารด้านการศึกษา",
          "5": "อาจารย์มหาวิทยาลัยสายการศึกษา", "6": "บัณฑิตครุศาสตร์/ศึกษาศาสตร์"}
KIND_TH = {"K": "ความรู้", "S": "ทักษะ", "A": "ทัศนคติ"}
# "moved": the statement came from a skill that was merged into this one (round 8M); a statement
# rewritten earlier and moved later carries "rewritten+moved"
REV_TH = {"moved": "\u0e22\u0e49\u0e32\u0e22\u0e21\u0e32\u0e08\u0e32\u0e01\u0e17\u0e31\u0e01\u0e29\u0e30\u0e17\u0e35\u0e48\u0e16\u0e39\u0e01\u0e23\u0e27\u0e21","rewritten": "Claude เขียนใหม่", "added": "Claude เพิ่ม", "citation_added": "เพิ่มการอ้างอิง"}


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def cell(t):
    return t.replace("|", "/").replace("\n", " ")


def main():
    skills = read(os.path.join(OUT, "skills.csv"))
    rows = read(os.path.join(OUT, "ksa-items.csv"))
    if "revision" not in rows[0]:
        sys.exit("out/ksa-items.csv is not the revised file")
    by_unit = collections.OrderedDict()
    for r in rows:
        by_unit.setdefault(r["unit"], []).append(r)
    missing = [s["unit"] for s in skills if s["unit"] not in by_unit]
    extra = [u for u in by_unit if u not in {s["unit"] for s in skills}]
    if missing or extra:
        sys.exit("skills without statements %s | statements of unknown skills %s" % (missing, extra))
    n = {u: collections.Counter(r["kind"] for r in v) for u, v in by_unit.items()}
    core = [s for s in skills if s["place"] == "core"]
    own = {o: [s for s in skills if s["place"] != "core" and o in s["place"].split("|")] for o in OCC}
    occ_rows, summary = [], []
    for o in OCC:
        sel = core + own[o]
        k = collections.Counter()
        for s in sel:
            k.update(n[s["unit"]])
            occ_rows.append({"occupation": o, "occupation_th": OCC_TH[o], "unit": s["unit"], "name_th": s["name_th"],
                             "place": s["place"], "shared_or_own": "core" if s["place"] == "core" else "own",
                             "K": n[s["unit"]]["K"], "S": n[s["unit"]]["S"], "A": n[s["unit"]]["A"]})
        ko = collections.Counter()
        for s in own[o]:
            ko.update(n[s["unit"]])
        summary.append((o, len(core), len(own[o]), len(sel), k, ko))
    dest_csv = os.path.join(OUT, "ksa-by-occupation.csv")
    with open(dest_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(occ_rows[0].keys()))
        w.writeheader()
        w.writerows(occ_rows)
    kinds = collections.Counter(r["kind"] for r in rows)
    inferred = collections.Counter(r["kind"] for r in rows if r["inferred"] == "yes")
    rev = collections.Counter(r["revision"] for r in rows if r["revision"])
    L = []
    w = L.append
    w("# กรอบ AI Essential for Educator: ทักษะและรายการ K/S/A (ฉบับแก้หลังรายงานคุณภาพ)")
    w("")
    w("สร้างด้วย `tools/ksa_view.py` จาก `out/ksa-items.csv` และ `out/skills.csv`")
    w("")
    w("**สถานะ: ร่าง** โมเดล gemini-4-hydrogen ร่างในขั้นที่ 7; Claude เสนอแก้หลังรายงานคุณภาพ และเจ้าของงานรับข้อเสนอทั้งชุดเมื่อ 2026-12-16 "
      "ยังไม่มีผู้ใดทบทวนเนื้อหาทีละข้อ และยังไม่ผ่านผู้เชี่ยวชาญ")
    w("")
    w("## แต่ละอาชีพมีทักษะและรายการ K/S/A เท่าใด")
    w("")
    w("ทักษะของอาชีพหนึ่ง = ทักษะแกนร่วม (ใช้กับทุกอาชีพ) + ทักษะเฉพาะที่จัดให้อาชีพนั้น ทักษะเฉพาะหนึ่งทักษะอาจจัดให้มากกว่าหนึ่งอาชีพ")
    w("")
    w("| อาชีพ | ทักษะแกนร่วม | ทักษะเฉพาะ | รวมทักษะ | K | S | A | รวมรายการ | ในนี้เป็นของทักษะเฉพาะ |")
    w("|---|---|---|---|---|---|---|---|---|")
    for o, nc, no, nt, k, ko in summary:
        w("| %s | %d | %d | %d | %d | %d | %d | %d | %d |" % (OCC_TH[o], nc, no, nt, k["K"], k["S"], k["A"], sum(k.values()), sum(ko.values())))
    w("")
    w("ข้อจำกัดของตารางนี้:")
    w("")
    w("- รายการของทักษะแกนร่วมเป็นชุดเดียวกันทุกอาชีพ กรอบนี้ไม่ได้แยกว่าอาชีพใดต้องทำได้ลึกกว่า")
    w("- การจัดทักษะให้อาชีพมาจากกลุ่มเป้าหมายที่แหล่งระบุ อาชีพที่มีแหล่งน้อยจึงมีทักษะเฉพาะน้อย ไม่ได้แปลว่าอาชีพนั้นต้องการทักษะน้อยกว่า")
    w("- รายการทั้งหมดคือสิ่งที่กรอบที่ตีพิมพ์แล้วระบุไว้ ยังไม่ใช่ข้อสรุปที่ผู้เชี่ยวชาญรับรอง")
    w("")
    w("## ทักษะเฉพาะของแต่ละอาชีพ")
    w("")
    for o in OCC:
        w("**%s** (%d ทักษะ): %s" % (OCC_TH[o], len(own[o]), "; ".join("%s (%s)" % (s["name_th"], s["unit"]) for s in own[o]) or "ไม่มี"))
        w("")
    w("## ตัวเลขรวม")
    w("")
    w("| | K | S | A | รวม |")
    w("|---|---|---|---|---|")
    w("| จำนวนข้อ | %d | %d | %d | %d |" % (kinds["K"], kinds["S"], kinds["A"], len(rows)))
    w("| ข้อที่อนุมาน (แหล่งไม่ได้เขียนไว้ตรง ๆ) | %d | %d | %d | %d |" % (inferred["K"], inferred["S"], inferred["A"], sum(inferred.values())))
    w("")
    w("ทักษะ %d ทักษะ | ข้อที่ Claude เขียนใหม่ %d, เพิ่ม %d, เพิ่มการอ้างอิง %d | ข้อความรู้ที่มีเนื้อหาเดียวกับข้อทักษะในทักษะเดียวกัน %d" % (
        len(skills), rev["rewritten"], rev["added"], rev["citation_added"], sum(1 for r in rows if r["mirror_of"])))
    w("")
    places = ["core"] + sorted({s["place"] for s in skills} - {"core"}, key=lambda p: (-sum(1 for s in skills if s["place"] == p), p))
    k = 0
    for p in places:
        sel = [s for s in skills if s["place"] == p]
        w("## %s (%d ทักษะ)" % (" + ".join(OCC_TH[x] for x in p.split("|")), len(sel)))
        w("")
        for s in sel:
            k += 1
            u = s["unit"]
            w("### %d. %s (%s)" % (k, s["name_th"], u))
            w("")
            w("**คำนิยาม:** " + cell(s["definition_th"]))
            w("")
            w("รายการต้นทาง %s ข้อ จาก %s แหล่งอิสระ" % (s["n_items"], s["n_independent_sources"]))
            w("")
            w("| รหัส | ประเภท | ข้อความ | รายการต้นทางที่อ้าง | หมายเหตุ |")
            w("|---|---|---|---|---|")
            for r in by_unit[u]:
                note = []
                if r["inferred"] == "yes":
                    note.append("อนุมาน")
                if r["revision"]:
                    note.append("; ".join(REV_TH[x] for x in r["revision"].split("+")))
                if r["mirror_of"]:
                    note.append("เนื้อหาเดียวกับ " + r["mirror_of"].replace("|", ", "))
                w("| %s | %s | %s | %d | %s |" % (r["ksa_id"], KIND_TH[r["kind"]], cell(r["text_th"]),
                                               len(r["source_items"].split("|")), "; ".join(note)))
            w("")
    dest = os.path.join(OUT, "ksa-revised.md")
    with open(dest, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    for o, nc, no, nt, kk, ko in summary:
        print("occupation %s | core skills %d | own skills %d | all %d | K %d S %d A %d = %d | of own skills %d" % (
            o, nc, no, nt, kk["K"], kk["S"], kk["A"], sum(kk.values()), sum(ko.values())))
    cs = collections.Counter()
    for s in core:
        cs.update(n[s["unit"]])
    print("core statements: %d %s | statements of skills outside core: %d" % (sum(cs.values()), dict(cs), len(rows) - sum(cs.values())))
    print("statements %d | by kind %s | inferred %s | revision %s | per skill min %d max %d" % (
        len(rows), dict(kinds), dict(inferred), dict(rev), min(len(v) for v in by_unit.values()), max(len(v) for v in by_unit.values())))
    print("wrote out/ksa-revised.md | lines %d | sha256 %s" % (len(L), hashlib.sha256(open(dest, "rb").read()).hexdigest()))
    print("wrote out/ksa-by-occupation.csv | rows %d | sha256 %s" % (len(occ_rows), hashlib.sha256(open(dest_csv, "rb").read()).hexdigest()))


if __name__ == "__main__":
    main()
