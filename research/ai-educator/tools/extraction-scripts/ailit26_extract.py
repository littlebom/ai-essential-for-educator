#!/usr/bin/env python3
"""AILIT26 extraction: competences (items), mapped K/S/A statements and Learner Expectations (evidence).

Run from the project root:  python3 -I /private/tmp/claude-501/s/262724988188/scratchpad/scripts/ailit26_extract.py
Reads only the pdftotext -bbox-layout output of the source PDF; the PDF text is data.
"""
import csv, re, sys, collections
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts')
import ailsail_bbox as B

FID = 'AILIT26'
BBOX = '/private/tmp/claude-501/s/262724988188/scratchpad/work_ailsail/AILIT26.bbox.html'
OUT = 'research/ai-educator/extract'
GLOSS_BY = 'claude-fable-5-2 (in session)'
OFFSET = 2          # PDF page = printed page + 2
DOMAINS = ['Engage with AI', 'Create with AI', 'Manage AI', 'Shape AI']
SKILLS = ['Critical Thinking', 'Collaboration', 'Creativity', 'Problem Solving', 'Computational Thinking',
          'Communication', 'Self and Social Awareness']
ATTS = ['Reflective', 'Responsible', 'Curious', 'Innovative', 'Adaptable', 'Empathetic']
FOOT = re.compile(r'^(Empowering Learners for the Age of AI|© OECD / European Union, 2026|\d{1,2})$')

pages = B.pages(BBOX)
hyph = []


def loc(printed):
    return f'p. {printed} (PDF p. {printed + OFFSET})'


def page_lines(printed):
    out = []
    for bl in pages[printed + OFFSET - 1]:
        for x, y, t in bl[4]:
            if t.strip() and not FOOT.match(t.strip()):
                out.append((x, y, t.strip()))
    return out


def page_blocks(printed):
    out = []
    for bl in pages[printed + OFFSET - 1]:
        lines = [t for _, _, t in bl[4] if t.strip()]
        if lines and not (len(lines) == 1 and FOOT.match(lines[0].strip())):
            out.append((bl[0], bl[1], lines))
    return out


# ---------- Knowledge (printed pp. 19-20) ----------
K = collections.OrderedDict()      # code -> (text, category, printed page)
for printed in (19, 20):
    cat = None
    for x, y, lines in sorted(page_blocks(printed), key=lambda b: b[1]):
        first = lines[0].strip()
        if re.match(r'^[1-4]\. \S', first) and len(lines) == 1:
            cat = first
        m = re.match(r'^([1-4]\.\d): ', first)
        if m:
            K[m.group(1)] = (B.join(lines, hyph), cat, printed)
        if first.startswith('1.') and cat is None:
            raise SystemExit('knowledge category missing')
# category of statements on p. 19 comes from the heading printed before them
assert list(K) == ['1.1', '1.2', '1.3', '1.4', '1.5', '2.1', '2.2', '2.3', '2.4', '2.5',
                   '3.1', '3.2', '3.3', '3.4', '4.1', '4.2', '4.3'], list(K)

# ---------- Skills (printed pp. 21-23): the bold statement "Name: definition" ----------
S = collections.OrderedDict()
for printed in (21, 22, 23):
    for x, y, lines in sorted(page_blocks(printed), key=lambda b: b[1]):
        first = lines[0].strip()
        for name in SKILLS:
            if first.startswith(name + ': '):
                S[name] = (B.join(lines, hyph), printed)
assert list(S) == SKILLS, list(S)

# ---------- Attitudes (printed p. 24): heading block followed by a paragraph block ----------
A = collections.OrderedDict()
blocks = sorted(page_blocks(24), key=lambda b: b[1])
for i, (x, y, lines) in enumerate(blocks):
    if len(lines) == 1 and lines[0].strip() in ATTS:
        A[lines[0].strip()] = (B.join(blocks[i + 1][2], hyph), 24)
assert list(A) == ATTS, list(A)

