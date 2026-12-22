#!/usr/bin/env python3
"""Proposal: merge five core skills into the core skills they overlap with.

    python3 -I tools/core_merge_proposal.py  -> core-merge-proposals.csv and
                                               docs/methodology/ai-educator/stage-g-core-merge-sheet.md

Follows the overlap analysis of 2026-12-16 (08-ksa-revision.md, section 15). For each of
the five skills: one target skill, and for every statement either `move` (goes to the
target unchanged) or `cut` (another statement, named here, already says it). The choices
are Claude's (claude-fable-5-2) reading; no model call. Nothing is applied: the owner
decides per proposal and per statement. Refuses to overwrite: the proposal is frozen once
the owner has been asked. Reads out/skills.csv and out/ksa-items.csv only.
"""
import collections
import csv
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "docs", "methodology", "ai-educator")
CSV = os.path.join(ROOT, "core-merge-proposals.csv")
SHEET = os.path.join(DOCS, "stage-g-core-merge-sheet.md")
ONE_SOURCE = {"UNESCO-T": "UNESCO-group", "UNESCO-S": "UNESCO-group", "INSAARD26": "UNESCO-group"}
KIND = {"K": "ความรู้", "S": "ทักษะ", "A": "ทัศนคติ"}

# proposal -> skill to be absorbed, target, why, definition proposed for the target (None = unchanged),
# note, and per statement: None = move, or the id of the statement that already says it
M = collections.OrderedDict([
    ("M1", {"from": "C030", "to": "C005",
            "why": "การจำแนกประเภทของ AI เป็นหัวข้อย่อยของความรู้พื้นฐาน: C005-K01 มี \"ประเภทของ AI\" และความต่างจากเทคโนโลยีเดิมอยู่แล้ว",
            "define": "อธิบายแนวคิดพื้นฐาน ศัพท์ ประเภท เทคโนโลยี และหลักการทำงานของ AI และ Generative AI รวมถึง machine learning ด้วยภาษาที่ถูกต้อง",
            "note": "",
            "st": {"K01": "C005-K01", "K02": None, "K03": "C005-K04", "S01": "C005-S02", "S02": None, "S03": "C005-S04", "A02": "C005-A03"}}),
    ("M2", {"from": "C022", "to": "C009",
            "why": "นิยามของ C009 ขึ้นต้นด้วย \"ตรวจและลดอคติของระบบ AI\" ทั้งสองทักษะอธิบายที่มาของอคติ ผลต่อกลุ่มคน และแนวทางลด",
            "define": None, "note": "",
            "st": {"K01": None, "K03": None, "S01": "C002a-S01", "S02": None, "S03": "C009-S02", "A01": "C009-A02", "A02": None}}),
    ("M3", {"from": "C034", "to": "C001",
            "why": "ความเสี่ยงที่ C034 จัดการ (ความเป็นส่วนตัว ความซื่อตรงทางวิชาการ) เป็นเรื่องเดียวกับที่ C001 ให้ปฏิบัติ; C001-S03 มีการประเมินความเสี่ยงอยู่แล้ว",
            "define": "ใช้ AI โดยยึดหลักจริยธรรม คุ้มครองข้อมูลส่วนบุคคลและความปลอดภัย เคารพลิขสิทธิ์และความซื่อตรงทางวิชาการ ประเมินและลดความเสี่ยงตามกรอบธรรมาภิบาล ปฏิบัติตามกฎหมายและมาตรฐานที่เกี่ยวข้อง และร่วมกำหนดนโยบายและกติกาการใช้ AI ของตนเอง ชั้นเรียน หรือองค์กร",
            "note": "ทางเลือก: ข้อที่ว่าด้วยกรอบธรรมาภิบาล (K03) เข้ากับ C033 ความเข้าใจนโยบายและธรรมาภิบาลด้าน AI ได้เช่นกัน ใบนี้เสนอปลายทางเดียวเพื่อให้รายการต้นทางของทักษะอยู่ด้วยกัน",
            "st": {"K01": "C001-K02", "K02": None, "K03": None, "S01": "C001-S03", "S02": "C001-S01", "S03": None, "A01": "C001-A02", "A02": "C001-A03"}}),
    ("M4", {"from": "C032", "to": "C003a",
            "why": "ทั้งสองทักษะคือการนำเครื่องมือ AI ไปใช้ให้เหมาะกับงานและบริบท: C032-S01 กับ C003a-S01 และ C032-K02 กับ C003a-K01 พูดเรื่องเดียวกัน",
            "define": "รู้ว่า AI ถูกใช้ในงานและบริบทใด เลือกเครื่องมือ AI ที่เหมาะกับงานและบริบท เขียนคำสั่ง (prompt) และปรับผลลัพธ์ และนำไปใช้ในงานของตน เช่น งานเอกสาร การค้นข้อมูล การนำเสนอ และการเตรียมการสอน",
            "note": "ข้อนี้กลับคำตัดสินเดิม: ในขั้นที่ 6 (ลำดับ 27) เจ้าของงานตอบ \"คงแยกเป็นสองทักษะ\" สำหรับ C003a กับ C032 ตอนนั้นถามในระดับรายการต้นทาง ยังไม่มีข้อความ K/S/A; C032-S03 ที่เสนอให้ย้าย ใกล้กับ C004b-S02 ในทักษะการปรับแต่งและพัฒนาเครื่องมือ AI",
            "st": {"K01": None, "K02": "C003a-K01", "K03": None, "S01": "C003a-S01", "S02": "C002a-S01", "S03": None, "A01": "C003a-A01", "A02": None}}),
    ("M5", {"from": "C007a", "to": "C002a",
            "why": "นิยามของ C002a รวมการตรวจ \"ผลลัพธ์และเครื่องมือ AI\" เทียบกับเกณฑ์อยู่แล้ว: C007a-S02 กับ C002a-S02 เป็นการประเมินเครื่องมือตามเกณฑ์ทั้งคู่",
            "define": "ตรวจความถูกต้อง ความน่าเชื่อถือ และความเหมาะสมของผลลัพธ์และเครื่องมือ AI เทียบกับแหล่งที่เชื่อถือได้และเกณฑ์ของงาน เปรียบเทียบและคัดเลือกเครื่องมือตามผลการประเมิน แล้วตัดสินว่าจะใช้ แก้ไข หรือไม่ใช้ โดยรับผิดชอบต่อผลที่นำไปใช้",
            "note": "ข้อนี้ชัดน้อยที่สุดในห้าข้อ: C007a มีแหล่งอิสระ 5 แหล่ง มากที่สุดในห้าทักษะ และเนื้อหาซ้อนกระจายอยู่สี่ทักษะ (C002a, C003a, C023, C030); ทางเลือก: รวมเข้า C003a การเลือกและใช้เครื่องมือ AI ในงาน หรือคงแยกไว้; ถ้ารับ ชื่อ C002a อาจควรเป็น \"การตรวจสอบและประเมินผลลัพธ์และเครื่องมือ AI\" ซึ่งใบนี้ไม่ได้เสนอ",
            "st": {"K01": "C003a-K04", "K02": None, "K03": "C045-K01", "S01": None, "S02": "C002a-S02", "S03": None, "A01": "C003a-A01"}}),
])


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def indep(sources):
    return {ONE_SOURCE.get(s, s) for s in sources if s}


