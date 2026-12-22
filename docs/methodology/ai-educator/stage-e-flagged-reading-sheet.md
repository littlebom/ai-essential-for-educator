# ใบอ่านรายการ K/S/A ที่มีเครื่องหมาย ก่อนส่งผู้เชี่ยวชาญ

สร้างด้วย `tools/ksa_read_sheet.py` เมื่อ 2026-12-16 จาก `out/ksa-items.csv` (ร่างฉบับแก้ 363 ข้อ) เจ้าของงานเลือกอ่านเฉพาะข้อที่มีเครื่องหมายก่อนส่งผู้เชี่ยวชาญ

**วิธีตอบ:** ตอบว่า "ตามที่แนะนำ" ถ้าเห็นด้วยทุกแถว หรือระบุเฉพาะแถวที่เห็นต่าง เช่น "ตามที่แนะนำ ยกเว้นแถว 12 ให้ตัด และแถว 40 แก้เป็น …"

| | จำนวน |
|---|---|
| ข้อในใบนี้ | 98 จาก 363 |
| อนุมาน (แหล่งไม่ได้เขียนไว้ตรง ๆ) | 66 |
| Claude เขียนใหม่ หรือเพิ่ม | 28 |
| ข้อความรู้ที่มีเนื้อหาเดียวกับข้อทักษะในทักษะเดียวกัน | 24 |
| Claude แนะนำให้คงไว้ | 96 |
| Claude แนะนำให้ตัด | 2 (แถว 73, 91) |

คำแนะนำมาจากการอ่านของ Claude: ข้อที่อนุมานแต่ละข้ออ่านเทียบกับคำอธิบายย่อของรายการต้นทางที่ข้อนั้นอ้าง ข้อที่น่าสงสัย 4 ข้อเปิดดูข้อความของแหล่งที่เก็บไว้ (2 ข้อมีข้อความรองรับ, 2 ข้อไม่มี จึงแนะนำให้ตัด) ข้อที่ Claude เขียนเองและข้อความรู้ที่มีเนื้อหาเดียวกับข้อทักษะ เจ้าของงานรับไว้แล้วในใบเสนอแก้ (ข้อ P1 และแถว 1 ถึง 53) จึงแนะนำให้คงไว้

คอลัมน์ "รายการต้นทางบอกว่า" เป็นคำอธิบายย่อภาษาอังกฤษที่ Claude เขียนตอนสกัด ไม่ใช่ข้อความของแหล่ง แสดงไม่เกินสองรายการต่อข้อ


### การใช้ AI อย่างมีจริยธรรม ปลอดภัย และเป็นไปตามกติกา (C001)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 1 | C001-A04 | ทัศนคติ | เคารพกติกาขององค์กร กฎหมาย และความซื่อตรงทางวิชาการ แม้ในกรณีที่การใช้ AI จะสะดวกกว่า<br>*Respect institutional rules, laws, and academic integrity even when using AI would be more convenient.* | Claude เขียนใหม่ | MAILSPT26-001: Uses AI tools in coursework honestly by following course rules and academic integrity policies, doing independent work where required, and not presenting AI-generated work as their own.<br>INSAARD26-006: Takes part in discussions about ethical AI use, supports the educational institution's AI guidelines, and advises others on using AI responsibly.<br>(และอีก 4 รายการ) | คงไว้ |

### การออกแบบและจัดการเรียนรู้โดยใช้ AI (C008a)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 2 | C008a-K01 | ความรู้ | อธิบายแนวทางการบูรณาการเครื่องมือ AI เข้ากับการออกแบบรายวิชา กลยุทธ์การสอน และกิจกรรมการเรียนรู้เพื่อบรรลุผลการเรียนรู้<br>*Explain how AI tools can be integrated into course design, teaching strategies, and learning activities to achieve learning outcomes.* | เนื้อหาเดียวกับ C008a-S01 | EDUCAUSE24-021: Applies AI tools to create and improve course content and to develop new teaching strategies.<br>UNESCO-T-004: Identifies and uses the pedagogical benefits of AI tools for subject-specific lesson planning, teaching and assessment while mitigating their risks.<br>(และอีก 2 รายการ) | คงไว้ |

### ความเข้าใจพื้นฐานเกี่ยวกับ AI (C005)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 3 | C005-K05 | ความรู้ | อธิบายกระบวนการหลักในการทำงานของ AI ได้แก่ การรับรู้ การแทนความรู้และการให้เหตุผล การเรียนรู้ และการโต้ตอบกับมนุษย์อย่างเป็นธรรมชาติ<br>*Describe the main processes by which AI works: perceiving, representing and reasoning, learning, and interacting naturally with people.* | Claude เพิ่ม | TPQIAI-003: Describes the main processes by which AI operates, namely perception, representation and reasoning, learning and natural interaction, together with its societal impact. | คงไว้ |

### อำนาจและความรับผิดชอบของมนุษย์ และการพิจารณาเชิงจริยธรรมต่อ AI (C002b)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 4 | C002b-S01 | ทักษะ | ตรวจสอบการออกแบบและการใช้เครื่องมือ AI เพื่อหาปัญหาเชิงจริยธรรม เช่น อคติ การปฏิบัติที่ไม่เป็นธรรม และความไม่โปร่งใส<br>*Examine the design and use of an AI tool for ethical problems such as bias, unfair treatment, and lack of transparency.* | Claude เขียนใหม่ | AILIT26-007: Judges whether a particular use of AI is consistent with ethical principles and human values, weighing trade-offs and who gains or is harmed.<br>DP24-005: Questions the biases and values embedded in AI outputs and weighs what AI gains and costs people, society and the environment before deciding to use it.<br>(และอีก 2 รายการ) | คงไว้ |

### ความเป็นธรรม ความทั่วถึง และความรับผิดชอบต่อสังคมในการใช้ AI (C009)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 5 | C009-A01 | ทัศนคติ | มุ่งมั่นให้การใช้ AI เกิดประโยชน์ต่อความเป็นอยู่ที่ดีของผู้คน และป้องกันอันตรายต่อผู้อื่นและสิ่งแวดล้อม<br>*Commit to making AI use serve human well-being and to preventing harm to other people and the environment.* | Claude เขียนใหม่ | AILIT26-019: Proposes and justifies changes to AI systems that better serve human well-being and society within technical, ethical and user constraints. | คงไว้ |

### การรู้ข้อจำกัดและประเมินผลของการใช้ AI (C010b)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 6 | C010b-A02 | ทัศนคติ | เห็นคุณค่าของความโปร่งใสและความรับผิดชอบในการใช้ AI เพื่อการเรียนรู้และการทำงาน<br>*Value transparency and accountability when using AI in learning and work.* | อนุมาน | SAIL26-011: Knows that AI output can be inaccurate and checks it, and explains why transparency, explainability and accountability matter and how to strengthen them. | คงไว้ |

