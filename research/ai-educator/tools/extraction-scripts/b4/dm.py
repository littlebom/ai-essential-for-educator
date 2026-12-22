import sys, glob, re
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/b4')
from lib import *
FID = 'DEMATTHEWS26'
PDF = glob.glob(ROOT + '/dematthews-et-al-2026-*.pdf')[0]
# body: single column, running head (y<48) cropped away
D = Doc(PDF, pages=[page_texts(PDF, first=n, crop=(30, 48, 425, 592))[0] for n in range(1, 19)],
        soft=['cap-acity', 'collabor-ate', 'eth-ical', 'priori-tizing'])
def col(x, w, x8, w8):
    a = page_texts(PDF, first=7, crop=(x, 95, w, 560))[0].replace('(continued)', '')
    b = page_texts(PDF, first=8, crop=(x8, 95, w8, 140))[0]
    return Doc(PDF, pages=[a, b], first_page=7)
DOMC, BRIEF, SUB = col(40, 105, 34, 103), col(145, 155, 139, 153), col(300, 185, 294, 190)
dom_txt, brief_txt, sub_txt = DOMC._plain().strip(), BRIEF._plain().strip(), SUB._plain().strip()
doms = re.split(r' (?=D[2-6] )', dom_txt)
assert len(doms) == 6, doms
briefs = ['Principal leadership ' + x.strip() for x in brief_txt.split('Principal leadership ') if x.strip()]
assert len(briefs) == 6, briefs
STARTS = ['Audit tools', 'Co-develop a shared', 'Align AI-supported', 'Model ongoing learning', 'Use AI to monitor', 'Automate routine tasks']
cuts = [sub_txt.index(s) for s in STARTS] + [len(sub_txt)]
assert cuts == sorted(cuts) and cuts[0] == 0
cells = [sub_txt[cuts[i]:cuts[i + 1]].strip() for i in range(6)]
subs = []
for cell in cells:
    assert cell.endswith('.'), cell
    subs.append([x.strip() for x in cell[:-1].split(';')])
print('Table 1 sub-practices per domain:', [len(s) for s in subs], sum(len(s) for s in subs))
LEAD = ['To foster ethical AI integration, principals need to be prepared to:',
        'To lead successful AI planning and visioning, principals should be prepared to:',
        'To foster curriculum and instructional innovation, principals need to be prepared to:',
        'To foster professional development and capacity building, principals need to be prepared to:',
        'To engage in data-informed and evidence-based decision-making, principals should:',
        'To enhance operational efficiency and engage in administrative transformation, school leaders should:']
HEADS = ['Domain 1: ethical artificial intelligence use', 'Domain 2: strategic planning and visioning for artificial intelligence integration',
         'Domain 3: curriculum and instructional innovation', 'Domain 4: professional development and capacity building',
         'Domain 5: data-informed and evidence-based decision-making', 'Domain 6: operational efficiency and administrative transformation']
