# -*- coding: utf-8 -*-
"""After Step 8: Claude's proposed fixes to the K/S/A draft, for the owner's ruling.

The proposals below were written by Claude (claude-fable-5-2) on 2026-12-16
after reading out/ksa-pairs.csv, out/ksa-overlap.csv and the quality report.
The owner ordered that Claude writes the replacement texts ("Claude เขียนเอง").
Nothing here changes out/ksa-items.csv: `check` and `sheet` only read.

Commands
  check   apply the proposals in memory and report what the draft would be
  sheet   write ksa-fix-proposals.csv and the owner's review sheet
          (refuses if the proposals file already exists: it is frozen once
          the owner has been asked)

Run: python3 -I research/ai-educator/tools/ksa_fix.py check
Standard library only. No network.
"""
import collections
import csv
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
DOCS = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "docs", "methodology", "ai-educator")
PROPOSALS = os.path.join(ROOT, "ksa-fix-proposals.csv")
SHEET = os.path.join(DOCS, "stage-d-ksa-fix-sheet.md")
NEW_UNIT = "N001"   # the proposed new skill; the id is fixed when the owner accepts row F1
SAME = None         # "keep the text as it is"

# (group, ksa_id, action, text_th, text_en, source_items, reason_th)
# action: cut | rewrite | add | cite
P = []


def cut(group, ids, reason):
    for i in ids.split():
        P.append((group, i, "cut", "", "", "", reason))


def rewrite(group, i, th, en, reason, src=SAME):
    P.append((group, i, "rewrite", th or "", en, src or "", reason))


# ---- A. statements repeated across skills (07-quality-report.md, 8.4) ----
cut("A-G1", "C002a-A02 C002b-A02 C021-A02",
    "ประโยคทั่วไปเดียวกับ C001-A02 (รับผิดชอบต่อผลของการใช้ AI) คงไว้ที่ C001 ซึ่งเป็นทักษะด้านจริยธรรม และเป็นข้อเดียวที่อ้าง EDUCAUSE24-034")
rewrite("A-G1", "C009-A01",
        "มุ่งมั่นให้การใช้ AI เกิดประโยชน์ต่อความเป็นอยู่ที่ดีของผู้คน และป้องกันอันตรายต่อผู้อื่นและสิ่งแวดล้อม",
        "Commit to making AI use serve human well-being and to preventing harm to other people and the environment.",
        "ตัดส่วนที่ซ้ำกับ C001-A02 ออก และนำเรื่องความเป็นอยู่ที่ดีของผู้คน ซึ่งเป็นเนื้อหาของรายการ AILIT26-019 ขึ้นมา")
cut("A-G2", "C004a-A02 C007a-A02",
    "ทัศนคติเดียวกับ C003a-A02 (เพียรและยืดหยุ่นเมื่อผลลัพธ์ของ AI ไม่เป็นตามคาด) คงไว้ที่ C003a ซึ่งเป็นทักษะการใช้เครื่องมือ; C002a-A03 และ C045-A02 คงไว้เพราะผูกกับงานเฉพาะของทักษะ")
cut("A-G3", "C032-A03",
    "ทัศนคติเดียวกับ C003a-A01 (เปิดรับการลองเครื่องมือ AI ใหม่) ซึ่งแหล่ง GAILPT26 เขียนไว้ตรง ๆ; C004a-A01 และ C007a-A01 คงไว้เพราะผูกกับงานเฉพาะของทักษะ")
cut("A-G4", "C010b-A01 C049-A02",
    "ทัศนคติเดียวกับ C002a-A01 (ตั้งคำถามกับผลลัพธ์ของ AI) และทั้งสองข้อโมเดลอนุมานเอง ไม่มีแหล่งเขียนไว้")
cut("A-G5", "C002b-A03 C045-A01",
    "ทัศนคติเดียวกับ C005-A01 (ตั้งคำถามกับข้อสมมติและคำกล่าวอ้างเรื่อง AI) คงไว้ที่ C005 ซึ่งเป็นทักษะความเข้าใจพื้นฐาน")
cut("A-G6", "C022-A03",
    "ใกล้ C021-A03 มาก (ให้คุณค่ากับความโปร่งใสและการเลือกว่าจะใช้ AI หรือไม่); C051-A01 คงไว้เพราะเป็นเรื่องการสื่อสารการตัดสินใจ")
rewrite("A-G7", "C002b-S01",
        "ตรวจสอบการออกแบบและการใช้เครื่องมือ AI เพื่อหาปัญหาเชิงจริยธรรม เช่น อคติ การปฏิบัติที่ไม่เป็นธรรม และความไม่โปร่งใส",
        "Examine the design and use of an AI tool for ethical problems such as bias, unfair treatment, and lack of transparency.",
        "เดิมซ้ำกับ C007a-S02 และ C009-S01 (ประเมินความถูกต้องและอคติของเครื่องมือ) เขียนใหม่ให้เหลือเฉพาะส่วนจริยธรรม ซึ่งเป็นเนื้อหาของ SAIL26-021; อีกสองข้อคงไว้")
cut("A-G8", "C002b-K02",
    "ความรู้เดียวกับ C001-K01 (หลักจริยธรรมของ AI) คงไว้ที่ C001; ประเด็นอคติและความเป็นส่วนตัวมีอยู่ใน C002b-K03 แล้ว")
