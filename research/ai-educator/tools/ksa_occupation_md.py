#!/usr/bin/env python3
"""One markdown file per occupation: core skills, then the occupation's own skills, each
with its K/S/A statements, the source items every statement cites, and the sources.

    python3 -I tools/ksa_occupation_md.py   -> out/ksa-md/README.md and one file per occupation

Reads out/skills.csv, out/ksa-items.csv, items.csv and sources.csv; changes nothing else.
Source rights: what is shown for a source item is its id, its locator in the source and
the English gloss written by Claude, the same as the skill-sources document; the original
wording of a source is not copied, because several sources do not allow it (verbatim_ok=no).
A view of the draft, not reviewed by experts.
"""
import collections
import csv
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
DIR = os.path.join(OUT, "ksa-md")
OCC = [("1", "นักวิชาการศึกษา", "1-education-officer.md"), ("2", "นักการศึกษา (รวมครูผู้สอน)", "2-educator.md"),
       ("4", "ผู้บริหารด้านการศึกษา", "4-administrator.md"), ("5", "อาจารย์มหาวิทยาลัยสายการศึกษา", "5-university-lecturer.md"),
       ("6", "บัณฑิตครุศาสตร์/ศึกษาศาสตร์", "6-graduate.md")]
NAME = {o: n for o, n, _ in OCC}
KIND = [("K", "ความรู้ (Knowledge)", "สิ่งที่ต้องรู้"), ("S", "ทักษะ (Skills)", "สิ่งที่ต้องทำได้"), ("A", "ทัศนคติ (Attitudes)", "สิ่งที่ต้องให้คุณค่า")]
FAMILY = {"research": "งานวิจัย", "international": "องค์การระหว่างประเทศ", "professional": "องค์กรวิชาชีพหรือสถาบัน", "national": "หน่วยงานระดับชาติ"}
AS_OF = "2026-12-16"


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def md(s):
    """keep text from breaking markdown: pipes and line breaks"""
    return " ".join(s.replace("|", "/").split())


