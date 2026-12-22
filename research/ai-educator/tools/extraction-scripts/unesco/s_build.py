"""Build UNESCO-S extract files from parsed blocks (txt2/UNESCO-S.blocks.json)."""
import sys, json, re
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/unesco')
from common import write, pp, GLOSS_BY
S = '/private/tmp/claude-501/s/262724988188/scratchpad/'
FID = 'UNESCO-S'
blocks = json.load(open(S + 'txt2/UNESCO-S.blocks.json'))
pages = json.load(open(S + 'txt2/UNESCO-S.cols.json'))
LEVEL = {'1': ('Understand', 'Table 2 (Competency blocks for level 1: Understand)'), '2': ('Apply', 'Table 3 (Competency blocks for level 2: Apply)'), '3': ('Create', 'Table 4 (Competency blocks for level 3: Create)')}
ASPECT = {'1': 'Human-centred mindset', '2': 'Ethics of AI', '3': 'AI techniques and applications', '4': 'AI system design'}
# check the aspect names against the first column of the page where each block starts
def aspect_on_page(pr):
    return ' '.join(next(p for p in pages if p['printed'] == pr)['cols'][0])
TABLE1 = {'4.1.1': 'Human agency', '4.2.1': 'Human accountability', '4.3.1': 'Citizenship in the era of AI',
          '4.1.2': 'Embodied ethics', '4.2.2': 'Safe and responsible use', '4.3.2': 'Ethics by design',
          '4.1.3': 'AI foundations', '4.2.3': 'Application skills', '4.3.3': 'Creating AI tools',
          '4.1.4': 'Problem scoping', '4.2.4': 'Architecture design', '4.3.4': 'Iteration and feedback loops'}
CH3 = {  # heading and printed page of the second description in chapter 3, section 3.3
 '4.1.1': ('Human agency', 'p.22'), '4.2.1': ('Human accountability', 'p.22'), '4.3.1': ('Citizenship in the AI era', 'p.22'),
 '4.1.2': ('Embodied ethics', 'pp.23-24'), '4.2.2': ('Safe and responsible use', 'p.24'), '4.3.2': ('Ethics by design', 'p.24'),
 '4.1.3': ('AI foundations', 'p.25'), '4.2.3': ('Application skills', 'p.25'), '4.3.3': ('Creating AI tools', 'p.25'),
 '4.1.4': ('Problem scoping', 'p.26'), '4.2.4': ('Architecture design', 'p.26'), '4.3.4': ('Iteration and feedback', 'p.26')}
