#!/usr/bin/env python3
"""Proposal: six pairs of skills that sit close together inside one occupation.

    python3 -I tools/occ_merge_proposal.py  -> occupation-merge-proposals.csv and
                                              docs/methodology/ai-educator/stage-h-occupation-merge-sheet.md

Follows the analysis of 2026-12-16 (08-ksa-revision.md, section 18). For each pair: the
skill that would be absorbed, the target, Claude's recommendation (`merge` or `keep`: keep
the two skills apart, change nothing), and the merge plan per statement, shown for every
pair so the owner can overrule a `keep`: `move` (goes to the target unchanged) or `cut`
(another statement, named here, already says it). The choices are Claude's
(claude-fable-5-2) reading; no model call. Nothing is applied. Refuses to overwrite: the
proposal is frozen once the owner has been asked. Reads out/skills.csv and out/ksa-items.csv.
"""
import collections
import csv
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "docs", "methodology", "ai-educator")
CSV = os.path.join(ROOT, "occupation-merge-proposals.csv")
SHEET = os.path.join(DOCS, "stage-h-occupation-merge-sheet.md")
ONE_SOURCE = {"UNESCO-T": "UNESCO-group", "UNESCO-S": "UNESCO-group", "INSAARD26": "UNESCO-group"}
KIND = {"K": "ความรู้", "S": "ทักษะ", "A": "ทัศนคติ"}
OCC = collections.OrderedDict([("1", "นักวิชาการศึกษา"), ("2", "นักการศึกษา (รวมครูผู้สอน)"), ("4", "ผู้บริหารด้านการศึกษา"),
                               ("5", "อาจารย์มหาวิทยาลัยสายการศึกษา"), ("6", "บัณฑิตครุศาสตร์/ศึกษาศาสตร์")])
REC_TH = {"merge": "รวม", "keep": "คงแยก ไม่เปลี่ยน"}