### การมีส่วนร่วมของผู้มีส่วนได้ส่วนเสียในการนำ AI มาใช้ (C024)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 7 | C024-K02 | ความรู้ | ระบุขั้นตอนการเลือก ออกแบบ ประเมิน และปรับปรุงนโยบาย AI ที่ผู้มีส่วนได้ส่วนเสียที่หลากหลายควรเข้ามามีส่วนร่วม<br>*Identify the stages of AI tool selection, design, evaluation, and policy refinement where diverse stakeholders should participate.* | อนุมาน | DEMATTHEWS26-005: Involves diverse stakeholders in selecting, designing and refining AI tools.<br>DEMATTHEWS26-010: Engages stakeholders continuously in co-designing, evaluating and refining AI use and AI policies. | คงไว้ |
| 8 | C024-A01 | ทัศนคติ | ให้ความสำคัญกับการมีส่วนร่วมของผู้มีส่วนได้ส่วนเสียตั้งแต่ต้นและเชิงรุกเพื่อสร้างความไว้วางใจและประสานความร่วมมือสู่เป้าหมายด้าน AI<br>*Value early and proactive stakeholder engagement to build trust and align efforts around AI goals.* | อนุมาน | GHAMRAWI25-015: Engages stakeholders early and inclusively to secure their buy-in and participation in generative AI initiatives.<br>GHAMRAWI25-025: Engages stakeholders early and proactively to build trust and align efforts around the school's goals for generative AI. | คงไว้ |
| 9 | C024-A02 | ทัศนคติ | เปิดใจรับฟังมุมมองและข้อมูลป้อนกลับที่หลากหลายของผู้มีส่วนได้ส่วนเสียในการตัดสินใจนำ AI มาใช้<br>*Be open to diverse stakeholder perspectives and feedback when making decisions about AI adoption.* | อนุมาน | DEMATTHEWS26-005: Involves diverse stakeholders in selecting, designing and refining AI tools.<br>GHAMRAWI25-020: Uses stakeholder engagement and feedback mechanisms to keep generative AI initiatives responsive to the school community's needs. | คงไว้ |

### การประเมินและคัดเลือกเทคโนโลยี AI ให้เหมาะกับงาน (C007a)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 10 | C007a-K02 | ความรู้ | ระบุเกณฑ์ในการประเมินเครื่องมือและทรัพยากร AI ได้แก่ ความสอดคล้องกับเป้าหมาย ความถูกต้อง อคติ และความเป็นส่วนตัวของข้อมูล<br>*Identify criteria for evaluating AI tools and resources, including goal alignment, accuracy, bias, and data privacy.* | เนื้อหาเดียวกับ C007a-S02 | DEMATTHEWS26-014: Evaluates AI tools regularly for pedagogical soundness, instructional relevance, algorithmic bias and data privacy.<br>ZOU25-002: Evaluates and selects AI-generated resources that are accurate, free from bias, aligned with the curriculum and suited to students' needs and preferences.<br>(และอีก 1 รายการ) | คงไว้ |
| 11 | C007a-K03 | ความรู้ | อธิบายความแตกต่างของระบบ AI ด้านความเป็นอิสระ ความสามารถในการปรับตัว และความแม่นยำตามวัตถุประสงค์ การเขียนโปรแกรม และข้อมูลที่ใช้ฝึกฝน<br>*Explain how the purpose, programming, and training data of an AI system shape how autonomous, adaptive, and accurate it is.* | Claude เขียนใหม่ | AILIT26-013: Selects a suitable AI approach, such as rule-based or machine learning, by comparing how different systems work and what each does well. | คงไว้ |
| 12 | C007a-S01 | ทักษะ | เปรียบเทียบเทคโนโลยี เครื่องมือ และทรัพยากร AI เพื่อพิจารณาว่าควรใช้ AI เมื่อใดและอย่างไรให้เกิดประสิทธิผลกับงาน<br>*Compare AI technologies, tools, and resources to judge whether and how AI suits a given task.* | Claude เขียนใหม่ | AILIT26-013: Selects a suitable AI approach, such as rule-based or machine learning, by comparing how different systems work and what each does well.<br>TPQIAI-020: Analyses, compares and evaluates AI technologies in order to choose among them. | คงไว้ |

### การสร้างวัฒนธรรมการทดลองและนวัตกรรมด้าน AI (C018)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 13 | C018-K02 | ความรู้ | อธิบายเงื่อนไขที่ช่วยให้บุคลากรได้ทดลองใช้ AI ร่วมกัน ประเมินผล และสะท้อนคิด<br>*Describe conditions that help staff try out AI together, judge the results, and reflect on them.* | Claude เขียนใหม่; อนุมาน; เนื้อหาเดียวกับ C018-S02 | DEMATTHEWS26-019: Fosters collaborative learning in which staff experiment with AI, evaluate it and reflect on it. | คงไว้ |
| 14 | C018-A01 | ทัศนคติ | เปิดใจรับนวัตกรรมและการปรับปรุงอย่างต่อเนื่องในการนำ AI มาใช้ทางการศึกษา<br>*Be open to continuous improvement and innovation when integrating AI into education.* | อนุมาน | DEMATTHEWS26-011: Fosters a school culture of innovation, experimentation and continuous improvement. | คงไว้ |
| 15 | C018-A02 | ทัศนคติ | เห็นคุณค่าของการทดลองและการสะท้อนคิดว่าเป็นแนวทางสำคัญในการใช้ AI เพื่อยกระดับผลลัพธ์การเรียนรู้<br>*Value experimentation and reflection as essential ways to harness AI for better learning outcomes.* | อนุมาน | GHAMRAWI25-003: Builds a school culture that encourages staff to experiment with generative AI technologies and methods.<br>GHAMRAWI25-016: Encourages and empowers teachers and students to experiment and innovate with generative AI to improve learning. | คงไว้ |

### การใช้ AI เพื่อการวิจัย (C019)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 16 | C019-K01 | ความรู้ | อธิบายวิธีที่เครื่องมือ AI ช่วยสนับสนุนการทบทวนวรรณกรรมและการสร้างข้อค้นพบในการวิจัย<br>*Explain how AI tools support literature review and insight generation in research.* | อนุมาน; เนื้อหาเดียวกับ C019-S01 | EDUCAUSE24-008: Uses AI tools to strengthen research work such as data analysis, literature review and generating insights.<br>EDUCAUSE24-020: Uses AI tools in own research for data analysis, literature review and generating insights. | คงไว้ |
| 17 | C019-K02 | ความรู้ | อธิบายแนวทางการใช้ AI แบบรู้สร้างเพื่อช่วยกำหนดหัวข้อและเลือกวิธีวิจัยที่เหมาะสม<br>*Describe how generative AI assists in formulating research topics and selecting research methods.* | อนุมาน | GAICSTR25-006: Uses generative AI to formulate research topics, plan research, choose appropriate research methods, and adjust the research design in response to its feedback. | คงไว้ |
| 18 | C019-K03 | ความรู้ | ระบุแนวทางการนำเครื่องมือ AI มาใช้ในการวิเคราะห์ข้อมูลวิจัยเชิงคุณภาพและเชิงปริมาณ<br>*Identify ways to apply AI tools in analysing qualitative and quantitative research data.* | อนุมาน | GAICSTR25-007: Uses generative AI tools to analyse qualitative and quantitative research data, interpret results, and optimise the data analysis process. | คงไว้ |
| 19 | C019-A01 | ทัศนคติ | เปิดใจรับข้อเสนอแนะจาก AI เพื่อนำมาปรับปรุงแบบแผนการวิจัยและกระบวนการวิเคราะห์ข้อมูล<br>*Be open to using AI feedback to improve research designs and analysis processes.* | อนุมาน | GAICSTR25-006: Uses generative AI to formulate research topics, plan research, choose appropriate research methods, and adjust the research design in response to its feedback.<br>GAICSTR25-007: Uses generative AI tools to analyse qualitative and quantitative research data, interpret results, and optimise the data analysis process. | คงไว้ |

