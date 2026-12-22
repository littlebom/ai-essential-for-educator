# ภาพรวมข้อมูล ณ ตอนนี้: AI Essential for Educator

สร้างเมื่อ 2026-12-16 16:53 จาก `structure-decisions.csv` (281 แถว) ด้วย `tools/snapshot.py`

**สถานะ: โครงสร้างหลังขั้นที่ 6 (ทบทวนโครงสร้าง) ยังไม่มี K/S/A และยังไม่ผ่านผู้เชี่ยวชาญ**

- ชื่อและคำนิยามของทักษะเป็นร่างของ Claude ที่เจ้าของงานรับแล้ว คำนิยามบอกขอบเขตของทักษะ ไม่ใช่ข้อความ K/S/A
- จัดทักษะลงแกนร่วมและ 5 อาชีพแล้วตามคำตัดสินของเจ้าของงาน (คำแนะนำร่างโดย Claude) คอลัมน์ "อาชีพของรายการ" คืออาชีพของแหล่งต้นทาง
- อาชีพของแหล่ง DP24 กำหนดเป็น แกนร่วม ตามคำตัดสินของเจ้าของงาน (ใน `items.csv` ยังเป็น unassigned)
- ยังไม่มีข้อความ K/S/A ของแต่ละทักษะ (ขั้นที่ 7 ซึ่งต้องมีคำสั่งรันจากเจ้าของงาน)

## ตัวเลขรวม

| | จำนวน |
|---|---|
| แหล่ง (กรอบสมรรถนะ) ที่มีรายการในโครงสร้าง | 23 |
| รายการที่สกัดได้ใน `items.csv` | 319 |
| รายการที่อยู่ในโครงสร้าง | 300 |
| ทักษะในกรอบ | 44 |
| ทักษะในกรอบที่มีแหล่งอิสระตั้งแต่ 2 แหล่ง | 40 |
| ทักษะในกรอบที่มีแหล่งอิสระเดียว (คงไว้โดยมีเหตุผล หรือยังรอตัดสิน) | 4 |
| รายการที่อยู่ในทักษะของกรอบ | 272 |
| รายการที่ไม่รับเข้ากรอบ (เก็บไว้พร้อมเหตุผล) | 28 |
| รายการเดี่ยวที่ยังไม่ได้ตัดสิน | 0 |

รายการแยกตามอาชีพของแหล่ง:

| อาชีพ | รายการในโครงสร้าง | อยู่ในทักษะของกรอบ | ไม่รับหรือยังไม่ตัดสิน |
|---|---|---|---|
| แกนร่วม | 101 | 92 | 9 |
| นักวิชาการศึกษา | 30 | 19 | 11 |
| นักการศึกษา (รวมครูผู้สอน) | 49 | 47 | 2 |
| ผู้บริหารด้านการศึกษา | 58 | 52 | 6 |
| อาจารย์มหาวิทยาลัยสายการศึกษา | 31 | 31 | 0 |
| บัณฑิตครุศาสตร์/ศึกษาศาสตร์ | 22 | 22 | 0 |
| บัณฑิตและนักการศึกษา | 9 | 9 | 0 |

## การจัดลงแกนร่วมและอาชีพ

| จัดลง | จำนวนทักษะ | รายการต้นทาง |
|---|---|---|
| แกนร่วม | 24 | 187 |
| นักวิชาการศึกษา + นักการศึกษา | 1 | 2 |
| นักวิชาการศึกษา + ผู้บริหาร | 6 | 20 |
| นักการศึกษา | 2 | 4 |
| นักการศึกษา + อาจารย์ + บัณฑิต | 1 | 28 |
| นักการศึกษา + บัณฑิต | 1 | 1 |
| ผู้บริหาร | 7 | 24 |
| ผู้บริหาร + อาจารย์ | 1 | 3 |
| บัณฑิต | 1 | 3 |

| อาชีพ | แกนร่วม | ทักษะนอกแกนร่วม | รวม |
|---|---|---|---|
| นักวิชาการศึกษา | 24 | 7 | 31 |
| นักการศึกษา (รวมครูผู้สอน) | 24 | 5 | 29 |
| ผู้บริหารด้านการศึกษา | 24 | 14 | 38 |
| อาจารย์มหาวิทยาลัยสายการศึกษา | 24 | 2 | 26 |
| บัณฑิตครุศาสตร์/ศึกษาศาสตร์ | 24 | 3 | 27 |

## ทักษะในกรอบ (44 ทักษะ)

แหล่งอิสระ: INSAARD26, UNESCO-T และ UNESCO-S นับเป็นแหล่งเดียว

| # | รหัส | ชื่อ | จัดลง | รายการ | แหล่งอิสระ | อาชีพของรายการ |
|---|---|---|---|---|---|---|
| 1 | C001 | การใช้ AI อย่างมีจริยธรรม ปลอดภัย และเป็นไปตามกติกา | แกนร่วม | 37 | 17 | แกนร่วม 11, นักวิชาการศึกษา 3, นักการศึกษา 7, ผู้บริหาร 4, อาจารย์ 6, บัณฑิต 4, บัณฑิต+นักการศึกษา 2 |
| 2 | C008a | การออกแบบและจัดการเรียนรู้โดยใช้ AI | นักการศึกษา + อาจารย์ + บัณฑิต | 28 | 9 | แกนร่วม 1, นักการศึกษา 14, อาจารย์ 8, บัณฑิต 3, บัณฑิต+นักการศึกษา 2 |
| 3 | C005 | ความเข้าใจพื้นฐานเกี่ยวกับ AI | แกนร่วม | 20 | 11 | แกนร่วม 10, นักวิชาการศึกษา 2, นักการศึกษา 2, ผู้บริหาร 1, อาจารย์ 3, บัณฑิต 1, บัณฑิต+นักการศึกษา 1 |
| 4 | C003a | การเลือกและใช้เครื่องมือ AI ในงาน | แกนร่วม | 17 | 9 | แกนร่วม 10, นักการศึกษา 2, อาจารย์ 3, บัณฑิต 2 |
| 5 | C002b | อำนาจและความรับผิดชอบของมนุษย์ และการพิจารณาเชิงจริยธรรมต่อ AI | แกนร่วม | 16 | 8 | แกนร่วม 8, นักวิชาการศึกษา 1, นักการศึกษา 4, ผู้บริหาร 1, อาจารย์ 1, บัณฑิต 1 |
| 6 | C002a | การตรวจสอบและประเมินผลลัพธ์จาก AI | แกนร่วม | 11 | 8 | แกนร่วม 4, นักวิชาการศึกษา 1, ผู้บริหาร 1, อาจารย์ 2, บัณฑิต 3 |
| 7 | C004a | ความชำนาญในการใช้เครื่องมือ AI สร้างสรรค์งาน | แกนร่วม | 10 | 9 | แกนร่วม 3, นักวิชาการศึกษา 1, นักการศึกษา 2, ผู้บริหาร 1, อาจารย์ 1, บัณฑิต 1, บัณฑิต+นักการศึกษา 1 |
| 8 | C013a | การใช้ AI เพื่อการพัฒนาวิชาชีพและการเรียนรู้ร่วมกัน | แกนร่วม | 10 | 5 | นักการศึกษา 4, ผู้บริหาร 1, อาจารย์ 1, บัณฑิต 3, บัณฑิต+นักการศึกษา 1 |
| 9 | C009 | ความเป็นธรรม ความทั่วถึง และความรับผิดชอบต่อสังคมในการใช้ AI | แกนร่วม | 9 | 5 | แกนร่วม 4, นักการศึกษา 1, ผู้บริหาร 3, บัณฑิต 1 |
| 10 | C004b | การออกแบบ ปรับแต่ง และพัฒนาเครื่องมือ AI | แกนร่วม | 6 | 4 | แกนร่วม 4, นักการศึกษา 2 |
| 11 | C010b | การรู้ข้อจำกัดและประเมินผลของการใช้ AI | แกนร่วม | 6 | 4 | แกนร่วม 4, อาจารย์ 1, บัณฑิต+นักการศึกษา 1 |
| 12 | C024 | การมีส่วนร่วมของผู้มีส่วนได้ส่วนเสียในการนำ AI มาใช้ | ผู้บริหาร | 6 | 2 | ผู้บริหาร 6 |
| 13 | C007a | การประเมินและคัดเลือกเทคโนโลยี AI ให้เหมาะกับงาน | แกนร่วม | 5 | 5 | แกนร่วม 2, นักการศึกษา 2, ผู้บริหาร 1 |
| 14 | C016 | การวิเคราะห์ ตีความ และใช้ข้อมูลประกอบการตัดสินใจ | แกนร่วม | 5 | 4 | แกนร่วม 1, นักวิชาการศึกษา 2, นักการศึกษา 1, ผู้บริหาร 1 |
| 15 | C018 | การสร้างวัฒนธรรมการทดลองและนวัตกรรมด้าน AI | นักวิชาการศึกษา + ผู้บริหาร | 5 | 3 | นักวิชาการศึกษา 1, ผู้บริหาร 4 |
| 16 | C019 | การใช้ AI เพื่อการวิจัย | แกนร่วม | 5 | 3 | แกนร่วม 2, อาจารย์ 3 |
| 17 | C020 | ความเข้าใจผลกระทบของ AI ต่อสังคมและวัฒนธรรม | แกนร่วม | 5 | 3 | แกนร่วม 4, นักการศึกษา 1 |
| 18 | C023 | การพิจารณาว่าควรใช้ AI กับงานใดและอย่างไร | แกนร่วม | 4 | 3 | แกนร่วม 4 |
| 19 | C049 | การตัดสินใจเชิงบริหารโดยใช้ผลวิเคราะห์จาก AI ร่วมกับวิจารณญาณของมนุษย์ | ผู้บริหาร | 4 | 3 | ผู้บริหาร 4 |
| 20 | C057 | การจัดให้การใช้ AI สอดคล้องกับเป้าหมายและค่านิยมของสถานศึกษา | ผู้บริหาร | 4 | 2 | ผู้บริหาร 4 |
| 21 | C008b | การส่งเสริมการใช้ AI อย่างสร้างสรรค์ในสถานศึกษา | นักวิชาการศึกษา + ผู้บริหาร | 3 | 3 | นักวิชาการศึกษา 1, ผู้บริหาร 2 |
| 22 | C028 | การเรียนรู้เรื่อง AI อย่างต่อเนื่อง | ผู้บริหาร + อาจารย์ | 3 | 3 | ผู้บริหาร 2, อาจารย์ 1 |
| 23 | C031 | ความเข้าใจบทบาทของข้อมูลใน AI | แกนร่วม | 3 | 2 | แกนร่วม 3 |
| 24 | C032 | การประยุกต์ใช้ AI ตามเป้าหมายและบริบท | แกนร่วม | 3 | 2 | แกนร่วม 2, อาจารย์ 1 |
| 25 | C034 | การจัดการและลดความเสี่ยงจาก AI | แกนร่วม | 3 | 3 | แกนร่วม 2, นักวิชาการศึกษา 1 |
| 26 | C036 | การวิเคราะห์ข้อมูลการเรียนรู้และให้ข้อมูลป้อนกลับด้วย AI | นักการศึกษา | 3 | 2 | นักการศึกษา 3 |
| 27 | C045 | การตรวจสอบและทดสอบระบบ AI เพื่อปรับปรุง | แกนร่วม | 3 | 2 | แกนร่วม 3 |
| 28 | C047 | การประเมินผลและความคุ้มค่าของการนำ AI มาใช้ในองค์กร | นักวิชาการศึกษา + ผู้บริหาร | 3 | 3 | แกนร่วม 1, นักวิชาการศึกษา 1, ผู้บริหาร 1 |
| 29 | C056 | การกำหนดวิสัยทัศน์ร่วมด้าน AI | ผู้บริหาร | 3 | 2 | ผู้บริหาร 3 |
| 30 | C067 | การใช้ AI ในงานบริหารและงานปฏิบัติการ | นักวิชาการศึกษา + ผู้บริหาร | 3 | 2 | นักวิชาการศึกษา 1, ผู้บริหาร 2 |
| 31 | C085 | การปรับกลยุทธ์อย่างยืดหยุ่นเพื่อนำ AI มาใช้ | นักวิชาการศึกษา + ผู้บริหาร | 3 | 2 | นักวิชาการศึกษา 2, ผู้บริหาร 1 |
| 32 | C086 | การนำร่องขนาดเล็กก่อนขยายผล | นักวิชาการศึกษา + ผู้บริหาร | 3 | 2 | นักวิชาการศึกษา 1, ผู้บริหาร 2 |
| 33 | C095 | การใช้ AI กำกับการเรียนรู้ของตนเอง | บัณฑิต | 3 | 1 | บัณฑิต 3 |
| 34 | N001 | การพัฒนาบุคลากรด้าน AI | ผู้บริหาร | 3 | 2 | ผู้บริหาร 3 |
| 35 | C021 | การตระหนักรู้บทบาทและอิทธิพลของ AI ในชีวิตประจำวัน | แกนร่วม | 2 | 2 | แกนร่วม 2 |
| 36 | C022 | ความเข้าใจเรื่องอคติของ AI | แกนร่วม | 2 | 2 | แกนร่วม 2 |
| 37 | C026 | การสร้างความร่วมมือกับภาคีภายนอกด้าน AI | ผู้บริหาร | 2 | 2 | ผู้บริหาร 2 |
| 38 | C030 | การจำแนกประเภทของ AI | แกนร่วม | 2 | 2 | แกนร่วม 2 |
| 39 | C033 | ความเข้าใจนโยบายและธรรมาภิบาลด้าน AI | แกนร่วม | 2 | 2 | แกนร่วม 2 |
| 40 | C035 | การวิเคราะห์และแก้ปัญหาในการใช้เทคโนโลยี AI และดิจิทัล | นักวิชาการศึกษา + นักการศึกษา | 2 | 2 | นักวิชาการศึกษา 1, นักการศึกษา 1 |
| 41 | C051 | ความโปร่งใสของการตัดสินใจที่ใช้ AI | ผู้บริหาร | 2 | 2 | ผู้บริหาร 2 |
| 42 | C003b | การวิจัยภาคสนามเรื่องการใช้ AI ในการศึกษา | นักการศึกษา | 1 | 1 | นักการศึกษา 1 |
| 43 | C039 | ความเข้าใจผลกระทบของ AI ต่อสิ่งแวดล้อม | แกนร่วม | 1 | 1 | แกนร่วม 1 |
| 44 | C109 | การเตรียมผู้เรียนให้ใช้ Generative AI เป็น | นักการศึกษา + บัณฑิต | 1 | 1 | บัณฑิต+นักการศึกษา 1 |