# proposal -> skill that would be absorbed, target, recommendation, reason for the recommendation,
# name and definition proposed for the target if merged (None = unchanged), note, and per
# statement: None = move, or the id of the statement that already says it
M = collections.OrderedDict([
    ("N1", {"from": "C086", "to": "C085", "rec": "merge",
            "why": "ทั้งสองทักษะมาจากแหล่งชุดเดียวกัน (GHAMRAWI25, UNESCO-CS22) และเป็นวิธีทำงานเดียวกัน: วางแผนยืดหยุ่น ทำเป็นรอบสั้น ทดสอบในขนาดเล็ก แล้วปรับและขยายผล (C085-S02, S03 กับ C086-K02, S01)",
            "name": "การนำ AI มาใช้อย่างยืดหยุ่นและนำร่องก่อนขยายผล",
            "define": "วางแผนที่ยืดหยุ่น เริ่มด้วยโครงการนำร่องขนาดเล็ก ทดสอบในสถานการณ์จริงเป็นรอบสั้น เรียนรู้จากผล ปรับกลยุทธ์ได้เร็วเมื่อสถานการณ์เปลี่ยน แล้วจึงขยายสิ่งที่ได้ผล",
            "note": "ข้อความของสองทักษะเสริมกันมากกว่าซ้ำกัน จึงตัดได้ข้อเดียว ทักษะหลังรวมมี 16 ข้อจากรายการต้นทาง 6 รายการ; ข้อที่เสนอให้ตัด (C086-A02) มีข้อความคู่ที่ไม่แนบสนิท",
            "st": {"K01": None, "K02": None, "K03": None, "S01": None, "S02": None, "S03": None, "S04": None, "A01": None, "A02": "C085-A03"}}),
    ("N2", {"from": "C057", "to": "C056", "rec": "merge",
            "why": "ทั้งสองทักษะมาจากแหล่งชุดเดียวกัน (DEMATTHEWS26, GHAMRAWI25) นิยามของ C056 มี \"ที่สอดคล้องกับเป้าหมายของสถานศึกษาและชุมชน\" อยู่แล้ว: C056-K02 กับ C057-K02 และ C056-A03 กับ C057-A02 พูดเรื่องเดียวกัน",
            "name": "การกำหนดวิสัยทัศน์และทิศทางการใช้ AI ให้สอดคล้องกับเป้าหมายของสถานศึกษา",
            "define": "ร่วมกับผู้เกี่ยวข้องกำหนดวิสัยทัศน์และทิศทางการนำ AI มาใช้ และวางแผนและกำกับให้เครื่องมือและแนวปฏิบัติด้าน AI ทั้งด้านการสอนและการปฏิบัติการ สอดคล้องกับเป้าหมาย แผนพัฒนา และค่านิยมหลักของสถานศึกษา หน่วยงานต้นสังกัด และชุมชน",
            "note": "ข้อที่ตัดทั้งสองข้อและข้อความคู่ของมันเป็นข้ออนุมานทั้งหมด",
            "st": {"K01": None, "K02": "C056-K02", "S01": None, "S02": None, "A01": None, "A02": "C056-A03"}}),
    ("N3", {"from": "C008b", "to": "C018", "rec": "merge",
            "why": "ทั้งสองทักษะมาจากแหล่งชุดเดียวกัน (DEMATTHEWS26, EDUCAUSE24, GHAMRAWI25) และเป็นบทบาทเดียวกัน: ผลักดันและสนับสนุนให้คนในสถานศึกษาใช้ AI อย่างรับผิดชอบและได้ผล (C008b-S02 กับ C018-S03)",
            "name": "การส่งเสริมการใช้ AI และวัฒนธรรมนวัตกรรมในสถานศึกษา",
            "define": "อธิบายและสนับสนุนการใช้ AI ที่เป็นประโยชน์และมีความรับผิดชอบทั่วทั้งสถานศึกษา รวมถึงการเรียนรู้ที่ยึดผู้เรียนเป็นศูนย์กลาง และสร้างวัฒนธรรมองค์กรที่บุคลากรและผู้เรียนทดลอง ประเมิน และสะท้อนคิดเกี่ยวกับการใช้ AI และปรับปรุงอย่างต่อเนื่อง",
            "note": "ข้อ C008b-K02 เป็นข้อความรู้ที่คู่กับ C008b-S02 ซึ่งเสนอให้ตัด; หลังรวม ข้อทักษะที่คู่กับมันคือ C018-S03",
            "st": {"K01": None, "K02": None, "K03": None, "S01": None, "S02": "C018-S03", "S03": None, "A01": None}}),
    ("N4", {"from": "C036", "to": "C008a", "rec": "keep",
            "why": "C008a ใหญ่ที่สุดในกรอบอยู่แล้ว (รายการต้นทาง 28 รายการ) ถ้ารวมจะมีข้อความ 20 ข้อ; การวิเคราะห์ข้อมูลการเรียนรู้และการให้ข้อมูลป้อนกลับเป็นความสามารถที่ระบุแยกได้และมีแหล่งอิสระ 2 แหล่ง; ซ้ำกันจริงเพียงข้อเดียว (C036-S03 กับ C008a-S04)",
            "name": None,
            "define": "บูรณาการ AI เข้ากับการออกแบบรายวิชา การจัดกิจกรรมการเรียนรู้ การเรียนรู้รายบุคคล การวัดและประเมินผล และการวิเคราะห์ข้อมูลการเรียนรู้เพื่อให้ข้อมูลป้อนกลับและปรับการสอน เพื่อให้ผู้เรียนมีส่วนร่วมและบรรลุผลการเรียนรู้",
            "note": "ถ้ารวม เนื้อหาของ C036 จะไปถึงอาจารย์มหาวิทยาลัยและบัณฑิตด้วย เพราะ C008a อยู่ในสามอาชีพ; ถ้าคงแยก ข้อ C036-S03 กับ C008a-S04 ยังซ้อนกันอยู่ในอาชีพนักการศึกษา",
            "st": {"K01": None, "K02": None, "S01": None, "S02": None, "S03": "C008a-S04", "S04": None, "A01": None, "A02": None}}),
    ("N5", {"from": "C049", "to": "C016", "rec": "keep",
            "why": "ข้อความของ C049 เขียนในบริบทของผู้นำสถานศึกษา (ภาวะผู้นำ การตัดสินใจเชิงบริหาร) ถ้ารวมเข้าแกนร่วม ข้อความเหล่านี้จะใช้กับทุกอาชีพ; C049 มีแหล่งอิสระ 3 แหล่ง; ถ้ารวม ข้อที่ซ้ำกับปลายทางสองข้อ (S01, S03) ตัดไม่ได้เพราะแต่ละข้อเป็นข้อเดียวที่อ้างรายการต้นทางของตน",
            "name": None,
            "define": "ประเมินคุณภาพของข้อมูล วิเคราะห์และตีความข้อมูลอย่างมีวิจารณญาณ รวมถึงข้อมูลและผลวิเคราะห์ที่ได้จากเครื่องมือ AI และดิจิทัล ผสานกับข้อมูลเชิงบริบท และใช้เป็นหลักฐานประกอบการตัดสินใจ โดยคงวิจารณญาณและความรับผิดชอบของมนุษย์ต่อการตัดสินใจสุดท้าย",
            "note": "C049 ซ้อนกับแกนร่วมสองทักษะ (C016 และ C002b) ใบนี้ใช้ C016 เป็นปลายทางเพราะข้อทักษะทั้งสามข้อเป็นการใช้ผลวิเคราะห์ประกอบการตัดสินใจ; ถ้ารวม C049-S01 จะซ้ำกับ C016-S03 และ C049-S03 จะซ้ำกับ C016-A01 ภายในทักษะเดียวกัน; ข้อที่เสนอให้ตัดสองข้อมีข้อความคู่อยู่ใน C002b ไม่ใช่ปลายทาง",
            "st": {"K01": None, "K02": None, "K03": "C002b-K04", "S01": None, "S02": None, "S03": None, "A01": "C002b-A01"}}),
    ("N6", {"from": "C028", "to": "C013a", "rec": "merge",
            "why": "เนื้อหาของ C028 (ติดตามความรู้เรื่อง AI ผ่านการอบรม การอ่าน และชุมชนนักปฏิบัติ) ไม่เจาะจงบทบาทผู้บริหารหรืออาจารย์ และเป็นเรื่องเดียวกับการเรียนรู้ทางวิชาชีพต่อเนื่องใน C013a (C013a-A01 \"ให้ทันพัฒนาการของ AI\"; C013a-S03 ชุมชนวิชาชีพ)",
            "name": None,
            "define": "ติดตามความรู้ แนวโน้ม และแนวปฏิบัติที่ดีด้าน AI อย่างสม่ำเสมอ ใช้ AI สนับสนุนการเรียนรู้ทางวิชาชีพของตนเองอย่างต่อเนื่อง แลกเปลี่ยนเรียนรู้ในชุมชนวิชาชีพและองค์กร และพัฒนาบทบาททางวิชาชีพของตน",
            "note": "ผลของการรวม: เนื้อหาของ C028 กลายเป็นแกนร่วม จึงไปถึงนักวิชาการศึกษา นักการศึกษา และบัณฑิตด้วย; C013a จะมี 19 ข้อ มากที่สุดในกรอบ; ชื่อ C013a (เจ้าของงานรับในรอบ 8N) ไม่ได้เสนอเปลี่ยน แม้นิยามใหม่รวมการเรียนรู้เรื่อง AI; ข้อ C028-A01 มีข้อความคู่อยู่ในแกนร่วม C021 ไม่ใช่ปลายทาง; ข้อ C028-S04 (เป็นแบบอย่างให้เพื่อนร่วมงาน) มาจากแหล่งของผู้บริหาร",
            "st": {"K01": None, "K02": None, "S01": None, "S02": None, "S03": None, "S04": None, "A01": "C021-A01", "A02": "C013a-A01"}}),
])


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def indep(sources):
    return {ONE_SOURCE.get(s, s) for s in sources if s}