### ความเข้าใจผลกระทบของ AI ต่อสังคมและวัฒนธรรม (C020)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 20 | C020-A02 | ทัศนคติ | ตระหนักและคำนึงถึงผลกระทบทางสังคมของ AI ทั้งด้านบวกและด้านลบอย่างรอบคอบเมื่อใช้งานหรือสื่อสารเกี่ยวกับ AI<br>*Be careful to consider both positive and negative societal impacts when using or discussing AI.* | อนุมาน | SAIL26-020: Weighs the benefits and challenges of AI for society, work, creativity and participation, and analyses ways to reduce societal risks.<br>YOON26-002: Explains how AI and digital technologies change society, culture and jobs, and their positive and negative effects on individuals, communities and society. | คงไว้ |

### การพิจารณาว่าควรใช้ AI กับงานใดและอย่างไร (C023)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 21 | C023-K03 | ความรู้ | ระบุแนวทางแบ่งขั้นตอนของปัญหาที่ซับซ้อนระหว่างจุดแข็งของมนุษย์กับความสามารถของ AI<br>*Identify how a multi-step problem can be divided between human strengths and AI capabilities.* | เนื้อหาเดียวกับ C023-S02 | AILIT26-014: Breaks a problem into steps and assigns each step to people or to AI according to human strengths and AI capabilities. | คงไว้ |

### การจัดให้การใช้ AI สอดคล้องกับเป้าหมายและค่านิยมของสถานศึกษา (C057)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 22 | C057-K02 | ความรู้ | ระบุความเชื่อมโยงระหว่างเครื่องมือและแนวปฏิบัติด้าน AI กับแผนพัฒนา เป้าหมายของสถานศึกษา และมาตรฐานความเป็นส่วนตัวของข้อมูล<br>*Identify how AI tools and practices relate to school improvement plans, institutional goals, and data privacy standards.* | อนุมาน; เนื้อหาเดียวกับ C057-S02 | DEMATTHEWS26-009: Creates strategic plans that align AI tools with the school's improvement plans and strategies.<br>DEMATTHEWS26-013: Aligns AI-supported instructional platforms and practices with state, district and school goals.<br>(และอีก 1 รายการ) | คงไว้ |
| 23 | C057-S02 | ทักษะ | จัดให้เครื่องมือ AI ที่ใช้ในการสอนและในงานปฏิบัติการสอดคล้องกับเป้าหมายการพัฒนาสถานศึกษา ลำดับความสำคัญของต้นสังกัดและของชาติ และมาตรฐานความเป็นส่วนตัวของข้อมูล<br>*Align AI tools used for teaching and for school operations with school improvement goals, district and national priorities, and data privacy standards.* | Claude เขียนใหม่ | DEMATTHEWS26-013: Aligns AI-supported instructional platforms and practices with state, district and school goals.<br>DEMATTHEWS26-029: Aligns operational AI tools with school improvement goals, district priorities and data privacy standards. | คงไว้ |
| 24 | C057-A02 | ทัศนคติ | มุ่งมั่นส่งเสริมความโปร่งใสและความเห็นพ้องร่วมกันในหมู่ผู้มีส่วนได้ส่วนเสียเมื่อจัดวางการใช้ AI ให้สอดคล้องกับลำดับความสำคัญทางการศึกษา<br>*Commit to fostering transparency and shared consensus among school stakeholders when aligning AI with educational priorities.* | อนุมาน | GHAMRAWI25-008: Keeps the selection and implementation of generative AI solutions aligned with the school's core educational values and objectives. | คงไว้ |

### การส่งเสริมการใช้ AI อย่างสร้างสรรค์ในสถานศึกษา (C008b)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 25 | C008b-K01 | ความรู้ | อธิบายประโยชน์ของ AI เชิงสร้างสรรค์ต่อการสอน การเรียนรู้ และอนาคตของผู้เรียน<br>*Explain the benefits of generative AI for teaching, learning, and students' futures.* | อนุมาน | GHAMRAWI25-011: Advocates for generative AI in education by promoting its benefits for teaching, learning and students' futures. | คงไว้ |
| 26 | C008b-K02 | ความรู้ | อธิบายการใช้ AI เชิงสร้างสรรค์อย่างมีความรับผิดชอบและเป็นประโยชน์ทั่วทั้งสถานศึกษา<br>*Explain responsible and beneficial uses of generative AI across an educational institution.* | เนื้อหาเดียวกับ C008b-S02 | EDUCAUSE24-036: Explains and promotes responsible, beneficial uses of generative AI across the institution to foster ethical adoption. | คงไว้ |
| 27 | C008b-K03 | ความรู้ | อธิบายแนวปฏิบัติที่ดีในการใช้เครื่องมือ AI แบบปรับตัวและเชิงสร้างสรรค์เพื่อการเรียนรู้ที่ยึดผู้เรียนเป็นศูนย์กลาง<br>*Describe best practices for using adaptive and generative AI tools in student-centered learning.* | อนุมาน; เนื้อหาเดียวกับ C008b-S01 | DEMATTHEWS26-016: Promotes student-centred learning that makes good use of adaptive and generative AI tools. | คงไว้ |
| 28 | C008b-S01 | ทักษะ | ส่งเสริมการเรียนรู้ที่ยึดผู้เรียนเป็นศูนย์กลางโดยประยุกต์ใช้แนวปฏิบัติที่ดีของเครื่องมือ AI แบบปรับตัวและเชิงสร้างสรรค์<br>*Encourage student-centred learning that draws on good practice with adaptive and generative AI tools.* | Claude เขียนใหม่ | DEMATTHEWS26-016: Promotes student-centred learning that makes good use of adaptive and generative AI tools. | คงไว้ |
| 29 | C008b-A01 | ทัศนคติ | ให้ความสำคัญกับการนำ AI เชิงสร้างสรรค์มาใช้อย่างมีจริยธรรมและมีความรับผิดชอบทั่วทั้งสถานศึกษา<br>*Value ethical and responsible adoption of generative AI across the institution.* | อนุมาน | EDUCAUSE24-036: Explains and promotes responsible, beneficial uses of generative AI across the institution to foster ethical adoption. | คงไว้ |