## รายการในแต่ละทักษะ

### 1. การใช้ AI อย่างมีจริยธรรม ปลอดภัย และเป็นไปตามกติกา (C001)

**คำนิยาม:** ใช้ AI โดยยึดหลักจริยธรรม คุ้มครองข้อมูลส่วนบุคคลและความปลอดภัย เคารพลิขสิทธิ์และความซื่อตรงทางวิชาการ ปฏิบัติตามกฎหมายและมาตรฐานที่เกี่ยวข้อง และร่วมกำหนดนโยบายและกติกาการใช้ AI ของตนเอง ชั้นเรียน หรือองค์กร

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

37 รายการ | แหล่งอิสระ 17 | ชื่อตามคำตัดสินแถว 147 (owner; ร่างโดย Claude) | ประกอบจาก C001+C006+C012+C074+C060+C062+C078+C052+C119

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| DEMATTHEWS26-002 | DEMATTHEWS26 | ผู้บริหาร | protect student data and privacy | Protects student data and privacy when AI tools are used. |
| DP24-003 | DP24 | แกนร่วม | Data Privacy & Security | Recognises how AI-enabled tools collect, use and share personal data and takes steps to protect that data. |
| EDUCAUSE24-010 | EDUCAUSE24 | แกนร่วม | Responsible Use of AI | Uses AI ethically in academic work with awareness of data privacy, possible bias and proper handling of AI-generated content. |
| EDUCAUSE24-022 | EDUCAUSE24 | อาจารย์ | Responsible Use of AI | Uses AI ethically in academic work with awareness of data privacy, possible bias and proper handling of AI-generated content. |
| EDUCAUSE24-034 | EDUCAUSE24 | นักวิชาการศึกษา | Responsible Use of AI | Uses generative AI ethically at work, understanding why transparency and accountability matter in AI-assisted tasks. |
| GAICSTR25-002 | GAICSTR25 | อาจารย์ | GenAI Ethics (AIE) | Protects sensitive content and personal information when using generative AI and teaches students to use it safely and responsibly. |
| IJEM26-002 | IJEM26 | ผู้บริหาร | Ethical and responsible leadership | Leads the use of AI ethically and responsibly by attending to bias, transparency, data privacy, fairness and accountability. |
| INSAARD26-005 | INSAARD26 | บัณฑิต | Safe and Responsible Use | Uses AI safely and appropriately by taking care not to disclose personal data through AI systems and by weighing possible risks before use. |
| SAIL26-028 | SAIL26 | แกนร่วม | Safe and Responsible Use of AI | Uses AI tools responsibly, questions their assumptions and limits, and applies ethical frameworks to judge their effects on people and society. |
| TAICS24-004 | TAICS24 | นักการศึกษา | AI ethics (AIE) | Teaches students ethics and safe, responsible behaviour with AI tools, protects sensitive content such as exams, grades and personal data from AI tools, and looks after own health and well-being while using AI. |
| TGAIC25-005 | TGAIC25 | บัณฑิต+นักการศึกษา | Risk and ethical awareness of GenAI in education (REA) | Understands AI regulations, the risks of GenAI and own role in responsible use, applies rules such as copyright, plagiarism and academic integrity, and guides students to evaluate GenAI output critically. |
| UNESCO-CS22-013 | UNESCO-CS22 | นักวิชาการศึกษา | Privacy and security | Understands privacy and security issues and threats, manages information safely with protective tools, and designs government strategies and policies that address privacy and security concerns. |
| UNESCO-S-006 | UNESCO-S | แกนร่วม | Safe and responsible use | Uses AI responsibly in line with ethical principles and local regulations, protects personal data so that it is handled only with informed consent, and guards own and peers' safety against typical AI incidents and system-specific risks. |
| UNESCO-T-007 | UNESCO-T | นักการศึกษา | Safe and responsible use | Applies ethical rules for safe and responsible AI use, including data privacy, intellectual property and other legal requirements, when evaluating and using AI tools, data and AI-generated content in education. |
| UZHETH25-008 | UZHETH25 | อาจารย์ | C-2: Data Protection and Security in the Use of AI | Knows data protection and security requirements and risks in the use of AI, applies protective measures in practice, and implements and promotes high standards of privacy-compliant and secure AI use. |
| YOON26-016 | YOON26 | นักการศึกษา | AI–Digital Privacy Protection Competency | Manages personal information accessed through AI-digital use in line with policies and laws, diagnoses problems in personal data management and suggests improvements, and guides learners on protecting personal information. |
| ZOU25-004 | ZOU25 | นักการศึกษา | Managing AI-generated digital resources | Organises, protects and shares AI-generated digital resources so that they are accessible to all learners and respect data privacy, copyright, open licences and digital ethics. |
| AILIT26-011 | AILIT26 | แกนร่วม | Create with AI 4: Analyse how AI can safeguard or violate content authenticity and intellectual property. | Assesses how AI-generated content affects authenticity, copyright and creators' rights, and applies attribution, permission or non-use accordingly in own work. |
| EDUCAUSE24-012 | EDUCAUSE24 | แกนร่วม | Vigilance in AI Application | Stays alert to ethical concerns while using AI and is transparent about it, including declaring and citing AI-assisted work. |
| EDUCAUSE24-024 | EDUCAUSE24 | อาจารย์ | Vigilance in AI Application | Stays alert to ethical concerns while using AI and is transparent about it, including declaring and citing AI-assisted work. |
| INSAARD26-004 | INSAARD26 | บัณฑิต | Ethical Principles | Knows the ethical principles for using AI and applies them by respecting other people's rights, privacy and dignity and by using AI transparently and with academic honesty. |
| MAILSPT26-001 | MAILSPT26 | บัณฑิต | Ethical Use | Uses AI tools in coursework honestly by following course rules and academic integrity policies, doing independent work where required, and not presenting AI-generated work as their own. |
| PINGMUANG26-004 | PINGMUANG26 | บัณฑิต+นักการศึกษา | AI Ethical Use | Uses AI ethically and critically by respecting copyright, privacy, institutional rules and provider conditions, disclosing AI use, supervising learners' use, and thinking independently before turning to AI. |
| TPQIAI-010 | TPQIAI | แกนร่วม | Comply with ethics and laws related to AI | Follows AI ethics principles and the relevant Thai laws, such as those on defamation, liability, copyright, computer crime, personal data, labour and electronic transactions, when using AI. |
| UNESCO-S-002 | UNESCO-S | แกนร่วม | Embodied ethics | Understands the basic ethical issues of AI and its potential impact on human rights, social justice, inclusion, equity and climate change, and applies key ethical principles (do no harm, proportionality, non-discrimination, human determination, transparency) in own reflection and use of AI tools. |
| UNESCO-T-002 | UNESCO-T | นักการศึกษา | Ethical principles | Understands the basic ethical issues of AI and the principles for ethical human–AI interaction, including human rights, human agency, linguistic and cultural diversity, inclusion and environmental sustainability. |
| UZHETH25-007 | UZHETH25 | อาจารย์ | C-1: Fundamental Ethical Principles in the Use of AI | Knows ethical principles, challenges and legal frameworks for AI, applies them in one's own practice, and develops and promotes strategies and standards for the ethical use of AI. |
| YOON26-017 | YOON26 | นักการศึกษา | AI–Digital Copyright Protection Competency | Shows awareness of copyright protection when using AI-digital content, explains how to avoid copyright violations when using or creating content with AI tools, and teaches learners about user rights and responsibilities. |
| DEMATTHEWS26-007 | DEMATTHEWS26 | ผู้บริหาร | establish clear policies on academic and professional integrity | Establishes clear policies on academic and professional integrity in the use of AI. |
| EDUCAUSE24-023 | EDUCAUSE24 | อาจารย์ | Development of Course AI Policies | Writes ethical AI-use policies for own courses. |
| INSAARD26-006 | INSAARD26 | บัณฑิต | Co-creating Ethical Rules | Takes part in discussions about ethical AI use, supports the educational institution's AI guidelines, and advises others on using AI responsibly. |
| TPQIAI-025 | TPQIAI | แกนร่วม | Advise on compliance with AI ethics, laws and standards within the organisation | Advises users in an organisation on following AI ethics principles, relevant Thai and international law, and international AI standards. |
| UNESCO-T-012 | UNESCO-T | นักการศึกษา | Co-creating ethical rules | Advocates for the ethics of AI, leads discussion and action on ethical, sociocultural and environmental concerns in AI design and use, and helps co-create ethical rules for AI practice in education. |
| EDUCAUSE24-011 | EDUCAUSE24 | แกนร่วม | Development of Personal AI Policies | Writes a personal policy for own ethical use of AI in study. |
| EDUCAUSE24-033 | EDUCAUSE24 | นักวิชาการศึกษา | Policy and Guideline Development | Contributes to writing institutional policies and guidelines on generative AI use. |
| DEMATTHEWS26-003 | DEMATTHEWS26 | ผู้บริหาร | Confer with district IT about acceptable use policies | Consults the district IT office about acceptable-use policies for AI tools. |
| TPQIAI-019 | TPQIAI | แกนร่วม | Comply with international laws and standards related to AI | Follows international AI standards and law, for example ISO/IEC 22989, IEEE 7000 and the GDPR, when using AI. |

### 2. การออกแบบและจัดการเรียนรู้โดยใช้ AI (C008a)

**คำนิยาม:** บูรณาการ AI เข้ากับการออกแบบรายวิชา การจัดกิจกรรมการเรียนรู้ การเรียนรู้รายบุคคล และการวัดและประเมินผล เพื่อให้ผู้เรียนมีส่วนร่วมและบรรลุผลการเรียนรู้

**จัดลง:** นักการศึกษา + อาจารย์ + บัณฑิต (ต่างจากกฎที่เขียนไว้ ซึ่งให้ แกนร่วม (R1); เหตุผล (ร่างโดย Claude เจ้าของงานรับ): กฎ R1 ให้เป็นแกนร่วมเพราะมีรายการของแกนร่วม 1 จาก 29 รายการ แต่อีก 28 รายการมาจากแหล่งของครู อาจารย์ และนักศึกษาครู และเนื้อหาเป็นงานสอน)

28 รายการ | แหล่งอิสระ 9 | ชื่อตามคำตัดสินแถว 150 (owner; ร่างโดย Claude) | ประกอบจาก C008a+C015+C014+C011b+C011a+C013b+C080+C081+C142+C146

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| INSAARD26-011 | INSAARD26 | บัณฑิต | AI–Pedagogy Integration | Integrates AI into approaches to learning management, matches the choice of AI to learner characteristics, and designs activities that encourage learners to use AI creatively. |
| PINGMUANG26-003 | PINGMUANG26 | บัณฑิต+นักการศึกษา | AI Pedagogy | Designs, organises, demonstrates and evaluates learning activities that use AI, and sets and explains boundaries for learners' AI use. |
| TAICS24-002 | TAICS24 | นักการศึกษา | AI pedagogy (AIP) | Selects AI tools that strengthen subject content, teaching and student learning, teaches lessons that combine subject, AI tools and teaching approaches, and helps colleagues do the same. |
| TGAIC25-002 | TGAIC25 | บัณฑิต+นักการศึกษา | Pedagogical compatibility of GenAI in teaching (PC) | Aligns the pedagogical use of GenAI tools with teaching and learning objectives, pedagogical approaches and students' needs when designing learning activities. |
| UNESCO-T-009 | UNESCO-T | นักการศึกษา | AI–pedagogy integration | Integrates AI into the design and facilitation of student-centred learning to foster engagement, differentiated learning and teacher–student interaction and to build students' empathy, critical thinking and problem-solving. |
| UZHETH25-005 | UZHETH25 | อาจารย์ | B-3: Promoting Engagement and Active Learning with AI | Uses AI tools to increase interaction and activate students, integrating interactive AI elements into courses and designing AI-supported activities that promote active learning and critical thinking. |
| ZOU25-011 | ZOU25 | นักการศึกษา | Actively engaging learners | Selects and uses AI tools such as chatbots, writing assistants and storytelling platforms to turn passive learning into active practice and guide students to evaluate AI feedback critically. |
| EDUCAUSE24-019 | EDUCAUSE24 | อาจารย์ | Integration into Teaching | Builds AI tools into everyday teaching to personalise learning, manage course content and assess assignments designed with AI in mind. |
| INSAARD26-010 | INSAARD26 | บัณฑิต | AI-Assisted Teaching | Uses AI to help design learning activities, develop learning media suited to learners, and support the teaching practicum. |
| UNESCO-T-004 | UNESCO-T | นักการศึกษา | AI-assisted teaching | Identifies and uses the pedagogical benefits of AI tools for subject-specific lesson planning, teaching and assessment while mitigating their risks. |
| YOON26-009 | YOON26 | นักการศึกษา | Competency in Utilizing AI–Digital-Based Teaching and Learning Media | Selects AI-digital tools and resources that match individual learners' levels, guides students in using them, and collects feedback after use to suggest improvements. |
| ZOU25-005 | ZOU25 | นักการศึกษา | Teaching with AI tools | Integrates AI tools such as intelligent tutoring systems, adaptive platforms and natural language processing into teaching to personalise learning, give immediate feedback and support collaborative and inclusive learning. |
| EDUCAUSE24-007 | EDUCAUSE24 | แกนร่วม | Integration into Learning | Builds AI tools into everyday study to personalise learning, organise study time and reach AI-based learning resources. |
| UZHETH25-004 | UZHETH25 | อาจารย์ | B-2: Personalization and Differentiation through AI | Uses AI to personalise and differentiate teaching for diverse student needs, evaluates how well AI tools personalise learning content, and adapts strategies to the results. |
| YOON26-006 | YOON26 | นักการศึกษา | AI–Digital-Based Personalized Learning Design Competency | Analyses learners' characteristics and learning levels with AI-digital tools and designs personalised learning environments, activities and tasks that fit them. |
| ZOU25-010 | ZOU25 | นักการศึกษา | Differentiation and personalisation | Uses AI tools to differentiate and personalise learning so that learners follow pathways suited to their profiles and goals and progress at their own pace. |
| INSAARD26-012 | INSAARD26 | บัณฑิต | AI-Enhanced Pedagogical Transformation | Uses AI to develop new forms of learning and to foster analytical thinking and problem solving, and is ready to use AI to raise the quality of future learning management. |
| UNESCO-T-014 | UNESCO-T | นักการศึกษา | AI-enhanced pedagogical innovation | Assesses critically AI's impact on teaching, learning and assessment, plans and facilitates AI-immersed learning scenarios for subject-specific or interdisciplinary learning, and uses data and feedback to keep exploring student-centred pedagogical innovation. |
| GAICSTR25-005 | GAICSTR25 | อาจารย์ | GenAI for Assessment (GAS) | Uses generative AI to facilitate assessment and student self-assessment, designs assessment methods, and evaluates student learning in generative-AI-supported environments. |
| TAICS24-003 | TAICS24 | นักการศึกษา | AI assessment (AIA) | Uses and chooses AI tools for assessment for learning and student self-assessment, and designs and carries out assessment of student learning in AI-based environments. |
| UZHETH25-006 | UZHETH25 | อาจารย์ | B-4: Applying AI in Assessment | Uses AI tools to design, conduct and evaluate assessments, considers what AI means for existing assessment formats, and adapts assessment strategies to new conditions. |
| YOON26-007 | YOON26 | นักการศึกษา | AI–Digital-Based Designing Evaluation Competency | Analyses learner and teaching-learning data with AI-digital tools to plan evaluation strategies and select or develop evaluation methods and tools suited to the learning goals and the learners. |
| ZOU25-007 | ZOU25 | นักการศึกษา | Designing and implementing AI-enhanced assessment | Designs and carries out assessments that take generative AI into account, such as creative, contextual, authentic, staged and in-class tasks and tasks in which students use and critically analyse generative AI tools. |
| EDUCAUSE24-021 | EDUCAUSE24 | อาจารย์ | Course Design and Development | Applies AI tools to create and improve course content and to develop new teaching strategies. |
| GAICSTR25-003 | GAICSTR25 | อาจารย์ | GenAI for Student Interaction (GSI) | Uses generative AI to make classroom discussion and teaching more interactive, facilitates students' interaction with it, and designs interactive learning activities that raise participation and interest. |
| GAICSTR25-004 | GAICSTR25 | อาจารย์ | GenAI for Learning Design (GLD) | Uses generative AI to create and improve courseware and learning resources, including multimedia, that meet student needs and support diverse learning environments. |
| YOON26-005 | YOON26 | นักการศึกษา | Curriculum Reconstruction Using AI–Digital Teaching Practices | Identifies the instructional goals and achievement standards that AI-digital teaching practices can serve and reconstructs curriculum goals, content and methods, including personalised learning based on student learning data. |
| ZOU25-006 | ZOU25 | นักการศึกษา | Mentoring with an AI facilitator | Uses AI as a mentoring aid to give students personalised guidance, support self-directed learning and respond to both their academic and emotional needs. |

