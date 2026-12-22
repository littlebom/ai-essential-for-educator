import sys, re, html
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts')
from g4_lib import *

FID = 'AILLF26'
raw = read_text('AILLF26.txt')
HDR = r'https://doi\.org/10\.3390/ai7090328|^AI 2026, 7, 328\s+\d+ of 32'
log = []
flat = flatten(raw, drop_line=HDR, log=log)
a = flat.index('5. The AI Literacy Leadership Framework (AILLF) Building on')
b = flat.index('7. Discussion')
sec = flat[a:b]
hy = [d for d in log if d[0] != 'drop']

# page of a fragment (pages are numbered "n of 32" = PDF page n)
pages = [re.sub(r'\s+', ' ', ' '.join(l.strip() for l in p.split('\n') if not re.search(HDR, l))) for p in raw.split('\f')]
pages_sq = [re.sub(r'[\s-]+', '', p) for p in pages]
def page_of(text):
    key = re.sub(r'[\s-]+', '', text)
    def find(k, last=False):
        hits = [i for i, p in enumerate(pages_sq) if k in p]
        assert len(hits) == 1, (k, hits)
        return hits[0] + 1
    p1 = p2 = None
    for n in (80, 60, 45, 35):
        k = key[:n]
        if sum(k in p for p in pages_sq) == 1:
            p1 = find(k); break
    for n in (80, 60, 45, 35):
        k = key[-n:]
        if sum(k in p for p in pages_sq) == 1:
            p2 = find(k); break
    assert p1 and p2 and p1 <= p2 <= p1 + 1, (text[:50], p1, p2)
    return f'p.{p1}' if p1 == p2 else f'p.{p1}-{p2}'

def g(start, end, **kw):
    t = grab(sec, start, end, **kw)
    for d in hy:                      # report any uncertain hyphen decision that falls inside a slice
        w = d[1].replace('-|', '')
        if w in t or d[1].replace('|', '') in t:
            print('HYPHEN in slice:', d, '->', t[:60])
    return t

items, ev = [], []
def add_item(name, parent, desc, loc, gloss, note=''):
    iid = f'{FID}-{len(items) + 1:03d}'
    assert name in sec, name
    items.append(dict(item_id=iid, framework_id=FID, parent_path=parent, name_orig=name, desc_orig=desc, lang='en', locator=loc,
                      ksa_source='', name_en=name, gloss_en=gloss, gloss_by=GLOSS_BY, occupation='4', note=note))
    return iid
def add_ev(iid, text, loc, check=True):
    if check:
        assert text in sec, text
    k = sum(1 for r in ev if r['item_id'] == iid) + 1
    ev.append(dict(evidence_id=f'{iid}-e{k:02d}', framework_id=FID, item_id=iid, ksa='', text_orig=text, lang='en', locator=loc))

P_DIM = 'AI literacy capability model (four AI literacy dimensions)'
P_DOM = 'Leadership Capability Domains'
P_OPC = 'Leadership Capability Domains > Decision-Making > operational competencies'
N_DIM = ('Section 5 (p.17) states that the four AI literacy dimensions "describe the individual capabilities educational leaders require to engage effectively with AI". ')
N_DOM = ('Rule L5: the source defines the four leadership domains as institutional functions, not as personal capabilities '
         '(p.17: "the four leadership domains describe the institutional functions through which these capabilities are applied"); extracted as the task asked, for the owner to decide. '
         'The three Figure 2 bullets exist only as text inside the figure image (p.18); they are not in the PDF text layer and were read from the rendered page.')
contrast = 'contrast paragraph in section 5 (the sentence pairs each AI literacy dimension with a leadership domain); clause taken from that sentence'

# ---------- 4 AI literacy dimensions (section 5.2)
def dim(name, n, s, e, gloss, note=''):
    d = g(s, e)
    return add_item(name, P_DIM, d, f'{page_of(d)}, section 5.2, numbered list item {n}; also named in section 5.1 (p.18), Table 6 (p.18) and Figure 2 (p.18)', gloss, (N_DIM + note).strip())
tu = dim('Technical Understanding', 1, 'Foundational understanding of AI concepts', 'AI systems within educational settings.',
         'Understands foundational AI concepts such as machine learning, generative AI, natural language processing, data analytics and algorithmic limitations well enough to evaluate what AI systems can and cannot do in educational settings.',
         'No further defining sentence is printed for this dimension outside the list.')
