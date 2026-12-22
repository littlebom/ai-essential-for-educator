"""Build UNESCO-CS22 extract files."""
import sys, json, re, collections
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/unesco')
from common import write, GLOSS_BY
import cs_struct
FID = 'UNESCO-CS22'
OFF = 3
def pp(pages):
    a, b = min(pages) - OFF, max(pages) - OFF
    return f'p.{a} (PDF p.{a + OFF})' if a == b else f'pp.{a}-{b} (PDF pp.{a + OFF}-{b + OFF})'
parsed = cs_struct.parse()
FIG2 = {  # short definitions printed in Figure #2 (p.18, PDF p.21), read from the text layer and the page image
 'Problem identification and solutions': 'Identify problems in which digital technology might be part of the solution',
 'Systems thinking': 'Understand how problems are connected in systems',
 'Strategic foresight': 'Anticipate problems and unexpected circumstances',
 'Agile strategy': 'Ability to plan initiatives while remaining flexible and adapting to unexpected circumstances.',
 'Digital literacy': 'Understand emerging digital technology and its applications',
 'Data-driven decision-making': 'Mine,analyze and use data in the decisionmaking process of public policies',
 'Open data and open government': 'Capacity to effectively create and use open data',
 'Privacy and security': 'Knowledge of potential breaches and how can they affect government and society',
 'Legal, regulatory and ethical frameworks': 'Capacity to adapt and change existing legislation to emerging technologies. If needed, to create tech-friendly legislation',
 'AI fundamentals': 'Understand AI systems to a basic level',
 'People-centricity': 'Ability to take into high consideration the user experience and needs on digital public policies and technologies (users being both citizens, companies and public servants)',
 'Iteration': 'Learn and accept mistakes as part of the digital project cycle',
 'Agile execution': 'Capacity to formulate technical, logistic and strategic requirements for public digital projects and execute them (including agile procurement)',
 'Digital leadership': 'Ability to develop a vision for digital',
}
GLOSS = {
 'Trust': "Shares data and information with colleagues, communicates honestly and respectfully, listens to others and admits mistakes.",
 'Creativity': "Finds innovative ideas and solutions, overcomes barriers and challenges, and builds on other people's ideas.",
 'Adaptability': "Adapts the focus, approach and activities of projects, works flexibly and recovers from failure, questions existing rules and processes, and responds quickly to unexpected situations.",
 'Curiosity': "Applies ideas across different fields, improves on and synthesises others' ideas, and looks for solutions used in other countries while engaging external stakeholders.",
 'Experimentation': "Takes moderated, calculated risks when designing and developing digital transformation projects and stays open to failing and accepting mistakes.",
 'Systems thinking': "Understands how complex and interconnected public problems and their solutions are, and applies systems-thinking tools so that solving one problem accounts for its effects on the rest of the system.",
 'Problem identification and solutions': "Analyses a problem in depth to find its root cause from the users' perspective, applies critical thinking, and decides on and implements solutions, including judging where digital or AI technology fits.",
 'Strategic foresight': "Spots patterns and trends and thinks in the big picture to anticipate change, including future developments in AI, and uses foresight tools to inform strategy and decisions.",
 'Agile strategy': "Plans long-term visions, projects and initiatives that stay flexible and adapts them rapidly during implementation when circumstances change.",
 'Digital literacy': "Uses ICTs and digital tools confidently and critically to meet public needs and addresses problems by using, analysing and interpreting data, including understanding how AI systems work and where they fall short.",
 'Data-driven decision-making': "Understands, analyses, organises, uses and shares data to make informed decisions and evidence-led policy, and builds a data culture in the organisation.",
 'Open data and open government': "Understands why data ownership and transparency matter and creates open mechanisms, frameworks and standards for data that respect human rights and privacy.",
 'Privacy and security': "Understands privacy and security issues and threats, manages information safely with protective tools, and designs government strategies and policies that address privacy and security concerns.",
 'Legal, regulatory and ethical frameworks': "Judges whether a digital transformation initiative conforms to human-rights standards and existing law or needs new law, and drafts and implements legal and ethical frameworks for digital technologies.",
 'AI fundamentals': "Knows the opportunities, risks and limitations of AI technologies, such as algorithmic bias and poor explainability, and reviews, evaluates and develops AI systems alone or with external partners.",
 'People-centricity': "Develops services and policies from an understanding of people's needs, considering access, responsiveness, quality and the experience of users, through user research and testing.",
 'Iteration': "Improves what exists through incremental, rapid development with prototypes, tests and experiments, and accepts and learns from mistakes during the project cycle.",
 'Agile execution': "Applies agile management techniques, communicates and collaborates effectively with other departments and external partners, and finds ways around bureaucracy to focus on outcomes.",
 'Digital leadership': "Empowers teams to take initiative, test and experiment within a common vision, creates a user-driven service vision, and understands how technology can serve user needs.",
}
DEFECTS = {
 'Experimentation': 'The second description bullet ("being open to …") does not follow grammatically from the stem "enables civil servants to:" (kept verbatim).',
 'Open data and open government': 'The description stem prints "Open data is about:" although the heading is "Open data and open government"; Basic Level bullet 2 prints "the accessibility of governmental and ownership of public information" (sic, kept verbatim).',
 'Legal, regulatory and ethical frameworks': 'AI-Specific bullet 3 prints "suggesting that legislative changes to old laws that are hindering" (sic, kept verbatim).',
 'People-centricity': 'A footnote marker (25) follows the name in the description stem and is left out of desc_orig; AI-Specific bullet 3 prints "using of AI technology" (sic).',
 'Iteration': 'No examples are printed for any level of this competency; AI-Specific bullet 3 begins "acknowledge" where the other bullets use an -ing form.',
 'Digital leadership': 'The Figure #2 short definition is cut off in the source ("… a vision for digital").',
 'Data-driven decision-making': 'The Advanced Level bullets continue from p.31 to p.32; the "Links" paragraph names "data literacy", which is not a competency name in this framework.',
 'Digital literacy': 'The links heading is printed as "Links to Other Competencies and Skills" for this competency only.',
}
items, ev = [], []
per_level = collections.Counter(); ex_total = 0; att_ex = 0; att_bul = 0
for n, it in enumerate(parsed, 1):
    iid = f'{FID}-{n:03d}'
    name = it['name']
    bullets = [cs_struct.join(b['lines']) for b in it['desc_bullets']]
    desc = it['stem'] + ' ' + ' '.join('• ' + b for b in bullets)
    dpages = [it['desc_page']] + [p for b in it['desc_bullets'] for p in b['pages']]
    is_att = it['domain'] == 'Attitudes'
    note = []
    if is_att:
        att_ex += it['examples']['attitude']; att_bul += len(bullets)
        note.append(f"Attitude, not a competency: the source lists five attitudes beside the three competency domains; it has no proficiency levels, so there are no evidence rows. desc_orig is the 'Description' stem with its {len(bullets)} bullets (bullet marks kept); the 'Justification' paragraph and {it['examples']['attitude']} example bullet(s) are not extracted.")
        loc = f"Section 'Attitudes', attitude '{name}', 'Description', {pp(dpages)}"
        parent = 'Attitudes'
    else:
        nl = {lv: len(bl) for lv, bl in it['levels'].items()}
        exs = sum(v for k, v in it['examples'].items())
        ex_total += exs
        note.append(f"desc_orig is the 'Description' stem with its {len(bullets)} bullets (bullet marks kept). 'Demonstration of' bullets extracted as evidence: " + ', '.join(f'{k} {v}' for k, v in nl.items()) + f"; the 'Justification' paragraph, " + ("the 'Links' paragraph" if it['links'] else "(no 'Links' paragraph is printed for this competency)") + f" and {exs} example bullet(s) are not extracted.")
        note.append(f'Figure #2 (p.18) prints a short definition: "{FIG2[name]}".')
        lv_pages = [p for bl in it['levels'].values() for b in bl for p in b['pages']]
        loc = f"Competency Domain section '{it['domain']}', competency '{name}', 'Description', {pp(dpages)}; proficiency levels {pp(lv_pages)}"
        parent = it['domain']
    if name in DEFECTS: note.append(DEFECTS[name])
    items.append(dict(item_id=iid, framework_id=FID, parent_path=parent, name_orig=name, desc_orig=desc, lang='en', locator=loc,
                      ksa_source='A' if is_att else '', name_en=name, gloss_en=GLOSS[name], gloss_by=GLOSS_BY, occupation='1', note=' '.join(note)))
    k = 0
    assert is_att or [o[0] for o in it['order']] == ['Basic Level', 'Intermediate Level', 'Advanced Level', 'AI-Specific'], it['order']
    for lv, bl in it['levels'].items():
        for j, b in enumerate(bl, 1):
            k += 1; per_level[lv] += 1
            lvname = lv if lv != 'AI-Specific' else "heading 'AI-Specific' (printed after Advanced Level)"
            ev.append(dict(evidence_id=f'{iid}-e{k:02d}', framework_id=FID, item_id=iid, ksa='', text_orig=cs_struct.join(b['lines']), lang='en',
                           locator=f"'{name}', {lvname}, 'Demonstration of' bullet {j} of {len(bl)}, {pp(b['pages'])}"))
