#!/usr/bin/env python3
"""One page that shows, per occupation, the skills and their K/S/A statements.

    python3 -I tools/ksa_occupation_view.py   -> out/ksa-by-occupation.html

Reads out/skills.csv and out/ksa-items.csv; changes nothing else. The page is one
self-contained file (no outside resources, no web fonts). It is a view of the draft:
the numbers on it are counted here from the two files, and the draft has not been
through the expert review.

Layout: a side list of occupations (a scrolling bar on a narrow screen); for the
chosen occupation a summary, then the core skills, then the occupation's own skills.
Colour encodes two things only: the kind of statement (K, S, A) and whether a skill
is core or the occupation's own. Light and dark palettes follow the reader's system.
"""
import collections
import csv
import hashlib
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "out")
OCC = [("1", "นักวิชาการศึกษา"), ("2", "นักการศึกษา (รวมครูผู้สอน)"), ("4", "ผู้บริหารด้านการศึกษา"),
       ("5", "อาจารย์มหาวิทยาลัยสายการศึกษา"), ("6", "บัณฑิตครุศาสตร์/ศึกษาศาสตร์")]
NAME = dict(OCC)
KIND = [("K", "ความรู้", "สิ่งที่ต้องรู้"), ("S", "ทักษะ", "สิ่งที่ต้องทำได้"), ("A", "ทัศนคติ", "สิ่งที่ต้องให้คุณค่า")]
AS_OF = "2026-12-16"

