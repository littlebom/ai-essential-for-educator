#!/usr/bin/env python3
"""Proposal: plainer Thai names for the skills (occupation-specific first, core added later).

    python3 -I tools/names_simplify.py          -> skill-rename-proposals.csv (20 occupation-specific
                                                   skills, rows 1-20) and the first sheet
    python3 -I tools/names_simplify.py core     -> skill-rename-proposals-core.csv (24 core skills,
                                                   rows 21-44)
    python3 -I tools/names_simplify.py regroup  -> docs/methodology/ai-educator/stage-f-skill-names-sheet.md
                                                   grouped by occupation, core group last

The owner found the skill names in the "ทักษะเฉพาะ" column hard to understand
(2026-12-16), then asked for the sheet by occupation and pointed out that it had no
core skills. The proposed names are Claude's (claude-fable-5-2); no model call. The
names of the occupation-specific skills were written from each skill's accepted
definition and its skill statements, the names of the core skills from the accepted
name and definition. A name changes nothing else: definition, items, statements and
placement stay as they are. Nothing is applied here. An accepted name is recorded
afterwards as a `rename` decision in structure-decisions.csv (tools/review.py). The
two CSV files are never overwritten: a proposal is frozen once the owner has been asked.
"""
import csv
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "docs", "methodology", "ai-educator")
CSV = os.path.join(ROOT, "skill-rename-proposals.csv")
CSV_CORE = os.path.join(ROOT, "skill-rename-proposals-core.csv")
SHEET = os.path.join(DOCS, "stage-f-skill-names-sheet.md")
OCC = {"1": "นักวิชาการศึกษา", "2": "นักการศึกษา", "4": "ผู้บริหาร", "5": "อาจารย์มหาวิทยาลัย", "6": "บัณฑิต"}
FULL = {"1": "นักวิชาการศึกษา", "2": "นักการศึกษา (รวมครูผู้สอน)", "4": "ผู้บริหารด้านการศึกษา",
        "5": "อาจารย์มหาวิทยาลัยสายการศึกษา", "6": "บัณฑิตครุศาสตร์/ศึกษาศาสตร์"}

