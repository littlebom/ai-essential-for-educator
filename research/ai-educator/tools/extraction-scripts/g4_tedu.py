import sys, re
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts')
from g4_lib import *

FID = 'TEDU-AIL26'
raw = read_text('TEDU-AIL26.raw.txt')
raw = re.sub(r'Frontiers in Education \d\d frontiersin\.org', '\n', raw)
log = []
# Frontiers sets justified text without automatic hyphenation: every line-end hyphen is a real hyphen
flat = flatten(raw, drop_line=r'^Caspari-Sadeghi 10\.3389/feduc\.2026\.1745768$', keep_hyphen_always=True, log=log)
sec = flat[flat.index('4.2 B. Specifying AI literacy competencies'):flat.index('4.3 Implementation phase')]
for d in log:
    if d[1].replace('-|', '-') in sec:
        print('HYPHEN in section 4.2:', d)

def g(start, end, **kw):
    return grab(sec, start, end, **kw)

def split_top(s):
    """split on commas outside parentheses"""
    out, depth, cur = [], 0, ''
    for ch in s:
        if ch == '(': depth += 1
        if ch == ')': depth -= 1
        if ch == ',' and depth == 0:
            out.append(cur.strip()); cur = ''
        else:
            cur += ch
    out.append(cur.strip())
    return out

# names: headings as printed (without the roman numeral), p.05-06
H = ['(I) Foundational knowledge of AI', '(II) AI Application or AI-enhanced teaching', '(III) Evaluation & AI ethics']
for h in H:
    assert sec.count(h) == 1, h
SENT = 'three core competencies: (I) foundational knowledge of AI, (II) application or AI-enhanced teaching, and (III) evaluation and AI ethics.'
assert SENT in sec

items, ev = [], []
def add_item(n, name, desc, loc, gloss, note):
    iid = f'{FID}-{n:03d}'
    assert name in sec and desc in sec
    items.append(dict(item_id=iid, framework_id=FID, parent_path='AI literacy curriculum for teacher educators > Design phase > B. Specifying AI literacy competencies (core competencies)',
                      name_orig=name, desc_orig=desc, lang='en', locator=loc, ksa_source='', name_en=name, gloss_en=gloss,
                      gloss_by=GLOSS_BY, occupation='5', note=note))
    return iid
def add_ev(iid, text, loc):
    assert text in sec, text
    k = sum(1 for r in ev if r['item_id'] == iid) + 1
    ev.append(dict(evidence_id=f'{iid}-e{k:02d}', framework_id=FID, item_id=iid, ksa='', text_orig=text, lang='en', locator=loc))

# ---------- (I)
i1 = add_item(1, 'Foundational knowledge of AI',
              g('This component or module provides', 'basic understanding of AI.'),
              'p.05, section 4.2, heading "(I) Foundational knowledge of AI"',
              'Understands basic AI concepts, including definitions and types of AI, its history and subfields, data and machine learning techniques, and the applications of AI in education.',
              'Heading and the announcing sentence (p.05) agree on the name; section 4.5 (p.07) calls it "AI Foundation". '
              'Source defect p.05: a stray bullet sign "•" stands inside the topic sentence before "The history and evolution of AI". '
              'Not taken as evidence: the second paragraph (all educators should acquire the basic knowledge; advanced AI literacy may need mathematics, statistics and data science).')
topics = g('definitions and types of AI', 'pedagogical games)')
t1 = [t[2:].strip() if t.startswith('• ') else t for t in split_top(topics)]
assert len(t1) == 9, t1
for k, t in enumerate(t1, 1):
    add_ev(i1, t, f'p.05, section 4.2 (I), topic {k} of 9 in the sentence "Topics to be covered may involve, but not limited to: ..."')

# ---------- (II)
i2 = add_item(2, 'AI Application or AI-enhanced teaching',
              g('This component equips teacher educators', 'instruction effectively.'),
              'p.05, section 4.2, heading "(II) AI Application or AI-enhanced teaching"',
              "Integrates AI tools and generative AI platforms into subject-specific teaching to generate content, support the teacher's work and support students, and writes effective prompts.",
              'Name differs inside the source: the announcing sentence (p.05) says "(II) application or AI-enhanced teaching", the heading "(II) AI Application or AI-enhanced teaching", section 4.5 (p.07) "AI use and applications". '
              'Source defects in the "Teacher support" bullet: "automated grading" appears twice and "lessen plan" stands for lesson plan. '
              'Not taken as evidence (general discussion, p.06): effective prompting requires experimentation, clarity and patience; tool selection should be pedagogically driven; educators should adopt a reflective stance toward AI tools.')
lead2 = 'Key topics include working with tools, software solutions, and GenAI platforms which support the following activities:'
assert lead2 in sec
bul = sec[sec.index(lead2) + len(lead2):sec.index('Several studies highlighted')]
b2 = [b.strip() for b in bul.split('•') if b.strip()]
assert len(b2) == 3, b2
for k, t in enumerate(b2, 1):
    add_ev(i2, t, f'p.05, section 4.2 (II), bullet {k} of 3 under "Key topics include working with tools, software solutions, and GenAI platforms which support the following activities:"')
add_ev(i2, g('Several studies highlighted the significance of prompt engineering', 'Perplexity, Grok, and others.'),
       'p.05-06, section 4.2 (II), paragraph after the bullets: prompt engineering named "a key skill" (italic in the source) with its defining sentence; the text runs across the page break')