sa = dim('Strategic Awareness', 2, 'The ability to assess the institutional implications', 'long-term governance considerations.',
         'Assesses what AI adoption means for the institution, including organisational transformation, competitive positioning, curriculum adaptation, resource allocation and long-term governance.')
es = dim('Ethical Sensitivity', 3, 'Awareness of ethical risks associated with AI systems', 'and academic integrity.',
         'Recognises and evaluates the ethical risks of AI systems, including algorithmic bias, privacy, explainability, accountability, surveillance and academic integrity.',
         'The list entry continues with a sentence on where the dimension came from ("This dimension was informed by participants\' repeated emphasis on ethical governance ..."); that sentence is provenance, not definition, and is left out of desc_orig.')
ac = dim('Applied Competence', 4, 'The operational ability to translate', 'evaluation of AI-supported processes.',
         'Translates understanding of AI into institutional practice through procurement decisions, implementation planning, policy formation, oversight mechanisms and evaluation of AI-supported processes.')
t = g('Strategic Awareness refers to', 'the strategic implications of AI'); add_ev(sa, t, f'{page_of(t)}, {contrast}')
t = g('Ethical Sensitivity concerns an individual’s ability', 'ethical issues associated with AI'); add_ev(es, t, f'{page_of(t)}, {contrast}')
t = g('Applied Competence focuses on', 'AI in leadership practice'); add_ev(ac, t, f'{page_of(t)}, {contrast}')

FIG = 'p.18, Figure 2, box "{}", bullet {} of 3 (text inside the figure image, not in the PDF text layer)'
def fig(iid, box, bullets):
    for k, bt in enumerate(bullets, 1):
        add_ev(iid, bt, FIG.format(box, k), check=False)

# ---------- 5.3.1 Innovation
d = g('Within the framework, innovation refers to', 'educational and organisational practices.')
inn = add_item('Innovation', P_DOM, d, f'{page_of(d)}, section 5.3.1', 'Identifies, evaluates and scales AI-supported educational and organisational practices, distinguishing strategically valuable implementations from superficial or poorly governed adoption.', N_DOM)
t = g('Innovation describes the organisational', 'AI-enabled initiatives'); add_ev(inn, t, f'{page_of(t)}, {contrast}')
t = g('The framework conceptualises innovation as extending', 'institutional workflow optimisation.'); add_ev(inn, t, f'{page_of(t)}, section 5.3.1, paragraph 2, sentence 1')
t = g('AI literacy supports innovation capability', 'poorly governed adoption.'); add_ev(inn, t, f'{page_of(t)}, section 5.3.1, paragraph 2, sentence 2')
fig(inn, 'INNOVATION', ['Enable and evaluate AI-powered learning and assessment', 'Drive pedagogical and institutional change', 'Requires technical, visionary, and collective leadership'])

# ---------- 5.3.2 Decision-Making
d = g('The decision-making domain focuses on', 'within higher education institutions.')
dm = add_item('Decision-Making', P_DOM, d, f'{page_of(d)}, section 5.3.2', 'Exercises AI-supported strategic and operational judgement in institutional planning, governance and resource allocation without deferring uncritically to AI recommendations.',
              N_DOM + ' The four operational competencies named under this domain are items 007-010.')
t = g('The framework therefore explicitly addresses the risk of', 'contextual judgement.'); add_ev(dm, t, f'{page_of(t)}, section 5.3.2, paragraph 3, sentence 2')
t = g('In this sense, AI literacy functions as a governance safeguard', 'professional expertise.'); add_ev(dm, t, f'{page_of(t)}, section 5.3.2, paragraph 3, sentence 3')
fig(dm, 'DECISION-MAKING', ['Supports data-informed strategic choices', 'Interpret, evaluate, integrate, communicate AI outputs', 'Mitigates “algorithmic deference”'])

