import sys, re, unicodedata
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/b4')
from lib import *
FID = 'IJEM26'
PDF = ROOT + '/ijem-04-2026-0573en.pdf'
PP = lambda n: n + 123          # printed page number of PDF page n
# text-layer artefacts repaired after viewing the pages (accented letters are stored as separate glyphs)
REPAIR = {r'G\u20ac\s?o\u00e7en\s+and\s+D\u20ac\s?o\ufffd\s?ger': 'G\u00f6\u00e7en and D\u00f6\u011fer', r'Holmstr\u20ac\s?om': 'Holmstr\u00f6m'}
def fix(p):
    for a, b in REPAIR.items():
        p = re.sub(a, b, p)
    return unicodedata.normalize('NFC', p)
pages = []
for n in range(1, 16):
    x = 44 if n % 2 == 0 else 95      # body column; margin running heads and the download footer are cropped away
    pages.append(fix(page_texts(PDF, first=n, crop=(x, 62, 356, 600))[0]))
D = Doc(PDF, pages=pages)
import subprocess
def cell(x, w, y0, y1):
    # crop at 720 dpi so that row boundaries (9 pt line pitch) can be set to a tenth of a point
    r = subprocess.run(['pdftotext', '-remove-hyphens', 'none', '-r', '720', '-f', '4', '-l', '4', '-x', str(x * 10), '-y', str(round((y0 - 1.0) * 10)),
                        '-W', str(w * 10), '-H', str(round((y1 - y0) * 10)), PDF, '-'], capture_output=True, text=True)
    return clean(fix(r.stdout.replace('\f', ''))).replace(MARK, '')
ROWY = [290.6, 317.5, 353.3, 380.3, 416.1, 443.0, 478.9, 515.5]
T2 = []
for r in range(7):
    T2.append(dict(theme=cell(44, 77, ROWY[r], ROWY[r + 1]), desc=cell(121, 75, ROWY[r], ROWY[r + 1]), focus=cell(196, 84, ROWY[r], ROWY[r + 1])))
for r in T2: print('T2', r)
SEC = ['(1) AI literacy and digital leadership competencies', '(2) AI in decision-making and administration', '(3) Ethical, transparent, and responsible use of AI',
       '(4) Continuous professional development', '(5) Organizational readiness and culture', '(6) Human-AI leadership symbiosis',
       '(7) Policy and governance in AI-driven educational ecosystems']