# body bullets: (start anchor, end anchor); order as printed
B = [
 [('Audit tools for bias', 'and fairness'), ('Protect student data', 'and privacy'), ('Confer with district IT', 'acceptable use policies'),
  ('Ensure transparency in AI', 'decision-making models'), ('Involve diverse stakeholders in tool', 'and refinement'),
  ('Promote inclusive practices, particularly', 'marginalized groups'), ('Establish clear policies', 'professional integrity')],
 [('Collaboratively develop', 'community values'), ('Create strategic plans', 'plans and strategies'), ('Continuously engage stakeholders', 'AI policies'),
  ('Foster a culture of innovation', 'continuous improvement'), ('Monitor and adapt AI usage', 'emerging innovations.')],
 [('Align AI-supported instructional', 'school goals'), ('Regularly evaluate AI tools', 'data privacy'), ('Provide professional development and coaching', 'AI integration'),
  ('Promote student-centered learning', 'generative AI tools.')],
 [('Model curiosity', 'ethical topics'), ('Provide targeted training', 'instructional applications'), ('Foster collaborative learning environments', 'and reflection'),
  ('Leverage AI-powered coaching', 'building efforts'), ('Identify and leverage external partners', 'professional development.')],
 [('Use AI tools to monitor', 'data systems'), ('Apply human judgment', 'analysis and insights'), ('Align data use', 'goals and values'),
  ('Invite stakeholders in', 'processes.')],
 [('Automate routine tasks such as', 'basic communications'), ('Utilize AI tools to support', 'resource allocations'), ('Monitor AI tools for accuracy', 'and fairness'),
  ('Align operational AI tools', 'privacy standards.')],
]
# which body bullet corresponds to each Table 1 sub-practice (1-based), per domain; None = body-only bullet becomes an item of its own
MAP = [[1, 2, 4, 5, 6, 7], [1, 2, 3, 4, 5], [1, 2, 3, 4], [1, 2, 3, 4, 5], [1, 2, 3, 4], [1, 2, 3, 4]]
G = [
 ['Audits the AI tools used in the school to detect bias and check that they treat students and staff fairly.',
  'Protects student data and privacy when AI tools are used.',
  'Consults the district IT office about acceptable-use policies for AI tools.',
  'Ensures that the models by which AI tools reach decisions are transparent to those affected.',
  'Involves diverse stakeholders in selecting, designing and refining AI tools.',
  'Promotes inclusive AI practices, particularly for historically marginalised groups.',
  'Establishes clear policies on academic and professional integrity in the use of AI.'],
 ['Develops with others a shared vision for AI integration that matches the school vision, district goals and community values.',
  'Creates strategic plans that align AI tools with the school\'s improvement plans and strategies.',
  'Engages stakeholders continuously in co-designing, evaluating and refining AI use and AI policies.',
  'Fosters a school culture of innovation, experimentation and continuous improvement.',
  'Monitors AI use and adapts it in response to feedback, changing needs and new innovations.'],
 ['Aligns AI-supported instructional platforms and practices with state, district and school goals.',
  'Evaluates AI tools regularly for pedagogical soundness, instructional relevance, algorithmic bias and data privacy.',
  'Provides professional development and coaching on ethical and instructionally effective use of AI.',
  'Promotes student-centred learning that makes good use of adaptive and generative AI tools.'],
 ['Models curiosity and ongoing learning about AI tools, practices and ethics.',
  'Provides targeted training for staff on ethical AI use, data literacy and instructional applications of AI.',
  'Fosters collaborative learning in which staff experiment with AI, evaluate it and reflect on it.',
  'Uses AI-powered coaching and professional development platforms to personalise capacity building.',
  'Identifies external partners and works with them to support professional development on AI.'],
 ['Uses AI tools to monitor the key performance indicators in strategic plans and data systems.',
  'Applies human judgment to all AI-generated data analyses and insights.',
  'Aligns the use of data with the goals and values of the state, district, school and community.',
  'Invites stakeholders to take part in data-informed decision-making.'],
 ['Automates routine administrative tasks such as scheduling, attendance reporting and basic communications with AI.',
  'Uses AI tools to support compliance tracking, budgeting and resource allocation.',
  'Monitors the AI tools used in school operations for accuracy and fairness.',
  'Aligns operational AI tools with school improvement goals, district priorities and data privacy standards.'],
]
DIFF = {  # content differences between Table 1 wording and the body list, checked by reading both
 (0, 4): 'body list adds "tool" ("tool selection, design, and refinement")',
 (0, 5): 'body list adds "particularly" ("Promote inclusive practices, particularly for historically marginalized groups")',
 (1, 3): 'Table 1 prints "policy refinement", body list "refinement processes for AI usage and AI policies"',
 (1, 1): 'body list reads "Collaboratively develop a shared AI integration vision aligned with the school vision, district goals, and community values"',
 (1, 2): 'body list reads "Create strategic plans for AI integration and alignment of AI tools with school improvement plans and strategies"',
 (1, 5): 'Table 1 prints "new innovations", body list "emerging innovations"',
 (2, 2): 'body list adds "Regularly" and names "pedagogical soundness, instructional relevance, algorithmic bias"',
 (2, 4): 'body list reads "that utilizes best practices in adaptive and generative AI tools"',
 (3, 1): 'Table 1 prints "ongoing learning", body list "curiosity and continuous learning"',
 (3, 3): 'body list adds "evaluation" ("AI experimentation, evaluation, and reflection")',
 (4, 2): 'body list reads "all AI-generated data analysis and insights"',
 (4, 3): 'Table 1 prints "community values", body list "community goals and values"',
 (5, 4): 'body list adds "and data privacy standards"; Table 1 prints "operational tools", body list "operational AI tools"',
}
items, ev = [], []
per_dom = []
for d in range(6):
    dom = doms[d].strip()
    bul = []
    for s, e in B[d]:
        txt, p1, p2 = D.cut(s, e, after=LEAD[d]); bul.append((txt, p1, p2))
    order = []   # (kind, table index or None, bullet index)
    used = {b: t for t, b in enumerate(MAP[d], 1)}
    for b in range(1, len(B[d]) + 1):
        order.append((used.get(b), b))
    per_dom.append((dom, len(subs[d]), len(B[d])))
    for t, b in order:
        iid = f'{FID}-{len(items) + 1:03d}'
        btxt, p1, p2 = bul[b - 1]
        pp = f'p.{p1}' if p1 == p2 else f'p.{p1}-{p2}'
        bloc = f'{pp}, section "{HEADS[d]}", bulleted list after "{LEAD[d]}", bullet {b} of {len(B[d])}'
        if t:
            name = subs[d][t - 1]
            loc = f'p.{"7-8" if (d, t) == (4, 3) else "8" if d == 5 or (d, t) == (4, 4) else "7"}, Table 1, row {dom[:2]}, column "Sub-practices", entry {t} of {len(subs[d])}'
            note = 'name_orig is the Table 1 entry as printed (semicolon-separated list; separators and the final full stop are not part of the name); the body list prints the same practice in fuller wording (evidence e01)'
            if (d, t) in DIFF:
                note += '; wording differs: ' + DIFF[(d, t)]
            ev.append(dict(evidence_id=f'{iid}-e01', framework_id=FID, item_id=iid, ksa='', text_orig=btxt, lang='en', locator=bloc))
        else:
            name = btxt
            loc = bloc
            note = 'Printed only in the body list of Domain 1 (p.6); Table 1 has no matching sub-practice, so this practice is outside the 28 entries of Table 1. Kept as an item under rule L5 for the owner to rule; no evidence row because the name is the body-list wording itself'
        items.append(dict(item_id=iid, framework_id=FID, parent_path=dom, name_orig=name, desc_orig='', lang='en', locator=loc, ksa_source='',
                          name_en=name, gloss_en=G[d][b - 1], gloss_by=GLOSS_BY, occupation='4', note=note))
