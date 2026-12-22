"""Build UNESCO-T extract files from parsed blocks (txt2/UNESCO-T.blocks.json)."""
import sys, json, re
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/unesco')
from common import write, pp, GLOSS_BY
S = '/private/tmp/claude-501/s/262724988188/scratchpad/'
FID = 'UNESCO-T'
blocks = json.load(open(S + 'txt2/UNESCO-T.blocks.json'))
LEVEL = {'1': ('Acquire', 'Table 2 (Progression level 1: Acquire)'), '2': ('Deepen', 'Table 3 (Progression level 2: Deepen)'), '3': ('Create', 'Table 4 (Progression level 3: Create)')}
TABLE1 = {  # names printed in Table 1 (p.22), read from the page
 '1.1': 'Human agency', '1.2': 'Human accountability', '1.3': 'Social responsibility',
 '2.1': 'Ethical principles', '2.2': 'Safe and responsible use', '2.3': 'Co-creating ethical rules',
 '3.1': 'Basic AI techniques and applications', '3.2': 'Application skills', '3.3': 'Creating with AI',
 '4.1': 'AI-assisted teaching', '4.2': 'AI–pedagogy integration', '4.3': 'AI-enhanced pedagogical transformation',
 '5.1': 'AI enabling lifelong professional learning', '5.2': 'AI to enhance organizational learning', '5.3': 'AI to support professional transformation'}
GLOSS = {
 '1.1': "Recognises that AI is human-led and that its creators' decisions affect human autonomy and rights, and protects human agency when evaluating and using AI tools.",
 '2.1': "Understands the basic ethical issues of AI and the principles for ethical human–AI interaction, including human rights, human agency, linguistic and cultural diversity, inclusion and environmental sustainability.",
 '3.1': "Explains what AI is, how AI models are trained on data and algorithms and what the main categories of AI technology are, and checks whether specific AI tools suit education before operating validated ones.",
 '4.1': "Identifies and uses the pedagogical benefits of AI tools for subject-specific lesson planning, teaching and assessment while mitigating their risks.",
 '5.1': "Explores AI tools to support own professional development and reflective practice, assess own learning needs and personalise own learning pathway.",
 '1.2': "Upholds human accountability and human determination in deploying and using AI, and critically assesses AI's role in human–AI decision loops and overhyped claims that AI can replace humans in high-stakes educational decisions.",
 '2.2': "Applies ethical rules for safe and responsible AI use, including data privacy, intellectual property and other legal requirements, when evaluating and using AI tools, data and AI-generated content in education.",
 '3.2': "Operates AI tools adopted in educational settings proficiently and deepens knowledge of AI technology categories and practical data and algorithm skills suited to the teaching role, applying ethical principles in practice.",
 '4.2': "Integrates AI into the design and facilitation of student-centred learning to foster engagement, differentiated learning and teacher–student interaction and to build students' empathy, critical thinking and problem-solving.",
 '5.2': "Uses AI tools to take part in collaborative professional learning communities, sharing resources, learning with peers and contributing to dynamic adaptation.",
 '1.3': "Participates in and contributes to building inclusive AI societies, promoting the design and use of AI for human welfare, inclusion and social justice on the basis of a critical understanding of AI's implications for societal norms.",
 '2.3': "Advocates for the ethics of AI, leads discussion and action on ethical, sociocultural and environmental concerns in AI design and use, and helps co-create ethical rules for AI practice in education.",
 '3.3': "Customises or modifies AI tools, using stronger conceptual knowledge and operational skills, to create inclusive AI-assisted learning environments and address broader educational challenges.",
 '4.3': "Assesses critically AI's impact on teaching, learning and assessment, plans and facilitates AI-immersed learning scenarios for subject-specific or interdisciplinary learning, and uses data and feedback to keep exploring student-centred pedagogical innovation.",
 '5.3': "Customises and modifies AI tools for own professional development and continuously tests and validates strategies for using AI to meet own and the community's professional development needs.",
}
DEFECTS = {
 '4.1': 'CG4.1.1 prints "in in the classroom" (doubled word, kept verbatim).',
 '3.2': 'The code LO3.2.3 is printed on two different learning objectives (p.35); both extracted, the second is presumably LO3.2.4.',
 '4.2': 'Description prints "as well critical thinking" (sic); LO4.2.3 prints "high-stake examinations" (sic); kept verbatim.',
 '3.3': 'CG3.3.3 prints "simulate teachers to learn" (sic, kept verbatim).',
 '5.3': 'CG5.3.1 prints "simulating examples" (sic, kept verbatim).',
}
items, ev = [], []
ncg = nlo = 0
for n, b in enumerate(blocks, 1):
    a, l = b['code'].split('.')
    iid = f'{FID}-{n:03d}'
    lvl, table = LEVEL[l]
    where = pp([b['printed']], 1)
    note = [f"{len(b['cg'])} curricular goals and {len(b['lo'])} learning objectives printed for this block; contextual activities column not extracted."]
    if TABLE1[b['code']] != b['name']:
        note.append(f'Name differs inside the source: Table 1 (p.22) prints "{TABLE1[b["code"]]}"; the specification table prints "{b["name"]}" (used here).')
    note.append(f"Section 3.3.{l} (p.{24 + int(l)}) prints a second, differently worded statement of this block as numbered item {a} of the '{lvl}' list; desc_orig is the specification wording.")
    if b['code'] in DEFECTS: note.append(DEFECTS[b['code']])
    items.append(dict(item_id=iid, framework_id=FID, parent_path=f"{b['aspect']} > {lvl}", name_orig=b['name'], desc_orig=b['desc'], lang='en',
                      locator=f"Ch.4, {table}, block {b['code']}, column 'Teacher competency', {where}", ksa_source='', name_en=b['name'],
                      gloss_en=GLOSS[b['code']], gloss_by=GLOSS_BY, occupation='2', note=' '.join(note)))
    k = 0; seen = {}
    for kind, label, lst in (('CG', 'curricular goal', b['cg']), ('LO', 'learning objective', b['lo'])):
        for x in lst:
            m = re.match(rf'({kind}\d\.\d\.\d) (.*)$', x, re.S)
            code, text = m.group(1), m.group(2).strip()
            assert code.startswith(kind + b['code'] + '.'), (code, b['code'])
            seen[code] = seen.get(code, 0) + 1
            dup = f' (code printed twice in the source; this is occurrence {seen[code]})' if sum(1 for y in lst if y.startswith(code + ' ')) > 1 else ''
            k += 1
            if kind == 'CG': ncg += 1
            else: nlo += 1
            ev.append(dict(evidence_id=f'{iid}-e{k:02d}', framework_id=FID, item_id=iid, ksa='', text_orig=text, lang='en',
                           locator=f"{table.split(' (')[0]}, block {b['code']}, {label} {code}{dup}, {where}"))
