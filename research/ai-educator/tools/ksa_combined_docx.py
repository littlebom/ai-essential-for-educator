#!/usr/bin/env python3
"""One easy-to-read Word file for all five occupations (imported into the online doc).

    python3 tools/ksa_combined_docx.py RAW_DIR   -> RAW_DIR/ksa-all-occupations-raw.docx

Made for reading, not for checking: the core skills appear once, then each occupation's own
skills; statements are plain bullet lists without statement or source-item codes; each skill
names the sources it rests on, and the sources are listed at the end. The full trace (codes,
source items, locators) stays in the per-occupation files (tools/ksa_occupation_md.py,
tools/ksa_occupation_docx.py). Needs python-docx (run without -I); the raw file goes through
fixing-thai-docx. Reads out/skills.csv, out/ksa-items.csv, items.csv and sources.csv.
Source rights: no wording of any source is shown, only its id, title and link.
"""
import collections
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ksa_occupation_md as M  # noqa: E402

from docx import Document  # noqa: E402
from docx.shared import Pt, Cm  # noqa: E402

SHORT = {"1": "นักวิชาการศึกษา", "2": "นักการศึกษา", "4": "ผู้บริหาร", "5": "อาจารย์มหาวิทยาลัย", "6": "บัณฑิต"}
LABEL = {"K": "ความรู้: สิ่งที่ต้องรู้", "S": "ทักษะ: สิ่งที่ต้องทำได้", "A": "ทัศนคติ: สิ่งที่ต้องให้คุณค่า"}


