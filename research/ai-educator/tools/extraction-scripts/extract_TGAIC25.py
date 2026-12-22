#!/usr/bin/env python3
"""TGAIC25 extraction (rule L2; only statements actually printed). Run from project root with python3 -I.
Table 1 cells are rebuilt from pdftotext -bbox-layout word boxes (columns by x, rows by y);
quoted statements in Section 4.4 are sliced from the reading-order text."""
import csv, re, subprocess, html, collections

FID = 'TGAIC25'
PDF = 's10639-025-13684-5.pdf'
OUT = 'research/ai-educator/extract'
GLOSS_BY = 'claude-fable-5-2 (in session)'
ITEM_COLS = ['item_id', 'framework_id', 'parent_path', 'name_orig', 'desc_orig', 'lang', 'locator',
             'ksa_source', 'name_en', 'gloss_en', 'gloss_by', 'occupation', 'note']
EV_COLS = ['evidence_id', 'framework_id', 'item_id', 'ksa', 'text_orig', 'lang', 'locator']
CNT_COLS = ['framework_id', 'level', 'stated', 'stated_where', 'extracted', 'explanation']

def words(page):
    x = subprocess.run(['pdftotext', '-bbox-layout', '-f', str(page), '-l', str(page), PDF, '-'],
                       capture_output=True, text=True, check=True).stdout
    out = []
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', x):
        out.append((float(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4)), html.unescape(m.group(5))))
    return out

REAL_HYPHEN = {('GenAI-', 'empowered')}

def join(parts):
    out = ''
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if not out:
            out = p
        elif out.endswith('-'):
            last, first = out.split()[-1], p.split()[0]
            if any(last.endswith(a) and first.startswith(b) for a, b in REAL_HYPHEN):
                out += p
            else:
                out = out[:-1] + p
        else:
            out += ' ' + p
    return out

# ---- Table 1 (PDF p. 7 = journal p. 23371) ----
W = words(7)
hdr = {w[4]: w for w in W if w[4] in ('Dimension', 'Definition', 'Example') and 270 < w[1] < 280}
assert len(hdr) == 3, hdr
xs = [hdr['Dimension'][0], hdr['Definition'][0], hdr['Example'][0]]
top = hdr['Dimension'][3]
tw = [w for w in W if w[1] > top and w[0] >= xs[0] - 1 and w[1] < 600]  # table block ends at y=598; the page footer lies below
def col(w):
    return 2 if w[0] >= xs[2] - 1 else 1 if w[0] >= xs[1] - 1 else 0
# rows start where a definition-column line begins with "Teachers’"
starts = sorted(w[1] for w in tw if col(w) == 1 and abs(w[0] - xs[1]) < 1 and w[4] == 'Teachers’')
assert len(starts) == 5, starts
rows = []
for i, y0 in enumerate(starts):
    y1 = starts[i + 1] if i + 1 < len(starts) else 1e9
    cells = []
    for c in range(3):
        ws = [w for w in tw if col(w) == c and y0 - 1 <= w[1] < y1 - 1]
        lines = collections.defaultdict(list)
        for w in ws:
            lines[round(w[1])].append(w)
        parts = [' '.join(t[4] for t in sorted(lines[y])) for y in sorted(lines)]
        cells.append(join(parts))
    rows.append(cells)

# ---- quoted statements, Section 4.4 (PDF p. 9 = journal p. 23373) ----
raw = subprocess.run(['pdftotext', '-f', '9', '-l', '9', PDF, '-'], capture_output=True, text=True, check=True).stdout
flat = re.sub(r'\s+', ' ', raw)
quoted = {}
for code in ('S30', 'S31', 'S22'):
    m = re.search(code + r'\s*\(\s*“(.*?)”\s*\)', flat)
    if not m:
        raise SystemExit('quote not found: ' + code)
    quoted[code] = m.group(1).strip()

CODES = ['TP', 'PC', 'PS', 'GPD', 'REA']
GLOSS = {
 'TP': 'Know the functions and affordances of GenAI tools and choose and use suitable ones, for example to create lesson materials.',
 'PC': 'Align the pedagogical use of GenAI tools with teaching and learning objectives, pedagogical approaches and students\' needs when designing learning activities.',
 'PS': 'Prepare students with the GenAI knowledge, skills and attitudes they need for GenAI-supported learning and future work, including digital literacy for AI-driven environments.',
 'GPD': 'Keep up with GenAI developments, share GenAI-related practices and resources with colleagues and professional communities, and use GenAI for routine tasks and for communicating with parents, students and colleagues.',
 'REA': 'Understand AI regulations, the risks of GenAI and own role in responsible use, apply rules such as copyright, plagiarism and academic integrity, and guide students to evaluate GenAI output critically.',
}
BASE = 'Self-report scale (5-point Likert, p. 23370). Final scale has %s items in this dimension (Table 4, p. 23376); only %s wording(s) printed in the article.'
NOTE = {
 'TP': BASE % ('5', '1') + ' Definition reads "awarding and selecting" as printed (possibly meant "being aware of"; not corrected).',
 'PC': BASE % ('7', '1') + ' Definition uses "confidence" where the other four use "competence/competencies".',
 'PS': BASE % ('8', '1') + ' Name varies in the source: "preparing students best practice of GenAI (PS)" (pp. 23367, 23371) and "Preparing students with effective practices of GenAI (PS)" (abstract, Table 1, p. 23379). Item S22 was moved from PS to REA after EFA (p. 23373).',
 'GPD': BASE % ('8', '3') + ' Name shortened to "GenAI-related professional development (GPD)" on p. 23379. Fig. 1 (p. 23376) shows 7 items loading on GPD, against 8 in Table 4 on the same page. Definition reads "competence is to keep up" as printed.',
 'REA': BASE % ('8', '2') + ' Fig. 1 (p. 23376) shows 9 items loading on REA, against 8 in Table 4 on the same page. Definition and example item say "AI" in places where the dimension name says "GenAI".',
}
EXTRA = {  # code -> statements printed in running text that the source assigns to this dimension
 'GPD': ['S30', 'S31'],
 'REA': ['S22'],
}
QLOC = {
 'S30': 'Section 4.4, p. 23373 (PDF p. 9), quoted in the text as S30 (cross-loaded on GPD and REA; "retained ... in their original GPD dimension"). The code fits the 38-item field-test numbering, not the S1-S36 numbering of Tables 3 and 5 (inferred from the dimension sizes in Table 4)',
 'S31': 'Section 4.4, p. 23373 (PDF p. 9), quoted in the text as S31 (cross-loaded on GPD and REA; "retained ... in their original GPD dimension"). The code fits the 38-item field-test numbering, not the S1-S36 numbering of Tables 3 and 5 (inferred from the dimension sizes in Table 4)',
 'S22': 'Section 4.4, p. 23373 (PDF p. 9), quoted in the text as S22 ("moved S22 ... from PS to REA"). The code fits the 38-item field-test numbering, not the S1-S36 numbering of Tables 3 and 5 (inferred from the dimension sizes in Table 4)',
}

