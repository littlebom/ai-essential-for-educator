#!/usr/bin/env python3
"""Tables by occupation: each own skill with its knowledge, skill and attitude statements.

    python3 -I tools/ksa_occupation_tables.py            -> out/ksa-tables-by-occupation.html
    python3 -I tools/ksa_occupation_tables.py --sources  -> out/ksa-tables-by-occupation-sources.html

First one table for the shared core, which belongs to every occupation, then one table
per occupation (columns: skill, knowledge, skill statements, attitude); the owner asked
for the core table first on 2026-12-16. With --sources each
statement carries the source items it cites (source id and item numbers, from the
source_items column of out/ksa-items.csv), each skill lists the sources its items come
from, and the page ends with the list of sources. Reads out/skills.csv, out/ksa-items.csv,
items.csv and sources.csv; changes nothing else. A view of the draft, not reviewed by experts.

The page is one self-contained file: no fonts, scripts or styles are loaded from outside.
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
OCC = [("1", "นักวิชาการศึกษา"), ("2", "นักการศึกษา (รวมครูผู้สอน)"), ("4", "ผู้บริหารด้านการศึกษา"),
       ("5", "อาจารย์มหาวิทยาลัยสายการศึกษา"), ("6", "บัณฑิตครุศาสตร์/ศึกษาศาสตร์")]
NAME = dict(OCC)
FAMILY = {"research": "งานวิจัย", "international": "องค์การระหว่างประเทศ", "professional": "องค์กรวิชาชีพหรือสถาบัน", "national-thai": "หน่วยงานไทย"}
KIND = [("K", "ความรู้", "สิ่งที่ต้องรู้"), ("S", "ทักษะ", "สิ่งที่ต้องทำได้"), ("A", "ทัศนคติ", "สิ่งที่ต้องให้คุณค่า")]
AS_OF = "2026-12-16"

CSS = """
:root{
  /* layout: one reference sheet per occupation; a table row is a skill, its three cells are K, S, A; rows stack into blocks on narrow screens */
  --paper:#f4f5f2; --surface:#ffffff; --ink:#1c2733; --muted:#5b6673; --line:#d9ddd6; --accent:#17494d;
  --k:#235a9c; --k-bg:#e9f0f9; --s:#1d7353; --s-bg:#e6f3ec; --a:#9a5b0c; --a-bg:#fbf0dd;
  --warn-bg:#fdf6e3; --warn-line:#e3cf94;
  --body:"Sarabun","TH Sarabun New","Thonburi","Noto Sans Thai",system-ui,sans-serif;
  --latin:"Sarabun",system-ui,-apple-system,"Segoe UI",sans-serif;
  --navh:50px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:calc(var(--navh) + 14px)}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--body);font-size:15.5px;line-height:1.6;color-scheme:light}
a{color:var(--k)}
a:focus-visible,button:focus-visible{outline:2px solid var(--accent);outline-offset:2px;border-radius:4px}
.wrap{max-width:1320px;margin:0 auto;padding:0 22px 70px}

