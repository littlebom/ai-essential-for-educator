#!/usr/bin/env python3
"""Step 9, before the experts: the sheet of flagged statements for the owner's own read.

    python3 -I tools/ksa_read_sheet.py   -> ksa-flagged-review.csv and
                                            docs/methodology/ai-educator/stage-e-flagged-reading-sheet.md

A statement is flagged when it is inferred (the source does not state it), or Claude
wrote or rewrote it, or it is a knowledge statement with the same content as a skill
statement of its skill (mirror_of). The recommendation on each row is Claude's
(claude-fable-5-2, 2026-12-16), from reading each inferred statement beside the gloss
of the source items it cites; the owner decides. Refuses to overwrite: the sheet is
frozen once the owner has been asked. Changes nothing in out/.
"""
import collections
import csv
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
DOCS = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "docs", "methodology", "ai-educator")
CSV = os.path.join(ROOT, "ksa-flagged-review.csv")
SHEET = os.path.join(DOCS, "stage-e-flagged-reading-sheet.md")
KIND_TH = {"K": "ความรู้", "S": "ทักษะ", "A": "ทัศนคติ"}

# Claude's recommendation where it is not "keep"
CUT = {
    "C030-A01": "รายการต้นทางพูดถึงการแยก AI ออกจากระบบที่ไม่ใช่ AI เท่านั้น ทัศนคติ \"ตรวจก่อนเชื่อถือว่าระบบเป็น AI หรือไม่\" เป็นสิ่งที่โมเดลเติมเอง; ทักษะยังเหลือทัศนคติ C030-A02",
    "C109-A02": "ข้อความของแหล่ง (TGAIC25-003) พูดถึงการสอนการรู้ดิจิทัลและช่วยผู้เรียนพัฒนาทักษะ ไม่ได้พูดถึงการสร้าง \"ทัศนคติที่ดี\" ต่อ Generative AI ซึ่งเป็นการตัดสินคุณค่าที่โมเดลเติมเอง; ทักษะยังเหลือทัศนคติ C109-A01",
}


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def cell(t):
    return t.replace("|", "/").replace("\n", " ")