def main():
    raw = sys.argv[1]
    os.makedirs(raw, exist_ok=True)
    skills = M.read(os.path.join(M.OUT, "skills.csv"))
    rows = M.read(os.path.join(M.OUT, "ksa-items.csv"))
    items = {r["item_id"]: r for r in M.read(os.path.join(M.ROOT, "items.csv"))}
    sources = {r["id"]: r for r in M.read(os.path.join(M.ROOT, "sources.csv"))}
    ksa = collections.defaultdict(list)
    for r in rows:
        ksa[r["unit"]].append(r)
    core = [s for s in skills if s["place"] == "core"]
    other = [s for s in skills if s["place"] != "core"]
    own = {o: [s for s in other if o in s["place"].split("|")] for o, _, _ in M.OCC}
    n_st = lambda sk: sum(len(ksa[s["unit"]]) for s in sk)

    doc = Document()
    for sec in doc.sections:
        sec.left_margin = sec.right_margin = Cm(2)
    doc.styles["Normal"].font.size = Pt(14)
    shown = {"K": 0, "S": 0, "A": 0}
    cited = set()

    def table(head, body):
        t = doc.add_table(rows=1, cols=len(head))
        t.style = "Table Grid"
        for c, h in zip(t.rows[0].cells, head):
            c.text = h
            for r in c.paragraphs[0].runs:
                r.bold = True
        for row in body:
            for c, v in zip(t.add_row().cells, row):
                c.text = str(v)
        doc.add_paragraph()

    def skill(title, s, level, occ=None):
        u = s["unit"]
        doc.add_heading(title, level)
        places = s["place"].split("|")
        if occ and len(places) > 1:
            p = doc.add_paragraph()
            p.add_run("ใช้ร่วมกับ: %s" % ", ".join(M.NAME[x] for x in places if x != occ)).italic = True
        doc.add_paragraph(s["definition_th"])
        for k in "KSA":
            st = [r for r in ksa[u] if r["kind"] == k]
            doc.add_paragraph().add_run("%s (%d)" % (LABEL[k], len(st))).bold = True
            for r in st:
                p = doc.add_paragraph(r["text_th"], style="List Bullet")
                if r["inferred"] == "yes":
                    p.add_run(" (อนุมาน)").italic = True
                shown[k] += 1
        fw = collections.Counter(items[i]["framework_id"] for r in ksa[u] for i in r["source_items"].split("|") if i)
        cited.update(fw)
        q = doc.add_paragraph().add_run("แหล่งอ้างอิง: %s" % ", ".join(sorted(fw, key=lambda f: (-fw[f], f))))
        q.font.size = Pt(12)

    doc.add_heading("ความรู้ ทักษะ และทัศนคติด้าน AI สำหรับบุคลากรด้านการศึกษา 5 อาชีพ", 0)
    doc.add_paragraph("AI Essential for Educator · ข้อมูล ณ %s · ร่าง ยังไม่ผ่านการทบทวนของผู้เชี่ยวชาญ" % M.AS_OF)
    doc.add_paragraph("บุคลากรด้านการศึกษาทุกอาชีพต้องมีทักษะแกนร่วม %d ทักษะ และแต่ละอาชีพมีทักษะเฉพาะเพิ่มอีก 1 ถึง %d ทักษะ "
                      "รวมทั้งกรอบมี %d ทักษะ และรายการความรู้ ทักษะ ทัศนคติ %d รายการ ซึ่งสังเคราะห์จากกรอบสมรรถนะและงานวิจัยที่ตีพิมพ์แล้ว %d แหล่ง" % (
                          len(core), max(len(v) for v in own.values()), len(skills), len(rows), len({items[i]["framework_id"] for r in rows for i in r["source_items"].split("|") if i})))

    doc.add_heading("ภาพรวม: แต่ละอาชีพต้องมีทักษะใด", 1)
    table(["อาชีพ", "ทักษะแกนร่วม", "ทักษะเฉพาะ", "รวมทักษะ", "รายการความรู้ ทักษะ ทัศนคติ"],
          [[nm, len(core), len(own[o]), len(core) + len(own[o]), n_st(core) + n_st(own[o])] for o, nm, _ in M.OCC])
    doc.add_paragraph("ทักษะทั้ง %d ทักษะ และอาชีพที่ต้องมี (✓): ทักษะเฉพาะ %d ทักษะอยู่ด้านบน ทักษะแกนร่วม %d ทักษะอยู่ด้านล่าง" % (
        len(skills), len(other), len(core)))
    order = sorted(other, key=lambda s: ([o for o, _, _ in M.OCC].index(s["place"].split("|")[0]), -len(s["place"].split("|"))))
    blank = [""] * len(M.OCC)
    table(["ทักษะ"] + [SHORT[o] for o, _, _ in M.OCC],
          [["ทักษะเฉพาะ %d ทักษะ" % len(other)] + blank]
          + [[s["name_th"]] + ["✓" if o in s["place"].split("|") else "" for o, _, _ in M.OCC] for s in order]
          + [["ทักษะแกนร่วม %d ทักษะ (ทุกอาชีพ)" % len(core)] + blank]
          + [[s["name_th"]] + ["✓"] * len(M.OCC) for s in core])
    doc.add_heading("วิธีอ่าน", 2)
    for t in ["ทุกอาชีพอ่านส่วนที่ 1 ทักษะแกนร่วม แล้วอ่านทักษะเฉพาะของอาชีพตนในส่วนที่ 2",
              "แต่ละทักษะมีนิยาม แล้วแบ่งรายการเป็น ความรู้ (สิ่งที่ต้องรู้) ทักษะ (สิ่งที่ต้องทำได้) และทัศนคติ (สิ่งที่ต้องให้คุณค่า)",
              "(อนุมาน) คือรายการที่แหล่งไม่ได้เขียนไว้ตรง ๆ แต่สรุปจากเนื้อหาของแหล่ง",
              "ท้ายแต่ละทักษะบอกรหัสแหล่งที่รองรับ เรียงจากแหล่งที่อ้างมากไปน้อย ชื่อเต็มอยู่ในรายการอ้างอิงท้ายเอกสาร "
              "รหัสรายการและตำแหน่งในต้นฉบับอยู่ในเอกสารรายอาชีพ"]:
        doc.add_paragraph(t, style="List Bullet")

    doc.add_heading("ส่วนที่ 1 ทักษะแกนร่วม: ทุกอาชีพต้องมี %d ทักษะ" % len(core), 1)
    for i, s in enumerate(core, 1):
        skill("%d. %s" % (i, s["name_th"]), s, 2)

    doc.add_heading("ส่วนที่ 2 ทักษะเฉพาะของแต่ละอาชีพ", 1)
    doc.add_paragraph("ทักษะที่ใช้ร่วมกันหลายอาชีพแสดงซ้ำในทุกอาชีพที่ต้องมี เพื่อให้อ่านเฉพาะอาชีพของตนได้ครบ")
    seen = set()
    for o, nm, _ in M.OCC:
        doc.add_heading("%s: ทักษะเฉพาะ %d ทักษะ" % (nm, len(own[o])), 2)
        doc.add_paragraph("นอกจากทักษะแกนร่วม %d ทักษะ %s ต้องมี: %s" % (len(core), nm, ", ".join(s["name_th"] for s in own[o])))
        for i, s in enumerate(own[o], 1):
            skill("%s %d. %s" % (SHORT[o], i, s["name_th"]), s, 3, o)
            seen.add(s["unit"])

    doc.add_heading("รายการอ้างอิง", 1)
    table(["รหัส", "แหล่ง"], [[fw, "%s (%s). %s. %s" % (sources[fw]["publisher"], sources[fw]["year"], sources[fw]["title"], sources[fw]["landing_url"])]
                              for fw in sorted(cited)])
    p = os.path.join(raw, "ksa-all-occupations-raw.docx")
    doc.save(p)
    print("skills: core %d + own %d (all own shown: %s) | statements shown K %d S %d A %d = %d (unique %d) | sources %d | %s" % (
        len(core), len(other), seen == {s["unit"] for s in other}, shown["K"], shown["S"], shown["A"], sum(shown.values()), len(rows), len(cited), p))


if __name__ == "__main__":
    main()