### 3. ความเข้าใจพื้นฐานเกี่ยวกับ AI (C005)

**คำนิยาม:** อธิบายแนวคิดพื้นฐาน ศัพท์ เทคโนโลยี และหลักการทำงานของ AI และ Generative AI รวมถึง machine learning ด้วยภาษาที่ถูกต้อง

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

20 รายการ | แหล่งอิสระ 11 | ชื่อตามคำตัดสินแถว 153 (owner; ร่างโดย Claude) | ประกอบจาก C005+C027+C111+C110+C120+C102+C099+C037

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILLF26-001 | AILLF26 | ผู้บริหาร | Technical Understanding | Understands foundational AI concepts such as machine learning, generative AI, natural language processing, data analytics and algorithmic limitations well enough to evaluate what AI systems can and cannot do in educational settings. |
| EDUCAUSE24-001 | EDUCAUSE24 | แกนร่วม | Fundamentals of AI | Understands the basic ideas behind AI, such as machine learning, language processing and neural networks, well enough to see how AI works and where it applies in academic fields. |
| EDUCAUSE24-013 | EDUCAUSE24 | อาจารย์ | Fundamentals of AI | Understands the basic ideas behind AI, such as machine learning, language processing and neural networks, and how they bear on academic disciplines. |
| INSAARD26-007 | INSAARD26 | บัณฑิต | Basic AI Techniques and Applications | Knows the basic concepts and working principles of AI, its role in education, and the AI tools that can be used for learning and teaching. |
| SAIL26-018 | SAIL26 | แกนร่วม | AI Technologies | Recognises the main AI technologies such as machine learning, language and vision systems, and explains how algorithms and data underpin them. |
| TEDU-AIL26-001 | TEDU-AIL26 | อาจารย์ | Foundational knowledge of AI | Understands basic AI concepts, including definitions and types of AI, its history and subfields, data and machine learning techniques, and the applications of AI in education. |
| TPQIAI-001 | TPQIAI | แกนร่วม | Identify basic concepts of artificial intelligence | States what AI means and recognises its role in everyday technology such as smartphones and social media. |
| UNESCO-CS22-015 | UNESCO-CS22 | นักวิชาการศึกษา | AI fundamentals | Knows the opportunities, risks and limitations of AI technologies, such as algorithmic bias and poor explainability, and reviews, evaluates and develops AI systems alone or with external partners. |
| UNESCO-S-003 | UNESCO-S | แกนร่วม | AI foundations | Explains basic AI concepts, particularly data and algorithms, and connects this knowledge with everyday life, a human-centred mindset and ethical principles through understanding how AI works and interacts with humans. |
| UNESCO-T-003 | UNESCO-T | นักการศึกษา | Basic AI techniques and applications | Explains what AI is, how AI models are trained on data and algorithms and what the main categories of AI technology are, and checks whether specific AI tools suit education before operating validated ones. |
| UZHETH25-001 | UZHETH25 | อาจารย์ | A-1: Fundamentals of Artificial Intelligence | Understands what AI is and how AI models work and are trained, recognises and compares AI technologies, and critically analyses their potentials, limitations and risks for higher education. |
| YOON26-001 | YOON26 | นักการศึกษา | Understanding Basic Knowledge of AI–Digital Technologies | Explains the basic concepts and principles of AI and digital technologies, how AI-digital systems operate and how they are used in education. |
| EDUCAUSE24-025 | EDUCAUSE24 | นักวิชาการศึกษา | Fundamentals of Generative AI | Understands what generative AI is, roughly how it works, and how it may affect and be used in higher education institutions. |
| PINGMUANG26-002 | PINGMUANG26 | บัณฑิต+นักการศึกษา | AI Fundamental Comprehension | Explains how AI and generative AI work, classifies AI types and capabilities, tells AI-generated content from human-made content, and justifies the choice of AI tools for learning design. |
| TPQIAI-004 | TPQIAI | แกนร่วม | Explain the AI technology landscape | Outlines the main AI technology areas, from machine learning, deep learning, natural language processing and computer vision to generative and agentic AI. |
| TPQIAI-003 | TPQIAI | แกนร่วม | Explain how artificial intelligence works | Describes the main processes by which AI operates, namely perception, representation and reasoning, learning and natural interaction, together with its societal impact. |
| TPQIAI-021 | TPQIAI | แกนร่วม | Explain how machine learning works | Explains the kinds of machine learning (supervised, unsupervised, reinforcement) and common algorithm families such as regression, classification, clustering and dimensionality reduction. |
| SAIL26-006 | SAIL26 | แกนร่วม | AI Terms and Features | Uses common AI vocabulary correctly to explain how models are trained and how model architectures limit what they can do. |
| SAIL26-003 | SAIL26 | แกนร่วม | AI as a Technology | Explains what sets AI apart from other technologies and how algorithms drive AI tools, and judges AI models for fairness. |
| AILIT26-002 | AILIT26 | แกนร่วม | Engage with AI 2: Describe how AI systems perform tasks using language that addresses and clarifies common misconceptions. | Explains in accurate, non-humanising language how AI systems carry out tasks, so that common misunderstandings about AI are corrected. |

### 4. การเลือกและใช้เครื่องมือ AI ในงาน (C003a)

**คำนิยาม:** เลือกเครื่องมือ AI ที่เหมาะกับงาน เขียนคำสั่ง (prompt) และปรับผลลัพธ์ และนำไปใช้ในงานของตน เช่น งานเอกสาร การค้นข้อมูล การนำเสนอ และการเตรียมการสอน

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

17 รายการ | แหล่งอิสระ 9 | ชื่อตามคำตัดสินแถว 156 (owner; ร่างโดย Claude) | ประกอบจาก C003a+C112+C115+C116+C117+C118

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILIT26-010 | AILIT26 | แกนร่วม | Create with AI 3: Direct generative AI systems to elicit feedback, refine results and support reflection. | Prompts generative AI for feedback, revises work through repeated exchanges, and reflects on how that feedback influences own ideas and creative process. |
| EDUCAUSE24-002 | EDUCAUSE24 | แกนร่วม | Application of AI Tools | Uses AI tools competently for study, including prompt writing and AI-based study aids, tutors and research assistants. |
| EDUCAUSE24-014 | EDUCAUSE24 | อาจารย์ | Application of AI Tools | Uses AI tools competently in own academic and administrative work, including prompt writing and AI-based teaching aids, tutors and research assistants. |
| GAILPT26-001 | GAILPT26 | บัณฑิต | Instructional Application and Engagement | Uses generative AI tools to prepare lessons, write clear prompts, find teaching materials and save time, and stays interested in exploring and improving AI skills. |
| INSAARD26-008 | INSAARD26 | บัณฑิต | Application Skills | Selects AI tools that fit an educational task, writes prompts that produce the intended output, and applies AI to support own learning. |
| SAIL26-014 | SAIL26 | แกนร่วม | Selecting and Applying AI | Chooses AI tools and methods that fit a given task or context and applies them, including in creative ways. |
| TEDU-AIL26-002 | TEDU-AIL26 | อาจารย์ | AI Application or AI-enhanced teaching | Integrates AI tools and generative AI platforms into subject-specific teaching to generate content, support the teacher's work and support students, and writes effective prompts. |
| TPQIAI-016 | TPQIAI | แกนร่วม | Apply AI tools to specialised tasks | Refines generative AI prompts and integrates AI tools into job-specific tasks. |
| UNESCO-S-007 | UNESCO-S | แกนร่วม | Application skills | Builds age-appropriate knowledge of data, AI algorithms and programming with transferable application skills, and critically evaluates and uses free or open-source AI tools, programming libraries and datasets. |
| UNESCO-T-008 | UNESCO-T | นักการศึกษา | Application skills | Operates AI tools adopted in educational settings proficiently and deepens knowledge of AI technology categories and practical data and algorithm skills suited to the teaching role, applying ethical principles in practice. |
| UZHETH25-003 | UZHETH25 | อาจารย์ | B-1: Using AI to Support Instructional Planning and Preparation | Uses AI tools to plan and prepare teaching and to create and adapt materials, integrating them systematically into planning and developing new AI-supported planning approaches while reflecting on instructional quality. |
| ZOU25-001 | ZOU25 | นักการศึกษา | Creating AI-generated digital resources | Creates or co-creates accurate and ethical digital teaching resources with generative AI by designing and iteratively refining prompts so that the output fits curriculum requirements, learning objectives and student levels. |
| TPQIAI-006 | TPQIAI | แกนร่วม | Prompt generative AI | Writes prompts for generative AI using zero-shot and few-shot techniques. |
| TPQIAI-012 | TPQIAI | แกนร่วม | Use AI to support word processing work | Uses AI for text tasks such as summarising, translating and grammar checking. |
| TPQIAI-013 | TPQIAI | แกนร่วม | Use AI to support spreadsheet work | Uses AI to analyse spreadsheet data and to suggest formulas. |
| TPQIAI-014 | TPQIAI | แกนร่วม | Use AI to support presentation work | Uses AI to produce content for, and help design, presentations. |
| TPQIAI-015 | TPQIAI | แกนร่วม | Use AI to support information search | Uses AI to search for information, check references and explain what was found. |

### 5. อำนาจและความรับผิดชอบของมนุษย์ และการพิจารณาเชิงจริยธรรมต่อ AI (C002b)

**คำนิยาม:** ตระหนักว่า AI อยู่ภายใต้การนำของมนุษย์ คงอำนาจการตัดสินใจและความรับผิดชอบไว้ที่มนุษย์ และวิเคราะห์ว่าการใช้ระบบ AI สอดคล้องกับหลักจริยธรรมและคุณค่าของมนุษย์หรือไม่ รวมถึงความเสี่ยงของระบบ

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

16 รายการ | แหล่งอิสระ 8 | ชื่อตามคำตัดสินแถว 159 (owner; ร่างโดย Claude) | ประกอบจาก C002b+C007b+C040+C139+C010a

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| DP24-005 | DP24 | แกนร่วม | Ethics & Impact | Questions the biases and values embedded in AI outputs and weighs what AI gains and costs people, society and the environment before deciding to use it. |
| SAIL26-021 | SAIL26 | แกนร่วม | Ethical Issues in AI | Identifies ethical concerns in AI such as bias, fairness and transparency, and evaluates them in the design and use of AI. |
| TAICS24-005 | TAICS24 | นักการศึกษา | Human-centred education (HCE) | Assess the benefits and risks of an AI tool, recognise that humans are responsible for AI bias and explain how AI affects society. |
| UNESCO-S-005 | UNESCO-S | แกนร่วม | Human accountability | Recognises human accountability as a legal obligation of AI creators and providers and as own legal and social responsibility when designing or using AI, refuses to cede high-stakes decisions to AI, and resists inflated claims that AI can replace human thinking and decision-making. |
| UNESCO-T-006 | UNESCO-T | นักการศึกษา | Human accountability | Upholds human accountability and human determination in deploying and using AI, and critically assesses AI's role in human–AI decision loops and overhyped claims that AI can replace humans in high-stakes educational decisions. |
| YOON26-004 | YOON26 | นักการศึกษา | Understanding Ethical Practice of AI–Digital Technologies | Explains the ethical issues of using AI and digital technologies, discusses problems such as discrimination, bias, algorithm transparency and privacy from several perspectives, and proposes practical solutions. |
| AILLF26-003 | AILLF26 | ผู้บริหาร | Ethical Sensitivity | Recognises and evaluates the ethical risks of AI systems, including algorithmic bias, privacy, explainability, accountability, surveillance and academic integrity. |
| EDUCAUSE24-006 | EDUCAUSE24 | แกนร่วม | Ethical Evaluation | Considers the ethics of AI use in academic work, including privacy, data security and algorithmic bias. |
| EDUCAUSE24-018 | EDUCAUSE24 | อาจารย์ | Ethical Evaluation | Considers the ethics of AI use in academic work, including privacy, data security and algorithmic bias. |
| EDUCAUSE24-030 | EDUCAUSE24 | นักวิชาการศึกษา | Ethical Evaluation | Weighs the ethical implications of generative AI in higher education, including privacy, data security and bias. |
| SAIL26-026 | SAIL26 | แกนร่วม | Risks of AI Systems | Identifies and assesses the risks of AI systems, such as privacy, security, fraud, misuse, data handling and intellectual property. |
| AILIT26-007 | AILIT26 | แกนร่วม | Engage with AI 7: Analyse how well the use of an AI system aligns with ethical principles and human values. | Judges whether a particular use of AI is consistent with ethical principles and human values, weighing trade-offs and who gains or is harmed. |
| UNESCO-S-010 | UNESCO-S | แกนร่วม | Ethics by design | Adopts an ethics-by-design approach across the AI life cycle, assessing whether AI tools comply with ethical regulations and reviewing AI regulations with a multi-stakeholder ethical matrix to inform their adaptation. |
| INSAARD26-001 | INSAARD26 | บัณฑิต | Human Agency | Recognises that AI supports rather than replaces the teacher, and uses own judgement when weighing AI advice and deciding how to use AI in an educational context. |
| UNESCO-S-001 | UNESCO-S | แกนร่วม | Human agency | Recognises that AI is human-led and that its creators' decisions shape its impact on human rights, human–AI interaction, lives and societies, and understands why human agency and human control must be protected throughout the design, provision and use of AI. |
| UNESCO-T-001 | UNESCO-T | นักการศึกษา | Human agency | Recognises that AI is human-led and that its creators' decisions affect human autonomy and rights, and protects human agency when evaluating and using AI tools. |