# unit -> (proposed name or None to keep, reason)
P = {
    "C008a": ("การใช้ AI ออกแบบการสอน จัดกิจกรรม และวัดผลผู้เรียน", "บอกงานสามอย่างในนิยามตรง ๆ แทนคำรวม \"จัดการเรียนรู้\""),
    "C024": ("การให้ผู้เกี่ยวข้องร่วมตัดสินใจเรื่องการนำ AI มาใช้", "\"ผู้เกี่ยวข้อง\" แทน \"ผู้มีส่วนได้ส่วนเสีย\"; บอกว่ามีส่วนร่วมในเรื่องใด"),
    "C018": ("การสร้างบรรยากาศให้คนในองค์กรกล้าทดลองใช้ AI", "\"บรรยากาศที่กล้าทดลอง\" แทน \"วัฒนธรรมการทดลองและนวัตกรรม\""),
    "C049": ("การใช้ผลวิเคราะห์จาก AI ประกอบการตัดสินใจ โดยคนเป็นผู้ตัดสินขั้นสุดท้าย", "ตัด \"เชิงบริหาร\" และ \"วิจารณญาณของมนุษย์\" บอกหลักว่าคนตัดสิน"),
    "C057": ("การทำให้การใช้ AI ไปทางเดียวกับเป้าหมายของสถานศึกษา", "\"ไปทางเดียวกับ\" แทน \"จัดให้สอดคล้องกับ\"; ค่านิยมอยู่ในนิยามแล้ว"),
    "C008b": ("การส่งเสริมให้ทั้งสถานศึกษาใช้ AI อย่างเป็นประโยชน์และรับผิดชอบ", "\"อย่างสร้างสรรค์\" ในชื่อเดิมอ่านได้สองความหมาย นิยามพูดถึงประโยชน์และความรับผิดชอบ"),
    "C028": (None, "ชื่อเดิมสั้นและใช้คำทั่วไปแล้ว"),
    "C036": ("การใช้ AI ดูผลการเรียนของผู้เรียน แล้วให้คำแนะนำและปรับการสอน", "\"ให้คำแนะนำ\" แทน \"ข้อมูลป้อนกลับ\"; เรียงตามลำดับที่ทำจริง"),
    "C047": ("การประเมินว่าการนำ AI มาใช้ได้ผลและคุ้มค่าหรือไม่", "เขียนเป็นคำถามที่ทักษะนี้ตอบ"),
    "C056": ("การกำหนดทิศทางการใช้ AI ร่วมกับผู้เกี่ยวข้อง", "\"ทิศทาง\" แทน \"วิสัยทัศน์ร่วม\""),
    "C067": ("การใช้ AI ช่วยงานบริหารประจำวัน", "\"งานปฏิบัติการ\" ในชื่อเดิมไม่ชัด นิยามพูดถึงงานบริหารประจำ"),
    "C085": ("การปรับแผนการนำ AI มาใช้ให้ทันเมื่อสถานการณ์เปลี่ยน", "\"ปรับแผนให้ทัน\" แทน \"ปรับกลยุทธ์อย่างยืดหยุ่น\""),
    "C086": ("การทดลองใช้ AI ในวงเล็กก่อนขยายผล", "ชื่อเดิมไม่มีคำว่า AI; \"ทดลองในวงเล็ก\" แทน \"นำร่องขนาดเล็ก\""),
    "C095": ("การใช้ AI ช่วยวางแผนและติดตามการเรียนของตนเอง", "\"วางแผนและติดตาม\" แทน \"กำกับ\""),
    "N001": (None, "ชื่อเดิมสั้นและใช้คำทั่วไปแล้ว"),
    "C026": ("การหาความร่วมมือด้าน AI จากหน่วยงานภายนอก", "\"หน่วยงานภายนอก\" แทน \"ภาคีภายนอก\""),
    "C035": ("การหาสาเหตุและแก้ปัญหาเมื่อใช้เครื่องมือ AI และดิจิทัล", "\"หาสาเหตุ\" แทน \"วิเคราะห์\"; \"เครื่องมือ\" แทน \"เทคโนโลยี\""),
    "C051": ("การอธิบายให้ผู้เกี่ยวข้องเข้าใจการตัดสินใจที่ใช้ AI", "ชื่อเดิมเป็นคำนาม \"ความโปร่งใส\" ไม่บอกว่าต้องทำอะไร"),
    "C003b": ("การทำวิจัยจากปัญหาจริงเพื่อปรับปรุงการใช้ AI ในการสอน", "\"จากปัญหาจริง\" แทน \"ภาคสนาม\"; บอกจุดหมายของการวิจัย"),
    "C109": (None, "ชื่อเดิมใช้คำพูดทั่วไปแล้ว"),
}