def main():
    if os.path.exists(CSV):
        sys.exit("ksa-flagged-review.csv exists: the sheet is frozen once the owner has been asked")
    rows = read(os.path.join(OUT, "ksa-items.csv"))
    skills = {r["unit"]: r for r in read(os.path.join(OUT, "skills.csv"))}
    items = {r["item_id"]: r for r in read(os.path.join(ROOT, "items.csv"))}
    flagged, n = [], 0
    for r in rows:
        f = []
        if r["revision"] == "rewritten":
            f.append("Claude เขียนใหม่")
        if r["revision"] == "added":
            f.append("Claude เพิ่ม")
        if r["inferred"] == "yes":
            f.append("อนุมาน")
        if r["mirror_of"]:
            f.append("เนื้อหาเดียวกับ " + r["mirror_of"].replace("|", ", "))
        if not f:
            continue
        n += 1
        kid = r["ksa_id"]
        flagged.append({"row": n, "ksa_id": kid, "unit": r["unit"], "kind": r["kind"], "flags": "; ".join(f),
                        "recommendation": "cut" if kid in CUT else "keep", "reason_th": CUT.get(kid, ""),
                        "recommended_by": "claude-fable-5-2", "recommended_at": "2026-12-16"})
    left = collections.Counter((r["unit"], r["kind"]) for r in rows if r["ksa_id"] not in CUT)
    cited = {i for r in rows if r["ksa_id"] not in CUT for i in r["source_items"].split("|")}
    lost = {i for k in CUT for r in rows if r["ksa_id"] == k for i in r["source_items"].split("|")} - cited
    empty = [(u, k) for u in skills for k in "KSA" if left[(u, k)] < 1]
    if lost or empty or set(CUT) - {x["ksa_id"] for x in flagged}:
        sys.exit("a recommended cut breaks a rule: items left uncited %s | kinds left empty %s" % (sorted(lost), empty))
    with open(CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(flagged[0].keys()))
        w.writeheader()
        w.writerows(flagged)
    by = {r["ksa_id"]: r for r in rows}
    c = collections.Counter()
    for x in flagged:
        for part in x["flags"].split("; "):
            c[part.split(" ")[0] if part.startswith("เนื้อหา") else part] += 1
    L = []
    w = L.append
    w("# ใบอ่านรายการ K/S/A ที่มีเครื่องหมาย ก่อนส่งผู้เชี่ยวชาญ")
    w("")
    w("สร้างด้วย `tools/ksa_read_sheet.py` เมื่อ 2026-12-16 จาก `out/ksa-items.csv` (ร่างฉบับแก้ 363 ข้อ) เจ้าของงานเลือกอ่านเฉพาะข้อที่มีเครื่องหมายก่อนส่งผู้เชี่ยวชาญ")
    w("")
    w("**วิธีตอบ:** ตอบว่า \"ตามที่แนะนำ\" ถ้าเห็นด้วยทุกแถว หรือระบุเฉพาะแถวที่เห็นต่าง เช่น \"ตามที่แนะนำ ยกเว้นแถว 12 ให้ตัด และแถว 40 แก้เป็น …\"")
    w("")
    w("| | จำนวน |")
    w("|---|---|")
    w("| ข้อในใบนี้ | %d จาก %d |" % (len(flagged), len(rows)))
    w("| อนุมาน (แหล่งไม่ได้เขียนไว้ตรง ๆ) | %d |" % sum(1 for x in flagged if "อนุมาน" in x["flags"]))
    w("| Claude เขียนใหม่ หรือเพิ่ม | %d |" % sum(1 for x in flagged if "Claude" in x["flags"]))
    w("| ข้อความรู้ที่มีเนื้อหาเดียวกับข้อทักษะในทักษะเดียวกัน | %d |" % sum(1 for x in flagged if "เนื้อหาเดียวกับ" in x["flags"]))
    w("| Claude แนะนำให้คงไว้ | %d |" % sum(1 for x in flagged if x["recommendation"] == "keep"))
    w("| Claude แนะนำให้ตัด | %d (แถว %s) |" % (len(CUT), ", ".join(str(x["row"]) for x in flagged if x["recommendation"] == "cut")))
    w("")
    w("คำแนะนำมาจากการอ่านของ Claude: ข้อที่อนุมานแต่ละข้ออ่านเทียบกับคำอธิบายย่อของรายการต้นทางที่ข้อนั้นอ้าง ข้อที่น่าสงสัย 4 ข้อเปิดดูข้อความของแหล่งที่เก็บไว้ (2 ข้อมีข้อความรองรับ, 2 ข้อไม่มี จึงแนะนำให้ตัด) "
      "ข้อที่ Claude เขียนเองและข้อความรู้ที่มีเนื้อหาเดียวกับข้อทักษะ เจ้าของงานรับไว้แล้วในใบเสนอแก้ (ข้อ P1 และแถว 1 ถึง 53) จึงแนะนำให้คงไว้")
    w("")
    w("คอลัมน์ \"รายการต้นทางบอกว่า\" เป็นคำอธิบายย่อภาษาอังกฤษที่ Claude เขียนตอนสกัด ไม่ใช่ข้อความของแหล่ง แสดงไม่เกินสองรายการต่อข้อ")
    w("")
    unit = None
    for x in flagged:
        r = by[x["ksa_id"]]
        if r["unit"] != unit:
            unit = r["unit"]
            s = skills[unit]
            w("")
            w("### %s (%s)" % (s["name_th"], unit))
            w("")
            w("| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |")
            w("|---|---|---|---|---|---|---|")
        src = r["source_items"].split("|")
        gl = "<br>".join("%s: %s" % (i, cell(items[i]["gloss_en"] or items[i]["name_en"])) for i in src[:2])
        if len(src) > 2:
            gl += "<br>(และอีก %d รายการ)" % (len(src) - 2)
        rec = "คงไว้" if x["recommendation"] == "keep" else "**ตัด**: " + x["reason_th"]
        w("| %d | %s | %s | %s<br>*%s* | %s | %s | %s |" % (
            x["row"], x["ksa_id"], KIND_TH[r["kind"]], cell(r["text_th"]), cell(r["text_en"]), x["flags"], gl, rec))
    w("")
    with open(SHEET, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print("flagged %d of %d | inferred %d | by Claude %d | mirror %d | recommended keep %d, cut %d" % (
        len(flagged), len(rows), sum(1 for x in flagged if "อนุมาน" in x["flags"]),
        sum(1 for x in flagged if "Claude" in x["flags"]), sum(1 for x in flagged if "เนื้อหาเดียวกับ" in x["flags"]),
        sum(1 for x in flagged if x["recommendation"] == "keep"), len(CUT)))
    print("skills with a flagged statement: %d" % len({x["unit"] for x in flagged}))
    for p in (CSV, SHEET):
        print("wrote %s | sha256 %s" % (os.path.basename(p), hashlib.sha256(open(p, "rb").read()).hexdigest()))


def apply(order):
    """after the owner's answer: remove the statements the frozen sheet marks cut, mark the rest as read"""
    if not order:
        sys.exit("apply needs the owner's words: apply --order \"...\"")
    src = os.path.join(OUT, "ksa-items.csv")
    rows = read(src)
    if "owner_read" in rows[0]:
        sys.exit("already applied")
    sheet = {r["ksa_id"]: r for r in read(CSV)}
    if {k for k, r in sheet.items() if r["recommendation"] == "cut"} != set(CUT):
        sys.exit("the cuts in this file differ from ksa-flagged-review.csv, which the owner saw")
    import shutil
    shutil.copyfile(src, os.path.join(OUT, "ksa-items-r1.csv"))
    out = []
    for r in rows:
        x = sheet.get(r["ksa_id"])
        if x and x["recommendation"] == "cut":
            continue
        r["owner_read"] = "2026-12-16" if x else ""
        out.append(r)
    with open(src, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(out)
    logp = os.path.join(OUT, "ksa-revision.csv")
    log = read(logp)
    by = {r["ksa_id"]: r for r in rows}
    with open(logp, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(log[0].keys()))
        for n, k in enumerate(sorted(CUT), len(log) + 1):
            w.writerow({"row": n, "group": "H (ใบอ่านข้อที่มีเครื่องหมาย แถว %s)" % sheet[k]["row"], "ksa_id": k, "action": "cut",
                        "before_th": by[k]["text_th"], "before_en": by[k]["text_en"], "before_source_items": by[k]["source_items"],
                        "after_th": "", "after_en": "", "after_source_items": "", "reason_th": CUT[k],
                        "drafted_by": "claude-fable-5-2", "decided_by": "owner", "owner_words": order, "decided_at": "2026-12-16"})
    print("wrote out/ksa-items.csv | statements %d | read by the owner's choice %d | sha256 %s" % (
        len(out), sum(1 for r in out if r["owner_read"]), hashlib.sha256(open(src, "rb").read()).hexdigest()))
    print("kept out/ksa-items-r1.csv (363 statements) | out/ksa-revision.csv rows %d" % len(read(logp)))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "apply":
        apply(sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == "--order" else "")
    else:
        main()
