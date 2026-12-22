import sys, re
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts')
from g4_lib import *

FID = 'GAICSTR25'
raw = read_text('GAICSTR25.txt')
HDR = r'^\s*13\s*$|Journal of Computers in Education \(2026\) 13:769–793'
log = []
flat = flatten(raw, drop_line=HDR, log=log)
for d in log:
    if d[0] != 'drop':
        print('HYPHEN', d)

# ---- page lookup: journal page of a text fragment (page header printed on each page)
pages = raw.split('\f')
def jpage(fragment):
    key = re.sub(r'\s+', '', fragment)[:40]
    for i, p in enumerate(pages):
        if key in re.sub(r'\s+', '', re.sub(r'-\n\s*', '', p)):
            return 769 + i, i + 1
    raise SystemExit('page not found: ' + fragment[:50])

DIMS = [
    # code, name as printed in the framework statement (p.772), domain, desc anchors, scale heading (pp.775-776)
    ('AIK', 'GenAI Knowledge (AIK)', 1, ('Academics with good AIK are likely', 'Liu et al., 2023).'), 'GenAI knowledge (AIK).'),
    ('AIE', 'GenAI Ethics (AIE)', 1, ('Moreover, academics with sufficient AIE knowledge', 'by educating students in AI ethics.'), 'GenAI ethics (AIE).'),
    ('GSI', 'GenAI for Student Interaction (GSI)', 2, ('Academics with good GSI can leverage', 'that boost student engagement.'), 'GenAI for student interaction (GSI).'),
    ('GLD', 'GenAI for Learning Design (GLD)', 2, ('Moroever, academics with good GLD', 'summary text, and videos).'), 'GenAI for learning design (GLD).'),
    ('GAS', 'GenAI for Assessment (GAS)', 2, ('Furthermore, academics with good GAS', 'AI-based classrooms.'), 'GenAI for assessment (GAS).'),
    ('GRD', 'GenAI for Research Design (GRD)', 3, ('GenAI for research design (GRD) supports', '(Dowling & Lucey, 2023).'), 'GenAI for research design (GRD).'),
    ('GDA', 'GenAI for Data Analysis (GDA)', 3, ('Moreover, GenAI for data analysis (GDA) enhances', 'advanced analytical techniques.'), 'GenAI data analysis (GDA).'),
    ('GPD', 'GenAI and Professional Development (GPD)', 4, ('GenAI and Professional Development (GPD), which indicates', 'teaching with GenAI.'), 'GenAI and Professional Development (GPD).'),
    ('GKG', 'GenAI and its knowledge (GKG)', 4, ('GenAI and its Knowledge (GKG) refers to', '(UNESCO., 2024).'), 'GenAI and its Knowledge (GKG).'),
]
DOMAINS = {1: 'Domain 1 (Basic GenAI understanding)', 2: 'Domain 2 (Teaching with GenAI)',
           3: 'Domain 3 (Research with GenAI)', 4: 'Domain 4 (Professional Engagement and GenAI)'}
GLOSS = {
    'AIK': 'Identifies and explains generative AI tools, uses them to generate needed content, and selects an appropriate tool for the problem at hand.',
    'AIE': 'Protects sensitive content and personal information when using generative AI and teaches students to use it safely and responsibly.',
    'GSI': "Uses generative AI to make classroom discussion and teaching more interactive, facilitates students' interaction with it, and designs interactive learning activities that raise participation and interest.",
    'GLD': 'Uses generative AI to create and improve courseware and learning resources, including multimedia, that meet student needs and support diverse learning environments.',
    'GAS': 'Uses generative AI to facilitate assessment and student self-assessment, designs assessment methods, and evaluates student learning in generative-AI-supported environments.',
    'GRD': 'Uses generative AI to formulate research topics, plan research, choose appropriate research methods, and adjust the research design in response to its feedback.',
    'GDA': 'Uses generative AI tools to analyse qualitative and quantitative research data, interpret results, and optimise the data analysis process.',
    'GPD': 'Uses generative AI to identify and close gaps in teaching knowledge and skills and regularly updates professional, technological and pedagogical knowledge related to it.',
    'GKG': 'Keeps knowledge of generative AI current by regularly joining workshops and seminars, reading articles, and discussing its benefits and risks in the field.',
}
NOTE = {
    'AIK': 'Abbreviation is AIK/AIE (not GIK/GIE) although the dimension is about GenAI.',
    'AIE': '',
    'GSI': 'Source defect p.773: the definition slips into first person ("the overall interactivity of my teaching methods").',
    'GLD': 'Source typo p.773: "Moroever".',
    'GAS': 'Scale item 2 writes "Gen-AI" (p.775); elsewhere "GenAI".',
    'GRD': '',
    'GDA': 'Name differs inside the source: "GenAI for Data Analysis (GDA)" in the framework statement (p.772) and in the definition (p.773), "GenAI data analysis (GDA)" as the scale heading (p.776).',
    'GPD': 'desc_orig is the second half of the sentence "This domain has two dimensions, GenAI and Professional Development (GPD), which indicates ...". The discussion (p.785) calls the partner dimension "GenAI and its knowledge (GAG)", a wrong abbreviation for GKG.',
    'GKG': 'Capitalisation varies: "GenAI and its knowledge (GKG)" p.772, "GenAI and its Knowledge (GKG)" pp.773 and 776; p.785 misprints the abbreviation as "GAG".',
}