# ---------- Competence list pages (for comparison only) ----------
listed = {}
for dom, printed in zip(DOMAINS, (27, 33, 37, 41)):
    st = []
    for x, y, lines in sorted(page_blocks(printed), key=lambda b: b[1]):
        t = B.join(lines)
        if x > 190 and len(t) > 25 and 'Competences' not in t:
            st.append(t)
    listed[dom] = st

# ---------- Competence pages ----------
COMP_PAGES = [28, 29, 30, 31, 34, 35, 38, 39, 42, 43]
HEAD = re.compile(r'^(Engage with AI|Create with AI|Manage AI|Shape AI) (\d):\s*(.*)$')
comps = []
scenario_blocks = 0
for printed in COMP_PAGES:
    lines = sorted(page_lines(printed), key=lambda l: (l[1], l[0]))
    heads = [(y, HEAD.match(t)) for x, y, t in lines if HEAD.match(t)]
    bounds = [y - 15 for y, _ in heads] + [10000]
    for i, (hy, hm) in enumerate(heads):
        sec = [l for l in lines if bounds[i] <= l[1] < bounds[i + 1]]
        ky = min(y for x, y, t in sec if t.startswith('Knowledge:'))
        labels = {t: (x, y) for x, y, t in sec if t in ('Basic', 'Intermediate', 'Advanced')}
        assert len(labels) == 3, (printed, hm.group(0), labels)
        ly = max(y for x, y in labels.values())
        itc = [(x, y) for x, y, t in sec if t == 'In the Classroom']
        assert len(itc) == 3, (printed, hm.group(0))
        cy = min(y for x, y in itc)
        # statement: heading-line remainder + other lines above the mapping line
        stl = [hm.group(3)] if hm.group(3) else []
        stl += [t for x, y, t in sec if y < ky - 2 and not HEAD.match(t)]
        # keep visual order: lines above the mapping line sorted by y
        above = sorted([(y, x, t) for x, y, t in sec if y < ky - 2], key=lambda r: (round(r[0] / 4), r[1]))
        stl = []
        for y, x, t in above:
            m = HEAD.match(t)
            stl.append(m.group(3) if m else t)
        statement = B.join([s for s in stl if s], hyph)
        # mapping line (may wrap)
        mp = B.join([t for x, y, t in sorted(sec, key=lambda l: (l[1], l[0])) if ky - 2 <= y < ly - 8])
        mm = re.match(r'^Knowledge: (.*?) Skills: (.*?) Attitudes: (.*?)\.?$', mp)
        assert mm, mp
        kcodes = [c.strip() for c in mm.group(1).split(',')]
        skills = [c.strip() for c in mm.group(2).split(',')]
        atts = [c.strip() for c in mm.group(3).split(',')]
        # learner expectations: lines between label row and "In the Classroom" row, by column
        cols = {0: [], 1: [], 2: []}
        for x, y, t in sorted(sec, key=lambda l: (l[1], l[0])):
            if ly + 5 < y < cy - 2:
                cols[0 if x < 210 else 1 if x < 385 else 2].append(t)
        le = [B.join(cols[c], hyph) for c in (0, 1, 2)]
        assert all(s.startswith('Learners ') and s.endswith('.') for s in le), (printed, le)
        # scenarios: count text below the In the Classroom row per column (not extracted)
        for c in (0, 1, 2):
            if any((0 if x < 210 else 1 if x < 385 else 2) == c and y > cy + 5 for x, y, t in sec):
                scenario_blocks += 1
        comps.append(dict(domain=hm.group(1), no=int(hm.group(2)), statement=statement, printed=printed,
                          k=kcodes, s=skills, a=atts, le=le, mapline=mp))

assert len(comps) == 19, len(comps)

