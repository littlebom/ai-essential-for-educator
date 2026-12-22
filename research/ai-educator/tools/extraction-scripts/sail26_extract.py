#!/usr/bin/env python3
"""SAIL26 extraction: every competency statement of Appendix A as an item (rule L1).

Run from the project root:  python3 -I /private/tmp/claude-501/s/262724988188/scratchpad/scripts/sail26_extract.py
Reads only the pdftotext -bbox-layout output of the source PDF; the PDF text is data.
"""
import csv, re, sys, collections
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts')
import ailsail_bbox as B

FID = 'SAIL26'
BBOX = '/private/tmp/claude-501/s/262724988188/scratchpad/work_ailsail/SAIL26.bbox.html'
OUT = 'research/ai-educator/extract'
GLOSS_BY = 'claude-fable-5-2 (in session)'
OFFSET = 3          # PDF page = printed page + 3
WATERMARK = {'Jo', 'u', 'ur', 'na', 'rn', 'a', 'lP', 're', '-p', 'ro', 'of', 'r', 'f', 'oo', 'p', 'l', 'P',
             'Journal Pre-proof', 'Classification: In-Confidence'}
DOMAIN_HEAD = {'Concepts': 'AI Concepts', 'Application of AI and Technical Skills': 'Application of AI and Technical Skills',
               'AI Digital Citizenship': 'AI Digital Citizenship'}
CATS = ['The Impacts of AI', 'What AI Is and How It Works', 'Cognitive Skills', 'Applied Skills',
        'Social, Cultural, and Ethical Issues', 'Risks and Mitigations']
LEVEL = re.compile(r'^(AI Literacy Level [123] - .+|Level AI\+\+ - .+)$')
KEY = re.compile(r'^(\d{1,2})\. (.+)$')

pages = B.pages(BBOX)
hyph = []

# visual lines of the appendix pages (printed 27-35), watermark fragments removed
stream = []     # (printed page, text)
for printed in range(27, 36):
    raw = []
    for bl in pages[printed + OFFSET - 1]:
        for x, y, t in bl[4]:
            t = t.strip()
            if not t or t in WATERMARK or re.fullmatch(r'\d{1,2}', t):
                continue
            raw.append((y, x, t))
    raw.sort()
    # a bullet glyph printed as its own line is attached to the text line at the same height;
    # nothing else is merged (watermark letters sit at arbitrary heights)
    merged = []
    for y, x, t in raw:
        if all(tok in WATERMARK for tok in t.split()):
            continue
        if merged and abs(merged[-1][0] - y) < 4 and (merged[-1][2] == '●' or t == '●'):
            a, b = (merged[-1][2], t) if merged[-1][1] <= x else (t, merged[-1][2])
            merged[-1] = (merged[-1][0], min(merged[-1][1], x), a + ' ' + b)
        else:
            merged.append((y, x, t))
    for y, x, t in merged:
        stream.append((printed, t))

start = next(i for i, (p, t) in enumerate(stream) if t == 'Appendix A: The SAIL Framework')
end = next(i for i, (p, t) in enumerate(stream) if t.startswith('Declaration of interests')) if any(
    t.startswith('Declaration of interests') for p, t in stream) else len(stream)
stream = stream[start + 1:end]

rows = []       # dict(level, domain, category, keyno, keyname, text, pages)
level = domain = cat = None
key = None
cur = None
leveldesc = collections.OrderedDict()
for printed, t in stream:
    if LEVEL.match(t):
        level, domain, cat, key, cur = t, None, None, None, None
        leveldesc[level] = []
        continue
    if t in DOMAIN_HEAD:
        domain, cur = DOMAIN_HEAD[t], None
        continue
    if t in CATS:
        cat, cur = t, None
        continue
    m = KEY.match(t)
    if m and not t.startswith('●'):
        key, cur = (int(m.group(1)), m.group(2)), None
        continue
    if t.startswith('●'):
        cur = dict(level=level, domain=domain, category=cat, keyno=key[0], keyname=key[1],
                   lines=[t.lstrip('●').strip()], pages=[printed])
        rows.append(cur)
        continue
    if cur is not None:
        cur['lines'].append(t)
        if printed not in cur['pages']:
            cur['pages'].append(printed)
    elif level and domain is None:
        leveldesc[level].append(t)
    else:
        raise SystemExit(f'unplaced line p.{printed}: {t!r}')