### การเรียนรู้เรื่อง AI อย่างต่อเนื่อง (C028)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 30 | C028-K01 | ความรู้ | ระบุแหล่งเรียนรู้ที่เหมาะสมสำหรับพัฒนาความรู้ด้าน Generative AI อย่างต่อเนื่อง<br>*Identify appropriate sources for updating knowledge about generative AI.* | อนุมาน; เนื้อหาเดียวกับ C028-S01 | GAICSTR25-009: Keeps knowledge of generative AI current by regularly joining workshops and seminars, reading articles, and discussing its benefits and risks in the field.<br>GHAMRAWI25-024: Takes part in virtual communities of practice to keep up with emerging trends and good practices in generative AI. | คงไว้ |
| 31 | C028-K02 | ความรู้ | อธิบายแนวโน้มใหม่และแนวปฏิบัติที่ดีด้าน Generative AI<br>*Describe emerging trends and good practices in generative AI.* | อนุมาน | GHAMRAWI25-024: Takes part in virtual communities of practice to keep up with emerging trends and good practices in generative AI. | คงไว้ |
| 32 | C028-S04 | ทักษะ | ปฏิบัติตนเป็นแบบอย่างในการเรียนรู้เครื่องมือ แนวปฏิบัติ และประเด็นทางจริยธรรมของ AI อย่างต่อเนื่อง<br>*Set an example for colleagues by continuing to learn about AI tools, practices, and ethical issues.* | Claude เขียนใหม่ | DEMATTHEWS26-017: Models curiosity and ongoing learning about AI tools, practices and ethics. | คงไว้ |
| 33 | C028-A01 | ทัศนคติ | ใฝ่รู้ต่อความก้าวหน้าใหม่ ๆ ของเครื่องมือ แนวปฏิบัติ และจริยธรรมด้าน AI<br>*Stay curious about new developments in AI tools, working practices, and ethics.* | Claude เขียนใหม่ | DEMATTHEWS26-017: Models curiosity and ongoing learning about AI tools, practices and ethics. | คงไว้ |
| 34 | C028-A02 | ทัศนคติ | เห็นคุณค่าของการพัฒนาตนเองและการแลกเปลี่ยนเรียนรู้ด้าน Generative AI อย่างสม่ำเสมอ<br>*Value regular professional development and knowledge sharing on generative AI.* | อนุมาน | GAICSTR25-009: Keeps knowledge of generative AI current by regularly joining workshops and seminars, reading articles, and discussing its benefits and risks in the field.<br>GHAMRAWI25-024: Takes part in virtual communities of practice to keep up with emerging trends and good practices in generative AI. | คงไว้ |

### ความเข้าใจบทบาทของข้อมูลใน AI (C031)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 35 | C031-A01 | ทัศนคติ | ใส่ใจตรวจสอบคุณภาพและอคติของข้อมูลก่อนนำไปใช้ในระบบ AI<br>*Be careful to check data quality and bias before using data in AI systems.* | อนุมาน | SAIL26-008: Explains the role data plays in AI systems, including where data comes from, its quality and bias, and how systems learn patterns from it.<br>TPQIAI-005: Explains why data matters to AI and tells apart data types and good-quality from poor-quality data. | คงไว้ |
| 36 | C031-A02 | ทัศนคติ | เห็นคุณค่าของการเตรียมและจัดการข้อมูลที่ดีต่อประสิทธิภาพของแอปพลิเคชัน AI<br>*Value the role of well-prepared data in making AI applications work effectively.* | อนุมาน | SAIL26-019: Explains how AI applications depend on datasets and prepares and manages data for them. | คงไว้ |

### การจัดการและลดความเสี่ยงจาก AI (C034)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 37 | C034-A01 | ทัศนคติ | รับผิดชอบในการลดความเสี่ยงจากการใช้ AI ตามกรอบธรรมาภิบาลที่เกี่ยวข้อง<br>*Take responsibility for reducing AI risks in accordance with relevant governance frameworks.* | อนุมาน | TPQIAI-018: Identifies, assesses and reduces the risks of using AI in an organisation, in line with an AI governance framework. | คงไว้ |
| 38 | C034-A02 | ทัศนคติ | ให้ความสำคัญกับความเป็นส่วนตัวของข้อมูล ความซื่อตรงทางวิชาการ และการเข้าถึงอย่างเป็นธรรมในการใช้ AI<br>*Value data privacy, academic integrity, and fair access when using AI.* | อนุมาน | EDUCAUSE24-035: Deals with problems that generative AI raises, such as academic integrity, data privacy and fair access.<br>SAIL26-027: Applies ways of reducing AI risks, from basic privacy protections to strategies for safe, secure and reliable AI with ethical data handling. | คงไว้ |

### การวิเคราะห์ข้อมูลการเรียนรู้และให้ข้อมูลป้อนกลับด้วย AI (C036)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 39 | C036-K02 | ความรู้ | อธิบายวิธีการใช้ข้อมูลการเรียนรู้จากแดชบอร์ดและเครื่องมือวิเคราะห์ด้วย AI เพื่อประเมินผลสัมฤทธิ์และสถานะการเรียนรู้ของผู้เรียน<br>*Describe how learning data from AI dashboards and analysis tools can be used to evaluate student achievement and learning status.* | อนุมาน; เนื้อหาเดียวกับ C036-S01 | YOON26-012: Analyses learning data from AI-digital tools, such as dashboards, to identify student achievement and evaluate learning status, and adjusts teaching and learning strategies from the results. | คงไว้ |
| 40 | C036-S04 | ทักษะ | ออกแบบวิธีให้ข้อมูลป้อนกลับด้วย AI แบบใหม่ที่ส่งเสริมการเรียนรู้ด้วยตนเองของผู้เรียน และทำให้ข้อมูลป้อนกลับตอบสนองต่อผู้เรียนได้ดีขึ้น<br>*Design new ways of giving feedback with AI that build learners' self-direction and make feedback more responsive to learners.* | Claude เขียนใหม่ | ZOU25-008: Uses learning analytics, performance prediction tools and AI-generated feedback to understand student performance, target support and help students engage with and act on feedback. | คงไว้ |
| 41 | C036-A01 | ทัศนคติ | ให้ความสำคัญกับการสะท้อนคิดบนฐานข้อมูลหลักฐานจาก AI เพื่อปรับปรุงการจัดการเรียนรู้และพัฒนาการสอนอย่างต่อเนื่อง<br>*Value evidence-based reflection using AI analysis results to continuously improve teaching and learning practices.* | อนุมาน | YOON26-012: Analyses learning data from AI-digital tools, such as dashboards, to identify student achievement and evaluate learning status, and adjusts teaching and learning strategies from the results.<br>YOON26-013: Gives learners tailored, personalised feedback based on performance and achievement data from AI-digital tools and improves the teaching and learning process from the analysed outcomes. | คงไว้ |
| 42 | C036-A02 | ทัศนคติ | เปิดรับการนำแนวทางการให้ข้อมูลป้อนกลับด้วย AI มาใช้เพื่อสนับสนุนความก้าวหน้าเฉพาะบุคคลและการเรียนรู้ด้วยตนเองของผู้เรียน<br>*Be willing to adopt AI-assisted feedback practices that support personalised learner progress and self-directed learning.* | อนุมาน | YOON26-013: Gives learners tailored, personalised feedback based on performance and achievement data from AI-digital tools and improves the teaching and learning process from the analysed outcomes.<br>ZOU25-008: Uses learning analytics, performance prediction tools and AI-generated feedback to understand student performance, target support and help students engage with and act on feedback. | คงไว้ |

