#!/usr/bin/env python3
"""Step 6, names, definitions and placement: build the owner's review sheet.

    python3 -I tools/names_sheet.py   -> out/names-placement-check.csv
                                         docs/methodology/ai-educator/stage-c-names-placement-sheet.md

Input: structure-names-draft.csv (Claude's draft names, definitions and recommended
placement) and the current structure (structure.py). The rule result is computed here
with rules R1 to R4 of 04-proposals.md, on the current units:
  R1 a unit with at least one item from a source labelled core -> core
  R2 no core item, items from 3 or more of the 5 occupations -> those occupations,
     flagged as a core candidate
  R3 otherwise -> the occupations of its sources
  R4 a non-core unit of 2 or more items with an educator (2) item and no education
     officer (1) item, not tied to classroom teaching -> also proposed for officers
`unassigned` (DP24) is not counted as an occupation; "6;2" counts for both 6 and 2.
"""
import collections
import csv
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import structure as st

OCC = ["1", "2", "4", "5", "6"]
OCC_TH = {"core": "แกนร่วม", "1": "นักวิชาการศึกษา", "2": "นักการศึกษา", "4": "ผู้บริหาร",
          "5": "อาจารย์", "6": "บัณฑิต", "unassigned": "ยังไม่กำหนด"}
# Claude's reading for R4 (non-core units with an educator item and no officer item)
TEACHING = {"C013a": False, "C036": True, "C008a": True}
DOCS = os.path.join(os.path.dirname(os.path.dirname(st.ROOT)), "docs", "methodology", "ai-educator")


