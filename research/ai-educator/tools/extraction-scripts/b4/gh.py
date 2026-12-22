import sys
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/b4')
from lib import *
FID = 'GHAMRAWI25'
PDF = ROOT + '/research/ai-educator/sources/raw/GHAMRAWI25/feduc-10-1561414.pdf'
# body text per page: left column then right column (header y<60 and footer y>790 cropped away)
pages = []
for n in range(1, 16):
    l = page_texts(PDF, first=n, crop=(45, 60, 252, 730))[0]
    r = page_texts(PDF, first=n, crop=(300, 60, 252, 730))[0]
    pages.append(l + '\n' + r)
D = Doc(PDF, pages=pages)
T4 = Doc(PDF, pages=[page_texts(PDF, first=11, crop=(45, 60, 505, 370))[0]], first_page=11)
t4 = T4._plain()
assert t4.startswith('TABLE 4 Mapping of framework domains to themes.'), t4[:80]

def c(start, end, after=None):
    return D.cut(start, end, after=after)

ROLES = ['Catalyst', 'Curator', 'Champion', 'Cultivator', 'Connector']
# (role, theme as Table 4 prints it, Table 3 category or None, F, %, desc anchors [(start,end,after)], gloss, flag)
I = [
 ('Catalyst', 'Visionary thinking', 'Leadership traits', '9', '75',
  [('They demonstrate visionary', 'practices and outcomes.', None)],
  'Envisions how generative AI can substantially improve educational practices and outcomes and sets a direction for its adoption.', ''),
 ('Catalyst', 'Adaptability and flexibility', 'Leadership traits', '11', '91.5',
  [('With a strong emphasis on adaptability', 'into existing frameworks.', None)],
  'Adjusts strategies to changing circumstances so that generative AI initiatives fit into the school\'s existing frameworks.', ''),
 ('Catalyst', 'Fostering a culture of innovation', 'Recommendations', '11', '91.5',
  [('Moreover, they cultivate an environment', 'culture of innovation.', None)],
  'Builds a school culture that encourages staff to experiment with generative AI technologies and methods.', ''),
 ('Catalyst', 'Starting small and scaling up', 'Recommendations', '11', '91.5',
  [('Beginning with small-scale pilot projects', 'benefits of GAI adoption.', None)],
  'Starts generative AI adoption with small pilot projects and scales up the successful ones to manage risk.', ''),
 ('Catalyst', 'Ethical concerns', 'Challenges', '9', '75',
  [('Furthermore, they prioritize ethical', 'student privacy and equity.', None)],
  'Prioritises ethical considerations so that generative AI use matches educational values and protects student privacy and equity.',
  'Table 3 lists this theme under Challenges (ethical dilemmas raised by GAI), not as a leader trait or practice; the Catalyst paragraph (desc_orig) restates it as leaders prioritising ethical considerations'),
 ('Curator', 'Technological proficiency', 'Leadership traits', '12', '100',
  [('Possessing robust technological proficiency', 'limitations of GAI tools.', None)],
  'Understands the capabilities and limitations of generative AI tools well enough to select and apply them.', ''),
 ('Curator', 'Integration with existing systems', 'Challenges', '7', '58',
  [('They prioritize seamless integration', 'enhance operational efficiency.', None)],
  'Integrates generative AI tools with the school\'s existing systems in a way that limits disruption and improves operational efficiency.',
  'Table 3 lists this theme under Challenges (compatibility and infrastructure limitations), a contextual barrier rather than a leader ability; the Curator paragraph (desc_orig) restates it as leaders prioritising seamless integration'),
 ('Curator', 'Focus on core educational values', 'Leadership practices and strategies', '8', '66.6',
  [('Emphasizing core educational values', 'objectives and principles.', None)],
  'Keeps the selection and implementation of generative AI solutions aligned with the school\'s core educational values and objectives.', ''),
 ('Curator', 'Pilot-testing and small-scale trials', 'Leadership practices and strategies', '7', '58',
  [('Through rigorous pilot-testing', 'supportive measures.', None)],
  'Evaluates generative AI applications through pilot tests and small-scale trials in real settings before wider use.', ''),
 ('Curator', 'Resistance to change', 'Challenges', '12', '100',
  [('Through rigorous pilot-testing', 'supportive measures.', None)],
  'Manages stakeholders\' resistance to generative AI through communication and supportive measures.',
  'Table 3 lists this theme under Challenges and the Findings describe it as the reluctance of teachers and parents (an attitude of others), not a leader ability; the Curator paragraph (desc_orig) restates it as leaders managing resistance to change'),
 ('Champion', 'Championing GAI benefits', None, '', '',
  [('School leaders champion GAI in education by', 'students for future challenges.', None)],
  'Advocates for generative AI in education by promoting its benefits for teaching, learning and students\' futures.', ''),
 ('Champion', 'Professional development', 'Opportunities', '9', '75',
  [('These leaders prioritize investment', 'skills and knowledge', None), ('to effectively leverage GAI technologies.', None, 'TABLE 4 Mapping')],
  'Invests in professional development so that staff gain the skills and knowledge to use generative AI effectively.',
  'Table 3 lists this theme under Opportunities and the Findings describe it as an opportunity for teachers (a supporting condition), not a leader trait or practice; the Champion paragraph (desc_orig) restates it as leaders investing in professional development'),
 ('Champion', 'Mentorship and peer networks', 'Opportunities', '9', '75',
  [('They foster robust mentorship', 'within the educational context.', None)],
  'Builds mentorship and peer networks that support ongoing learning and innovation in generative AI integration.',
  'Table 3 lists this theme under Opportunities and the Findings describe it as opportunities for educators to collaborate (a supporting condition), not a leader trait or practice; the Champion paragraph (desc_orig) restates it as leaders fostering such networks'),
 ('Champion', 'Communicating success and celebrating it', 'Recommendations', '8', '66.6',
  [('By effectively communicating success stories', 'achievement among stakeholders.', None)],
  'Communicates success stories and celebrates achievements in generative AI use to sustain stakeholders\' motivation.', ''),
 ('Champion', 'Engaging stakeholders early', 'Recommendations', '9', '75',
  [('Early and inclusive engagement', 'sustained and impactful change.', None)],
  'Engages stakeholders early and inclusively to secure their buy-in and participation in generative AI initiatives.', ''),
 ('Cultivator', 'Cultivating experimentation and exploration', None, '', '',
  [('School leaders act as cultivators', 'learning outcomes effectively.', None)],
  'Encourages and empowers teachers and students to experiment and innovate with generative AI to improve learning.', ''),
 ('Cultivator', 'Differentiating professional development', 'Recommendations', '10', '83',
  [('These leaders prioritize differentiated', 'within educational practices.', None)],
  'Provides differentiated professional development that matches staff members\' diverse needs and interests in generative AI.', ''),
 ('Cultivator', 'Continuous feedback', 'Opportunities', '8', '66.6',
  [('They establish robust mechanisms', 'strategies over time.', None)],
  'Sets up continuous feedback mechanisms and uses them to refine generative AI implementation over time.',
  'Table 3 lists this theme under Opportunities and the Findings describe it as opportunities for stakeholders to contribute (a supporting condition), not a leader trait or practice; the Cultivator paragraph (desc_orig) restates it as leaders establishing feedback mechanisms'),
 ('Cultivator', 'Participation in virtual communities of practice', 'Leadership practices and strategies', '8', '66.6',
  [('Participation in virtual communities of practice enables', 'collaborative environment for', None), ('knowledge exchange.', None, 'TABLE 4 Mapping')],
  'Promotes participation in virtual communities of practice so that educators share insights, resources and good practices in generative AI use.', ''),
 ('Cultivator', 'Stakeholder engagement and feedback mechanisms', 'Leadership practices and strategies', '10', '83',
  [('Through effective stakeholder engagement', 'fostering sustainable growth.', None)],
  'Uses stakeholder engagement and feedback mechanisms to keep generative AI initiatives responsive to the school community\'s needs.', ''),
 ('Connector', 'Collaboration and communication', 'Leadership traits', '10', '83',
  [('They facilitate open and effective communication', 'GAI integration in education.', None)],
  'Facilitates open communication among educators, administrators, industry experts and researchers to build a shared vision for generative AI.', ''),
 ('Connector', 'Facilitating partnerships', None, '', '',
  [('These leaders actively seek out', 'their educational contexts.', None)],
  'Seeks out and develops partnerships that support the implementation of generative AI initiatives in the school.', ''),
 ('Connector', 'Institutional support and policies', 'Opportunities', '6', '50',
  [('They advocate for institutional support', 'GAI technologies in education.', None)],
  'Advocates for institutional support and policies that promote innovative and ethical use of generative AI.',
  'Table 3 lists this theme under Opportunities and the Findings describe it as support and policies provided by the institution (a contextual condition), not a leader trait or practice; the Connector paragraph (desc_orig) restates it as leaders advocating for such support and policies'),
 ('Connector', 'Participation in virtual communities of practice', 'Leadership practices and strategies', '8', '66.6',
  [('Engaging in virtual communities of practice enables', 'leadership efficacy.', None)],
  'Takes part in virtual communities of practice to keep up with emerging trends and good practices in generative AI.', ''),
 ('Connector', 'Engaging stakeholders early', 'Recommendations', '9', '75',
  [('Early and proactive engagement', 'collaborative application of GAI.', None)],
  'Engages stakeholders early and proactively to build trust and align efforts around the school\'s goals for generative AI.', ''),
]
# evidence: authorial (non-quote) sentences in the theme's own Findings subsection, keyed by theme
E = {
 'Visionary thinking': [('Visionary thinking emerged as', 'educational environments.'), ('Principals underscored the importance of setting', 'GAI adoption.'),
     ('This perspective highlights how visionary', 'technological tool.'), ('Such statements underscore', 'approaches.')],
 'Adaptability and flexibility': [('Adaptability and flexibility were identified', 'integration effectively.'), ('Principals highlighted the need', 'technological landscapes.'),
     ('This flexibility in approach', 'challenges proactively.'), ('These insights underscore', 'technologies in education.')],
 'Technological proficiency': [('Technological proficiency emerged', 'educational settings.'), ('Principals emphasized the importance of not only', 'learning outcomes.'),
     ('This proficiency enabled', 'student achievement.'), ('These perspectives illustrate', 'educators and learners.')],
 'Collaboration and communication': [('Collaboration and communication skills were', 'adoption and implementation.'), ('Principals emphasized the importance of building', 'various stakeholders.'),
     ('This collaborative approach', 'GAI initiatives.'), ('These examples highlight', 'integration in schools.')],
 'Participation in virtual communities of practice': [('Participation in virtual communities of practice emerged', 'navigating GAI integration.'),
     ('This proactive engagement in virtual', 'adaptation of GAI technologies'), ('As a result, school leaders are better', 'needs of their schools.')],
 'Pilot-testing and small-scale trials': [('Pilot-testing and small-scale trials were foundational', 'within schools.'), ('Such trials fostered', 'educational practices.')],
 'Focus on core educational values': [('School leaders underscored the importance of maintaining', 'integrating GAI technologies.'),
     ('By ensuring that GAI integration aligns', 'innovative technologies.'), ('This approach seemed to have', 'student learning.')],
 'Stakeholder engagement and feedback mechanisms': [('Effective stakeholder engagement and feedback mechanisms were', 'initiatives in schools.'), ('That is to say, leaders ensured', 'input and engagement.')],
 'Resistance to change': [('Resistance to change emerged', 'educational practices.'), ('These apprehensions underscored', 'potential implications.')],
 'Integration with existing systems': [('Integrating GAI technologies with existing', 'infrastructure limitations.'), ('Overcoming these challenges', 'functionality of GAI systems.')],
 'Ethical concerns': [('Ethical considerations posed', 'educational settings.'), ('These perspectives highlight the complex', 'deployment of GAI technologies.')],
 'Professional development': [('Professional development emerged', 'in classrooms.'), ('That is to say, investing', 'student outcomes.')],
 'Mentorship and peer networks': [('Mentorship and peer networks provided', 'integration journeys.'), ('In other words, leveraging', 'innovation in education.')],
 'Institutional support and policies': [('Institutional support and policies were', 'educational settings.'), ('That is to say, establishing', 'innovation in schools.')],
 'Continuous feedback': [('Continuous feedback mechanisms offered', 'educational settings.'), ('In other words, implementing', 'refinement of GAI adoption.')],
 'Starting small and scaling up': [('Starting small and scaling up was', 'school contexts.'), ('This phased approach', 'impact of GAI.')],
 'Fostering a culture of innovation': [('Fostering a culture of innovation was', 'advancements in education.'), ('Therefore, by fostering', 'outcomes effectively.')],
 'Differentiating professional development': [('Differentiating professional development opportunities was', 'in adopting GAI.'), ('Thus, it seems that', 'teaching practices.')],
 'Engaging stakeholders early': [('Engaging stakeholders early in the GAI', 'community members.'), ('That is to say, early engagement', 'educational settings.')],
 'Communicating success and celebrating it': [('Communicating success and celebrating achievements', 'motivate stakeholders.'), ('Therefore, effective communication', 'GAI technologies.'),
     ('These practices bolstered', 'continuous improvement.')],
}
HEAD = {'Ethical concerns': 'Ethical considerations', 'Participation in virtual communities of practice': 'Participation in virtual communities of practice (vCoP)'}
T3NAME = {'Pilot-testing and small-scale trials': 'Pilot-testing and small scale trials', 'Starting small and scaling up': 'Starting Small and Scaling Up',
          'Engaging stakeholders early': 'Engaging stake holders early'}