### การประเมินผลและความคุ้มค่าของการนำ AI มาใช้ในองค์กร (C047)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 43 | C047-K01 | ความรู้ | อธิบายนัยเชิงกลยุทธ์ของการนำ AI มาใช้ต่อการเปลี่ยนแปลงองค์กร การจัดสรรทรัพยากร และธรรมาภิบาลระยะยาว<br>*Explain the strategic implications of AI adoption for organisational transformation, resource allocation, and long-term governance.* | เนื้อหาเดียวกับ C047-S03 | AILLF26-002: Assesses what AI adoption means for the institution, including organisational transformation, competitive positioning, curriculum adaptation, resource allocation and long-term governance. | คงไว้ |
| 44 | C047-K02 | ความรู้ | ระบุประโยชน์และความท้าทายของ Generative AI ต่อการดำเนินงานขององค์กรและบริการผู้เรียน<br>*Identify the benefits and challenges of generative AI for institutional operations and student services.* | เนื้อหาเดียวกับ C047-S01 | EDUCAUSE24-029: Assesses the benefits and challenges that generative AI brings to institutional operations and student services. | คงไว้ |
| 45 | C047-K03 | ความรู้ | อธิบายเกณฑ์การประเมินความคุ้มค่าของการนำ AI มาใช้ในด้านเทคโนโลยี บุคลากร และงบประมาณ<br>*Describe criteria for evaluating the cost-effectiveness of AI adoption across technology, people, and finance.* | อนุมาน; เนื้อหาเดียวกับ C047-S02 | TPQIAI-023: Assesses whether adopting AI is worthwhile for an organisation in terms of technology, people and finance, and summarises the result. | คงไว้ |
| 46 | C047-A01 | ทัศนคติ | ให้ความสำคัญกับการประเมินประโยชน์ ความท้าทาย และความคุ้มค่าอย่างรอบด้านก่อนตัดสินใจนำ AI มาใช้<br>*Value comprehensive evaluation of benefits, challenges, and cost-effectiveness before deciding to adopt AI.* | อนุมาน | EDUCAUSE24-029: Assesses the benefits and challenges that generative AI brings to institutional operations and student services.<br>TPQIAI-023: Assesses whether adopting AI is worthwhile for an organisation in terms of technology, people and finance, and summarises the result. | คงไว้ |
| 47 | C047-A02 | ทัศนคติ | คำนึงถึงธรรมาภิบาลระยะยาวและผลกระทบต่อองค์กรในการตัดสินใจนำ AI มาใช้<br>*Be mindful of long-term governance and organisational impact when making decisions about AI adoption.* | อนุมาน | AILLF26-002: Assesses what AI adoption means for the institution, including organisational transformation, competitive positioning, curriculum adaptation, resource allocation and long-term governance. | คงไว้ |

### การกำหนดวิสัยทัศน์ร่วมด้าน AI (C056)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 48 | C056-K02 | ความรู้ | ระบุแนวทางการเชื่อมโยงเป้าหมายการใช้ AI ให้สอดคล้องกับวิสัยทัศน์ของสถานศึกษา เขตพื้นที่ และชุมชน<br>*Identify ways to align AI integration goals with school, district, and community values.* | อนุมาน | DEMATTHEWS26-008: Develops with others a shared vision for AI integration that matches the school vision, district goals and community values. | คงไว้ |
| 49 | C056-K03 | ความรู้ | อธิบายบทบาทของการสื่อสารและการสร้างความร่วมมือในการสร้างความเป็นเจ้าของร่วมกันต่อโครงการด้าน AI<br>*Describe the role of open communication and partnerships in building collective ownership of AI initiatives.* | อนุมาน | GHAMRAWI25-021: Facilitates open communication among educators, administrators, industry experts and researchers to build a shared vision for generative AI. | คงไว้ |
| 50 | C056-A01 | ทัศนคติ | เห็นคุณค่าของการมีวิสัยทัศน์ที่มอง AI เป็นพลังขับเคลื่อนนวัตกรรมทางการศึกษา<br>*Value visionary thinking that treats AI as a driver of educational innovation.* | อนุมาน | GHAMRAWI25-001: Envisions how generative AI can substantially improve educational practices and outcomes and sets a direction for its adoption. | คงไว้ |
| 51 | C056-A03 | ทัศนคติ | มุ่งมั่นสร้างวัฒนธรรมแห่งความไว้วางใจและความร่วมมือในการนำ AI มาใช้ในสถานศึกษา<br>*Commit to fostering a culture of trust and collaboration around AI adoption.* | อนุมาน | GHAMRAWI25-021: Facilitates open communication among educators, administrators, industry experts and researchers to build a shared vision for generative AI. | คงไว้ |

### การใช้ AI ในงานบริหารและงานปฏิบัติการ (C067)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 52 | C067-K01 | ความรู้ | ระบุงานบริหารประจำที่สามารถใช้เครื่องมือ AI ช่วยทำงานอัตโนมัติได้ เช่น การจัดตารางเวลา การรายงานการเข้าเรียน และการสื่อสารพื้นฐาน<br>*Identify which routine administrative work AI tools can take over, for example timetabling, attendance reports, and standard messages.* | Claude เขียนใหม่; อนุมาน; เนื้อหาเดียวกับ C067-S01 | DEMATTHEWS26-026: Automates routine administrative tasks such as scheduling, attendance reporting and basic communications with AI. | คงไว้ |
| 53 | C067-K02 | ความรู้ | อธิบายวิธีที่เครื่องมือ AI ช่วยสนับสนุนการติดตามการปฏิบัติตามกฎระเบียบ การจัดทำงบประมาณ และการจัดสรรทรัพยากร<br>*Explain how AI tools support compliance tracking, budgeting, and resource allocation in educational administration.* | อนุมาน | DEMATTHEWS26-027: Uses AI tools to support compliance tracking, budgeting and resource allocation. | คงไว้ |
| 54 | C067-S01 | ทักษะ | ใช้เครื่องมือ AI ในการทำงานบริหารประจำแบบอัตโนมัติ เช่น การจัดตารางเวลา การรายงานการเข้าเรียน และการสื่อสารพื้นฐาน<br>*Use AI tools to carry out routine administrative work automatically, such as timetabling, attendance reports, and standard messages.* | Claude เขียนใหม่ | DEMATTHEWS26-026: Automates routine administrative tasks such as scheduling, attendance reporting and basic communications with AI. | คงไว้ |
| 55 | C067-S02 | ทักษะ | ใช้เครื่องมือ AI เพื่อสนับสนุนการติดตามการปฏิบัติตามกฎระเบียบ การจัดทำงบประมาณ และการจัดสรรทรัพยากร<br>*Use AI tools to help track regulatory compliance, prepare budgets, and allocate resources.* | Claude เขียนใหม่ | DEMATTHEWS26-027: Uses AI tools to support compliance tracking, budgeting and resource allocation. | คงไว้ |
| 56 | C067-A01 | ทัศนคติ | เปิดรับการนำเครื่องมือ AI มาใช้เพื่อลดภาระงานบริหารประจำและเพิ่มประสิทธิภาพในการปฏิบัติงาน<br>*Be open to adopting AI tools to streamline routine administrative tasks and improve operational efficiency.* | อนุมาน | DEMATTHEWS26-026: Automates routine administrative tasks such as scheduling, attendance reporting and basic communications with AI.<br>EDUCAUSE24-031: Builds generative AI tools into daily administrative work and finds ways they raise productivity and efficiency. | คงไว้ |

### การปรับกลยุทธ์อย่างยืดหยุ่นเพื่อนำ AI มาใช้ (C085)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 57 | C085-S03 | ทักษะ | ทำงานเป็นรอบสั้น ๆ แบบคล่องตัว เพื่อให้โครงการทดลองด้าน AI ได้รับการทดสอบอย่างเพียงพอตั้งแต่ระยะเริ่มต้น<br>*Work in short, iterative cycles so that experimental AI initiatives are tested early and often enough.* | Claude เขียนใหม่ | UNESCO-CS22-009: Plans long-term visions, projects and initiatives that stay flexible and adapts them rapidly during implementation when circumstances change. | คงไว้ |
| 58 | C085-A03 | ทัศนคติ | ให้ความสำคัญกับการพัฒนาอย่างต่อเนื่องและการตอบสนองต่อความเปลี่ยนแปลงของเทคโนโลยี AI<br>*Value steady improvement and quick adjustment as AI technologies change.* | Claude เขียนใหม่ | GHAMRAWI25-002: Adjusts strategies to changing circumstances so that generative AI initiatives fit into the school's existing frameworks. | คงไว้ |

