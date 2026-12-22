#!/usr/bin/env python3
"""ZOU25 extraction (rule L3: competencies as items, each level descriptor as an evidence row).
Table cells are rebuilt from pdftotext -bbox-layout blocks (the four tables are printed rotated, one block per cell);
descriptions are sliced from the reading-order text between heading markers. Run from project root with python3 -I."""
import csv, re, subprocess, html, glob

FID = 'ZOU25'
PDF = glob.glob('NavigatingtheFuture-*.pdf')[0]
OUT = 'research/ai-educator/extract'
GLOSS_BY = 'claude-fable-5-2 (in session)'
ITEM_COLS = ['item_id', 'framework_id', 'parent_path', 'name_orig', 'desc_orig', 'lang', 'locator',
             'ksa_source', 'name_en', 'gloss_en', 'gloss_by', 'occupation', 'note']
EV_COLS = ['evidence_id', 'framework_id', 'item_id', 'ksa', 'text_orig', 'lang', 'locator']
CNT_COLS = ['framework_id', 'level', 'stated', 'stated_where', 'extracted', 'explanation']
SHY = '­'
LEVELS = ['Awareness (A1)', 'Exploration (A2)', 'Integration (B1)', 'Expertise (B2)', 'Leadership (C1)', 'Innovation (C2)']

def blocks(page):
    x = subprocess.run(['pdftotext', '-bbox-layout', '-f', str(page), '-l', str(page), PDF, '-'], capture_output=True, text=True, check=True).stdout
    out = []
    for bm in re.finditer(r'<block xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</block>', x, re.S):
        lines = []
        for lm in re.finditer(r'<line [^>]*>(.*?)</line>', bm.group(5), re.S):
            lines.append(' '.join(html.unescape(w) for w in re.findall(r'<word [^>]*>(.*?)</word>', lm.group(1))))
        out.append({'x0': float(bm.group(1)), 'y0': float(bm.group(2)), 'x1': float(bm.group(3)), 'y1': float(bm.group(4)), 'lines': lines})
    return out

def join_cell(lines):
    """Join wrapped lines of one table cell. In this PDF a true hyphen is printed as '-' + soft hyphen;
    a line ending in that pair continues the same word. No cell line ends in a bare '-'."""
    out = ''
    for ln in lines:
        ln = ln.strip()
        assert not ln.endswith('-'), ln
        if not out:
            out = ln
        elif out.endswith('-' + SHY):
            out += ln
        else:
            out += ' ' + ln
    return re.sub(r'\s+', ' ', out.replace(SHY, '')).strip()

def table(page):
    bl = [b for b in blocks(page) if b['x0'] < 570 and b['y0'] < 740]          # drop licence strip and page furniture
    cap = [b for b in bl if b['lines'][0].startswith('TABLE')]
    assert len(cap) == 1
    caption = re.sub(r'[\s ]+', ' ', cap[0]['lines'][0].replace(SHY, '')).strip()
    bl = [b for b in bl if b is not cap[0]]
    heads = {}
    for b in bl:
        t = join_cell(b['lines'])
        if t in LEVELS:
            heads[t] = b
    assert len(heads) == 6, heads.keys()
    hx1 = max(b['x1'] for b in heads.values())
    comp_hdr = [b for b in bl if join_cell(b['lines']) == 'Competency']
    assert len(comp_hdr) == 1
    rest = [b for b in bl if b not in heads.values() and b is not comp_hdr[0]]
    names = sorted([b for b in rest if b['y0'] > 630], key=lambda b: b['x0'])   # competency column (page is rotated: x = row, y = column)
    cells = [b for b in rest if b['y0'] <= 630]
    assert len(cells) == 6 * len(names), (page, len(cells), len(names))
    grid = {}
    for b in cells:
        row = min(range(len(names)), key=lambda i: abs(names[i]['x0'] - b['x0']))
        assert abs(names[row]['x0'] - b['x0']) < 3, (b, names[row])
        yc = (b['y0'] + b['y1']) / 2
        lev = min(LEVELS, key=lambda L: abs((heads[L]['y0'] + heads[L]['y1']) / 2 - yc))
        assert abs((heads[lev]['y0'] + heads[lev]['y1']) / 2 - yc) < 25, (b, lev)
        assert (row, lev) not in grid
        grid[(row, lev)] = join_cell(b['lines'])
    return caption, [join_cell(n['lines']) for n in names], grid