### 6. การตรวจสอบและประเมินผลลัพธ์จาก AI (C002a)

**คำนิยาม:** ตรวจความถูกต้อง ความน่าเชื่อถือ และความเหมาะสมของผลลัพธ์และเครื่องมือ AI เทียบกับแหล่งที่เชื่อถือได้และเกณฑ์ของงาน แล้วตัดสินว่าจะใช้ แก้ไข หรือไม่ใช้ โดยรับผิดชอบต่อผลที่นำไปใช้

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

11 รายการ | แหล่งอิสระ 8 | ชื่อตามคำตัดสินแถว 162 (owner; ร่างโดย Claude) | ประกอบจาก C002a+C043+C075

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILIT26-003 | AILIT26 | แกนร่วม | Engage with AI 3: Evaluate whether AI outputs should be accepted, revised or rejected. | Checks AI outputs against trusted sources and task requirements and justifies whether to keep, change or discard them. |
| AILLF26-008 | AILLF26 | ผู้บริหาร | critical evaluation competence | Identifies the potential biases and limitations of AI outputs used in decision-making. |
| EDUCAUSE24-004 | EDUCAUSE24 | แกนร่วม | Critical Evaluation of AI Tools | Judges how effective and reliable different AI tools are by fact-checking them, verifying source credibility and checking the quality of what they generate. |
| EDUCAUSE24-016 | EDUCAUSE24 | อาจารย์ | Critical Evaluation of AI Tools | Judges how effective and reliable different AI tools are by fact-checking them and verifying source credibility to appraise generated content. |
| GAILPT26-002 | GAILPT26 | บัณฑิต | Reflective Verification and Responsibility | Checks AI answers and explanations for correctness before accepting them, knows AI can be wrong, and considers responsible data use and the effects of AI on people and society. |
| INSAARD26-002 | INSAARD26 | บัณฑิต | Human Accountability | Takes responsibility for the effects of using AI by checking the accuracy of AI output before using it and correcting errors that arise from its use. |
| MAILSPT26-005 | MAILSPT26 | บัณฑิต | Critical Evaluation (Evaluate) | Checks AI-generated information for accuracy, relevance and agreement with reliable academic sources before accepting or using it. |
| TEDU-AIL26-003 | TEDU-AIL26 | อาจารย์ | Evaluation & AI ethics | Judges AI critically by verifying AI-generated content against its known limitations and by recognising the ethical and societal implications of AI such as bias, transparency, privacy and misuse. |
| TPQIAI-011 | TPQIAI | แกนร่วม | Evaluate the results of using AI | Checks AI outputs for accuracy, source reliability, consistency and explainability. |
| AILIT26-015 | AILIT26 | แกนร่วม | Manage AI 4: Monitor and evaluate AI use throughout a problem-solving process. | Tracks AI use during problem solving against success criteria and adjusts human and AI roles or corrects outputs when results fall short. |
| EDUCAUSE24-028 | EDUCAUSE24 | นักวิชาการศึกษา | Critical Assessment of AI Tools | Creates rubrics and other assessment instruments fitted to particular tasks and uses them to judge how effective and reliable generative AI tools are for administrative and support work. |

### 7. ความชำนาญในการใช้เครื่องมือ AI สร้างสรรค์งาน (C004a)

**คำนิยาม:** รู้จักแพลตฟอร์มและเครื่องมือ Generative AI ประเภทต่าง ๆ ตั้งค่าและใช้งานได้คล่อง และใช้สร้าง พัฒนา และผสมผสานแนวคิด เนื้อหา และสื่อ

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

10 รายการ | แหล่งอิสระ 9 | ชื่อตามคำตัดสินแถว 165 (owner; ร่างโดย Claude) | ประกอบจาก C004a+C041

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILIT26-008 | AILIT26 | แกนร่วม | Create with AI 1: Use AI systems to explore new perspectives and approaches that build upon original ideas. | Uses AI tools to widen own thinking, comparing AI suggestions with own ideas and combining them deliberately into original solutions. |
| EDUCAUSE24-026 | EDUCAUSE24 | นักวิชาการศึกษา | AI Platforms and Tools | Knows the common generative AI platforms for text, image, audio and video and selects the right tool for an institutional need. |
| GAICSTR25-001 | GAICSTR25 | อาจารย์ | GenAI Knowledge (AIK) | Identifies and explains generative AI tools, uses them to generate needed content, and selects an appropriate tool for the problem at hand. |
| GHAMRAWI25-006 | GHAMRAWI25 | ผู้บริหาร | Technological proficiency | Understands the capabilities and limitations of generative AI tools well enough to select and apply them. |
| INSAARD26-009 | INSAARD26 | บัณฑิต | Creating with AI | Uses AI to create learning media, creative work, and new ideas or educational innovations. |
| TAICS24-001 | TAICS24 | นักการศึกษา | AI knowledge (AIK) | Recognises which tools are AI-based, explains what AI is, creates content with AI and chooses the right AI tool for a task. |
| TGAIC25-001 | TGAIC25 | บัณฑิต+นักการศึกษา | Technological proficiency of GenAI (TP) | Knows the functions and affordances of GenAI tools and chooses and uses suitable ones, for example to create lesson materials. |
| TPQIAI-017 | TPQIAI | แกนร่วม | Configure the use of AI tools | Compares AI tools, chooses a suitable tool and generative model, and sets its basic configuration. |
| ZOU25-009 | ZOU25 | นักการศึกษา | Accessibility and inclusion | Uses AI to create adaptive learning resources and environments that accommodate different learner needs, while attending to ethics and data privacy so that AI does not widen inequalities. |
| AILIT26-009 | AILIT26 | แกนร่วม | Create with AI 2: Visualise, prototype and combine ideas using different types of AI systems. | Produces images, stories, models or prototypes with several kinds of AI tools and combines their outputs into a finished product. |

### 8. การใช้ AI เพื่อการพัฒนาวิชาชีพและการเรียนรู้ร่วมกัน (C013a)

**คำนิยาม:** ใช้ AI สนับสนุนการเรียนรู้ทางวิชาชีพของตนเองอย่างต่อเนื่อง แลกเปลี่ยนเรียนรู้ในชุมชนวิชาชีพและองค์กร และพัฒนาบทบาททางวิชาชีพของตน

**จัดลง:** แกนร่วม (ต่างจากกฎที่เขียนไว้ ซึ่งให้ นักการศึกษา + ผู้บริหาร + อาจารย์ + บัณฑิต (R2); เหตุผล (ร่างโดย Claude เจ้าของงานรับ): กฎ R2 จัดไว้ใต้ 4 อาชีพ (นักการศึกษา ผู้บริหาร อาจารย์ บัณฑิต) และเสนอให้พิจารณาเป็นแกนร่วม; กฎ R4 เสนอให้นักวิชาการศึกษาด้วยเพราะไม่ผูกกับการสอน จึงครบทั้ง 5 อาชีพ)

10 รายการ | แหล่งอิสระ 5 | ชื่อตามคำตัดสินแถว 168 (owner; ร่างโดย Claude) | ประกอบจาก C013a+C017+C029

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| DEMATTHEWS26-020 | DEMATTHEWS26 | ผู้บริหาร | leverage AI-powered coaching/PD to personalize capacity building | Uses AI-powered coaching and professional development platforms to personalise capacity building. |
| INSAARD26-015 | INSAARD26 | บัณฑิต | AI to Support Professional Transformation | Adapts to changes in education brought about by AI, uses AI to solve problems in professional practice, and is ready to use AI to create future educational innovations. |
| TAICS24-006 | TAICS24 | นักการศึกษา | Professional engagement (PEN) | Searches for and selects AI tools, seeks continuing professional development outside the organisation, shares AI teaching experience with colleagues and helps them design learning activities with AI. |
| UNESCO-T-015 | UNESCO-T | นักการศึกษา | AI to support professional development | Customises and modifies AI tools for own professional development and continuously tests and validates strategies for using AI to meet own and the community's professional development needs. |
| GAICSTR25-008 | GAICSTR25 | อาจารย์ | GenAI and Professional Development (GPD) | Uses generative AI to identify and close gaps in teaching knowledge and skills and regularly updates professional, technological and pedagogical knowledge related to it. |
| INSAARD26-013 | INSAARD26 | บัณฑิต | AI Enabling Lifelong Professional Learning | Uses AI to learn new knowledge, follow developments in the teaching profession, and plan own development towards becoming a professional teacher. |
| TGAIC25-004 | TGAIC25 | บัณฑิต+นักการศึกษา | GenAI-related professional development and communication (GPD) | Keeps up with GenAI developments, shares GenAI-related practices and resources with colleagues and professional communities, and uses GenAI for routine tasks and for communicating with parents, students and colleagues. |
| UNESCO-T-005 | UNESCO-T | นักการศึกษา | Enabling lifelong professional learning | Explores AI tools to support own professional development and reflective practice, assess own learning needs and personalise own learning pathway. |
| INSAARD26-014 | INSAARD26 | บัณฑิต | AI to Enhance Organizational Learning | Uses AI to exchange learning with classmates or fellow professionals, support collaboration in a learning community, and share professional knowledge or experience. |
| UNESCO-T-010 | UNESCO-T | นักการศึกษา | AI to enhance organizational learning | Uses AI tools to take part in collaborative professional learning communities, sharing resources, learning with peers and contributing to dynamic adaptation. |

### 9. ความเป็นธรรม ความทั่วถึง และความรับผิดชอบต่อสังคมในการใช้ AI (C009)

**คำนิยาม:** ตรวจและลดอคติของระบบ AI ส่งเสริมการเข้าถึงและการใช้ AI อย่างเท่าเทียมและทั่วถึง และสนับสนุนการออกแบบและใช้ AI เพื่อประโยชน์ของสังคม

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

9 รายการ | แหล่งอิสระ 5 | ชื่อตามคำตัดสินแถว 171 (owner; ร่างโดย Claude) | ประกอบจาก C009+C069+C055

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILIT26-019 | AILIT26 | แกนร่วม | Shape AI 4: Improve AI systems to address and promote human well-being and societal benefit. | Proposes and justifies changes to AI systems that better serve human well-being and society within technical, ethical and user constraints. |
| DEMATTHEWS26-001 | DEMATTHEWS26 | ผู้บริหาร | Audit tools for bias and fairness | Audits the AI tools used in the school to detect bias and check that they treat students and staff fairly. |
| INSAARD26-003 | INSAARD26 | บัณฑิต | Social Responsibility | Considers the impact of AI on learners and society, promotes responsible use of AI for the common good, and attends to learners' equal access to AI technology. |
| SAIL26-025 | SAIL26 | แกนร่วม | AI and Equity | Recognises that AI affects groups unequally and evaluates AI systems for equity, fairness and accessibility. |
| TPQIAI-022 | TPQIAI | แกนร่วม | Evaluate fairness and bias of AI models | Examines AI model outputs for bias and fairness and proposes ways to reduce bias and increase fairness. |
| UNESCO-S-009 | UNESCO-S | แกนร่วม | AI society citizenship | Forms critical views on AI's impact on human societies, promotes the design and use of AI for inclusive and sustainable development, and acts on civic values, social responsibility and lifelong curiosity as a citizen of an AI society. |
| UNESCO-T-011 | UNESCO-T | นักการศึกษา | Social responsibility | Participates in and contributes to building inclusive AI societies, promoting the design and use of AI for human welfare, inclusion and social justice on the basis of a critical understanding of AI's implications for societal norms. |
| DEMATTHEWS26-028 | DEMATTHEWS26 | ผู้บริหาร | monitor AI tools for accuracy and fairness | Monitors the AI tools used in school operations for accuracy and fairness. |
| DEMATTHEWS26-006 | DEMATTHEWS26 | ผู้บริหาร | promote inclusive practices for historically marginalized groups | Promotes inclusive AI practices, particularly for historically marginalised groups. |

### 10. การออกแบบ ปรับแต่ง และพัฒนาเครื่องมือ AI (C004b)

**คำนิยาม:** ปรับแต่งเครื่องมือ AI ที่มีอยู่ หรือออกแบบและสร้างเครื่องมือหรือระบบ AI อย่างง่ายสำหรับงานเฉพาะ โดยคำนึงถึงข้อมูล อัลกอริทึม และหลักจริยธรรม

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

