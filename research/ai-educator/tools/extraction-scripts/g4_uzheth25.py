import sys, re, html, collections
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts')
from g4_lib import *

FID = 'UZHETH25'
DEBUG = '--debug' in sys.argv
# words with coordinates for PDF pages 4-8 (pdftotext -bbox -f 4 -l 8)
src = open(f'{TXT}/UZHETH25.bbox.html', encoding='utf-8').read()
pages = []
for pm in re.finditer(r'<page [^>]*>(.*?)</page>', src, re.S):
    ws = []
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', pm.group(1)):
        ws.append((float(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4)), html.unescape(m.group(5))))
    pages.append(ws)
assert len(pages) == 5
PAGE0 = 4
LEVELS = ['Acquire', 'Deepen', 'Create']
KSA = {'Knowledge': 'K', 'Skills': 'S', 'Attitude': 'A'}

def col_of(x):
    if x < 110: return 'label'
    if x < 240: return 0
    if x < 382: return 1
    return 2

if DEBUG:
    c = collections.Counter()
    for ws in pages:
        for w in ws:
            if 100 < w[1] < 790:
                c[round(w[0])] += 1
    print(sorted(c.items()))

# walk the pages top to bottom and build cells[(sub, ksa_row, level)] = list of (page, y, x, word)
cells = collections.defaultdict(list)
subs = []          # (code, title, page)
cur_sub, cur_row, in_table = None, None, False
for pi, ws in enumerate(pages):
    page = PAGE0 + pi
    # group into lines by y
    ws = [w for w in ws if 70 < w[1] < 790]          # drop running header and footer
    lines = collections.defaultdict(list)
    for w in ws:
        lines[round(w[1] / 2)].append(w)
    ykeys = sorted(lines)
    # merge near-identical y keys
    merged = []
    for k in ykeys:
        if merged and k - merged[-1][0] <= 1:
            merged[-1][1].extend(lines[k])
        else:
            merged.append([k, list(lines[k])])
    for k, lw in merged:
        lw.sort()
        text = ' '.join(w[4] for w in lw)
        first = lw[0]
        if first[4] == 'Sub-competence' and first[0] < 70:
            m = re.match(r'Sub-competence ([ABC]-\d): (.*)$', text)
            assert m, text
            cur_sub = m.group(1); title = m.group(2)
            subs.append((cur_sub, title, page)); cur_row = None; in_table = False
            continue
        if text.strip() == 'Acquire Deepen Create':
            in_table = True; continue
        if first[0] < 70 and first[4] in ('Competence', 'References', 'Objective:', 'Teaching', 'Using', 'Designing', 'Understanding') and col_of(first[0]) == 'label' and first[4] not in ('Knowle', 'Skills', 'Attitude', 'dge'):
            # heading or paragraph at the left margin outside the table (x about 62.6)
            if first[0] < 66:
                in_table = False; cur_row = None
                continue
        if first[0] < 66:      # any other left-margin text line = outside a table
            in_table = False; cur_row = None
            continue
        if not in_table and cur_row is None and cur_sub is None:
            continue
        for w in lw:
            c = col_of(w[0])
            if c == 'label':
                if w[4] == 'Knowle': cur_row = 'Knowledge'
                elif w[4] == 'dge': pass
                elif w[4] in ('Skills', 'Attitude'): cur_row = w[4]
                else: raise SystemExit(f'unexpected label word {w} on page {page}')
            else:
                assert cur_sub and cur_row, (page, w)
                cells[(cur_sub, cur_row, c)].append((page, w[1], w[0], w[4]))

def cell_text(words):
    # reading order: page, line (y), x ; rebuild lines to handle line-end hyphens
    words = sorted(words, key=lambda w: (w[0], round(w[1] / 2), w[2]))
    out, last = '', None
    for p, y, x, t in words:
        key = (p, round(y / 2))
        if last is None:
            out = t
        elif key != last and out.endswith('-'):
            out += t                      # real hyphen at a line end (document has no automatic hyphenation)
        else:
            out += ' ' + t
        last = key
    return out

def sentences(text):
    parts = re.split(r'(?<=\.)\s+(?=[A-Z])', text)
    return [p.strip() for p in parts if p.strip()]

AREAS = {
    'A': 'Competence Area A: Understanding AI and its Applications',
    'B': 'Competence Area B: Designing AI-Supported Teaching and Learning Processes',
    'C': 'Competence Area C: Using AI Ethically and Responsibly',
}
plain = flatten(read_text('UZHETH25.plain.txt'), drop_line=r'^AI Competence Framework for Teaching Staff$|^AI Competence Hub$|^Page \d / 9$', keep_hyphen_always=True)
OBJ = {
    'A': grab(plain, 'Teaching staff acquire a solid understanding', 'within real-world application contexts.'),
    'B': grab(plain, 'Teaching staff develop comprehensive knowledge', 'continuously enhance the quality of teaching.'),
    'C': grab(plain, 'Teaching staff develop a deep understanding of ethical', 'dissemination of best practices.'),
}
OBJ_PAGE = {'A': 4, 'B': 5, 'C': 7}
GLOSS = {
    'A-1': 'Understands what AI is and how AI models work and are trained, recognises and compares AI technologies, and critically analyses their potentials, limitations and risks for higher education.',
    'A-2': "Knows where AI is applied across disciplines and education, selects, applies and validates AI tools relevant to one's own teaching and research, and adapts or develops applications for specific problems.",
    'B-1': 'Uses AI tools to plan and prepare teaching and to create and adapt materials, integrating them systematically into planning and developing new AI-supported planning approaches while reflecting on instructional quality.',
    'B-2': 'Uses AI to personalise and differentiate teaching for diverse student needs, evaluates how well AI tools personalise learning content, and adapts strategies to the results.',
    'B-3': 'Uses AI tools to increase interaction and activate students, integrating interactive AI elements into courses and designing AI-supported activities that promote active learning and critical thinking.',
    'B-4': 'Uses AI tools to design, conduct and evaluate assessments, considers what AI means for existing assessment formats, and adapts assessment strategies to new conditions.',
    'C-1': "Knows ethical principles, challenges and legal frameworks for AI, applies them in one's own practice, and develops and promotes strategies and standards for the ethical use of AI.",
    'C-2': 'Knows data protection and security requirements and risks in the use of AI, applies protective measures in practice, and implements and promotes high standards of privacy-compliant and secure AI use.',
}

