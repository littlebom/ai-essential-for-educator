#!/usr/bin/env python3
"""YOON26 extraction (rule L1: 17 competencies; 51 behavioural indicators as evidence).
Names and indicators come from the supplementary Table_1.docx (read through zipfile + XML, no edits);
codes and Delphi statistics come from the article PDF (Tables 1-2). Run from project root with python3 -I."""
import csv, re, subprocess, zipfile
import xml.etree.ElementTree as ET

FID = 'YOON26'
DOCX = 'research/ai-educator/sources/raw/YOON26/Table_1.docx'
PDF = 'research/ai-educator/sources/raw/YOON26/feduc-11-1745059.pdf'
OUT = 'research/ai-educator/extract'
GLOSS_BY = 'claude-fable-5-2 (in session)'
ITEM_COLS = ['item_id', 'framework_id', 'parent_path', 'name_orig', 'desc_orig', 'lang', 'locator',
             'ksa_source', 'name_en', 'gloss_en', 'gloss_by', 'occupation', 'note']
EV_COLS = ['evidence_id', 'framework_id', 'item_id', 'ksa', 'text_orig', 'lang', 'locator']
CNT_COLS = ['framework_id', 'level', 'stated', 'stated_where', 'extracted', 'explanation']
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

def ptext(par):
    return ''.join((el.text or '') for el in par.iter() if el.tag == W + 't')

body = ET.fromstring(zipfile.ZipFile(DOCX).read('word/document.xml')).find(W + 'body')
comps = []          # dicts: dim_no, dim_name, table, cat_letter, cat_name, comp_no, name, indicators
last_p = ''
dim_no = 0
for el in body:
    if el.tag == W + 'p':
        t = ptext(el).strip()
        if t:
            last_p = t
    elif el.tag == W + 'tbl':
        dim_no += 1
        m = re.fullmatch(r'(Table A\d)\.\s+(.*)', last_p)
        table, dim_name = m.group(1), m.group(2).strip()
        cat_i, cat_name, comp_no = -1, None, 0
        for ri, tr in enumerate(el.findall(W + 'tr')):
            tcs = tr.findall(W + 'tc')
            cells = [[ptext(p).strip() for p in tc.findall(W + 'p')] for tc in tcs]
            if ri == 0:
                assert [c[0] for c in cells] == ['Category', 'Competency', 'Behavioral Indicators'], cells
                continue
            c0 = ' '.join(x for x in cells[0] if x)
            if c0:
                cat_i += 1; cat_name = c0; comp_no = 0
            comp_no += 1
            name = ' '.join(x for x in cells[1] if x)
            inds = []
            for x in cells[2]:
                if not x:
                    continue
                mm = re.fullmatch(r'(\d)\.\s+(.*)', x)
                inds.append((int(mm.group(1)), mm.group(2).strip()))
            assert [i for i, _ in inds] == [1, 2, 3], (name, inds)
            comps.append({'dim_no': dim_no, 'dim_name': dim_name, 'table': table, 'row': ri,
                          'cat_letter': 'ABC'[cat_i], 'cat_name': cat_name, 'comp_no': comp_no,
                          'name': name, 'inds': inds})
assert len(comps) == 17

# ---- article Table 2: item number, page and round-2 CVR for every indicator code ----
t2 = {}
for pg in (9, 10, 11):
    txt = subprocess.run(['pdftotext', '-layout', '-f', str(pg), '-l', str(pg), PDF, '-'], capture_output=True, text=True, check=True).stdout
    for ln in txt.split('\n'):
        m = re.search(r'(\d\.[A-C]\.\d\.\d)\s+(\d+)\s+(.*)$', ln)
        if m:
            nums = re.findall(r'\d\.\d\d', m.group(3))
            t2[int(m.group(2))] = {'code': m.group(1), 'page': pg, 'added': 'Added' in m.group(3), 'cvr2': nums[-1]}
assert sorted(t2) == list(range(1, 52))