# ---------- (III)
i3 = add_item(3, 'Evaluation & AI ethics',
              g('To avoid reducing educators to passive consumers', '(White and Scott, 2024).'),
              'p.06, section 4.2, heading "(III) Evaluation & AI ethics"; sub-headings 4.2.1 AI evaluation and 4.2.2 AI ethics',
              'Judges AI critically by verifying AI-generated content against its known limitations and by recognising the ethical and societal implications of AI such as bias, transparency, privacy and misuse.',
              'Name differs inside the source: the announcing sentence (p.05) says "(III) evaluation and AI ethics", the heading "(III) Evaluation & AI ethics", section 4.5 (p.07) "AI Evaluation and Ethics". '
              'The source divides this competency into two named areas with their own numbered headings, 4.2.1 AI evaluation and 4.2.2 AI ethics, and calls AI ethics "This competency"; under rule L1 these two could be items of their own. They are kept here as evidence groups because the task fixed the items at the three core competencies. '
              'Source defect p.06: "for and historically marginalized or systematically excluded groups" (words missing after "for"). '
              'Splitting "privacy, data protection" into two topics and keeping "AI\'s impact on agency, autonomy, and well-being" as one is a reading of an ambiguous comma list.')
add_ev(i3, g('Educators should learn to critically assess', 'at the face value.'), 'p.06, section 4.2.1 AI evaluation, sentence 1 of 3')
lead = 'AI evaluation literacy enables educators to critically reflect on AI outputs by understanding AI limitations such as '
assert lead in sec
lim = g('hallucination (i.e.,', 'algorithmic accuracy')
l3 = split_top(lim)
assert len(l3) == 3 and l3[2].startswith('and '), l3
l3[2] = l3[2][4:]
for k, t in enumerate(l3, 1):
    add_ev(i3, t, f'p.06, section 4.2.1 AI evaluation, sentence 2 of 3, AI limitation {k} of 3 after "{lead.strip()}"')
add_ev(i3, g('Educators should use this critical literacy', '(Peng et al., 2023; Stahl and Eke, 2024).'), 'p.06, section 4.2.1 AI evaluation, sentence 3 of 3')
add_ev(i3, g('This competency addresses ethical', 'implications of AI technologies.'), 'p.06, section 4.2.2 AI ethics, sentence 1 of 2')
eth = g('fairness and algorithmic bias', 'malicious uses of AI')
parts = split_top(eth)
# parts: fairness..., transparency..., privacy, data protection, AI's impact on agency, autonomy, and well-being, environmental..., and malicious...
assert len(parts) == 9, parts
e7 = [parts[0], parts[1], parts[2], parts[3], g('AI’s impact on agency', 'and well-being'), parts[7], parts[8][4:]]
assert parts[4].startswith('AI’s impact on agency') and parts[6] == 'and well-being' and parts[8].startswith('and ')
for k, t in enumerate(e7, 1):
    add_ev(i3, t, f'p.06, section 4.2.2 AI ethics, sentence 2 of 2, topic {k} of 7 after "Core topics include:"')

for it in items:
    print(it['item_id'], '|', it['name_orig']); print('   ', it['desc_orig'])
for r in ev:
    print(r['evidence_id'], '|', r['text_orig'], '|', r['locator'])
per = {i: sum(1 for r in ev if r['item_id'] == i) for i in (i1, i2, i3)}
counts = [
    dict(framework_id=FID, level='items', stated='3', stated_where='p.05, section 4.2: "three core competencies: (I) foundational knowledge of AI, (II) application or AI-enhanced teaching, and (III) evaluation and AI ethics"', extracted=str(len(items)), explanation='Items are the three core competencies.'),
    dict(framework_id=FID, level='evidence', stated='', stated_where='pp.05-06, section 4.2 including 4.2.1 and 4.2.2; the source prints no number of key concepts', extracted=str(len(ev)),
         explanation=f'Named key concepts only: (I) {per[i1]} topics from one enumerating sentence; (II) {per[i2]} = 3 bullets and prompt engineering; (III) {per[i3]} = 5 under 4.2.1 AI evaluation (2 defining sentences and 3 named AI limitations) and 8 under 4.2.2 AI ethics (1 defining sentence and 7 core topics). General discussion is not taken.'),
    dict(framework_id=FID, level='areas inside competency III', stated='2', stated_where='p.06: "This requires proficiency in two interrelated areas: AI evaluation and AI ethics" (headings 4.2.1, 4.2.2)', extracted='0', explanation='Not made items because the items were fixed at the three core competencies; the two areas group the evidence rows of item 003 and are named in each locator.'),
    dict(framework_id=FID, level='pedagogical approaches per competency (section 4.5)', stated='', stated_where='p.07, section 4.5, numbered list 1-3', extracted='0', explanation='Three numbered entries say how each competency should be taught (lectures, project-based learning, case study and so on); they are teaching methods for the programme, not competencies, and are not extracted.'),
    dict(framework_id=FID, level='AI readiness dimensions (section 4.1)', stated='', stated_where='p.05, section 4.1: Institutional, Infrastructure, Human resource readiness', extracted='0', explanation='Three dimensions of institutional and individual readiness used for a baseline assessment; they describe preconditions of the programme, not competencies of teacher educators, and are not extracted.'),
]
write(FID, items, ev, counts)