for r in rows:
    r['text'] = B.join([l for l in r['lines'] if l], hyph)

LEVELS = list(leveldesc)
assert len(LEVELS) == 4, LEVELS
assert len(rows) == 116, len(rows)
# every level has key ideas 1..29 exactly once, in order
for lv in LEVELS:
    assert [r['keyno'] for r in rows if r['level'] == lv] == list(range(1, 30)), lv

# canonical key-idea names = the names printed at Level 1 (same as Figure 3); record variants
canon = {r['keyno']: r['keyname'] for r in rows if r['level'] == LEVELS[0]}
struct = {r['keyno']: (r['domain'], r['category']) for r in rows if r['level'] == LEVELS[0]}
for r in rows:
    assert (r['domain'], r['category']) == struct[r['keyno']], r

L = {LEVELS[0]: 1, LEVELS[1]: 2, LEVELS[2]: 3, LEVELS[3]: 4}
G = {1: {}, 2: {}, 3: {}, 4: {}}
G[1] = {
 1: "Recognises key problems in how people relate to AI, such as bias, fabricated outputs and unquestioning use.",
 2: "Points out everyday uses of AI and gives examples of its effects on particular sectors.",
 3: "Explains basic AI concepts and tells AI apart from other technologies.",
 4: "Gives examples of how AI has changed different sectors.",
 5: "Acknowledges Indigenous knowledge, worldviews and values as they relate to technology.",
 6: "States the meaning of common AI terms and spots typical AI features.",
 7: "Distinguishes AI from non-AI and describes basic types such as rule-based versus machine-learning and generative versus discriminative systems.",
 8: "Explains with simple examples what part data plays in AI systems.",
 9: "Identifies AI features and describes how they are applied and how they interact.",
 10: "Recognises when using AI is or is not appropriate.",
 11: "Shows awareness that AI can be inaccurate and uses simple ways to check its outputs.",
 12: "Connects AI literacy with wider digital literacies while taking account of unequal access to technology, skills and learning opportunities.",
 13: "Uses AI for simple research tasks such as literature reviews and evaluates how well it supports them.",
 14: "Chooses and uses simple AI tools for particular tasks.",
 15: "Uses AI tools to reach personal, learning or work goals.",
 16: "Uses AI tools for simple tasks and reflects on what they produce.",
 17: "Recognises examples of AI projects and what they are for.",
 18: "Recognises different AI technologies such as machine learning, natural language processing and computer vision.",
 19: "Recognises that AI systems rely on data and names examples of data used by everyday AI applications.",
 20: "Recognises possible benefits and challenges of AI for society.",
 21: "Identifies common ethical concerns about AI, including bias, fairness and transparency.",
 22: "Explains how AI relates to culture and values.",
 23: "Explains how bias arises in AI systems.",
 24: "Recognises that AI needs governance and oversight.",
 25: "Recognises that AI can affect different groups unequally.",
 26: "Identifies risks that AI systems pose, such as to privacy and security or through fraud and misuse.",
 27: "Describes simple ways to reduce AI risks, such as safe passwords and privacy settings.",
 28: "Behaves responsibly when using AI tools and recognises possible misuse.",
 29: "Discusses how AI affects cultural diversity and identifies risks of cultural bias.",
}
G[2] = {
 1: "Discusses how AI systems meet the needs of people and organisations.",
 2: "Discusses opportunities and risks of adopting AI in particular contexts and how access to AI affects participation in education, work and civic life.",
 3: "Understands how algorithms work and how AI tools and applications use them.",
 4: "Shows understanding of the part AI plays in a particular situation.",
 5: "Describes how AI can support Indigenous aspirations for education, health and cultural preservation.",
 6: "Uses AI terminology to explain how models are trained, covering steps such as input, training and output.",
 7: "Compares the main features of different AI approaches.",
 8: "Identifies and discusses different data sources and their quality, bias and representativeness.",
 9: "Explains how AI changes tasks, work and systems.",
 10: "Discusses how AI can help with decision-making and problem-solving.",
 11: "Discusses transparency and explainability in AI and why they are important.",
 12: "Demonstrates computational thinking skills that are relevant to AI.",
 13: "Explores and discusses AI research outputs and what they imply.",
 14: "Determines which AI methods or tools best suit different problems or contexts.",
 15: "Uses AI tools across disciplines and creates simple AI applications that promote equitable outcomes.",
 16: "Uses, adapts or combines AI tools to build basic applications.",
 17: "Contributes to simple AI projects with basic tools or datasets.",
 18: "Explains the core machine learning approaches and where they are applied.",
 19: "Explains how datasets, including training and testing sets, are used and transformed to build AI models.",
 20: "Explores how AI affects social norms, work, creativity and participation.",
 21: "Gives examples of ethical issues in different AI use cases.",
 22: "Explores how AI affects Indigenous and disadvantaged groups.",
 23: "Evaluates how the quality and sources of data shape bias in models.",
 24: "Describes examples of AI policies or regulations in practice.",
 25: "Explores how access to and use of AI differ across socio-economic, cultural and geographic contexts.",
 26: "Assesses risks of data use in AI, including accuracy, relevance, storage and possible misuse.",
 27: "Applies strategies such as consent and data-sharing policies to protect personal rights and privacy when interacting with AI.",
 28: "Applies ethical frameworks to evaluate AI's impact on individuals and society with attention to fairness and justice.",
 29: "Recognises how AI can affect minority cultures and applies principles of Indigenous data sovereignty.",
}
G[3] = {
 1: "Discusses the roles people and organisations play in developing and deploying AI.",
 2: "Evaluates current and potential uses and harms of AI across disciplines and analyses how global inequities determine who builds AI and who bears its risks.",
 3: "Evaluates AI models, including their fairness across populations, and creates design principles for AI in a given context.",
 4: "Shows understanding of the role of AI across interdisciplinary fields.",
 5: "Evaluates critically whether AI systems align with Indigenous data sovereignty.",
 6: "Evaluates how deep learning and other architectures determine what models can and cannot do.",
 7: "Evaluates the strengths, limitations and suitable contexts of different AI systems.",
 8: "Evaluates how AI systems tackle problems, how their algorithms are developed and how they learn patterns from large datasets.",
 9: "Evaluates how AI adoption affects workers differently across industries, with attention to benefits, mitigation of limitations, equity and the sharing of benefits.",
 10: "Evaluates how suitable and useful AI technologies are for given tasks.",
 11: "Evaluates approaches for improving transparency, explainability and accountability in AI.",
 12: "Demonstrates data literacy, including data privacy, management and governance.",
 13: "Learns and applies new AI concepts, tools and techniques independently.",
 14: "Evaluates and implements creative approaches to applying AI in different contexts.",
 15: "Develops AI projects using scripts, tools and libraries.",
 16: "Carries out the steps of AI model development: training, testing, validation and deployment.",
 17: "Assesses how human-centred design principles shape AI projects.",
 18: "Evaluates how algorithms and data underpin AI approaches and how suitable those approaches are.",
 19: "Processes and manages data for AI applications with appropriate tools, including cleaning, preparation and validation.",
 20: "Analyses critically the approaches used to reduce societal and ethical risks of AI.",
 21: "Evaluates ethical challenges in designing and implementing AI.",
 22: "Analyses how AI design decisions can reinforce or disrupt structural inequities such as racism, sexism and class bias.",
 23: "Analyses the effects of bias and proposes strategies for building diverse datasets.",
 24: "Discusses the impact of AI on governance and policy using a principles-based approach.",
 25: "Evaluates AI systems critically for equity, fairness and accessibility.",
 26: "Evaluates current risks of implementing AI, including those in human-AI interaction, intellectual property and societal impact.",
 27: "Implements strategies that make AI systems safer, more secure and more reliable while ensuring ethical data collection and management.",
 28: "Questions the assumptions and limitations of AI tools with a critical mindset.",
 29: "Advocates for inclusive AI applications that meet diverse user needs and avoid discriminatory effects.",
}
G[4] = {
 1: "Designs and implements AI strategies that lead ethical governance and help shape AI policy and standards.",
 2: "Explores the implications of future AI technologies and state-of-the-art developments.",
 3: "Analyses the impact of advanced computing concepts and future technical directions.",
 4: "Shows understanding of the state of the art in AI and its future directions, including benefits and potential risks.",
 5: "Co-develops AI initiatives with Indigenous communities and embeds relevant cultural principles in governance and design.",
 6: "Masters advanced AI concepts and applies them to novel or domain-specific systems.",
 7: "Designs or adapts AI solutions that use system types suited to specific domains or problems.",
 8: "Applies advanced data practices such as exploration, cleaning, feature extraction and model validation when developing or adapting AI systems.",
 9: "Designs and evaluates end-to-end AI processes from data through lifecycle management.",
 10: "Explores and critiques emerging research directions in AI.",
 11: "Applies ethical considerations such as transparency, explainability and fairness to AI practice and governance.",
 12: "Keeps learning continually about the ethical, societal and technological aspects of AI.",
 13: "Contributes to AI research through exploration, hypothesis generation and scholarly engagement while respecting cultural values in knowledge creation.",
 14: "Designs and delivers AI projects with measurable outcomes and analyses and reports the findings.",
 15: "Builds real-world AI applications with advanced programming and AI techniques.",
 16: "Designs, implements, fine-tunes and troubleshoots advanced AI models using frameworks.",
 17: "Manages and leads AI projects, working with teams and applying coding and software expertise.",
 18: "Applies AI frameworks and principles to solve complex problems.",
 19: "Designs and implements data pipelines for AI systems, including integration, feature engineering and optimisation.",
 20: "Anticipates future directions of AI and proposes socially conscious guidelines.",
 21: "Applies and tests principles-based ethical frameworks in practice.",
 22: "Leads inclusive AI development that respects cultural values.",
 23: "Demonstrates and critiques deliberate bias in AI in order to raise ethical awareness.",
 24: "Contributes to developing policies and guidelines for the ethical and safe use of AI.",
 25: "Leads AI initiatives that promote equity, social justice and inclusive design.",
 26: "Anticipates and analyses future AI risks such as advanced cybersecurity threats and malicious use, weighing benefits against possible harms.",
 27: "Designs and builds safeguards into AI systems to reduce psychological, societal and security risks in diverse contexts.",
 28: "Takes a safety-first, equitable and accessible approach to AI development and accepts responsibility for system impacts and long-term consequences.",
 29: "Leads the design and implementation of inclusive AI systems that respect cultural diversity and social justice.",
}