counts = [
 dict(framework_id=FID, level='aspects', stated='5', stated_where='p.21 section 3.1 ("five aspects of competency"); Table 1 p.22', extracted=str(len({b['aspect'] for b in blocks})), explanation=''),
 dict(framework_id=FID, level='progression levels', stated='3', stated_where='p.21 section 3.1 ("three progression levels"); Table 1 p.22', extracted=str(len({b['code'][-1] for b in blocks})), explanation=''),
 dict(framework_id=FID, level='items', stated='15', stated_where='p.21 ("forming fifteen blocks"); p.22 ("fifteen competency blocks"); p.28', extracted=str(len(items)), explanation=''),
 dict(framework_id=FID, level='evidence', stated='', stated_where='', extracted=str(len(ev)), explanation=f'{ncg} curricular goals + {nlo} learning objectives, one row each (Tables 2-4, pp.28-42); the source prints no totals'),
 dict(framework_id=FID, level='curricular goals', stated='', stated_where='', extracted=str(ncg), explanation='3 or 4 per block (3 in blocks 2.2, 1.3, 2.3); source prints no total'),
 dict(framework_id=FID, level='learning objectives', stated='', stated_where='', extracted=str(nlo), explanation='3 to 6 per block (3 in 4.2, 1.3, 2.3; 5 in 3.1; 6 in 4.3); code LO3.2.3 printed twice on p.35; source prints no total'),
 dict(framework_id=FID, level='contextual activities (not extracted)', stated='', stated_where='', extracted='0', explanation='53 contextual activities are printed in the fourth column of Tables 2-4 (counted by bold run-in titles); not extracted by instruction'),
]
write(FID, items, ev, counts)
print(ncg, nlo)