unl = []
for d in range(6):
    unl.append(dict(evidence_id=f'{FID}-u{d + 1:03d}', framework_id=FID, item_id='', ksa='', text_orig=briefs[d], lang='en',
                    locator=f'p.{"7" if d < 4 else "7-8" if d == 4 else "8"}, Table 1, row "{doms[d].strip()}", column "Brief description"'))
t1 = sum(len(s) for s in subs)
counts = [
 dict(framework_id=FID, level='domains', stated='6', stated_where='title and abstract p.1 ("six AI Leadership Domains"); Table 1 pp.7-8', extracted='6',
      explanation='Used as parent_path; names as printed in Table 1 column "Domain".'),
 dict(framework_id=FID, level='items', stated='', stated_where='no total of sub-practices is printed anywhere in the article', extracted=str(len(items)),
      explanation=f'Table 1 prints {t1} sub-practices (' + ', '.join(f'{x[0][:2]}: {x[1]}' for x in per_dom) + f'); the body lists print {sum(x[2] for x in per_dom)} (' + ', '.join(f'{x[0][:2]}: {x[2]}' for x in per_dom) + '). Items = the 28 Table 1 entries plus 1 practice printed only in the Domain 1 body list ("Confer with district IT about acceptable use policies", p.6), kept and flagged in note.'),
 dict(framework_id=FID, level='sub-practices in Table 1', stated='', stated_where='Table 1 pp.7-8 (counted, not stated)', extracted=str(t1),
      explanation='Counted by splitting each "Sub-practices" cell at its semicolons.'),
 dict(framework_id=FID, level='evidence', stated='', stated_where='not stated', extracted=str(len(ev)),
      explanation='One row per Table 1 item: the corresponding bullet of the body list of the same domain (fuller wording of the same practice). Narrative paragraphs of the domain sections were not split into evidence because their sentences are not attributable to one sub-practice.'),
 dict(framework_id=FID, level='unlinked evidence', stated='6', stated_where='six domains are stated (p.1); Table 1 pp.7-8 prints one "Brief description" per domain', extracted=str(len(unl)),
      explanation='The six domain definitions, kept in DEMATTHEWS26.unlinked-evidence.csv because they define a domain, not one item.'),
 dict(framework_id=FID, level='Table 2 (PSEL crosswalk)', stated='', stated_where='Table 2 pp.13-14', extracted='0',
      explanation='Not extracted (owner instruction). Table 2 maps the 10 PSEL standards to the domains and lists "Relevant sub-practices" in reworded, abbreviated form; some entries there have no counterpart in Table 1 (for example "Embed AI strategically in SIP cycles", "build capacity to appraise emerging AI/ed-tech", "co-set AI norms with stakeholders to protect relationships").'),
]
write(f'{EX}/{FID}.items.csv', ITEM_COLS, items)
write(f'{EX}/{FID}.evidence.csv', EV_COLS, ev)
write(f'{EX}/{FID}.unlinked-evidence.csv', EV_COLS, unl)
write(f'{EX}/{FID}.counts.csv', CNT_COLS, counts)
print('table joins:', sorted(set(DOMC.joins + BRIEF.joins + SUB.joins)))
for row in items + ev + unl:
    for k in ('name_orig', 'desc_orig', 'text_orig'):
        for w in set(D.joins):
            if row.get(k) and w in row[k].lower():
                print('JOIN IN CELL', row.get('item_id') or row.get('evidence_id'), k, w)
print(doms)
for i in items: print(i['item_id'], '|', i['parent_path'][:2], '|', i['name_orig'], '||', i['locator'][:40])
for e in ev: print(e['evidence_id'], '|', e['text_orig'], '||', e['locator'][:8])
for u in unl: print(u['evidence_id'], '|', u['text_orig'], '||', u['locator'])
t = D._plain()
print('occurrences of "sub-practice":', [t[max(0,m.start()-60):m.end()+40] for m in re.finditer('sub-practice', t, flags=re.I)][:12])