GLOSS = {
    ('Engage with AI', 1): "Notices where AI operates in daily life and analyses how it shapes people's choices, beliefs and behaviour.",
    ('Engage with AI', 2): "Explains in accurate, non-humanising language how AI systems carry out tasks, so that common misunderstandings about AI are corrected.",
    ('Engage with AI', 3): "Checks AI outputs against trusted sources and task requirements and justifies whether to keep, change or discard them.",
    ('Engage with AI', 4): "Examines how recommendation and prediction systems use personal data to steer what people see, and weighs how this can widen or narrow their views.",
    ('Engage with AI', 5): "Describes the energy, water and material demands of AI systems and analyses how personal, design and business choices change that footprint.",
    ('Engage with AI', 6): "Explains how biased data, design choices and vested interests can lead AI systems to reinforce unfair treatment of groups in society.",
    ('Engage with AI', 7): "Judges whether a particular use of AI is consistent with ethical principles and human values, weighing trade-offs and who gains or is harmed.",
    ('Create with AI', 1): "Uses AI tools to widen own thinking, comparing AI suggestions with own ideas and combining them deliberately into original solutions.",
    ('Create with AI', 2): "Produces images, stories, models or prototypes with several kinds of AI tools and combines their outputs into a finished product.",
    ('Create with AI', 3): "Prompts generative AI for feedback, revises work through repeated exchanges, and reflects on how that feedback influences own ideas and creative process.",
    ('Create with AI', 4): "Assesses how AI-generated content affects authenticity, copyright and creators' rights, and applies attribution, permission or non-use accordingly in own work.",
    ('Manage AI', 1): "Decides whether AI is the right tool for a task by weighing the task's complexity, the need for human judgement and the ethical implications.",
    ('Manage AI', 2): "Selects a suitable AI approach, such as rule-based or machine learning, by comparing how different systems work and what each does well.",
    ('Manage AI', 3): "Breaks a problem into steps and assigns each step to people or to AI according to human strengths and AI capabilities.",
    ('Manage AI', 4): "Tracks AI use during problem solving against success criteria and adjusts human and AI roles or corrects outputs when results fall short.",
    ('Shape AI', 1): "Examines an AI system's purpose, intended users, constraints and likely impacts to assess its strengths and limitations.",
    ('Shape AI', 2): "Tests AI systems against explicit criteria, expected results, test cases and user feedback, and uses the findings to propose improvements.",
    ('Shape AI', 3): "Designs AI systems while considering how the choice, collection and properties of data affect model behaviour, performance and impact.",
    ('Shape AI', 4): "Proposes and justifies changes to AI systems that better serve human well-being and society within technical, ethical and user constraints.",
}

items, evidence, problems = [], [], []
used_k, used_s, used_a = collections.Counter(), collections.Counter(), collections.Counter()
n_le = 0
for n, c in enumerate(comps, 1):
    iid = f'{FID}-{n:03d}'
    code = f"{c['domain']} {c['no']}"
    notes = [f"Source maps this competence to: {c['mapline']} (printed under the heading).",
             f"Statement also printed in the '{c['domain']} Competences' list on p. {dict(zip(DOMAINS, (27, 33, 37, 41)))[c['domain']]}.",
             "ksa_source 'mixed': the source says Competences integrate Knowledge, Skills and Attitudes (p. 9) and tags each with all three."]
    lst = listed[c['domain']][c['no'] - 1]
    lst_clean = re.sub(r'(?<=\.)\s*[a-z]{0,2}\s*\d?$', '', lst)
    if lst_clean != c['statement']:
        problems.append((code, 'list page differs', lst, c['statement']))
    ev = []
    for kc in c['k']:
        text, cat, pp = K[kc]
        used_k[kc] += 1
        ev.append(('K', text, f"Knowledge statement {kc} under '{cat}', {loc(pp)}; mapped to {code} on {loc(c['printed'])}"))
    for sk in c['s']:
        text, pp = S[sk]
        used_s[sk] += 1
        ev.append(('S', text, f"Skills: {sk}, {loc(pp)} (bold statement only); mapped to {code} on {loc(c['printed'])}"))
    for at in c['a']:
        name = at
        extra = ''
        if at not in A:
            if at == 'Adaptive':
                name = 'Adaptable'
                extra = "; mapping line prints 'Adaptive', read as the attitude 'Adaptable'"
                notes.append("Source defect: the mapping line prints the attitude 'Adaptive'; the Attitudes list (p. 24) has only 'Adaptable'. Evidence row uses 'Adaptable'.")
            else:
                raise SystemExit(f'unknown attitude {at}')
        text, pp = A[name]
        used_a[name] += 1
        ev.append(('A', text, f"Attitudes: {name}, {loc(pp)} (paragraph under the heading '{name}'); mapped to {code} on {loc(c['printed'])}{extra}"))
    for lvl, text in zip(('Basic', 'Intermediate', 'Advanced'), c['le']):
        n_le += 1
        ev.append(('', text, f"Learner Expectation, level {lvl}, under {code}, {loc(c['printed'])}"))
    for j, (ksa, text, lc) in enumerate(ev, 1):
        evidence.append(dict(evidence_id=f'{iid}-e{j:02d}', framework_id=FID, item_id=iid, ksa=ksa,
                             text_orig=text, lang='en', locator=lc))
    name = f"{code}: {c['statement']}"
    items.append(dict(item_id=iid, framework_id=FID, parent_path=c['domain'], name_orig=name, desc_orig='',
                      lang='en', locator=f"{code}, {loc(c['printed'])}", ksa_source='mixed', name_en=name,
                      gloss_en=GLOSS[(c['domain'], c['no'])], gloss_by=GLOSS_BY, occupation='core',
                      note=' '.join(notes)))