items, ev, first = [], [], {}
pos = 0
for n, (role, name, cat, f, pct, danch, gloss, flag) in enumerate(I, 1):
    iid = f'{FID}-{n:03d}'
    k = t4.find(name, pos); assert k >= 0, name
    pos = k + 1 if name not in ('Participation in virtual communities of practice', 'Engaging stakeholders early') else k + 1
    name_orig = t4[k:k + len(name)]
    parts, pg = [], set()
    for s, e, after in danch:
        txt, p1, p2 = c(s, e, after=after); parts.append(txt); pg |= {p1, p2}
    desc = ' '.join(parts)
    idx = [i for i, x in enumerate(I) if x[0] == role].index(n - 1) + 1
    loc = f"p.11, Table 4, row {role}, mapped theme {idx} of 5; desc_orig: p.{'-'.join(str(x) for x in sorted(pg))}, section \"{role} role\""
    notes = []
    if flag:
        notes.append('not competency-like: ' + flag)
    if cat:
        t3 = f' (printed there as "{T3NAME[name]}")' if name in T3NAME else ''
        notes.append(f'Table 3 (p.6) lists the theme under "{cat}"{t3}, F={f} of 12 principals ({pct}% as printed; matched to the theme by row order)')
    else:
        notes.append('Theme appears only in Table 4: it is not among the 21 themes of Table 3 and has no Findings subsection')
    dup = [i for i, x in enumerate(I, 1) if x[1] == name and i != n]
    if dup:
        notes.append(f'Same theme is also mapped to the {I[dup[0]-1][0]} role ({FID}-{dup[0]:03d}); both pairings kept as Table 4 prints them')
    if name == 'Pilot-testing and small-scale trials':
        notes.append(f'desc_orig is one source sentence that also covers the theme "Resistance to change" ({FID}-010)')
    if name == 'Resistance to change':
        notes.append(f'desc_orig is the same source sentence as {FID}-009; only its last clause ("enabling them to strategically manage resistance to change ...") concerns this theme')
    if name in ('Championing GAI benefits', 'Cultivating experimentation and exploration'):
        notes.append(f'desc_orig is the first two sentences of the "{role} role" section; the first also introduces the role as a whole')
    if name == 'Professional development':
        notes.append('desc_orig sentence runs from p.10 to p.11 across Table 4; the two parts were joined')
    if name == 'Participation in virtual communities of practice' and role == 'Cultivator':
        notes.append('desc_orig sentence runs from the left to the right column of p.11; the two parts were joined')
        notes.append('evidence e02 ends without a full stop in the source (p.7: "... adaptation of GAI technologies As a result, ...")')
    if name == 'Ethical concerns':
        notes.append('Findings subsection heading is "Ethical considerations" (p.8)')
    if name in E and name in first:
        notes.append(f'Theme-level evidence from the Findings subsection is attached to {first[name]} only (not duplicated)')
    items.append(dict(item_id=iid, framework_id=FID, parent_path=role, name_orig=name_orig, desc_orig=desc, lang='en', locator=loc,
                      ksa_source='', name_en=name_orig, gloss_en=gloss, gloss_by=GLOSS_BY, occupation='4', note='; '.join(notes)))
    if name in E and name not in first:
        first[name] = iid
        for m, (s, e) in enumerate(E[name], 1):
            txt, p1, p2 = c(s, e, after=None)
            pp = f'p.{p1}' if p1 == p2 else f'p.{p1}-{p2}'
            ev.append(dict(evidence_id=f'{iid}-e{m:02d}', framework_id=FID, item_id=iid, ksa='', text_orig=txt, lang='en',
                           locator=f'{pp}, Findings, subsection "{HEAD.get(name, name)}", authorial sentence {m} of {len(E[name])} taken'))