assert [s[0] for s in subs] == ['A-1', 'A-2', 'B-1', 'B-2', 'B-3', 'B-4', 'C-1', 'C-2'], subs
items, ev = [], []
ncell = 0
for n, (code, title, page) in enumerate(subs, 1):
    iid = f'{FID}-{n:03d}'
    note = ''
    if code == 'C-1':
        assert title.endswith('AI 2'), title
        title = title[:-2]
        note = 'The heading on p.7 carries a footnote marker "2" but no footnote 2 is printed in the document (the only footnote is 1 on p.1). '
    name = f'{code}: {title}'
    assert name in plain, name
    cellpages = sorted({w[0] for (s, r, c), ws in cells.items() if s == code for w in ws})
    area = code[0]
    note += (f'No definition is printed for the sub-competence itself. The area objective (p.{OBJ_PAGE[area]}), shared by all sub-competences of area {area}, reads: "{OBJ[area]}" '
             'The source tags every cell as Knowledge, Skills or Attitude; the three levels follow the UNESCO teacher framework.')
    items.append(dict(item_id=iid, framework_id=FID, parent_path=AREAS[area], name_orig=name, desc_orig='', lang='en',
                      locator=f'overview p.4; table "Sub-competence {code}" p.' + '-'.join(str(p) for p in (cellpages[0], cellpages[-1]) if True).replace(f'{cellpages[0]}-{cellpages[0]}', str(cellpages[0])),
                      ksa_source='mixed', name_en=name, gloss_en=GLOSS[code], gloss_by=GLOSS_BY, occupation='5', note=note.strip()))
    k = 0
    for row in ('Knowledge', 'Skills', 'Attitude'):
        for ci, level in enumerate(LEVELS):
            ws = cells[(code, row, ci)]
            assert ws, (code, row, level)
            ncell += 1
            text = cell_text(ws)
            assert text.endswith('.'), (code, row, level, text)
            ss = sentences(text)
            pgs = sorted({w[0] for w in ws})
            ptxt = 'p.' + '-'.join(str(p) for p in pgs)
            for si, s in enumerate(ss, 1):
                k += 1
                ev.append(dict(evidence_id=f'{iid}-e{k:02d}', framework_id=FID, item_id=iid, ksa=KSA[row], text_orig=s, lang='en',
                               locator=f'{ptxt}, table "Sub-competence {code}", level {level}, row {row}, sentence {si} of {len(ss)}'))

for it in items:
    print(it['item_id'], '|', it['name_orig'], '|', it['locator'])
for r in ev:
    print(r['evidence_id'], r['ksa'], '|', r['text_orig'], '|', r['locator'])
print('cells', ncell, 'evidence', len(ev))

per_level = collections.Counter(re.search(r'level (\w+)', r['locator']).group(1) for r in ev)
per_ksa = collections.Counter(r['ksa'] for r in ev)
counts = [
    dict(framework_id=FID, level='items', stated='', stated_where='p.4 "Overview of Competence Areas" lists 8 sub-competences (A-1, A-2, B-1 to B-4, C-1, C-2); the document prints no total', extracted=str(len(items)),
         explanation='Rule L3, first case: the level cells have no names of their own, so the items are the 8 sub-competences.'),
    dict(framework_id=FID, level='evidence', stated='', stated_where='tables pp.4-8', extracted=str(len(ev)),
         explanation=f'One row per sentence in each cell (the source separates the statements inside a cell with full stops, not bullets). Cells: 8 sub-competences x 3 KSA rows x 3 levels = {ncell}, all filled. Rows per level: ' + ', '.join(f'{l} {per_level[l]}' for l in LEVELS) + '; per KSA tag: ' + ', '.join(f'{k} {per_ksa[k]}' for k in 'KSA') + '.'),
    dict(framework_id=FID, level='competence areas', stated='', stated_where='p.4 overview lists areas A, B, C; no total printed', extracted='3', explanation='Kept as parent_path, not as items. Each area has an "Objective" paragraph, which is copied into the note of its items, not into evidence.'),
    dict(framework_id=FID, level='development levels', stated='3', stated_where='p.2 "three progressive levels: Acquire, Deepen, and Create"', extracted='3', explanation='Levels are recorded in the evidence locator.'),
    dict(framework_id=FID, level='cells (sub-competence x KSA row x level)', stated='', stated_where='tables pp.4-8', extracted=str(ncell), explanation='The register describes the source as 8 x 3 levels = 24 cells; each level column is in fact divided into Knowledge, Skills and Attitude rows, giving 72 cells. Cells are not items.'),
]
write(FID, items, ev, counts)