for s in SEC: D.find(s)
# (level, name start anchor, entry end anchor, Table 2 row index, section index, gloss, note-flag, evidence sentence anchors)
I = [
 ('Individual level', 'AI literacy and data competence', 'AI systems and data.', 0, 0,
  'Understands AI systems and data and engages with them critically, including interpreting data and using evidence in decisions.', '',
  [('School leaders are expected to develop the capacity', 'Chen, 2025).'), ('It goes beyond technical knowledge', 'Al-Busaidi, 2023).'),
   ('Furthermore, AI literacy is associated', 'innovation and change.'), ('AI literacy functions not only', 'digital environments.'),
   ('Overall, AI literacy represents', 'data-driven leadership.')]),
 ('Individual level', 'Ethical and responsible leadership', 'privacy in AI use.', 2, 2,
  'Leads the use of AI ethically and responsibly by attending to bias, transparency, data privacy, fairness and accountability.', '',
  [('As a result, school leaders are expected to develop critical awareness', 'generate results.'), ('Some studies highlighted the need for clear policies', 'Renta-Davids et al., 2025).'),
   ('Therefore, school leaders are essential', 'organizational values.'), ('Leaders are not only users of technology', 'reinforcement of inequalities.'),
   ('These findings, highlight that school leaders', 'transparency in education.')]),
 ('Individual level', 'Human-AI leadership symbiosis', 'maintaining human judgment.', 5, 5,
  'Works effectively with AI as a complement to leadership while keeping human judgment and responsibility for final decisions.', '',
  [('Key dimensions of leadership, such as', 'Karakose, 2024).'), ('As a result, AI is primarily positioned', 'leadership practice.'),
   ('Unlike the ethical and responsible leadership dimension', 'human leaders and AI systems.'), ('The emphasis is not on whether', 'technological capabilities.'),
   ('Specifically, AI contributes', 'Osegbue et al., 2025).'), ('School leaders must critically engage', 'Karakose, 2024).')]),
 ('Organizational level', 'Decision-making and administration', 'data-informed decisions.', 1, 1,
  'Uses AI as a decision-support tool for administrative tasks and data-informed decisions without handing over leadership judgment.',
  'borderline: defined as the function of AI at school level ("AI functions as a decision-support tool"), an area of use rather than a stated ability; the subsection does describe leaders using AI for administrative tasks and data analysis (evidence e03-e07)',
  [('School leaders tend to adopt AI for tasks', 'Tyson and Sauers, 2021).'), ('Leaders use AI systems to analyze', 'Döğer, 2025).'),
   ('This supports evidence-based decisions', 'performance tracking.'), ('These findings suggest that AI is positioned', 'decision-maker.'),
   ('Therefore, the significance is in enhancing', 'leadership judgment.')]),
 ('Organizational level', 'Continuous professional development', 'learning and adaptation.', 3, 3,
  'Takes part in continuous, adaptive professional learning on AI, including professional networks and learning communities.',
  'not competency-like: the source calls it "a key condition" (p.129) and places it at the organizational level; it is ongoing training and support provided to leaders, not an ability of the leader. gloss_en is phrased as the leader\'s part in it',
  [('A key condition for the effective integration', 'in the literature.'), ('Professional development is not optional', 'Kim and Wargo, 2025).'),
   ('Instead, studies emphasize the need', 'Dittmar, 2025).'), ('At the same time, professional development is closely linked', 'Richardson et al., 2025).'),
   ('Leaders need support before', 'Sposato, 2024).'), ('This highlights the importance of building', 'Dittmar, 2025).'),
   ('Therefore, the findings indicate that continuous', 'AI integration.')]),
 ('Organizational level', 'Organizational readiness and culture', 'openness to innovation.', 4, 4,
  'Shapes the school\'s readiness and culture for AI, including infrastructure, strategic direction, collaboration and openness to innovation.',
  'not competency-like: Table 2 describes it as "School-level conditions enabling AI adoption" (infrastructure, strategy, collaboration, culture), a condition of the school rather than an ability of a person; the subsection adds that leaders shape this culture (evidence e05-e07). gloss_en is phrased as the leader\'s part in it',
  [('It appears that schools need to be adequately prepared', 'Tyson and Sauers, 2021).'), ('Schools that promote innovation', 'Wollscheid et al., 2024).'),
   ('The role of school leaders is crucial', 'this culture.'), ('In fact, leaders act as drivers', 'Tyson and Sauers, 2021).'),
   ('Through communication and support', 'understanding of AI use.')]),
 ('Systemic level', 'Policy and governance for AI leadership', 'strategic direction.', 6, 6,
  'Aligns the school\'s AI use with system-level policy frameworks, governance arrangements, support systems and partnerships.',
  'not competency-like: Table 2 describes it as "System-level conditions shaping AI integration" (policy frameworks, governance, infrastructure, partnerships); it is the policy environment outside the school, not an ability of the leader. gloss_en is phrased as the leader\'s part in it',
  [('The final theme highlights the critical role', 'in school leadership.'), ('The literature emphasizes that clear policy frameworks', 'AI in education.'),
   ('These frameworks provide direction', 'Polat et al., 2025).'), ('Governance mechanisms play', 'accountability and transparency.'),
   ('The availability of digital platforms', 'Kim and Wargo, 2025).'), ('Collaboration among schools, universities', 'Wollscheid et al., 2024).'),
   ('Furthermore, external support systems', 'Tyson and Sauers, 2021).'), ('Leadership practice is a part of', 'effective implementation.')]),
]
FW = 'Framework structure and dimensions'
items, ev = [], []
def pg(p1, p2):
    return f'p.{PP(p1)}' if p1 == p2 else f'p.{PP(p1)}-{PP(p2)}'
