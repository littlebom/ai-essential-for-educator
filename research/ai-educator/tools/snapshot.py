#!/usr/bin/env python3
"""Write a readable overview of the current structure for the owner.

    python3 -I tools/snapshot.py      -> out/structure-snapshot.md

Everything is derived from items.csv, sources.csv, structure-decisions.csv
(through structure.py) and structure-theme-proposals.csv. Run structure.py units first.

A unit is "in the framework" when it is not dropped and either has 2 or more items
or is a single item the owner decided to keep. Names, definitions and placement come
from the latest rename / define / place rows of the decision log when they exist.
"""
import collections
import csv
import hashlib
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import structure as st

OCC_TH = collections.OrderedDict([
    ("core", "แกนร่วม"), ("1", "นักวิชาการศึกษา"), ("2", "นักการศึกษา (รวมครูผู้สอน)"),
    ("4", "ผู้บริหารด้านการศึกษา"), ("5", "อาจารย์มหาวิทยาลัยสายการศึกษา"),
    ("6", "บัณฑิตครุศาสตร์/ศึกษาศาสตร์"), ("6;2", "บัณฑิตและนักการศึกษา"), ("unassigned", "ยังไม่กำหนดอาชีพ"),
])
OCC_SHORT = {"core": "แกนร่วม", "1": "นักวิชาการศึกษา", "2": "นักการศึกษา", "4": "ผู้บริหาร",
             "5": "อาจารย์", "6": "บัณฑิต", "6;2": "บัณฑิต+นักการศึกษา", "unassigned": "ยังไม่กำหนด"}


