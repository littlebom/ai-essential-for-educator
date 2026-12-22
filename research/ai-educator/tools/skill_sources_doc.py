#!/usr/bin/env python3
"""Where each skill comes from: a document listing, per skill, its sources and source items.

    python3 tools/skill_sources_doc.py RAW_DIR

Writes out/skill-sources.html always, and RAW_DIR/skill-sources-raw.docx when python-docx
is present (that file must go through fixing-thai-docx before it is opened in Word).
Reads out/skills.csv, items.csv and sources.csv; changes nothing else.

What is shown for a source item is its id, its locator in the source, and the gloss
Claude wrote at extraction. The source's own wording is not shown, so the same rule
holds for sources whose text may not be reproduced.
"""
import collections
import csv
import hashlib
import html
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
ONE_SOURCE = {"INSAARD26", "UNESCO-T", "UNESCO-S"}   # counted as one independent source (03-clustering.md, ruling 3)
OCC = {"core": "แกนร่วม (ทุกอาชีพ)", "1": "นักวิชาการศึกษา", "2": "นักการศึกษา (รวมครูผู้สอน)", "4": "ผู้บริหารด้านการศึกษา",
       "5": "อาจารย์มหาวิทยาลัยสายการศึกษา", "6": "บัณฑิตครุศาสตร์/ศึกษาศาสตร์"}
FAMILY = {"research": "งานวิจัย", "international": "องค์การระหว่างประเทศ", "professional": "องค์กรวิชาชีพหรือสถาบัน", "national-thai": "หน่วยงานไทย"}
AS_OF = "2026-12-16"
TITLE = "ที่มาของทักษะ: แต่ละทักษะมาจากแหล่งใด"
INTRO = [
    "เอกสารนี้แสดงว่าทักษะแต่ละทักษะในกรอบ AI Essential for Educator มาจากแหล่งใด และจากรายการใดของแหล่งนั้น",
    "วิธีได้ทักษะ: สกัดรายการสมรรถนะจากแหล่งที่ตีพิมพ์แล้ว นำรายการที่มีความหมายใกล้กันจากต่างแหล่งมารวมเป็นกลุ่ม "
    "แล้วเจ้าของงานตัดสินว่ากลุ่มใดเป็นทักษะ ชื่อและนิยามของทักษะเป็นร่างที่ Claude เสนอและเจ้าของงานรับ ไม่ได้คัดมาจากแหล่งใดแหล่งหนึ่ง",
    "คำอธิบายของรายการต้นทางเป็นภาษาอังกฤษที่ Claude เขียนตอนสกัด ไม่ใช่ข้อความของแหล่ง ข้อความของแหล่งดูได้จากเอกสารต้นฉบับตามตำแหน่งที่ระบุ",
    "แหล่งอิสระ: UNESCO-T, UNESCO-S และ INSAARD26 นับเป็นแหล่งเดียว เพราะสืบทอดเนื้อหาจากกัน",
    "สถานะ: ร่าง ยังไม่ผ่านการทบทวนของผู้เชี่ยวชาญ",
]


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def place_th(p):
    return ", ".join(OCC[x] for x in p.split("|"))