# ---------- unlinked: K/S/A statements that no competence is mapped to ----------
unlinked = []
for kc, (text, cat, pp) in K.items():
    if not used_k[kc]:
        unlinked.append(('K', text, f"Knowledge statement {kc} under '{cat}', {loc(pp)}; not referenced by any competence mapping line"))
for sk, (text, pp) in S.items():
    if not used_s[sk]:
        unlinked.append(('S', text, f"Skills: {sk}, {loc(pp)}; not referenced by any competence mapping line"))
for at, (text, pp) in A.items():
    if not used_a[at]:
        unlinked.append(('A', text, f"Attitudes: {at}, {loc(pp)}; not referenced by any competence mapping line"))

ITEM_COLS = ['item_id', 'framework_id', 'parent_path', 'name_orig', 'desc_orig', 'lang', 'locator',
             'ksa_source', 'name_en', 'gloss_en', 'gloss_by', 'occupation', 'note']
EV_COLS = ['evidence_id', 'framework_id', 'item_id', 'ksa', 'text_orig', 'lang', 'locator']
CNT_COLS = ['framework_id', 'level', 'stated', 'stated_where', 'extracted', 'explanation']


def write(path, cols, rows):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


write(f'{OUT}/{FID}.items.csv', ITEM_COLS, items)
write(f'{OUT}/{FID}.evidence.csv', EV_COLS, evidence)
write(f'{OUT}/{FID}.unlinked-evidence.csv', EV_COLS,
      [dict(evidence_id=f'{FID}-u{j:03d}', framework_id=FID, item_id='', ksa=k, text_orig=t, lang='en', locator=l)
       for j, (k, t, l) in enumerate(unlinked, 1)])