for n, (level, name, end, trow, sec, gloss, flag, sents) in enumerate(I, 1):
    iid = f'{FID}-{n:03d}'
    desc, p1, p2 = D.cut(name + ',', end, after=FW)
    assert desc.startswith(name + ','), desc
    num = [x for x in I if x[0] == level].index(I[n - 1]) + 1
    t2 = T2[trow]
    notes = []
    if flag:
        notes.append(flag)
    notes.append(f'name_orig and desc_orig are the list entry in "Framework structure and dimensions"; the same dimension is named "{t2["theme"]}" in Table 2 (p.127) and "{SEC[sec][4:]}" in the subsection heading (correspondence inferred by Claude from the wording; the article does not print a mapping of the three sets of names)')
    if n == 4:
        notes.append('evidence e04 and e07: the citation "Göçen and Döğer" is garbled in the PDF text layer and was restored from the page image')
    if n == 6:
        notes.append('evidence e03: the citation "Holmström" is garbled in the PDF text layer and was restored from the page image')
    if n == 7:
        notes.append('evidence e07: the citation "Holmström" is garbled in the PDF text layer and was restored from the page image')
    items.append(dict(item_id=iid, framework_id=FID, parent_path=level, name_orig=name, desc_orig=desc, lang='en',
                      locator=f'{pg(p1, p2)} (PDF p.{p1}{"" if p1 == p2 else "-" + str(p2)}), section "Framework structure and dimensions", {level.lower()}, entry ({num})',
                      ksa_source='', name_en=name, gloss_en=gloss, gloss_by=GLOSS_BY, occupation='4', note='; '.join(notes)))
    rows = [(t2['desc'], f'p.127 (PDF p.4), Table 2, row "{t2["theme"]}", column "Description"'),
            (t2['focus'], f'p.127 (PDF p.4), Table 2, row "{t2["theme"]}", column "Key focus"')]
    nxt = SEC[sec + 1] if sec + 1 < len(SEC) else 'A multi-level framework for leadership capacity building'
    lim = D.find(nxt)
    for s, e in sents:
        txt, q1, q2 = D.cut(s, e, after=SEC[sec])
        assert D.find(s, after=SEC[sec]) < lim, s
        rows.append((txt, f'{pg(q1, q2)}, section "Emerging dimensions", subsection "{SEC[sec]}"'))
    for m, (txt, loc) in enumerate(rows, 1):
        ev.append(dict(evidence_id=f'{iid}-e{m:02d}', framework_id=FID, item_id=iid, ksa='', text_orig=txt, lang='en', locator=loc))
U = [('Three interconnected levels are identified', 'policy environment.', 'the three levels'),
     ('At the individual level, leadership capacity is shaped by:', None, 'lead-in to the individual-level dimensions'),
     ('At the organizational level, leadership is enacted through:', None, 'lead-in to the organizational-level dimensions'),
     ('At the systemic level, leadership is guided by:', None, 'lead-in to the systemic-level dimension')]
unl = []
for m, (s, e, what) in enumerate(U, 1):
    txt, p1, p2 = D.cut(s, e)
    sec = 'Framework overview' if m == 1 else 'Framework structure and dimensions'
    unl.append(dict(evidence_id=f'{FID}-u{m:03d}', framework_id=FID, item_id='', ksa='', text_orig=txt, lang='en',
                    locator=f'{pg(p1, p2)}, section "{sec}", {what}'))
nt2 = 14
counts = [
 dict(framework_id=FID, level='levels', stated='3', stated_where='abstract p.124; p.131 ("seven dimensions across three levels")', extracted='3',
      explanation='Used as parent_path: individual (3 dimensions), organizational (3), systemic (1).'),
 dict(framework_id=FID, level='items', stated='7', stated_where='abstract p.124; p.126; p.131 ("The proposed framework consists of seven dimensions across three levels")', extracted=str(len(items)), explanation=''),
 dict(framework_id=FID, level='evidence', stated='', stated_where='not stated', extracted=str(len(ev)),
      explanation=f'{nt2} cells of Table 2 (columns "Description" and "Key focus" for each of the 7 dimensions; the column "Representative studies" holds citations only and was not taken) plus {len(ev) - nt2} sentences from the dimension\'s own subsection under "Emerging dimensions" (pp.128-131). Sentences were chosen by Claude: those that say what the dimension consists of or what leaders, schools or systems do or need; sentences that only report the state of the literature, readiness gaps or concerns were not taken.'),
 dict(framework_id=FID, level='unlinked evidence', stated='', stated_where='p.131-132', extracted=str(len(unl)),
      explanation='The sentence defining the three levels and the three lead-in lines of the level lists (parent level), kept in IJEM26.unlinked-evidence.csv because they describe a level, not one dimension.'),
]
write(f'{EX}/{FID}.items.csv', ITEM_COLS, items)
write(f'{EX}/{FID}.evidence.csv', EV_COLS, ev)
write(f'{EX}/{FID}.unlinked-evidence.csv', EV_COLS, unl)
write(f'{EX}/{FID}.counts.csv', CNT_COLS, counts)
print('joins:', sorted(set(D.joins)))
bad = [e['evidence_id'] for e in ev if len(e['text_orig']) >= 330 or '\u20ac' in e['text_orig'] or '\ufffd' in e['text_orig']]
if bad:
    raise SystemExit('suspicious cells: ' + ', '.join(bad))
for i in items: print(i['item_id'], '|', i['parent_path'], '|', i['name_orig'], '|', i['desc_orig'], '||', i['locator'])
for e in ev: print(e['evidence_id'], '|', e['text_orig'][:400], '||', e['locator'][:22])
for u in unl: print(u['evidence_id'], '|', u['text_orig'], '||', u['locator'])