def read(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def place_th(p):
    return " + ".join(OCC_TH[x] for x in p.split("|"))


def main():
    if any(r["round"] == "6N" for r in read(os.path.join(st.ROOT, "structure-decisions.csv"))):
        sys.exit("the sheet has been answered (round 6N is in the decision log); it is not rebuilt. See tools/skills.py")
    items, fam, props, names = st.tables()
    S = st.load()
    U, status = S["units"], S["status"]
    old = {r["unit"]: r["name_th"] for r in read(os.path.join(st.OUT, "structure-units.csv"))}
    themes = read(os.path.join(st.ROOT, "structure-theme-proposals.csv"))
    answers = {r["group"]: r for r in read(os.path.join(st.OUT, "theme-answers.csv"))}
    for t in themes:
        a = answers.get(t["group"])
        if a and t["kind"] == "new_unit" and a["units_merged"]:
            old[a["units_merged"].split(";")[0]] = t["working_name_th"]
    draft = read(os.path.join(st.ROOT, "structure-names-draft.csv"))
    frame = [u for u in U if status[u] != "drop" and (len(U[u]) > 1 or status[u] == "keep")]
    if sorted(frame) != sorted(r["unit"] for r in draft):
        sys.exit("draft does not cover the framework units exactly: %s" % (
            sorted(set(frame) ^ set(r["unit"] for r in draft))))
    rows = []
    for r in draft:
        u = r["unit"]
        c = collections.Counter()
        for i in U[u]:
            for o in items[i]["occupation"].split(";"):
                c[o] += 1
        present = [o for o in OCC if c[o]]
        if c["core"]:
            rule, basis = "core", "R1"
        elif len(present) >= 3:
            rule, basis = "|".join(present), "R2"
        else:
            rule, basis = "|".join(present) or "unassigned", "R3"
        r4 = ""
        if rule != "core" and len(U[u]) > 1 and c["2"] and not c["1"]:
            if u not in TEACHING:
                sys.exit("R4 needs a reading for " + u)
            r4 = "teaching" if TEACHING[u] else "propose_officers"
        rec = r["place_recommended"]
        for x in rec.split("|"):
            if x not in OCC_TH:
                sys.exit("bad place for " + u)
        indep = st.support(U[u], items, fam)[1]
        rows.append({
            "unit": u, "name_before": old[u], "name_th": r["name_th"], "definition_th": r["definition_th"],
            "n_items": len(U[u]), "n_independent_sources": indep,
            "occupations_of_items": "|".join("%s:%d" % (o, c[o]) for o in ["core"] + OCC + ["unassigned"] if c[o]),
            "core_items": c["core"], "place_by_rule": rule, "rule": basis, "r4": r4,
            "place_recommended": rec, "differs_from_rule": "yes" if rec != rule else "no",
            "place_reason_th": r["place_reason_th"],
        })
    for r in rows:
        if r["differs_from_rule"] == "yes" and not r["place_reason_th"]:
            sys.exit("no reason for a placement that differs from the rule: " + r["unit"])
    dest = os.path.join(st.OUT, "names-placement-check.csv")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    by_place = collections.OrderedDict()
    order = ["core", "1|4", "4", "4|5", "2|5|6", "2", "1|2", "2|6", "6"]
    for p in order + sorted({r["place_recommended"] for r in rows} - set(order)):
        sel = sorted((r for r in rows if r["place_recommended"] == p), key=lambda r: -r["n_items"])
        if sel:
            by_place[p] = sel
    core = by_place.get("core", [])
    L = []
    w = L.append
    w("# ใบทบทวนชื่อ คำนิยาม และการจัดลงแกนร่วมกับอาชีพ (%d ทักษะ)" % len(rows))
    w("")
    w("สร้างด้วย `tools/names_sheet.py` จาก `structure-names-draft.csv` และโครงสร้างปัจจุบัน")
    w("")
    w("**ทุกชื่อ คำนิยาม และคำแนะนำการจัดลงเป็นร่างของ Claude** เขียนจากชื่อและคำอธิบายของรายการต้นทางในแต่ละทักษะ ยังไม่ใช่ข้อความ K/S/A (ขั้นที่ 7)")
    w("")
    w("## วิธีตอบ")
    w("")
    w("พิมพ์ในแชตครั้งเดียว เช่น \"ตามที่ร่าง\" หรือ \"ตามที่ร่าง ยกเว้น ทักษะ 25 ให้เป็นแกนร่วม และทักษะ 7 เปลี่ยนชื่อเป็น ...\" เลขทักษะคือเลขในคอลัมน์แรก")
    w("")
    w("## สรุปการจัดลงที่แนะนำ")
    w("")
    w("| กลุ่ม | จำนวนทักษะ |")
    w("|---|---|")
    for p, sel in by_place.items():
        w("| %s | %d |" % (place_th(p), len(sel)))
    w("")
    w("ต่ออาชีพ (แกนร่วมใช้กับทุกอาชีพ):")
    w("")
    w("| อาชีพ | แกนร่วม | ทักษะเฉพาะหรือใช้ร่วมกับบางอาชีพ | รวม |")
    w("|---|---|---|---|")
    for o in OCC:
        n = sum(1 for r in rows if o in r["place_recommended"].split("|"))
        w("| %s | %d | %d | %d |" % (OCC_TH[o], len(core), n, len(core) + n))
    w("")
    num = {}
    k = 0
    for p, sel in by_place.items():
        w("## %s (%d ทักษะ)" % (place_th(p), len(sel)))
        w("")
        w("| # | ชื่อที่เสนอ | คำนิยาม | รายการ | แหล่งอิสระ | ชื่อเดิม (ถ้าเปลี่ยน) |")
        w("|---|---|---|---|---|---|")
        for r in sel:
            k += 1
            num[r["unit"]] = k
            w("| %d | **%s** (%s) | %s | %d | %d | %s |" % (
                k, r["name_th"], r["unit"], r["definition_th"], r["n_items"], r["n_independent_sources"],
                r["name_before"] if r["name_before"] != r["name_th"] else ""))
        w("")
    diff = [r for r in rows if r["differs_from_rule"] == "yes"]
    w("## จุดที่คำแนะนำต่างจากกฎที่เขียนไว้ (%d ทักษะ)" % len(diff))
    w("")
    w("กฎ R1 ถึง R4 อยู่ใน `04-proposals.md`: R1 มีรายการจากแหล่งแกนร่วมอย่างน้อยหนึ่งรายการ → แกนร่วม; R2 ไม่มีรายการแกนร่วมแต่มีรายการจาก 3 อาชีพขึ้นไป → อยู่ใต้อาชีพเหล่านั้นและเสนอให้พิจารณาเป็นแกนร่วม; R3 นอกนั้น → ตามอาชีพของแหล่ง; R4 ทักษะที่มีรายการของนักการศึกษา ไม่มีของนักวิชาการศึกษา และไม่ผูกกับการสอน → เสนอให้นักวิชาการศึกษาด้วย")
    w("")
    w("| # | ทักษะ | อาชีพของรายการ | ตามกฎ | คำแนะนำ | เหตุผลของ Claude |")
    w("|---|---|---|---|---|---|")
    for r in diff:
        occ = ", ".join("%s %s" % (OCC_TH[x.split(":")[0]], x.split(":")[1]) for x in r["occupations_of_items"].split("|"))
        w("| %d | %s (%s) | %s | %s (%s) | %s | %s |" % (
            num[r["unit"]], r["name_th"], r["unit"], occ, place_th(r["place_by_rule"]), r["rule"],
            place_th(r["place_recommended"]), r["place_reason_th"]))
    w("")
    allcore = [r for r in core if r["core_items"] == r["n_items"]]
    onecore = [r for r in rows if r["place_by_rule"] == "core" and r["core_items"] == 1 and r["n_items"] > 1]
    w("## ข้อควรรู้เรื่องแกนร่วม")
    w("")
    w("- แกนร่วมตามกฎ R1 อาศัยป้าย \"แกนร่วม\" ของแหล่ง ซึ่งหมายถึงแหล่งที่เขียนสำหรับผู้เรียนหรือผู้ใช้ทั่วไป (AILIT26, SAIL26, TPQI, UNESCO ผู้เรียน และส่วนผู้เรียนของ EDUCAUSE24) ไม่ได้แปลว่าแหล่งยืนยันว่าทุกอาชีพทางการศึกษาต้องมีทักษะนั้น")
    w("- ทักษะแกนร่วมที่ทุกรายการมาจากแหล่งแกนร่วม (ไม่มีรายการจากแหล่งของอาชีพทางการศึกษาเลย): %d ทักษะ (%s)" % (
        len(allcore), ", ".join("%d" % num[r["unit"]] for r in allcore)))
    w("- ทักษะที่กฎ R1 ให้เป็นแกนร่วมด้วยรายการแกนร่วมเพียง 1 รายการ: %d ทักษะ (%s)" % (
        len(onecore), ", ".join("%d %s" % (num[r["unit"]], "คำแนะนำ: " + place_th(r["place_recommended"])) for r in onecore)))
    w("")
    dp = [(i, u) for u in frame for i in U[u] if items[i]["framework_id"] == "DP24"]
    w("## อาชีพของ DP24")
    w("")
    w("DP24 ยังไม่ได้กำหนดอาชีพ รายการของ DP24 ที่อยู่ในกรอบมี %d ข้อ: %s" % (
        len(dp), "; ".join("%s ในทักษะ %d" % (i, num[u]) for i, u in dp)))
    w("")
    w("คำแนะนำของ Claude: กำหนดเป็นแกนร่วม เพราะ `sources.csv` ระบุผู้ใช้ของ DP24 ว่าเป็นผู้เรียน ครู และผู้บริหารระดับ PK-12 และทั้ง %d ข้ออยู่ในทักษะที่แนะนำเป็นแกนร่วมอยู่แล้ว การกำหนดนี้ไม่เปลี่ยนการจัดลงที่แนะนำของทักษะใด (ทักษะเรื่องข้อมูลจะเป็นแกนร่วมตามกฎ R1 แทนการเป็นข้อยกเว้น)" % len(dp))
    w("")
    sheet = os.path.join(DOCS, "stage-c-names-placement-sheet.md")
    with open(sheet, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print("units %d | rule: %s | recommended: %s | differs %d %s" % (
        len(rows), dict(collections.Counter(r["rule"] for r in rows)),
        {p: len(s) for p, s in by_place.items()}, len(diff), [r["unit"] for r in diff]))
    print("r4:", [(r["unit"], r["r4"]) for r in rows if r["r4"]])
    print("names changed:", sum(1 for r in rows if r["name_before"] != r["name_th"]))
    print("per occupation:", {o: sum(1 for r in rows if o in r["place_recommended"].split("|")) for o in OCC}, "| core", len(core))
    print("all-core units:", [r["unit"] for r in allcore], "| one core item:", [r["unit"] for r in onecore])
    print("DP24 in framework:", dp)
    for path in (dest, sheet, os.path.join(st.ROOT, "structure-names-draft.csv")):
        print(os.path.basename(path), "| sha256", hashlib.sha256(open(path, "rb").read()).hexdigest())


if __name__ == "__main__":
    main()