cut("A-G9", "C005-S03",
    "งานเดียวกับ C002a-S02 (ประเมินความเหมาะสมของเครื่องมือ AI กับงาน) ซึ่งตัดไม่ได้เพราะเป็นข้อเดียวที่อ้างรายการสามข้อ")
cut("A-G10", "C056-A02",
    "ใกล้ C024-A02 (เปิดรับมุมมองของผู้มีส่วนได้ส่วนเสีย) ทั้งสองข้อโมเดลอนุมานเอง คงไว้ที่ C024 ซึ่งเป็นทักษะการมีส่วนร่วม")
cut("A-G11", "C022-K02",
    "ความรู้เดียวกับ C009-K01 (อคติของ AI ทำให้กลุ่มต่าง ๆ ได้ผลไม่เท่ากัน) คงไว้ที่ C009 ซึ่งเป็นทักษะความเป็นธรรม")

# ---- B. the same statement twice in one skill, same kind (8.5) ----
rewrite("B", "C026-S01",
        "แสวงหาและทำงานร่วมกับภาคีภายนอกเพื่อจัดการพัฒนาบุคลากรด้าน AI",
        "Find and work with external partners to deliver AI professional development for staff.",
        "รวม C026-S01 กับ C026-S03 ซึ่งมาจากรายการเดียวกัน (DEMATTHEWS26-021) เป็นข้อเดียว")
cut("B", "C026-S03", "รวมเข้ากับ C026-S01")
rewrite("B", "C057-S02",
        "จัดให้เครื่องมือ AI ที่ใช้ในการสอนและในงานปฏิบัติการสอดคล้องกับเป้าหมายการพัฒนาสถานศึกษา ลำดับความสำคัญของต้นสังกัดและของชาติ และมาตรฐานความเป็นส่วนตัวของข้อมูล",
        "Align AI tools used for teaching and for school operations with school improvement goals, district and national priorities, and data privacy standards.",
        "รวม C057-S02 (เครื่องมือด้านการสอน) กับ C057-S03 (เครื่องมือด้านปฏิบัติการ) เป็นข้อเดียวที่อ้างทั้งสองรายการ; C057-S03 เดิมยังใกล้เคียงถ้อยคำของแหล่ง",
        src="DEMATTHEWS26-013|DEMATTHEWS26-029")
cut("B", "C057-S03", "รวมเข้ากับ C057-S02")

# ---- C. an inferred attitude that only restates a skill statement of the same skill (8.5) ----
cut("C", "C033-A02", "ซ้ำเนื้อหาของ C033-S02 (ปฏิบัติตามนโยบาย AI ขององค์กร) และโมเดลอนุมานเอง")
cut("C", "C008b-A02", "ซ้ำเนื้อหาของ C008b-S01 (การเรียนรู้ที่ยึดผู้เรียนเป็นศูนย์กลาง) และโมเดลอนุมานเอง; C008b-A01 คงไว้เป็นทัศนคติของทักษะ")
cut("C", "C051-A02", "ซ้ำเนื้อหาของ C051-S02 และ C051-K01 (ทำให้ผู้ได้รับผลเข้าใจการตัดสินใจของ AI) และโมเดลอนุมานเอง; C051-A01 คงไว้")
cut("C", "C067-A02", "ซ้ำเนื้อหาของ C067-S02 (งานงบประมาณและการปฏิบัติตามกฎ) และโมเดลอนุมานเอง")
cut("C", "C035-A01", "ซ้ำเนื้อหาของ C035-S03 (ร่วมมือกับผู้เชี่ยวชาญ IT) และโมเดลอนุมานเอง")
cut("C", "C007a-A03", "ซ้ำเนื้อหาของ C007a-S02 (ประเมินเครื่องมือ AI) และโมเดลอนุมานเอง")
cut("C", "C026-A01", "ซ้ำเนื้อหาของ C026-S02 (ความร่วมมือกับภาคีภายนอก) และโมเดลอนุมานเอง; C026-A02 คงไว้")

# ---- D. English wording close to the source's own wording (ksa-overlap.csv, run >= 8 words) ----
D = "ถ้อยคำอังกฤษเดิมมีคำเรียงติดกัน %s คำตรงกับข้อความของแหล่ง เขียนใหม่ด้วยถ้อยคำของตนเอง เนื้อหาเดิม"
rewrite("D", "C018-K02", "อธิบายเงื่อนไขที่ช่วยให้บุคลากรได้ทดลองใช้ AI ร่วมกัน ประเมินผล และสะท้อนคิด",
        "Describe conditions that help staff try out AI together, judge the results, and reflect on them.", D % 10)
rewrite("D", "C067-S02", SAME, "Use AI tools to help track regulatory compliance, prepare budgets, and allocate resources.", D % 10)
rewrite("D", "C028-A01", "ใฝ่รู้ต่อความก้าวหน้าใหม่ ๆ ของเครื่องมือ แนวปฏิบัติ และจริยธรรมด้าน AI",
        "Stay curious about new developments in AI tools, working practices, and ethics.",
        (D % 9) + "; และทำให้ต่างจาก C028-S04 ซึ่งมาจากประโยคเดียวกันของแหล่ง")
rewrite("D", "C028-S04", SAME, "Set an example for colleagues by continuing to learn about AI tools, practices, and ethical issues.", D % 9)
rewrite("D", "C067-K01", SAME,
        "Identify which routine administrative work AI tools can take over, for example timetabling, attendance reports, and standard messages.", D % 9)
