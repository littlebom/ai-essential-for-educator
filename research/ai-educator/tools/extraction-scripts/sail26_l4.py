import csv, sys
held, ex, reg = sys.argv[1], sys.argv[2], sys.argv[3]
G = {
1:"Explains how people and organisations relate to AI, from spotting problems such as bias, false output and uncritical use to describing who shapes how AI is built and deployed.",
2:"Describes how people use AI in everyday life and across sectors, and weighs the opportunities, risks and unequal access that come with adopting it.",
3:"Explains what sets AI apart from other technologies and how algorithms drive AI tools, and judges AI models for fairness.",
4:"Shows understanding of the part AI plays in particular situations, sectors and fields of study.",
5:"Recognises Indigenous knowledge and values in relation to technology, and assesses how AI can serve Indigenous aspirations and respect Indigenous data sovereignty.",
6:"Uses common AI vocabulary correctly to explain how models are trained and how model architectures limit what they can do.",
7:"Tells AI from non-AI systems and compares the main kinds of AI, their strengths, limits and suitable uses.",
8:"Explains the role data plays in AI systems, including where data comes from, its quality and bias, and how systems learn patterns from it.",
9:"Describes the features of AI applications and how AI changes tasks, work and systems, including its uneven effects on workers.",
10:"Judges when AI is or is not appropriate for a task and how well it supports decision-making and problem-solving.",
11:"Knows that AI output can be inaccurate and checks it, and explains why transparency, explainability and accountability matter and how to strengthen them.",
12:"Connects AI literacy with digital, computational and data literacies, with attention to unequal access to technology and learning.",
13:"Uses AI to support research tasks, discusses AI research findings, and keeps learning new AI concepts and tools independently.",
14:"Chooses AI tools and methods that fit a given task or context and applies them, including in creative ways.",
15:"Applies AI tools to reach personal, study or work goals across disciplines and builds simple AI applications or projects.",
16:"Uses, adapts and combines AI tools to complete tasks and build basic applications, reflecting on output and following the steps of model development.",
17:"Recognises what AI projects are for, contributes to simple ones, and assesses how human-centred design shapes them.",
18:"Recognises the main AI technologies such as machine learning, language and vision systems, and explains how algorithms and data underpin them.",
19:"Explains how AI applications depend on datasets and prepares and manages data for them.",
20:"Weighs the benefits and challenges of AI for society, work, creativity and participation, and analyses ways to reduce societal risks.",
21:"Identifies ethical concerns in AI such as bias, fairness and transparency, and evaluates them in the design and use of AI.",
22:"Explains how AI relates to culture and values and analyses how AI design can reinforce or reduce inequities affecting Indigenous and disadvantaged groups.",
23:"Explains how bias arises in AI systems from data, analyses its effects, and proposes ways to make datasets more diverse.",
24:"Understands that AI needs governance and oversight, describes existing AI policies and regulations, and discusses the effect of AI on governance using a principles-based approach.",
25:"Recognises that AI affects groups unequally and evaluates AI systems for equity, fairness and accessibility.",
26:"Identifies and assesses the risks of AI systems, such as privacy, security, fraud, misuse, data handling and intellectual property.",
27:"Applies ways of reducing AI risks, from basic privacy protections to strategies for safe, secure and reliable AI with ethical data handling.",
28:"Uses AI tools responsibly, questions their assumptions and limits, and applies ethical frameworks to judge their effects on people and society.",
29:"Discusses how AI affects cultural diversity and minority cultures, and advocates for inclusive AI that avoids cultural bias and discrimination.",
}
old = list(csv.DictReader(open(f'{held}/SAIL26.items.csv', encoding='utf-8')))
cols = list(old[0].keys()); seen = {}; variants = {}
for r in old:
    d, c, k, l = [x.strip() for x in r['parent_path'].split(' > ')]
    seen.setdefault(k, (d, c))
    if 'AI in Use' in r['note'] or 'variant' in r['note'].lower(): variants.setdefault(k, r['note'])