def occs(skill):
    return set(OCC) if skill["place"] == "core" else set(skill["place"].split("|"))


def main():
    if os.path.exists(CSV):
        sys.exit("occupation-merge-proposals.csv exists: the proposal is frozen once the owner has been asked")
    skills = {s["unit"]: s for s in read(os.path.join(ROOT, "out", "skills.csv"))}
    ksa = read(os.path.join(ROOT, "out", "ksa-items.csv"))
    by_id = {r["ksa_id"]: r for r in ksa}
    by_unit = collections.defaultdict(list)
    for r in ksa:
        by_unit[r["unit"]].append(r)
    rows, summary = [], []
    gone = {m["from"] for m in M.values()}
    names = {s["name_th"] for s in skills.values()}
    for key, m in M.items():
        src, tgt = skills[m["from"]], skills[m["to"]]
        if src["place"] == "core" or m["to"] in gone or not (occs(src) & occs(tgt)):
            sys.exit("%s: the absorbed skill must be outside core, share an occupation with the target, and the target must stay" % key)
        if m["name"] and (m["name"] in names or sum(1 for x in M.values() if x["name"] == m["name"]) > 1):
            sys.exit("%s: the proposed name is already in use" % key)
        sts = by_unit[m["from"]]
        if {r["ksa_id"].split("-")[1] for r in sts} != set(m["st"]):
            sys.exit("%s: the list does not cover the statements of %s" % (key, m["from"]))
        moved_items = set()
        for r in sts:
            twin = m["st"][r["ksa_id"].split("-")[1]]
            if twin:
                # a statement counts as "already said" only if everyone who gets the target also gets the twin
                if twin not in by_id or not (by_id[twin]["unit"] == m["to"] or skills[by_id[twin]["unit"]]["place"] == "core"):
                    sys.exit("%s: %s is not a statement of the target or of a core skill" % (key, twin))
                if by_id[twin]["kind"] != r["kind"]:
                    sys.exit("%s: %s is not the same kind as %s" % (key, twin, r["ksa_id"]))
            else:
                moved_items |= set(r["source_items"].split("|"))
            rows.append({"proposal": key, "recommended": m["rec"], "from_unit": m["from"], "to_unit": m["to"], "ksa_id": r["ksa_id"], "kind": r["kind"],
                         "inferred": r["inferred"], "text_th": r["text_th"], "source_items": r["source_items"],
                         "action_if_merged": "cut" if twin else "move", "same_as": twin or "", "same_as_text_th": by_id[twin]["text_th"] if twin else "",
                         "same_as_in_target": ("yes" if by_id[twin]["unit"] == m["to"] else "no") if twin else "",
                         "proposed_by": "claude-fable-5-2", "proposed_at": "2026-12-16"})
        left = set(src["items"].split("|")) - moved_items
        if left:
            sys.exit("%s: source items that no moved statement cites: %s" % (key, sorted(left)))
        mine = [r for r in rows if r["proposal"] == key]
        mv = [r for r in mine if r["action_if_merged"] == "move"]
        summary.append({"key": key, "m": m, "src": src, "tgt": tgt, "rows": mine, "moved": len(mv), "cut": len(mine) - len(mv),
                        "tgt_now": len(by_unit[m["to"]]), "shared": sorted(occs(src) & occs(tgt)), "new_occ": sorted(occs(tgt) - occs(src)),
                        "same_sources": indep(src["sources"].split("|")) <= indep(tgt["sources"].split("|")),
                        "items_after": len(set(tgt["items"].split("|")) | set(src["items"].split("|"))),
                        "indep_after": len(indep(tgt["sources"].split("|")) | indep(src["sources"].split("|")))})
    if len({s["m"]["to"] for s in summary}) != len(summary):
        sys.exit("two proposals share a target: the numbers per target would be wrong")
    with open(CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    def scenario(accepted):
        """skills and statements overall and per occupation if the proposals in `accepted` are merged"""
        absorbed = {M[k]["from"]: M[k]["to"] for k in accepted}
        cut = {r["ksa_id"] for r in rows if r["proposal"] in accepted and r["action_if_merged"] == "cut"}
        units = [u for u in skills if u not in absorbed]
        st = [(absorbed.get(r["unit"], r["unit"]), r) for r in ksa if r["ksa_id"] not in cut]
        out = {"skills": len(units), "core": sum(1 for u in units if skills[u]["place"] == "core"), "statements": len(st),
               "core_statements": sum(1 for u, r in st if skills[u]["place"] == "core")}
        for o in OCC:
            out[o] = (sum(1 for u in units if o in occs(skills[u])), sum(1 for u, r in st if o in occs(skills[u])))
        return out

    rec = [k for k, m in M.items() if m["rec"] == "merge"]
    now, by_rec, by_all = scenario([]), scenario(rec), scenario(list(M))
    L = ["# ใบเสนอสำหรับทักษะที่ใกล้เคียงกันภายในอาชีพเดียวกัน", "",
         "สร้างด้วย `tools/occ_merge_proposal.py` เมื่อ 2026-12-16 ต่อจากการวิเคราะห์ใน `08-ksa-revision.md` ข้อ 18 "
         "ข้อเสนอทั้งหมดเป็นการอ่านของ Claude ยังไม่ได้นำไปใช้ และไม่มีผู้อ่านคนที่สองยืนยัน", "",
         "**ใบนี้มีอะไร:** คู่ทักษะที่ใกล้กันมาก 6 คู่ แต่ละคู่มี (1) คำแนะนำของ Claude ว่า **รวม** หรือ **คงแยก** พร้อมเหตุผล และ (2) แผนการรวมรายข้อความ "
         "ซึ่งแสดงไว้ทุกคู่ รวมถึงคู่ที่แนะนำให้คงแยก เพื่อให้เห็นว่าถ้าตัดสินให้รวมจะเกิดอะไร", "",
         "**ถ้ารวม:** รายการต้นทางทั้งหมดของทักษะที่ถูกรวมย้ายตามไป ไม่มีรายการต้นทางใดถูกตัด ข้อความ K/S/A แต่ละข้อ **ย้าย** (ไปอยู่ในทักษะปลายทางด้วยถ้อยคำเดิม) "
         "หรือ **ตัด** (มีข้อความอื่นพูดเรื่องเดียวกันอยู่แล้ว ระบุไว้ในแถว) ข้อที่ตัดจะเก็บไว้ในบันทึกการปรับพร้อมเหตุผล ไม่ลบทิ้ง "
         "ทักษะปลายทางคงการจัดให้อาชีพของตนเอง", "",
         "**วิธีตอบ:** \"ตามที่เสนอ\" (ทำตามคำแนะนำของแต่ละคู่) หรือระบุข้อที่เห็นต่าง เช่น \"N4 ให้รวมด้วย; N6 คงแยก; N1 ข้อ C086-A02 ให้ย้าย ไม่ตัด; N2 ใช้ชื่อ ...\"", "",
         "## สรุป", "",
         "| ข้อ | ทักษะที่จะถูกรวม | รวมเข้า | อาชีพที่มีทั้งสองทักษะ | คำแนะนำ | ถ้ารวม: ย้าย / ตัด | ข้อความของปลายทาง | รายการต้นทางของปลายทาง | แหล่งอิสระของปลายทาง |",
         "|---|---|---|---|---|---|---|---|---|"]
    for s in summary:
        L.append("| %s | %s %s | %s %s%s | %s | **%s** | %d / %d | %d → %d | %s → %d | %s → %d |" % (
            s["key"], s["m"]["from"], s["src"]["name_th"], s["m"]["to"], s["tgt"]["name_th"], " (แกนร่วม)" if s["tgt"]["place"] == "core" else "",
            ", ".join(OCC[o] for o in s["shared"]), REC_TH[s["m"]["rec"]], s["moved"], s["cut"],
            s["tgt_now"], s["tgt_now"] + s["moved"], s["tgt"]["n_items"], s["items_after"], s["tgt"]["n_independent_sources"], s["indep_after"]))
    L += ["", "## ผลต่อกรอบ", "",
          "| | ตอนนี้ | ตามคำแนะนำ (รวม %s) | ถ้ารวมทั้งหกคู่ |" % " ".join(rec), "|---|---|---|---|",
          "| ทักษะทั้งกรอบ | %d | %d | %d |" % (now["skills"], by_rec["skills"], by_all["skills"]),
          "| ทักษะแกนร่วม | %d | %d | %d |" % (now["core"], by_rec["core"], by_all["core"]),
          "| ทักษะเฉพาะ | %d | %d | %d |" % (now["skills"] - now["core"], by_rec["skills"] - by_rec["core"], by_all["skills"] - by_all["core"]),
          "| ข้อความทั้งกรอบ | %d | %d | %d |" % (now["statements"], by_rec["statements"], by_all["statements"]),
          "| ข้อความของแกนร่วม | %d | %d | %d |" % (now["core_statements"], by_rec["core_statements"], by_all["core_statements"])]
    for o, th in OCC.items():
        L.append("| %s: ทักษะ / ข้อความ | %d / %d | %d / %d | %d / %d |" % ((th,) + now[o] + by_rec[o] + by_all[o]))
    L += ["", "**สิ่งที่ต้องทำตามมาถ้ามีการรวม:** บันทึกคำตัดสินรวม ชื่อ และนิยามใหม่ สร้างข้อมูลและเอกสารแสดงผลใหม่ ร่างแบบประเมินของผู้เชี่ยวชาญต้องสร้างใหม่ก่อนใช้ "
          "ตัวเลขคุณภาพ (ขั้นที่ 8) ต้องคำนวณใหม่", ""]
    for s in summary:
        m = s["m"]
        L += ["", "## %s: %s กับ %s" % (s["key"], s["src"]["name_th"], s["tgt"]["name_th"]), "",
              "- **คำแนะนำของ Claude: %s** %s" % (REC_TH[m["rec"]], m["why"]),
              "- **ทักษะที่จะถูกรวม:** %s %s (%s; รายการต้นทาง %s จากแหล่งอิสระ %s; ข้อความ %d ข้อ)" % (
                  m["from"], s["src"]["name_th"], s["src"]["place_th"], s["src"]["n_items"], s["src"]["n_independent_sources"], len(s["rows"])),
              "- **รวมเข้า:** %s %s (%s; รายการต้นทาง %s จากแหล่งอิสระ %s; ข้อความ %d ข้อ)" % (
                  m["to"], s["tgt"]["name_th"], s["tgt"]["place_th"], s["tgt"]["n_items"], s["tgt"]["n_independent_sources"], s["tgt_now"]),
              "- **แหล่งของทักษะที่จะถูกรวม:** %s%s" % (s["src"]["sources"].replace("|", ", "),
                                                  " (ทุกแหล่งเป็นแหล่งของทักษะปลายทางอยู่แล้ว)" if s["same_sources"] else "")]
        if s["new_occ"]:
            L.append("- **ถ้ารวม เนื้อหาจะไปถึงอาชีพที่ตอนนี้ไม่มีทักษะนี้:** %s" % ", ".join(OCC[o] for o in s["new_occ"]))
        L.append("- **ชื่อของทักษะปลายทางถ้ารวม:** %s" % (m["name"] + " (ตอนนี้: " + s["tgt"]["name_th"] + ")" if m["name"] else "ไม่เปลี่ยน (" + s["tgt"]["name_th"] + ")"))
        L += ["- **นิยามของทักษะปลายทางตอนนี้:** %s" % s["tgt"]["definition_th"], "- **นิยามที่เสนอถ้ารวม:** %s" % m["define"]]
        if m["note"]:
            L.append("- **ข้อที่ควรรู้:** %s" % m["note"])
        L += ["", "| ข้อความ | ประเภท | ข้อความของทักษะที่จะถูกรวม | ถ้ารวม | ข้อความที่พูดเรื่องเดียวกันอยู่แล้ว |", "|---|---|---|---|---|"]
        for r in s["rows"]:
            if r["action_if_merged"] == "move":
                act, twin = "**ย้าย**", "-"
            else:
                act = "ตัด"
                twin = "%s%s: %s" % (r["same_as"], "" if r["same_as_in_target"] == "yes" else " (อยู่ในทักษะแกนร่วมอื่น ไม่ใช่ปลายทาง)", r["same_as_text_th"])
            L.append("| %s | %s%s | %s | %s | %s |" % (r["ksa_id"], KIND[r["kind"]], " (อนุมาน)" if r["inferred"] == "yes" else "", r["text_th"], act, twin))
    L.append("")
    with open(SHEET, "w", encoding="utf-8") as f:
        f.write("\n".join(L))

    cut = [r for r in rows if r["action_if_merged"] == "cut"]
    print("proposals %d | recommended: merge %s, keep %s" % (len(summary), rec, [k for k in M if k not in rec]))
    print("statements of the six skills %d | if all merged: move %d cut %d %s" % (
        len(rows), len(rows) - len(cut), len(cut), dict(collections.Counter(r["kind"] for r in cut))))
    print("cut statements whose twin is outside the target: %s | cut statements that are inferred: %d" % (
        [r["ksa_id"] for r in cut if r["same_as_in_target"] == "no"], sum(1 for r in cut if r["inferred"] == "yes")))
    for s in summary:
        print("%s %s -> %s | %s | shared occupations %s | reaches new occupations %s | move %d cut %d | target statements %d -> %d | items %s -> %d | independent sources %s -> %d | sources all in target: %s" % (
            s["key"], s["m"]["from"], s["m"]["to"], s["m"]["rec"], "".join(s["shared"]), "".join(s["new_occ"]) or "-", s["moved"], s["cut"],
            s["tgt_now"], s["tgt_now"] + s["moved"], s["tgt"]["n_items"], s["items_after"], s["tgt"]["n_independent_sources"], s["indep_after"], s["same_sources"]))
    for label, sc in (("now", now), ("as recommended", by_rec), ("all six merged", by_all)):
        print("%s: skills %d (core %d) | statements %d (core %d) | per occupation skills/statements %s" % (
            label, sc["skills"], sc["core"], sc["statements"], sc["core_statements"], {o: sc[o] for o in OCC}))
    for p in (CSV, SHEET):
        print("wrote %s | sha256 %s" % (os.path.basename(p), sha(p)))


if __name__ == "__main__":
    main()