6 รายการ | แหล่งอิสระ 4 | ชื่อตามคำตัดสินแถว 174 (owner; ร่างโดย Claude) | ประกอบจาก C004b+C145+C138+C046

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| SAIL26-016 | SAIL26 | แกนร่วม | Using and Creating AI Tools | Uses, adapts and combines AI tools to complete tasks and build basic applications, reflecting on output and following the steps of model development. |
| UNESCO-S-011 | UNESCO-S | แกนร่วม | Creating AI tools | Customises existing AI toolkits to create task-based AI tools using knowledge of data and algorithms, applies human-centred and ethical considerations when assessing AI resources and testing own tools, and uses adaptivity, communication and teamwork skills in co-creation. |
| UNESCO-T-013 | UNESCO-T | นักการศึกษา | Creating with AI | Customises or modifies AI tools, using stronger conceptual knowledge and operational skills, to create inclusive AI-assisted learning environments and address broader educational challenges. |
| ZOU25-003 | ZOU25 | นักการศึกษา | Modifying AI-generated digital resources | Adapts selected AI-generated resources so that they are accurate, ethical and fit lesson plans, intended learning outcomes and the needs and interests of students. |
| UNESCO-S-008 | UNESCO-S | แกนร่วม | Architecture design | Configures a scalable, maintainable and reusable AI system architecture across data, algorithm, model and application-interface layers and builds a prototype AI system using datasets, programming tools and computing resources while applying human-centred values and ethical principles. |
| AILIT26-018 | AILIT26 | แกนร่วม | Shape AI 3: Design AI systems with attention to how data sources, selection and information flow influence behaviour and outputs. | Designs AI systems while considering how the choice, collection and properties of data affect model behaviour, performance and impact. |

### 11. การรู้ข้อจำกัดและประเมินผลของการใช้ AI (C010b)

**คำนิยาม:** ระบุข้อจำกัดของ AI และสถานการณ์ที่ AI อาจผิดพลาด เข้าใจความสำคัญของความโปร่งใสและการอธิบายได้ และประเมินผลของ AI ต่อการเรียนรู้และงานของตน

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

6 รายการ | แหล่งอิสระ 4 | ชื่อตามคำตัดสินแถว 177 (owner; ร่างโดย Claude) | ประกอบจาก C010b+C113+C114

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| EDUCAUSE24-005 | EDUCAUSE24 | แกนร่วม | Assessment of AI Impact | Evaluates how AI affects own learning and research results, recognising both gains and the limits or biases of AI applications. |
| EDUCAUSE24-017 | EDUCAUSE24 | อาจารย์ | Assessment of AI Impact | Evaluates how AI affects own teaching and research results, recognising both gains and the limits or biases of AI applications. |
| PINGMUANG26-001 | PINGMUANG26 | บัณฑิต+นักการศึกษา | AI Recognition | Recognises what AI can offer, why it matters for teaching and learning, and what its limits are, and checks AI-produced results before using them. |
| SAIL26-011 | SAIL26 | แกนร่วม | AI Transparency | Knows that AI output can be inaccurate and checks it, and explains why transparency, explainability and accountability matter and how to strengthen them. |
| TPQIAI-007 | TPQIAI | แกนร่วม | Identify limitations of AI | Names the limits of AI in areas such as transparency, bias, privacy, ethics, cybersecurity, computing resources and creativity. |
| TPQIAI-008 | TPQIAI | แกนร่วม | Identify situations where AI may malfunction | Recognises situations in which AI can produce errors, for example in image or speech recognition, translation, prediction, generated information and decisions. |

### 12. การมีส่วนร่วมของผู้มีส่วนได้ส่วนเสียในการนำ AI มาใช้ (C024)

**คำนิยาม:** ดึงผู้มีส่วนได้ส่วนเสียที่หลากหลายเข้ามามีส่วนร่วมตั้งแต่ต้นและต่อเนื่อง ในการเลือก ออกแบบ ประเมิน และปรับนโยบายการใช้ AI และรับฟังข้อมูลป้อนกลับ

**จัดลง:** ผู้บริหาร (ตรงกับกฎที่เขียนไว้: ผู้บริหาร (R3))

6 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 180 (owner; ร่างโดย Claude) | ประกอบจาก C024+C054+C090+C093+C066

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| DEMATTHEWS26-010 | DEMATTHEWS26 | ผู้บริหาร | continuously engage stakeholders in co-design, evaluation, and policy refinement | Engages stakeholders continuously in co-designing, evaluating and refining AI use and AI policies. |
| GHAMRAWI25-020 | GHAMRAWI25 | ผู้บริหาร | Stakeholder engagement and feedback mechanisms | Uses stakeholder engagement and feedback mechanisms to keep generative AI initiatives responsive to the school community's needs. |
| DEMATTHEWS26-005 | DEMATTHEWS26 | ผู้บริหาร | involve diverse stakeholders in selection, design, and refinement | Involves diverse stakeholders in selecting, designing and refining AI tools. |
| GHAMRAWI25-015 | GHAMRAWI25 | ผู้บริหาร | Engaging stakeholders early | Engages stakeholders early and inclusively to secure their buy-in and participation in generative AI initiatives. |
| GHAMRAWI25-025 | GHAMRAWI25 | ผู้บริหาร | Engaging stakeholders early | Engages stakeholders early and proactively to build trust and align efforts around the school's goals for generative AI. |
| DEMATTHEWS26-025 | DEMATTHEWS26 | ผู้บริหาร | invite stakeholders into data-informed decision processes | Invites stakeholders to take part in data-informed decision-making. |

### 13. การประเมินและคัดเลือกเทคโนโลยี AI ให้เหมาะกับงาน (C007a)

**คำนิยาม:** เปรียบเทียบและประเมินเทคโนโลยี เครื่องมือ และทรัพยากร AI ตามความเหมาะสมกับเป้าหมาย ความถูกต้องทางการสอน อคติ และความเป็นส่วนตัวของข้อมูล แล้วเลือกสิ่งที่เหมาะกับงาน

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

5 รายการ | แหล่งอิสระ 5 | ชื่อตามคำตัดสินแถว 183 (owner; ร่างโดย Claude) | ประกอบจาก C007a

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILIT26-013 | AILIT26 | แกนร่วม | Manage AI 2: Choose an appropriate AI approach for a task by comparing how different AI systems operate and what they are best suited to do. | Selects a suitable AI approach, such as rule-based or machine learning, by comparing how different systems work and what each does well. |
| TPQIAI-020 | TPQIAI | แกนร่วม | Select AI technologies | Analyses, compares and evaluates AI technologies in order to choose among them. |
| YOON26-008 | YOON26 | นักการศึกษา | AI–Digital Technology Evaluation, Selection, and Development Competency | Explores and assesses AI-digital technologies, data, services and content for educational suitability, selects those that fit the learning goals and learners, and revises them to align with instructional goals. |
| ZOU25-002 | ZOU25 | นักการศึกษา | Selecting AI-generated digital resources | Evaluates and selects AI-generated resources that are accurate, free from bias, aligned with the curriculum and suited to students' needs and preferences. |
| DEMATTHEWS26-014 | DEMATTHEWS26 | ผู้บริหาร | evaluate AI tools for pedagogy, relevance, bias, and data privacy | Evaluates AI tools regularly for pedagogical soundness, instructional relevance, algorithmic bias and data privacy. |

### 14. การวิเคราะห์ ตีความ และใช้ข้อมูลประกอบการตัดสินใจ (C016)

**คำนิยาม:** ประเมินคุณภาพของข้อมูล วิเคราะห์และตีความข้อมูลอย่างมีวิจารณญาณ รวมถึงข้อมูลที่ได้จากเครื่องมือ AI และดิจิทัล และใช้เป็นหลักฐานประกอบการตัดสินใจ

**จัดลง:** แกนร่วม (ต่างจากกฎที่เขียนไว้ ซึ่งให้ นักวิชาการศึกษา + นักการศึกษา + ผู้บริหาร (R2); เหตุผล (ร่างโดย Claude เจ้าของงานรับ): กฎ R2 จัดไว้ใต้ 3 อาชีพ (นักวิชาการศึกษา นักการศึกษา ผู้บริหาร) และเสนอให้พิจารณาเป็นแกนร่วม; มีรายการของ DP24 ซึ่งเป็นกรอบสำหรับผู้เรียน ครู และผู้บริหารระดับ PK-12 ด้วย)

5 รายการ | แหล่งอิสระ 4 | ชื่อตามคำตัดสินแถว 186 (owner; ร่างโดย Claude) | ประกอบจาก C016+C130

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| DP24-002 | DP24 | แกนร่วม | Data Analysis & Inference | Examines datasets critically, judging their quality and context, and analyses, organises and draws conclusions from data, including with AI methods. |
| IJEM26-001 | IJEM26 | ผู้บริหาร | AI literacy and data competence | Understands AI systems and data and engages with them critically, including interpreting data and using evidence in decisions. |
| UNESCO-CS22-010 | UNESCO-CS22 | นักวิชาการศึกษา | Digital literacy | Uses ICTs and digital tools confidently and critically to meet public needs and addresses problems by using, analysing and interpreting data, including understanding how AI systems work and where they fall short. |
| YOON26-011 | YOON26 | นักการศึกษา | AI–Digital Communication and Data Utilization Competency | Exchanges opinions with students through AI-digital tools and data, explains how to interpret and use data generated in AI-digital activities, and organises student-generated data for use in instruction. |
| UNESCO-CS22-011 | UNESCO-CS22 | นักวิชาการศึกษา | Data-driven decision-making | Understands, analyses, organises, uses and shares data to make informed decisions and evidence-led policy, and builds a data culture in the organisation. |

### 15. การสร้างวัฒนธรรมการทดลองและนวัตกรรมด้าน AI (C018)

**คำนิยาม:** ส่งเสริมและสนับสนุนให้บุคลากรและผู้เรียนทดลอง ประเมิน และสะท้อนคิดเกี่ยวกับการใช้ AI และสร้างวัฒนธรรมองค์กรที่เปิดรับนวัตกรรมและการปรับปรุงอย่างต่อเนื่อง

**จัดลง:** นักวิชาการศึกษา + ผู้บริหาร (ตรงกับกฎที่เขียนไว้: นักวิชาการศึกษา + ผู้บริหาร (R3))

5 รายการ | แหล่งอิสระ 3 | ชื่อตามคำตัดสินแถว 189 (owner; ร่างโดย Claude) | ประกอบจาก C018+C025

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| DEMATTHEWS26-019 | DEMATTHEWS26 | ผู้บริหาร | foster collaborative learning that encourages experimentation and reflection | Fosters collaborative learning in which staff experiment with AI, evaluate it and reflect on it. |
| EDUCAUSE24-032 | EDUCAUSE24 | นักวิชาการศึกษา | Support for Academic AI Initiatives | Supports teaching staff and students in using generative AI responsibly and effectively for academic purposes. |
| GHAMRAWI25-016 | GHAMRAWI25 | ผู้บริหาร | Cultivating experimentation and exploration | Encourages and empowers teachers and students to experiment and innovate with generative AI to improve learning. |
| DEMATTHEWS26-011 | DEMATTHEWS26 | ผู้บริหาร | foster a culture of innovation, experimentation, and continuous improvement | Fosters a school culture of innovation, experimentation and continuous improvement. |
| GHAMRAWI25-003 | GHAMRAWI25 | ผู้บริหาร | Fostering a culture of innovation | Builds a school culture that encourages staff to experiment with generative AI technologies and methods. |

### 16. การใช้ AI เพื่อการวิจัย (C019)

**คำนิยาม:** ใช้เครื่องมือ AI สนับสนุนงานวิจัย ตั้งแต่การกำหนดหัวข้อและออกแบบการวิจัย การทบทวนวรรณกรรม จนถึงการวิเคราะห์ข้อมูลและตีความผล

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

5 รายการ | แหล่งอิสระ 3 | ชื่อตามคำตัดสินแถว 192 (owner; ร่างโดย Claude) | ประกอบจาก C019+C082+C083

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| EDUCAUSE24-008 | EDUCAUSE24 | แกนร่วม | Research Enhancement | Uses AI tools to strengthen research work such as data analysis, literature review and generating insights. |
| EDUCAUSE24-020 | EDUCAUSE24 | อาจารย์ | Research Enhancement | Uses AI tools in own research for data analysis, literature review and generating insights. |
| SAIL26-013 | SAIL26 | แกนร่วม | AI in Research | Uses AI to support research tasks, discusses AI research findings, and keeps learning new AI concepts and tools independently. |
| GAICSTR25-006 | GAICSTR25 | อาจารย์ | GenAI for Research Design (GRD) | Uses generative AI to formulate research topics, plan research, choose appropriate research methods, and adjust the research design in response to its feedback. |
| GAICSTR25-007 | GAICSTR25 | อาจารย์ | GenAI for Data Analysis (GDA) | Uses generative AI tools to analyse qualitative and quantitative research data, interpret results, and optimise the data analysis process. |

### 17. ความเข้าใจผลกระทบของ AI ต่อสังคมและวัฒนธรรม (C020)

**คำนิยาม:** อธิบายและชั่งน้ำหนักผลของ AI ต่อสังคม การทำงาน วัฒนธรรม และความหลากหลายทางวัฒนธรรม ทั้งด้านบวกและด้านลบ

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

5 รายการ | แหล่งอิสระ 3 | ชื่อตามคำตัดสินแถว 195 (owner; ร่างโดย Claude) | ประกอบจาก C020+C108+C107

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| SAIL26-020 | SAIL26 | แกนร่วม | AI and Society | Weighs the benefits and challenges of AI for society, work, creativity and participation, and analyses ways to reduce societal risks. |
| TPQIAI-009 | TPQIAI | แกนร่วม | Identify social impacts of AI | Identifies how AI affects society, including jobs, health, education, equality, privacy and data security. |
| YOON26-002 | YOON26 | นักการศึกษา | Understanding Social Impacts of AI–Digital Technologies | Explains how AI and digital technologies change society, culture and jobs, and their positive and negative effects on individuals, communities and society. |
| SAIL26-029 | SAIL26 | แกนร่วม | AI and Cultural Diversity | Discusses how AI affects cultural diversity and minority cultures, and advocates for inclusive AI that avoids cultural bias and discrimination. |
| SAIL26-022 | SAIL26 | แกนร่วม | AI and Culture | Explains how AI relates to culture and values and analyses how AI design can reinforce or reduce inequities affecting Indigenous and disadvantaged groups. |

### 18. การพิจารณาว่าควรใช้ AI กับงานใดและอย่างไร (C023)

**คำนิยาม:** ตัดสินว่างานหรือปัญหาใดเหมาะจะใช้ AI โดยพิจารณาลักษณะของงาน ความจำเป็นของวิจารณญาณมนุษย์ และแง่มุมทางจริยธรรม และแบ่งขั้นตอนของงานระหว่างคนกับ AI

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