def page_lines(page):
    t = subprocess.run(['pdftotext', '-f', str(page), '-l', str(page), PDF, '-'], capture_output=True, text=True, check=True).stdout
    return [ln.replace(SHY, '').strip() for ln in t.replace('\f', '').split('\n')]

PL = {p: page_lines(p) for p in (6, 7, 9, 11)}

def seg(page, start, end, start_incl=False):
    """Lines of `page` after the line equal to / starting with `start` (inclusive if start_incl) up to the line starting with `end` (exclusive; None = end of page)."""
    L = PL[page]
    si = [i for i, ln in enumerate(L) if (ln.startswith(start) if start_incl else ln == start)]
    assert len(si) == 1, (page, start, si)
    a = si[0] if start_incl else si[0] + 1
    if end is None:
        b = len(L)
    else:
        ei = [i for i, ln in enumerate(L) if ln.startswith(end) and i > a]
        assert len(ei) >= 1, (page, end)
        b = ei[0]
    out = [ln for ln in L[a:b] if ln]
    for ln in out:
        assert not ln.endswith('-'), ln
    return out

FOOT = {6: 'European Journal of Education, 2025', 7: '7 of 16', 9: '9 of 16', 11: '11 of 16'}
# (area no., table page, competency no., name, name/description separator, [segments])
SPEC = [
 ('1.1', 'Creating AI-generated digital resources', ':', [(6, '1.1.', '1.2.', False)], 'p. 6'),
 ('1.2', 'Selecting AI-generated digital resources', ':', [(6, '1.2.', '1.3.', False)], 'p. 6'),
 ('1.3', 'Modifying AI-generated digital resources', ':', [(6, '1.3.', '1.4.', False)], 'p. 6'),
 ('1.4', 'Managing AI-generated digital resources', ':', [(6, '1.4.', FOOT[6], False), (7, 'ensuring that the resources are accessible to all learners.', None, True)], 'pp. 6-7'),
 ('2.1', 'Teaching with AI tools', ':', [(7, '2.1.', '2.2.', False)], 'p. 7'),
 ('2.2', 'Mentoring with an AI facilitator', ':', [(7, '2.2.', FOOT[7], False), (9, 'identifying and responding to the emotional states of', None, True),
                                                   (9, 'AI mentorship represents a comprehensive application of', 'Table 2 provides a structured framework', True)], 'pp. 7 and 9 (p. 8 is Table 1)'),
 ('3.1', 'Designing and implementing AI-enhanced assessment', '.', [(9, '3.1.', '3.2.', False)], 'p. 9'),
 ('3.2', 'Analysing evidence and providing feedback with AI assistance', '.', [(9, '3.2.', FOOT[9], False), (11, '4. Feedback engagement and responsiveness:', None, True)], 'pp. 9 and 11 (p. 10 is Table 2)'),
 ('4.1', 'Accessibility and inclusion', '.', [(11, '4.1.', '4.2.', False)], 'p. 11'),
 ('4.2', 'Differentiation and personalisation', ':', [(11, '4.2.', '4.3.', False)], 'p. 11'),
 ('4.3', 'Actively engaging learners', ':', [(11, '4.3.', 'Table 4 outlines detailed descriptors', False)], 'p. 11'),
]
AREA = {'1': ('Area 1: GAI-powered digital resources', 8, 'Table 1'), '2': ('Area 2: AI-assisted teaching and learning', 10, 'Table 2'),
        '3': ('Area 3: AI-enhanced assessment', 12, 'Table 3'), '4': ('Area 4: Empowering learners with AI', 13, 'Table 4')}