def main():
    if os.path.exists(CSV):
        sys.exit("core-merge-proposals.csv exists: the proposal is frozen once the owner has been asked")
    skills = {s["unit"]: s for s in read(os.path.join(ROOT, "out", "skills.csv"))}
    ksa = read(os.path.join(ROOT, "out", "ksa-items.csv"))
    by_id = {r["ksa_id"]: r for r in ksa}
    by_unit = collections.defaultdict(list)
    for r in ksa:
        by_unit[r["unit"]].append(r)
    rows, summary = [], []
    gone = {m["from"] for m in M.values()}
    for key, m in M.items():
        src, tgt = skills[m["from"]], skills[m["to"]]
        if src["place"] != "core" or tgt["place"] != "core" or m["to"] in gone:
            sys.exit("%s: both skills must be core skills and the target must stay" % key)
        sts = by_unit[m["from"]]
        if {r["ksa_id"].split("-")[1] for r in sts} != set(m["st"]):
            sys.exit("%s: the list does not cover the statements of %s" % (key, m["from"]))
        moved_items = set()
        for r in sts:
            twin = m["st"][r["ksa_id"].split("-")[1]]
            if twin:
                if twin not in by_id or by_id[twin]["unit"] in gone:
                    sys.exit("%s: %s is not a statement that stays" % (key, twin))
            else:
                moved_items |= set(r["source_items"].split("|"))
            rows.append({"proposal": key, "from_unit": m["from"], "to_unit": m["to"], "ksa_id": r["ksa_id"], "kind": r["kind"],
                         "inferred": r["inferred"], "text_th": r["text_th"], "source_items": r["source_items"],
                         "action": "cut" if twin else "move", "same_as": twin or "", "same_as_text_th": by_id[twin]["text_th"] if twin else "",
                         "same_as_in_target": ("yes" if by_id[twin]["unit"] == m["to"] else "no") if twin else "",
                         "proposed_by": "claude-fable-5-2", "proposed_at": "2026-12-16"})
        left = set(src["items"].split("|")) - moved_items
        if left:
            sys.exit("%s: source items that no moved statement cites: %s" % (key, sorted(left)))
        mine = [r for r in rows if r["proposal"] == key]
        mv = [r for r in mine if r["action"] == "move"]
        summary.append({"key": key, "m": m, "src": src, "tgt": tgt, "rows": mine, "moved": len(mv), "cut": len(mine) - len(mv),
                        "tgt_now": len(by_unit[m["to"]]),
                        "items_after": len(set(tgt["items"].split("|")) | set(src["items"].split("|"))),
                        "indep_after": len(indep(tgt["sources"].split("|")) | indep(src["sources"].split("|")))})
    if len({s["m"]["to"] for s in summary}) != len(summary):
        sys.exit("two proposals share a target: the numbers per target would be wrong")
    with open(CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    core_skills = sum(1 for s in skills.values() if s["place"] == "core")
    core_st = sum(1 for r in ksa if skills[r["unit"]]["place"] == "core")
    cut_all = sum(s["cut"] for s in summary)
    kinds = collections.Counter(r["kind"] for r in rows if r["action"] == "cut")
    L = ["# ใบเสนอการรวมทักษะแกนร่วมที่ความหมายซ้อนกัน", "",
         "สร้างด้วย `tools/core_merge_proposal.py` เมื่อ 2026-12-16 ต่อจากการวิเคราะห์ความซ้ำซ้อนของทักษะแกนร่วม (`08-ksa-revision.md` ข้อ 15) "
         "ข้อเสนอทั้งหมดเป็นการอ่านของ Claude ยังไม่ได้นำไปใช้ และไม่มีผู้อ่านคนที่สองยืนยัน", "",
         "**แต่ละข้อเสนอทำอะไร:** ทักษะหนึ่งถูกรวมเข้าอีกทักษะหนึ่ง รายการต้นทางทั้งหมดของทักษะที่ถูกรวมย้ายตามไป ไม่มีรายการต้นทางใดถูกตัด "
         "ข้อความ K/S/A แต่ละข้อมีข้อเสนอหนึ่งในสองแบบ: **ย้าย** (ไปอยู่ในทักษะปลายทางด้วยถ้อยคำเดิม) หรือ **ตัด** (มีข้อความอื่นพูดเรื่องเดียวกันอยู่แล้ว ระบุไว้ในแถว) "
         "ข้อที่ตัดจะเก็บไว้ในบันทึกการปรับพร้อมเหตุผล ไม่ลบทิ้ง", "",
         "**วิธีตอบ:** \"ตามที่เสนอ\" หรือระบุข้อที่เห็นต่าง เช่น \"รับ M1 M2 M3 ไม่รับ M4; M5 ให้รวมเข้า C003a; M2 ข้อ C022-S01 ให้ย้าย ไม่ตัด\"", "",
         "## สรุป", "",
         "| ข้อ | ทักษะที่ถูกรวม | รวมเข้า | ข้อความ: ย้าย / ตัด | ข้อความของทักษะปลายทาง | รายการต้นทางของปลายทาง | แหล่งอิสระของปลายทาง |",
         "|---|---|---|---|---|---|---|"]
    for s in summary:
        L.append("| %s | %s %s | %s %s | %d / %d | %d → %d | %s → %d | %s → %d |" % (
            s["key"], s["m"]["from"], s["src"]["name_th"], s["m"]["to"], s["tgt"]["name_th"], s["moved"], s["cut"],
            s["tgt_now"], s["tgt_now"] + s["moved"], s["tgt"]["n_items"], s["items_after"],
            s["tgt"]["n_independent_sources"], s["indep_after"]))
    L += ["", "**ถ้ารับทั้งห้าข้อ:** ทักษะแกนร่วม %d → %d ทักษะ; ทักษะทั้งกรอบ %d → %d; ข้อความของแกนร่วม %d → %d ข้อ (ตัด %d: ความรู้ %d ทักษะ %d ทัศนคติ %d); "
          "ข้อความทั้งกรอบ %d → %d ข้อ ทุกอาชีพได้รับผลเท่ากันเพราะแกนร่วมใช้ร่วมกัน การจัดให้อาชีพของทักษะเฉพาะไม่เปลี่ยน" % (
              core_skills, core_skills - len(summary), len(skills), len(skills) - len(summary), core_st, core_st - cut_all, cut_all,
              kinds["K"], kinds["S"], kinds["A"], len(ksa), len(ksa) - cut_all),
          "", "**สิ่งที่ต้องทำตามมาถ้ารับ:** บันทึกคำตัดสินรวมและนิยามใหม่ สร้างข้อมูลและเอกสารแสดงผลใหม่ ร่างแบบประเมินของผู้เชี่ยวชาญ 6 ไฟล์ต้องสร้างใหม่ก่อนส่ง "
          "ตัวเลขในรายงานคุณภาพ (ขั้นที่ 8) ต้องคำนวณใหม่", ""]
    for s in summary:
        m = s["m"]
        L += ["", "## %s: รวม %s เข้า %s" % (s["key"], s["src"]["name_th"], s["tgt"]["name_th"]), "",
              "- **ทักษะที่ถูกรวม:** %s %s (รายการต้นทาง %s จากแหล่งอิสระ %s; ข้อความ %d ข้อ)" % (
                  m["from"], s["src"]["name_th"], s["src"]["n_items"], s["src"]["n_independent_sources"], len(s["rows"])),
              "- **รวมเข้า:** %s %s (รายการต้นทาง %s จากแหล่งอิสระ %s; ข้อความ %d ข้อ)" % (
                  m["to"], s["tgt"]["name_th"], s["tgt"]["n_items"], s["tgt"]["n_independent_sources"], s["tgt_now"]),
              "- **เหตุผล:** %s" % m["why"]]
        if m["define"]:
            L += ["- **นิยามของทักษะปลายทางตอนนี้:** %s" % s["tgt"]["definition_th"], "- **นิยามที่เสนอหลังรวม:** %s" % m["define"]]
        else:
            L.append("- **นิยามของทักษะปลายทาง:** ไม่เปลี่ยน (%s)" % s["tgt"]["definition_th"])
        if m["note"]:
            L.append("- **ข้อที่ควรรู้:** %s" % m["note"])
        L += ["", "| ข้อความ | ประเภท | ข้อความของทักษะที่ถูกรวม | ข้อเสนอ | ข้อความที่พูดเรื่องเดียวกันอยู่แล้ว |", "|---|---|---|---|---|"]
        for r in s["rows"]:
            if r["action"] == "move":
                act, twin = "**ย้าย**", "-"
            else:
                act = "ตัด"
                twin = "%s%s: %s" % (r["same_as"], "" if r["same_as_in_target"] == "yes" else " (อยู่ในทักษะอื่น ไม่ใช่ปลายทาง)", r["same_as_text_th"])
            L.append("| %s | %s%s | %s | %s | %s |" % (r["ksa_id"], KIND[r["kind"]], " (อนุมาน)" if r["inferred"] == "yes" else "", r["text_th"], act, twin))
    L.append("")
    with open(SHEET, "w", encoding="utf-8") as f:
        f.write("\n".join(L))

    print("proposals %d | statements of the five skills %d | move %d | cut %d %s" % (
        len(summary), len(rows), len(rows) - cut_all, cut_all, dict(kinds)))
    print("cut statements whose twin is outside the target: %s" % [r["ksa_id"] for r in rows if r["same_as_in_target"] == "no"])
    print("cut statements that are inferred: %d | moved statements that are inferred: %d" % (
        sum(1 for r in rows if r["action"] == "cut" and r["inferred"] == "yes"), sum(1 for r in rows if r["action"] == "move" and r["inferred"] == "yes")))
    for s in summary:
        print("%s %s -> %s | move %d cut %d | target statements %d -> %d | items %s -> %d | independent sources %s -> %d" % (
            s["key"], s["m"]["from"], s["m"]["to"], s["moved"], s["cut"], s["tgt_now"], s["tgt_now"] + s["moved"],
            s["tgt"]["n_items"], s["items_after"], s["tgt"]["n_independent_sources"], s["indep_after"]))
    print("if all accepted: core skills %d -> %d | core statements %d -> %d | all statements %d -> %d" % (
        core_skills, core_skills - len(summary), core_st, core_st - cut_all, len(ksa), len(ksa) - cut_all))
    for p in (CSV, SHEET):
        print("wrote %s | sha256 %s" % (os.path.basename(p), sha(p)))


if __name__ == "__main__":
    main()
