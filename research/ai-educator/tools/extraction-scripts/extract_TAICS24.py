#!/usr/bin/env python3
"""TAICS24 extraction (rule L2). Run: python3 -I extract_TAICS24.py  (cwd = project root)
Verbatim cells are sliced from the pdftotext -layout output; only line wraps,
end-of-line hyphenation and running page headers/footers are repaired."""
import csv, re, subprocess, sys

FID = 'TAICS24'
PDF = 's10639-024-13094-z.pdf'
OUT = 'research/ai-educator/extract'
GLOSS_BY = 'claude-fable-5-2 (in session)'
ITEM_COLS = ['item_id', 'framework_id', 'parent_path', 'name_orig', 'desc_orig', 'lang', 'locator',
             'ksa_source', 'name_en', 'gloss_en', 'gloss_by', 'occupation', 'note']
EV_COLS = ['evidence_id', 'framework_id', 'item_id', 'ksa', 'text_orig', 'lang', 'locator']
CNT_COLS = ['framework_id', 'level', 'stated', 'stated_where', 'extracted', 'explanation']

txt = subprocess.run(['pdftotext', '-layout', PDF, '-'], capture_output=True, text=True, check=True).stdout
pages = txt.split('\f')
JP0 = 6667  # journal page of PDF page 1

def is_furniture(line):
    s = line.strip()
    return (s == '13' or re.fullmatch(r'\d{4}\s+Education and Information Technologies \(2025\) 30:6667–6685', s)
            or re.fullmatch(r'Education and Information Technologies \(2025\) 30:6667–6685\s+\d{4}', s))

# keep (pdf_page, line) for every non-furniture line
lines = []
for pi, pg in enumerate(pages, 1):
    for ln in pg.split('\n'):
        if not is_furniture(ln):
            lines.append((pi, ln.rstrip()))

REAL_HYPHEN = {('self-', 'assessment'), ('well-', 'being')}

def join(parts):
    """Join wrapped lines; drop end-of-line hyphenation except true compounds."""
    out = ''
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if not out:
            out = p
        elif out.endswith('-'):
            last = out.split()[-1]
            first = p.split()[0]
            if any(last.endswith(a) and first.startswith(b) for a, b in REAL_HYPHEN):
                out += p
            else:
                out = out[:-1] + p
        else:
            out += ' ' + p
    return out

def find(pred, start=0):
    for i in range(start, len(lines)):
        if pred(lines[i][1]):
            return i
    raise SystemExit('marker not found')

# ---- definitions (Section 5.2 bullets) ----
d0 = find(lambda s: s.startswith('● AIK:'))
d1 = find(lambda s: s.startswith('This scale limits the number of items'), d0)
defs, cur = {}, None
for pg, s in lines[d0:d1]:
    m = re.match(r'●\s+(AIK|AIP|AIA|AIE|HCE|PEN):\s*(.*)', s)
    if m:
        cur = m.group(1); defs[cur] = {'parts': [m.group(2)], 'pages': [pg]}
    elif cur and s.strip():
        defs[cur]['parts'].append(s); defs[cur]['pages'].append(pg)
for k in defs:
    defs[k]['text'] = join(defs[k]['parts'])

# ---- appendix (final scale) ----
a0 = find(lambda s: s.startswith('7 Appendix. Teacher AI competence self-efficacy scale'))
a1 = find(lambda s: s.startswith('Acknowledgements'), a0)
dims, cur, bullet = [], None, None
for pg, s in lines[a0 + 1:a1]:
    t = s.strip()
    if not t:
        continue
    m = re.fullmatch(r'(.+ \((AIK|AIP|AIA|AIE|HCE|PEN)\))\.', t)
    if m:
        cur = {'name': m.group(1), 'code': m.group(2), 'page': pg, 'bullets': []}
        dims.append(cur); bullet = None
    elif t.startswith('●'):
        bullet = {'parts': [t[1:]], 'page': pg}
        cur['bullets'].append(bullet)
    else:
        bullet['parts'].append(t)

GLOSS = {
 'AIK': 'Recognise which tools are AI-based, explain what AI is, create content with AI and choose the right AI tool for a task.',
 'AIP': 'Select AI tools that strengthen subject content, teaching and student learning, teach lessons that combine subject, AI tools and teaching approaches, and help colleagues do the same.',
 'AIA': 'Use and choose AI tools for assessment for learning and student self-assessment, and design and carry out assessment of student learning in AI-based environments.',
 'AIE': 'Teach students ethics and safe, responsible behaviour with AI tools, protect sensitive content such as exams, grades and personal data from AI tools, and look after own health and well-being while using AI.',
 'HCE': 'Assess the benefits and risks of an AI tool, recognise that humans are responsible for AI bias and explain how AI affects society.',
 'PEN': 'Search for and select AI tools, seek continuing professional development outside the organisation, share AI teaching experience with colleagues and help them design learning activities with AI.',
}
NOTE = {
 'AIK': '',
 'AIP': '',
 'AIA': 'Dimension name varies in the source: "AI assessments" (abstract, p. 6667), "AI assessment (AIA)" (Table 1 text p. 6673, Appendix), "AI evaluation" (Conclusions, p. 6681). Section 4.1 (p. 6673) lists the codes as "AIK, AIP, AIA, AIA, HCE, and PEN" (AIA twice, AIE missing).',
 'AIE': 'Section 5.1 (p. 6678) writes "AIKE" where AIE is meant.',
 'HCE': 'Spelling varies: "human-centered education" (abstract) and "Human-centred education (HCE)" (Appendix).',
 'PEN': 'The printed definition slips into first person twice ("expand my knowledge", "outside my institution"); kept as printed.',
}
for k in NOTE:
    base = 'Self-efficacy scale: evidence rows are self-report statements rated on a 5-point Likert scale (p. 6673).'
    NOTE[k] = base + (' ' + NOTE[k] if NOTE[k] else '')

