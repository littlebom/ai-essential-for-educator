#!/usr/bin/env python3
"""One Word file per occupation, the same content as out/ksa-md/ (tools/ksa_occupation_md.py):
core skills, then the occupation's own skills, each with its K/S/A statements, the source
items they cite with their locators, and the list of sources.

    python3 tools/ksa_occupation_docx.py RAW_DIR   -> RAW_DIR/<n>-<occupation>-raw.docx

Needs python-docx (not stdlib, so run without -I). The raw files go through fixing-thai-docx
before they are opened in Word; they are also what is imported into the online docs.
Reads out/skills.csv, out/ksa-items.csv, items.csv and sources.csv; changes nothing else.
Source rights as in the markdown files: id, locator and Claude's English gloss only.
"""
import collections
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ksa_occupation_md as M  # noqa: E402  (names, kinds, sources)

from docx import Document  # noqa: E402
from docx.shared import Pt, Cm  # noqa: E402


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

    for o, nm, fn in M.OCC:
        own = [s for s in other if o in s["place"].split("|")]
        doc = Document()
        for sec in doc.sections:
            sec.left_margin = sec.right_margin = Cm(2)
        doc.styles["Normal"].font.size = Pt(14)
        cited = collections.Counter()

        def table(head, body):
            t = doc.add_table(rows=1, cols=len(head))
            t.style = "Table Grid"
            for c, h in zip(t.rows[0].cells, head):
                c.text = h
                for r in c.paragraphs[0].runs:
                    r.bold = True
            for row in body:
                cells = t.add_row().cells
                for c, v in zip(cells, row):
                    c.text = str(v)
            doc.add_paragraph()

        cnt = lambda sk: collections.Counter(r["kind"] for s in sk for r in ksa[s["unit"]])
        cc, co = cnt(core), cnt(own)
        doc.add_heading("ความรู้ ทักษะ และทัศนคติด้าน AI: %s" % nm, 0)
        doc.add_paragraph("AI Essential for Educator · ข้อมูล ณ %s" % M.AS_OF)
        p = doc.add_paragraph()
        p.add_run("ร่าง ").bold = True
        p.add_run("สังเคราะห์จากกรอบสมรรถนะและงานวิจัยที่ตีพิมพ์แล้ว ยังไม่ผ่านการทบทวนของผู้เชี่ยวชาญ "
                  "การจัดทักษะให้อาชีพมาจากกลุ่มเป้าหมายที่แหล่งระบุ ไม่ได้มาจากการถามคนในอาชีพ")
        table(["", "ทักษะ", "ความรู้", "ทักษะ", "ทัศนคติ", "รวมรายการ"], [
            ["ส่วนที่ 1 ทักษะแกนร่วม", len(core), cc["K"], cc["S"], cc["A"], sum(cc.values())],
            ["ส่วนที่ 2 ทักษะเฉพาะอาชีพ", len(own), co["K"], co["S"], co["A"], sum(co.values())],
            ["รวม", len(core) + len(own), cc["K"] + co["K"], cc["S"] + co["S"], cc["A"] + co["A"], sum(cc.values()) + sum(co.values())]])
        doc.add_heading("วิธีอ่าน", 2)
        for t in ["ทุกข้อความมีรหัสของตนเอง (เช่น C001-K01) และรหัสรายการต้นทางที่อ้าง (เช่น UNESCO-T-012 คือรายการที่ 012 ของแหล่ง UNESCO-T) "
                  "รายละเอียดของแหล่งอยู่ในหัวข้อรายการอ้างอิงท้ายเอกสาร",
                  "(อนุมาน) คือข้อที่แหล่งไม่ได้เขียนไว้ตรง ๆ แต่อนุมานจากรายการต้นทางที่อ้าง",
                  "ใต้แต่ละทักษะมีตารางรายการต้นทางพร้อมตำแหน่งในแหล่ง (หน้า ตาราง หัวข้อ) เพื่อเปิดตรวจกับต้นฉบับ "
                  "สาระของรายการเป็นคำอธิบายภาษาอังกฤษที่ Claude เขียน ไม่ใช่ถ้อยคำต้นฉบับ เพราะหลายแหล่งไม่อนุญาตให้คัดลอกหรือแปลข้อความ",
                  "แหล่งอิสระ คือจำนวนแหล่งที่ไม่ได้สืบทอดจากกันซึ่งรองรับทักษะนั้น"]:
            doc.add_paragraph(t, style="List Bullet")

        def skill(n, s):
            u = s["unit"]
            c = collections.Counter(r["kind"] for r in ksa[u])
            doc.add_heading("%d. %s" % (n, s["name_th"]), 2)
            doc.add_paragraph("รหัส %s · ความรู้ %d · ทักษะ %d · ทัศนคติ %d · รายการต้นทาง %s · แหล่ง %s · แหล่งอิสระ %s" % (
                u, c["K"], c["S"], c["A"], s["n_items"], s["n_sources"], s["n_independent_sources"]))
            places = s["place"].split("|")
            if s["place"] != "core" and len(places) > 1:
                doc.add_paragraph("ใช้ร่วมกับ: %s" % ", ".join(M.NAME[x] for x in places if x != o))
            p = doc.add_paragraph()
            p.add_run("นิยาม: ").bold = True
            p.add_run(s["definition_th"])
            used = []
            for k, th, hint in M.KIND:
                doc.add_heading("%s: %s" % (th, hint), 3)
                for i, r in enumerate([r for r in ksa[u] if r["kind"] == k], 1):
                    ids = [x for x in r["source_items"].split("|") if x]
                    for x in ids:
                        if x not in used:
                            used.append(x)
                        cited[items[x]["framework_id"]] += 1
                    p = doc.add_paragraph()
                    p.add_run("%d. %s" % (i, r["text_th"]))
                    if r["inferred"] == "yes":
                        p.add_run(" (อนุมาน)").italic = True
                    q = p.add_run("\n%s · อ้างอิง: %s" % (r["ksa_id"], ", ".join(ids)))
                    q.font.size = Pt(11)
            doc.add_paragraph().add_run("รายการต้นทางที่ข้อความของทักษะนี้อ้าง (%d รายการ)" % len(used)).bold = True
            table(["รายการ", "สาระของรายการ (คำอธิบายภาษาอังกฤษโดย Claude)", "ตำแหน่งในแหล่ง"],
                  [[x, items[x]["gloss_en"], items[x]["locator"]] for x in sorted(used, key=lambda x: (items[x]["framework_id"], x))])

        doc.add_heading("ส่วนที่ 1 ทักษะแกนร่วม", 1)
        doc.add_paragraph("ทักษะที่บุคลากรด้านการศึกษาทุกอาชีพต้องมี %d ทักษะ %d รายการ" % (len(core), sum(cc.values())))
        for i, s in enumerate(core, 1):
            skill(i, s)
        doc.add_heading("ส่วนที่ 2 ทักษะเฉพาะของ%s" % nm, 1)
        doc.add_paragraph("ทักษะที่อาชีพนี้ต้องมีเพิ่มจากแกนร่วม %d ทักษะ %d รายการ" % (len(own), sum(co.values())))
        for i, s in enumerate(own, 1):
            skill(i, s)
        doc.add_heading("รายการอ้างอิง", 1)
        doc.add_paragraph("แหล่ง %d แหล่งที่ข้อความในเอกสารนี้อ้าง เรียงตามรหัส ตัวเลขในคอลัมน์ท้ายคือจำนวนครั้งที่ข้อความในเอกสารนี้อ้างรายการของแหล่งนั้น" % len(cited))
        body = []
        for fw in sorted(cited):
            s = sources[fw]
            ver = (" %s." % s["version"]) if s["version"] else ""
            body.append([fw, "%s (%s). %s.%s %s" % (s["publisher"], s["year"], s["title"], ver, s["landing_url"]),
                         M.FAMILY.get(s["family"], s["family"]), cited[fw]])
        table(["รหัส", "แหล่ง", "ประเภท", "อ้าง"], body)
        doc.add_paragraph("สร้างจาก out/skills.csv, out/ksa-items.csv, items.csv และ sources.csv ด้วย tools/ksa_occupation_docx.py")
        p = os.path.join(raw, fn.replace(".md", "-raw.docx"))
        doc.save(p)
        print("occupation %s | skills %d + %d | statements %d | sources %d | %s" % (o, len(core), len(own), sum(cc.values()) + sum(co.values()), len(cited), p))


if __name__ == "__main__":
    main()