rewrite("D", "C067-S01", SAME,
        "Use AI tools to carry out routine administrative work automatically, such as timetabling, attendance reports, and standard messages.", D % 9)
rewrite("D", "C085-A03", SAME, "Value steady improvement and quick adjustment as AI technologies change.", D % 9)
rewrite("D", "C085-S03", "ทำงานเป็นรอบสั้น ๆ แบบคล่องตัว เพื่อให้โครงการทดลองด้าน AI ได้รับการทดสอบอย่างเพียงพอตั้งแต่ระยะเริ่มต้น",
        "Work in short, iterative cycles so that experimental AI initiatives are tested early and often enough.", D % 9)
rewrite("D", "C086-S03", SAME, "Set aside enough time and resources to test and evaluate at each stage of a project.", D % 9)
rewrite("D", "C003b-S03", SAME,
        "Carry out joint field research with other teachers and education specialists on problems of using AI in the classroom.", D % 8)
rewrite("D", "C007a-K03", SAME,
        "Explain how the purpose, programming, and training data of an AI system shape how autonomous, adaptive, and accurate it is.", D % 8)
rewrite("D", "C007a-S01", SAME, "Compare AI technologies, tools, and resources to judge whether and how AI suits a given task.", D % 8)
rewrite("D", "C008b-S01", SAME,
        "Encourage student-centred learning that draws on good practice with adaptive and generative AI tools.", D % 8)
rewrite("D", "C036-S04", "ออกแบบวิธีให้ข้อมูลป้อนกลับด้วย AI แบบใหม่ที่ส่งเสริมการเรียนรู้ด้วยตนเองของผู้เรียน และทำให้ข้อมูลป้อนกลับตอบสนองต่อผู้เรียนได้ดีขึ้น",
        "Design new ways of giving feedback with AI that build learners' self-direction and make feedback more responsive to learners.",
        (D % 8) + "; ข้อความไทยเดิมตกส่วนท้ายของประโยค จึงเขียนใหม่ด้วย")
rewrite("D", "C039-K03", SAME, "Explain that how AI is deployed and used determines its long-term effect on sustainability.", D % 8)

# ---- E. source items that no statement cites (06-ksa-drafting.md) ----
P.append(("E", "C001-S01", "cite", "", "", "+DEMATTHEWS26-002",
          "รายการ DEMATTHEWS26-002 (คุ้มครองข้อมูลและความเป็นส่วนตัวของผู้เรียน) ยังไม่มีข้อใดอ้าง เนื้อหาตรงกับ C001-S01 จึงเพิ่มการอ้างอิง ไม่แก้ข้อความ"))
P.append(("E", "C005-K05", "add",
          "อธิบายกระบวนการหลักในการทำงานของ AI ได้แก่ การรับรู้ การแทนความรู้และการให้เหตุผล การเรียนรู้ และการโต้ตอบกับมนุษย์อย่างเป็นธรรมชาติ",
          "Describe the main processes by which AI works: perceiving, representing and reasoning, learning, and interacting naturally with people.",
          "TPQIAI-003", "รายการ TPQIAI-003 (อธิบายการทำงานของ AI) ยังไม่มีข้อใดอ้าง และไม่มีข้อความรู้เดิมของ C005 ที่กล่าวถึงกระบวนการทั้งสี่"))

# ---- G. Thai and English texts that say different things (the one case seen; not a full check) ----
rewrite("G", "C001-A04", "เคารพกติกาขององค์กร กฎหมาย และความซื่อตรงทางวิชาการ แม้ในกรณีที่การใช้ AI จะสะดวกกว่า",
        "Respect institutional rules, laws, and academic integrity even when using AI would be more convenient.",
        "ข้อความไทยเดิมเขียนว่า \"อย่างสม่ำเสมอ\" ส่วนอังกฤษเขียนว่า \"แม้การใช้ AI จะสะดวกกว่า\" แก้ภาษาไทยให้ตรงกับอังกฤษ ข้อความอังกฤษคงเดิม")