# the 24 core skills, added 2026-12-16 when the owner pointed out that the sheet had none
PC = {
    "C001": (None, "ชื่อเดิมใช้คำทั่วไปแล้ว"),
    "C005": (None, "ชื่อเดิมสั้นและใช้คำทั่วไปแล้ว"),
    "C003a": (None, "ชื่อเดิมสั้นและใช้คำทั่วไปแล้ว"),
    "C002b": ("การให้คนเป็นผู้ตัดสินใจและรับผิดชอบ และการพิจารณาว่าการใช้ AI ถูกจริยธรรมหรือไม่", "\"คนเป็นผู้ตัดสินใจ\" แทน \"อำนาจของมนุษย์\"; บอกว่าพิจารณาเรื่องใด"),
    "C002a": ("การตรวจผลลัพธ์จาก AI ว่าถูกต้องและเชื่อถือได้ก่อนนำไปใช้", "บอกว่าตรวจอะไรและตรวจเมื่อใด แทนคำซ้อน \"ตรวจสอบและประเมิน\""),
    "C004a": ("การใช้เครื่องมือ Generative AI สร้างเนื้อหาและสื่อได้คล่อง", "ชื่อเดิมเป็นคำนาม \"ความชำนาญ\"; \"สร้างสรรค์งาน\" ไม่บอกว่าสร้างอะไร"),
    "C013a": ("การใช้ AI พัฒนาตนเองในวิชาชีพและแลกเปลี่ยนเรียนรู้กับเพื่อนร่วมวิชาชีพ", "บอกว่าเรียนรู้ร่วมกับใคร"),
    "C009": ("การใช้ AI อย่างเป็นธรรม ให้ทุกคนเข้าถึงได้ และเป็นประโยชน์ต่อสังคม", "ชื่อเดิมเป็นคำนามสามคำเรียงกัน; \"ให้ทุกคนเข้าถึงได้\" แทน \"ความทั่วถึง\""),
    "C004b": ("การปรับแต่งหรือสร้างเครื่องมือ AI อย่างง่ายสำหรับงานเฉพาะ", "นิยามพูดถึงเครื่องมืออย่างง่าย ชื่อเดิมอ่านเหมือนงานของนักพัฒนาระบบ"),
    "C010b": ("การรู้ข้อจำกัดของ AI และประเมินผลที่ AI มีต่อการเรียนและงานของตน", "\"ประเมินผลของการใช้ AI\" ในชื่อเดิมไม่บอกว่าผลต่ออะไร"),
    "C007a": ("การเปรียบเทียบเครื่องมือ AI ตามเกณฑ์ก่อนเลือกใช้", "ให้ต่างจากทักษะ \"การเลือกและใช้เครื่องมือ AI ในงาน\" ชัดขึ้น: ทักษะนี้คือการเทียบตามเกณฑ์"),
    "C016": (None, "ชื่อเดิมบอกสิ่งที่ทำตามลำดับอยู่แล้ว"),
    "C019": (None, "ชื่อเดิมสั้นและใช้คำทั่วไปแล้ว"),
    "C020": (None, "ชื่อเดิมใช้คำทั่วไปแล้ว"),
    "C023": (None, "ชื่อเดิมเป็นคำถามที่ทักษะนี้ตอบอยู่แล้ว"),
    "C031": ("การเข้าใจว่า AI ใช้ข้อมูลอย่างไร และทำไมข้อมูลจึงสำคัญ", "\"บทบาทของข้อมูล\" เป็นคำนามธรรม"),
    "C032": ("การนำ AI ไปใช้ให้ตรงกับเป้าหมายในการเรียน การสอน หรือการทำงานของตน", "\"นำไปใช้\" แทน \"ประยุกต์ใช้\"; บอกว่าเป้าหมายและบริบทคืออะไร"),
    "C034": (None, "ชื่อเดิมสั้นและใช้คำทั่วไปแล้ว"),
    "C045": ("การทดสอบระบบ AI ว่าทำงานได้ตามที่ต้องการ แล้วเสนอการปรับปรุง", "เรียงตามลำดับที่ทำจริง; ตัดคำซ้อน \"ตรวจสอบและทดสอบ\""),
    "C021": ("การรู้ทันว่า AI อยู่รอบตัวที่ใด และมีผลต่อความคิดและพฤติกรรมของคนอย่างไร", "\"รู้ทัน\" แทน \"ตระหนักรู้\"; \"มีผลต่อความคิดและพฤติกรรม\" แทน \"อิทธิพล\""),
    "C022": ("การเข้าใจว่าความลำเอียง (อคติ) ของ AI เกิดจากอะไร กระทบใคร และลดได้อย่างไร", "อธิบายคำว่า \"อคติ\" และบอกสามเรื่องที่ต้องเข้าใจ"),
    "C030": ("การแยกได้ว่าอะไรเป็น AI และ AI แต่ละประเภทต่างกันอย่างไร", "\"จำแนกประเภท\" เป็นคำวิชาการ; นิยามรวมการแยก AI ออกจากสิ่งที่ไม่ใช่ AI"),
    "C033": ("การเข้าใจการกำกับดูแล AI และรู้นโยบายที่เกี่ยวข้องกับองค์กรของตน", "\"การกำกับดูแล\" แทน \"ธรรมาภิบาล\""),
    "C039": (None, "ชื่อเดิมใช้คำทั่วไปแล้ว"),
}