CSS = """
/* layout: occupation list at the side, then summary -> core skills -> own skills in one reading column */
:root{
  --bg:#f2f4f8;--surface:#ffffff;--surface-2:#e9edf4;--ink:#16213a;--mute:#56627c;--line:#d7deea;
  --brand:#1f3a6e;--brand-soft:#e4ebf8;--on-brand:#ffffff;
  --own:#b7791f;--own-ink:#8f5c0e;--own-soft:#fbf0d9;
  --k:#2259bd;--k-soft:#e6eefc;--s:#0a7560;--s-soft:#dff3ed;--a:#9c3673;--a-soft:#f8e6f0;
  --font:"IBM Plex Sans Thai","Sarabun","Noto Sans Thai","Thonburi","Leelawadee UI",system-ui,sans-serif;
  color-scheme:light;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --bg:#0f1524;--surface:#171f33;--surface-2:#212b43;--ink:#e8ecf5;--mute:#9ba7c0;--line:#2d3954;
    --brand:#93b3f2;--brand-soft:#1d2a49;--on-brand:#0f1524;
    --own:#e0ad55;--own-ink:#e6bb6f;--own-soft:#372c15;
    --k:#86adf6;--k-soft:#1b2b4c;--s:#56cfb1;--s-soft:#12362f;--a:#e792c3;--a-soft:#3a1e2f;
    color-scheme:dark;
  }
}
:root[data-theme="dark"]{
  --bg:#0f1524;--surface:#171f33;--surface-2:#212b43;--ink:#e8ecf5;--mute:#9ba7c0;--line:#2d3954;
  --brand:#93b3f2;--brand-soft:#1d2a49;--on-brand:#0f1524;
  --own:#e0ad55;--own-ink:#e6bb6f;--own-soft:#372c15;
  --k:#86adf6;--k-soft:#1b2b4c;--s:#56cfb1;--s-soft:#12362f;--a:#e792c3;--a-soft:#3a1e2f;
  color-scheme:dark;
}
*{box-sizing:border-box}
[hidden]{display:none!important}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--font);font-size:16px;line-height:1.65;-webkit-font-smoothing:antialiased}
button{font:inherit;color:inherit;cursor:pointer}
:focus-visible{outline:2px solid var(--brand);outline-offset:2px}
b,.num,.n,.big{font-variant-numeric:tabular-nums}
.shell{display:grid;grid-template-columns:300px minmax(0,1fr);max-width:1260px;margin:0 auto}

/* side */
.side{position:sticky;top:0;align-self:start;max-height:100vh;overflow-y:auto;padding:32px 20px 28px 24px;border-right:1px solid var(--line);display:flex;flex-direction:column;gap:22px}
.eyebrow{font-size:12.5px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--mute);margin:0}
.brand h1{font-size:21px;line-height:1.35;margin:6px 0 8px;text-wrap:balance}
.brand .asof{margin:0;color:var(--mute);font-size:14px}
.occ{display:flex;flex-direction:column;gap:2px}
.occ button{display:flex;justify-content:space-between;align-items:center;gap:10px;width:100%;text-align:left;border:0;background:transparent;padding:9px 12px;border-radius:10px;line-height:1.4}
.occ button:hover{background:var(--surface-2)}
.occ button .n{font-size:13px;color:var(--mute);white-space:nowrap}
.occ button[aria-selected=true]{background:var(--brand);color:var(--on-brand);font-weight:600}
.occ button[aria-selected=true] .n{color:inherit;opacity:.8}
.occ .sep{height:1px;background:var(--line);margin:8px 12px}
.tools{display:flex;flex-direction:column;gap:10px;font-size:14.5px}
.tools label{display:flex;gap:8px;align-items:center;cursor:pointer}
.tools input{accent-color:var(--brand);width:16px;height:16px;margin:0}
.tools .row{display:flex;gap:8px;flex-wrap:wrap}
.tools button{border:1px solid var(--line);background:var(--surface);border-radius:8px;padding:5px 12px;font-size:14px}
.tools button:hover{border-color:var(--brand)}
.legend{display:flex;flex-direction:column;gap:5px;font-size:14px;color:var(--mute);margin:0}
.legend span{display:flex;gap:8px;align-items:center}
.dot{display:inline-block;width:10px;height:10px;border-radius:3px;flex:none}
.dot.K,.bar .K{background:var(--k)}.dot.S,.bar .S{background:var(--s)}.dot.A,.bar .A{background:var(--a)}
.dot.core{background:var(--brand)}.dot.own{background:var(--own)}
.inf{color:var(--a);font-weight:700;cursor:help}

/* main */
main{padding:32px 36px 80px;min-width:0}
.col-read{max-width:900px;display:flex;flex-direction:column;gap:26px}
.note{display:flex;gap:12px;align-items:flex-start;background:var(--own-soft);border-radius:12px;padding:12px 16px;font-size:14.5px;margin:0}
.note .tag{flex:none;background:var(--own);color:var(--surface);font-weight:700;font-size:12.5px;border-radius:6px;padding:1px 9px;margin-top:2px}
.panel{display:none}.panel.active{display:block}
section{scroll-margin-top:72px}
.occ-head h2{font-size:30px;line-height:1.3;margin:4px 0 16px;text-wrap:balance}
.stats{display:grid;grid-template-columns:auto auto minmax(220px,1fr);gap:8px 40px;align-items:start;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:20px 24px}
.stat{display:flex;flex-direction:column;gap:2px}
.big{font-size:40px;font-weight:700;line-height:1.1;color:var(--brand)}
.stat .lab{font-size:14.5px;color:var(--mute)}
.jumps{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px}
.jump{font-size:13px;font-weight:600;text-decoration:none;border-radius:999px;padding:2px 10px;white-space:nowrap}
.jump.core{background:var(--brand-soft);color:var(--brand)}
.jump.own{background:var(--own-soft);color:var(--own-ink)}
.jump:hover{text-decoration:underline}
.mix{display:flex;flex-direction:column;gap:10px;padding-top:6px}
.mix .cap{font-size:14.5px;color:var(--mute)}
.bar{display:flex;gap:3px;height:14px}
.bar i{display:block;border-radius:4px;min-width:6px}
.mixkey{display:flex;flex-wrap:wrap;gap:4px 18px;font-size:14.5px}
.mixkey span{display:flex;gap:7px;align-items:center}

.sec-head{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 14px;margin:0 0 10px;padding-left:14px;border-left:4px solid var(--brand)}
.sec-head.own{border-color:var(--own)}
.sec-head h2{font-size:21px;margin:0;line-height:1.4}
.sec-head .count{font-size:14.5px;color:var(--mute)}
.sec-head p{flex-basis:100%;margin:0;color:var(--mute);font-size:14.5px}

/* skill list */
.skills{background:var(--surface);border:1px solid var(--line);border-radius:14px;overflow:hidden}
details.skill+details.skill{border-top:1px solid var(--line)}
details.skill>summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:auto minmax(0,1fr) auto auto;gap:6px 14px;align-items:center;padding:12px 18px}
details.skill>summary::-webkit-details-marker{display:none}
details.skill>summary:hover{background:var(--surface-2)}
details.skill[open]{box-shadow:inset 4px 0 0 var(--brand)}
details.skill.own[open]{box-shadow:inset 4px 0 0 var(--own)}
details.skill[open]>summary{padding-bottom:8px}
.num{font-size:14px;font-weight:700;color:var(--brand);min-width:2ch}
.own .num{color:var(--own-ink)}
.st{display:flex;flex-direction:column;gap:1px;min-width:0}
.sname{font-weight:600;font-size:16.5px;line-height:1.45}
.meta{display:flex;flex-wrap:wrap;gap:2px 12px;font-size:13px;color:var(--mute)}
.chip{color:var(--own-ink)}
.ksa{display:flex;gap:5px}
.b{display:inline-flex;gap:4px;align-items:baseline;font-size:12.5px;font-weight:600;padding:1px 8px;border-radius:999px;white-space:nowrap}
.b.K{background:var(--k-soft);color:var(--k)}.b.S{background:var(--s-soft);color:var(--s)}.b.A{background:var(--a-soft);color:var(--a)}
.chev{width:9px;height:9px;border-right:2px solid var(--mute);border-bottom:2px solid var(--mute);transform:rotate(-45deg);transition:transform .15s;margin:0 4px}
details.skill[open] .chev{transform:rotate(45deg)}
.body{padding:2px 18px 18px 18px;display:flex;flex-direction:column;gap:14px}
.def{margin:0;max-width:68ch;color:var(--ink)}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px}
.col{border-radius:12px;padding:12px 14px 12px}
.col.K{background:var(--k-soft)}.col.S{background:var(--s-soft)}.col.A{background:var(--a-soft)}
.col h4{margin:0 0 6px;font-size:14.5px;display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 8px}
.col.K h4{color:var(--k)}.col.S h4{color:var(--s)}.col.A h4{color:var(--a)}
.col h4 small{font-weight:400;color:var(--mute);font-size:13px}
.col ul{margin:0;padding-left:18px;font-size:15px;line-height:1.6}
.col li{margin:0 0 7px}
.col li:last-child{margin-bottom:0}
.col.K li::marker{color:var(--k)}.col.S li::marker{color:var(--s)}.col.A li::marker{color:var(--a)}
.en{display:none;color:var(--mute);font-size:13.5px;font-family:system-ui,sans-serif;line-height:1.45;margin-top:2px}
body.show-en .en{display:block}

/* comparison */
.tablewrap{overflow-x:auto;background:var(--surface);border:1px solid var(--line);border-radius:14px}
table.cmp{border-collapse:collapse;width:100%;font-size:14.5px;min-width:640px}
table.cmp th,table.cmp td{padding:9px 10px;text-align:center;vertical-align:middle;border-bottom:1px solid var(--line)}
table.cmp th:first-child,table.cmp td:first-child{text-align:left;padding-left:18px}
table.cmp thead th{font-weight:600;font-size:13.5px;color:var(--mute);background:var(--surface-2);line-height:1.4;vertical-align:bottom}
table.cmp tbody tr:hover td{background:var(--surface-2)}
table.cmp td .meta{display:inline}
table.cmp td.on::before{content:"";display:inline-block;width:12px;height:12px;border-radius:50%;background:var(--own)}
table.cmp td.off::before{content:"";display:inline-block;width:4px;height:4px;border-radius:50%;background:var(--line)}
table.cmp tfoot th{font-weight:600;background:var(--surface-2);border-bottom:0;border-top:1px solid var(--line)}
table.cmp tfoot tr+tr th{border-top:0}
footer{color:var(--mute);font-size:13.5px;border-top:1px solid var(--line);padding-top:12px}

@media (max-width:920px){
  .shell{display:block}
  .side{display:contents}
  .brand{padding:22px 16px 0}
  .side>.eyebrow{display:none}
  .occ{flex-direction:row;overflow-x:auto;position:sticky;top:0;z-index:5;background:var(--bg);padding:10px 16px;border-bottom:1px solid var(--line);gap:6px;margin-top:14px}
  .occ button{flex:none;width:auto;border:1px solid var(--line);background:var(--surface);border-radius:999px;padding:6px 14px;white-space:nowrap}
  .occ button .n{display:none}
  .occ .sep{display:none}
  .tools{padding:12px 16px 0;flex-direction:row;flex-wrap:wrap;align-items:center;gap:10px 18px}
  .legend{flex-direction:row;flex-wrap:wrap;gap:4px 16px;padding:10px 16px 0}
  main{padding:18px 16px 60px}
  .occ-head h2{font-size:25px}
  .stats{grid-template-columns:1fr 1fr;padding:16px 18px;gap:14px 24px}
  .mix{grid-column:1/-1}
}
@media (max-width:560px){
  details.skill>summary{grid-template-columns:auto minmax(0,1fr) auto;padding:12px 14px}
  .ksa{grid-column:2;grid-row:2}
  .chev{grid-column:3;grid-row:1}
  .body{padding:2px 14px 16px}
  .big{font-size:34px}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.chev{transition:none}}
"""