### การนำร่องขนาดเล็กก่อนขยายผล (C086)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 59 | C086-S03 | ทักษะ | จัดสรรเวลาและทรัพยากรให้เพียงพอสำหรับการทดสอบและประเมินผลในแต่ละระยะของโครงการ<br>*Set aside enough time and resources to test and evaluate at each stage of a project.* | Claude เขียนใหม่ | UNESCO-CS22-017: Improves what exists through incremental, rapid development with prototypes, tests and experiments, and accepts and learns from mistakes during the project cycle. | คงไว้ |
| 60 | C086-A02 | ทัศนคติ | ให้ความสำคัญกับการขยายผล AI อย่างค่อยเป็นค่อยไปบนฐานหลักฐานมากกว่าการนำไปใช้เต็มรูปแบบทันที<br>*Value gradual, evidence-based scaling of AI over immediate full-scale deployment.* | อนุมาน | GHAMRAWI25-004: Starts generative AI adoption with small pilot projects and scales up the successful ones to manage risk.<br>GHAMRAWI25-009: Evaluates generative AI applications through pilot tests and small-scale trials in real settings before wider use. | คงไว้ |

### การใช้ AI กำกับการเรียนรู้ของตนเอง (C095)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 61 | C095-K01 | ความรู้ | อธิบายวิธีใช้เครื่องมือ AI เพื่อตรวจสอบความเข้าใจและระบุช่องว่างในการเรียนรู้ของตนเอง<br>*Explain how AI tools can be used to check one's own understanding and identify learning gaps.* | อนุมาน; เนื้อหาเดียวกับ C095-S01 | MAILSPT26-002: Uses AI tools to check their own understanding of a topic, notice gaps and confusion, and review progress while working on a learning task. | คงไว้ |
| 62 | C095-K02 | ความรู้ | อธิบายแนวทางการใช้เครื่องมือ AI เพื่อเสริมสร้างแรงจูงใจและความมั่นใจเมื่อเผชิญกับงานที่ท้าทาย<br>*Describe ways AI tools can support motivation and confidence during challenging learning tasks.* | อนุมาน; เนื้อหาเดียวกับ C095-S02 | MAILSPT26-003: Uses AI tools to keep up their own motivation, effort and confidence when study tasks feel difficult or unappealing. | คงไว้ |
| 63 | C095-K03 | ความรู้ | ระบุวิธีใช้เครื่องมือ AI เพื่อช่วยจัดระเบียบงาน จัดลำดับความสำคัญ และวางแผนเวลาในการเรียนรู้<br>*Identify how AI tools can assist in organizing study tasks, prioritizing steps, and scheduling learning time.* | อนุมาน | MAILSPT26-004: Uses AI tools to plan and organise their own study by identifying resources, dividing assignments into steps, setting priorities and scheduling time. | คงไว้ |
| 64 | C095-A01 | ทัศนคติ | เปิดใจรับรู้และสะท้อนคิดถึงจุดบกพร่องในการเรียนรู้ของตนเองอย่างตรงไปตรงมาเมื่อใช้เครื่องมือ AI ประเมินตนเอง<br>*Be willing to reflect honestly on one's own learning gaps when using AI tools for self-assessment.* | อนุมาน | MAILSPT26-002: Uses AI tools to check their own understanding of a topic, notice gaps and confusion, and review progress while working on a learning task. | คงไว้ |
| 65 | C095-A02 | ทัศนคติ | รับผิดชอบในการรักษาแรงจูงใจและวินัยการเรียนรู้ของตนเองอย่างต่อเนื่องโดยมี AI เป็นเครื่องมือสนับสนุน<br>*Take responsibility for sustaining one's own motivation and study discipline with AI support.* | อนุมาน | MAILSPT26-003: Uses AI tools to keep up their own motivation, effort and confidence when study tasks feel difficult or unappealing.<br>MAILSPT26-004: Uses AI tools to plan and organise their own study by identifying resources, dividing assignments into steps, setting priorities and scheduling time. | คงไว้ |

### ความเข้าใจเรื่องอคติของ AI (C022)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 66 | C022-K03 | ความรู้ | ระบุวิธีลดอคติในระบบ AI ด้วยการทำให้ชุดข้อมูลมีความหลากหลายมากขึ้น<br>*Identify ways to reduce bias in AI systems by making datasets more diverse.* | เนื้อหาเดียวกับ C022-S03 | SAIL26-023: Explains how bias arises in AI systems from data, analyses its effects, and proposes ways to make datasets more diverse.<br>AILIT26-006: Explains how biased data, design choices and vested interests can lead AI systems to reinforce unfair treatment of groups in society. | คงไว้ |

### การสร้างความร่วมมือกับภาคีภายนอกด้าน AI (C026)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 67 | C026-K01 | ความรู้ | ระบุประเภทของภาคีภายนอกที่สามารถสนับสนุนการพัฒนาบุคลากรด้าน AI ได้<br>*Identify types of external partners that can support AI professional development.* | อนุมาน; เนื้อหาเดียวกับ C026-S01 | DEMATTHEWS26-021: Identifies external partners and works with them to support professional development on AI. | คงไว้ |
| 68 | C026-K02 | ความรู้ | อธิบายบทบาทของความร่วมมือกับภาคีภายนอกในการสนับสนุนการดำเนินโครงการด้าน AI ของสถานศึกษา<br>*Explain how external partnerships support the implementation of AI initiatives in schools.* | อนุมาน; เนื้อหาเดียวกับ C026-S02 | GHAMRAWI25-022: Seeks out and develops partnerships that support the implementation of generative AI initiatives in the school. | คงไว้ |
| 69 | C026-S01 | ทักษะ | แสวงหาและทำงานร่วมกับภาคีภายนอกเพื่อจัดการพัฒนาบุคลากรด้าน AI<br>*Find and work with external partners to deliver AI professional development for staff.* | Claude เขียนใหม่ | DEMATTHEWS26-021: Identifies external partners and works with them to support professional development on AI. | คงไว้ |
| 70 | C026-A02 | ทัศนคติ | เปิดรับการทำงานร่วมกับหน่วยงานภายนอกในการดำเนินโครงการด้าน AI<br>*Be open to collaborating with external organizations on AI initiatives.* | อนุมาน | GHAMRAWI25-022: Seeks out and develops partnerships that support the implementation of generative AI initiatives in the school. | คงไว้ |