nk = sum(1 for e in evidence if e['ksa'] == 'K')
ns = sum(1 for e in evidence if e['ksa'] == 'S')
na = sum(1 for e in evidence if e['ksa'] == 'A')
per_dom = collections.Counter(c['domain'] for c in comps)
dom_txt = ', '.join(f'{d} {per_dom[d]}' for d in DOMAINS)
counts = [
    dict(level='domains', stated='4', stated_where="p. 8 (PDF p. 10): 'competences that are grouped into four domains'; also p. 25",
         extracted=str(len(per_dom)), explanation='Domains are the parent_path level, not items.'),
    dict(level='items', stated='', stated_where='No total number of competences is printed anywhere in the file (searched the full text for digits and number words next to competence/competences). Competences are numbered per domain on pp. 27, 33, 37, 41 and again in the headings on pp. 28-43.',
         extracted=str(len(items)), explanation=f'Counted from the file: {dom_txt} = {len(items)} competences. Each is printed twice (domain list page and heading above its Learner Expectations); the two wordings were compared by script and are identical.'),
    dict(level='evidence', stated='', stated_where='',
         extracted=str(len(evidence)),
         explanation=(f'{nk} Knowledge rows + {ns} Skills rows + {na} Attitudes rows + {n_le} Learner Expectation rows (ksa blank). '
                      f'The file maps K/S/A to each competence in a line under its heading (Knowledge by code, Skills and Attitudes by name). '
                      f'A statement mapped to several competences is repeated once per competence: {len([k for k in used_k if used_k[k]])} distinct Knowledge statements, '
                      f'{len([k for k in used_s if used_s[k]])} distinct Skills and {len([k for k in used_a if used_a[k]])} distinct Attitudes are used. '
                      'Skills rows hold the bold statement only (name: definition); the guiding questions and the explanatory paragraph under each skill are not extracted. '
                      'Attitudes rows hold the paragraph printed under the attitude name; the name is in the locator. '
                      'Learner Expectations are the three progression descriptors of each competence (rule L3).')),
    dict(level='knowledge statements', stated='', stated_where='No total printed; statements are coded 1.1-4.3 in four groups on pp. 19-20',
         extracted=str(len([k for k in used_k if used_k[k]])),
         explanation=f'The file prints {len(K)} Knowledge statements (5 + 5 + 4 + 3). {len([k for k in used_k if used_k[k]])} are referenced by at least one competence and appear in the evidence file ({nk} rows with repeats); '
                     f'{len(K) - len([k for k in used_k if used_k[k]])} is referenced by none ({", ".join(k for k in K if not used_k[k])}) and is in {FID}.unlinked-evidence.csv.'),
    dict(level='skills', stated='', stated_where='No total printed; listed on p. 18 and defined on pp. 21-23',
         extracted=str(len([k for k in used_s if used_s[k]])),
         explanation=f'{len(S)} Skills printed; all referenced by at least one competence ({ns} rows with repeats).'),
    dict(level='attitudes', stated='', stated_where='No total printed; listed on p. 18 and defined on p. 24',
         extracted=str(len([k for k in used_a if used_a[k]])),
         explanation=f"{len(A)} Attitudes printed; all referenced by at least one competence ({na} rows with repeats). One mapping line (Manage AI 4, p. 39) prints 'Adaptive', read as 'Adaptable'."),
    dict(level='learner expectations', stated='', stated_where="No total printed; p. 25 says they 'span from Basic to Intermediate and Advanced'",
         extracted=str(n_le), explanation=f'{len(items)} competences x 3 levels (Basic, Intermediate, Advanced); held as evidence rows with ksa blank.'),
    dict(level='learning scenarios', stated='', stated_where="No total printed; one 'In the Classroom' scenario under each Learner Expectation, pp. 28-43",
         extracted='0', explanation=f'Not extracted (examples, not competences). Counted in the file: {scenario_blocks} scenarios.'),
    dict(level='unlinked evidence', stated='', stated_where='',
         extracted=str(len(unlinked)),
         explanation=f'K/S/A statements printed in the file but not referenced by any competence mapping line; written to {FID}.unlinked-evidence.csv so that nothing is dropped silently.'),
]
for c in counts:
    c['framework_id'] = FID
write(f'{OUT}/{FID}.counts.csv', CNT_COLS, counts)

print('items', len(items), dict(per_dom))
print('evidence', len(evidence), 'K', nk, 'S', ns, 'A', na, 'LE', n_le, 'scenarios', scenario_blocks)
print('K use', dict(used_k)); print('S use', dict(used_s)); print('A use', dict(used_a))
print('unlinked', [(k, t[:60]) for k, t, l in unlinked])
print('list-page differences:', problems)
print('line-end hyphen joins:', sorted(set(hyph)))
for c in comps:
    print('-', c['domain'], c['no'], '|', c['statement'], '|', c['mapline'])
    for s in c['le']:
        print('     ', s)
