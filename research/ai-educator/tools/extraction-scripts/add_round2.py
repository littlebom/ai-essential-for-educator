import csv, sys, collections
path = sys.argv[1]
rows = list(csv.DictReader(open(path, encoding='utf-8')))
cols = list(rows[0].keys())
before = len(rows)
D = '2026-12-15'
def r(id, title, publisher, year, version, landing, licence, family, audience, method, status, expected, note, verb, file_url=''):
    return dict(id=id, title=title, publisher=publisher, year=year, version=version, landing_url=landing, file_url=file_url,
                licence=licence, family=family, role='tbd (owner)', audience=audience, method=method, accessed=D,
                status=status, expected_items=expected, note=note, verbatim_ok=verb)
new = [
 r('GAICSTR25','Generative artificial intelligence competency self-efficacy scale for teachers and researchers (GAICS-TR) in higher education',
   'Xia, Yang, Weng, Cilsalar-Sagnak, Cheng, Chiu; Journal of Computers in Education (Springer)','2025','published 08 December 2025; doi 10.1007/s40692-025-00373-y',
   'https://link.springer.com/article/10.1007/s40692-025-00373-y','CC BY 4.0 (rights statement on article page)','research',
   'academics in higher education (teaching and research)','framework from literature; scale validated with 787 academics from nine universities; CFA',
   'partial','4 domains / 9 dimensions','Claude proposal: core for occupation 5 (university lecturers). Domains: basic GenAI understanding; teaching with GenAI; research with GenAI; professional engagement and GenAI. Only abstract and rights statement read; number of scale items not read yet. GenAI only, not AI in general.','yes'),
 r('UZHETH25','AI Competence Framework for Teaching Staff','ETH Zurich and University of Zurich (swissuniversities programme Open Education & Digital Competencies, PgB 2025-2028, project AI Competence Hub)','2025','web edition; page says resources are still being expanded',
   'https://www.ai.uzh.ch/en/education/AI-for-UZH-Teaching-Staff/AI-Competence-Framework-for-University-Teachers.html','CC BY-SA 4.0 (© 2025 by ETH Zurich and University of Zurich; stated on page)','professional',
   'university teaching staff','institutional framework; draws on UNESCO teacher framework and ETH competence framework (per search result, not read on original)',
   'partial','areas A, B, C; 8 sub-competences seen (A1-A2, B1-B4, C1-C2)','Claude proposal: core for occupation 5. Web page read; count is from the page text and may be incomplete (area C heading and later areas not captured). PDF edition not opened (opening it is a download: needs owner permission). A search result says the PDF has role categories including "Program and Course Designers", which would matter for occupation 1; not verified on the original.','yes'),
 r('TGAIC25','Assessing teachers\' generative artificial intelligence competencies: instrument development and validation (T-GAIC)',
   'Lehong Shi; Education and Information Technologies (Springer)','2025','published 07 July 2025; doi 10.1007/s10639-025-13684-5',
   'https://link.springer.com/article/10.1007/s10639-025-13684-5','CC BY 4.0 (rights statement on article page)','research',
   'pre-service and in-service teachers','review of AI competency frameworks; expert review; think-aloud with pre-service teachers; EFA and CFA with 478 pre-service and in-service teachers',
   'partial','5 dimensions / 36 items','Claude proposal: core for occupation 6 (graduates) and occupation 2. Dimensions: technological proficiency; pedagogical compatibility; preparing students; professional development and communication; risk and ethical awareness. Sample mixes pre-service and in-service; split not read. Only abstract and rights statement read.','yes'),
 r('INSAARD26','Artificial Intelligence Competencies of Pre-Service Teachers','Sayamon Insaard, Chularat Busabong; Journal of Information and Learning 37(3), Sep-Dec 2026','2026','Vol. 37 No. 3 (2026)',
   'https://so04.tci-thaijo.org/index.php/jil/article/view/291859','CC BY-NC 4.0 (stated on article page)','research',
   'pre-service teachers in Thailand','assessment form; 236 pre-service teachers (volunteer sampling); t-test, ANOVA, CFA',
   'partial','5 dimensions','Claude proposal: core for occupation 6. Thai study. Dimensions: AI ethics; AI-based learning management; use of AI for professional development; basic knowledge and application of AI; human-centered mindset. Keyword "UNESCO AI competency framework": the 5 dimensions parallel UNESCO-T, so it is not independent of UNESCO-T when counting supporting sources. Indicator list not read (PDF not opened).','yes'),
 r('SUKPRASERT26','องค์ประกอบ ตัวบ่งชี้และแนวทางการบริหารจัดการ เพื่อพัฒนาสมรรถนะปัญญาประดิษฐ์ของครู','สิรินทิพย์ สุขประเสริฐ; วารสารศิลปศาสตร์ราชมงคลสุวรรณภูมิ 8(3), 127-139','2026','ปีที่ 8 ฉบับที่ 3 (2026) เผยแพร่ 5 พ.ย. 2026',
   'https://so03.tci-thaijo.org/index.php/art/article/view/301027','CC BY-NC-ND 4.0 (stated on article page)','research',
   'ครู (ไทย)','mixed methods; questionnaire and semi-structured interviews; first- and second-order CFA',
   'partial','6 องค์ประกอบ / 30 ตัวบ่งชี้','Claude proposal: reference. Built on the TAICS scale (TAICS24 is already core), so not independent; occupation 2 already has 5 sources. Value: Thai evidence and 6 management guidelines. NoDerivatives: verbatim_ok=no. Sample size not in abstract.','no'),
 r('GHAMRAWI25','Effective school leadership enactment of GAI: a 5C\'s framework for integration','Ghamrawi, Shal, Ghamrawi; Frontiers in Education 10','2025','published 30 June 2025; doi 10.3389/feduc.2025.1561414',
   'https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2025.1561414/full','not read yet (copyright line not found by script; Frontiers articles are normally CC BY)','research',
   'school principals','qualitative; semi-structured interviews with 12 principals from six Arab countries; thematic analysis',
   'partial','5 roles','Claude proposal: core for occupation 4 (administrators). Roles: Catalysts for innovation; Curators of GAI technologies; Champions of its benefits; Cultivators of a culture of experimentation; Connectors fostering collaboration. These are leadership roles, not K/S/A statements; sub-items under each role not read. Small sample.','pending'),
 r('BERKOVICH25','The rise of AI-assisted instructional leadership: empirical survey of generative AI integration in school leadership and management work','Izhak Berkovich; Frontiers in Education 10','2025','published 30 July 2025; doi 10.3389/feduc.2025.1643023',
   'https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2025.1643023/full','not read yet','research',
   'school leaders (Israel)','online survey of 302 school leaders; descriptive analyses',
   'partial','0 (no competency list)','Claude proposal: reference. Describes adoption stage and five domains of leadership work (managerial, instructional, social, political, moral) where GenAI is used; fails criterion 2 (no itemised competencies).','pending'),
 r('NAPHOTONG26','การรู้เท่าทันปัญญาประดิษฐ์ของผู้บริหารสถานศึกษาที่ส่งผลต่อการพัฒนาการจัดการเรียนรู้ของสถานศึกษา สังกัด สพป.นครพนม เขต 1','พลอยไพลิน นาโพธิ์ตอง, จารุวรรณ เขียวน้ำชุม, สุมาลี ศรีพุทธรินทร์; วารสารสังคมศาสตร์ปัญญาพัฒน์ 8(1)','2026','ปีที่ 8 ฉบับที่ 1 ม.ค.-มี.ค. 2569',
   'https://so06.tci-thaijo.org/index.php/JSSP/article/view/291176','CC BY-NC-ND 4.0 (stated on article page)','research',
   'ผู้บริหารสถานศึกษา (ไทย)','questionnaire; 90 administrators and 170 teachers; correlation and stepwise regression',
   'partial','at least 4 dimensions (X1, X2, X4 named in abstract)','Claude proposal: core for occupation 4 if the full text lists all dimensions with items. Named in abstract: application of AI (X1), ethics in using AI (X2), evaluating outcomes of AI use (X4). Full list not read (PDF not opened). NoDerivatives: verbatim_ok=no. Single education area.','no'),
 r('SAJTR25','Okul müdürleri ve akademik liderler için yapay zekâ yetkinlikleri: Türkiye için bir çerçeve önerisi','School Administration Journal (DergiPark); authors not read','2025 (per search result; not read on page)','article 1853237',
   'https://dergipark.org.tr/en/pub/saj/article/1853237','not read yet','research',
   'school principals and academic leaders (Türkiye)','editorial article synthesising international AI frameworks, national AI strategy and leadership literature',
   'partial','5 competencies; 4 functional areas','Claude proposal: reference. Competencies (Claude\'s translation of the Turkish abstract): data literacy; algorithm and machine-learning literacy; AI model literacy; tool awareness and purposeful use; ethical and responsible AI use. Editorial, not empirical research (criterion 1 is weak); in Turkish; year and authors not confirmed.','pending'),
 r('PASANAKE25','บทบาทศึกษานิเทศก์ในยุคปัญญาประดิษฐ์: การปรับตัว และการเสริมสร้างศักยภาพครู','อภิภัสร์ ปาสานะเก, สาลินี ลิขิตพัฒนะกุล, ชัยวัฒน์ ป้อมพิทักษ์; วารสารมณีเชษฐาราม วัดจอมมณี 8(1)','2025','ปีที่ 8 ฉบับที่ 1 ม.ค.-ก.พ. 2568; บทความวิชาการ',
   'https://so07.tci-thaijo.org/index.php/JMCR/article/view/6451','not read yet','research',
   'ศึกษานิเทศก์ (ไทย)','literature review and case studies',
   'partial','0 (no competency list in abstract)','Claude proposal: reference for occupation 3 (supervisors). Describes how AI supports supervision and recommends that supervisors build AI knowledge; no itemised competencies in the abstract (criterion 2). Full text not read.','pending'),
 r('SUPPORT26','การบูรณาการปัญญาประดิษฐ์ (AI) เพื่อเพิ่มประสิทธิภาพและปรับบทบาทของบุคลากรสายสนับสนุนมหาวิทยาลัยในยุคดิจิทัล','อัจจิมา ทรัพย์สุนทร, อารี บัวแพร, ธนพร ปัญญานิพนธ์, ชุติมา ปฐมกำเนิด; วารสารเทคโนโลยีสื่อสารมวลชน มทร.พระนคร 11(1)','2026','ปีที่ 11 ฉบับที่ 1 ม.ค.-มิ.ย. 2026; บทความวิชาการ',
   'https://so05.tci-thaijo.org/index.php/jmctrmutp/article/view/286598','not read yet','research',
   'บุคลากรสายสนับสนุนมหาวิทยาลัย (รวมงานบริการการศึกษา)','conceptual analysis by literature synthesis',
   'partial','0 (3 changes, no competency list in abstract)','Claude proposal: reference for occupation 1 (education academics / support staff). Fails criterion 2 as far as the abstract shows. Full text not read.','pending'),
 r('JISD26','ความต้องการพัฒนาสมรรถนะการใช้ปัญญาประดิษฐ์ เพื่อการจัดการเรียนรู้ของนักศึกษาวิชาชีพครู','วดาภรณ์ พูลผลอำนวย, จำรัส มุ่งเฝ้ากลาง; วารสารสหศาสตร์การพัฒนาสังคม 4(1)','2026','ปีที่ 4 ฉบับที่ 1 ม.ค.-ก.พ. 2569 เผยแพร่ 31 ธ.ค. 2025',
   'https://so12.tci-thaijo.org/index.php/JISDIADP/article/view/5817','CC BY-NC-ND 4.0 (stated on article page)','research',
   'นักศึกษาวิชาชีพครู (ไทย)','qualitative; open-ended questionnaire; 30 purposively selected students; thematic analysis',
   'partial','5 need themes; 4 guidelines','Claude proposal: reference for occupation 6. Themes are development needs, not competency statements. NoDerivatives: verbatim_ok=no.','no'),
 r('TPQIAI','มาตรฐานอาชีพและคุณวุฒิวิชาชีพ สมรรถนะสนับสนุนการทำงานด้านการใช้ปัญญาประดิษฐ์ (AI Literacy)','สถาบันคุณวุฒิวิชาชีพ (องค์การมหาชน) ร่วมกับ บริษัท เออาร์ไอที จำกัด','2025','ครั้งที่ 1 ประกาศใช้ 25/06/2568',
   'https://tpqi-net.tpqi.go.th/qualifications/7057','ไม่มีข้อความสัญญาอนุญาตในเล่ม; เว็บ: © 2014 TPQI All Rights Reserved','national-thai',
   'ผู้ใช้งานทั่วไป ผู้ใช้งานเพื่อประกอบธุรกิจ และผู้ใช้งานทักษะสูง (ไม่ได้เขียนสำหรับนักการศึกษา)','occupational standard with functional map',
   'partial','9 units / 25 elements','Proposed by the owner 2026-12-15. Row copied from the owner\'s earlier study (skill-mapping, research/future-skills/sources.csv, verified there 2026-12-09); the original was NOT re-opened in this project, hence partial. Claude proposal: core for the common core (AI-specific, Thai agency, same body as the import target). 3 qualifications of 3 units: general users 7057, business users 7058, power users 7059. PDFs: https://tpqi-net.tpqi.go.th/qualifications/standard/book?id=135&cer_level_id=7057',
   'no'),
 r('FS2030','Future Skills 2030: An Updated Framework for Future Skills','Stifterverband für die Deutsche Wissenschaft','2026','English edition February 2026, Version 1.0, DOI 10.5281/zenodo.18723265 (German original December 2025)',
   'https://www.stifterverband.org/medien/future-skills-2030-ENG','CC BY-SA 4.0','professional',
   'all learners across education sectors','academic task force; 50+ experts; survey of 1,004 respondents',
   'partial','30 skills in 5 categories','Proposed by the owner 2026-12-15. Row copied from the owner\'s earlier study (verified there 2026-12-09); not re-opened in this project. Claude proposal: reference. General future skills, not AI-specific and not written for educators; the scope ruling "หลักเฉพาะแหล่งด้าน AI" makes it reference unless the owner rules otherwise. Digital (5) and Technological (6) categories are the nearest parts.',
   'yes', 'https://www.stifterverband.org/sites/default/files/2026-02/future_skills_2030_english.pdf'),
 r('THFINC','กรอบสมรรถนะทางการเงินเพื่อการศึกษาและการเรียนรู้ (Financial Competency Framework for Education and Learning)','ธนาคารแห่งประเทศไทย ร่วมกับ สศค. ก.ล.ต. คปภ. ตลท. กรมสรรพากร และสถาบันคุ้มครองเงินฝาก','2026','จัดพิมพ์ครั้งที่ 1 พ.ศ. 2569, ISBN 978-616-7220-40-6',
   'https://www.bot.or.th/th/satang-story/BOT-satang-school.html','ลิขสิทธิ์ของ ธปท. ใช้ส่งเสริมความรู้ทางการเงินได้โดยอ้างที่มา ห้ามใช้เชิงพาณิชย์ การใช้อื่นต้องได้รับอนุญาตเป็นลายลักษณ์อักษร','national-thai',
   'ผู้เรียน 6 ช่วงวัย (3-22 ปี) และผู้มีรายได้','จัดทำร่วมกับหน่วยงานรัฐด้านการเงิน ผู้ทรงคุณวุฒิสอบทาน',
   'partial','6 competencies x 7 life stages','Proposed by the owner 2026-12-15. Row copied from the owner\'s earlier study (verified there 2026-12-09); not re-opened in this project. Claude proposal: not used in this framework. Subject is financial competency of learners, outside the scope ruling "AI และดิจิทัล"; it is not about educators\' competencies. Owner to decide.',
   'no', 'https://www.bot.or.th/content/dam/bot/satang-stories/satang-school/Financial-Competency.pdf'),
]
ids = {x['id'] for x in rows}
for n in new:
    assert n['id'] not in ids, n['id']
    assert set(n) == set(cols), set(n) ^ set(cols)
rows += new
with open(path, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
print('rows', before, '->', len(rows))
for k in ('status','family','role','verbatim_ok'):
    print(k, dict(collections.Counter(x[k] for x in rows)))
print('new by status', dict(collections.Counter(x['status'] for x in new)), 'new by family', dict(collections.Counter(x['family'] for x in new)))