4 รายการ | แหล่งอิสระ 3 | ชื่อตามคำตัดสินแถว 198 (owner; ร่างโดย Claude) | ประกอบจาก C023+C137+C042

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILIT26-012 | AILIT26 | แกนร่วม | Manage AI 1: Decide whether to use AI systems based on the nature of the task. | Decides whether AI is the right tool for a task by weighing the task's complexity, the need for human judgement and the ethical implications. |
| SAIL26-010 | SAIL26 | แกนร่วม | Critical Application of AI | Judges when AI is or is not appropriate for a task and how well it supports decision-making and problem-solving. |
| UNESCO-S-004 | UNESCO-S | แกนร่วม | Problem scoping | Judges whether AI should be used for a problem from legal, ethical and logical perspectives, defines the problem's boundaries, goals and constraints before training a model, and plans an AI system by assessing suitable techniques, data needs and test and feedback metrics. |
| AILIT26-014 | AILIT26 | แกนร่วม | Manage AI 3: Decompose a problem to determine when and how AI systems should be used to automate or augment tasks. | Breaks a problem into steps and assigns each step to people or to AI according to human strengths and AI capabilities. |

### 19. การตัดสินใจเชิงบริหารโดยใช้ผลวิเคราะห์จาก AI ร่วมกับวิจารณญาณของมนุษย์ (C049)

**คำนิยาม:** ตีความผลวิเคราะห์จาก AI ผสานกับข้อมูลเชิงบริบท และใช้ประกอบการตัดสินใจของสถานศึกษา โดยคงวิจารณญาณและความรับผิดชอบของมนุษย์ต่อการตัดสินใจสุดท้าย

**จัดลง:** ผู้บริหาร (ตรงกับกฎที่เขียนไว้: ผู้บริหาร (R3))

4 รายการ | แหล่งอิสระ 3 | ชื่อตามคำตัดสินแถว 201 (owner; ร่างโดย Claude) | ประกอบจาก C049+C050+C064+C094

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILLF26-007 | AILLF26 | ผู้บริหาร | interpretation competence | Interprets algorithmic outputs when making AI-informed institutional decisions. |
| AILLF26-009 | AILLF26 | ผู้บริหาร | integration competence | Combines AI-generated insights with contextual and qualitative information when making decisions. |
| DEMATTHEWS26-023 | DEMATTHEWS26 | ผู้บริหาร | apply human judgment to AI-generated analyses and insights | Applies human judgment to all AI-generated data analyses and insights. |
| IJEM26-003 | IJEM26 | ผู้บริหาร | Human-AI leadership symbiosis | Works effectively with AI as a complement to leadership while keeping human judgment and responsibility for final decisions. |

### 20. การจัดให้การใช้ AI สอดคล้องกับเป้าหมายและค่านิยมของสถานศึกษา (C057)

**คำนิยาม:** วางแผนและกำกับให้เครื่องมือและแนวปฏิบัติด้าน AI ทั้งด้านการสอนและการปฏิบัติการ สอดคล้องกับเป้าหมาย แผนพัฒนา และค่านิยมหลักของสถานศึกษาและหน่วยงานต้นสังกัด

**จัดลง:** ผู้บริหาร (ตรงกับกฎที่เขียนไว้: ผู้บริหาร (R3))

4 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 204 (owner; ร่างโดย Claude) | ประกอบจาก C057+C059+C070+C087

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| DEMATTHEWS26-009 | DEMATTHEWS26 | ผู้บริหาร | create strategic plans that align AI tools with improvement strategies | Creates strategic plans that align AI tools with the school's improvement plans and strategies. |
| DEMATTHEWS26-013 | DEMATTHEWS26 | ผู้บริหาร | Align AI-supported platforms/practices to state, district, and school goals | Aligns AI-supported instructional platforms and practices with state, district and school goals. |
| DEMATTHEWS26-029 | DEMATTHEWS26 | ผู้บริหาร | align operational tools with school improvement goals and district priorities | Aligns operational AI tools with school improvement goals, district priorities and data privacy standards. |
| GHAMRAWI25-008 | GHAMRAWI25 | ผู้บริหาร | Focus on core educational values | Keeps the selection and implementation of generative AI solutions aligned with the school's core educational values and objectives. |

### 21. การส่งเสริมการใช้ AI อย่างสร้างสรรค์ในสถานศึกษา (C008b)

**คำนิยาม:** อธิบายและสนับสนุนการใช้ AI ที่เป็นประโยชน์และมีความรับผิดชอบทั่วทั้งสถานศึกษา รวมถึงการเรียนรู้ที่ยึดผู้เรียนเป็นศูนย์กลาง

**จัดลง:** นักวิชาการศึกษา + ผู้บริหาร (ตรงกับกฎที่เขียนไว้: นักวิชาการศึกษา + ผู้บริหาร (R3))

3 รายการ | แหล่งอิสระ 3 | ชื่อตามคำตัดสินแถว 207 (owner; ร่างโดย Claude) | ประกอบจาก C008b

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| DEMATTHEWS26-016 | DEMATTHEWS26 | ผู้บริหาร | promote student-centered learning leveraging adaptive and generative AI | Promotes student-centred learning that makes good use of adaptive and generative AI tools. |
| EDUCAUSE24-036 | EDUCAUSE24 | นักวิชาการศึกษา | Promoting Positive AI Use | Explains and promotes responsible, beneficial uses of generative AI across the institution to foster ethical adoption. |
| GHAMRAWI25-011 | GHAMRAWI25 | ผู้บริหาร | Championing GAI benefits | Advocates for generative AI in education by promoting its benefits for teaching, learning and students' futures. |

### 22. การเรียนรู้เรื่อง AI อย่างต่อเนื่อง (C028)

**คำนิยาม:** ติดตามความรู้ แนวโน้ม และแนวปฏิบัติที่ดีด้าน Generative AI อย่างสม่ำเสมอ ผ่านการอบรม การอ่าน และชุมชนนักปฏิบัติ และเป็นแบบอย่างของการเรียนรู้

**จัดลง:** ผู้บริหาร + อาจารย์ (ตรงกับกฎที่เขียนไว้: ผู้บริหาร + อาจารย์ (R3))

3 รายการ | แหล่งอิสระ 3 | ชื่อตามคำตัดสินแถว 210 (owner; ร่างโดย Claude) | ประกอบจาก C028+C061

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| GAICSTR25-009 | GAICSTR25 | อาจารย์ | GenAI and its knowledge (GKG) | Keeps knowledge of generative AI current by regularly joining workshops and seminars, reading articles, and discussing its benefits and risks in the field. |
| GHAMRAWI25-024 | GHAMRAWI25 | ผู้บริหาร | Participation in virtual communities of practice | Takes part in virtual communities of practice to keep up with emerging trends and good practices in generative AI. |
| DEMATTHEWS26-017 | DEMATTHEWS26 | ผู้บริหาร | Model ongoing learning about AI tools, practices, and ethics | Models curiosity and ongoing learning about AI tools, practices and ethics. |

### 23. ความเข้าใจบทบาทของข้อมูลใน AI (C031)

**คำนิยาม:** อธิบายว่าข้อมูลสำคัญต่อการฝึกและการทำงานของ AI อย่างไร และข้อมูลถูกใช้ในแอปพลิเคชัน AI อย่างไร

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

3 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 213 (owner; ร่างโดย Claude) | ประกอบจาก C031+C106

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| SAIL26-008 | SAIL26 | แกนร่วม | AI and Data | Explains the role data plays in AI systems, including where data comes from, its quality and bias, and how systems learn patterns from it. |
| TPQIAI-005 | TPQIAI | แกนร่วม | Explain the importance of data for AI processing | Explains why data matters to AI and tells apart data types and good-quality from poor-quality data. |
| SAIL26-019 | SAIL26 | แกนร่วม | Data in AI Applications | Explains how AI applications depend on datasets and prepares and manages data for them. |

### 24. การประยุกต์ใช้ AI ตามเป้าหมายและบริบท (C032)

**คำนิยาม:** รู้ว่า AI ถูกใช้ในสาขาและบริบทใดบ้าง และนำ AI ไปใช้หรือพัฒนาเป็นงานอย่างง่ายเพื่อบรรลุเป้าหมายของตนในการเรียน การสอน หรือการทำงาน

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

3 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 216 (owner; ร่างโดย Claude) | ประกอบจาก C032+C100

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| SAIL26-015 | SAIL26 | แกนร่วม | Goal-based AI Application and Development | Applies AI tools to reach personal, study or work goals across disciplines and builds simple AI applications or projects. |
| UZHETH25-002 | UZHETH25 | อาจารย์ | A-2: Application Domains of AI | Knows where AI is applied across disciplines and education, selects, applies and validates AI tools relevant to one's own teaching and research, and adapts or develops applications for specific problems. |
| SAIL26-004 | SAIL26 | แกนร่วม | AI in Context | Shows understanding of the part AI plays in particular situations, sectors and fields of study. |

### 25. การจัดการและลดความเสี่ยงจาก AI (C034)

**คำนิยาม:** ระบุ ประเมิน และลดความเสี่ยงและปัญหาที่เกิดจากการใช้ AI เช่น ความเป็นส่วนตัว ความซื่อตรงทางวิชาการ และการเข้าถึงอย่างเป็นธรรม ตามกรอบธรรมาภิบาลที่เกี่ยวข้อง

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

3 รายการ | แหล่งอิสระ 3 | ชื่อตามคำตัดสินแถว 219 (owner; ร่างโดย Claude) | ประกอบจาก C034+C079

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| SAIL26-027 | SAIL26 | แกนร่วม | Mitigating the Risks of AI | Applies ways of reducing AI risks, from basic privacy protections to strategies for safe, secure and reliable AI with ethical data handling. |
| TPQIAI-018 | TPQIAI | แกนร่วม | Comply with the AI governance framework for risk management | Identifies, assesses and reduces the risks of using AI in an organisation, in line with an AI governance framework. |
| EDUCAUSE24-035 | EDUCAUSE24 | นักวิชาการศึกษา | Addressing AI Challenges | Deals with problems that generative AI raises, such as academic integrity, data privacy and fair access. |

### 26. การวิเคราะห์ข้อมูลการเรียนรู้และให้ข้อมูลป้อนกลับด้วย AI (C036)

**คำนิยาม:** ใช้ AI วิเคราะห์หลักฐานและข้อมูลการประเมินผลของผู้เรียน และใช้ผลนั้นให้ข้อมูลป้อนกลับและปรับการสอน

**จัดลง:** นักการศึกษา (ตรงกับกฎที่เขียนไว้: นักการศึกษา (R3))

3 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 222 (owner; ร่างโดย Claude) | ประกอบจาก C036+C143

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| YOON26-013 | YOON26 | นักการศึกษา | Competency in Providing Feedback Using Data | Gives learners tailored, personalised feedback based on performance and achievement data from AI-digital tools and improves the teaching and learning process from the analysed outcomes. |
| ZOU25-008 | ZOU25 | นักการศึกษา | Analysing evidence and providing feedback with AI assistance | Uses learning analytics, performance prediction tools and AI-generated feedback to understand student performance, target support and help students engage with and act on feedback. |
| YOON26-012 | YOON26 | นักการศึกษา | Competency in the Analysis and Use of Evaluation Data | Analyses learning data from AI-digital tools, such as dashboards, to identify student achievement and evaluate learning status, and adjusts teaching and learning strategies from the results. |

### 27. การตรวจสอบและทดสอบระบบ AI เพื่อปรับปรุง (C045)

**คำนิยาม:** ตรวจจุดประสงค์ ผู้ใช้ และข้อจำกัดของระบบ AI ทดสอบกับเกณฑ์และกรณีทดสอบ และใช้ผลเสนอหรือทำการปรับปรุง

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

3 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 225 (owner; ร่างโดย Claude) | ประกอบจาก C045+C140+C044

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILIT26-017 | AILIT26 | แกนร่วม | Shape AI 2: Evaluate AI systems using defined criteria, expected outcomes, test cases and user feedback. | Tests AI systems against explicit criteria, expected results, test cases and user feedback, and uses the findings to propose improvements. |
| UNESCO-S-012 | UNESCO-S | แกนร่วม | Iteration and feedback | Evaluates an AI model's humanistic appropriateness, methodological robustness and impact, improves datasets, algorithms and architectures in response to tests and feedback, and decides when an AI system should be shut down and how to mitigate its harm. |
| AILIT26-016 | AILIT26 | แกนร่วม | Shape AI 1: Investigate how an AI system is intended to work, whom it is designed for and what its limitations are. | Examines an AI system's purpose, intended users, constraints and likely impacts to assess its strengths and limitations. |

### 28. การประเมินผลและความคุ้มค่าของการนำ AI มาใช้ในองค์กร (C047)

**คำนิยาม:** ประเมินว่าการนำ AI มาใช้ส่งผลต่อองค์กรอย่างไร ทั้งประโยชน์ ความท้าทาย และความคุ้มค่าด้านเทคโนโลยี บุคลากร และงบประมาณ

**จัดลง:** นักวิชาการศึกษา + ผู้บริหาร (ต่างจากกฎที่เขียนไว้ ซึ่งให้ แกนร่วม (R1); เหตุผล (ร่างโดย Claude เจ้าของงานรับ): กฎ R1 ให้เป็นแกนร่วมเพราะมีรายการของแกนร่วม 1 จาก 3 รายการ (TPQI) แต่เนื้อหาเป็นการประเมินระดับองค์กร ซึ่งเป็นงานของผู้บริหารและนักวิชาการศึกษา)

3 รายการ | แหล่งอิสระ 3 | ชื่อตามคำตัดสินแถว 228 (owner; ร่างโดย Claude) | ประกอบจาก C047+C076+C121

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILLF26-002 | AILLF26 | ผู้บริหาร | Strategic Awareness | Assesses what AI adoption means for the institution, including organisational transformation, competitive positioning, curriculum adaptation, resource allocation and long-term governance. |
| EDUCAUSE24-029 | EDUCAUSE24 | นักวิชาการศึกษา | Impact Analysis | Assesses the benefits and challenges that generative AI brings to institutional operations and student services. |
| TPQIAI-023 | TPQIAI | แกนร่วม | Evaluate the cost-effectiveness of adopting AI in an organisation | Assesses whether adopting AI is worthwhile for an organisation in terms of technology, people and finance, and summarises the result. |

### 29. การกำหนดวิสัยทัศน์ร่วมด้าน AI (C056)

**คำนิยาม:** มองเห็นว่า AI จะยกระดับการศึกษาได้อย่างไร และร่วมกับผู้เกี่ยวข้องกำหนดวิสัยทัศน์และทิศทางการนำ AI มาใช้ ที่สอดคล้องกับเป้าหมายของสถานศึกษาและชุมชน