# second proposal for the core skills (2026-12-16): the owner asked for names that keep the meaning,
# are concise and easy to understand, and use internationally recognised terms. The first proposal
# (PC) made names plainer but longer; this one supersedes it for rows 21-44 and PC stays on file.
# It was shown to the owner as a table in chat, at their request, before it was written here.
# unit -> (proposed name or None to keep, the international term in English (Claude's own gloss), reason)
PC2 = {
    "C001": ("การใช้ AI อย่างมีจริยธรรม ปลอดภัย และถูกกฎระเบียบ", "Ethical, Safe and Compliant AI Use", "\"ถูกกฎระเบียบ\" (compliance) แทน \"เป็นไปตามกติกา\""),
    "C005": ("ความรู้พื้นฐานด้าน AI", "AI Fundamentals", "สั้นลง และตรงกับคำที่ใช้ทั่วไป"),
    "C003a": (None, "AI Tool Selection and Use", "ชื่อเดิมกระชับและใช้คำทั่วไปแล้ว"),
    "C002b": ("การกำกับดูแลและความรับผิดชอบของมนุษย์ และจริยธรรม AI", "Human Oversight, Accountability and AI Ethics", "\"การกำกับดูแลโดยมนุษย์\" (human oversight) แทน \"อำนาจของมนุษย์\"; \"จริยธรรม AI\" แทน \"การพิจารณาเชิงจริยธรรมต่อ AI\""),
    "C002a": (None, "Evaluation of AI Outputs", "ชื่อเดิมกระชับและใช้คำทั่วไปแล้ว"),
    "C004a": ("การสร้างสรรค์งานด้วย Generative AI", "Creating with Generative AI", "ตัด \"ความชำนาญในการใช้เครื่องมือ\"; ใช้คำ Generative AI ตามนิยาม"),
    "C013a": ("การใช้ AI เพื่อการพัฒนาวิชาชีพ", "AI for Professional Development", "สั้นลง; การเรียนรู้ร่วมกันในชุมชนวิชาชีพยังอยู่ในนิยาม แต่ไม่อยู่ในชื่อแล้ว"),
    "C009": ("การใช้ AI อย่างเป็นธรรม ทั่วถึง และรับผิดชอบต่อสังคม", "Fair, Inclusive and Socially Responsible AI", "เปลี่ยนคำนามสามคำเป็นคำขยายของ \"การใช้ AI\""),
    "C004b": ("การปรับแต่งและพัฒนาเครื่องมือ AI", "Customising and Building AI Tools", "ตัด \"ออกแบบ\" ซึ่งรวมอยู่ในการพัฒนา"),
    "C010b": ("การรู้ข้อจำกัดและประเมินผลกระทบของ AI", "AI Limitations and Impact Assessment", "\"ผลกระทบของ AI\" ชัดกว่า \"ผลของการใช้ AI\""),
    "C007a": ("การประเมินและคัดเลือกเทคโนโลยี AI", "AI Technology Evaluation and Selection", "ตัด \"ให้เหมาะกับงาน\" ซึ่งอยู่ในนิยามแล้ว"),
    "C016": ("การใช้ข้อมูลประกอบการตัดสินใจ", "Data-Informed Decision Making", "สั้นลง; การวิเคราะห์และตีความยังอยู่ในนิยาม แต่ไม่อยู่ในชื่อแล้ว"),
    "C019": (None, "AI for Research", "ชื่อเดิมกระชับและใช้คำทั่วไปแล้ว"),
    "C020": (None, "Societal and Cultural Impact of AI", "ชื่อเดิมใช้คำทั่วไปแล้ว"),
    "C023": ("การตัดสินใจมอบหมายงานให้ AI", "AI Task Delegation", "\"มอบหมายงาน\" (delegation) รวมทั้งการเลือกงานและการแบ่งขั้นตอนระหว่างคนกับ AI"),
    "C031": (None, "Role of Data in AI", "ชื่อเดิมกระชับแล้ว"),
    "C032": (None, "Applying AI in Context", "ชื่อเดิมกระชับและใช้คำทั่วไปแล้ว"),
    "C034": ("การบริหารความเสี่ยงด้าน AI", "AI Risk Management", "\"การบริหารความเสี่ยง\" เป็นคำมาตรฐานที่รวมการระบุ ประเมิน และลดความเสี่ยง"),
    "C045": ("การทดสอบและปรับปรุงระบบ AI", "AI System Testing and Improvement", "ตัดคำซ้อน \"ตรวจสอบและทดสอบ\""),
    "C021": ("การตระหนักรู้เรื่อง AI ในชีวิตประจำวัน", "AI Awareness in Everyday Life", "สั้นลง; บทบาทและอิทธิพลของ AI ยังอยู่ในนิยาม แต่ไม่อยู่ในชื่อแล้ว"),
    "C022": (None, "AI Bias", "ชื่อเดิมกระชับและใช้คำมาตรฐานแล้ว"),
    "C030": (None, "Types of AI", "ชื่อเดิมกระชับแล้ว"),
    "C033": (None, "AI Policy and Governance", "ชื่อเดิมใช้คำมาตรฐานแล้ว (ธรรมาภิบาล = governance)"),
    "C039": (None, "Environmental Impact of AI", "ชื่อเดิมใช้คำทั่วไปแล้ว"),
}
CSV_CORE2 = os.path.join(ROOT, "skill-rename-proposals-core-r2.csv")
ROUND = "8N"


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def build(skills, proposals, first_row):
    if {s["unit"] for s in skills} != set(proposals):
        sys.exit("the proposal list does not match the skills in out/skills.csv")
    names = {s["name_th"] for s in read(os.path.join(ROOT, "out", "skills.csv"))}
    rows = []
    for n, s in enumerate(skills, first_row):
        new, why = proposals[s["unit"]]
        if new and (new in names or len(new) > 80):
            sys.exit("check the proposal for %s" % s["unit"])
        rows.append({"row": n, "unit": s["unit"], "place": s["place"], "current_name_th": s["name_th"], "action": "rename" if new else "keep",
                     "proposed_name_th": new or s["name_th"], "reason_th": why, "definition_th": s["definition_th"],
                     "proposed_by": "claude-fable-5-2", "proposed_at": "2026-12-16"})
    return rows