### การจำแนกประเภทของ AI (C030)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 71 | C030-K01 | ความรู้ | อธิบายความแตกต่างระหว่างระบบ AI กับระบบที่ไม่ใช่ AI<br>*Explain the difference between AI systems and non-AI systems.* | เนื้อหาเดียวกับ C030-S01 | SAIL26-007: Tells AI from non-AI systems and compares the main kinds of AI, their strengths, limits and suitable uses. | คงไว้ |
| 72 | C030-K03 | ความรู้ | ระบุจุดแข็ง ข้อจำกัด และการใช้งานที่เหมาะสมของ AI แต่ละประเภท<br>*Identify the strengths, limitations, and suitable uses of different types of AI.* | เนื้อหาเดียวกับ C030-S03 | SAIL26-007: Tells AI from non-AI systems and compares the main kinds of AI, their strengths, limits and suitable uses. | คงไว้ |
| 73 | C030-A01 | ทัศนคติ | รอบคอบในการตรวจสอบว่าระบบใดเป็น AI หรือไม่ใช่ AI ก่อนเชื่อถือหรือนำไปใช้งาน<br>*Be careful to verify whether a system is AI or non-AI before relying on it.* | อนุมาน | SAIL26-007: Tells AI from non-AI systems and compares the main kinds of AI, their strengths, limits and suitable uses. | **ตัด**: รายการต้นทางพูดถึงการแยก AI ออกจากระบบที่ไม่ใช่ AI เท่านั้น ทัศนคติ "ตรวจก่อนเชื่อถือว่าระบบเป็น AI หรือไม่" เป็นสิ่งที่โมเดลเติมเอง; ทักษะยังเหลือทัศนคติ C030-A02 |
| 74 | C030-A02 | ทัศนคติ | เปิดใจเรียนรู้ประเภทต่าง ๆ ของ AI รวมถึงขีดความสามารถและข้อจำกัดตามความเป็นจริง<br>*Be open to understanding different types of AI and their realistic capabilities and limits.* | อนุมาน | SAIL26-007: Tells AI from non-AI systems and compares the main kinds of AI, their strengths, limits and suitable uses.<br>TPQIAI-002: Distinguishes narrow, general and super AI. | คงไว้ |

### ความเข้าใจนโยบายและธรรมาภิบาลด้าน AI (C033)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 75 | C033-K03 | ความรู้ | ระบุนโยบายด้าน AI ขององค์กรที่ครอบคลุมการใช้งานที่ยอมรับได้ ความมั่นคงปลอดภัย และความรับผิดชอบ<br>*Identify organisational AI policies covering acceptable use, security, safety, and accountability.* | เนื้อหาเดียวกับ C033-S02 | TPQIAI-024: Identifies organisational AI policies covering acceptable use, security and safety, and accountability. | คงไว้ |
| 76 | C033-S02 | ทักษะ | ปฏิบัติตามนโยบายด้าน AI ขององค์กรเกี่ยวกับการใช้งานที่ยอมรับได้ ความปลอดภัย และความรับผิดชอบในการทำงาน<br>*Apply organisational AI policies on acceptable use, safety, and accountability in daily work.* | อนุมาน | TPQIAI-024: Identifies organisational AI policies covering acceptable use, security and safety, and accountability. | คงไว้ |
| 77 | C033-A01 | ทัศนคติ | เห็นความสำคัญของการกำกับดูแลและตรวจสอบเพื่อชี้นำการใช้ AI อย่างรับผิดชอบ<br>*Value governance and oversight in guiding responsible AI use.* | อนุมาน | SAIL26-024: Understands that AI needs governance and oversight, describes existing AI policies and regulations, and discusses the effect of AI on governance using a principles-based approach. | คงไว้ |

### การวิเคราะห์และแก้ปัญหาในการใช้เทคโนโลยี AI และดิจิทัล (C035)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 78 | C035-A02 | ทัศนคติ | ระมัดระวังในการคำนึงถึงความต้องการของผู้ใช้งานและความเสี่ยงที่อาจเกิดขึ้นเมื่อตัดสินใจเลือกใช้โซลูชัน AI หรือดิจิทัล<br>*Be careful to consider user needs and potential risks when deciding on AI or digital solutions.* | อนุมาน | UNESCO-CS22-007: Analyses a problem in depth to find its root cause from the users' perspective, applies critical thinking, and decides on and implements solutions, including judging where digital or AI technology fits. | คงไว้ |

### ความโปร่งใสของการตัดสินใจที่ใช้ AI (C051)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 79 | C051-K01 | ความรู้ | อธิบายหลักการที่เครื่องมือ AI ใช้ในการตัดสินใจให้ผู้ได้รับผลกระทบเข้าใจได้<br>*Explain how AI tools reach decisions in ways that affected people can understand.* | อนุมาน; เนื้อหาเดียวกับ C051-S02 | DEMATTHEWS26-004: Ensures that the models by which AI tools reach decisions are transparent to those affected. | คงไว้ |
| 80 | C051-K02 | ความรู้ | ระบุข้อมูลที่ผู้มีส่วนได้ส่วนเสียจำเป็นต้องทราบเพื่อเข้าใจการตัดสินใจที่ใช้ AI ประกอบ<br>*Identify what information stakeholders need to understand AI-informed decisions.* | อนุมาน | AILLF26-010: Communicates AI-informed decisions transparently to institutional stakeholders. | คงไว้ |
| 81 | C051-A01 | ทัศนคติ | ให้ความสำคัญกับความโปร่งใสในการสื่อสารการตัดสินใจที่ใช้ AI ประกอบ<br>*Value transparency when communicating decisions made with AI.* | อนุมาน | AILLF26-010: Communicates AI-informed decisions transparently to institutional stakeholders. | คงไว้ |

### การวิจัยภาคสนามเรื่องการใช้ AI ในการศึกษา (C003b)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 82 | C003b-K01 | ความรู้ | ระบุปัญหาและจุดที่ควรปรับปรุงที่พบบ่อยในการใช้ AI ในบริบททางการศึกษา<br>*Identify common problems and areas for improvement when using AI in educational settings.* | อนุมาน | YOON26-015: Recognises areas for improvement in the educational use of AI-digital technologies, defines the problems and designs research on them, and carries out collaborative research with fellow teachers and education experts. | คงไว้ |
| 83 | C003b-K02 | ความรู้ | อธิบายวิธีการออกแบบวัตถุประสงค์และวิธีวิจัยอย่างเป็นระบบสำหรับการศึกษาเรื่องการใช้ AI ในการศึกษา<br>*Explain how to design systematic research objectives and methods for studying AI use in education.* | อนุมาน; เนื้อหาเดียวกับ C003b-S02 | YOON26-015: Recognises areas for improvement in the educational use of AI-digital technologies, defines the problems and designs research on them, and carries out collaborative research with fellow teachers and education experts. | คงไว้ |
| 84 | C003b-S03 | ทักษะ | ดำเนินการวิจัยภาคสนามร่วมกับเพื่อนครูและผู้เชี่ยวชาญทางการศึกษาเพื่อแก้ปัญหาการใช้ AI ในชั้นเรียน<br>*Carry out joint field research with other teachers and education specialists on problems of using AI in the classroom.* | Claude เขียนใหม่ | YOON26-015: Recognises areas for improvement in the educational use of AI-digital technologies, defines the problems and designs research on them, and carries out collaborative research with fellow teachers and education experts. | คงไว้ |
| 85 | C003b-A01 | ทัศนคติ | เห็นคุณค่าของการทำวิจัยร่วมกับเพื่อนครูและผู้เชี่ยวชาญเพื่อพัฒนาการใช้ AI ในชั้นเรียน<br>*Value collaborative inquiry with fellow teachers and experts to improve classroom AI practices.* | อนุมาน | YOON26-015: Recognises areas for improvement in the educational use of AI-digital technologies, defines the problems and designs research on them, and carries out collaborative research with fellow teachers and education experts. | คงไว้ |
| 86 | C003b-A02 | ทัศนคติ | เปิดใจตรวจสอบการใช้ AI ของตนเองอย่างมีวิจารณญาณเพื่อค้นหาจุดที่ควรปรับปรุง<br>*Be willing to examine one's own AI practices critically to find areas for improvement.* | อนุมาน | YOON26-015: Recognises areas for improvement in the educational use of AI-digital technologies, defines the problems and designs research on them, and carries out collaborative research with fellow teachers and education experts. | คงไว้ |