items = []
variants = []
for n, r in enumerate(rows, 1):
    lv = L[r['level']]
    notes = []
    if r['keyname'] != canon[r['keyno']]:
        variants.append((r['level'], r['keyno'], r['keyname'], canon[r['keyno']]))
        notes.append(f"Key idea is printed at this level as '{r['keyno']}. {r['keyname']}'; Figure 3 and Level 1 print '{r['keyno']}. {canon[r['keyno']]}' (used in parent_path).")
    if lv == 4:
        notes.append("Level AI++ is defined by the source as beyond AI literacy (expertise for AI specialists); extracted under rule L5 for the owner to decide.")
    if ';' in r['text']:
        notes.append("One bullet holding two statements joined by ';'; kept as one item.")
    if not r['text'].endswith('.'):
        notes.append('Source prints no full stop at the end of this statement.')
    if r['domain'] == 'AI Concepts':
        notes.append("Domain heading in Appendix A is 'Concepts'; section 5.2 and Figures 2-3 name it 'AI Concepts'.")
    pp = r['pages']
    ploc = f"p. {pp[0]} (PDF p. {pp[0] + OFFSET})" if len(pp) == 1 else f"pp. {pp[0]}-{pp[-1]} (PDF pp. {pp[0] + OFFSET}-{pp[-1] + OFFSET})"
    items.append(dict(
        item_id=f'{FID}-{n:03d}', framework_id=FID,
        parent_path=f"{r['domain']} > {r['category']} > {r['keyno']}. {canon[r['keyno']]} > {r['level']}",
        name_orig=r['text'], desc_orig='', lang='en',
        locator=f"Appendix A, {r['level'].split(' - ')[0]}, key idea {r['keyno']}, {ploc}",
        ksa_source='', name_en=r['text'], gloss_en=G[lv][r['keyno']], gloss_by=GLOSS_BY, occupation='core',
        note=' '.join(notes)))