**จัดลง:** ผู้บริหาร (ตรงกับกฎที่เขียนไว้: ผู้บริหาร (R3))

3 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 231 (owner; ร่างโดย Claude) | ประกอบจาก C056+C092+C084

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| DEMATTHEWS26-008 | DEMATTHEWS26 | ผู้บริหาร | Co-develop a shared AI vision aligned with school, district, and community values | Develops with others a shared vision for AI integration that matches the school vision, district goals and community values. |
| GHAMRAWI25-021 | GHAMRAWI25 | ผู้บริหาร | Collaboration and communication | Facilitates open communication among educators, administrators, industry experts and researchers to build a shared vision for generative AI. |
| GHAMRAWI25-001 | GHAMRAWI25 | ผู้บริหาร | Visionary thinking | Envisions how generative AI can substantially improve educational practices and outcomes and sets a direction for its adoption. |

### 30. การใช้ AI ในงานบริหารและงานปฏิบัติการ (C067)

**คำนิยาม:** นำเครื่องมือ AI มาใช้ในงานบริหารประจำ เช่น ตารางเวลา รายงาน การสื่อสารพื้นฐาน งบประมาณ และการจัดสรรทรัพยากร เพื่อเพิ่มประสิทธิภาพ

**จัดลง:** นักวิชาการศึกษา + ผู้บริหาร (ตรงกับกฎที่เขียนไว้: นักวิชาการศึกษา + ผู้บริหาร (R3))

3 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 234 (owner; ร่างโดย Claude) | ประกอบจาก C067+C068+C077

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| DEMATTHEWS26-026 | DEMATTHEWS26 | ผู้บริหาร | Automate routine tasks (scheduling, attendance, basic communications) | Automates routine administrative tasks such as scheduling, attendance reporting and basic communications with AI. |
| DEMATTHEWS26-027 | DEMATTHEWS26 | ผู้บริหาร | use AI for compliance tracking, budgeting, and resource allocation | Uses AI tools to support compliance tracking, budgeting and resource allocation. |
| EDUCAUSE24-031 | EDUCAUSE24 | นักวิชาการศึกษา | Integration into Administrative Processes | Builds generative AI tools into daily administrative work and finds ways they raise productivity and efficiency. |

### 31. การปรับกลยุทธ์อย่างยืดหยุ่นเพื่อนำ AI มาใช้ (C085)

**คำนิยาม:** วางแผนที่ยืดหยุ่น และปรับกลยุทธ์ แนวทาง และกิจกรรมได้เร็วเมื่อสถานการณ์เปลี่ยน เพื่อให้โครงการด้าน AI เข้ากับกรอบการทำงานที่มีอยู่

**จัดลง:** นักวิชาการศึกษา + ผู้บริหาร (ตรงกับกฎที่เขียนไว้: นักวิชาการศึกษา + ผู้บริหาร (R3))

3 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 237 (owner; ร่างโดย Claude) | ประกอบจาก C085+C124+C129

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| GHAMRAWI25-002 | GHAMRAWI25 | ผู้บริหาร | Adaptability and flexibility | Adjusts strategies to changing circumstances so that generative AI initiatives fit into the school's existing frameworks. |
| UNESCO-CS22-003 | UNESCO-CS22 | นักวิชาการศึกษา | Adaptability | Adapts the focus, approach and activities of projects, works flexibly and recovers from failure, questions existing rules and processes, and responds quickly to unexpected situations. |
| UNESCO-CS22-009 | UNESCO-CS22 | นักวิชาการศึกษา | Agile strategy | Plans long-term visions, projects and initiatives that stay flexible and adapts them rapidly during implementation when circumstances change. |

### 32. การนำร่องขนาดเล็กก่อนขยายผล (C086)

**คำนิยาม:** เริ่มนำ AI มาใช้ด้วยโครงการนำร่องขนาดเล็ก ทดสอบในสถานการณ์จริง เรียนรู้จากผล แล้วจึงปรับปรุงและขยายสิ่งที่ได้ผล

**จัดลง:** นักวิชาการศึกษา + ผู้บริหาร (ตรงกับกฎที่เขียนไว้: นักวิชาการศึกษา + ผู้บริหาร (R3))

3 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 240 (owner; ร่างโดย Claude) | ประกอบจาก C086+C088+C134

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| GHAMRAWI25-004 | GHAMRAWI25 | ผู้บริหาร | Starting small and scaling up | Starts generative AI adoption with small pilot projects and scales up the successful ones to manage risk. |
| GHAMRAWI25-009 | GHAMRAWI25 | ผู้บริหาร | Pilot-testing and small-scale trials | Evaluates generative AI applications through pilot tests and small-scale trials in real settings before wider use. |
| UNESCO-CS22-017 | UNESCO-CS22 | นักวิชาการศึกษา | Iteration | Improves what exists through incremental, rapid development with prototypes, tests and experiments, and accepts and learns from mistakes during the project cycle. |

### 33. การใช้ AI กำกับการเรียนรู้ของตนเอง (C095)

**คำนิยาม:** ใช้เครื่องมือ AI ตรวจความเข้าใจของตนเอง รักษาแรงจูงใจ และวางแผนและจัดระเบียบการเรียน

**จัดลง:** บัณฑิต (ตรงกับกฎที่เขียนไว้: บัณฑิต (R3))

3 รายการ | แหล่งอิสระ 1 | ชื่อตามคำตัดสินแถว 243 (owner; ร่างโดย Claude) | ประกอบจาก C095+C096+C097 | คงไว้: จ3 คงไว้เป็นทักษะแหล่งเดียว (ต่างจากกฎตั้งต้น): เนื้อหาเฉพาะของบัณฑิตและนักศึกษาครู ไม่มีทักษะใดครอบคลุม

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| MAILSPT26-002 | MAILSPT26 | บัณฑิต | Metacognitive Monitoring (Monitor) | Uses AI tools to check their own understanding of a topic, notice gaps and confusion, and review progress while working on a learning task. |
| MAILSPT26-003 | MAILSPT26 | บัณฑิต | Motivational Regulation (Motivate) | Uses AI tools to keep up their own motivation, effort and confidence when study tasks feel difficult or unappealing. |
| MAILSPT26-004 | MAILSPT26 | บัณฑิต | Behavioral Regulation (Regulate) | Uses AI tools to plan and organise their own study by identifying resources, dividing assignments into steps, setting priorities and scheduling time. |

### 34. การพัฒนาบุคลากรด้าน AI (N001)

**คำนิยาม:** จัดการอบรม การโค้ช และการพัฒนาวิชาชีพด้าน AI ให้บุคลากร ให้ครอบคลุมการใช้ AI อย่างมีจริยธรรม การรู้เท่าทันข้อมูล และการใช้ AI ในการสอน และปรับให้เหมาะกับความต้องการที่ต่างกันของบุคลากร

**จัดลง:** ผู้บริหาร (ตรงกับกฎที่เขียนไว้: ผู้บริหารด้านการศึกษา (R3) รายการทั้งสามมาจากแหล่งของผู้บริหาร)

3 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 279 (owner; ร่างโดย Claude) | ประกอบจาก N001 | คงไว้: 3 รายการ 2 แหล่งอิสระ (DEMATTHEWS26, GHAMRAWI25)

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| DEMATTHEWS26-015 | DEMATTHEWS26 | ผู้บริหาร | provide PD and coaching on ethical and instructionally effective AI use | Provides professional development and coaching on ethical and instructionally effective use of AI. |
| DEMATTHEWS26-018 | DEMATTHEWS26 | ผู้บริหาร | provide targeted training in ethical AI, data literacy, and instructional applications | Provides targeted training for staff on ethical AI use, data literacy and instructional applications of AI. |
| GHAMRAWI25-017 | GHAMRAWI25 | ผู้บริหาร | Differentiating professional development | Provides differentiated professional development that matches staff members' diverse needs and interests in generative AI. |

### 35. การตระหนักรู้บทบาทและอิทธิพลของ AI ในชีวิตประจำวัน (C021)

**คำนิยาม:** สังเกตว่า AI ทำงานอยู่ที่ใดในชีวิตประจำวันและในภาคส่วนต่าง ๆ และวิเคราะห์ว่า AI มีอิทธิพลต่อการเลือก ความเชื่อ และพฤติกรรมของคนอย่างไร

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

2 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 246 (owner; ร่างโดย Claude) | ประกอบจาก C021

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILIT26-001 | AILIT26 | แกนร่วม | Engage with AI 1: Recognise AI’s role and influence in different contexts. | Notices where AI operates in daily life and analyses how it shapes people's choices, beliefs and behaviour. |
| SAIL26-002 | SAIL26 | แกนร่วม | Engagement with AI | Describes how people use AI in everyday life and across sectors, and weighs the opportunities, risks and unequal access that come with adopting it. |

### 36. ความเข้าใจเรื่องอคติของ AI (C022)

**คำนิยาม:** อธิบายว่าอคติในระบบ AI เกิดจากข้อมูลและการออกแบบอย่างไร ส่งผลต่อกลุ่มคนอย่างไร และเสนอวิธีลดอคติ

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

2 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 249 (owner; ร่างโดย Claude) | ประกอบจาก C022

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILIT26-006 | AILIT26 | แกนร่วม | Engage with AI 6: Explain how AI could be used to amplify societal biases. | Explains how biased data, design choices and vested interests can lead AI systems to reinforce unfair treatment of groups in society. |
| SAIL26-023 | SAIL26 | แกนร่วม | AI Bias | Explains how bias arises in AI systems from data, analyses its effects, and proposes ways to make datasets more diverse. |

### 37. การสร้างความร่วมมือกับภาคีภายนอกด้าน AI (C026)

**คำนิยาม:** แสวงหาและทำงานร่วมกับภาคีภายนอก เพื่อสนับสนุนการพัฒนาบุคลากรและการดำเนินโครงการด้าน AI ของสถานศึกษา

**จัดลง:** ผู้บริหาร (ตรงกับกฎที่เขียนไว้: ผู้บริหาร (R3))

2 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 252 (owner; ร่างโดย Claude) | ประกอบจาก C026

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| DEMATTHEWS26-021 | DEMATTHEWS26 | ผู้บริหาร | identify and leverage external partners to support PD | Identifies external partners and works with them to support professional development on AI. |
| GHAMRAWI25-022 | GHAMRAWI25 | ผู้บริหาร | Facilitating partnerships | Seeks out and develops partnerships that support the implementation of generative AI initiatives in the school. |

### 38. การจำแนกประเภทของ AI (C030)

**คำนิยาม:** แยก AI ออกจากระบบที่ไม่ใช่ AI และเปรียบเทียบประเภทหลักของ AI จุดแข็ง ข้อจำกัด และการใช้งานที่เหมาะสม

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

2 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 255 (owner; ร่างโดย Claude) | ประกอบจาก C030

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| SAIL26-007 | SAIL26 | แกนร่วม | Types of AI | Tells AI from non-AI systems and compares the main kinds of AI, their strengths, limits and suitable uses. |
| TPQIAI-002 | TPQIAI | แกนร่วม | Classify types of artificial intelligence | Distinguishes narrow, general and super AI. |

### 39. ความเข้าใจนโยบายและธรรมาภิบาลด้าน AI (C033)

**คำนิยาม:** เข้าใจว่า AI ต้องมีการกำกับดูแล และระบุนโยบายและข้อกำหนดด้าน AI ที่เกี่ยวข้องกับองค์กรของตน เช่น การใช้ที่ยอมรับได้ ความปลอดภัย และความรับผิดชอบ

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

2 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 258 (owner; ร่างโดย Claude) | ประกอบจาก C033

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| SAIL26-024 | SAIL26 | แกนร่วม | AI Policy | Understands that AI needs governance and oversight, describes existing AI policies and regulations, and discusses the effect of AI on governance using a principles-based approach. |
| TPQIAI-024 | TPQIAI | แกนร่วม | Identify AI-related policies for organisational use | Identifies organisational AI policies covering acceptable use, security and safety, and accountability. |

### 40. การวิเคราะห์และแก้ปัญหาในการใช้เทคโนโลยี AI และดิจิทัล (C035)

**คำนิยาม:** วิเคราะห์หาสาเหตุของปัญหา รวมถึงปัญหาทางเทคนิคของเครื่องมือ AI และดิจิทัล และตัดสินใจแก้ไขด้วยตนเองหรือร่วมกับผู้เชี่ยวชาญ

**จัดลง:** นักวิชาการศึกษา + นักการศึกษา (ตรงกับกฎที่เขียนไว้: นักวิชาการศึกษา + นักการศึกษา (R3))

2 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 261 (owner; ร่างโดย Claude) | ประกอบจาก C035

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| UNESCO-CS22-007 | UNESCO-CS22 | นักวิชาการศึกษา | Problem identification and solutions | Analyses a problem in depth to find its root cause from the users' perspective, applies critical thinking, and decides on and implements solutions, including judging where digital or AI technology fits. |
| YOON26-010 | YOON26 | นักการศึกษา | AI–Digital Technical Problem Diagnosis Competency | Identifies the causes of technical problems with AI-digital tools and solves them during teaching and learning, alone or with IT experts and colleagues. |

### 41. ความโปร่งใสของการตัดสินใจที่ใช้ AI (C051)

**คำนิยาม:** ทำให้ผู้ที่เกี่ยวข้องและผู้ได้รับผลกระทบเข้าใจว่าเครื่องมือ AI ตัดสินใจอย่างไร และสื่อสารการตัดสินใจที่ใช้ AI ประกอบอย่างโปร่งใส

**จัดลง:** ผู้บริหาร (ตรงกับกฎที่เขียนไว้: ผู้บริหาร (R3))

2 รายการ | แหล่งอิสระ 2 | ชื่อตามคำตัดสินแถว 264 (owner; ร่างโดย Claude) | ประกอบจาก C051+C053

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILLF26-010 | AILLF26 | ผู้บริหาร | communication competence | Communicates AI-informed decisions transparently to institutional stakeholders. |
| DEMATTHEWS26-004 | DEMATTHEWS26 | ผู้บริหาร | ensure transparency in AI decision-making models | Ensures that the models by which AI tools reach decisions are transparent to those affected. |

### 42. การวิจัยภาคสนามเรื่องการใช้ AI ในการศึกษา (C003b)

**คำนิยาม:** ระบุจุดที่ควรปรับปรุงในการใช้ AI ทางการศึกษา ออกแบบการวิจัย และทำวิจัยร่วมกับเพื่อนครูและผู้เชี่ยวชาญ