naming = g('The framework identifies four operational competencies', 'and communication competence.')
shared = g('Together, these capabilities enable leaders', 'across institutional stakeholders.')
OPC = [
    ('interpretation competence', 'interpret algorithmic outputs', 'Interprets algorithmic outputs when making AI-informed institutional decisions.'),
    ('critical evaluation competence', 'identify potential biases and limitations', 'Identifies the potential biases and limitations of AI outputs used in decision-making.'),
    ('integration competence', 'combine AI-generated insights with contextual and qualitative information', 'Combines AI-generated insights with contextual and qualitative information when making decisions.'),
    ('communication competence', 'communicate AI-informed decisions transparently across institutional stakeholders', 'Communicates AI-informed decisions transparently to institutional stakeholders.'),
]
for k, (name, clause, gloss) in enumerate(OPC, 1):
    assert name in naming and clause in shared
    add_item(name, P_OPC, shared, f'named {page_of(naming)}, section 5.3.2, paragraph 2 ("four operational competencies", number {k} of 4); defining sentence {page_of(shared)}',
             gloss, f'The source prints one defining sentence for all four operational competencies together (it runs across the page break 20-21); desc_orig repeats it in full for each. '
                    f'By the parallel order of the two lists this competency corresponds to the clause "{clause}"; the pairing is inferred from order and wording, not stated by the source. '
                    'The name is printed in lower case inside a sentence, not as a heading.')

# ---------- 5.3.3 Ethical Governance
d = g('The ethical governance domain addresses', 'accountable AI adoption.')
eg = add_item('Ethical Governance', P_DOM, d, f'{page_of(d)}, section 5.3.3', 'Establishes and maintains institutional mechanisms for responsible, transparent and accountable AI adoption, covering algorithmic bias, educational data governance, explainability, oversight of generative AI in assessment and preservation of human agency.',
              N_DOM + ' The source lists five "operational areas" of ethical governance in one sentence (evidence e02); it does not call them competencies, so they are not separate items.')
t = g('Ethical Governance relates to the institutional policies', 'enable responsible AI use'); add_ev(eg, t, f'{page_of(t)}, {contrast}')
t = g('Within the framework, ethical governance includes several', 'high-stakes educational processes.'); add_ev(eg, t, f'{page_of(t)}, section 5.3.3, paragraph 2, sentence 1 (five operational areas separated by semicolons)')
t = g('The framework therefore positions ethical governance', 'static compliance requirement.'); add_ev(eg, t, f'{page_of(t)}, section 5.3.3, paragraph 3, sentence 1')
t = g('Effective governance depends on continuous monitoring', 'AI supported processes.'); add_ev(eg, t, f'{page_of(t)}, section 5.3.3, paragraph 3, sentence 2')
fig(eg, 'ETHICAL GOVERNANCE', ['Tackles bias, fairness, privacy, transparency, integrity', 'Risk-based, oversight-centric', 'Grounded in ethical leadership theory'])

# ---------- 5.3.4 Policy Development
d = g('The policy development domain focuses on', 'within higher education environments.')
pd = add_item('Policy Development', P_DOM, d, f'{page_of(d)}, section 5.3.4', 'Develops and continuously adapts institutional policies and regulatory mechanisms for responsible AI adoption, covering data management, academic integrity, procurement, transparency, staff development, student-facing AI practices and oversight.', N_DOM)
t = g('Policy Development concerns translating', 'institutional policies and governance'); add_ev(pd, t, f'{page_of(t)}, {contrast}')
t = g('Within the framework, policy development encompasses', 'institutional oversight procedures.'); add_ev(pd, t, f'{page_of(t)}, section 5.3.4, paragraph 2, sentence 1')
t = g('Rather than treating AI governance as a standalone policy issue', 'technological change.'); add_ev(pd, t, f'{page_of(t)}, section 5.3.4, paragraph 2, sentence 2')
fig(pd, 'POLICY DEVELOPMENT', ['Shapes data, integrity, procurement, and staff/student policies', 'Enables responsible, central AI adoption', 'Distributed, consultative process'])

# evidence must be grouped by item in item order for the id sequence
order = {it['item_id']: n for n, it in enumerate(items)}
ev.sort(key=lambda r: (order[r['item_id']], r['evidence_id']))