GLOSS = {
 '4.1.1': "Recognises that AI is human-led and that its creators' decisions shape its impact on human rights, human–AI interaction, lives and societies, and understands why human agency and human control must be protected throughout the design, provision and use of AI.",
 '4.1.2': "Understands the basic ethical issues of AI and its potential impact on human rights, social justice, inclusion, equity and climate change, and applies key ethical principles (do no harm, proportionality, non-discrimination, human determination, transparency) in own reflection and use of AI tools.",
 '4.1.3': "Explains basic AI concepts, particularly data and algorithms, and connects this knowledge with everyday life, a human-centred mindset and ethical principles through understanding how AI works and interacts with humans.",
 '4.1.4': "Judges whether AI should be used for a problem from legal, ethical and logical perspectives, defines the problem's boundaries, goals and constraints before training a model, and plans an AI system by assessing suitable techniques, data needs and test and feedback metrics.",
 '4.2.1': "Recognises human accountability as a legal obligation of AI creators and providers and as own legal and social responsibility when designing or using AI, refuses to cede high-stakes decisions to AI, and resists inflated claims that AI can replace human thinking and decision-making.",
 '4.2.2': "Uses AI responsibly in line with ethical principles and local regulations, protects personal data so that it is handled only with informed consent, and guards own and peers' safety against typical AI incidents and system-specific risks.",
 '4.2.3': "Builds age-appropriate knowledge of data, AI algorithms and programming with transferable application skills, and critically evaluates and uses free or open-source AI tools, programming libraries and datasets.",
 '4.2.4': "Configures a scalable, maintainable and reusable AI system architecture across data, algorithm, model and application-interface layers and builds a prototype AI system using datasets, programming tools and computing resources while applying human-centred values and ethical principles.",
 '4.3.1': "Forms critical views on AI's impact on human societies, promotes the design and use of AI for inclusive and sustainable development, and acts on civic values, social responsibility and lifelong curiosity as a citizen of an AI society.",
 '4.3.2': "Adopts an ethics-by-design approach across the AI life cycle, assessing whether AI tools comply with ethical regulations and reviewing AI regulations with a multi-stakeholder ethical matrix to inform their adaptation.",
 '4.3.3': "Customises existing AI toolkits to create task-based AI tools using knowledge of data and algorithms, applies human-centred and ethical considerations when assessing AI resources and testing own tools, and uses adaptivity, communication and teamwork skills in co-creation.",
 '4.3.4': "Evaluates an AI model's humanistic appropriateness, methodological robustness and impact, improves datasets, algorithms and architectures in response to tests and feedback, and decides when an AI system should be shut down and how to mitigate its harm.",
}
DEFECTS = {
 '4.1.2': 'The description lists five principle bullets (Do no harm, Proportionality, Non-discrimination, Human determination, Transparency) while CG4.1.2.2 on the same page names six (adds sustainability as its own principle); in the description sustainability sits inside the Non-discrimination bullet; the chapter 3 version (pp.23-24) prints six principles, with Sustainability and "Transparency and explainability" as their own entries. Inner bullets are kept in desc_orig with the bullet mark.',
 '4.2.1': 'Description wording is defective in the source and kept verbatim: "decisions on that affect humanity" and "the illusive claims on about the use of outputs and as well as predictions that AI can usurp"; the chapter 3 version (p.22) of this description is cleanly worded.',
 '4.2.3': 'CG4.2.3.3 carries footnote markers 2-7 after the dataset and library names; the superscript markers are left out of text_orig.',
 '4.3.1': 'CG4.3.1.1 prints "Enable students’ to gain" and "or prioritizing safety first, or and inclusive access" (sic, kept verbatim).',
 '4.3.2': 'Description prints "Student should be able" (sic); CG4.3.2.3 title begins "Cultivating" where all other goals begin with an imperative verb.',
 '4.3.4': 'Description prints "They are also be expected" (sic, kept verbatim).',
}
items, ev = [], []
for n, b in enumerate(blocks, 1):
    _, l, a = b['code'].split('.')
    iid = f'{FID}-{n:03d}'
    lvl, table = LEVEL[l]
    asp = ASPECT[a]
    assert asp.replace('-', '').replace(' ', '') in aspect_on_page(b['pages'][0]).replace('- ', '').replace('-', '').replace(' ', ''), (asp, aspect_on_page(b['pages'][0]))
    note = [f"{len(b['cg'])} curricular goals printed for this block; the source prints no learning objectives for students (p.27 leaves them to curriculum agencies); the columns 'Suggested pedagogical methods' and 'Learning environments' are not extracted."]
    if TABLE1[b['code']] != b['name']:
        note.append(f'Name differs inside the source: Table 1 (p.19) prints "{TABLE1[b["code"]]}"; the specification table prints "{b["name"]}" (used here).')
    note.append(f"Chapter 3 section 3.3 ({CH3[b['code']][1]}) prints a second, differently worded description of this block under the heading \"{CH3[b['code']][0]}:\"; desc_orig is the specification wording.")
    if b['code'] in DEFECTS: note.append(DEFECTS[b['code']])
    items.append(dict(item_id=iid, framework_id=FID, parent_path=f'{asp} > {lvl}', name_orig=b['name'], desc_orig=b['desc'], lang='en',
                      locator=f"Ch.4, {table}, block {b['code']}, column 'Student competency', {pp(b['pages'], 1)}", ksa_source='', name_en=b['name'],
                      gloss_en=GLOSS[b['code']], gloss_by=GLOSS_BY, occupation='core', note=' '.join(note)))
    for k, c in enumerate(b['cg'], 1):
        assert c['code'] == f"CG{b['code']}.{k}", c['code']
        ev.append(dict(evidence_id=f'{iid}-e{k:02d}', framework_id=FID, item_id=iid, ksa='', text_orig=c['text'], lang='en',
                       locator=f"{table.split(' (')[0]}, block {b['code']}, curricular goal {c['code']}, {pp(c['pages'], 1)}"))
nm = sum(1 for p in pages for l in p['cols'][3] if l.startswith('•'))
ne = sum(1 for p in pages for l in p['cols'][4] if l.startswith('•'))
counts = [
 dict(framework_id=FID, level='aspects', stated='4', stated_where='p.18 section 3.1 ("four interlinked aspects"); Table 1 p.19', extracted=str(len({b['code'][-1] for b in blocks})), explanation=''),
 dict(framework_id=FID, level='progression levels', stated='3', stated_where='p.18 section 3.1 ("three levels of progression"); Table 1 p.19', extracted=str(len({b['code'][2] for b in blocks})), explanation=''),
 dict(framework_id=FID, level='items', stated='12', stated_where='p.18 ("twelve competency blocks"); p.19 ("twelve constituent blocks of AI competencies")', extracted=str(len(items)), explanation=''),
 dict(framework_id=FID, level='evidence', stated='', stated_where='', extracted=str(len(ev)), explanation='curricular goals only, one row each (Tables 2-4, pp.29-52): 4 in block 4.1.3, 2 in block 4.2.4, 3 in each other block; this source has no learning-objective column; the source prints no total'),
 dict(framework_id=FID, level='suggested pedagogical methods (not extracted)', stated='', stated_where='', extracted='0', explanation=f'{nm} bulleted methods are printed in the third column of Tables 2-4 (counted by bullet marks in the text layer); not extracted, treated like the contextual activities of UNESCO-T'),
 dict(framework_id=FID, level='learning environments (not extracted)', stated='', stated_where='', extracted='0', explanation=f'{ne} bulleted settings are printed in the fourth column of Tables 2-4 (counted by bullet marks in the text layer); not extracted'),
]
write(FID, items, ev, counts)