# ---- F. a new skill: developing staff on AI ----
F = "ทักษะใหม่ (ข้อ F1)"
NEW = [
    ("K01", "ระบุเรื่องที่การพัฒนาบุคลากรด้าน AI ต้องครอบคลุม ได้แก่ การใช้อย่างมีจริยธรรม การรู้เท่าทันข้อมูล และการประยุกต์ใช้ในการสอน",
     "Identify the areas that staff development on AI needs to cover, including ethical use, data literacy, and applications in teaching.",
     "DEMATTHEWS26-018", "yes"),
    ("K02", "อธิบายเหตุผลที่การพัฒนาวิชาชีพด้าน Generative AI ต้องปรับให้เหมาะกับความต้องการและความสนใจที่ต่างกันของบุคลากร",
     "Explain why professional development on generative AI has to fit staff members' different needs and interests.",
     "GHAMRAWI25-017", "yes"),
    ("S01", "จัดการอบรมให้บุคลากรโดยมุ่งเป้าที่การใช้ AI อย่างมีจริยธรรม การรู้เท่าทันข้อมูล และการประยุกต์ใช้ AI ในการสอน",
     "Organise training for staff that targets ethical AI use, data literacy, and applications of AI in teaching.",
     "DEMATTHEWS26-018", "no"),
    ("S02", "จัดการพัฒนาวิชาชีพและการโค้ชที่ช่วยให้บุคลากรใช้ AI อย่างมีจริยธรรมและเกิดผลดีต่อการสอน",
     "Arrange professional development and coaching that help staff use AI ethically and to good effect in teaching.",
     "DEMATTHEWS26-015", "no"),
    ("S03", "จัดการพัฒนาวิชาชีพด้าน Generative AI หลายรูปแบบและหลายระดับ ให้เหมาะกับความต้องการและความสนใจของบุคลากรแต่ละคน",
     "Offer professional development on generative AI in different forms and levels so that it fits each staff member's needs and interests.",
     "GHAMRAWI25-017", "no"),
    ("A01", "เห็นคุณค่าของการพัฒนาศักยภาพบุคลากรในฐานะเงื่อนไขของการใช้ AI อย่างมีจริยธรรมและได้ผลในสถานศึกษา",
     "Value building staff capability as a condition for ethical and effective AI use in the institution.",
     "DEMATTHEWS26-015|DEMATTHEWS26-018", "yes"),
    ("A02", "เคารพความแตกต่างของบุคลากรในด้านความพร้อมและความสนใจต่อ AI",
     "Respect differences among staff in their readiness for and interest in AI.",
     "GHAMRAWI25-017", "yes"),
]
NEW_SKILL = {
    "unit": NEW_UNIT,
    "name_th": "การพัฒนาบุคลากรด้าน AI",
    "definition_th": "จัดการอบรม การโค้ช และการพัฒนาวิชาชีพด้าน AI ให้บุคลากร ให้ครอบคลุมการใช้ AI อย่างมีจริยธรรม การรู้เท่าทันข้อมูล และการใช้ AI ในการสอน และปรับให้เหมาะกับความต้องการที่ต่างกันของบุคลากร",
    "place": "4",
    "items": ["DEMATTHEWS26-015", "DEMATTHEWS26-018", "GHAMRAWI25-017"],
    "from": {"DEMATTHEWS26-015": "C001", "DEMATTHEWS26-018": "C001", "GHAMRAWI25-017": "C008a"},
}
INFERRED_NEW = {}
for code, th, en, src, inf in NEW:
    P.append(("F", "%s-%s" % (NEW_UNIT, code), "add", th, en, src, F))
    INFERRED_NEW["%s-%s" % (NEW_UNIT, code)] = inf
INFERRED_NEW["C005-K05"] = "no"

# rulings that change no statement
POLICY = [
    ("P1", "ข้อความรู้ที่เขียนเนื้อหาเดียวกับข้อทักษะในทักษะเดียวกัน (25 คู่ เช่น C067-K02 กับ C067-S02)",
     "คงไว้ทั้งสองข้อ และทำเครื่องหมายไว้ในข้อมูล",
     "ตามนิยามของขั้นที่ 7 การรู้ว่าทำอย่างไรกับการลงมือทำเป็นคนละประเภท; ถ้าตัดข้อความรู้ บางทักษะจะไม่เหลือข้อความรู้เลย (เช่น C067); ถ้าเขียนใหม่ต้องเติมเนื้อหาที่แหล่งไม่ได้เขียน ซึ่งสืบย้อนไม่ได้"),
    ("P2", "ข้อภาษาไทย 9 ข้อที่ไม่มีคำว่า AI",
     "ไม่แก้",
     "2 ข้อเป็นเรื่อง AI อยู่แล้วแต่ใช้คำเฉพาะ (machine learning, prompt); อีก 7 ข้อมาจากรายการต้นทางเรื่องข้อมูลหรือการทำงานแบบคล่องตัว ซึ่งแหล่งไม่ได้ผูกกับ AI การเติมคำว่า AI จะเป็นการเพิ่มเนื้อหาที่แหล่งไม่ได้เขียน"),
    ("P3", "ทัศนคติที่โมเดลอนุมานเอง (44 ข้อก่อนแก้)",
     "คงไว้พร้อมเครื่องหมาย inferred ยกเว้นข้อที่ตัดในกลุ่ม A และ C",
     "แหล่งส่วนใหญ่ไม่เขียนทัศนคติไว้ ถ้าตัดทั้งหมด 18 ทักษะจะไม่มีทัศนคติ; เครื่องหมาย inferred บอกผู้อ่านอยู่แล้วว่าข้อใดไม่ได้มาจากแหล่งโดยตรง"),
    ("P4", "รายการ EDUCAUSE24-007 ใน C008a ซึ่งไม่มีข้อใดอ้าง",
     "ไม่ร่างข้อใหม่ บันทึกไว้ว่าไม่ได้ใช้พร้อมเหตุผล",
     "รายการนี้ว่าด้วยการใช้ AI ในการเรียนของตนเอง ส่วน C008a ว่าด้วยการออกแบบการเรียนรู้ให้ผู้อื่น ร่างข้อจากรายการนี้จะไม่ตรงกับนิยามของทักษะ"),
]


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def words(s):
    return re.findall(r"[a-z0-9]+", s.lower())


def longest_run(a, b):
    best = 0
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0] * (len(b) + 1)
        for j, y in enumerate(b, 1):
            if x == y:
                cur[j] = prev[j - 1] + 1
                if cur[j] > best:
                    best = cur[j]
        prev = cur
    return best