GLOSS = {
 '1.1': 'Create or co-create accurate and ethical digital teaching resources with generative AI by designing and iteratively refining prompts so that the output fits curriculum requirements, learning objectives and student levels.',
 '1.2': 'Evaluate and select AI-generated resources that are accurate, free from bias, aligned with the curriculum and suited to students\' needs and preferences.',
 '1.3': 'Adapt selected AI-generated resources so that they are accurate, ethical and fit lesson plans, intended learning outcomes and the needs and interests of students.',
 '1.4': 'Organise, protect and share AI-generated digital resources so that they are accessible to all learners and respect data privacy, copyright, open licences and digital ethics.',
 '2.1': 'Integrate AI tools such as intelligent tutoring systems, adaptive platforms and natural language processing into teaching to personalise learning, give immediate feedback and support collaborative and inclusive learning.',
 '2.2': 'Use AI as a mentoring aid to give students personalised guidance, support self-directed learning and respond to both their academic and emotional needs.',
 '3.1': 'Design and carry out assessments that take generative AI into account, such as creative, contextual, authentic, staged and in-class tasks and tasks in which students use and critically analyse generative AI tools.',
 '3.2': 'Use learning analytics, performance prediction tools and AI-generated feedback to understand student performance, target support and help students engage with and act on feedback.',
 '4.1': 'Use AI to create adaptive learning resources and environments that accommodate different learner needs, while attending to ethics and data privacy so that AI does not widen inequalities.',
 '4.2': 'Use AI tools to differentiate and personalise learning so that learners follow pathways suited to their profiles and goals and progress at their own pace.',
 '4.3': 'Select and use AI tools such as chatbots, writing assistants and storytelling platforms to turn passive learning into active practice and guide students to evaluate AI feedback critically.',
}
BASE = ('desc_orig is the full explanatory text printed under the numbered heading (the source gives no one-sentence definition); paragraphs joined with a space. '
        'Six level descriptors are in the evidence rows.')
AREA_NOTE = {
 '1': ' Area name varies: "GAI-powered digital resources" (Section 4.1, Fig. 4, Table 1) and "AI-powered digital resources" (Conclusions, p. 14).',
 '2': ' Area name varies: "AI-assisted teaching and learning" (heading 4.2, Fig. 4, Table 2) and "AI-enhanced teaching and learning" (pp. 5, 6, 14).',
 '3': ' Area name varies: "AI-enhanced assessment" (heading 4.3, Fig. 4, Table 3) and "AI-augmented assessment" (pp. 5, 6, 14).',
 '4': ' The article states 12 competencies but names 11; Area 4 lists three (4.1-4.3). The closing paragraph of Section 4.4 (p. 11) also names "Learners\' digital competence development", which has no heading, description or table row.',
}
ITEM_NOTE = {
 '2.1': ' Description is about what AI tools can do more than about what the educator does.',
 '2.2': ' Description is about what AI mentors can do more than about what the educator does.',
 '3.1': ' Description contains a numbered list of six assessment-design strategies (kept inside desc_orig).',
 '3.2': ' Description contains a numbered list of four sub-topics (kept inside desc_orig); Fig. 4 spells the name "Analyzing".',
 '4.2': ' Examples in the description and descriptors are specific to language teaching; Fig. 4 spells the name "personalization".',
 '4.3': ' Examples in the description and descriptors are specific to language teaching.',
}

tables = {a: table(AREA[a][1]) for a in AREA}
items, ev = [], []
for n, (code, name, sep, segs, dpages) in enumerate(SPEC, 1):
    area = code[0]
    aname, tpage, tname = AREA[area]
    caption, names, grid = tables[area]
    assert aname.split(': ', 1)[1] in caption, (aname, caption)
    row = int(code[2]) - 1
    assert names[row] == name, (names[row], name)
    lines = []
    for s in segs:
        lines += seg(*s)
    text = re.sub(r'\s+', ' ', ' '.join(lines)).strip()
    assert text.startswith(name + sep + ' '), text[:120]
    desc = text[len(name) + 2:].strip()
    iid = f'{FID}-{n:03d}'
    items.append({'item_id': iid, 'framework_id': FID, 'parent_path': aname, 'name_orig': name, 'desc_orig': desc, 'lang': 'en',
                  'locator': f'Section 4.{area}, competency {code}, {dpages}; levels in {tname}, p. {tpage}',
                  'ksa_source': '', 'name_en': name, 'gloss_en': GLOSS[code], 'gloss_by': GLOSS_BY, 'occupation': '2',
                  'note': BASE + AREA_NOTE[area] + ITEM_NOTE.get(code, '')})
    for k, lev in enumerate(LEVELS, 1):
        ev.append({'evidence_id': f'{iid}-e{k:02d}', 'framework_id': FID, 'item_id': iid, 'ksa': '', 'text_orig': grid[(row, lev)], 'lang': 'en',
                   'locator': f'{tname}, p. {tpage}, row "{name}", level {lev}'})

