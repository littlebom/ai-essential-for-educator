#!/usr/bin/env python3
"""Write extract/<ID>.items.csv, .evidence.csv, .counts.csv for the four verbatim_ok=no sources
(ISTE24, EDUCAUSE24, TPQIAI, DP24). Rule L4: names/codes and locators only; glosses are the
extractor's own wording. Run from the project root:  python3 -I <this file>
"""
import csv, os, sys

EX = 'research/ai-educator/extract'
ITEM_COLS = ['item_id', 'framework_id', 'parent_path', 'name_orig', 'desc_orig', 'lang', 'locator',
             'ksa_source', 'name_en', 'gloss_en', 'gloss_by', 'occupation', 'note']
EV_COLS = ['evidence_id', 'framework_id', 'item_id', 'ksa', 'text_orig', 'lang', 'locator']
CNT_COLS = ['framework_id', 'level', 'stated', 'stated_where', 'extracted', 'explanation']
BY = 'claude-fable-5-2 (in session)'


def write(fid, items, counts):
    rows = []
    for n, it in enumerate(items, 1):
        r = dict.fromkeys(ITEM_COLS, '')
        r.update(it)
        r.update(item_id=f'{fid}-{n:03d}', framework_id=fid, desc_orig='', gloss_by=BY)
        rows.append(r)
    with open(f'{EX}/{fid}.items.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=ITEM_COLS); w.writeheader(); w.writerows(rows)
    with open(f'{EX}/{fid}.evidence.csv', 'w', encoding='utf-8', newline='') as f:
        csv.DictWriter(f, fieldnames=EV_COLS).writeheader()
    crow = [dict(framework_id=fid, level='items', stated=counts.pop('_items_stated', ''),
                 stated_where=counts.pop('_items_where', ''), extracted=str(len(rows)),
                 explanation=counts.pop('_items_expl', '')),
            dict(framework_id=fid, level='evidence', stated='', stated_where='', extracted='0',
                 explanation='verbatim_ok=no: rule L4, no evidence rows are stored')]
    for level, stated, where, extracted, expl in counts['rows']:
        crow.append(dict(framework_id=fid, level=level, stated=str(stated), stated_where=where,
                         extracted=str(extracted), explanation=expl))
    with open(f'{EX}/{fid}.counts.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=CNT_COLS); w.writeheader(); w.writerows(crow)
    print(fid, 'items', len(rows), 'count rows', len(crow))
    return rows


# ----------------------------------------------------------------------------- ISTE24
ISTE_FILE = '1. ISTE_STANDARDS_2024_v02.pdf'
NO_NAME = ('Indicator has no name in the source: name_orig is the printed indicator code; '
           'name_en and gloss_en are the extractor\'s wording.')
ISTE = [
    # (section, occupation, std code, std name, page, group, [(code, name_en, gloss, extra note)])
    ('Educators', '2', '2.1', 'Learner', 5, 'Empowered Professional', [
        ('2.1.a.', 'Goal-setting for technology-enabled teaching',
         'Plans own professional growth around trying technology-enabled teaching methods and judges how well they worked.', ''),
        ('2.1.b.', 'Participation in professional learning networks',
         'Builds and takes part in nearby and worldwide peer networks to follow professional interests.', ''),
        ('2.1.c.', 'Keeping up with learning research',
         'Keeps up to date with research evidence, including learning science, on what raises student achievement.', ''),
    ]),
    ('Educators', '2', '2.2', 'Leader', 5, 'Empowered Professional', [
        ('2.2.a.', 'Shared vision for technology-empowered learning',
         'Works with education stakeholders to form and push forward a common vision of learning strengthened by technology.', ''),
        ('2.2.b.', 'Advocacy for equitable technology access',
         'Speaks up for fair access to devices, good digital materials and learning chances for every student.', ''),
        ('2.2.c.', 'Modelling adoption of new digital tools',
         'Shows colleagues how to find, try out, judge, organise and take up new digital learning resources.', ''),
    ]),
    ('Educators', '2', '2.3', 'Citizen', 5, 'Empowered Professional', [
        ('2.3.a.', 'Positive online contribution and inclusive communities',
         'Designs learning activities in which students contribute responsibly online and help build welcoming digital communities.', ''),
        ('2.3.b.', 'Fostering digital literacy and critical evaluation',
         'Develops students\' digital literacy by prompting them to question, reflect on and critically appraise online resources.', ''),
        ('2.3.c.', 'Mentoring safe, legal, ethical digital practice',
         'Coaches students toward responsible habits with digital tools and content, covering safety, legality and ethics.', ''),
        ('2.3.d.', 'Personal data, digital identity, student-data protection',
         'Handles personal information and online identity carefully as an example to others, and protects data about students.', ''),
    ]),
    ('Educators', '2', '2.4', 'Collaborator', 6, 'Learning Catalyst', [
        ('2.4.a.', 'Collaborative planning with colleagues',
         'Sets aside planning time to co-design technology-supported, real-world learning with fellow teachers.', ''),
        ('2.4.b.', 'Co-learning with students about digital resources',
         'Learns alongside students when exploring new digital resources and when working out technical problems.', ''),
        ('2.4.c.', 'Virtual links to experts and peers',
         'Uses collaboration tools to connect students online with experts, teams and other learners near and far for real-world learning.', ''),
        ('2.4.d.', 'Engaging families and community through technology',
         'Uses technology to bring together families, school leaders and mentors in support of students\' learning goals.',
         'Source inconsistency: the printed indicator begins with the subject "Educators", unlike its sibling indicators, which begin with a verb (p.6).'),
    ]),
    ('Educators', '2', '2.5', 'Designer', 6, 'Learning Catalyst', [
        ('2.5.a.', 'Personalised learning experiences with technology',
         'Uses technology to build and tailor learning experiences that promote self-directed study and fit individual learner needs.', ''),
        ('2.5.b.', 'Authentic technology-integrated learning activities',
         'Designs real-world learning tasks with embedded technology that improve outcomes and let students apply what they know.',
         'Source inconsistency: the printed indicator begins with the subject "Educators", unlike its sibling indicators, which begin with a verb (p.6).'),
        ('2.5.c.', 'Evidence-based design of digital learning environments',
         'Applies research-backed instructional design principles to build inventive, fair digital environments for learning.', ''),
    ]),
    ('Educators', '2', '2.6', 'Facilitator', 6, 'Learning Catalyst', [
        ('2.6.a.', 'Student ownership of learning',
         'Builds a classroom culture in which students take charge of their own goals and results, alone and in groups.',
         'Source inconsistency: the statement of parent standard 2.6 refers to the 2016 edition of the student standards although this file is the 2024 edition (p.6).'),
        ('2.6.b.', 'Managing technology use across learning settings',
         'Oversees how students use technology and learning strategies across online platforms, virtual spaces, makerspaces and fieldwork.', ''),
        ('2.6.c.', 'Design-process and computational-thinking challenges',
         'Sets tasks that require students to solve problems inventively through a design process or computational thinking.', ''),
        ('2.6.d.', 'Modelling and nurturing creativity',
         'Shows and cultivates creativity in students as a means of communicating what they think and know.', ''),
    ]),
    ('Educators', '2', '2.7', 'Analyst', 6, 'Learning Catalyst', [
        ('2.7.a.', 'Alternative ways to demonstrate competency',
         'Offers students varied, technology-supported options for showing what they can do and reflecting on their learning.', ''),
        ('2.7.b.', 'Technology-based formative and summative assessment',
         'Uses technology to create and run varied assessments that fit learner needs, give prompt feedback and guide teaching.', ''),
        ('2.7.c.', 'Using assessment data to guide learning',
         'Uses assessment results to steer progress, tailor learning and report to stakeholders in support of students\' goals.', ''),
    ]),
    ('Education Leaders', '4', '3.1', 'Digital Citizenship Advocate', 7, '', [
        ('3.1.a.', 'Students taught by technology-skilled educators',
         'Makes sure every student is taught by teachers able to use technology for genuine, engaging learning.', ''),
        ('3.1.b.', 'Access to technology and inclusive content',
         'Provides for every student the devices, internet access, inclusive digital materials and learning settings they need.', ''),
        ('3.1.c.', 'Modelling inclusive, healthy technology use',
         'Sets a personal example of healthy, inclusive technology use directed at solving problems and strengthening community ties.', ''),
        ('3.1.d.', 'Modelling safe, ethical, legal technology use',
         'Sets a personal example of using technology within safety, ethical and legal bounds and of reading digital content critically.', ''),
        ('3.1.e.', 'Active technology use and digital citizenship',
         'Sees to it that technology is used actively in every student\'s learning and that students grow as digital citizens.',
         'Source defect: the text printed for indicator 3.1.e repeats the statement of its parent standard 3.1, including the subject "Leaders" and without a final full stop (p.7). Kept under rule L5 for the owner to decide whether it is a separate ability.'),
    ]),
    ('Education Leaders', '4', '3.2', 'Visionary Planner', 7, '', [
        ('3.2.a.', 'Community-informed vision for learning technology',
         'Draws on diverse community viewpoints to create and maintain a vision of technology advancing student success.', ''),
        ('3.2.b.', 'Collaborative strategic plan for technology',
         'Turns the shared vision into a jointly written strategic plan stating how technology will improve learning.', ''),
        ('3.2.c.', 'Evaluating and adjusting the strategic plan',
         'Monitors the strategic plan, corrects course, measures impact and expands technology approaches that work.', ''),
        ('3.2.d.', 'Stakeholder communication and continuous improvement',
         'Keeps stakeholders informed and consulted about the plan, recognises achievements and sustains a cycle of improvement.', ''),
        ('3.2.e.', 'Sharing lessons with other leaders',
         'Passes on lessons, good practice, difficulties and results of technology-supported learning to peer leaders.', ''),
    ]),
    ('Education Leaders', '4', '3.3', 'Empowering Leader', 7, '', [
        ('3.3.a.', 'Educator agency and teacher leadership',
         'Enables teachers to act with professional autonomy, grow as leaders and follow individualised professional learning.', ''),
        ('3.3.b.', 'Building educator capacity for the standards',
         'Strengthens teachers\' confidence and skill in applying the student and educator standards in practice.', ''),
        ('3.3.c.', 'Culture of innovation and collaboration',
         'Fosters an innovative, collaborative culture that gives staff time to try out and refine teaching with digital tools.', ''),
        ('3.3.d.', 'Supporting technology use for diverse needs',
         'Helps teachers use technology so that learning responds to each student\'s academic, cultural and social-emotional needs.', ''),
        ('3.3.e.', 'Real-time personalised learning assessments',
         'Creates assessments that give an individual, usable, up-to-the-moment picture of each student\'s progress.', ''),
    ]),
    ('Education Leaders', '4', '3.4', 'Systems Designer', 8, '', [
        ('3.4.a.', 'Equitable technology policies',
         'Steers working groups to write technology policies that are fair to all and serve learning.', ''),
        ('3.4.b.', 'Sufficient, scalable resources and infrastructure',
         'Makes sure resources and infrastructure for learning technology are adequate now and can grow with future demand.', ''),
        ('3.4.c.', 'Privacy and data-management compliance',
         'Enforces compliance with privacy and data-management rules among students and staff so that personal information stays secure.', ''),
        ('3.4.d.', 'Partnerships for strategic goals',
         'Forms partnerships that advance the strategic plan and learning priorities and open real-world experiences for students.', ''),
    ]),
    ('Education Leaders', '4', '3.5', 'Connected Learner', 8, '', [
        ('3.5.a.', 'Goals for staying current',
         'Plans own learning so as to stay informed about new educational technology, teaching innovations and findings on how people learn.', ''),
        ('3.5.b.', 'Participation in online professional networks',
         'Belongs to online professional communities and uses them regularly for peer learning and for mentoring others.', ''),
        ('3.5.c.', 'Technology-supported reflective practice',
         'Reflects on own work as a habit, with digital tools as an aid, in order to keep growing personally and professionally.', ''),
        ('3.5.d.', 'Leading change and continuous improvement',
         'Builds own capability to lead change, improve systems and promote a continuous-improvement mindset about technology for learning.', ''),
    ]),
    ('Coaches', '3', '4.1', 'Change Agent', 9, '', [
        ('4.1.a.', 'Shared vision through coaching',
         'Uses the coaching process to establish a common vision and culture of learning with technology and to speed up change.', ''),
        ('4.1.b.', 'Equitable use of digital tools',
         'Helps the school use digital tools and content fairly, so that each learner\'s needs are served.', ''),
        ('4.1.c.', 'Supportive coaching culture',
         'Creates an encouraging climate for coaching in which staff pursue both the common vision and their own targets.', ''),
        ('4.1.d.', 'Recognising effective technology-using educators',
         'Acknowledges teachers throughout the organisation whose technology use produces high-impact teaching and learning.', ''),
        ('4.1.e.', 'Connecting people who support learning technology',
         'Links leaders, teachers, support staff, subject experts and vendors so that technology\'s value for learning is fully realised.', ''),
    ]),
    ('Coaches', '3', '4.2', 'Connected Learner', 9, '', [
        ('4.2.a.', 'Deepening expertise in the standards',
         'Undertakes professional learning to master the standards and act as a role model for teachers and leaders.', ''),
        ('4.2.b.', 'Active participation in professional networks',
         'Engages in professional networks to improve coaching and stay informed about new technology, pedagogy and learning science.', ''),
        ('4.2.c.', 'Shared goals and reflective improvement',
         'Agrees joint goals with teachers and uses reflection on what went well to keep raising the quality of coaching and teaching.', ''),
    ]),
    ('Coaches', '3', '4.3', 'Collaborator', 9, '', [
        ('4.3.a.', 'Trusting coaching relationships',
         'Builds trust and mutual respect with teachers so that they feel free to try new teaching strategies.', ''),
        ('4.3.b.', 'Selecting relevant digital learning content',
         'Works with teachers to choose digital content that suits students\' culture, developmental stage, interests and ambitions.', ''),
        ('4.3.c.', 'Evaluating digital content and tools',
         'Works with teachers to judge how well digital content and tools perform, as input to purchasing and adoption decisions.', ''),
        ('4.3.d.', 'Personalised support through planning and modelling',
         'Tailors support to each teacher by co-planning and demonstrating effective technology use that improves student learning.', ''),
    ]),
    ('Coaches', '3', '4.4', 'Learning Designer', 10, '', [
        ('4.4.a.', 'Co-designing authentic, active learning',
         'Works with teachers to create real-world, active learning that builds student agency, deepens subject mastery and lets students show competence.', ''),
        ('4.4.b.', 'Supporting digital assessment design',
         'Assists teachers in building digital assessments that return prompt feedback and enable personalised learning.', ''),
        ('4.4.c.', 'Co-designing accessible digital learning environments',
         'Works with teachers to design accessible, active digital environments that allow for differences among learners.', ''),
        ('4.4.d.', 'Modelling instructional design principles',
         'Shows teachers, by example, how to apply instructional design principles when building digital learning environments.', ''),
    ]),
    ('Coaches', '3', '4.5', 'Professional Learning Facilitator', 10, '', [
        ('4.5.a.', 'Needs-based professional learning design',
         'Plans professional learning from needs assessments and adult-learning frameworks, with regard for participants\' learning needs and their cultural and emotional circumstances.', ''),
        ('4.5.b.', 'Building capacity to apply the standards',
         'Develops the ability of teachers, leaders and teaching teams to apply the standards, through active learning and useful feedback.', ''),
        ('4.5.c.', 'Evaluating professional learning impact',
         'Assesses the effect of professional learning and keeps refining it to serve the school\'s vision for technology-supported teaching.', ''),
    ]),
    ('Coaches', '3', '4.6', 'Data-Driven Decision-Maker', 10, '', [
        ('4.6.a.', 'Modelling secure student-data practice',
         'Demonstrates to teachers and leaders sound ways to gather, protect and analyse student data securely.', ''),
        ('4.6.b.', 'Supporting data interpretation',
         'Helps teachers make sense of numeric and descriptive evidence so that their decisions fit individual students.', ''),
        ('4.6.c.', 'Student use of learning data',
         'Works with teachers on getting students to read their own learning data for goal-setting and self-monitoring.', ''),
    ]),
    ('Coaches', '3', '4.7', 'Digital Citizen Advocate', 10, '', [
        ('4.7.a.', 'Technology for community challenges',
         'Helps teachers create routes for students to tackle community problems with technology and gain real-world experience.', ''),
        ('4.7.b.', 'Inclusive online spaces, balanced technology use',
         'Joins teachers, leaders and students in making online spaces welcoming to all and keeping technology use in healthy proportion.', ''),
        ('4.7.c.', 'Critical examination of online content',
         'Helps teachers and students question where online content comes from, how accurate it is and what assumptions and biases lie behind it.', ''),
        ('4.7.d.', 'Informed decisions about personal data',
         'Equips teachers, leaders and students to choose wisely how to protect personal data and to shape the digital profile they want.', ''),
    ]),
]
SECNO = {'Educators': 2, 'Education Leaders': 3, 'Coaches': 4}
iste_items = []
for sec, occ, scode, sname, page, group, inds in ISTE:
    for code, name_en, gloss, extra in inds:
        assert len(name_en.split()) <= 8, name_en
        note = NO_NAME
        if group:
            note += f' The source places standard {scode} under the group heading "{group}" (p.{page}).'
        if extra:
            note += ' ' + extra
        iste_items.append(dict(
            parent_path=f'{sec} > {scode} {sname}', name_orig=code, lang='en',
            locator=f'{ISTE_FILE}, p.{page}, Section {SECNO[sec]}: {sec}, standard {scode}. {sname}, indicator {code}',
            ksa_source='', name_en=name_en, gloss_en=gloss, occupation=occ, note=note))


def n_ind(sec):
    return sum(len(x[6]) for x in ISTE if x[0] == sec)


def n_std(sec):
    return sum(1 for x in ISTE if x[0] == sec)


NOT_STATED = 'The file prints no count for this level; counted by the extractor from the printed codes and checked against the page images.'
iste_counts = dict(_items_expl='Items are the indicators of Sections 2, 3 and 4 (24 + 23 + 26). ' + NOT_STATED, rows=[
    ('sections', 4, 'Contents, p.2 (four section lines listed; no numeral printed)', 3,
     'Section 1 Students not extracted: owner ruled it reference. Sections 2 Educators, 3 Education Leaders and 4 Coaches extracted (rule L6).'),
    ('Educators: group headings', '', '', 2,
     'Two unnumbered headings, "Empowered Professional" (standards 2.1-2.3, p.5) and "Learning Catalyst" (standards 2.4-2.7, p.6); recorded in note, not in parent_path. ' + NOT_STATED),
    ('Educators: standards', '', '', n_std('Educators'), 'Standards 2.1-2.7 kept as parent_path, not as item rows. ' + NOT_STATED + ' Matches the earlier regex count (7).'),
    ('Educators: indicators', '', '', n_ind('Educators'), 'Per standard 3, 3, 4, 4, 3, 4, 3 (pp.5-6). ' + NOT_STATED + ' Matches the earlier regex count (24).'),
    ('Education Leaders: standards', '', '', n_std('Education Leaders'), 'Standards 3.1-3.5 kept as parent_path, not as item rows. ' + NOT_STATED + ' Matches the earlier regex count (5).'),
    ('Education Leaders: indicators', '', '', n_ind('Education Leaders'),
     'Per standard 5, 5, 5, 4, 4 (pp.7-8). Includes 3.1.e, whose printed text repeats the statement of standard 3.1 (source defect, see item note). ' + NOT_STATED + ' Matches the earlier regex count (23).'),
    ('Coaches: standards', '', '', n_std('Coaches'), 'Standards 4.1-4.7 kept as parent_path, not as item rows. ' + NOT_STATED + ' Matches the earlier regex count (7).'),
    ('Coaches: indicators', '', '', n_ind('Coaches'), 'Per standard 5, 3, 4, 4, 3, 3, 4 (pp.9-10). ' + NOT_STATED + ' Matches the earlier regex count (26).'),
    ('Students: standards', '', '', 0, 'Not extracted: owner ruled it reference. 7 standards (1.1-1.7) counted by the extractor on pp.3-4; the file prints no count.'),
    ('Students: indicators', '', '', 0, 'Not extracted: owner ruled it reference. 28 indicators (4 per standard, 1.1.a-1.7.d) counted by the extractor on pp.3-4; the file prints no count.'),
    ('standard statements', '', '', 0, 'The one-sentence statement under each standard name (19 in Sections 2-4) is not stored: verbatim_ok=no, rule L4.'),
])

# ----------------------------------------------------------------------------- EDUCAUSE24
AREAS = ['Technical Understanding', 'Evaluative Skills', 'Practical Application', 'Ethical Considerations']
L5_EXP = 'Rule L5: the source words this competency as an experience or activity to be provided rather than as an ability; kept for the owner to decide.'
EDU = [
    # audience, occupation, file, [ (area, page, [(name, gloss, note)]) ]
    ('Student', 'core', 'Student ALTL _ EDUCAUSE.pdf', 11, [
        ('Technical Understanding', 2, [
            ('Fundamentals of AI', 'Understands the basic ideas behind AI, such as machine learning, language processing and neural networks, well enough to see how AI works and where it applies in academic fields.', ''),
            ('Application of AI Tools', 'Uses AI tools competently for study, including prompt writing and AI-based study aids, tutors and research assistants.',
             'This competency has no row in the Student outcome table for its area (p.6).'),
            ('Hands-On Experience', 'Builds practical familiarity with AI technologies in workshop-style sessions and applies it to coursework and research.', L5_EXP),
        ]),
        ('Evaluative Skills', 3, [
            ('Critical Evaluation of AI Tools', 'Judges how effective and reliable different AI tools are by fact-checking them, verifying source credibility and checking the quality of what they generate.', ''),
            ('Assessment of AI Impact', 'Evaluates how AI affects own learning and research results, recognising both gains and the limits or biases of AI applications.', ''),
            ('Ethical Evaluation', 'Considers the ethics of AI use in academic work, including privacy, data security and algorithmic bias.',
             'The Student outcome table for this area has a fourth row, "Fact-Checking and AI Hallucination" (p.7), which is not among the competencies.'),
        ]),
        ('Practical Application', 4, [
            ('Integration into Learning', 'Builds AI tools into everyday study to personalise learning, organise study time and reach AI-based learning resources.', ''),
            ('Research Enhancement', 'Uses AI tools to strengthen research work such as data analysis, literature review and generating insights.', ''),
            ('Project-Based Learning', 'Applies AI tools in projects that address real-world problems, building critical thinking and problem-solving.',
             'Rule L5: named after a learning method rather than an ability; kept for the owner to decide.'),
        ]),
        ('Ethical Considerations', 5, [
            ('Responsible Use of AI', 'Uses AI ethically in academic work with awareness of data privacy, possible bias and proper handling of AI-generated content.', ''),
            ('Development of Personal AI Policies', 'Writes a personal policy for own ethical use of AI in study.', ''),
            ('Vigilance in AI Application', 'Stays alert to ethical concerns while using AI and is transparent about it, including declaring and citing AI-assisted work.', ''),
        ]),
    ]),
    ('Faculty', '5', 'Faculty ALTL _ EDUCAUSE.pdf', 11, [
        ('Technical Understanding', 2, [
            ('Fundamentals of AI', 'Understands the basic ideas behind AI, such as machine learning, language processing and neural networks, and how they bear on academic disciplines.', ''),
            ('Application of AI Tools', 'Uses AI tools competently in own academic and administrative work, including prompt writing and AI-based teaching aids, tutors and research assistants.', ''),
            ('Hands-On Experience', 'Builds practical familiarity with AI technologies in workshop-style sessions and applies it to teaching and research projects.', L5_EXP),
        ]),
        ('Evaluative Skills', 3, [
            ('Critical Evaluation of AI Tools', 'Judges how effective and reliable different AI tools are by fact-checking them and verifying source credibility to appraise generated content.', ''),
            ('Assessment of AI Impact', 'Evaluates how AI affects own teaching and research results, recognising both gains and the limits or biases of AI applications.', ''),
            ('Ethical Evaluation', 'Considers the ethics of AI use in academic work, including privacy, data security and algorithmic bias.', ''),
        ]),
        ('Practical Application', 4, [
            ('Integration into Teaching', 'Builds AI tools into everyday teaching to personalise learning, manage course content and assess assignments designed with AI in mind.', ''),
            ('Research Enhancement', 'Uses AI tools in own research for data analysis, literature review and generating insights.', ''),
            ('Course Design and Development', 'Applies AI tools to create and improve course content and to develop new teaching strategies.',
             'The Faculty outcome printed for this competency (p.8) speaks of project-based learning rather than course design: possible inconsistency in the source.'),
        ]),
        ('Ethical Considerations', 5, [
            ('Responsible Use of AI', 'Uses AI ethically in academic work with awareness of data privacy, possible bias and proper handling of AI-generated content.', ''),
            ('Development of Course AI Policies', 'Writes ethical AI-use policies for own courses.', ''),
            ('Vigilance in AI Application', 'Stays alert to ethical concerns while using AI and is transparent about it, including declaring and citing AI-assisted work.', ''),
        ]),
    ]),
    ('Staff', '1', 'Staff ALTL _ EDUCAUSE.pdf', 9, [
        ('Technical Understanding', 2, [
            ('Fundamentals of Generative AI', 'Understands what generative AI is, roughly how it works, and how it may affect and be used in higher education institutions.', ''),
            ('AI Platforms and Tools', 'Knows the common generative AI platforms for text, image, audio and video and selects the right tool for an institutional need.', ''),
            ('Hands-On Experience', 'Gains practical experience with generative AI and produces basic content with AI tools and prompts.', L5_EXP),
        ]),
        ('Evaluative Skills', 3, [
            ('Critical Assessment of AI Tools', 'Creates rubrics and other assessment instruments fitted to particular tasks and uses them to judge how effective and reliable generative AI tools are for administrative and support work.', ''),
            ('Impact Analysis', 'Assesses the benefits and challenges that generative AI brings to institutional operations and student services.', ''),
            ('Ethical Evaluation', 'Weighs the ethical implications of generative AI in higher education, including privacy, data security and bias.', ''),
        ]),
        ('Practical Application', 3, [
            ('Integration into Administrative Processes', 'Builds generative AI tools into daily administrative work and finds ways they raise productivity and efficiency.', ''),
            ('Support for Academic AI Initiatives', 'Supports teaching staff and students in using generative AI responsibly and effectively for academic purposes.', ''),
            ('Policy and Guideline Development', 'Contributes to writing institutional policies and guidelines on generative AI use.', ''),
        ]),
        ('Ethical Considerations', 4, [
            ('Responsible Use of AI', 'Uses generative AI ethically at work, understanding why transparency and accountability matter in AI-assisted tasks.',
             'The Staff page has no outcome table for the Ethical Considerations area, so this competency has no printed outcome.'),
            ('Addressing AI Challenges', 'Deals with problems that generative AI raises, such as academic integrity, data privacy and fair access.',
             'The Staff page has no outcome table for the Ethical Considerations area, so this competency has no printed outcome.'),
            ('Promoting Positive AI Use', 'Explains and promotes responsible, beneficial uses of generative AI across the institution to foster ethical adoption.',
             'The Staff page has no outcome table for the Ethical Considerations area, so this competency has no printed outcome.'),
        ]),
    ]),
]
name_aud = {}
for aud, occ, fn, npages, areas in EDU:
    for area, page, comps in areas:
        for name, gloss, note in comps:
            name_aud.setdefault(name, []).append(aud)
edu_items = []
for aud, occ, fn, npages, areas in EDU:
    assert [a[0] for a in areas] == AREAS
    for area, page, comps in areas:
        assert len(comps) == 3
        for k, (name, gloss, note) in enumerate(comps, 1):
            others = [a for a in name_aud[name] if a != aud]
            n = 'Competency name as printed in the first column of the table.'
            if others:
                n += f' The same name is also printed for: {", ".join(others)} (separate item, audience-specific description).'
            if note:
                n += ' ' + note
            edu_items.append(dict(
                parent_path=f'{aud} > {area}', name_orig=name, lang='en',
                locator=f'{fn}, p.{page}/{npages}, section "{aud} Competencies", table "{area}", row {k}',
                ksa_source='', name_en=name, gloss_en=gloss, occupation=occ, note=n))

EDU_NS = 'The pages print no count; counted by the extractor from the table rows.'
edu_counts = dict(_items_expl='3 audiences x 4 areas x 3 competencies. ' + EDU_NS + ' Matches the register (36).', rows=[
    ('audiences', '', '', 3, 'Student, Faculty, Staff: one saved web page each. ' + EDU_NS),
    ('areas (framework)', '', '', 4,
     'Technical, Evaluative, Practical, Ethical: listed as four bullets and in Figure 1 of "Defining AI Literacy for Higher Education _ EDUCAUSE.pdf" (pp.1-2), no numeral printed. On the audience pages the area headings read Technical Understanding, Evaluative Skills, Practical Application, Ethical Considerations; these are kept as parent_path.'),
    ('Student: areas', '', '', 4, EDU_NS),
    ('Student: competencies', '', '', 12, '3 per area (pp.2-5). ' + EDU_NS),
    ('Student: outcomes', '', '', 0,
     'Not stored (verbatim_ok=no, rule L4). 12 outcome rows counted (pp.6-9): Technical Understanding 2, Evaluative Skills 4, Practical Application 3, Ethical Considerations 3. '
     'Outcome rows do not match the competencies one to one: "Application of AI Tools" has no outcome row and "Fact-Checking and AI Hallucination" is an outcome row with no competency.'),
    ('Faculty: areas', '', '', 4, EDU_NS),
    ('Faculty: competencies', '', '', 12, '3 per area (pp.2-5). ' + EDU_NS),
    ('Faculty: outcomes', '', '', 0, 'Not stored (verbatim_ok=no, rule L4). 12 outcome rows counted (pp.6-9), 3 per area, one per competency.'),
    ('Staff: areas', '', '', 4, EDU_NS),
    ('Staff: competencies', '', '', 12, '3 per area (pp.2-4). ' + EDU_NS),
    ('Staff: outcomes', '', '', 0,
     'Not stored (verbatim_ok=no, rule L4). 9 outcome rows counted (pp.5-7), 3 each for Technical Understanding, Evaluative Skills and Practical Application; the page has no outcome table for Ethical Considerations.'),
    ('competency descriptions', '', '', 0, 'The description column (36 cells) and the three audience-specific definitions are not stored: verbatim_ok=no, rule L4.'),
])

# ----------------------------------------------------------------------------- TPQIAI
TP_DIR = 'research/ai-educator/sources/raw/TPQIAI'
Q = 'สมรรถนะสนับสนุนการทำงานด้านการใช้ปัญญาประดิษฐ์ (AI Literacy) '
TP = [
    # file no, qualification name (th), english label, level box, [(unit code, unit name, unit page, [(code, th, page, name_en, gloss, n_pc)])]
    ('7057', Q + 'สำหรับผู้ใช้งานทั่วไป', 'AI Literacy for General Users', 1, [
        ('7001', 'อธิบายความรู้พื้นฐานเกี่ยวกับปัญญาประดิษฐ์', 5, [
            ('70011', 'ระบุแนวคิดพื้นฐานของปัญญาประดิษฐ์', '5', 'Identify basic concepts of artificial intelligence',
             'States what AI means and recognises its role in everyday technology such as smartphones and social media.', 3),
            ('70012', 'จำแนกประเภทของปัญญาประดิษฐ์', '5', 'Classify types of artificial intelligence',
             'Distinguishes narrow, general and super AI.', 3),
        ]),
        ('7002', 'อธิบายหลักการทำงานของปัญญาประดิษฐ์', 7, [
            ('70021', 'อธิบายกระบวนการทำงานของปัญญาประดิษฐ์', '7', 'Explain how artificial intelligence works',
             'Describes the main processes by which AI operates, namely perception, representation and reasoning, learning and natural interaction, together with its societal impact.', 5),
            ('70022', 'อธิบายขอบเขตของเทคโนโลยีปัญญาประดิษฐ์ (AI Technology Landscape)', '7', 'Explain the AI technology landscape',
             'Outlines the main AI technology areas, from machine learning, deep learning, natural language processing and computer vision to generative and agentic AI.', 6),
            ('70023', 'อธิบายความสำคัญของข้อมูลสำหรับการประมวลผลปัญญาประดิษฐ์', '8', 'Explain the importance of data for AI processing',
             'Explains why data matters to AI and tells apart data types and good-quality from poor-quality data.', 3),
            ('70024', 'ให้คำสั่งกับปัญญาประดิษฐ์เชิงสร้างสรรค์ (Prompt for Generative AI)', '8', 'Prompt generative AI',
             'Writes prompts for generative AI using zero-shot and few-shot techniques.', 2),
        ]),
        ('7003', 'ประเมินข้อจำกัดและผลกระทบทางสังคมและจริยธรรมของปัญญาประดิษฐ์', 11, [
            ('70031', 'ระบุข้อจำกัดของปัญญาประดิษฐ์ (Limitations of AI)', '11', 'Identify limitations of AI',
             'Names the limits of AI in areas such as transparency, bias, privacy, ethics, cybersecurity, computing resources and creativity.', 7),
            ('70032', 'ระบุสถานการณ์ที่ปัญญาประดิษฐ์อาจทำงานผิดพลาด (Identify Situations AI Malfunction)', '12', 'Identify situations where AI may malfunction',
             'Recognises situations in which AI can produce errors, for example in image or speech recognition, translation, prediction, generated information and decisions.', 6),
            ('70033', 'ระบุผลกระทบของปัญญาประดิษฐ์ด้านสังคม (Social Impact)', '12', 'Identify social impacts of AI',
             'Identifies how AI affects society, including jobs, health, education, equality, privacy and data security.', 6),
            ('70034', 'ปฏิบัติตามหลักจริยธรรมและกฎหมายที่เกี่ยวข้องกับปัญญาประดิษฐ์ (Ethic and Law)', '12', 'Comply with ethics and laws related to AI',
             'Follows AI ethics principles and the relevant Thai laws, such as those on defamation, liability, copyright, computer crime, personal data, labour and electronic transactions, when using AI.', 8),
        ]),
    ]),
    ('7058', Q + 'สำหรับผู้ใช้งานเพื่อประกอบธุรกิจ', 'AI Literacy for Business Users', 2, [
        ('7004', 'ใช้เครื่องมือปัญญาประดิษฐ์เพื่อการทำงาน', 5, [
            ('70041', 'ประเมินผลลัพธ์ของการใช้ปัญญาประดิษฐ์', '5', 'Evaluate the results of using AI',
             'Checks AI outputs for accuracy, source reliability, consistency and explainability.', 4),
            ('70042', 'ใช้ปัญญาประดิษฐ์เพื่อสนับสนุนการทำงานด้านการประมวลผลคำ (Word Processing)', '5', 'Use AI to support word processing work',
             'Uses AI for text tasks such as summarising, translating and grammar checking.', 3),
            ('70043', 'ใช้ปัญญาประดิษฐ์เพื่อสนับสนุนการทำงานด้านตารางคำนวณ (Spreadsheet)', '5', 'Use AI to support spreadsheet work',
             'Uses AI to analyse spreadsheet data and to suggest formulas.', 2),
            ('70044', 'ใช้ปัญญาประดิษฐ์เพื่อสนับสนุนการทำงานด้านงานนำเสนอ (Presentation)', '5', 'Use AI to support presentation work',
             'Uses AI to produce content for, and help design, presentations.', 2),
            ('70045', 'ใช้ปัญญาประดิษฐ์เพื่อสนับสนุนการทำงานด้านการค้นหาข้อมูล (Information Search)', '6', 'Use AI to support information search',
             'Uses AI to search for information, check references and explain what was found.', 2),
        ]),
        ('7005', 'พัฒนาทักษะเชิงเทคนิคของปัญญาประดิษฐ์', 9, [
            ('70051', 'ประยุกต์ใช้เครื่องมือปัญญาประดิษฐ์สำหรับงานเฉพาะด้าน', '9', 'Apply AI tools to specialised tasks',
             'Refines generative AI prompts and integrates AI tools into job-specific tasks.', 3),
            ('70052', 'กำหนดค่าการใช้งานเครื่องมือปัญญาประดิษฐ์', '9', 'Configure the use of AI tools',
             'Compares AI tools, chooses a suitable tool and generative model, and sets its basic configuration.', 4),
        ]),
        ('7006', 'ปฏิบัติตามกรอบธรรมาภิบาล (AI Governance Framework) การใช้ปัญญาประดิษฐ์', 13, [
            ('70061', 'ปฏิบัติตามกรอบธรรมาภิบาลการใช้ปัญญาประดิษฐ์ (AI Governance Framework) ด้านการจัดการความเสี่ยง (Risk)', '13',
             'Comply with the AI governance framework for risk management',
             'Identifies, assesses and reduces the risks of using AI in an organisation, in line with an AI governance framework.', 3),
            ('70062', 'ปฏิบัติตามกฎหมายสากลและมาตรฐานสากลที่เกี่ยวข้องกับปัญญาประดิษฐ์ (Law and Standard)', '13',
             'Comply with international laws and standards related to AI',
             'Follows international AI standards and law, for example ISO/IEC 22989, IEEE 7000 and the GDPR, when using AI.', 2),
        ]),
    ]),
    ('7059', Q + 'สำหรับผู้ใช้งานทักษะสูง', 'AI Literacy for Power Users', 3, [
        ('7007', 'อธิบายเทคโนโลยีที่เกี่ยวข้องกับปัญญาประดิษฐ์', 5, [
            ('70071', 'เลือกใช้เทคโนโลยีปัญญาประดิษฐ์', '5', 'Select AI technologies',
             'Analyses, compares and evaluates AI technologies in order to choose among them.', 3),
            ('70072', 'อธิบายหลักการทำงานของการเรียนรู้ของเครื่อง (Machine Learning)', '5', 'Explain how machine learning works',
             'Explains the kinds of machine learning (supervised, unsupervised, reinforcement) and common algorithm families such as regression, classification, clustering and dimensionality reduction.', 7),
        ]),
        ('7008', 'วิเคราะห์ประสิทธิภาพโมเดลปัญญาประดิษฐ์', 9, [
            ('70081', 'ประเมินความเป็นธรรม (Fairness) และความลำเอียง (Bias) ของโมเดลปัญญาประดิษฐ์', '9', 'Evaluate fairness and bias of AI models',
             'Examines AI model outputs for bias and fairness and proposes ways to reduce bias and increase fairness.', 4),
            ('70082', 'ประเมินความคุ้มค่าของการนำปัญญาประดิษฐ์มาใช้ในองค์กร', '9', 'Evaluate the cost-effectiveness of adopting AI in an organisation',
             'Assesses whether adopting AI is worthwhile for an organisation in terms of technology, people and finance, and summarises the result.', 5),
        ]),
        ('7009', 'แนะนำนโยบาย กฎหมายและมาตรฐานเกี่ยวกับปัญญาประดิษฐ์', 12, [
            ('70091', 'ระบุนโยบายที่เกี่ยวข้องกับปัญญาประดิษฐ์สำหรับการใช้งานในองค์กร', '12', 'Identify AI-related policies for organisational use',
             'Identifies organisational AI policies covering acceptable use, security and safety, and accountability.', 3),
            ('70092', 'แนะนำข้อปฏิบัติตามจริยธรรม กฎหมายและมาตรฐานเกี่ยวกับปัญญาประดิษฐ์ภายในองค์กร', '13',
             'Advise on compliance with AI ethics, laws and standards within the organisation',
             'Advises users in an organisation on following AI ethics principles, relevant Thai and international law, and international AI standards.', 10),
        ]),
    ]),
]
LIMIT = 90
tp_items, tp_pc, tp_el, long_names = [], {}, {}, []
for fno, qual, qual_en, level, units in TP:
    fn = f'tpqi-ai-literacy-{fno}.pdf'
    for ucode, uname, upage, els in units:
        for code, th, page, name_en, gloss, npc in els:
            full = f'{code} {th}'
            note = (f'Element of competence in {qual_en} (qualification level {level} box ticked on the unit page). '
                    'Name typed from the pdftotext layer and compared with the page image: the text layer breaks lines inside Thai words '
                    'but its characters match the page, so no character was corrected; line breaks were removed. '
                    f'{npc} performance criteria under this element are not stored (rule L4). '
                    'No other book in the set of three prints this unit or element.')
            name_orig = full
            if len(full) >= LIMIT:
                cut = th.index(')') + 1          # keep the code and the name up to the first bracketed English term
                name_orig = f'{code} {th[:cut]}'
                assert len(name_orig) < LIMIT and full.startswith(name_orig)
                long_names.append((code, len(full), len(name_orig)))
                note += (f' name_orig is shortened: the printed name is {len(full)} characters with its code, over the {LIMIT}-character limit for '
                         'verbatim_ok=no sources, so only the code and the first part of the name (through the first bracketed English term) are kept; '
                         'the printed name continues with a qualifier meaning "in the area of risk management (Risk)". name_en translates the full printed name.')
            tp_items.append(dict(
                parent_path=f'{qual} > {ucode} {uname}', name_orig=name_orig, lang='th',
                locator=(f'{TP_DIR}/{fn}, p.{page}, unit {ucode}, section 11 (Elements and Performance Criteria), element {code}; '
                         f'also p.4, Table 2 (Functional Map)'),
                ksa_source='', name_en=name_en, gloss_en=gloss, occupation='core', note=note))
            tp_pc[fno] = tp_pc.get(fno, 0) + npc
            tp_el[fno] = tp_el.get(fno, 0) + 1
assert tp_pc == {'7057': 49, '7058': 25, '7059': 32}, tp_pc
assert tp_el == {'7057': 10, '7058': 9, '7059': 6}, tp_el
print('TPQIAI shortened names:', long_names)

TP_NS = 'The books print no count for this level; counted by the extractor from the printed codes (Functional Map, p.4, and section 11 of each unit) and checked against the page images.'
tp_counts = dict(_items_expl='Items are the elements of competence: 10 (book 7057) + 9 (book 7058) + 6 (book 7059). ' + TP_NS + ' Matches the register (25).', rows=[
    ('books (qualifications)', '', '', 3, 'Three books, one per qualification: general users (7057), business users (7058), power users (7059). Kept as the first part of parent_path.'),
    ('units of competence (all books)', 9, 'tpqi-ai-literacy-7059.pdf, p.3, qualification pathway 1 (9 units = the units of all three qualifications)', 9,
     'Units 7001-7009 kept as parent_path, not as item rows. No unit or element code appears in more than one book. Matches the register (9).'),
    ('7057: key functions', '', '', 0, 'One key function (AIL011) printed in the Functional Map (pp.3-4); not used as a level because there is exactly one per book.'),
    ('7057: units of competence', 3, 'tpqi-ai-literacy-7057.pdf, p.3, qualification pathway', 3, 'Units 7001-7003, kept as parent_path.'),
    ('7057: elements of competence', '', '', 10, 'Per unit 2, 4, 4. ' + TP_NS),
    ('7057: performance criteria', '', '', 0, 'Not stored (verbatim_ok=no, rule L4). 49 counted in section 11 of the three units (pp.5, 7-8, 11-12).'),
    ('7057: required skills and knowledge', '', '', 0, 'Not stored (rule L4). Section 13 lists counted from the text layer: 10 skill lines and 17 knowledge lines.'),
    ('7058: key functions', '', '', 0, 'One key function (AIL012) printed in the Functional Map (pp.3-4); not used as a level.'),
    ('7058: units of competence', 3, 'tpqi-ai-literacy-7058.pdf, p.3, qualification pathway 2', 3,
     'Units 7004-7006, kept as parent_path. Pathway 1 on the same page prints 6 units, which adds the 3 general-user units of book 7057; those are not printed in this book.'),
    ('7058: elements of competence', '', '', 9, 'Per unit 5, 2, 2. ' + TP_NS),
    ('7058: performance criteria', '', '', 0, 'Not stored (verbatim_ok=no, rule L4). 25 counted in section 11 of the three units (pp.5-6, 9, 13).'),
    ('7058: required skills and knowledge', '', '', 0, 'Not stored (rule L4). Section 13 lists counted from the text layer: 9 skill lines and 9 knowledge lines.'),
    ('7059: key functions', '', '', 0, 'One key function (AIL013) printed in the Functional Map (pp.3-4); not used as a level.'),
    ('7059: units of competence', 3, 'tpqi-ai-literacy-7059.pdf, p.3, qualification pathway 2', 3,
     'Units 7007-7009, kept as parent_path. Pathways 1 and 3 on the same page print 9 and 6 units, which add the units of books 7057 and 7058; those are not printed in this book.'),
    ('7059: elements of competence', '', '', 6, 'Per unit 2, 2, 2. ' + TP_NS),
    ('7059: performance criteria', '', '', 0, 'Not stored (verbatim_ok=no, rule L4). 32 counted in section 11 of the three units (pp.5, 9, 12-13).'),
    ('7059: required skills and knowledge', '', '', 0, 'Not stored (rule L4). Section 13 lists counted from the text layer: 6 skill lines and 6 knowledge lines.'),
])

# ----------------------------------------------------------------------------- DP24
DP_FILE = 'AI Literacy_ A Framework to Understand, Evaluate, and Use Emerging Technology.pdf'
DP_NOTE = ('Practice name as printed in Table 2 (first column) and in Figure 2 (p.6) and Tables 5-7 (pp.19-22). '
           'The source presents the practices as learner practices of understanding and evaluating AI and gives student look-fors; '
           'it is written for education leaders and is not a list of educator competencies. {n} look-fors under this practice are not stored (rule L4).')
DP = [
    ('Algorithmic Thinking, Abstraction & Decomposition', 7, 1, 4,
     'Breaks problems into parts, expresses procedures as algorithms, tests them, and trains or prompts AI systems that act on data without step-by-step human direction.', ''),
    ('Data Analysis & Inference', 7, 2, 4,
     'Examines datasets critically, judging their quality and context, and analyses, organises and draws conclusions from data, including with AI methods.', ''),
    ('Data Privacy & Security', 7, 3, 4,
     'Recognises how AI-enabled tools collect, use and share personal data and takes steps to protect that data.', ''),
    ('Digital Communication & Expression', 7, 4, 3,
     'Understands how AI produces synthetic content, judges such content for tone, audience and fit, and consumes, creates and shares it responsibly with proper sourcing.',
     ' Source inconsistency: the running text on pp.8-9 calls this practice "communication and expression", without "Digital".'),
    ('Ethics & Impact', 8, 5, 4,
     'Questions the biases and values embedded in AI outputs and weighs what AI gains and costs people, society and the environment before deciding to use it.', ''),
    ('Information & Mis/Disinformation', 8, 6, 4,
     'Judges the credibility and accuracy of AI outputs and data, spotting false or misleading information and using reliable evidence.', ''),
]
dp_items = [dict(parent_path='AI Literacy Practices', name_orig=name, lang='en',
                 locator=f'{DP_FILE}, p.{page}, Table 2, row {row}',
                 ksa_source='', name_en=name, gloss_en=gloss, occupation='unassigned',
                 note=DP_NOTE.format(n=n) + extra)
            for name, page, row, n, gloss, extra in DP]
assert sum(d[3] for d in DP) == 23
dp_counts = dict(_items_stated='6', _items_where='p.7, title of Table 2 ("six AI Literacy practices")',
                 _items_expl='Items are the six AI Literacy Practices, name only (rule L4).', rows=[
    ('AI Literacy Practices', 6, 'p.7, title of Table 2 ("six AI Literacy practices")', 6, ''),
    ('look-fors (Table 2)', '', '', 0,
     'Not stored (verbatim_ok=no, rule L4). 23 bullets counted in the "Student Look Fors" column of Table 2 (pp.7-8): 4, 4, 4, 3, 4, 4 in row order. The source prints no count.'),
    ('practice descriptions (Table 2)', '', '', 0, 'Not stored (verbatim_ok=no, rule L4). 6 description cells, one per practice.'),
    ('Core Values', 2, 'p.15, section "Core Values" ("two core values")', 0,
     'Not extracted as items: the register limits extraction to the AI Literacy Practices (rule L6), and the source presents these as underlying principles, not practices. '
     'Named Centering Human Judgment and Centering Justice (pp.15-17); Table 1 (p.6) prints the first as "Human Judgment".'),
    ('Modes of Engagement', 3, 'p.5 ("three Modes of Engagement") and Figure 1', 0,
     'Not extracted as items: the register limits extraction to the AI Literacy Practices (rule L6); these are the framework\'s dimensions of engagement (Understand, Evaluate, Use), not itemised abilities.'),
    ('Types of Use', 3, 'p.6, p.17 and p.18 ("three Types of Use"); Table 4, p.18', 0,
     'Not extracted as items: the register limits extraction to the AI Literacy Practices (rule L6); these are purposes of use (Interact, Create, Problem Solve), not itemised abilities.'),
    ('practice applications by type of use (Tables 5-7)', '', '', 0,
     'Not stored (verbatim_ok=no, rule L4). Tables 5, 6 and 7 (pp.19-22) each give one application cell for each of the 6 practices: 18 cells counted. The source prints no count.'),
])

if __name__ == '__main__':
    if not os.path.isdir(EX):
        sys.exit('run from the project root')
    for fid, items, counts in (('ISTE24', iste_items, iste_counts), ('EDUCAUSE24', edu_items, edu_counts),
                               ('TPQIAI', tp_items, tp_counts), ('DP24', dp_items, dp_counts)):
        rows = write(fid, items, counts)
        for r in rows:
            assert len(r['name_orig']) < 90, (r['item_id'], len(r['name_orig']))
            assert r['gloss_en'].count('. ') <= 1 and r['gloss_en'].endswith('.'), r['item_id']
            assert r['gloss_en'].split()[0][0].isupper()
    print('max name_orig length:', max(len(r['name_orig']) for r in tp_items))