doms = [d for d in dict.fromkeys(i['parent_path'] for i in items) if d != 'Attitudes']
ncomp = sum(1 for i in items if i['parent_path'] != 'Attitudes'); natt = len(items) - ncomp
per_dom = collections.Counter(i['parent_path'] for i in items)
counts = [
 dict(framework_id=FID, level='competency domains', stated='3', stated_where='p.8 executive summary ("three major Competency Domains"); p.16 ("Three Competency Domains")', extracted=str(len(doms)), explanation=''),
 dict(framework_id=FID, level='attitudes', stated='5', stated_where='p.8; p.16 ("Five Attitudes"); p.19', extracted=str(natt), explanation=''),
 dict(framework_id=FID, level='competencies', stated='', stated_where='', extracted=str(ncomp), explanation='the source prints no total; ' + ' + '.join(f'{per_dom[d]} in {d}' for d in doms) + '; the same 14 names appear in Figure #2 (p.18)'),
 dict(framework_id=FID, level='proficiency levels', stated='3', stated_where='p.16 ("Three Proficiency Levels": Basic, Intermediate, Advanced); p.8 names them Basic, Medium and Advanced', extracted='3', explanation="every competency also has a fourth heading 'AI-Specific' (p.8 calls it an 'AI-specific level', p.17 'AI-specific competencies'); its bullets are extracted and marked in the locator"),
 dict(framework_id=FID, level='items', stated='', stated_where='', extracted=str(len(items)), explanation=f'{ncomp} competencies + {natt} attitudes; the source prints no combined total'),
 dict(framework_id=FID, level='evidence', stated='', stated_where='', extracted=str(len(ev)), explanation="'Demonstration of' bullets of the 14 competencies: " + ', '.join(f'{k} {v}' for k, v in per_level.items()) + '; attitudes have no levels and no evidence rows; the source prints no totals'),
 dict(framework_id=FID, level='examples (not extracted)', stated='', stated_where='', extracted='0', explanation=f"{ex_total} top-level example bullets are printed under the levels of the competencies (none for Iteration) and {att_ex} under the attitudes; illustrative personas, not extracted"),
 dict(framework_id=FID, level='attitude description bullets (inside desc_orig)', stated='', stated_where='', extracted='0', explanation=f"{att_bul} bullets are printed in the 'Description' of the five attitudes; they are kept inside desc_orig, not as evidence rows"),
]
write(FID, items, ev, counts)
print(per_level, ex_total, att_ex, att_bul, per_dom)