ITEM_COLS = ['item_id', 'framework_id', 'parent_path', 'name_orig', 'desc_orig', 'lang', 'locator',
             'ksa_source', 'name_en', 'gloss_en', 'gloss_by', 'occupation', 'note']
EV_COLS = ['evidence_id', 'framework_id', 'item_id', 'ksa', 'text_orig', 'lang', 'locator']
CNT_COLS = ['framework_id', 'level', 'stated', 'stated_where', 'extracted', 'explanation']


def write(path, cols, data):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(data)


write(f'{OUT}/{FID}.items.csv', ITEM_COLS, items)
write(f'{OUT}/{FID}.evidence.csv', EV_COLS, [])

per_cat = collections.OrderedDict()
for r in rows:
    per_cat.setdefault((r['domain'], r['category']), collections.Counter())[L[r['level']]] += 1
cat_txt = '; '.join(f"{c} {sum(v.values())} ({len([k for k in struct if struct[k] == (d, c)])} key ideas x 4 levels)" for (d, c), v in per_cat.items())
per_level = collections.Counter(L[r['level']] for r in rows)
counts = [
    dict(level='domains', stated='3', stated_where="Section 5.2, p. 14 (PDF p. 17): 'three domains of AI literacy'; Figure 2, p. 15",
         extracted=str(len({r['domain'] for r in rows})), explanation='Parent level, not items.'),
    dict(level='categories', stated='6', stated_where="Section 5.2, p. 14 (PDF p. 17): 'The six categories of the framework'; Figure 2, p. 15",
         extracted=str(len(per_cat)), explanation='Parent level, not items.'),
    dict(level='levels', stated='4', stated_where="Section 5.1 and Figure 1, pp. 13-14 (PDF pp. 16-17): 'the four (three plus one) levels'",
         extracted=str(len(LEVELS)), explanation='Three AI literacy levels plus AI++ (Beyond AI Literacy); the level is the last part of parent_path.'),
    dict(level='key ideas', stated='', stated_where="No total printed; key ideas are numbered 1-29 in Figure 3 (p. 16, an image) and in Appendix A; the text refers to 'key idea # 29' (p. 18)",
         extracted=str(len(canon)), explanation='Parent level (third part of parent_path), not items. Each key idea carries one competency statement at each of the 4 levels.'),
    dict(level='items', stated='', stated_where='No number of competencies is printed in the article',
         extracted=str(len(items)),
         explanation=(f"Every bulleted competency statement of Appendix A (pp. 27-35) is one item (rule L1): 29 key ideas x 4 levels = {len(items)}. "
                      f"Per level: Level 1 {per_level[1]}, Level 2 {per_level[2]}, Level 3 {per_level[3]}, AI++ {per_level[4]} "
                      f"(so {per_level[1] + per_level[2] + per_level[3]} within AI literacy and {per_level[4]} that the source places beyond AI literacy). "
                      f"Per category: {cat_txt}.")),
    dict(level='evidence', stated='', stated_where='', extracted='0',
         explanation='The source prints nothing below the competency statement (no indicators, descriptors or examples), so there are no evidence rows.'),
]
for c in counts:
    c['framework_id'] = FID
write(f'{OUT}/{FID}.counts.csv', CNT_COLS, counts)

print('items', len(items))
print('per level', dict(per_level))
for (d, c), v in per_cat.items():
    print(f'  {d} > {c}:', dict(v), 'total', sum(v.values()))
print('key idea name variants:', variants)
print('line-end hyphen joins:', sorted(set(hyph)))
print('level descriptions:')
for k, v in leveldesc.items():
    print('  ', k, '|', B.join(v)[:90])
print('no full stop:', [(i['item_id'], i['name_orig']) for i in items if not i['name_orig'].endswith('.')])
for i in items:
    print(i['item_id'], '|', i['parent_path'], '|', i['name_orig'], '|', i['locator'])