items, ev = [], []
for n, (cells, code) in enumerate(zip(rows, CODES), 1):
    name, definition, example = cells
    if not name.endswith('(%s)' % code):
        raise SystemExit('row/code mismatch: %r %s' % (name, code))
    iid = f'{FID}-{n:03d}'
    items.append({'item_id': iid, 'framework_id': FID,
                  'parent_path': 'Teachers’ GenAI Competencies (T-GAIC) instrument',
                  'name_orig': name, 'desc_orig': definition, 'lang': 'en',
                  'locator': 'Table 1, p. 23371 (PDF p. 7), columns "Dimension" and "Definition"',
                  'ksa_source': '', 'name_en': name, 'gloss_en': GLOSS[code], 'gloss_by': GLOSS_BY,
                  'occupation': '6;2', 'note': NOTE[code]})
    k = 1
    ev.append({'evidence_id': f'{iid}-e{k:02d}', 'framework_id': FID, 'item_id': iid, 'ksa': '',
               'text_orig': example, 'lang': 'en',
               'locator': f'Table 1, p. 23371 (PDF p. 7), column "Example item" for {code}; item number in the final 36-item scale not given'})
    for q in EXTRA.get(code, []):
        k += 1
        ev.append({'evidence_id': f'{iid}-e{k:02d}', 'framework_id': FID, 'item_id': iid, 'ksa': '',
                   'text_orig': quoted[q], 'lang': 'en', 'locator': QLOC[q]})

counts = [
 {'framework_id': FID, 'level': 'items', 'stated': '5', 'stated_where': 'Abstract p. 23365; Section 4.1 p. 23371; Table 1 ("five dimensions")',
  'extracted': str(len(items)), 'explanation': ''},
 {'framework_id': FID, 'level': 'evidence', 'stated': '36', 'stated_where': 'Abstract p. 23365; Section 4.4 p. 23373; Table 4 p. 23376 (TP 5, PC 7, PS 8, GPD 8, REA 8)',
  'extracted': str(len(ev)),
  'explanation': 'The article does not print the 36 item wordings. Printed and extracted: 5 example items (Table 1, p. 23371; one per dimension) and 3 statements quoted in Section 4.4 (p. 23373: S30 and S31 kept in GPD, S22 moved to REA). All other items appear only as codes S1-S36 (Tables 3 and 5, Fig. 1). The article has no item appendix (the Appendix is Table 9, a review of other frameworks) and names no supplementary file. Caveat: Table 1 is introduced together with the initial 45-item instrument, so the article does not confirm that each example item is in the final 36. Printed but not extracted: the pre-revision double-barrelled item quoted on p. 23372, which the authors split into three items.'},
 {'framework_id': FID, 'level': 'initial_items', 'stated': '45', 'stated_where': 'Section 4.1 p. 23371 ("initial T-GAIC instrument includes 45 items")',
  'extracted': '0', 'explanation': 'Rule L2: only the final scale is used; the initial wordings are not printed apart from one pre-revision item quoted on p. 23372.'},
 {'framework_id': FID, 'level': 'field_test_items', 'stated': '38', 'stated_where': 'Section 4.2 p. 23372; Section 4.3 p. 23372 ("38 items for field test")',
  'extracted': '0', 'explanation': 'Rule L2: only the final scale is used. Two items (original S1 and S14) were removed after EFA (p. 23373); their wordings are not printed.'},
]

for name, cols, rws in ((f'{OUT}/{FID}.items.csv', ITEM_COLS, items), (f'{OUT}/{FID}.evidence.csv', EV_COLS, ev),
                        (f'{OUT}/{FID}.counts.csv', CNT_COLS, counts)):
    with open(name, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rws)
    print('wrote', name, len(rws))
for r in items:
    print(r['item_id'], '|', r['name_orig'], '\n   ', r['desc_orig'])
for r in ev:
    print(r['evidence_id'], '|', r['text_orig'])