### ความเข้าใจผลกระทบของ AI ต่อสิ่งแวดล้อม (C039)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 87 | C039-K03 | ความรู้ | อธิบายว่าผลกระทบด้านความยั่งยืนในระยะยาวของ AI ขึ้นอยู่กับวิธีการนำไปใช้และการใช้งาน<br>*Explain that how AI is deployed and used determines its long-term effect on sustainability.* | Claude เขียนใหม่ | AILIT26-005: Describes the energy, water and material demands of AI systems and analyses how personal, design and business choices change that footprint. | คงไว้ |

### การเตรียมผู้เรียนให้ใช้ Generative AI เป็น (C109)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 88 | C109-K01 | ความรู้ | ระบุทักษะการรู้ดิจิทัลที่ผู้เรียนต้องมีเพื่อใช้งานในสภาพแวดล้อมที่ขับเคลื่อนด้วย AI<br>*Identify the digital literacy skills students need to navigate AI-driven environments.* | อนุมาน | TGAIC25-003: Prepares students with the GenAI knowledge, skills and attitudes they need for GenAI-supported learning and future work, including digital literacy for AI-driven environments. | คงไว้ |
| 89 | C109-K02 | ความรู้ | อธิบายแนวทางที่ Generative AI ช่วยสนับสนุนการเรียนรู้และการทำงานในอนาคตของผู้เรียน<br>*Describe how Generative AI supports student learning and future work.* | อนุมาน | TGAIC25-003: Prepares students with the GenAI knowledge, skills and attitudes they need for GenAI-supported learning and future work, including digital literacy for AI-driven environments. | คงไว้ |
| 90 | C109-A01 | ทัศนคติ | เห็นความสำคัญของการเตรียมความพร้อมผู้เรียนสำหรับสภาพแวดล้อมที่ขับเคลื่อนด้วย AI<br>*Value the importance of preparing students for AI-driven environments.* | อนุมาน | TGAIC25-003: Prepares students with the GenAI knowledge, skills and attitudes they need for GenAI-supported learning and future work, including digital literacy for AI-driven environments. | คงไว้ |
| 91 | C109-A02 | ทัศนคติ | มุ่งมั่นส่งเสริมทัศนคติที่ดีต่อการใช้ Generative AI ให้แก่ผู้เรียน<br>*Be committed to fostering positive attitudes toward Generative AI among students.* | อนุมาน | TGAIC25-003: Prepares students with the GenAI knowledge, skills and attitudes they need for GenAI-supported learning and future work, including digital literacy for AI-driven environments. | **ตัด**: ข้อความของแหล่ง (TGAIC25-003) พูดถึงการสอนการรู้ดิจิทัลและช่วยผู้เรียนพัฒนาทักษะ ไม่ได้พูดถึงการสร้าง "ทัศนคติที่ดี" ต่อ Generative AI ซึ่งเป็นการตัดสินคุณค่าที่โมเดลเติมเอง; ทักษะยังเหลือทัศนคติ C109-A01 |

### การพัฒนาบุคลากรด้าน AI (N001)

| แถว | รหัส | ประเภท | ข้อความ | เครื่องหมาย | รายการต้นทางบอกว่า | คำแนะนำ |
|---|---|---|---|---|---|---|
| 92 | N001-K01 | ความรู้ | ระบุเรื่องที่การพัฒนาบุคลากรด้าน AI ต้องครอบคลุม ได้แก่ การใช้อย่างมีจริยธรรม การรู้เท่าทันข้อมูล และการประยุกต์ใช้ในการสอน<br>*Identify the areas that staff development on AI needs to cover, including ethical use, data literacy, and applications in teaching.* | Claude เพิ่ม; อนุมาน | DEMATTHEWS26-018: Provides targeted training for staff on ethical AI use, data literacy and instructional applications of AI. | คงไว้ |
| 93 | N001-K02 | ความรู้ | อธิบายเหตุผลที่การพัฒนาวิชาชีพด้าน Generative AI ต้องปรับให้เหมาะกับความต้องการและความสนใจที่ต่างกันของบุคลากร<br>*Explain why professional development on generative AI has to fit staff members' different needs and interests.* | Claude เพิ่ม; อนุมาน | GHAMRAWI25-017: Provides differentiated professional development that matches staff members' diverse needs and interests in generative AI. | คงไว้ |
| 94 | N001-S01 | ทักษะ | จัดการอบรมให้บุคลากรโดยมุ่งเป้าที่การใช้ AI อย่างมีจริยธรรม การรู้เท่าทันข้อมูล และการประยุกต์ใช้ AI ในการสอน<br>*Organise training for staff that targets ethical AI use, data literacy, and applications of AI in teaching.* | Claude เพิ่ม | DEMATTHEWS26-018: Provides targeted training for staff on ethical AI use, data literacy and instructional applications of AI. | คงไว้ |
| 95 | N001-S02 | ทักษะ | จัดการพัฒนาวิชาชีพและการโค้ชที่ช่วยให้บุคลากรใช้ AI อย่างมีจริยธรรมและเกิดผลดีต่อการสอน<br>*Arrange professional development and coaching that help staff use AI ethically and to good effect in teaching.* | Claude เพิ่ม | DEMATTHEWS26-015: Provides professional development and coaching on ethical and instructionally effective use of AI. | คงไว้ |
| 96 | N001-S03 | ทักษะ | จัดการพัฒนาวิชาชีพด้าน Generative AI หลายรูปแบบและหลายระดับ ให้เหมาะกับความต้องการและความสนใจของบุคลากรแต่ละคน<br>*Offer professional development on generative AI in different forms and levels so that it fits each staff member's needs and interests.* | Claude เพิ่ม | GHAMRAWI25-017: Provides differentiated professional development that matches staff members' diverse needs and interests in generative AI. | คงไว้ |
| 97 | N001-A01 | ทัศนคติ | เห็นคุณค่าของการพัฒนาศักยภาพบุคลากรในฐานะเงื่อนไขของการใช้ AI อย่างมีจริยธรรมและได้ผลในสถานศึกษา<br>*Value building staff capability as a condition for ethical and effective AI use in the institution.* | Claude เพิ่ม; อนุมาน | DEMATTHEWS26-015: Provides professional development and coaching on ethical and instructionally effective use of AI.<br>DEMATTHEWS26-018: Provides targeted training for staff on ethical AI use, data literacy and instructional applications of AI. | คงไว้ |
| 98 | N001-A02 | ทัศนคติ | เคารพความแตกต่างของบุคลากรในด้านความพร้อมและความสนใจต่อ AI<br>*Respect differences among staff in their readiness for and interest in AI.* | Claude เพิ่ม; อนุมาน | GHAMRAWI25-017: Provides differentiated professional development that matches staff members' diverse needs and interests in generative AI. | คงไว้ |