def main():
    skills = read(os.path.join(OUT, "skills.csv"))
    rows = read(os.path.join(OUT, "ksa-items.csv"))
    items = {r["item_id"]: r for r in read(os.path.join(ROOT, "items.csv"))}
    sources = {r["id"]: r for r in read(os.path.join(ROOT, "sources.csv"))}
    ksa = collections.defaultdict(list)
    for r in rows:
        ksa[r["unit"]].append(r)
    core = [s for s in skills if s["place"] == "core"]
    other = [s for s in skills if s["place"] != "core"]
    os.makedirs(DIR, exist_ok=True)
    report, missing = [], 0

    def skill_block(n, s, occ, cited):
        nonlocal missing
        u = s["unit"]
        c = collections.Counter(r["kind"] for r in ksa[u])
        L = ["### %d. %s" % (n, md(s["name_th"])), "",
             "รหัส `%s` · ความรู้ %d · ทักษะ %d · ทัศนคติ %d · รายการต้นทาง %s · แหล่ง %s · แหล่งอิสระ %s" % (
                 u, c["K"], c["S"], c["A"], s["n_items"], s["n_sources"], s["n_independent_sources"])]
        places = s["place"].split("|")
        if s["place"] != "core" and len(places) > 1:
            L.append("")
            L.append("ใช้ร่วมกับ: %s" % ", ".join(NAME[p] for p in places if p != occ))
        L += ["", "**นิยาม:** %s" % md(s["definition_th"]), ""]
        used = []
        for k, th, hint in KIND:
            st = [r for r in ksa[u] if r["kind"] == k]
            L.append("**%s** %s" % (th, hint))
            L.append("")
            for i, r in enumerate(st, 1):
                ids = [x for x in r["source_items"].split("|") if x]
                if not ids:
                    missing += 1
                for x in ids:
                    if x not in used:
                        used.append(x)
                    cited[items[x]["framework_id"]] += 1
                L.append("%d. %s%s  \n   <sub>`%s` · อ้างอิง: %s</sub>" % (
                    i, md(r["text_th"]), " *(อนุมาน)*" if r["inferred"] == "yes" else "", r["ksa_id"],
                    ", ".join(ids) if ids else "ไม่มีแหล่ง"))
            L.append("")
        L.append("<details><summary>รายการต้นทางที่ข้อความของทักษะนี้อ้าง (%d รายการ)</summary>" % len(used))
        L.append("")
        L.append("| รายการ | สาระของรายการ (คำอธิบายภาษาอังกฤษโดย Claude) | ตำแหน่งในแหล่ง |")
        L.append("|---|---|---|")
        for x in sorted(used, key=lambda x: (items[x]["framework_id"], x)):
            it = items[x]
            L.append("| %s | %s | %s |" % (x, md(it["gloss_en"]), md(it["locator"])))
        L += ["", "</details>", ""]
        return L

    for o, nm, fn in OCC:
        own = [s for s in other if o in s["place"].split("|")]
        cited = collections.Counter()
        cnt = lambda sk: collections.Counter(r["kind"] for s in sk for r in ksa[s["unit"]])
        cc, co = cnt(core), cnt(own)
        L = ["# ความรู้ ทักษะ และทัศนคติด้าน AI: %s" % nm, "",
             "AI Essential for Educator · ข้อมูล ณ %s" % AS_OF, "",
             "> **ร่าง** สังเคราะห์จากกรอบสมรรถนะและงานวิจัยที่ตีพิมพ์แล้ว ยังไม่ผ่านการทบทวนของผู้เชี่ยวชาญ "
             "การจัดทักษะให้อาชีพมาจากกลุ่มเป้าหมายที่แหล่งระบุ ไม่ได้มาจากการถามคนในอาชีพ", "",
             "| | ทักษะ | ความรู้ | ทักษะ | ทัศนคติ | รวมรายการ |", "|---|---|---|---|---|---|",
             "| ส่วนที่ 1 ทักษะแกนร่วม | %d | %d | %d | %d | %d |" % (len(core), cc["K"], cc["S"], cc["A"], sum(cc.values())),
             "| ส่วนที่ 2 ทักษะเฉพาะอาชีพ | %d | %d | %d | %d | %d |" % (len(own), co["K"], co["S"], co["A"], sum(co.values())),
             "| **รวม** | **%d** | **%d** | **%d** | **%d** | **%d** |" % (len(core) + len(own), cc["K"] + co["K"], cc["S"] + co["S"], cc["A"] + co["A"],
                                                                     sum(cc.values()) + sum(co.values())), "",
             "**วิธีอ่าน**", "",
             "- ทุกข้อความมีรหัสของตนเอง (เช่น `C001-K01`) และรหัสรายการต้นทางที่อ้าง (เช่น `UNESCO-T-012` คือรายการที่ 012 ของแหล่ง UNESCO-T) "
             "รายละเอียดของแหล่งอยู่ใน \"รายการอ้างอิง\" ท้ายไฟล์",
             "- *(อนุมาน)* คือข้อที่แหล่งไม่ได้เขียนไว้ตรง ๆ แต่อนุมานจากรายการต้นทางที่อ้าง",
             "- ใต้แต่ละทักษะมีรายการต้นทางพร้อมตำแหน่งในแหล่ง (หน้า ตาราง หัวข้อ) เพื่อเปิดตรวจกับต้นฉบับ "
             "สาระของรายการเป็นคำอธิบายภาษาอังกฤษที่ Claude เขียน ไม่ใช่ถ้อยคำต้นฉบับ เพราะหลายแหล่งไม่อนุญาตให้คัดลอกหรือแปลข้อความ",
             "- แหล่งอิสระ คือจำนวนแหล่งที่ไม่ได้สืบทอดจากกันซึ่งรองรับทักษะนั้น", "",
             "## สารบัญ", "", "**ส่วนที่ 1 ทักษะแกนร่วม (%d ทักษะ)**" % len(core), ""]
        L += ["%d. %s" % (i, md(s["name_th"])) for i, s in enumerate(core, 1)]
        L += ["", "**ส่วนที่ 2 ทักษะเฉพาะของ%s (%d ทักษะ)**" % (nm, len(own)), ""]
        L += ["%d. %s" % (i, md(s["name_th"])) for i, s in enumerate(own, 1)]
        L += ["", "## ส่วนที่ 1 ทักษะแกนร่วม", "", "ทักษะที่บุคลากรด้านการศึกษาทุกอาชีพต้องมี %d ทักษะ %d รายการ" % (len(core), sum(cc.values())), ""]
        for i, s in enumerate(core, 1):
            L += skill_block(i, s, o, cited)
        L += ["## ส่วนที่ 2 ทักษะเฉพาะของ%s" % nm, "", "ทักษะที่อาชีพนี้ต้องมีเพิ่มจากแกนร่วม %d ทักษะ %d รายการ" % (len(own), sum(co.values())), ""]
        for i, s in enumerate(own, 1):
            L += skill_block(i, s, o, cited)
        L += ["## รายการอ้างอิง", "", "แหล่ง %d แหล่งที่ข้อความในไฟล์นี้อ้าง เรียงตามรหัส ตัวเลขท้ายคือจำนวนครั้งที่ข้อความในไฟล์นี้อ้างรายการของแหล่งนั้น" % len(cited), "",
              "| รหัส | แหล่ง | ประเภท | อ้าง |", "|---|---|---|---|"]
        for fw in sorted(cited):
            s = sources[fw]
            ver = (" %s." % md(s["version"])) if s["version"] else ""
            L.append("| %s | %s (%s). *%s*.%s %s | %s | %d |" % (
                fw, md(s["publisher"]), s["year"], md(s["title"]), ver, s["landing_url"], FAMILY.get(s["family"], s["family"]), cited[fw]))
        L += ["", "---", "", "<sub>สร้างจาก out/skills.csv, out/ksa-items.csv, items.csv และ sources.csv ด้วย tools/ksa_occupation_md.py</sub>", ""]
        p = os.path.join(DIR, fn)
        with open(p, "w", encoding="utf-8") as f:
            f.write("\n".join(L))
        report.append((o, nm, fn, len(core), len(own), sum(cc.values()) + sum(co.values()), len(cited), p))

    I = ["# ความรู้ ทักษะ และทัศนคติด้าน AI รายอาชีพ", "", "AI Essential for Educator · ข้อมูล ณ %s · ร่าง ยังไม่ผ่านการทบทวนของผู้เชี่ยวชาญ" % AS_OF, "",
         "กรอบมี %d ทักษะ (แกนร่วม %d ทักษะเฉพาะ %d) และรายการความรู้ ทักษะ ทัศนคติ %d รายการ แต่ละไฟล์มีทักษะแกนร่วมก่อน ตามด้วยทักษะเฉพาะของอาชีพ" % (
             len(skills), len(core), len(other), len(rows)), "",
         "| อาชีพ | ไฟล์ | ทักษะ (แกนร่วม + เฉพาะ) | รายการ | แหล่งที่อ้าง |", "|---|---|---|---|---|"]
    for o, nm, fn, nc, no, n, ns, _ in report:
        I.append("| %s | [%s](%s) | %d (%d + %d) | %d | %d |" % (nm, fn, fn, nc + no, nc, no, n, ns))
    I.append("")
    with open(os.path.join(DIR, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(I))
    for o, nm, fn, nc, no, n, ns, p in report:
        print("occupation %s | skills %d + %d | statements %d | sources cited %d | %s | sha256 %s" % (
            o, nc, no, n, ns, fn, hashlib.sha256(open(p, "rb").read()).hexdigest()))
    print("statements without a source item: %d | wrote %s" % (missing // 1, os.path.relpath(DIR, ROOT)))


if __name__ == "__main__":
    main()
