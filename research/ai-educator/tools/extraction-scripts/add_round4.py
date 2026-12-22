import csv, sys, collections
p=sys.argv[1]
rows=list(csv.DictReader(open(p,encoding='utf-8'))); cols=list(rows[0].keys())
D='2026-12-15'; T='tbd (owner)'
def R(id,title,publisher,year,version,landing_url,licence,family,audience,method,status,expected_items,note,verbatim_ok,file_url='',accessed=D):
    return dict(id=id,title=title,publisher=publisher,year=year,version=version,landing_url=landing_url,file_url=file_url,licence=licence,family=family,role=T,audience=audience,method=method,accessed=accessed,status=status,expected_items=expected_items,note=note,verbatim_ok=verbatim_ok)
new=[
 R('DEMATTHEWS26','Leadership for artificial intelligence use in schools: A six-domain framework for ethical, equitable, and effective integration','David DeMatthews, Pedro Reyes, Torri D Hart, Lebon James III; Educational Management Administration & Leadership (SAGE)','2026','doi 10.1177/17411432261418940',
   'https://journals.sagepub.com/doi/10.1177/17411432261418940','CC BY 4.0 (stated under Rights and permissions)','research','K-12 school leaders (principals)','conceptual synthesis and practitioner validation; aligned with the Professional Standards for Educational Leaders (PSEL)','partial',
   '6 AI leadership domains with sub-practices (Table 1); sub-practice count not taken yet',
   'Claude proposal: candidate core for occupation 4 (administrators). Domains read from the article headings: ethical AI use; strategic planning and visioning; curriculum and instructional innovation; professional development and capacity building; data-informed decision-making; operational efficiency and administrative transformation. Full text is on the page; Table 1 not read item by item. Conceptual, US context.','yes (proposed)'),
 R('AIDPLA26','Development and Validation of the AI-Driven Pedagogical Leadership Agility Scale (AIDPLA): Exploring Ethical and Spiritual Dimensions of Educational Leadership in Jordan','authors not recorded; Journal of Religion and Health (Springer)','2025','doi 10.1007/s10943-025-02478-1; online 2025, issue volume 65 (2026) per search summary',
   'https://link.springer.com/article/10.1007/s10943-025-02478-1','Springer Nature holds exclusive rights (stated under Rights and permissions)','research','secondary school principals (Jordan)','literature review and expert interviews for the item pool; survey of 740 principals; EFA, EGA, CFA','partial',
   '33 items in 5 factors (abstract); item wording not seen',
   'Claude proposal: candidate core for occupation 4, with a caveat: one of the five factors is Spiritual Visionary Leadership and the journal is not an education journal. Factors: Algorithmic Vision; Spiritual Visionary Leadership; Ethics and Algorithmic Transparency; AI-Enabled Innovative Leadership; AI-Responsive Crisis Management. Not open access: names and locators only.','no (proposed: publisher holds exclusive rights)'),
 R('NALANS26','Development and Validation of a Digital Leadership Scale for School Principals in the AI-Driven Era','authors not recorded; Journal of Narrative and Language Studies 14(29), special issue','2026','Vol. 14 No. 29, special issue (2026)',
   'https://nalans.com/index.php/nalans/article/view/1241','CC BY-NC-ND 4.0 (stated on article page)','research','school principals (Türkiye, per search summary)','scale development; EFA with 302 principals and CFA with 227 (search summary; not verified)','partial',
   '3 factors; 28 items in one record of the search summary; not verified (abstract not captured from the page)',
   'Claude proposal: reference for occupation 4: digital leadership in general, not AI-specific (owner rule). Article page opened for title, issue and licence only.','no (proposed: NoDerivatives)'),
 R('IJEM26','Artificial intelligence in school leadership: a multi-level framework for leadership capacity building','authors not recorded; International Journal of Educational Management 40(8), 124 (Emerald)','2026','doi 10.1108/IJEM-04-2026-0573',
   'https://www.emerald.com/ijem/article/40/8/124/1386595/Artificial-intelligence-in-school-leadership-a','not read yet','research','school leaders','not read yet','pending',
   '7 dimensions across 3 levels (individual, organisational, systemic): search summary only',
   'Claude proposal: candidate core for occupation 4 if it passes the check. emerald.com refused the page (HTTP 403 bot check); not worked around. Owner would need to open it and place the file.','pending',accessed=''),
 R('APER26','The Development and Validation of an Educational Leadership Model for Effective AI Integration into Higher Education','authors not recorded; The Asia-Pacific Education Researcher (Springer)','2026','doi 10.1007/s40299-026-01158-2',
   'https://link.springer.com/article/10.1007/s40299-026-01158-2','not confirmed on the page','research','university leaders, rated by teachers','survey; EFA with 257 responses, CFA with 316','partial',
   '5 dimensions (abstract): four transformational-leadership dimensions plus AI empowerment; item count not seen',
   'Claude proposal: reference for occupation 4 (higher education). Only one of the five dimensions concerns AI; the rest is the standard transformational leadership model.','pending'),
 R('JER25-GLOBAL','A global perspective on artificial intelligence in educational leadership','authors not recorded; The Journal of Educational Research 118(6) (Taylor & Francis)','2025','doi 10.1080/00220671.2025.2510397',
   'https://www.tandfonline.com/doi/full/10.1080/00220671.2025.2510397','subscription article (page shows "Get Access")','research','public school administrators (20 countries)','exploratory case study; interviews with 32 administrators','partial',
   '0 competencies; 6 dimensions of AI use in managerial tasks and 6 roles of AI in decision-making (abstract)',
   'Claude proposal: reference for occupation 4. Describes what administrators use AI for, not what they must be able to do (criterion 2). A search summary described this article as being about supervisors; the abstract shows it is about school administrators.','no (proposed: subscription)'),
 R('PHOTHONG25','ภาวะผู้นำดิจิทัลของผู้บริหารสถานศึกษาไทย: กุญแจสู่การพลิกโฉมโรงเรียนในยุค AI','ชัยณรงค์ พ่อทอง; วารสารสมาคมพัฒนาวิชาชีพการบริหารการศึกษาแห่งประเทศไทย (สพบท.) 7(3), 565-581','2025','ปีที่ 7 ฉบับที่ 3 (2025); เผยแพร่ 28 ก.ย. 2025; บทความวิชาการ',
   'https://so04.tci-thaijo.org/index.php/JAPDEAT/article/view/280414','not found on page','research','ผู้บริหารสถานศึกษา (ไทย)','literature review and policy analysis','partial',
   '0 itemised competencies in abstract; names components of digital leadership (vision, technology management, staff digital competence, AI innovation in learning)',
   'Claude proposal: reference for occupation 4. Digital leadership in general with AI as one part; an academic article by one author.','pending'),
 R('CHUMTHIP26','ความต้องการจำเป็นและแนวทางการพัฒนาภาวะผู้นำการปรับเปลี่ยนของผู้บริหารสถานศึกษาในยุคปัญญาประดิษฐ์ สังกัดสำนักงานเขตพื้นที่การศึกษาประถมศึกษาแพร่ เขต 2','สุกัญญา ชุ่มทิพย์, ทิพรัตน์ สิทธิวงศ์; วารสารสมาคมพัฒนาวิชาชีพการบริหารการศึกษาแห่งประเทศไทย (สพบท.) 8(3), 239-253','2026','ปีที่ 8 ฉบับที่ 3 ก.ค.-ก.ย. 2569; เผยแพร่ 22 ก.ย. 2026',
   'https://so04.tci-thaijo.org/index.php/JAPDEAT/article/view/287506','not read yet','research','ผู้บริหารสถานศึกษา (สพป.แพร่ เขต 2)','questionnaire, 86 administrators, PNI modified; interviews with 3 experts','partial',
   'dimension count not stated in abstract; two dimensions named (innovative leadership; technology leadership and AI literacy)',
   'Claude proposal: reference for occupation 4. Needs assessment in one district; the questionnaire dimensions may be usable if printed. Full text not opened.','pending'),
 R('PINGMUANG26','Development and Validation of an AI Literacy Scale for Pre-Service Teachers in Thailand','Pawarit Pingmuang, Prakob Koraneekij, Jintavee Khlaisang; Electronic Journal of e-Learning','2026','article page shows copyright 2025; ERIC record EJ1497322 lists 2026 and the search summary reports a publisher note that 2026 is correct (not verified)',
   'https://academic-publishing.org/index.php/ejel/article/view/3990','CC BY 4.0 (stated on article page)','research','undergraduate pre-service teachers in Thai universities','scale synthesised from studies and expert input; survey of 1,673 students; EFA and CFA',  'partial',
   '4 constructs (recognition, fundamental comprehension, pedagogy, ethical use of AI); 39 items after EFA (from 42), stated in abstract; item wording not seen',
   'Claude proposal: candidate core for occupation 6 (education graduates): the only source found that is both Thai and written for pre-service teachers, with the largest sample in the register. PDF not opened.','yes (proposed)',file_url='https://academic-publishing.org/index.php/ejel/article/download/3990/2445/14095'),
 R('MAILSPT26','AI literacy for self-regulated learning among pre-service teachers: development and validation of a scale of ethical use, monitoring, motivation, regulation, and evaluation','Kaya and Meylani; Frontiers in Psychology','2026','doi 10.3389/fpsyg.2026.1948694',
   'https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1948694/full','CC BY (stated on article page)','research','pre-service teachers (country not recorded)','60-item pool cut to 40 by expert review; EFA with 420, CFA with 684','partial',
   '30 items, 5 dimensions x 6 items (abstract); item wording not seen',
   'Claude proposal: candidate core for occupation 6. Measures how student teachers use AI in their own learning (ethical use, monitoring, motivation, regulation, evaluation), not how they teach with it.','yes (proposed)'),
 R('GAILPT26','Psychometric Properties of Generative AI Literacy Scale for Preservice Teachers: Evidence from a Scoping Review and Factor Analytic Validation','authors not recorded; International Journal of Technology in Education 9, 914-939','2026','IJTE 9 (2026) 914-939',
   'https://ijte.net/index.php/ijte/article/view/6082','CC BY-NC-SA 4.0 (stated on article page)','research','preservice teachers (Bukidnon State University, Philippines)','scoping review, item generation, expert CVI, pilot, EFA and CFA; 402 preservice teachers','partial',
   '42 initial items in 6 conceptual domains; final model has 2 factors (abstract); final item count not seen',
   'Claude proposal: candidate core for occupation 6. Generative AI only; one university. Share-alike licence.','yes (proposed; share-alike)'),
 R('POOLPHON26','ความต้องการพัฒนาสมรรถนะการใช้ปัญญาประดิษฐ์ เพื่อการจัดการเรียนรู้ของนักศึกษาวิชาชีพครู','วดาภรณ์ พูลผลอำนวย, จำรัส มุ่งเฝ้ากลาง; วารสารสหศาสตร์การพัฒนาสังคม 4(1)','2026','ปีที่ 4 ฉบับที่ 1 ม.ค.-ก.พ. 2569; เผยแพร่ 31 ธ.ค. 2025',
   'https://so12.tci-thaijo.org/index.php/JISDIADP/article/view/5817','CC BY-NC-ND 4.0 (stated on article page)','research','นักศึกษาวิชาชีพครู (ไทย)','open-ended questionnaire, 30 students, thematic analysis','partial',
   '0 itemised competencies; 5 need themes and 4 development guidelines (abstract)',
   'Claude proposal: reference for occupation 6. Small qualitative needs study; themes, not competency items.','no (proposed: NoDerivatives)'),
 R('SCHAMBER26',"Supporting Feedback, Not Replacing It: University Supervisors' Perceptions of Generative AI in Preservice Teacher Field Experiences",'Betsy Schamber, Vassa Grichko, Sheila Mulder, Erin Lehmann; Education Sciences 16(7), 1100 (MDPI)','2026','doi 10.3390/educsci16071100',
   'https://www.mdpi.com/2227-7102/16/7/1100','CC BY (stated on article page)','research','university supervisors of preservice teachers (US)','collaborative action research; protocol documents, interviews, focus group','partial',
   '0 (no competency list in abstract)',
   'Claude proposal: reference for occupation 3 (supervisors). The nearest study found of supervisors using GenAI in observation and feedback, but these are university practicum supervisors and the article lists no competencies.','yes (proposed)'),
 R('TEDU-AIL26','AI literacy for teacher educators: a holistic curriculum for capacity-building in higher education','single author, surname ending "-ari-Sadeghi" (not fully captured); Frontiers in Education','2026','doi 10.3389/feduc.2026.1745768; review article',
   'https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2026.1745768/full','CC BY (stated on article page)','research','teacher educators in higher education','conceptual paper drawing on theory, research and the author\'s faculty-development experience','partial',
   'has a section "Specifying AI literacy competencies" (4.2); competency count not taken yet',
   'Claude proposal: candidate core for occupation 5 (university lecturers in education) and possibly occupation 3, if section 4.2 lists competencies. A curriculum framework by one author, not an empirical study.','yes (proposed)'),
]
have={r['id'] for r in rows}
for n in new:
    assert n['id'] not in have and set(n)==set(cols), n['id']
    rows.append(n)
with open(p,'w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader(); w.writerows(rows)
print('rows',len(rows),'| added',len(new))
print('status',dict(collections.Counter(r['status'] for r in rows)))
print('tbd',sum(r['role']==T for r in rows))