GLOSS = {
 '1.A.1': 'Explain the basic concepts and principles of AI and digital technologies, how AI-digital systems operate and how they are used in education.',
 '1.B.1': 'Explain how AI and digital technologies change society, culture and jobs, and their positive and negative effects on individuals, communities and society.',
 '1.B.2': 'Explain how AI and digital technologies affect education and its communities, positively and negatively, and how they can be used in education.',
 '1.C.1': 'Explain the ethical issues of using AI and digital technologies, discuss problems such as discrimination, bias, algorithm transparency and privacy from several perspectives, and propose practical solutions.',
 '2.A.1': 'Identify the instructional goals and achievement standards that AI-digital teaching practices can serve and reconstruct curriculum goals, content and methods, including personalised learning based on student learning data.',
 '2.A.2': 'Analyse learners\' characteristics and learning levels with AI-digital tools and design personalised learning environments, activities and tasks that fit them.',
 '2.A.3': 'Analyse learner and teaching-learning data with AI-digital tools to plan evaluation strategies and select or develop evaluation methods and tools suited to the learning goals and the learners.',
 '2.A.4': 'Explore and assess AI-digital technologies, data, services and content for educational suitability, select those that fit the learning goals and learners, and revise them to align with instructional goals.',
 '2.B.1': 'Select AI-digital tools and resources that match individual learners\' levels, guide students in using them, and collect feedback after use to suggest improvements.',
 '2.B.2': 'Identify the causes of technical problems with AI-digital tools and solve them during teaching and learning, alone or with IT experts and colleagues.',
 '2.C.1': 'Exchange opinions with students through AI-digital tools and data, explain how to interpret and use data generated in AI-digital activities, and organise student-generated data for use in instruction.',
 '2.C.2': 'Analyse learning data from AI-digital tools, such as dashboards, to identify student achievement and evaluate learning status, and adjust teaching and learning strategies from the results.',
 '2.C.3': 'Give learners tailored, personalised feedback based on performance and achievement data from AI-digital tools and improve the teaching and learning process from the analysed outcomes.',
 '3.A.1': 'Reflect on own AI-digital-based instruction; the source prints no behaviour specific to reflection, because the three indicators listed repeat those of the privacy protection competency.',
 '3.A.2': 'Recognise areas for improvement in the educational use of AI-digital technologies, define the problems and design research on them, and carry out collaborative research with fellow teachers and education experts.',
 '3.B.1': 'Manage personal information accessed through AI-digital use in line with policies and laws, diagnose problems in personal data management and suggest improvements, and guide learners on protecting personal information.',
 '3.B.2': 'Show awareness of copyright protection when using AI-digital content, explain how to avoid copyright violations when using or creating content with AI tools, and teach learners about user rights and responsibilities.',
}
EXTRA_NOTE = {
 '3.A.1': 'SOURCE DEFECT: the three indicators printed for this competency in Table_1.docx (Table A3, row 1) are word-for-word the same as those of "AI–Digital Privacy Protection Competency" (row 3) and are about personal information, not instructional reflection; extracted as printed, owner to decide.',
 '3.B.1': 'Its three indicators are also printed, word for word, under "AI–Digital-Based Instructional Reflection Competency" (Table A3, row 1).',
 '2.A.2': 'Article Table 2 (p. 10) prints the code 2.A.2.3 twice (item nos. 17 and 18) and never prints 2.A.2.2; item no. 17 is taken as indicator 2.',
}

items, ev = [], []
itemno = 0
for n, c in enumerate(comps, 1):
    code = f"{c['dim_no']}.{c['cat_letter']}.{c['comp_no']}"
    iid = f'{FID}-{n:03d}'
    low = []
    evrows = []
    for k, (num, text) in enumerate(c['inds'], 1):
        itemno += 1
        r = t2[itemno]
        want = f'{code}.{num}'
        codenote = '' if r['code'] == want else f' (printed there as {r["code"]})'
        if r['code'] != want and not (want == '2.A.2.2' and r['code'] == '2.A.2.3'):
            raise SystemExit(f'code mismatch {want} vs {r["code"]}')
        if float(r['cvr2']) < 0.75:
            low.append(f'{want} {r["cvr2"]}')
        evrows.append({'evidence_id': f'{iid}-e{k:02d}', 'framework_id': FID, 'item_id': iid, 'ksa': '',
                       'text_orig': text, 'lang': 'en',
                       'locator': f"Table_1.docx (supplementary), Appendix 1, {c['table']}, competency row {c['row']}, indicator {num}; = {want}, item no. {itemno} in article Table 2, p. {r['page']}{codenote}; same indicator for all four career stages"})
    ev += evrows
    note = ('Name and indicators are printed only in the supplementary file Table_1.docx; the article uses the code only. '
            'Code matched to the docx row by order (docx has no codes). No definition of the competency is printed. '
            'Rated for importance at four career stages in article Table 1 (p. 8); the indicators themselves do not differ by stage.')
    if low:
        note += ' Round-2 CVR below the article\'s own 0.75 threshold in Table 2: ' + ', '.join(low) + '.'
    if code in EXTRA_NOTE:
        note += ' ' + EXTRA_NOTE[code]
    items.append({'item_id': iid, 'framework_id': FID,
                  'parent_path': f"{c['dim_name']} > {c['cat_name']}",
                  'name_orig': c['name'], 'desc_orig': '', 'lang': 'en',
                  'locator': f"Table_1.docx (supplementary), Appendix 1, {c['table']}, competency row {c['row']}; code {code} in article Table 1 (p. 8) and Table 2 (p. {t2[itemno]['page']})",
                  'ksa_source': '', 'name_en': c['name'], 'gloss_en': GLOSS[code], 'gloss_by': GLOSS_BY,
                  'occupation': '2', 'note': note})