assert len(seen) == 29, len(seen)
rows = []
for n, (k, (d, c)) in enumerate(seen.items(), 1):
    num = int(k.split('.')[0]); assert num == n, (num, n)
    rows.append(dict(item_id=f'SAIL26-{n:03d}', framework_id='SAIL26', parent_path=f'{d} > {c}', name_orig=k, desc_orig='', lang='en',
        locator='Figure 3, p. 16 (PDF p. 19); Appendix A, pp. 27-35 (PDF pp. 30-38), key idea %d at each of 4 levels' % n,
        ksa_source='', name_en=k.split('. ', 1)[1], gloss_en=G[n], gloss_by='claude-fable-5-2 (in session)', occupation='core',
        note='Rule L4 (verbatim_ok=no proposed: licence conflict). The source calls this a "key idea" and prints one competency statement for it at each of 4 levels; the statements are not stored. Gloss written by Claude from the statements of AI Literacy Levels 1-3; the AI++ level (which the source places beyond AI literacy) is not reflected.' + (' Name printed as "AI in Use" at Level 2, Level 3 and AI++.' if n == 9 else '')))
w = csv.DictWriter(open(f'{ex}/SAIL26.items.csv', 'w', encoding='utf-8', newline=''), fieldnames=cols); w.writeheader(); w.writerows(rows)
with open(f'{ex}/SAIL26.evidence.csv', 'w', encoding='utf-8', newline='') as f:
    csv.writer(f).writerow(['evidence_id','framework_id','item_id','ksa','text_orig','lang','locator'])
C = [('domains','3','Section 5.2, p. 14','3','In parent_path.'),('categories','6','Section 5.2, p. 14','6','In parent_path.'),
     ('levels','4','pp. 13-14 ("four (three plus one)")','0','Levels are not stored as rows: rule L4, the level statements are not kept.'),
     ('key ideas','','Figure 3, p. 16 (numbered 1-29; no total printed)','29',''),
     ('items','','','29','Rule L4: item = key idea, the lowest named unit. A first extraction took the 116 level statements as items (rule L1); it was withdrawn on 2026-12-15 when the PDF metadata was found to carry CC BY-NC-ND 4.0 against the repository record CC BY-NC 4.0.'),
     ('evidence','','','0','Rule L4: no evidence rows.'),
     ('competency statements','','Appendix A, pp. 27-35 (no total printed)','0','116 counted (29 key ideas x 4 levels: 87 within AI literacy, 29 at AI++); not stored (rule L4).')]
w = csv.writer(open(f'{ex}/SAIL26.counts.csv', 'w', encoding='utf-8', newline='')); w.writerow(['framework_id','level','stated','stated_where','extracted','explanation'])
for c in C: w.writerow(['SAIL26', *c])
rr = list(csv.DictReader(open(reg, encoding='utf-8'))); rc = list(rr[0].keys())
for r in rr:
    if r['id'] == 'SAIL26':
        r['licence'] = 'CONFLICT: repository record says CC BY-NC 4.0; the PDF\'s embedded metadata (ali:license_ref) says CC BY-NC-ND 4.0; pages print only "(c) 2026 Published by Elsevier Ltd."; publisher page not reachable (HTTP 403)'
        r['verbatim_ok'] = 'no (proposed by Claude 2026-12-15 until the licence conflict is resolved; was: yes proposed)'
        r['expected_items'] = '3 domains, 6 categories, 29 key ideas, 4 levels (3 within AI literacy plus AI++); one competency statement per key idea per level = 116 (counted; no total printed)'
        r['status'] = 'partial'
w = csv.DictWriter(open(reg, 'w', encoding='utf-8', newline=''), fieldnames=rc); w.writeheader(); w.writerows(rr)
print('SAIL26 rewritten at key-idea level:', len(rows))
