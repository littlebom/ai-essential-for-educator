#!/usr/bin/env python3
"""Step 9: draft rating forms for the expert review, one Word file per group.

    python3 tools/expert_forms.py OUT_DIR

Needs python-docx. Reads out/skills.csv and out/ksa-items.csv; writes
OUT_DIR/expert-form-<group>-raw.docx for the six groups the owner chose (core, and
one per occupation with only that occupation's own skills) and out/expert-form-items.csv,
the list of every row an expert rates. The raw files must then go through
fixing-thai-docx (thai_docx.py fix) before anyone opens them in Word.

What the form holds follows the owner's Step 9 decisions of 2026-12-16: ratings
+1 / 0 / -1 on each statement, on each skill's name and definition, and on its
placement; one open question before the draft; a missing/duplicate question after
each skill. Wording of every instruction is Claude's draft for the owner to approve.
Experts see no source citations and no flags (inferred, rewritten, mirror_of).
"""
import csv
import hashlib
import os
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
FONT = "TH Sarabun New"
DRAFT = "ร่าง 2026-12-16 เพื่อให้เจ้าของงานตรวจ ยังไม่ส่งผู้เชี่ยวชาญ"
PROJECT = "กรอบความรู้ ทักษะ และทัศนคติด้าน AI สำหรับผู้ทำงานด้านการศึกษา (AI Essential for Educator)"
KIND = {"K": "ความรู้", "S": "ทักษะ", "A": "ทัศนคติ"}
GROUPS = [
    ("core", "ทักษะแกนร่วม", "ผู้ทำงานด้านการศึกษาทุกอาชีพ"),
    ("1", "นักวิชาการศึกษา", "นักวิชาการศึกษา"),
    ("2", "นักการศึกษา (รวมครูผู้สอน)", "นักการศึกษา (รวมครูผู้สอน)"),
    ("4", "ผู้บริหารด้านการศึกษา", "ผู้บริหารด้านการศึกษา"),
    ("5", "อาจารย์มหาวิทยาลัยสายการศึกษา", "อาจารย์มหาวิทยาลัยสายการศึกษา"),
    ("6", "บัณฑิตครุศาสตร์/ศึกษาศาสตร์", "บัณฑิตครุศาสตร์/ศึกษาศาสตร์"),
]
W_RATE = [Cm(2.1), Cm(1.4), Cm(7.5), Cm(0.9), Cm(0.9), Cm(0.9), Cm(3.3)]
W_SKILL = [Cm(2.1), Cm(8.9), Cm(0.9), Cm(0.9), Cm(0.9), Cm(3.3)]


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def para(doc, text="", size=16, bold=False, italic=False, align=None, after=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(0)
    if align:
        p.alignment = align
    if text:
        r = p.add_run(text)
        r.font.size = Pt(size)
        r.bold = bold
        r.italic = italic
    return p


def cell(c, text, size=14, bold=False, center=False):
    p = c.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.bold = bold


def table(doc, widths, head):
    t = doc.add_table(rows=1, cols=len(widths))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, h in enumerate(head):
        cell(t.rows[0].cells[i], h, bold=True, center=True)
    trpr = t.rows[0]._tr.get_or_add_trPr()
    trpr.append(OxmlElement("w:tblHeader"))
    return t


def row(t, widths, values, center=()):
    cells = t.add_row().cells
    for i, v in enumerate(values):
        cell(cells[i], v, center=i in center)
    return cells


def set_widths(t, widths):
    # Word reads the cell widths, LibreOffice the grid: set both
    for i, w in enumerate(widths):
        t.columns[i].width = w
    for r in t.rows:
        for i, w in enumerate(widths):
            r.cells[i].width = w


def lines(doc, n):
    for _ in range(n):
        para(doc, "." * 118, size=14, after=0)


def build(group, label, who, skills, ksa, core_names, manifest):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2)
    sec.top_margin = sec.bottom_margin = Cm(2)
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(16)
    n_state = sum(len(ksa[s["unit"]]) for s in skills)
    core = group == "core"

    para(doc, "[" + DRAFT + "]", size=14, italic=True, align=WD_ALIGN_PARAGRAPH.RIGHT)
    para(doc, "แบบประเมินความเหมาะสมโดยผู้เชี่ยวชาญ", size=20, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    para(doc, PROJECT, size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    para(doc, "ชุด: " + label, size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)

    para(doc, "ส่วนที่ 1 คำชี้แจง", size=18, bold=True)
    para(doc, "กรอบนี้สังเคราะห์จากกรอบสมรรถนะและงานวิจัยที่ตีพิมพ์แล้ว ประกอบด้วยทักษะแกนร่วมที่ผู้ทำงานด้านการศึกษาทุกอาชีพควรมี "
              "และทักษะเฉพาะของแต่ละอาชีพ แต่ละทักษะมีรายการความรู้ ทักษะ และทัศนคติ ผู้วิจัยขอความเห็นของท่านว่ารายการเหล่านี้เหมาะสมหรือไม่")
    if core:
        para(doc, "แบบชุดนี้มีทักษะแกนร่วม %d ทักษะ รวม %d รายการ ทักษะเฉพาะอาชีพประเมินโดยผู้เชี่ยวชาญอีกกลุ่มหนึ่งและไม่อยู่ในแบบนี้" % (len(skills), n_state))
    else:
        para(doc, "แบบชุดนี้มีทักษะเฉพาะของ%s %d ทักษะ รวม %d รายการ ทักษะแกนร่วม %d ทักษะประเมินโดยผู้เชี่ยวชาญอีกกลุ่มหนึ่ง "
                  "ชื่อทักษะแกนร่วมอยู่ในภาคผนวกท้ายแบบเพื่อประกอบการพิจารณา ไม่ต้องให้คะแนน" % (who, len(skills), n_state, len(core_names)))
    para(doc, "แบบมี 5 ส่วน: (1) คำชี้แจง (2) ข้อมูลผู้เชี่ยวชาญ (3) คำถามก่อนอ่านร่าง (4) การประเมินรายทักษะ (5) ความเห็นโดยรวม "
              "โปรดตอบส่วนที่ 3 ก่อนเปิดอ่านส่วนที่ 4")
    para(doc, "[ข้อมูลผู้วิจัย ช่องทางติดต่อ กำหนดส่งคืน และข้อความขอความยินยอม: เจ้าของงานเติมก่อนส่ง]", size=14, italic=True, after=10)

    para(doc, "ส่วนที่ 2 ข้อมูลผู้เชี่ยวชาญ", size=18, bold=True)
    t = doc.add_table(rows=0, cols=2)
    t.style = "Table Grid"
    t.autofit = False
    for k in ("ชื่อ-สกุล", "ตำแหน่ง", "หน่วยงาน", "ประสบการณ์ด้านการศึกษา (ปี)", "ความเชี่ยวชาญที่เกี่ยวข้องกับแบบชุดนี้"):
        c = t.add_row().cells
        cell(c[0], k, size=16)
    set_widths(t, [Cm(6), Cm(11)])
    para(doc, "", after=6)

    para(doc, "ส่วนที่ 3 คำถามก่อนอ่านร่าง", size=18, bold=True)
    para(doc, "โปรดตอบจากความเห็นของท่านเองก่อนเปิดอ่านส่วนที่ 4 ไม่มีคำตอบถูกหรือผิด ตอบสั้น ๆ เป็นข้อได้", italic=True)
    if core:
        q = "ในความเห็นของท่าน ผู้ทำงานด้านการศึกษาทุกอาชีพ ควรมีความรู้ ทักษะ และทัศนคติเกี่ยวกับ AI อะไรบ้าง"
    else:
        q = "ในความเห็นของท่าน %s ควรมีความรู้ ทักษะ และทัศนคติเกี่ยวกับ AI อะไรบ้าง นอกเหนือจากสิ่งที่ผู้ทำงานด้านการศึกษาทุกอาชีพควรมี" % who
    para(doc, q, bold=True)
    manifest.append({"group": group, "seq": 0, "row_type": "open_question", "code": "OPEN-" + group, "unit": "", "text_th": q})
    for k in ("ความรู้ (สิ่งที่ต้องรู้)", "ทักษะ (สิ่งที่ต้องทำได้)", "ทัศนคติ (สิ่งที่ต้องให้คุณค่าหรือยึดถือ)"):
        para(doc, k, bold=True, after=0)
        lines(doc, 5)
    doc.paragraphs[-1].add_run().add_break(WD_BREAK.PAGE)

    para(doc, "ส่วนที่ 4 การประเมินรายทักษะ", size=18, bold=True)
    para(doc, "ในแต่ละทักษะ โปรดทำเครื่องหมาย ✓ ในช่องคะแนนหนึ่งช่องต่อแถว และเขียนข้อเสนอแนะเมื่อให้ 0 หรือ -1", after=2)
    t = doc.add_table(rows=0, cols=2)
    t.style = "Table Grid"
    t.autofit = False
    for a, b in (("+1", "แน่ใจว่าเหมาะสม"), ("0", "ไม่แน่ใจ"), ("-1", "แน่ใจว่าไม่เหมาะสม")):
        c = t.add_row().cells
        cell(c[0], a, bold=True, center=True)
        cell(c[1], b)
    set_widths(t, [Cm(2), Cm(8)])
    para(doc, "", after=2)
    para(doc, "ตาราง ก ของแต่ละทักษะถามสองเรื่อง: ชื่อและนิยามของทักษะชัดเจนและเหมาะสมหรือไม่ และทักษะนี้%sหรือไม่" % (
        "ควรเป็นทักษะแกนร่วมของผู้ทำงานด้านการศึกษาทุกอาชีพ" if core else "จำเป็นสำหรับ" + who), after=2)
    para(doc, "ตาราง ข ถามทีละรายการ: รายการนี้เป็นความรู้ ทักษะ หรือทัศนคติที่%sจำเป็นต้องมีเพื่อให้มีทักษะนี้ และเขียนไว้ชัดเจนหรือไม่" % (
        "ผู้ทำงานด้านการศึกษา" if core else who), after=8)

    seq = 0
    for n, s in enumerate(skills, 1):
        u = s["unit"]
        para(doc, "ทักษะที่ %d จาก %d: %s (%s)" % (n, len(skills), s["name_th"], u), bold=True, after=2)
        para(doc, "นิยาม: " + s["definition_th"], after=4)
        if not core and "|" in s["place"]:
            para(doc, "หมายเหตุ: ร่างจัดทักษะนี้ให้มากกว่าหนึ่งอาชีพ โปรดประเมินเฉพาะในมุมของ" + who, size=14, italic=True, after=4)
        para(doc, "ตาราง ก ระดับทักษะ", size=14, bold=True, after=2)
        t = table(doc, W_SKILL, ["รหัส", "ข้อประเมิน", "+1", "0", "-1", "ข้อเสนอแนะ"])
        qa = "ชื่อและนิยามของทักษะนี้ชัดเจนและเหมาะสม"
        qb = "ทักษะนี้ควรเป็นทักษะแกนร่วมของผู้ทำงานด้านการศึกษาทุกอาชีพ" if core else "ทักษะนี้จำเป็นสำหรับ" + who
        for code, typ, q in ((u + "-N", "skill_name_definition", qa), (u + "-P", "skill_placement", qb)):
            row(t, W_SKILL, [code, q, "", "", "", ""], center=(0,))
            seq += 1
            manifest.append({"group": group, "seq": seq, "row_type": typ, "code": code, "unit": u, "text_th": q})
        set_widths(t, W_SKILL)
        para(doc, "", after=2)
        para(doc, "ตาราง ข รายการความรู้ ทักษะ และทัศนคติ", size=14, bold=True, after=2)
        t = table(doc, W_RATE, ["รหัส", "ประเภท", "รายการ", "+1", "0", "-1", "ข้อเสนอแนะ"])
        for r in ksa[u]:
            row(t, W_RATE, [r["ksa_id"], KIND[r["kind"]], r["text_th"], "", "", "", ""], center=(0, 1))
            seq += 1
            manifest.append({"group": group, "seq": seq, "row_type": "statement", "code": r["ksa_id"], "unit": u, "text_th": r["text_th"]})
        set_widths(t, W_RATE)
        para(doc, "", after=2)
        para(doc, "ทักษะนี้ยังขาดความรู้ ทักษะ หรือทัศนคติใด และมีรายการใดซ้ำกัน (ระบุรหัส)", size=14, bold=True, after=0)
        manifest.append({"group": group, "seq": seq, "row_type": "missing_duplicate_question", "code": u + "-C", "unit": u, "text_th": ""})
        lines(doc, 3)
        para(doc, "", after=8)

    doc.paragraphs[-1].add_run().add_break(WD_BREAK.PAGE)
    para(doc, "ส่วนที่ 5 ความเห็นโดยรวม", size=18, bold=True)
    for q in ("ทักษะในแบบชุดนี้ครอบคลุมสิ่งที่%sควรมีเกี่ยวกับ AI เพียงใด และยังขาดทักษะใด" % ("ผู้ทำงานด้านการศึกษาทุกอาชีพ" if core else who),
              "มีทักษะใดที่ซ้ำกัน ควรรวมกัน หรือควรแยกออก (ระบุรหัส)",
              "ข้อเสนอแนะอื่น"):
        para(doc, q, bold=True, after=0)
        lines(doc, 5)
    if not core:
        doc.paragraphs[-1].add_run().add_break(WD_BREAK.PAGE)
        para(doc, "ภาคผนวก ชื่อทักษะแกนร่วม %d ทักษะ (เพื่อประกอบการพิจารณา ไม่ต้องให้คะแนน)" % len(core_names), size=18, bold=True)
        for i, nm in enumerate(core_names, 1):
            para(doc, "%d. %s" % (i, nm), after=0)
    return doc, n_state


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    skills = read(os.path.join(OUT, "skills.csv"))
    ksa = {}
    for r in read(os.path.join(OUT, "ksa-items.csv")):
        ksa.setdefault(r["unit"], []).append(r)
    order = {"K": 0, "S": 1, "A": 2}
    for u in ksa:
        ksa[u].sort(key=lambda r: (order[r["kind"]], r["ksa_id"]))
    core_names = [s["name_th"] for s in skills if s["place"] == "core"]
    manifest = []
    for group, label, who in GROUPS:
        sk = [s for s in skills if group in s["place"].split("|")]
        doc, n = build(group, label, who, sk, ksa, core_names, manifest)
        p = os.path.join(out_dir, "expert-form-%s-raw.docx" % group)
        doc.save(p)
        rated = sum(1 for m in manifest if m["group"] == group and m["row_type"] in ("statement", "skill_name_definition", "skill_placement"))
        print("group %s | skills %d | statements %d | rows to rate %d | %s" % (group, len(sk), n, rated, os.path.basename(p)))
    mp = os.path.join(OUT, "expert-form-items.csv")
    with open(mp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(manifest[0].keys()))
        w.writeheader()
        w.writerows(manifest)
    print("wrote out/expert-form-items.csv | rows %d | sha256 %s" % (len(manifest), hashlib.sha256(open(mp, "rb").read()).hexdigest()))


if __name__ == "__main__":
    main()