JS = """
function show(id){document.querySelectorAll('.panel').forEach(p=>p.classList.toggle('active',p.dataset.p===id));
document.querySelectorAll('.occ button').forEach(b=>b.setAttribute('aria-selected',b.dataset.t===id));
document.getElementById('core').hidden=(id==='cmp');window.scrollTo(0,0)}
function allOpen(v){document.querySelectorAll('details.skill').forEach(d=>{if(d.offsetParent!==null)d.open=v})}
"""


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def e(s):
    return html.escape(s, quote=True)


def skill_card(s, ksa, open_, num, occ=None):
    u = s["unit"]
    n = collections.Counter(r["kind"] for r in ksa[u])
    chip = ""
    places = s["place"].split("|")
    if s["place"] != "core" and len(places) > 1:
        others = [NAME[p] for p in places if p != occ]
        chip = '<span class="chip">ใช้ร่วมกับ: %s</span>' % e(", ".join(others))
    badges = "".join('<span class="b %s" title="%s %d รายการ">%s <b>%d</b></span>' % (k, th, n[k], k, n[k]) for k, th, _ in KIND)
    h = ['<details class="skill %s"%s><summary><span class="num">%02d</span><span class="st"><span class="sname">%s</span>'
         '<span class="meta"><span>%s</span><span>แหล่งอิสระ %s</span>%s</span></span><span class="ksa">%s</span>'
         '<span class="chev" aria-hidden="true"></span></summary><div class="body">' % (
             "core" if s["place"] == "core" else "own", " open" if open_ else "", num, e(s["name_th"]), e(u),
             e(s["n_independent_sources"]), chip, badges)]
    h.append('<p class="def">%s</p><div class="cols">' % e(s["definition_th"]))
    for k, th, hint in KIND:
        h.append('<div class="col %s"><h4>%s <small>%s · %d รายการ</small></h4><ul>' % (k, th, hint, n[k]))
        for r in ksa[u]:
            if r["kind"] != k:
                continue
            mark = ' <span class="inf" title="แหล่งไม่ได้เขียนไว้ตรง ๆ ข้อนี้อนุมานจากรายการต้นทาง">*</span>' if r["inferred"] == "yes" else ""
            h.append('<li>%s%s<span class="en">%s</span></li>' % (e(r["text_th"]), mark, e(r["text_en"])))
        h.append("</ul></div>")
    h.append("</div></div></details>")
    return "".join(h)