def apply():
    ksa = read(os.path.join(OUT, "ksa-items.csv"))
    skills = {r["unit"]: r for r in read(os.path.join(OUT, "skills.csv"))}
    by = collections.OrderedDict((r["ksa_id"], dict(r)) for r in ksa)
    item_unit = {i: u for u, s in skills.items() for i in s["items"].split("|")}
    for i in NEW_SKILL["items"]:
        if item_unit.get(i) not in (NEW_SKILL["from"][i], NEW_UNIT):
            sys.exit("%s is not in %s" % (i, NEW_SKILL["from"][i]))
        item_unit[i] = NEW_UNIT
    problems, seen = [], collections.Counter()
    for group, kid, action, th, en, src, reason in P:
        seen[kid] += 1
        if action in ("cut", "rewrite", "cite") and kid not in by:
            problems.append("%s: no such statement" % kid)
            continue
        if action == "cut":
            by[kid]["status"] = "cut"
        elif action == "rewrite":
            r = by[kid]
            r["text_en"] = en
            if th:
                r["text_th"] = th
            if src:
                r["source_items"] = src
            r["status"] = "rewritten"
        elif action == "cite":
            r = by[kid]
            r["source_items"] = r["source_items"] + "|" + src.lstrip("+")
            r["status"] = "citation_added"
        elif action == "add":
            if kid in by:
                problems.append("%s: already exists" % kid)
            unit, code = kid.rsplit("-", 1)
            by[kid] = {"ksa_id": kid, "unit": unit, "kind": code[0], "text_th": th, "text_en": en,
                       "source_items": src, "evidence": "", "inferred": INFERRED_NEW[kid],
                       "evidence_of_an_item_not_cited": "", "model": "claude-fable-5-2",
                       "prompt_version": "fix-2026-12-16", "status": "added"}
    for kid, n in seen.items():
        if n > 1:
            problems.append("%s: %d proposals" % (kid, n))
    after = [r for r in by.values() if r["status"] != "cut"]
    for r in after:
        for i in r["source_items"].split("|"):
            if item_unit.get(i) != r["unit"]:
                problems.append("%s cites %s, which is in %s" % (r["ksa_id"], i, item_unit.get(i)))
    return ksa, by, after, item_unit, skills, problems