def read(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def cell(text):
    return text.replace("|", "/").replace("\n", " ")


def main():
    items, fam, props, names = st.tables()
    S = st.load()
    U, status = S["units"], S["status"]
    units = {r["unit"]: r for r in read(os.path.join(st.OUT, "structure-units.csv"))}
    all_items = read(os.path.join(st.ROOT, "items.csv"))
    sources = {r["id"]: r for r in read(os.path.join(st.ROOT, "sources.csv"))}
    decisions = read(os.path.join(st.ROOT, "structure-decisions.csv"))
    themes = read(os.path.join(st.ROOT, "structure-theme-proposals.csv"))
    ans_path = os.path.join(st.OUT, "theme-answers.csv")
    answers = {r["group"]: r for r in read(ans_path)} if os.path.exists(ans_path) else {}
    theme_name, pending = {}, {}
    for t in themes:
        a = answers.get(t["group"])
        if a and a["answer"] in ("accept", "accept_without"):
            if t["kind"] == "new_unit":
                theme_name[a["units_merged"].split(";")[0]] = t["working_name_th"]
        elif not a or a["answer"] == "skip":
            for u in t["units"].split(";"):
                pending[u] = t
    reason = {}
    for r in decisions:
        if r["decision"] in ("drop", "keep"):
            reason[r["target"]] = r
    in_units = {i for ids in U.values() for i in ids}
    frame = sorted((u for u in U if status[u] != "drop" and (len(U[u]) > 1 or status[u] == "keep")),
                   key=lambda u: (-len(U[u]), u))
    dropped = sorted(u for u in U if status[u] == "drop")
    waiting = sorted(u for u in U if u not in frame and u not in dropped)
    indep = {u: st.support(U[u], items, fam)[1] for u in U}
    frame_items = {i for u in frame for i in U[u]}
    used_fw = sorted({items[i]["framework_id"] for i in in_units})

    def occ_of(ids):
        c = collections.Counter(items[i]["occupation"] for i in ids)
        return ", ".join("%s %d" % (OCC_SHORT[o], c[o]) for o in OCC_TH if c[o])

    A = S["attr"]
    named = all(u in A["rename"] and u in A["define"] for u in frame)
    placed = all(u in A["place"] for u in frame)

    def place_of(u):
        return " + ".join(OCC_SHORT[x] for x in A["place"][u]["detail"].split("|")) if u in A["place"] else "ยังไม่จัด"

    def name_of(u):
        if u in A["rename"]:
            r = A["rename"][u]
            return r["detail"], "ชื่อตามคำตัดสินแถว %s (%s; ร่างโดย Claude)" % (r["seq"], r["decided_by"])
        if u in theme_name:
            return theme_name[u], "ชื่อชั่วคราวของ Claude"
        return units[u]["name_th"], "ชื่อจากโมเดล (%s)" % units[u]["name_by"]

    L = []
    w = L.append
    w("# ภาพรวมข้อมูล ณ ตอนนี้: AI Essential for Educator")
    w("")
    w("สร้างเมื่อ %s จาก `structure-decisions.csv` (%d แถว) ด้วย `tools/snapshot.py`" % (
        time.strftime("%Y-%m-%d %H:%M"), len(decisions)))
    w("")
    w("**สถานะ: โครงสร้างหลังขั้นที่ 6 (ทบทวนโครงสร้าง) ยังไม่มี K/S/A และยังไม่ผ่านผู้เชี่ยวชาญ**")
    w("")
    if named:
        w("- ชื่อและคำนิยามของทักษะเป็นร่างของ Claude ที่เจ้าของงานรับแล้ว คำนิยามบอกขอบเขตของทักษะ ไม่ใช่ข้อความ K/S/A")
    else:
        w("- ชื่อทักษะเป็นชื่อชั่วคราว (จากโมเดลหรือจาก Claude) ยังไม่ได้ทบทวนหลังการรวมและแยก")
    if placed:
        w("- จัดทักษะลงแกนร่วมและ 5 อาชีพแล้วตามคำตัดสินของเจ้าของงาน (คำแนะนำร่างโดย Claude) คอลัมน์ \"อาชีพของรายการ\" คืออาชีพของแหล่งต้นทาง")
    else:
        w("- ยังไม่ได้จัดทักษะลงแกนร่วมและ 5 อาชีพ ตัวเลขอาชีพด้านล่างคืออาชีพของรายการต้นทาง")
    for f, o in sorted(st.source_occupations().items()):
        w("- อาชีพของแหล่ง %s กำหนดเป็น %s ตามคำตัดสินของเจ้าของงาน (ใน `items.csv` ยังเป็น unassigned)" % (f, OCC_SHORT[o]))
    w("- ยังไม่มีข้อความ K/S/A ของแต่ละทักษะ (ขั้นที่ 7 ซึ่งต้องมีคำสั่งรันจากเจ้าของงาน)")
    w("")
    w("## ตัวเลขรวม")
    w("")
    w("| | จำนวน |")
    w("|---|---|")
    w("| แหล่ง (กรอบสมรรถนะ) ที่มีรายการในโครงสร้าง | %d |" % len(used_fw))
    w("| รายการที่สกัดได้ใน `items.csv` | %d |" % len(all_items))
    w("| รายการที่อยู่ในโครงสร้าง | %d |" % len(in_units))
    w("| ทักษะในกรอบ | %d |" % len(frame))
    w("| ทักษะในกรอบที่มีแหล่งอิสระตั้งแต่ 2 แหล่ง | %d |" % sum(1 for u in frame if indep[u] >= 2))
    w("| ทักษะในกรอบที่มีแหล่งอิสระเดียว (คงไว้โดยมีเหตุผล หรือยังรอตัดสิน) | %d |" % sum(1 for u in frame if indep[u] < 2))
    w("| รายการที่อยู่ในทักษะของกรอบ | %d |" % len(frame_items))
    w("| รายการที่ไม่รับเข้ากรอบ (เก็บไว้พร้อมเหตุผล) | %d |" % sum(len(U[u]) for u in dropped))
    w("| รายการเดี่ยวที่ยังไม่ได้ตัดสิน | %d |" % len(waiting))
    w("")
    w("รายการแยกตามอาชีพของแหล่ง:")
    w("")
    w("| อาชีพ | รายการในโครงสร้าง | อยู่ในทักษะของกรอบ | ไม่รับหรือยังไม่ตัดสิน |")
    w("|---|---|---|---|")
    for o, th in OCC_TH.items():
        ids = [i for i in in_units if items[i]["occupation"] == o]
        if ids:
            n = sum(1 for i in ids if i in frame_items)
            w("| %s | %d | %d | %d |" % (th, len(ids), n, len(ids) - n))
    w("")
    if placed:
        w("## การจัดลงแกนร่วมและอาชีพ")
        w("")
        w("| จัดลง | จำนวนทักษะ | รายการต้นทาง |")
        w("|---|---|---|")
        groups = collections.OrderedDict()
        for u in sorted(frame, key=lambda u: (A["place"][u]["detail"] != "core", A["place"][u]["detail"])):
            groups.setdefault(place_of(u), []).append(u)
        for p, us in groups.items():
            w("| %s | %d | %d |" % (p, len(us), sum(len(U[u]) for u in us)))
        w("")
        ncore = sum(1 for u in frame if A["place"][u]["detail"] == "core")
        w("| อาชีพ | แกนร่วม | ทักษะนอกแกนร่วม | รวม |")
        w("|---|---|---|---|")
        for o in ("1", "2", "4", "5", "6"):
            n = sum(1 for u in frame if o in A["place"][u]["detail"].split("|"))
            w("| %s | %d | %d | %d |" % (OCC_TH[o], ncore, n, ncore + n))
        w("")
    w("## ทักษะในกรอบ (%d ทักษะ)" % len(frame))
    w("")
    w("แหล่งอิสระ: INSAARD26, UNESCO-T และ UNESCO-S นับเป็นแหล่งเดียว")
    w("")
    w("| # | รหัส | ชื่อ | จัดลง | รายการ | แหล่งอิสระ | อาชีพของรายการ |")
    w("|---|---|---|---|---|---|---|")
    for k, u in enumerate(frame, 1):
        w("| %d | %s | %s | %s | %d | %d | %s |" % (k, u, name_of(u)[0], place_of(u), len(U[u]), indep[u], occ_of(U[u])))
    w("")
    w("## รายการในแต่ละทักษะ")
    w("")
    for k, u in enumerate(frame, 1):
        nm, by = name_of(u)
        w("### %d. %s (%s)" % (k, nm, u))
        w("")
        extra = ""
        if u in reason and reason[u]["decision"] == "keep":
            extra = " | คงไว้: " + cell(reason[u]["comment"])
        if u in A["define"]:
            w("**คำนิยาม:** " + cell(A["define"][u]["detail"]))
            w("")
        if u in A["place"]:
            w("**จัดลง:** %s (%s)" % (place_of(u), cell(A["place"][u]["comment"])))
            w("")
        w("%d รายการ | แหล่งอิสระ %d | %s | ประกอบจาก %s%s" % (len(U[u]), indep[u], by, units[u]["made_of"], extra))
        w("")
        w("| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |")
        w("|---|---|---|---|---|")
        for i in U[u]:
            r = items[i]
            w("| %s | %s | %s | %s | %s |" % (i, r["framework_id"], OCC_SHORT[r["occupation"]],
                                          cell(r["name_en"] or r["name_orig"]), cell(r["gloss_en"])))
        w("")
    if waiting:
        w("## รายการเดี่ยวที่ยังไม่ได้ตัดสิน (%d ข้อ)" % len(waiting))
        w("")
        w("| รายการ | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) | ข้อเสนอที่ยังไม่ได้ถาม |")
        w("|---|---|---|---|---|")
        for u in waiting:
            r = items[U[u][0]]
            t = pending.get(u)
            prop = ""
            if t:
                prop = ("ทักษะใหม่: " + t["working_name_th"]) if t["kind"] == "new_unit" else ("เข้า " + t["destination"])
            w("| %s | %s | %s | %s | %s |" % (r["item_id"], OCC_SHORT[r["occupation"]],
                                          cell(r["name_en"] or r["name_orig"]), cell(r["gloss_en"]), prop))
        w("")
    w("## รายการที่ไม่รับเข้ากรอบ (%d ข้อ)" % sum(len(U[u]) for u in dropped))
    w("")
    w("เก็บไว้ในไฟล์พร้อมเหตุผล ไม่ถูกลบ เจ้าของงานเปลี่ยนคำตัดสินได้")
    w("")
    w("| รายการ | แหล่ง | อาชีพ | ชื่อ | เหตุผล |")
    w("|---|---|---|---|---|")
    for o in OCC_TH:
        for u in dropped:
            for i in U[u]:
                r = items[i]
                if r["occupation"] == o:
                    w("| %s | %s | %s | %s | %s |" % (i, r["framework_id"], OCC_SHORT[o], cell(r["name_en"] or r["name_orig"]),
                                                  cell(reason[u]["comment"]) if u in reason else ""))
    w("")
    w("## แหล่งที่ใช้ (%d แหล่ง)" % len(used_fw))
    w("")
    w("| รหัส | ชื่อ | ปี | รายการในโครงสร้าง | อยู่ในทักษะของกรอบ |")
    w("|---|---|---|---|---|")
    cnt = collections.Counter(items[i]["framework_id"] for i in in_units)
    cin = collections.Counter(items[i]["framework_id"] for i in frame_items)
    for f in used_fw:
        s = sources.get(f, {})
        w("| %s | %s | %s | %d | %d |" % (f, cell(s.get("title", "")), s.get("year", ""), cnt[f], cin[f]))
    w("")
    dest = os.path.join(st.OUT, "structure-snapshot.md")
    with open(dest, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print("in framework %d | two or more independent sources %d | one source %d | items in %d | dropped %d | waiting %d" % (
        len(frame), sum(1 for u in frame if indep[u] >= 2), sum(1 for u in frame if indep[u] < 2),
        len(frame_items), sum(len(U[u]) for u in dropped), len(waiting)))
    print("wrote out/structure-snapshot.md | lines", len(L), "| sha256", hashlib.sha256(open(dest, "rb").read()).hexdigest())


if __name__ == "__main__":
    main()