def load():
    skills = read(os.path.join(OUT, "skills.csv"))
    items = {r["item_id"]: r for r in read(os.path.join(ROOT, "items.csv"))}
    sources = {r["id"]: r for r in read(os.path.join(ROOT, "sources.csv"))}
    data = []
    for s in skills:
        by = collections.OrderedDict()
        for i in s["items"].split("|"):
            by.setdefault(items[i]["framework_id"], []).append(items[i])
        groups = sorted(by.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        indep = {("UNESCO-group" if f in ONE_SOURCE else f) for f in by}
        if len(indep) != int(s["n_independent_sources"]) or len(by) != int(s["n_sources"]) or sum(len(v) for v in by.values()) != int(s["n_items"]):
            sys.exit("counts for %s differ from out/skills.csv" % s["unit"])
        data.append((s, groups))
    used = collections.OrderedDict()
    for s, groups in data:
        for f, its in groups:
            u = used.setdefault(f, {"skills": 0, "items": 0})
            u["skills"] += 1
            u["items"] += len(its)
    order = sorted(used, key=lambda f: (-used[f]["skills"], f))
    return data, sources, used, order


def cite(src):
    return "%s (%s). %s" % (src["publisher"], src["year"], src["title"])


def e(s):
    return html.escape(s, quote=True)


CSS = """
body{margin:0;color:#1d2433;font-family:"Sarabun","TH Sarabun New","Thonburi","Noto Sans Thai",system-ui,sans-serif;font-size:15px;line-height:1.55}
.wrap{max-width:1100px;margin:0 auto;padding:20px}
h1{font-size:23px;margin:0 0 4px}h2{font-size:20px;margin:32px 0 6px;padding-top:10px;border-top:2px solid #34495e}
h3{font-size:16.5px;margin:22px 0 2px}
.sub{color:#5d6778;margin:0 0 8px}.note{background:#fff8e6;border:1px solid #ecd9a0;border-radius:8px;padding:6px 14px;margin:10px 0}
.note li{margin:2px 0}
table{border-collapse:collapse;width:100%;margin:6px 0 10px}
th,td{border:1px solid #cfd5de;padding:6px 8px;vertical-align:top;text-align:left}
thead th{background:#eef1f5}
.id{font-weight:700;white-space:nowrap}.small{color:#5d6778;font-size:13px}
td ul{margin:0;padding-left:18px}td li{margin:0 0 4px}
.en{font-family:system-ui,sans-serif;font-size:14px}
a{color:#2f6fb7;word-break:break-all}
h3{break-after:avoid}tr{break-inside:avoid}
"""


def write_html(data, sources, used, order):
    n_items = sum(v["items"] for v in used.values())
    H = ['<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><style>%s</style></head><body><div class="wrap">' % (e(TITLE), CSS),
         "<h1>%s</h1>" % e(TITLE),
         '<p class="sub">AI Essential for Educator · %d ทักษะ · %d รายการต้นทาง · %d แหล่ง · ข้อมูล ณ %s</p>' % (len(data), n_items, len(used), AS_OF),
         '<div class="note"><ul>' + "".join("<li>%s</li>" % e(x) for x in INTRO) + "</ul></div>",
         "<h2>ส่วนที่ 1 สรุป: ทักษะและแหล่งที่รองรับ</h2>",
         "<table><thead><tr><th>ทักษะ</th><th>จัดให้</th><th>รายการต้นทาง</th><th>แหล่ง</th><th>แหล่งอิสระ</th><th>รหัสแหล่ง</th></tr></thead><tbody>"]
    for s, groups in data:
        H.append('<tr><td><a href="#%s">%s</a> <span class="small">%s</span></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td class="small">%s</td></tr>' % (
            e(s["unit"]), e(s["name_th"]), e(s["unit"]), e(place_th(s["place"])), s["n_items"], s["n_sources"], s["n_independent_sources"],
            e(", ".join(f for f, _ in groups))))
    H.append("</tbody></table><h2>ส่วนที่ 2 แหล่งที่ใช้ (%d แหล่ง)</h2>" % len(used))
    H.append("<table><thead><tr><th>รหัส</th><th>แหล่ง</th><th>ประเภท</th><th>กลุ่มเป้าหมายของแหล่ง</th><th>ทักษะที่รองรับ</th><th>รายการในกรอบ</th></tr></thead><tbody>")
    for f in order:
        src = sources[f]
        H.append('<tr><td class="id">%s</td><td>%s<br><a href="%s">%s</a></td><td>%s</td><td>%s</td><td>%d</td><td>%d</td></tr>' % (
            e(f), e(cite(src)), e(src["landing_url"]), e(src["landing_url"]), e(FAMILY.get(src["family"], src["family"])), e(src["audience"]),
            used[f]["skills"], used[f]["items"]))
    H.append("</tbody></table><h2>ส่วนที่ 3 ที่มาของแต่ละทักษะ</h2>")
    for n, (s, groups) in enumerate(data, 1):
        H.append('<h3 id="%s">%d. %s <span class="small">%s</span></h3>' % (e(s["unit"]), n, e(s["name_th"]), e(s["unit"])))
        H.append('<p class="sub">จัดให้: %s · รายการต้นทาง %s · แหล่ง %s · แหล่งอิสระ %s</p><p>%s</p>' % (
            e(place_th(s["place"])), s["n_items"], s["n_sources"], s["n_independent_sources"], e(s["definition_th"])))
        H.append("<table><thead><tr><th style=\"width:30%\">แหล่ง</th><th>รายการต้นทางที่รวมเป็นทักษะนี้</th></tr></thead><tbody>")
        for f, its in groups:
            src = sources[f]
            H.append('<tr><td><span class="id">%s</span><br>%s (%s)<br><span class="small">%s · %d รายการ</span></td><td><ul>' % (
                e(f), e(src["title"]), e(src["year"]), e(src["publisher"]), len(its)))
            for it in its:
                H.append('<li><span class="id">%s</span> <span class="en">%s</span><br><span class="small">%s</span></li>' % (e(it["item_id"]), e(it["gloss_en"]), e(it["locator"])))
            H.append("</ul></td></tr>")
        H.append("</tbody></table>")
    H.append("</div></body></html>")
    p = os.path.join(OUT, "skill-sources.html")
    with open(p, "w", encoding="utf-8") as f:
        f.write("".join(H))
    return p


def write_docx(data, sources, used, order, raw_dir):
    from docx import Document
    from docx.enum.section import WD_ORIENT
    from docx.oxml import OxmlElement
    from docx.shared import Cm, Pt

    doc = Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = Cm(29.7), Cm(21)
    sec.left_margin = sec.right_margin = Cm(2)
    sec.top_margin = sec.bottom_margin = Cm(2)
    st = doc.styles["Normal"]
    st.font.name = "TH Sarabun New"
    st.font.size = Pt(15)

    def para(text, size=15, bold=False, italic=False, after=4, keep=False):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(after)
        p.paragraph_format.keep_with_next = keep
        r = p.add_run(text)
        r.font.size = Pt(size)
        r.bold = bold
        r.italic = italic
        return p

    def cell(c, parts):
        """parts: list of (text, bold, size); one paragraph each"""
        first = True
        for text, bold, size in parts:
            p = c.paragraphs[0] if first else c.add_paragraph()
            first = False
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.bold = bold
            r.font.size = Pt(size)

    def table(head, widths):
        t = doc.add_table(rows=1, cols=len(head))
        t.style = "Table Grid"
        t.autofit = False
        for i, h in enumerate(head):
            cell(t.rows[0].cells[i], [(h, True, 14)])
        t.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
        return t

    def widths(t, ws):
        for i, w in enumerate(ws):
            t.columns[i].width = Cm(w)
        for r in t.rows:
            for i, w in enumerate(ws):
                r.cells[i].width = Cm(w)

    n_items = sum(v["items"] for v in used.values())
    para(TITLE, size=22, bold=True)
    para("AI Essential for Educator · %d ทักษะ · %d รายการต้นทาง · %d แหล่ง · ข้อมูล ณ %s" % (len(data), n_items, len(used), AS_OF), after=8)
    for x in INTRO:
        para("• " + x, after=2)
    para("ส่วนที่ 1 สรุป: ทักษะและแหล่งที่รองรับ", size=18, bold=True, keep=True).paragraph_format.space_before = Pt(12)
    w1 = [8.2, 5.0, 1.9, 1.5, 1.9, 7.2]
    t = table(["ทักษะ", "จัดให้", "รายการต้นทาง", "แหล่ง", "แหล่งอิสระ", "รหัสแหล่ง"], w1)
    for s, groups in data:
        c = t.add_row().cells
        cell(c[0], [("%s (%s)" % (s["name_th"], s["unit"]), False, 14)])
        cell(c[1], [(place_th(s["place"]), False, 14)])
        for i, k in ((2, "n_items"), (3, "n_sources"), (4, "n_independent_sources")):
            cell(c[i], [(s[k], False, 14)])
        cell(c[5], [(", ".join(f for f, _ in groups), False, 12)])
    widths(t, w1)
    doc.add_page_break()
    para("ส่วนที่ 2 แหล่งที่ใช้ (%d แหล่ง)" % len(used), size=18, bold=True, keep=True)
    w2 = [3.0, 11.0, 3.2, 5.0, 1.7, 1.8]
    t = table(["รหัส", "แหล่ง", "ประเภท", "กลุ่มเป้าหมายของแหล่ง", "ทักษะที่รองรับ", "รายการในกรอบ"], w2)
    for f in order:
        src = sources[f]
        c = t.add_row().cells
        cell(c[0], [(f, True, 13)])
        cell(c[1], [(cite(src), False, 13), (src["landing_url"], False, 11)])
        cell(c[2], [(FAMILY.get(src["family"], src["family"]), False, 13)])
        cell(c[3], [(src["audience"], False, 13)])
        cell(c[4], [(str(used[f]["skills"]), False, 13)])
        cell(c[5], [(str(used[f]["items"]), False, 13)])
    widths(t, w2)
    doc.add_page_break()
    para("ส่วนที่ 3 ที่มาของแต่ละทักษะ", size=18, bold=True, keep=True)
    w3 = [7.2, 18.5]
    for n, (s, groups) in enumerate(data, 1):
        para("%d. %s (%s)" % (n, s["name_th"], s["unit"]), size=16, bold=True, after=0, keep=True).paragraph_format.space_before = Pt(10)
        para("จัดให้: %s · รายการต้นทาง %s · แหล่ง %s · แหล่งอิสระ %s" % (place_th(s["place"]), s["n_items"], s["n_sources"], s["n_independent_sources"]),
             size=13, italic=True, after=0, keep=True)
        para(s["definition_th"], size=14, after=3, keep=True)
        t = table(["แหล่ง", "รายการต้นทางที่รวมเป็นทักษะนี้"], w3)
        for f, its in groups:
            src = sources[f]
            c = t.add_row().cells
            cell(c[0], [(f, True, 13), ("%s (%s)" % (src["title"], src["year"]), False, 12), ("%d รายการ" % len(its), False, 12)])
            parts = []
            for it in its:
                parts.append(("%s  %s" % (it["item_id"], it["gloss_en"]), False, 12))
                parts.append(("     " + it["locator"], False, 10))
            cell(c[1], parts)
        widths(t, w3)
    p = os.path.join(raw_dir, "skill-sources-raw.docx")
    doc.save(p)
    return p


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    data, sources, used, order = load()
    p = write_html(data, sources, used, order)
    print("skills %d | source items %d | sources %d | independent sources %d" % (
        len(data), sum(v["items"] for v in used.values()), len(used), len({("UNESCO-group" if f in ONE_SOURCE else f) for f in used})))
    print("skills with one independent source: %s" % [s["unit"] for s, _ in data if s["n_independent_sources"] == "1"])
    print("wrote out/skill-sources.html | bytes %d | sha256 %s" % (os.path.getsize(p), hashlib.sha256(open(p, "rb").read()).hexdigest()))
    try:
        import docx  # noqa: F401
    except ImportError:
        print("python-docx not present: no Word file written")
        return
    os.makedirs(sys.argv[1], exist_ok=True)
    print("wrote %s" % write_docx(data, sources, used, order, sys.argv[1]))


if __name__ == "__main__":
    main()