def jp(pdf_page):
    return JP0 + pdf_page - 1

items, ev = [], []
for n, d in enumerate(dims, 1):
    iid = f'{FID}-{n:03d}'
    df = defs[d['code']]
    dp = sorted(set(df['pages']))
    dloc = 'pp. %d-%d' % (jp(dp[0]), jp(dp[-1])) if len(dp) > 1 else 'p. %d' % jp(dp[0])
    items.append({
        'item_id': iid, 'framework_id': FID, 'parent_path': 'Teacher AI competence self-efficacy scale (TAICS scale)',
        'name_orig': d['name'], 'desc_orig': df['text'], 'lang': 'en',
        'locator': f"name: Appendix, p. {jp(d['page'])} (PDF p. {d['page']}); definition: Section 5.2, {dloc} (PDF {'pp. %d-%d' % (dp[0], dp[-1]) if len(dp) > 1 else 'p. %d' % dp[0]})",
        'ksa_source': '', 'name_en': d['name'], 'gloss_en': GLOSS[d['code']], 'gloss_by': GLOSS_BY,
        'occupation': '2', 'note': NOTE[d['code']],
    })
    for k, b in enumerate(d['bullets'], 1):
        raw = join(b['parts'])
        m = re.fullmatch(r'(.*?)\s*\(((?:AIK|AIP|AIA|AIE|HCE|PEN)\d)\)\.?', raw)
        if not m or not m.group(2).startswith(d['code']):
            raise SystemExit('unparsed appendix bullet: ' + raw)
        ev.append({'evidence_id': f'{iid}-e{k:02d}', 'framework_id': FID, 'item_id': iid, 'ksa': '',
                   'text_orig': m.group(1), 'lang': 'en',
                   'locator': f"Appendix, item {m.group(2)}, p. {jp(b['page'])} (PDF p. {b['page']})"})

counts = [
 {'framework_id': FID, 'level': 'items', 'stated': '6', 'stated_where': 'Abstract p. 6667; Section 4.1 p. 6673 ("six dimensions")',
  'extracted': str(len(items)), 'explanation': ''},
 {'framework_id': FID, 'level': 'evidence', 'stated': '24', 'stated_where': 'Abstract p. 6667; Section 4.1 p. 6673; Appendix pp. 6681-6682 ("24 items")',
  'extracted': str(len(ev)), 'explanation': ''},
 {'framework_id': FID, 'level': 'initial_list_statements', 'stated': '27', 'stated_where': 'Section 4.1 p. 6673 ("six dimensions and 27 items" on the initial list)',
  'extracted': '0', 'explanation': 'Rule L2: only statements in the final scale (Appendix) are extracted. Table 1 (p. 6674) prints 32 statements = 27 initial + 5 added; 24 carry a final code and 8 do not.'},
 {'framework_id': FID, 'level': 'statements_eliminated_in_delphi', 'stated': '6', 'stated_where': 'Section 4.1 p. 6673 ("eliminated six items"); Table 1 p. 6674 shows six "@" marks',
  'extracted': '0', 'explanation': 'Rule L2: dropped statements are not extracted. Table 1 prints 8 statements without a final code (deep learning, generative AI, machine learning, cloud computing, big data, a repeat of the AIP3 wording, grading an assignment, all ethical principles); the source says six were eliminated and six revised or combined, and does not say which rows are which (the mark column is not aligned with the rows).'},
 {'framework_id': FID, 'level': 'statements_added_in_delphi', 'stated': '5', 'stated_where': 'Section 4.1 p. 6673 ("Five additional items"); Table 1 p. 6674 shows five "+" marks',
  'extracted': '0', 'explanation': 'Development history only; the added statements that survived are already inside the 24 final statements and the source does not say which ones they are.'},
]

for name, cols, rows in ((f'{OUT}/{FID}.items.csv', ITEM_COLS, items), (f'{OUT}/{FID}.evidence.csv', EV_COLS, ev),
                         (f'{OUT}/{FID}.counts.csv', CNT_COLS, counts)):
    with open(name, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    print('wrote', name, len(rows))
for r in items:
    print(r['item_id'], '|', r['name_orig'], '|', r['locator'], '\n   ', r['desc_orig'])
for r in ev:
    print(r['evidence_id'], '|', r['text_orig'], '|', r['locator'])