def cmd_check():
    ksa, by, after, item_unit, skills, problems = apply()
    acts = collections.Counter(a for _, _, a, _, _, _, _ in P)
    print("proposals %d | %s" % (len(P), dict(acts)))
    print("statements before %d | after %d | by kind after %s" % (
        len(ksa), len(after), dict(collections.Counter(r["kind"] for r in after))))
    cited_before = {i for r in ksa for i in r["source_items"].split("|")}
    cited_after = {i for r in after for i in r["source_items"].split("|")}
    print("source items cited before %d | after %d | lost %s | gained %s" % (
        len(cited_before), len(cited_after), sorted(cited_before - cited_after), sorted(cited_after - cited_before)))
    print("items in the framework not cited after: %s" % sorted(set(item_unit) - cited_after))
    per = collections.defaultdict(collections.Counter)
    for r in after:
        per[r["unit"]][r["kind"]] += 1
    units = sorted(set(skills) | {NEW_UNIT})
    low = [(u, dict(per[u])) for u in units if min(per[u][k] for k in "KSA") < 1]
    one = [(u, k) for u in units for k in "KSA" if per[u][k] == 1]
    print("skills with a kind left empty: %s" % low)
    print("skill and kind left with one statement: %s" % one)
    print("statements per skill after: min %d max %d" % (
        min(sum(per[u].values()) for u in units), max(sum(per[u].values()) for u in units)))
    print("inferred after %d of %d | attitudes inferred %d of %d" % (
        sum(r["inferred"] == "yes" for r in after), len(after),
        sum(r["inferred"] == "yes" and r["kind"] == "A" for r in after), sum(r["kind"] == "A" for r in after)))
    ev = read(os.path.join(ROOT, "evidence.csv"))
    items = read(os.path.join(ROOT, "items.csv"))
    texts = [(e["evidence_id"], words(e["text_orig"])) for e in ev if e["text_orig"]]
    texts += [(i["item_id"], words(i["name_orig"])) for i in items if i["name_orig"]]
    for group, kid, action, th, en, src, reason in P:
        if action not in ("rewrite", "add"):
            continue
        w = words(en)
        best = max(((longest_run(w, t), k) for k, t in texts), default=(0, ""))
        flags = []
        if best[0] >= 8:
            flags.append("shared run %d with %s" % best)
        if len(en.split()) > 25:
            flags.append("%d words" % len(en.split()))
        if not en.endswith("."):
            flags.append("no full stop")
        t = th or by[kid]["text_th"]
        if "AI" not in t:
            flags.append("Thai without AI")
        if flags:
            problems.append("%s: %s" % (kid, "; ".join(flags)))
    print("longest shared run of the new English texts with any stored source text: checked %d texts" % sum(
        1 for x in P if x[2] in ("rewrite", "add")))
    print("problems: %d" % len(problems))
    for p in problems:
        print("  " + p)
    return ksa, by, after, per


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def cmd_sheet():
    if os.path.exists(PROPOSALS):
        sys.exit("ksa-fix-proposals.csv exists: the proposals are frozen once the owner has been asked")
    ksa, by, after, per = cmd_check()
    orig = {r["ksa_id"]: r for r in ksa}
    skills = {r["unit"]: r for r in read(os.path.join(OUT, "skills.csv"))}
    name = lambda u: NEW_SKILL["name_th"] if u == NEW_UNIT else skills[u]["name_th"]
    rows, n = [], 0
    for group, kid, action, th, en, src, reason in P:
        n += 1
        rows.append({"row": n, "group": group, "ksa_id": kid, "action": action, "new_text_th": th, "new_text_en": en,
                     "source_items": src, "reason_th": reason, "drafted_by": "claude-fable-5-2", "drafted_at": "2026-12-16"})
    with open(PROPOSALS, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    TH = {"cut": "ตัด", "rewrite": "เขียนใหม่", "cite": "เพิ่มการอ้างอิง", "add": "เพิ่มข้อใหม่"}
    HEAD = collections.OrderedDict([
        ("A", "A. ข้อที่ซ้ำกันข้ามทักษะ"),
        ("B", "B. ข้อซ้ำในทักษะเดียวกัน ประเภทเดียวกัน"),
        ("C", "C. ทัศนคติที่โมเดลอนุมานเอง และซ้ำเนื้อหาของข้อทักษะในทักษะเดียวกัน"),
        ("D", "D. ข้อที่ถ้อยคำอังกฤษใกล้เคียงข้อความของแหล่ง"),
        ("E", "E. รายการต้นทางที่ยังไม่มีข้อใดอ้าง"),
        ("G", "G. ข้อความไทยกับอังกฤษไม่ตรงกัน"),
        ("F", "F. ทักษะใหม่: การพัฒนาบุคลากรด้าน AI"),
    ])
    L = []
    L.append("# ใบเสนอแก้ร่าง K/S/A หลังรายงานคุณภาพ")
    L.append("")
    L.append("ร่างโดย Claude (claude-fable-5-2) เมื่อ 2026-12-16 จากผลของขั้นที่ 7 และขั้นที่ 8 ทุกแถวเป็น**ข้อเสนอ** ยังไม่มีข้อใดถูกแก้ในข้อมูล เจ้าของงานเป็นผู้ตัดสิน")
    L.append("")
    L.append("**วิธีตอบ:** ตอบว่า \"ตามที่เสนอ\" ถ้ารับทุกแถว หรือระบุเฉพาะแถวที่เห็นต่าง เช่น \"ตามที่เสนอ ยกเว้นแถว 7 ให้คงไว้ และ P1 ให้ตัดข้อความรู้\"")
    L.append("")
    acts = collections.Counter(r["action"] for r in rows)
    L.append("## ภาพรวม")
    L.append("")
    L.append("| | จำนวน |")
    L.append("|---|---|")
    L.append("| ข้อในร่างตอนนี้ | %d |" % len(ksa))
    L.append("| เสนอตัด | %d |" % acts["cut"])
    L.append("| เสนอเขียนใหม่ (Claude เขียน) | %d |" % acts["rewrite"])
    L.append("| เสนอเพิ่มข้อใหม่ (Claude เขียน) | %d |" % acts["add"])
    L.append("| เสนอเพิ่มการอ้างอิงโดยไม่แก้ข้อความ | %d |" % acts["cite"])
    L.append("| ข้อในร่างถ้ารับทุกแถว | %d (K %d, S %d, A %d) |" % (
        len(after), sum(r["kind"] == "K" for r in after), sum(r["kind"] == "S" for r in after), sum(r["kind"] == "A" for r in after)))
    L.append("")
    L.append("หลักที่ใช้เสนอ:")
    L.append("")
    L.append("1. ทัศนคติหรือความรู้ทั่วไปที่เขียนซ้ำในหลายทักษะ คงไว้ในทักษะเดียวที่ตรงเรื่องที่สุด ข้อที่ผูกกับงานเฉพาะของทักษะคงไว้")
    L.append("2. ไม่ตัดข้อใดถ้าทำให้รายการต้นทางที่เคยถูกอ้างไม่มีข้อใดอ้าง (สคริปต์ตรวจแล้ว)")
    L.append("3. ทุกทักษะยังมีครบทั้งความรู้ ทักษะ และทัศนคติ อย่างน้อยประเภทละหนึ่งข้อ")
    L.append("4. ข้อที่เขียนใหม่คงเนื้อหาและการอ้างอิงเดิม เว้นแต่ระบุไว้")
    L.append("")
    for g, title in HEAD.items():
        L.append("## " + title)
        L.append("")
        if g == "F":
            s = NEW_SKILL
            L.append("**F1. เสนอตั้งทักษะใหม่** (รับหรือไม่รับทั้งชุด)")
            L.append("")
            L.append("| | |")
            L.append("|---|---|")
            L.append("| ชื่อ | %s |" % s["name_th"])
            L.append("| นิยาม | %s |" % s["definition_th"])
            L.append("| ตำแหน่ง | ผู้บริหารด้านการศึกษา (รายการทั้งสามมาจากแหล่งของผู้บริหาร) |")
            L.append("| รายการต้นทาง | %s |" % ", ".join("%s (ย้ายจาก %s)" % (i, s["from"][i]) for i in s["items"]))
            L.append("| แหล่งอิสระ | 2 (DEMATTHEWS26, GHAMRAWI25) |")
            L.append("")
            L.append("เหตุผล: ช่องว่างนี้พบจากสามทาง (ขั้นที่ 6, ขั้นที่ 7 และการเทียบกับ ISTE ในขั้นที่ 8) รายการทั้งสามอยู่ในทักษะที่ไม่ตรงเรื่อง (จริยธรรม และการออกแบบการเรียนรู้) และไม่มีข้อใดในร่างอ้าง การย้ายจึงไม่กระทบข้ออื่น")
            L.append("")
            L.append("ข้อนี้เป็นการเปลี่ยนโครงสร้างหลังขั้นที่ 6 ปิดแล้ว จึงเป็นการตัดสินที่ต้องมีเหตุผลกำกับ **ถ้าไม่รับ:** รายการทั้งสามอยู่ที่เดิมและบันทึกว่าไม่ได้ใช้ ช่องว่างนี้จะอยู่ในข้อจำกัดของกรอบ")
            L.append("")
        if g == "A":
            L.append("11 กลุ่ม 39 ข้อ (รายงานคุณภาพ ข้อ 8.4) ข้อที่ไม่อยู่ในตารางนี้เสนอให้คงไว้")
            L.append("")
        L.append("| แถว | ข้อ | ทักษะ | ข้อเสนอ | ข้อความเดิม | ข้อความใหม่ | เหตุผล |")
        L.append("|---|---|---|---|---|---|---|")
        for r in rows:
            if not r["group"].startswith(g):
                continue
            kid = r["ksa_id"]
            unit = kid.rsplit("-", 1)[0]
            o = orig.get(kid)
            old = "%s<br>*%s*" % (o["text_th"], o["text_en"]) if o else "(ไม่มี)"
            if r["action"] in ("rewrite", "add"):
                new_th = r["new_text_th"] or (o["text_th"] + " (ภาษาไทยคงเดิม)")
                new = "%s<br>*%s*" % (new_th, r["new_text_en"])
                if r["source_items"]:
                    new += "<br>อ้าง: " + r["source_items"].replace("|", ", ")
                if r["action"] == "add":
                    new += "<br>" + ("โมเดลไม่ได้ร่าง Claude อนุมานจากรายการ" if INFERRED_NEW[kid] == "yes" else "จากรายการต้นทางโดยตรง")
            elif r["action"] == "cite":
                new = "ข้อความคงเดิม เพิ่มการอ้างอิง " + r["source_items"].lstrip("+")
            else:
                new = ""
            L.append("| %d | %s | %s | **%s** | %s | %s | %s |" % (
                r["row"], kid, name(unit), TH[r["action"]], old, new, r["reason_th"]))
        L.append("")
    L.append("## P. เรื่องที่เสนอให้ไม่แก้ข้อความ")
    L.append("")
    L.append("| รหัส | เรื่อง | ข้อเสนอ | เหตุผล |")
    L.append("|---|---|---|---|")
    for code, what, prop, why in POLICY:
        L.append("| %s | %s | **%s** | %s |" % (code, what, prop, why))
    L.append("")
    L.append("## ทักษะที่เปลี่ยนมากที่สุดถ้ารับทุกแถว")
    L.append("")
    before = collections.defaultdict(collections.Counter)
    for r in ksa:
        before[r["unit"]][r["kind"]] += 1
    ch = sorted(((sum(before[u].values()) - sum(per[u].values()), u) for u in before), reverse=True)
    L.append("| ทักษะ | ก่อน (K/S/A) | หลัง (K/S/A) |")
    L.append("|---|---|---|")
    for d, u in ch:
        if d >= 2:
            L.append("| %s %s | %d/%d/%d | %d/%d/%d |" % (u, name(u), before[u]["K"], before[u]["S"], before[u]["A"],
                                                 per[u]["K"], per[u]["S"], per[u]["A"]))
    L.append("")
    one = sorted(u for u in per if per[u]["A"] == 1)
    L.append("ทักษะที่จะเหลือทัศนคติข้อเดียว (%d ทักษะ): %s" % (len(one), ", ".join(one)))
    L.append("")
    L.append("## สิ่งที่ใบเสนอนี้ไม่ได้ทำ")
    L.append("")
    L.append("- คู่ที่คะแนนความคล้ายระหว่าง 0.90 ถึง 0.93 ยังไม่ได้อ่าน อาจมีข้อซ้ำเหลืออยู่")
    L.append("- ไม่ได้ตรวจทีละข้อว่าข้อความไทยกับอังกฤษของทั้ง 379 ข้อตรงกัน")
    L.append("- ไม่ได้ตรวจทีละข้อว่าเนื้อหาตรงกับที่แหล่งเขียน ซึ่งเป็นงานของผู้อ่านที่เป็นคน")
    L.append("- ช่องว่างอื่นจากรายงานคุณภาพ (สุขภาวะ ความมั่นใจ การปรับระดับความไว้วางใจ การเข้าถึง) ไม่มีรายการต้นทางพอจะตั้งทักษะ จึงไม่เสนอ")
    L.append("")
    with open(SHEET, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print("wrote ksa-fix-proposals.csv | rows %d | sha256 %s" % (len(rows), sha(PROPOSALS)))
    print("wrote %s | sha256 %s" % (os.path.relpath(SHEET, os.path.dirname(os.path.dirname(ROOT))), sha(SHEET)))


MERGED = {"C026-S01": "C026-S03", "C057-S02": "C057-S03"}   # kept statement: the one merged into it
P7_SHA = "e3055647"


def cmd_apply(order):
    """write the revised out/ksa-items.csv after the owner accepted the proposals"""
    if not order:
        sys.exit("apply needs the owner's words: apply --order \"...\"")
    src = os.path.join(OUT, "ksa-items.csv")
    p7 = os.path.join(OUT, "ksa-items-p7.csv")
    if "revision" in read(src)[0]:
        sys.exit("out/ksa-items.csv is already revised")
    if not sha(src).startswith(P7_SHA):
        sys.exit("out/ksa-items.csv is not the Step 7 file")
    frozen = [(r["group"], r["ksa_id"], r["action"], r["new_text_th"], r["new_text_en"], r["source_items"], r["reason_th"])
              for r in read(PROPOSALS)]
    if frozen != [tuple(x) for x in P]:
        sys.exit("the proposals in this file differ from ksa-fix-proposals.csv, which the owner saw")
    ksa, by, after, item_unit, skills, problems = apply()
    if problems:
        sys.exit("problems: %s" % problems)
    orig = {r["ksa_id"]: r for r in ksa}
    ev_of = collections.defaultdict(list)
    for e in read(os.path.join(ROOT, "evidence.csv")):
        ev_of[e["item_id"]].append(e["evidence_id"])
    pairs = read(os.path.join(OUT, "ksa-pairs.csv"))
    mirror = collections.defaultdict(list)
    for r in pairs:
        if r["same_skill"] == "yes" and min(float(r["score_en"]), float(r["score_th"])) >= 0.93 \
                and {r["kind_a"], r["kind_b"]} == {"K", "S"}:
            k, s_ = (r["a"], r["b"]) if r["kind_a"] == "K" else (r["b"], r["a"])
            for kept, gone in MERGED.items():
                if s_ == gone:
                    s_ = kept
            if s_ not in mirror[k]:
                mirror[k].append(s_)
    alive = {r["ksa_id"] for r in after}
    for r in after:
        kid, st_ = r["ksa_id"], r["status"]
        r["revision"] = st_ if st_ in ("rewritten", "citation_added", "added") else ""
        r["revised_by"] = "claude-fable-5-2" if r["revision"] else ""
        r["status"] = "draft"
        e = [x for x in r["evidence"].split("|") if x]
        if kid in MERGED:
            e += [x for x in orig[MERGED[kid]]["evidence"].split("|") if x and x not in e]
        if st_ in ("added", "citation_added"):
            cited = r["source_items"].split("|") if st_ == "added" else [x for x in r["source_items"].split("|")
                                                                       if x not in orig[kid]["source_items"].split("|")]
            e += [x for i in cited for x in ev_of[i] if x not in e]
        r["evidence"] = "|".join(e)
        r["mirror_of"] = "|".join(x for x in mirror.get(kid, []) if x in alive)
    # order: as in Step 7; an added statement follows the last statement of its skill and kind
    out = [r for r in after if r["status"] == "draft" and r["revision"] != "added"]
    for r in [x for x in after if x["revision"] == "added"]:
        pos = [i for i, x in enumerate(out) if x["unit"] == r["unit"] and x["kind"] == r["kind"]]
        if not pos:
            pos = [i for i, x in enumerate(out) if x["unit"] == r["unit"]]
        out.insert(pos[-1] + 1 if pos else len(out), r)
    order_k = {"K": 0, "S": 1, "A": 2}
    n001 = sorted([r for r in out if r["unit"] == NEW_UNIT], key=lambda r: (order_k[r["kind"]], r["ksa_id"]))
    out = [r for r in out if r["unit"] != NEW_UNIT] + n001
    import shutil
    if not os.path.exists(p7):
        shutil.copyfile(src, p7)
    fields = list(ksa[0].keys()) + ["revision", "revised_by", "mirror_of"]
    with open(src, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out)
    log = []
    for n, (group, kid, action, th, en, src_items, reason) in enumerate(P, 1):
        o, a_ = orig.get(kid), by.get(kid)
        log.append({"row": n, "group": group, "ksa_id": kid, "action": action,
                    "before_th": o["text_th"] if o else "", "before_en": o["text_en"] if o else "",
                    "before_source_items": o["source_items"] if o else "",
                    "after_th": "" if action == "cut" else a_["text_th"], "after_en": "" if action == "cut" else a_["text_en"],
                    "after_source_items": "" if action == "cut" else a_["source_items"],
                    "reason_th": reason, "drafted_by": "claude-fable-5-2", "decided_by": "owner",
                    "owner_words": order, "decided_at": "2026-12-16"})
    with open(os.path.join(OUT, "ksa-revision.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(log[0].keys()))
        w.writeheader()
        w.writerows(log)
    with open(os.path.join(OUT, "ksa-items-not-used.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["item_id", "unit", "reason_th", "basis", "decided_by", "decided_at"])
        w.writerow(["EDUCAUSE24-007", "C008a", POLICY[3][3], "stage-d-ksa-fix-sheet.md P4", "owner", "2026-12-16"])
    print("wrote out/ksa-items.csv | statements %d | revision %s | with mirror_of %d | sha256 %s" % (
        len(out), dict(collections.Counter(r["revision"] or "unchanged" for r in out)),
        sum(1 for r in out if r["mirror_of"]), sha(src)))
    print("kept out/ksa-items-p7.csv | sha256 %s" % sha(p7))
    print("wrote out/ksa-revision.csv | rows %d | sha256 %s" % (len(log), sha(os.path.join(OUT, "ksa-revision.csv"))))
    print("statements without evidence ids: %d" % sum(1 for r in out if not r["evidence"]))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "check":
        cmd_check()
    elif cmd == "sheet":
        cmd_sheet()
    elif cmd == "apply":
        cmd_apply(sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == "--order" else "")
    else:
        sys.exit(__doc__)