**จัดลง:** นักการศึกษา (ตรงกับกฎที่เขียนไว้: นักการศึกษา (R3))

1 รายการ | แหล่งอิสระ 1 | ชื่อตามคำตัดสินแถว 267 (owner; ร่างโดย Claude) | ประกอบจาก C003b | คงไว้: ค2 คงไว้เป็นทักษะแหล่งเดียว (ต่างจากกฎตั้งต้น): การวิจัยเรื่องการใช้ AI ในการศึกษา ต่างจากการใช้ AI เพื่อการวิจัย (C019)

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| YOON26-015 | YOON26 | นักการศึกษา | Competency for Conducting Field-Based Research Using AI–Digital Tools | Recognises areas for improvement in the educational use of AI-digital technologies, defines the problems and designs research on them, and carries out collaborative research with fellow teachers and education experts. |

### 43. ความเข้าใจผลกระทบของ AI ต่อสิ่งแวดล้อม (C039)

**คำนิยาม:** อธิบายการใช้พลังงาน น้ำ และวัสดุของระบบ AI และวิเคราะห์ว่าการเลือกของผู้ใช้ ผู้ออกแบบ และธุรกิจเปลี่ยนผลกระทบนั้นอย่างไร

**จัดลง:** แกนร่วม (ตรงกับกฎที่เขียนไว้: แกนร่วม (R1))

1 รายการ | แหล่งอิสระ 1 | ชื่อตามคำตัดสินแถว 270 (owner; ร่างโดย Claude) | ประกอบจาก C039 | คงไว้: ค3 คงไว้เป็นทักษะแหล่งเดียว (ต่างจากกฎตั้งต้น): ผลกระทบของ AI ต่อสิ่งแวดล้อม ไม่มีทักษะใดในกรอบครอบคลุม

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| AILIT26-005 | AILIT26 | แกนร่วม | Engage with AI 5: Compare how AI systems consume energy and natural resources. | Describes the energy, water and material demands of AI systems and analyses how personal, design and business choices change that footprint. |

### 44. การเตรียมผู้เรียนให้ใช้ Generative AI เป็น (C109)

**คำนิยาม:** พัฒนาความรู้ ทักษะ และทัศนคติด้าน Generative AI ของผู้เรียน เพื่อการเรียนรู้และการทำงานในอนาคต

**จัดลง:** นักการศึกษา + บัณฑิต (ตรงกับกฎที่เขียนไว้: นักการศึกษา + บัณฑิต (R3))

1 รายการ | แหล่งอิสระ 1 | ชื่อตามคำตัดสินแถว 273 (owner; ร่างโดย Claude) | ประกอบจาก C109 | คงไว้: ค1 คงไว้เป็นทักษะแหล่งเดียว (ต่างจากกฎตั้งต้น): การสอนให้ผู้เรียนใช้ AI เป็น ไม่มีทักษะใดในกรอบครอบคลุม

| รายการ | แหล่ง | อาชีพ | ชื่อ | คำอธิบายย่อ (เขียนโดย Claude) |
|---|---|---|---|---|
| TGAIC25-003 | TGAIC25 | บัณฑิต+นักการศึกษา | Preparing students with effective practices of GenAI (PS) | Prepares students with the GenAI knowledge, skills and attitudes they need for GenAI-supported learning and future work, including digital literacy for AI-driven environments. |

## รายการที่ไม่รับเข้ากรอบ (28 ข้อ)

เก็บไว้ในไฟล์พร้อมเหตุผล ไม่ถูกลบ เจ้าของงานเปลี่ยนคำตัดสินได้

| รายการ | แหล่ง | อาชีพ | ชื่อ | เหตุผล |
|---|---|---|---|---|
| AILIT26-004 | AILIT26 | แกนร่วม | Engage with AI 4: Examine how predictive AI systems provide recommendations that can inform or limit perspectives. | ง19 ไม่รับ: เนื้อหาส่วนใหญ่มีทักษะครอบคลุม (C021, C031) |
| DP24-001 | DP24 | แกนร่วม | Algorithmic Thinking, Abstraction & Decomposition | ง23 ไม่รับ: เนื้อหาส่วนใหญ่มีทักษะครอบคลุม (C023, C004b) |
| DP24-004 | DP24 | แกนร่วม | Digital Communication & Expression | ง24 ไม่รับ: เนื้อหาส่วนใหญ่มีทักษะครอบคลุม (C004a, C001) |
| DP24-006 | DP24 | แกนร่วม | Information & Mis/Disinformation | ง25 ไม่รับ: ใกล้กับ C002a ซึ่งเจ้าของงานตอบไม่รวมในข้อ S05; ใบทบทวนแจ้งข้อนี้ไว้ |
| SAIL26-001 | SAIL26 | แกนร่วม | People, Organisations, and AI | ง20 ไม่รับ: เนื้อหาส่วนใหญ่มีทักษะครอบคลุม (C021, C022) |
| SAIL26-005 | SAIL26 | แกนร่วม | Indigenous Perspectives on AI | ง28 ไม่รับ: บริบทของประเทศต้นทาง ไม่ตรงกับผู้ใช้กรอบโดยตรง |
| SAIL26-009 | SAIL26 | แกนร่วม | Understanding AI in Use | ง21 ไม่รับ: เนื้อหาส่วนใหญ่มีทักษะครอบคลุม (C020) |
| SAIL26-012 | SAIL26 | แกนร่วม | Associated Literacies and Learning | ง27 ไม่รับ: หัวข้อกว้างที่มีแหล่งเดียว ไม่มีเหตุผลยกเว้นกฎตั้งต้น |
| SAIL26-017 | SAIL26 | แกนร่วม | AI in Projects | ง22 ไม่รับ: ใกล้กับ C032; เจ้าของงานตอบไม่รวมกับ C005 ในข้อ S13 |
| UNESCO-CS22-001 | UNESCO-CS22 | นักวิชาการศึกษา | Trust | ง1 ไม่รับ: ไม่กล่าวถึง AI โดยตรง (สมรรถนะการเปลี่ยนผ่านดิจิทัลทั่วไป) |
| UNESCO-CS22-002 | UNESCO-CS22 | นักวิชาการศึกษา | Creativity | ง2 ไม่รับ: ไม่กล่าวถึง AI โดยตรง (สมรรถนะการเปลี่ยนผ่านดิจิทัลทั่วไป) |
| UNESCO-CS22-004 | UNESCO-CS22 | นักวิชาการศึกษา | Curiosity | ง3 ไม่รับ: ไม่กล่าวถึง AI โดยตรง (สมรรถนะการเปลี่ยนผ่านดิจิทัลทั่วไป) |
| UNESCO-CS22-005 | UNESCO-CS22 | นักวิชาการศึกษา | Experimentation | ง4 ไม่รับ: ไม่กล่าวถึง AI โดยตรง (สมรรถนะการเปลี่ยนผ่านดิจิทัลทั่วไป) |
| UNESCO-CS22-006 | UNESCO-CS22 | นักวิชาการศึกษา | Systems thinking | ง5 ไม่รับ: ไม่กล่าวถึง AI โดยตรง (สมรรถนะการเปลี่ยนผ่านดิจิทัลทั่วไป) |
| UNESCO-CS22-008 | UNESCO-CS22 | นักวิชาการศึกษา | Strategic foresight | ง6 ไม่รับ: กล่าวถึง AI เป็นตัวอย่างเท่านั้น (สมรรถนะการเปลี่ยนผ่านดิจิทัลทั่วไป) |
| UNESCO-CS22-012 | UNESCO-CS22 | นักวิชาการศึกษา | Open data and open government | ง7 ไม่รับ: ไม่กล่าวถึง AI โดยตรง (สมรรถนะการเปลี่ยนผ่านดิจิทัลทั่วไป) |
| UNESCO-CS22-014 | UNESCO-CS22 | นักวิชาการศึกษา | Legal, regulatory and ethical frameworks | ง8 ไม่รับ: ไม่กล่าวถึง AI โดยตรง (สมรรถนะการเปลี่ยนผ่านดิจิทัลทั่วไป) |
| UNESCO-CS22-016 | UNESCO-CS22 | นักวิชาการศึกษา | People-centricity | ง9 ไม่รับ: ไม่กล่าวถึง AI โดยตรง (สมรรถนะการเปลี่ยนผ่านดิจิทัลทั่วไป) |
| UNESCO-CS22-018 | UNESCO-CS22 | นักวิชาการศึกษา | Agile execution | ง10 ไม่รับ: ไม่กล่าวถึง AI โดยตรง (สมรรถนะการเปลี่ยนผ่านดิจิทัลทั่วไป) |
| UNESCO-CS22-019 | UNESCO-CS22 | นักวิชาการศึกษา | Digital leadership | ง11 ไม่รับ: ไม่กล่าวถึง AI โดยตรง (สมรรถนะการเปลี่ยนผ่านดิจิทัลทั่วไป) |
| YOON26-003 | YOON26 | นักการศึกษา | Understanding Educational Application of AI–Digital Technologies | ง18 ไม่รับ: เนื้อหาส่วนใหญ่มีทักษะครอบคลุม (C020, C021) |
| YOON26-014 | YOON26 | นักการศึกษา | AI–Digital-Based Instructional Reflection Competency | ง26 ไม่รับ: แหล่งไม่ได้พิมพ์พฤติกรรมเฉพาะของข้อนี้ |
| AILLF26-004 | AILLF26 | ผู้บริหาร | Applied Competence | ง13 ไม่รับ: เนื้อหาส่วนใหญ่มีทักษะครอบคลุม (C001, C047, C057); เรื่องการจัดซื้อไม่มีทักษะใดครอบคลุม |
| DEMATTHEWS26-012 | DEMATTHEWS26 | ผู้บริหาร | monitor and adapt AI usage based on feedback, evolving needs, and new innovations | ง14 ไม่รับ: เนื้อหาส่วนใหญ่มีทักษะครอบคลุม (C086, C024) |
| DEMATTHEWS26-022 | DEMATTHEWS26 | ผู้บริหาร | Use AI to monitor KPIs in strategic plans and data systems | ง15 ไม่รับ: ใกล้กับ C067 ซึ่งเจ้าของงานตัดข้อนี้ออกในกลุ่ม T04 |
| DEMATTHEWS26-024 | DEMATTHEWS26 | ผู้บริหาร | align data use with state, district, school, and community values | ง12 ไม่รับ: พูดถึงการใช้ข้อมูล ไม่กล่าวถึง AI โดยตรง |
| GHAMRAWI25-014 | GHAMRAWI25 | ผู้บริหาร | Communicating success and celebrating it | ง16 ไม่รับ: เนื้อหาส่วนใหญ่มีทักษะครอบคลุม (C008b) |
| GHAMRAWI25-019 | GHAMRAWI25 | ผู้บริหาร | Participation in virtual communities of practice | ง17 ไม่รับ: เนื้อหาส่วนใหญ่มีทักษะครอบคลุม (C028, C018) |

## แหล่งที่ใช้ (23 แหล่ง)

| รหัส | ชื่อ | ปี | รายการในโครงสร้าง | อยู่ในทักษะของกรอบ |
|---|---|---|---|---|
| AILIT26 | Empowering Learners for the Age of AI: An AI Literacy Framework for Primary and Secondary Education | 2026 | 19 | 18 |
| AILLF26 | The AI Literacy Leadership Framework (AILLF): A Framework for AI-Enabled Leadership in Higher Education | 2026 | 8 | 7 |
| DEMATTHEWS26 | Leadership for artificial intelligence use in schools: A six-domain framework for ethical, equitable, and effective integration | 2026 | 29 | 26 |
| DP24 | AI Literacy: A Framework to Understand, Evaluate, and Use Emerging Technology | 2024 | 6 | 3 |
| EDUCAUSE24 | AI Literacy in Teaching and Learning: A Durable Framework for Higher Education | 2024 | 32 | 32 |
| GAICSTR25 | Generative artificial intelligence competency self-efficacy scale for teachers and researchers (GAICS-TR) in higher education | 2025 | 9 | 9 |
| GAILPT26 | Psychometric Properties of Generative AI Literacy Scale for Preservice Teachers: Evidence from a Scoping Review and Factor Analytic Validation | 2026 | 2 | 2 |
| GHAMRAWI25 | Effective school leadership enactment of GAI: a 5C's framework for integration | 2025 | 18 | 16 |
| IJEM26 | Artificial intelligence in school leadership: a multi-level framework for leadership capacity building | 2026 | 3 | 3 |
| INSAARD26 | Artificial Intelligence Competencies of Pre-Service Teachers | 2026 | 15 | 15 |
| MAILSPT26 | AI literacy for self-regulated learning among pre-service teachers: development and validation of a scale of ethical use, monitoring, motivation, regulation, and evaluation | 2026 | 5 | 5 |
| PINGMUANG26 | Development and Validation of an AI Literacy Scale for Pre-Service Teachers in Thailand | 2026 | 4 | 4 |
| SAIL26 | The Scaffolded AI Literacy (SAIL) Framework: Results of a Delphi Study for Equitable AI Literacy Framework Design in Education | 2026 | 29 | 24 |
| TAICS24 | Development and validation of teacher artificial intelligence (AI) competence self-efficacy (TAICS) scale | 2024 | 6 | 6 |
| TEDU-AIL26 | AI literacy for teacher educators: a holistic curriculum for capacity-building in higher education | 2026 | 3 | 3 |
| TGAIC25 | Assessing teachers' generative artificial intelligence competencies: instrument development and validation (T-GAIC) | 2025 | 5 | 5 |
| TPQIAI | มาตรฐานอาชีพและคุณวุฒิวิชาชีพ สมรรถนะสนับสนุนการทำงานด้านการใช้ปัญญาประดิษฐ์ (AI Literacy) | 2025 | 25 | 25 |
| UNESCO-CS22 | Artificial intelligence and digital transformation: competencies for civil servants | 2022 | 19 | 8 |
| UNESCO-S | AI competency framework for students | 2024 | 12 | 12 |
| UNESCO-T | AI competency framework for teachers | 2024 | 15 | 15 |
| UZHETH25 | AI Competence Framework for Teaching Staff | 2025 | 8 | 8 |
| YOON26 | What AI-digital competencies should teachers develop throughout their careers?: Designing a career-responsive framework through a Delphi study | 2026 | 17 | 15 |
| ZOU25 | Navigating the Future: Establishing a Framework for Educators' Pedagogic Artificial Intelligence Competence | 2025 | 11 | 11 |