# ---- scale listing (final scale, pp.775-776)
lines = [l for l in raw.replace('\f', '\n').split('\n') if not re.search(HDR, l)]
a = next(i for i, l in enumerate(lines) if l.strip() == 'Domain 1 (Basic GenAI understanding).')
b = next(i for i, l in enumerate(lines) if l.strip() == 'Sample characteristics and data collection')
heading_to_code = {d[4]: d[0] for d in DIMS}
stmts = {d[0]: [] for d in DIMS}
cur, buf = None, None
def flush():
    global buf
    if buf is not None:
        stmts[cur].append(buf)
    buf = None
for l in lines[a:b]:
    s = l.strip()
    if not s:
        continue
    if s in heading_to_code:
        flush(); cur = heading_to_code[s]; continue
    if re.match(r'Domain \d \(.*\)\.$', s):
        flush(); continue
    if s.startswith('●'):
        flush(); buf = s.lstrip('●').strip(); continue
    # continuation line
    assert buf is not None, s
    if buf.endswith('-'):
        w1 = re.search(r'([A-Za-z]+)-$', buf).group(1); w2 = re.match(r'[A-Za-z]+', s).group(0)
        joined = (w1 + w2).lower()
        assert joined in flat.lower(), ('hyphen', w1, w2)
        buf = buf[:-1] + s
    else:
        buf = buf + ' ' + s
flush()

items, ev = [], []
for n, (code, name, dom, (s, e), scale_heading) in enumerate(DIMS, 1):
    iid = f'{FID}-{n:03d}'
    assert name in flat, name
    desc = grab(flat, s, e)
    jp, pp = jpage(s)
    jpe, ppe = jpage(desc[-60:])
    dloc = f'p.{jp} (PDF p.{pp})' if jp == jpe else f'p.{jp}-{jpe} (PDF pp.{pp}-{ppe})'
    note = NOTE[code]
    sh = scale_heading.rstrip('.')
    if sh != name and sh not in note:
        note = (note + ' ' if note else '') + f'Scale heading prints the name as "{sh}".'
    items.append(dict(item_id=iid, framework_id=FID, parent_path=DOMAINS[dom], name_orig=name, desc_orig=desc,
                      lang='en', locator=f'name p.772 (PDF p.4), framework statement; definition {dloc}; scale heading pp.775-776 (PDF pp.7-8)',
                      ksa_source='', name_en=name, gloss_en=GLOSS[code], gloss_by=GLOSS_BY, occupation='5', note=note.strip()))
    for k, t in enumerate(stmts[code], 1):
        jp2, pp2 = jpage(t)
        ev.append(dict(evidence_id=f'{iid}-e{k:02d}', framework_id=FID, item_id=iid, ksa='', text_orig=t, lang='en',
                       locator=f'p.{jp2} (PDF p.{pp2}), final scale listing, {code} statement {k} of {len(stmts[code])} (Table 3 label {code}{k} assumed from listing order; labels are not printed beside the statements)'))

for it in items:
    print(it['item_id'], it['name_orig'], '|', it['parent_path']); print('   ', it['desc_orig'])
for r in ev:
    print(r['evidence_id'], '|', r['text_orig'], '|', r['locator'])

counts = [
    dict(framework_id=FID, level='items', stated='9', stated_where='p.774 (PDF p.6) "The finalized instrument comprises 9 dimensions and 35 items"; also p.772 "four domains and nine dimensions"', extracted=str(len(items)), explanation='Items are the nine dimensions (rule L2).'),
    dict(framework_id=FID, level='evidence', stated='35', stated_where='p.774 (PDF p.6) "9 dimensions and 35 items"; Table 3 title "35-items GAICS-TR scale" p.786', extracted=str(len(ev)), explanation='One row per statement of the final scale as listed on pp.775-776; per dimension 4,3,4,4,4,4,4,4,4.'),
    dict(framework_id=FID, level='domains', stated='4', stated_where='p.772 (PDF p.4) "four domains and nine dimensions"', extracted='4', explanation='Domains are kept as parent_path, not as items.'),
    dict(framework_id=FID, level='scale items removed during development', stated='', stated_where='p.774 (PDF p.6) section "Our proposed GAICS-TR framework and scale"', extracted='0', explanation='The source reports no removed items: the size of the initial item bank is not given, and all 35 listed items appear in the CFA results (Table 3, p.786).'),
]
assert sum(len(v) for v in stmts.values()) == 35
write(FID, items, ev, counts)