counts = [
 {'framework_id': FID, 'level': 'items', 'stated': '12', 'stated_where': 'Abstract p. 1 ("12 essential pedagogic AI competencies"); Section 4.4 p. 11 ("the 12 focal competencies"); Conclusions p. 14',
  'extracted': str(len(items)),
  'explanation': 'The article names, describes and tabulates only 11 competencies: 4 in Area 1 (1.1-1.4), 2 in Area 2 (2.1-2.2), 2 in Area 3 (3.1-3.2) and 3 in Area 4 (4.1-4.3). Fig. 4 (p. 5), the numbered headings (pp. 6-11) and Tables 1-4 (4 + 2 + 2 + 3 rows) all agree on 11; the per-area statements also agree ("four competencies" p. 6; "two focal competencies" pp. 7 and 9). No twelfth competency is listed anywhere. The closing paragraph on p. 11 names "Learners\' digital competence development" next to the Area 4 competencies, but it has no heading, description or level descriptors, so it was not extracted.'},
 {'framework_id': FID, 'level': 'evidence', 'stated': '', 'stated_where': 'No total printed; the article states six proficiency levels per competency (abstract p. 1; Tables 1-4)',
  'extracted': str(len(ev)),
  'explanation': '11 competencies x 6 level descriptors = 66, every table cell extracted. The expected 72 (12 x 6) is not reached because the source prints only 11 competencies (see items row).'},
 {'framework_id': FID, 'level': 'areas', 'stated': '4', 'stated_where': 'Abstract p. 1 ("four distinct domains"); Section 4 p. 5',
  'extracted': str(len(set(r['parent_path'] for r in items))), 'explanation': 'Held in parent_path, not as item rows.'},
 {'framework_id': FID, 'level': 'proficiency_levels', 'stated': '6', 'stated_where': 'Abstract p. 1 ("six levels of proficiency"); column heads of Tables 1-4',
  'extracted': str(len(set(r['locator'].rsplit('level ', 1)[1] for r in ev))), 'explanation': 'Levels A1-C2 are named in the locator of each evidence row, not as item rows (rule L3: the levels have no separate names per competency).'},
 {'framework_id': FID, 'level': 'foundational_elements', 'stated': '6', 'stated_where': 'Section 4 p. 6 ("the six foundational elements"); Fig. 4 p. 5',
  'extracted': '0', 'explanation': 'Technological Knowledge, AI Literacy, Pedagogical Knowledge, Transversal Competence, Content Knowledge and Digital Competence are presented as knowledge bases that support the four areas, are not counted by the source among its competencies and have no definitions or level descriptors; not extracted, reported for the owner to decide.'},
]

for name, cols, rws in ((f'{OUT}/{FID}.items.csv', ITEM_COLS, items), (f'{OUT}/{FID}.evidence.csv', EV_COLS, ev),
                        (f'{OUT}/{FID}.counts.csv', CNT_COLS, counts)):
    with open(name, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rws)
    print('wrote', name, len(rws))
for r in items:
    print('\n' + r['item_id'], '|', r['parent_path'], '|', r['name_orig'], '|', r['locator'], '| len', len(r['desc_orig']))
    print('   ', r['desc_orig'])
for r in ev:
    print(r['evidence_id'], '|', r['locator'].split(', level ')[1], '|', r['text_orig'])