def write_csv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def report(rows):
    print("skills %d | rename %d | keep %d | longest proposed name %d characters" % (
        len(rows), sum(1 for r in rows if r["action"] == "rename"), sum(1 for r in rows if r["action"] == "keep"),
        max(len(r["proposed_name_th"]) for r in rows)))


def main():
    if os.path.exists(CSV):
        sys.exit("skill-rename-proposals.csv exists: the sheet is frozen once the owner has been asked")
    skills = [s for s in read(os.path.join(ROOT, "out", "skills.csv")) if s["place"] != "core"]
    rows = build(skills, P, 1)
    write_csv(CSV, rows)
    L = ["# ใบเสนอชื่อทักษะเฉพาะที่อ่านง่ายขึ้น", "",
         "สร้างด้วย `tools/names_simplify.py` เมื่อ 2026-12-16 เจ้าของงานแจ้งว่าชื่อทักษะในคอลัมน์ \"ทักษะเฉพาะ\" อ่านแล้วเข้าใจยาก "
         "ชื่อที่เสนอเป็นของ Claude เขียนจากนิยามและรายการทักษะของแต่ละทักษะ ยังไม่ได้นำไปใช้", "",
         "การเปลี่ยนชื่อไม่เปลี่ยนนิยาม รายการ K/S/A แหล่งที่มา หรือการจัดให้อาชีพ", "",
         "**วิธีตอบ:** \"ตามที่เสนอ\" หรือระบุแถวที่เห็นต่าง เช่น \"ตามที่เสนอ ยกเว้นแถว 4 ใช้ชื่อเดิม และแถว 9 ใช้ว่า …\"", "",
         "| แถว | รหัส | อาชีพ | ชื่อเดิม | ชื่อที่เสนอ | เหตุผล |", "|---|---|---|---|---|---|"]
    for r in rows:
        L.append("| %d | %s | %s | %s | %s | %s |" % (
            r["row"], r["unit"], ", ".join(OCC[p] for p in r["place"].split("|")), r["current_name_th"],
            "**%s**" % r["proposed_name_th"] if r["action"] == "rename" else "คงเดิม", r["reason_th"]))
    L.append("")
    with open(SHEET, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    report(rows)
    for p in (CSV, SHEET):
        print("wrote %s | sha256 %s" % (os.path.basename(p), sha(p)))


def core():
    """the 24 core skills as rows 21-44, in their own file so that rows 1-20 stay as the owner saw them"""
    if os.path.exists(CSV_CORE):
        sys.exit("skill-rename-proposals-core.csv exists: a proposal is frozen once the owner has been asked")
    skills = [s for s in read(os.path.join(ROOT, "out", "skills.csv")) if s["place"] == "core"]
    rows = build(skills, PC, len(read(CSV)) + 1)
    write_csv(CSV_CORE, rows)
    report(rows)
    print("wrote %s | rows %s-%s | sha256 %s" % (os.path.basename(CSV_CORE), rows[0]["row"], rows[-1]["row"], sha(CSV_CORE)))


def core2():
    """second proposal for the core skills, same row numbers 21-44; the first proposal file is kept"""
    if os.path.exists(CSV_CORE2):
        sys.exit("skill-rename-proposals-core-r2.csv exists: a proposal is frozen once the owner has been asked")
    first = read(CSV_CORE)
    if {r["unit"] for r in first} != set(PC2):
        sys.exit("the second proposal does not cover the same core skills as the first")
    names = {s["name_th"] for s in read(os.path.join(ROOT, "out", "skills.csv"))}
    rows = []
    for r in first:
        new, term, why = PC2[r["unit"]]
        if new and (new in names or len(new) >= len(r["current_name_th"])):
            sys.exit("check the proposal for %s: it must be a new name and shorter than the current one" % r["unit"])
        rows.append({"row": r["row"], "unit": r["unit"], "place": r["place"], "current_name_th": r["current_name_th"],
                     "first_proposal_th": r["proposed_name_th"] if r["action"] == "rename" else "",
                     "action": "rename" if new else "keep", "proposed_name_th": new or r["current_name_th"], "term_en": term,
                     "reason_th": why, "definition_th": r["definition_th"], "proposed_by": "claude-fable-5-2", "proposed_at": "2026-12-16"})
    if len({r["proposed_name_th"] for r in rows}) != len(rows):
        sys.exit("two core skills would have the same name")
    write_csv(CSV_CORE2, rows)
    report(rows)
    ch = [r for r in rows if r["action"] == "rename"]
    print("characters in the %d changed names: current %d -> proposed %d" % (
        len(ch), sum(len(r["current_name_th"]) for r in ch), sum(len(r["proposed_name_th"]) for r in ch)))
    print("wrote %s | rows %s-%s | sha256 %s" % (os.path.basename(CSV_CORE2), rows[0]["row"], rows[-1]["row"], sha(CSV_CORE2)))


def apply_core(reply):
    """the owner accepted the second proposal for the core skills as shown: one `rename` row per
    changed name in structure-decisions.csv (round 8N). Run `skills.py table` afterwards."""
    sys.path.insert(0, HERE)
    import argparse
    import review
    if any(r["round"] == ROUND for r in review.log_rows()):
        sys.exit("round %s is already in structure-decisions.csv" % ROUND)
    rows = read(CSV_CORE2)
    now = {s["unit"]: s["name_th"] for s in read(os.path.join(ROOT, "out", "skills.csv"))}
    for r in rows:
        if now[r["unit"]] != r["current_name_th"]:
            sys.exit("%s has another name now than when the proposal was written" % r["unit"])
    asked = "ตารางในแชต 2026-12-16 = skill-rename-proposals-core-r2.csv (sha256 %s...) แถว %%s; เจ้าของงานตอบ \"%s\"" % (sha(CSV_CORE2)[:8], reply)
    n = 0
    for r in rows:
        if r["action"] != "rename":
            continue
        review.cmd_decide(argparse.Namespace(
            target=r["unit"], decision="rename", detail=r["proposed_name_th"], round=ROUND, by="owner", asked=asked % r["row"],
            comment="ร่างโดย Claude (รอบสอง: กระชับ ใช้คำสากล); ชื่อก่อนหน้า: %s; คำอังกฤษที่แสดงประกอบ: %s" % (r["current_name_th"], r["term_en"])))
        n += 1
    print("rename rows written %d | core skills left with their name %d" % (n, len(rows) - n))


def cell(r):
    return "**%s**" % r["proposed_name_th"] if r["action"] == "rename" else "คงเดิม"


def regroup():
    """the sheet grouped by occupation, core group last: same proposals and row numbers, read from
    the frozen CSV files; a skill placed in several occupations is listed under each"""
    rows = read(CSV)
    crows = read(CSV_CORE) if os.path.exists(CSV_CORE) else []
    for rs, prop in ((rows, P), (crows, PC)):
        for r in rs:
            new, why = prop[r["unit"]]
            if (new or r["current_name_th"]) != r["proposed_name_th"] or why != r["reason_th"]:
                sys.exit("the list in this file differs from the proposal file the owner saw (%s)" % r["unit"])
    shown = sum(len(r["place"].split("|")) for r in rows)
    # what became of each skill after the proposal was frozen (merges and renames of round 8H)
    live = {x["unit"]: x["name_th"] for x in read(os.path.join(ROOT, "out", "skills.csv"))}

    def later(r):
        if r["unit"] not in live:
            return "ทักษะนี้ถูกรวมเข้าทักษะอื่นภายหลัง (รอบ 8H) ข้อเสนอแถวนี้ไม่ใช้แล้ว"
        if live[r["unit"]] != r["current_name_th"]:
            return "เปลี่ยนชื่อภายหลัง (รอบ 8H เมื่อรวมทักษะ หรือรอบ 8R ตามถ้อยคำของเจ้าของงาน) เป็น **%s** ข้อเสนอแถวนี้ไม่ใช้แล้ว" % live[r["unit"]]
        return "-"
    L = ["# ใบเสนอชื่อทักษะที่อ่านง่ายขึ้น (จัดกลุ่มตามอาชีพ และทักษะแกนร่วม)", "",
         "สร้างด้วย `tools/names_simplify.py` เมื่อ 2026-12-16 เจ้าของงานแจ้งว่าชื่อทักษะในคอลัมน์ \"ทักษะเฉพาะ\" อ่านแล้วเข้าใจยาก "
         "ชื่อที่เสนอเป็นของ Claude ยังไม่ได้นำไปใช้ ชื่อทักษะเฉพาะเขียนจากนิยามและรายการทักษะของแต่ละทักษะ "
         "ชื่อทักษะแกนร่วมเขียนจากชื่อเดิมและนิยาม", "",
         "การเปลี่ยนชื่อไม่เปลี่ยนนิยาม รายการ K/S/A แหล่งที่มา หรือการจัดให้อาชีพ", "",
         "ใบนี้มีห้ากลุ่มตามอาชีพ (ทักษะเฉพาะ %d ทักษะ แถว 1-%d) และกลุ่มทักษะแกนร่วมซึ่งทุกอาชีพใช้ร่วมกัน (%d ทักษะ แถว %d-%d) "
         "ทักษะเฉพาะที่จัดให้หลายอาชีพอยู่ในทุกกลุ่มที่เกี่ยวข้องด้วยเลขแถวเดียวกัน และใช้ชื่อเดียวกันทุกอาชีพ (%d ทักษะ ปรากฏรวม %d ครั้ง)" % (
             len(rows), len(rows), len(crows), len(rows) + 1, len(rows) + len(crows), len(rows), shown), "",
         "**วิธีตอบ:** \"ตามที่เสนอ\" หรือระบุเลขแถวที่เห็นต่าง เช่น \"ตามที่เสนอ ยกเว้นแถว 4 ใช้ชื่อเดิม และแถว 9 ใช้ว่า …\" เลขแถวหนึ่งหมายถึงทักษะเดียว ไม่ว่าอยู่ในกลุ่มใด", ""]
    for o, nm in FULL.items():
        g = [r for r in rows if o in r["place"].split("|")]
        L += ["", "## %s (ทักษะเฉพาะ %d ทักษะ · เสนอเปลี่ยน %d)" % (nm, len(g), sum(1 for r in g if r["action"] == "rename")), "",
              "| แถว | รหัส | ชื่อเดิม | ชื่อที่เสนอ | เหตุผล | ใช้ร่วมกับ | สถานะหลังการรวมทักษะ |", "|---|---|---|---|---|---|---|"]
        for r in g:
            L.append("| %s | %s | %s | %s | %s | %s | %s |" % (
                r["row"], r["unit"], r["current_name_th"], cell(r), r["reason_th"],
                ", ".join(OCC[p] for p in r["place"].split("|") if p != o) or "-", later(r)))
    if crows and os.path.exists(CSV_CORE2):
        c2 = read(CSV_CORE2)
        L += ["", "## ทักษะแกนร่วม ทุกอาชีพ (%d ทักษะ · เปลี่ยนชื่อ %d · เจ้าของงานรับแล้ว)" % (len(c2), sum(1 for r in c2 if r["action"] == "rename")), "",
              "เจ้าของงานขอให้เสนอชื่อกลุ่มนี้ใหม่ ให้ความหมายไม่เปลี่ยน กระชับ เข้าใจง่าย และใช้คำสากล ข้อเสนอรอบสองแทนรอบแรกทุกแถว "
              "เจ้าของงานดูเป็นตารางในแชตและตอบว่า \"รับตามตาราง\" เมื่อ 2026-12-16 คำอังกฤษเป็นคำที่ Claude เขียนประกอบ ไม่ได้คัดจากแหล่ง และไม่ได้เป็นส่วนของชื่อ", "",
              "| แถว | รหัส | ชื่อเดิม | เสนอรอบแรก (ไม่ใช้) | ชื่อที่รับแล้ว (รอบสอง) | คำสากล (อังกฤษ) | เหตุผล |", "|---|---|---|---|---|---|---|"]
        now = {s["unit"]: s["name_th"] for s in read(os.path.join(ROOT, "out", "skills.csv"))}
        for r in c2:
            got = cell(r)
            if r["unit"] not in now:  # merged into another core skill later (round 8M)
                got = "%s → ทักษะนี้ถูกรวมเข้าทักษะอื่นภายหลัง (รอบ 8M)" % r["proposed_name_th"]
            elif now[r["unit"]] != r["proposed_name_th"]:  # the owner changed the name again after accepting the table
                got = "%s → เจ้าของงานแก้ภายหลังเป็น **%s**" % (r["proposed_name_th"], now[r["unit"]])
            L.append("| %s | %s | %s | %s | %s | %s | %s |" % (
                r["row"], r["unit"], r["current_name_th"], r["first_proposal_th"] or "คงเดิม", got, r["term_en"], r["reason_th"]))
    elif crows:
        L += ["", "## ทักษะแกนร่วม ทุกอาชีพ (%d ทักษะ · เสนอเปลี่ยน %d)" % (len(crows), sum(1 for r in crows if r["action"] == "rename")), "",
              "| แถว | รหัส | ชื่อเดิม | ชื่อที่เสนอ | เหตุผล |", "|---|---|---|---|---|"]
        for r in crows:
            L.append("| %s | %s | %s | %s | %s |" % (r["row"], r["unit"], r["current_name_th"], cell(r), r["reason_th"]))
    L.append("")
    with open(SHEET, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print("sheet by occupation | occupation-specific skills %d (shown %d times) | core skills %d" % (len(rows), shown, len(crows)))
    for p in [CSV] + ([CSV_CORE] if crows else []) + [SHEET]:
        print("%s | sha256 %s" % (os.path.basename(p), sha(p)))


if __name__ == "__main__":
    if sys.argv[1:] == ["regroup"]:
        regroup()
    elif sys.argv[1:] == ["core"]:
        core()
    elif sys.argv[1:] == ["core2"]:
        core2()
    elif len(sys.argv) == 4 and sys.argv[1:3] == ["apply-core", "--reply"]:
        apply_core(sys.argv[3])
    else:
        main()