distinct = len(set(r['text_orig'] for r in ev))
dims = sorted(set(c['dim_name'] for c in comps))
cats = sorted(set((c['dim_name'], c['cat_name']) for c in comps))
added = sum(1 for r in t2.values() if r['added'])
lowall = sum(1 for r in t2.values() if float(r['cvr2']) < 0.75)
counts = [
 {'framework_id': FID, 'level': 'items', 'stated': '17', 'stated_where': 'Abstract p. 1; Section 3.1 p. 7; Section 4.1 p. 8 ("seventeen competencies")',
  'extracted': str(len(items)), 'explanation': ''},
 {'framework_id': FID, 'level': 'evidence', 'stated': '51', 'stated_where': 'Abstract p. 1; Section 3.1 p. 7; Table 2 pp. 9-11 (item nos. 1-51); Table_1.docx Appendix 1',
  'extracted': str(len(ev)),
  'explanation': f'Counts agree (17 x 3). Only {distinct} of the 51 wordings are distinct: the 3 indicators of 3.A.1 repeat those of 3.B.1 word for word in Table_1.docx. {lowall} of the 51 indicators have a Round-2 CVR below 0.75 in Table 2, although the abstract says all reached 0.75 or more.'},
 {'framework_id': FID, 'level': 'dimensions', 'stated': '3', 'stated_where': 'Abstract p. 1; Section 3.2.2 p. 7',
  'extracted': str(len(dims)), 'explanation': 'Held in parent_path (first part), not as item rows.'},
 {'framework_id': FID, 'level': 'categories', 'stated': '8', 'stated_where': 'Abstract p. 1; Section 4 p. 8',
  'extracted': str(len(cats)), 'explanation': 'Held in parent_path (second part), not as item rows.'},
 {'framework_id': FID, 'level': 'career_stages', 'stated': '4', 'stated_where': 'Abstract p. 1; Section 1.2 pp. 3-4; Table 1 p. 8',
  'extracted': '0', 'explanation': 'Career stages (Induction, Development, Mastery, Leadership) are not a level of the competency list: all 51 indicators are the same for every stage, and the stages enter only as importance ratings per competency (Table 1, Fig. 2) and post-hoc comparisons (Table 3).'},
 {'framework_id': FID, 'level': 'delphi_round1_statements', 'stated': '47', 'stated_where': 'Section 3.2 p. 8 ("Round 1, which initially included 47 items, 3 items were deleted, and 7 new items were added, resulting in 51")',
  'extracted': '0', 'explanation': f'Development history; the 3 deleted statements are not printed. The source is inconsistent here: Table 2 shows 43 kept statements with Round-1 values plus 3 deleted = 46 in Round 1, and {added} rows marked "Added" (not 7); Section 3.2.1 (p. 7) speaks of "51 initial competency statements".'},
]

for name, cols, rws in ((f'{OUT}/{FID}.items.csv', ITEM_COLS, items), (f'{OUT}/{FID}.evidence.csv', EV_COLS, ev),
                        (f'{OUT}/{FID}.counts.csv', CNT_COLS, counts)):
    with open(name, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rws)
    print('wrote', name, len(rws))
for r in items:
    print(r['item_id'], '|', r['parent_path'], '|', r['name_orig'], '|', r['locator'])
print(ev[0]); print(ev[16]); print('distinct', distinct, 'added', added, 'low', lowall)