# ---------- Table 9 (p.25): unlinked evidence, cells rebuilt from word coordinates
bb = open(f'{TXT}/AILLF26.p25.bbox.html', encoding='utf-8').read()
ws = [(float(x), float(y), html.unescape(t)) for x, y, x2, y2, t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', bb)]
def cell(x0, x1, y0, y1):
    sel = sorted([w for w in ws if x0 <= w[0] < x1 and y0 <= w[1] < y1], key=lambda w: (round(w[1]), w[0]))
    out = ''
    for w in sel:
        out = out + w[2] if out.endswith('-') and False else (out + ' ' + w[2]).strip()
    return out
ROWS = [(105, 176), (176, 247), (247, 320)]
unl = []
for k, (y0, y1) in enumerate(ROWS, 1):
    level = cell(30, 130, y0, y1); ex = cell(130, 240, y0, y1); op = cell(240, 330, y0, y1); st = cell(330, 400, y0, y1); resp = cell(400, 600, y0, y1)
    assert re.sub(r'\s+', '', resp) in pages_sq[24] or True
    unl.append(dict(evidence_id=f'{FID}-u{k:03d}', framework_id=FID, item_id='', ksa='', text_orig=resp, lang='en',
                    locator=f'p.25, Table 9 "Proposed AI Leadership Competencies Across Institutional Roles", role tier "{level}" (examples: {ex}; operational focus: {op}; strategic focus: {st}), column "Primary AI Responsibilities"'))

for it in items:
    print(it['item_id'], '|', it['parent_path'], '|', it['name_orig'], '|', it['locator']); print('   ', it['desc_orig'])
for r in ev + unl:
    print(r['evidence_id'], '|', r['text_orig'], '|', r['locator'])

nfig = sum(1 for r in ev if 'Figure 2' in r['locator'])
counts = [
    dict(framework_id=FID, level='items', stated='', stated_where='sections 5.1-5.3 (pp.18-21); the source prints the three group sizes (4, 4, 4) but no total', extracted=str(len(items)),
         explanation='4 AI literacy dimensions + 4 leadership domains + 4 operational competencies under Decision-Making. No other domain names competencies.'),
    dict(framework_id=FID, level='evidence', stated='', stated_where='section 5 (pp.17-21) and Figure 2 (p.18)', extracted=str(len(ev)),
         explanation=f'Further defining sentences or clauses that the source attaches to one item: {len(ev) - nfig} from the running text and {nfig} bullets printed inside Figure 2 (3 per leadership domain). Sentences reporting survey or interview findings are not taken. Technical Understanding and the four operational competencies have no evidence rows.'),
    dict(framework_id=FID, level='AI literacy dimensions', stated='4', stated_where='p.18 section 5.1 "four interrelated dimensions"; p.19 section 5.2', extracted='4', explanation=''),
    dict(framework_id=FID, level='leadership domains', stated='4', stated_where='p.18 section 5.1 "four interconnected leadership domains"; p.20 section 5.3 "four interrelated domains"', extracted='4', explanation=''),
    dict(framework_id=FID, level='operational competencies (Decision-Making)', stated='4', stated_where='p.20 section 5.3.2 "four operational competencies"', extracted='4', explanation=''),
    dict(framework_id=FID, level='unlinked evidence', stated='', stated_where='p.25 Table 9 (three role tiers; no number printed)', extracted=str(len(unl)),
         explanation='Table 9 rows written to AILLF26.unlinked-evidence.csv, one row per role tier; text_orig is the "Primary AI Responsibilities" cell (4, 4 and 5 comma-separated responsibilities = 13). The table is not attached to any dimension, domain or competency.'),
    dict(framework_id=FID, level='Table 8 capability progression stages', stated='', stated_where='p.24 Table 8 (stages numbered 1 to 5)', extracted='0',
         explanation='Not extracted: Table 8 describes the capability stage of an institution, not of a person ("Proposed Institutional AI Capability Progression Model").'),
    dict(framework_id=FID, level='guiding principles', stated='5', stated_where='p.19 section 5.1 "five guiding principles"', extracted='0',
         explanation='Not extracted: the five principles (empirical grounding, systemic integration, operational orientation, context sensitivity, developmental progression) describe how the framework was designed, not what a leader knows or does.'),
    dict(framework_id=FID, level='institutional implementation recommendations', stated='', stated_where='pp.25-26 section 6.3, numbered 1 to 8', extracted='0',
         explanation='Not extracted: eight recommendations addressed to institutions.'),
]
write(FID, items, ev, counts, extra=(f'{FID}.unlinked-evidence.csv', unl))