/* masthead */
.mast{background:var(--accent);color:#fff}
.mast .wrap{padding:26px 22px 22px}
.eyebrow{font-size:13px;letter-spacing:.06em;opacity:.8;margin:0 0 4px;font-family:var(--latin)}
h1{font-size:27px;line-height:1.3;margin:0;font-weight:700;text-wrap:balance}
.facts{display:flex;flex-wrap:wrap;gap:6px 26px;margin:14px 0 0;padding:0;list-style:none;font-variant-numeric:tabular-nums}
.facts b{font-size:21px;font-weight:700;margin-right:5px}
.facts span{opacity:.85;font-size:14.5px}

/* sticky navigation */
.nav{position:sticky;top:0;z-index:5;background:var(--surface);border-bottom:1px solid var(--line);box-shadow:0 1px 6px rgba(28,39,51,.06)}
.nav .wrap{display:flex;align-items:center;gap:6px;height:var(--navh);padding:0 22px;overflow-x:auto;white-space:nowrap}
.nav a{color:var(--ink);text-decoration:none;font-size:14.5px;padding:5px 12px;border-radius:999px;border:1px solid transparent}
.nav a:hover{background:var(--paper)}
.nav a.on{background:var(--accent);color:#fff}
.nav .gap{flex:1 0 12px}
.nav button{font:inherit;font-size:14px;color:var(--accent);background:var(--surface);border:1px solid var(--accent);border-radius:999px;padding:4px 13px;cursor:pointer}
.nav button:hover{background:var(--accent);color:#fff}

/* notice and legend */
.lead{display:grid;grid-template-columns:1.25fr 1fr;gap:16px;margin:20px 0 6px}
.box{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:13px 16px}
.box.warn{background:var(--warn-bg);border-color:var(--warn-line)}
.box h2{all:unset;display:block;font-weight:700;font-size:15px;margin:0 0 4px}
.box p{margin:0 0 6px}.box p:last-child{margin:0}
.legend{display:grid;gap:7px;margin:0;padding:0;list-style:none;font-size:14.5px}
.legend li{display:flex;gap:9px;align-items:baseline;flex-wrap:wrap}

/* section head */
section{margin-top:34px}
.shead{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 16px;border-bottom:3px solid var(--accent);padding-bottom:7px;margin-bottom:12px}
.shead h2{font-size:22px;margin:0;line-height:1.3}
.shead .kicker{font-size:13.5px;color:var(--muted);width:100%;margin:0}
.counts{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 0 auto;padding:0;list-style:none;font-size:13.5px;font-variant-numeric:tabular-nums}
.counts li{background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:1px 11px}
.counts li b{margin-left:4px}
.counts .K{background:var(--k-bg);border-color:transparent;color:var(--k)}
.counts .S{background:var(--s-bg);border-color:transparent;color:var(--s)}
.counts .A{background:var(--a-bg);border-color:transparent;color:var(--a)}

/* the tables */
.tw{background:var(--surface);border:1px solid var(--line);border-radius:10px}
table.ksa{border-collapse:separate;border-spacing:0;width:100%;table-layout:fixed}
table.ksa th,table.ksa td{padding:11px 13px;vertical-align:top;text-align:left;border-bottom:1px solid var(--line)}
table.ksa td+td,table.ksa th+th{border-left:1px solid var(--line)}
table.ksa tbody tr:last-child td{border-bottom:0}
table.ksa thead th{position:sticky;top:var(--navh);z-index:2;font-size:15px;font-weight:700;background:#eceee9}
table.ksa thead th:first-child{border-top-left-radius:10px}table.ksa thead th:last-child{border-top-right-radius:10px}
table.ksa thead th small{display:block;font-weight:400;font-size:12.5px;color:var(--muted)}
th.c1{width:21%}
thead th.K{background:var(--k-bg);color:var(--k);box-shadow:inset 0 3px 0 var(--k)}
thead th.S{background:var(--s-bg);color:var(--s);box-shadow:inset 0 3px 0 var(--s)}
thead th.A{background:var(--a-bg);color:var(--a);box-shadow:inset 0 3px 0 var(--a)}
td.skill{background:#fafbf8}
.num{font-family:var(--latin);font-size:12.5px;color:var(--muted);letter-spacing:.04em;font-variant-numeric:tabular-nums}
.sn{display:block;font-weight:700;font-size:16.5px;line-height:1.4;margin:1px 0 4px;text-wrap:balance}
.def{color:#3d4854;font-size:14px;margin:0 0 8px}
.tag{display:inline-block;font-size:12.5px;color:var(--muted);border:1px solid var(--line);border-radius:5px;padding:0 6px;background:var(--surface);margin:0 4px 4px 0}
.meta{font-size:12.5px;color:var(--muted);margin:8px 0 3px;font-variant-numeric:tabular-nums}
ol.st{list-style:none;counter-reset:n;margin:0;padding:0;display:grid;gap:11px}
ol.st li{counter-increment:n;position:relative;padding-left:27px}
ol.st li::before{content:counter(n);position:absolute;left:0;top:2px;width:19px;height:19px;border-radius:50%;font:600 11.5px/19px var(--latin);text-align:center;background:var(--line);color:var(--ink)}
td.K ol.st li::before{background:var(--k-bg);color:var(--k)}
td.S ol.st li::before{background:var(--s-bg);color:var(--s)}
td.A ol.st li::before{background:var(--a-bg);color:var(--a)}
.inf{display:inline-block;font-size:11.5px;line-height:1.5;color:var(--a);border:1px solid currentColor;border-radius:4px;padding:0 5px;margin-left:5px;vertical-align:1px;white-space:nowrap}
.srcs{display:flex;flex-wrap:wrap;gap:4px;margin-top:5px}
.chip{display:inline-block;font-family:var(--latin);font-size:11.5px;line-height:1.55;color:#44505c;background:#eef0ec;border-radius:4px;padding:0 6px;text-decoration:none;font-variant-numeric:tabular-nums;overflow-wrap:anywhere}
.chip b{font-weight:600;color:var(--accent)}
a.chip:hover{background:var(--accent);color:#fff}a.chip:hover b{color:#fff}
body.hide-src .srcs,body.hide-src .skill .meta{display:none}

/* reference list */
table.refs{border-collapse:collapse;width:100%}
table.refs th,table.refs td{padding:9px 12px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line);font-size:14.5px}
table.refs thead th{background:#eceee9;font-size:14px}
table.refs td.n{text-align:right;font-variant-numeric:tabular-nums}
table.refs a{word-break:break-all;font-size:13px;font-family:var(--latin)}
table.refs tr:target td{background:var(--warn-bg)}
.rid{font-family:var(--latin);font-weight:700;color:var(--accent);white-space:nowrap}
footer{margin-top:30px;color:var(--muted);font-size:13px}
.top{display:inline-block;margin-top:10px;font-size:13.5px}

/* narrow screens: a skill becomes a block, K/S/A stack under it */
@media(max-width:920px){
  .lead{grid-template-columns:1fr}
  .counts{margin-left:0}
  .tw{background:none;border:0;border-radius:0}
  table.ksa,table.ksa tbody,table.ksa tr,table.ksa td{display:block;width:auto}
  table.ksa thead{display:none}
  table.ksa tr{background:var(--surface);border:1px solid var(--line);border-radius:10px;margin-bottom:14px;overflow:hidden}
  table.ksa td+td{border-left:0}
  table.ksa td[data-h]::before{content:attr(data-h);display:block;font-weight:700;font-size:14px;margin:-2px 0 8px}
  td.K::before{color:var(--k)}td.S::before{color:var(--s)}td.A::before{color:var(--a)}
  td.K{box-shadow:inset 3px 0 0 var(--k)}td.S{box-shadow:inset 3px 0 0 var(--s)}td.A{box-shadow:inset 3px 0 0 var(--a)}
  .refw{overflow-x:auto}
}
@media print{
  body{background:#fff;font-size:11pt}
  .nav,.top{display:none}
  .mast{background:none;color:#000;border-bottom:2px solid #000}
  table.ksa thead th{position:static}
  section{break-before:page}
  tr{break-inside:avoid}
  .chip{background:none;padding:0}
}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

JS = """
(function(){
  var b=document.getElementById('tsrc');
  if(b)b.addEventListener('click',function(){var h=document.body.classList.toggle('hide-src');b.textContent=h?'แสดงแหล่งที่มา':'ซ่อนแหล่งที่มา';b.setAttribute('aria-pressed',h)});
  var links=[].slice.call(document.querySelectorAll('.nav a'));
  if(!('IntersectionObserver' in window))return;
  var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting)links.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+en.target.id)})})},{rootMargin:'-20% 0px -70% 0px'});
  document.querySelectorAll('section[id]').forEach(function(s){io.observe(s)});
})();
"""


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def e(s):
    return html.escape(s, quote=True)


class Sources:
    """source ids of the items a statement or a skill cites"""

    def __init__(self):
        self.items = {r["item_id"]: r for r in read(os.path.join(ROOT, "items.csv"))}
        self.sources = {r["id"]: r for r in read(os.path.join(ROOT, "sources.csv"))}
        self.cited = collections.Counter()
        self.missing = 0

    def group(self, item_ids):
        by = collections.OrderedDict()
        for i in item_ids:
            fw = self.items[i]["framework_id"]
            by.setdefault(fw, []).append(i[len(fw) + 1:])
        return by

    def statement(self, r):
        ids = [i for i in r["source_items"].split("|") if i]
        if not ids:
            self.missing += 1
            return '<div class="srcs"><span class="chip">ไม่มีแหล่ง</span></div>'
        by = self.group(ids)
        for fw in by:
            self.cited[fw] += 1
        return '<div class="srcs">%s</div>' % "".join(
            '<a class="chip" href="#src-%s" title="%s"><b>%s</b> %s</a>' % (e(fw), e(self.sources[fw]["title"]), e(fw), e(", ".join(nums)))
            for fw, nums in by.items())

    def skill(self, s):
        by = self.group(s["items"].split("|"))
        return '<p class="meta">รายการต้นทาง %s · แหล่ง %s · แหล่งอิสระ %s</p><div class="srcs">%s</div>' % (
            s["n_items"], s["n_sources"], s["n_independent_sources"],
            "".join('<a class="chip" href="#src-%s" title="%s"><b>%s</b></a>' % (e(fw), e(self.sources[fw]["title"]), e(fw))
                    for fw in sorted(by, key=lambda f: (-len(by[f]), f))))

    def references(self):
        h = ['<section id="refs"><div class="shead"><h2>รายชื่อแหล่ง</h2>'
             '<p class="kicker">%d แหล่งที่รายการในเอกสารนี้อ้าง · ตัวเลขหลังรหัสแหล่งในตารางคือเลขรายการของแหล่งนั้น เช่น YOON26 012 คือรายการ YOON26-012 · '
             "คำอธิบายและเลขหน้าของแต่ละรายการอยู่ในเอกสารที่มาของทักษะ (skill-sources)</p></div>" % len(self.cited),
             '<div class="tw refw"><table class="refs"><thead><tr><th>รหัส</th><th>แหล่ง</th><th>ประเภท</th><th>กลุ่มเป้าหมายของแหล่ง</th><th>รายการที่อ้าง</th></tr></thead><tbody>']
        for fw in sorted(self.cited, key=lambda f: (-self.cited[f], f)):
            s = self.sources[fw]
            h.append('<tr id="src-%s"><td class="rid">%s</td><td>%s (%s). %s<br><a href="%s">%s</a></td><td>%s</td><td>%s</td><td class="n">%d</td></tr>' % (
                e(fw), e(fw), e(s["publisher"]), e(s["year"]), e(s["title"]), e(s["landing_url"]), e(s["landing_url"]),
                e(FAMILY.get(s["family"], s["family"])), e(s["audience"]), self.cited[fw]))
        h.append("</tbody></table></div></section>")
        return "".join(h)


def table(sk, ksa, first, occ=None, src=None):
    h = ['<div class="tw"><table class="ksa"><thead><tr><th class="c1">%s</th>' % first]
    h.extend('<th class="%s">%s<small>%s</small></th>' % (k, th, hint) for k, th, hint in KIND)
    h.append("</tr></thead><tbody>")
    for n, s in enumerate(sk, 1):
        places = s["place"].split("|")
        share = ""
        if occ and len(places) > 1:
            share = "".join('<span class="tag">ใช้ร่วมกับ %s</span>' % e(NAME[p]) for p in places if p != occ)
        h.append('<tr><td class="skill"><span class="num">%02d · %s</span><span class="sn">%s</span><p class="def">%s</p>%s%s</td>' % (
            n, e(s["unit"]), e(s["name_th"]), e(s["definition_th"]), share, src.skill(s) if src else ""))
        for k, th, _ in KIND:
            h.append('<td class="%s" data-h="%s"><ol class="st">' % (k, th))
            for r in ksa[s["unit"]]:
                if r["kind"] == k:
                    h.append("<li>%s%s%s</li>" % (
                        e(r["text_th"]),
                        '<span class="inf" title="แหล่งไม่ได้เขียนไว้ตรง ๆ ข้อนี้อนุมานจากรายการต้นทาง">อนุมาน</span>' if r["inferred"] == "yes" else "",
                        src.statement(r) if src else ""))
            h.append("</ol></td>")
        h.append("</tr>")
    h.append("</tbody></table></div>")
    return "".join(h)


def counts(pairs):
    return '<ul class="counts">%s</ul>' % "".join('<li class="%s">%s<b>%d</b></li>' % (c, e(t), v) for c, t, v in pairs)


def main():
    with_src = "--sources" in sys.argv[1:]
    src = Sources() if with_src else None
    skills = read(os.path.join(OUT, "skills.csv"))
    rows = read(os.path.join(OUT, "ksa-items.csv"))
    ksa = collections.defaultdict(list)
    for r in rows:
        ksa[r["unit"]].append(r)
    core = [s for s in skills if s["place"] == "core"]

    def count(sk):
        c = collections.Counter(r["kind"] for s in sk for r in ksa[s["unit"]])
        return c["K"], c["S"], c["A"]

    # title of the --sources page: the owner's wording of 2026-12-16
    title = "ผลการวิเคราะห์ ความรู้ ทักษะ และทัศนคติด้าน AI ในบุคลากรด้านการศึกษา" if with_src else "ความรู้ ทักษะ และทัศนคติด้าน AI รายอาชีพ"
    n_src = len({src.items[i]["framework_id"] for s in skills for i in s["items"].split("|")}) if with_src else 0
    facts = [(len(skills), "ทักษะ"), (len(core), "ทักษะแกนร่วม"), (len(skills) - len(core), "ทักษะเฉพาะอาชีพ"), (len(rows), "รายการความรู้ ทักษะ ทัศนคติ")]
    if with_src:
        facts.append((n_src, "แหล่ง"))
    H = ['<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
         "<title>%s</title><style>%s</style></head><body>" % (e(title), CSS),
         '<header class="mast" id="top"><div class="wrap"><p class="eyebrow">AI Essential for Educator · ร่าง ณ %s</p><h1>%s</h1>' % (AS_OF, e(title)),
         '<ul class="facts">%s</ul></div></header>' % "".join("<li><b>%d</b><span>%s</span></li>" % f for f in facts),
         '<nav class="nav" aria-label="ไปยังส่วน"><div class="wrap">']
    H.append('<a href="#core">ทักษะแกนร่วม</a>')
    for o, nm in OCC:
        H.append('<a href="#o%s">%s</a>' % (o, e(nm)))
    if with_src:
        H.append('<a href="#refs">รายชื่อแหล่ง</a><span class="gap"></span><button id="tsrc" type="button" aria-pressed="false">ซ่อนแหล่งที่มา</button>')
    H.append('</div></nav><main class="wrap"><div class="lead"><div class="box warn"><h2>สถานะ: ร่าง</h2>'
             "<p>สังเคราะห์จากกรอบสมรรถนะและงานวิจัยที่ตีพิมพ์แล้ว ยังไม่ผ่านการทบทวนของผู้เชี่ยวชาญ "
             "การจัดทักษะให้อาชีพมาจากกลุ่มเป้าหมายที่แหล่งระบุ ไม่ได้มาจากการถามคนในอาชีพ</p>"
             "<p>ทักษะแกนร่วมในตารางแรกเป็นของทุกอาชีพ แต่ละอาชีพมีทักษะเฉพาะเพิ่มตามตารางของอาชีพนั้น</p></div>"
             '<div class="box"><h2>วิธีอ่าน</h2><ul class="legend">'
             '<li><span class="inf" style="margin:0">อนุมาน</span><span>แหล่งไม่ได้เขียนข้อนี้ไว้ตรง ๆ อนุมานจากรายการต้นทาง</span></li>')
    if with_src:
        H.append('<li><span class="chip"><b>YOON26</b> 012, 013</span><span>ข้อนี้เรียบเรียงจากรายการ YOON26-012 และ YOON26-013 กดเพื่อดูแหล่ง</span></li>'
                 "<li><span>ข้อความทุกข้อเรียบเรียงใหม่ ไม่ใช่ข้อความของแหล่ง ใต้ชื่อทักษะคือแหล่งทั้งหมดของทักษะนั้น</span></li>")
    H.append("</ul></div></div>")
    ck, cs, ca = count(core)
    H.append('<section id="core"><div class="shead"><h2>ทักษะแกนร่วม</h2>%s<p class="kicker">ทักษะที่ผู้ทำงานด้านการศึกษาทุกอาชีพต้องมี</p></div>' % (
        counts([("", "ทักษะ", len(core)), ("K", "ความรู้", ck), ("S", "ทักษะ", cs), ("A", "ทัศนคติ", ca), ("", "รวม", ck + cs + ca)])))
    H.append(table(core, ksa, "ทักษะแกนร่วม", None, src))
    H.append("</section>")
    total = 0
    for o, nm in OCC:
        own = [s for s in skills if s["place"] != "core" and o in s["place"].split("|")]
        k, s_, a = count(own)
        total += k + s_ + a
        H.append('<section id="o%s"><div class="shead"><h2>%s</h2>%s<p class="kicker">ทักษะที่อาชีพนี้ต้องมีเพิ่มจากทักษะแกนร่วม ไม่นับรายการของแกนร่วม</p></div>' % (
            o, e(nm), counts([("", "ทักษะเฉพาะ", len(own)), ("K", "ความรู้", k), ("S", "ทักษะ", s_), ("A", "ทัศนคติ", a), ("", "รวม", k + s_ + a)])))
        H.append(table(own, ksa, "ทักษะเฉพาะ", o, src))
        H.append("</section>")
        print("occupation %s | own skills %d | K %d S %d A %d = %d" % (o, len(own), k, s_, a, k + s_ + a))
    if with_src:
        H.append(src.references())
    H.append('<footer>สร้างจาก out/skills.csv และ out/ksa-items.csv ด้วย tools/ksa_occupation_tables.py · แหล่งอิสระ = จำนวนแหล่งที่ไม่ได้สืบทอดเนื้อหาจากกัน'
             '<br><a class="top" href="#top">กลับขึ้นด้านบน</a></footer></main><script>%s</script></body></html>' % JS)
    name = "ksa-tables-by-occupation-sources.html" if with_src else "ksa-tables-by-occupation.html"
    p = os.path.join(OUT, name)
    with open(p, "w", encoding="utf-8") as f:
        f.write("".join(H))
    k, s_, a = ck, cs, ca
    print("core skills %d | K %d S %d A %d = %d" % (len(core), k, s_, a, k + s_ + a))
    if with_src:
        print("statements shown without a source %d | sources cited %d" % (src.missing, len(src.cited)))
    print("list items written %d (own-skill tables %d + core %d) | wrote out/%s | bytes %d | sha256 %s" % (
        total + k + s_ + a, total, k + s_ + a, name, os.path.getsize(p), hashlib.sha256(open(p, "rb").read()).hexdigest()))


if __name__ == "__main__":
    main()