def mix(c):
    return ('<div class="mix"><span class="cap">สัดส่วนรายการตามประเภท</span>'
            '<div class="bar" role="img" aria-label="ความรู้ %d ทักษะ %d ทัศนคติ %d">'
            '<i class="K" style="flex:%d"></i><i class="S" style="flex:%d"></i><i class="A" style="flex:%d"></i></div>'
            '<div class="mixkey"><span><i class="dot K"></i>ความรู้ <b>%d</b></span><span><i class="dot S"></i>ทักษะ <b>%d</b></span>'
            '<span><i class="dot A"></i>ทัศนคติ <b>%d</b></span></div></div>' % (tuple(c) * 3))


def main():
    skills = read(os.path.join(OUT, "skills.csv"))
    ksa = collections.defaultdict(list)
    rows = read(os.path.join(OUT, "ksa-items.csv"))
    for r in rows:
        ksa[r["unit"]].append(r)
    core = [s for s in skills if s["place"] == "core"]
    other = [s for s in skills if s["place"] != "core"]

    def count(sk):
        c = collections.Counter(r["kind"] for s in sk for r in ksa[s["unit"]])
        return c["K"], c["S"], c["A"]

    ck = count(core)
    report, owns = [], {}
    for o, nm in OCC:
        owns[o] = [s for s in other if o in s["place"].split("|")]
        ok = count(owns[o])
        tot = [a + b for a, b in zip(ck, ok)]
        report.append((o, len(core), len(owns[o]), tot, sum(tot), sum(ok)))

    H = ['<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
         "<title>K/S/A ด้าน AI รายอาชีพ</title><style>%s</style></head><body><div class=\"shell\">" % CSS,
         '<aside class="side"><div class="brand"><p class="eyebrow">AI Essential for Educator</p>',
         "<h1>ความรู้ ทักษะ และทัศนคติด้าน AI รายอาชีพ</h1>",
         '<p class="asof">%d ทักษะ · %d รายการ · ข้อมูล ณ %s</p></div>' % (len(skills), len(rows), AS_OF),
         '<p class="eyebrow">เลือกอาชีพ</p><nav class="occ" role="tablist" aria-label="อาชีพ">']
    for i, (o, nm) in enumerate(OCC):
        H.append('<button role="tab" data-t="%s" aria-selected="%s" onclick="show(\'%s\')"><span>%s</span><span class="n">%d ทักษะ</span></button>' % (
            o, "true" if i == 0 else "false", o, e(nm), report[i][1] + report[i][2]))
    H.append('<div class="sep"></div><button role="tab" data-t="cmp" aria-selected="false" onclick="show(\'cmp\')"><span>เปรียบเทียบอาชีพ</span></button></nav>')
    H.append('<div class="tools"><label><input type="checkbox" id="show-en" onchange="document.body.classList.toggle(\'show-en\',this.checked)"> แสดงข้อความภาษาอังกฤษ</label>'
             '<div class="row"><button onclick="allOpen(true)">เปิดทุกทักษะ</button><button onclick="allOpen(false)">ปิดทุกทักษะ</button></div></div>')
    H.append('<p class="legend"><span><i class="dot K"></i>K ความรู้: สิ่งที่ต้องรู้</span><span><i class="dot S"></i>S ทักษะ: สิ่งที่ต้องทำได้</span>'
             '<span><i class="dot A"></i>A ทัศนคติ: สิ่งที่ต้องให้คุณค่า</span>'
             '<span><i class="dot core"></i>ทักษะแกนร่วม</span><span><i class="dot own"></i>ทักษะเฉพาะอาชีพ</span></p></aside>')
    H.append('<main><div class="col-read">')
    H.append('<p class="note"><span class="tag">ร่าง</span><span>สังเคราะห์จากกรอบสมรรถนะและงานวิจัยที่ตีพิมพ์แล้ว ยังไม่ผ่านการทบทวนของผู้เชี่ยวชาญ '
             "การจัดทักษะให้อาชีพมาจากกลุ่มเป้าหมายที่แหล่งระบุ ไม่ได้มาจากการถามคนในอาชีพ "
             'เครื่องหมาย <span class="inf">*</span> คือข้อที่แหล่งไม่ได้เขียนไว้ตรง ๆ (อนุมานจากรายการต้นทาง)</span></p>')
    # order in the reading column: summary of the chosen occupation, core skills, then that occupation's own skills
    own_panels = []
    for i, (o, nm) in enumerate(OCC):
        own, (_, nc, no, tot, n, nown) = owns[o], report[i]
        act = " active" if i == 0 else ""
        H.append('<section class="panel occ-head%s" data-p="%s" id="p-%s"><p class="eyebrow">อาชีพ</p><h2>%s</h2><div class="stats">' % (act, o, o, e(nm)))
        H.append('<div class="stat"><span class="big">%d</span><span class="lab">ทักษะ</span><span class="jumps">'
                 '<a class="jump core" href="#core">แกนร่วม %d</a><a class="jump own" href="#own-%s">เฉพาะอาชีพ %d</a></span></div>' % (nc + no, nc, o, no))
        H.append('<div class="stat"><span class="big">%d</span><span class="lab">รายการความรู้ ทักษะ ทัศนคติ</span></div>' % n)
        H.append(mix(tot) + "</div></section>")
        own_panels.append('<section class="panel%s" data-p="%s" id="own-%s"><div class="sec-head own"><h2>ทักษะเฉพาะของ%s</h2>'
                          '<span class="count">%d ทักษะ · %d รายการ</span><p>ทักษะที่อาชีพนี้ต้องมีเพิ่มจากแกนร่วม</p></div><div class="skills">' % (
                              act, o, o, e(nm), no, nown))
        own_panels.extend(skill_card(s, ksa, True, j, o) for j, s in enumerate(own, 1))
        own_panels.append("</div></section>")
    H.append('<section class="panel" data-p="cmp" id="p-cmp"><div class="occ-head"><p class="eyebrow">เปรียบเทียบอาชีพ</p><h2>ทักษะเฉพาะ %d ทักษะ จัดให้อาชีพใดบ้าง</h2></div>' % len(other))
    H.append('<div class="sec-head own"><p>ทักษะแกนร่วม %d ทักษะ (%d รายการ) เป็นของทุกอาชีพและไม่อยู่ในตารางนี้</p></div>' % (len(core), sum(ck)))
    H.append('<div class="tablewrap"><table class="cmp"><thead><tr><th>ทักษะ</th>' + "".join("<th>%s</th>" % e(nm) for _, nm in OCC) + "<th>รายการ</th></tr></thead><tbody>")
    for s in other:
        pl = s["place"].split("|")
        H.append("<tr><td>%s <span class=\"meta\">%s</span></td>%s<td>%d</td></tr>" % (
            e(s["name_th"]), e(s["unit"]),
            "".join('<td class="on" aria-label="มี"></td>' if o in pl else '<td class="off"></td>' for o, _ in OCC), len(ksa[s["unit"]])))
    H.append("</tbody><tfoot><tr><th>ทักษะเฉพาะ (ทักษะ / รายการ)</th>" + "".join("<th>%d / %d</th>" % (r[2], r[5]) for r in report) + "<th></th></tr>")
    H.append("<tr><th>รวมกับแกนร่วม (ทักษะ / รายการ)</th>" + "".join("<th>%d / %d</th>" % (r[1] + r[2], r[4]) for r in report) + "<th></th></tr>")
    H.append("</tfoot></table></div></section>")
    H.append('<section id="core"><div class="sec-head"><h2>ทักษะแกนร่วม</h2><span class="count">%d ทักษะ · %d รายการ</span>'
             '<p>เหมือนกันทุกอาชีพ · ความรู้ %d · ทักษะ %d · ทัศนคติ %d · กดที่ชื่อทักษะเพื่อดูรายการ</p></div><div class="skills">' % (
                 len(core), sum(ck), ck[0], ck[1], ck[2]))
    H.extend(skill_card(s, ksa, False, j) for j, s in enumerate(core, 1))
    H.append("</div></section>")
    H.extend(own_panels)
    H.append("<footer>สร้างจาก out/skills.csv และ out/ksa-items.csv ด้วย tools/ksa_occupation_view.py · แหล่งอิสระ = จำนวนแหล่งที่ไม่ได้สืบทอดจากกันซึ่งรองรับทักษะนั้น</footer>")
    H.append("</div></main></div><script>%s</script></body></html>" % JS)
    p = os.path.join(OUT, "ksa-by-occupation.html")
    with open(p, "w", encoding="utf-8") as f:
        f.write("".join(H))
    for o, nc, no, tot, n, nown in report:
        print("occupation %s | core skills %d | own skills %d | K %d S %d A %d = %d | of own skills %d" % (o, nc, no, tot[0], tot[1], tot[2], n, nown))
    print("statements %d | inferred marked %d | wrote out/ksa-by-occupation.html | bytes %d | sha256 %s" % (
        len(rows), sum(1 for r in rows if r["inferred"] == "yes"), os.path.getsize(p), hashlib.sha256(open(p, "rb").read()).hexdigest()))


if __name__ == "__main__":
    main()