assert len(items) == 25 and len({i['name_orig'] for i in items}) == 23
# role statements of Table 4 (parent level) -> unlinked evidence
ROLE_DEF = [('School leaders serve as catalysts', 'GAI in education.'), ('School leaders curate', 'school community.'), ('School leaders champion the cause', 'learning practices.'),
            ('School leaders cultivate a culture', 'learning outcomes.'), ('School leaders serve as connectors, facilitating', 'excellence.')]
T4b = Doc(PDF, pages=[page_texts(PDF, first=11, crop=(150, 100, 222, 330))[0]], first_page=11)
unl = []
for m, (role, (s, e)) in enumerate(zip(ROLES, ROLE_DEF), 1):
    txt, _, _ = T4b.cut(s, e)
    unl.append(dict(evidence_id=f'{FID}-u{m:03d}', framework_id=FID, item_id='', ksa='', text_orig=txt, lang='en',
                    locator=f'p.11, Table 4, row {role}, column "Role suggested by the domain"'))
counts = [
 dict(framework_id=FID, level='roles (framework domains)', stated='5', stated_where='p.1 abstract ("five core leadership roles"); p.9 ("five fundamental dimensions"); Table 4 p.11', extracted='5',
      explanation='Used as parent_path; role names as printed in Table 4 column "Framework domain".'),
 dict(framework_id=FID, level='items', stated='', stated_where='no total printed; Table 4 (p.11) lists 5 mapped themes under each of 5 roles', extracted=str(len(items)),
      explanation='One item per theme-role pairing in Table 4 (5 x 5 = 25, counted). Two themes are printed under two roles each (Participation in virtual communities of practice: Cultivator and Connector; Engaging stakeholders early: Champion and Connector), so 23 unique theme names.'),
 dict(framework_id=FID, level='unique themes in Table 4', stated='', stated_where='not stated', extracted='23',
      explanation='20 of the 23 come from Table 3; 3 appear only in Table 4 (Championing GAI benefits; Cultivating experimentation and exploration; Facilitating partnerships).'),
 dict(framework_id=FID, level='Table 3 themes not mapped in Table 4', stated='', stated_where='Table 3 p.6 prints 21 themes in 5 categories (no total stated)', extracted='0',
      explanation='1 theme of Table 3, "Lack of technical expertise" (Challenges, F=11), is not mapped to any role in Table 4 and was not extracted. The Challenges introduction (p.8) also names "data privacy concerns", which has no row in Table 3, no subsection and no place in Table 4.'),
 dict(framework_id=FID, level='evidence', stated='', stated_where='not stated', extracted=str(len(ev)),
      explanation='Authorial (non-quote) sentences from the Findings subsection of each of the 20 Table 3 themes mapped in Table 4, attached to the first item carrying the theme. Interview quotations and sentences containing them were not taken. One sentence under "Focus on core educational values" (p.7, "This strategic alignment ... supportive of our initiatives.") was left out because it is set as authorial text but speaks in the participant\'s voice.'),
 dict(framework_id=FID, level='unlinked evidence', stated='5', stated_where='five roles are stated (p.1, p.9); Table 4 p.11 prints one statement per role in column "Role suggested by the domain"', extracted=str(len(unl)),
      explanation='Role statements of the 5 roles (parent level), kept in GHAMRAWI25.unlinked-evidence.csv because they define a role, not one item.'),
]
write(f'{EX}/{FID}.items.csv', ITEM_COLS, items)
write(f'{EX}/{FID}.evidence.csv', EV_COLS, ev)
write(f'{EX}/{FID}.unlinked-evidence.csv', EV_COLS, unl)
write(f'{EX}/{FID}.counts.csv', CNT_COLS, counts)
print('line-end hyphen joins used:', sorted(set(D.joins + T4.joins + T4b.joins)))
for i in items: print(i['item_id'], '|', i['parent_path'], '|', i['name_orig'], '|', i['desc_orig'])
for e in ev: print(e['evidence_id'], '|', e['locator'][:12], '|', e['text_orig'])
for u in unl: print(u['evidence_id'], '|', u['text_orig'])
