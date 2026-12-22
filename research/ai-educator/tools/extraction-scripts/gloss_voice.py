import csv, sys
ex = sys.argv[1]
R = {
'TAICS24-001': [('Recognise which','Recognises which'),(', explain what',', explains what'),(', create content',', creates content'),('and choose the','and chooses the')],
'TAICS24-002': [('Select AI','Selects AI'),(', teach lessons',', teaches lessons'),('and help colleagues','and helps colleagues')],
'TAICS24-003': [('Use and choose','Uses and chooses'),('and design and carry out','and designs and carries out')],
'TAICS24-004': [('Teach students','Teaches students'),(', protect sensitive',', protects sensitive'),('and look after','and looks after')],
'TAICS24-006': [('Search for and select','Searches for and selects'),(', seek continuing',', seeks continuing'),(', share AI',', shares AI'),('and help them','and helps them')],
'TGAIC25-001': [('Know the','Knows the'),('and choose and use','and chooses and uses')],
'TGAIC25-002': [('Align the','Aligns the')],
'TGAIC25-003': [('Prepare students','Prepares students')],
'TGAIC25-004': [('Keep up','Keeps up'),(', share GenAI',', shares GenAI'),('and use GenAI for','and uses GenAI for')],
'TGAIC25-005': [('Understand AI','Understands AI'),(', apply rules',', applies rules'),('and guide students','and guides students')],
'YOON26-001': [('Explain the','Explains the')], 'YOON26-002': [('Explain how','Explains how')], 'YOON26-003': [('Explain how','Explains how')],
'YOON26-004': [('Explain the','Explains the'),(', discuss problems',', discusses problems'),('and propose practical','and proposes practical')],
'YOON26-005': [('Identify the','Identifies the'),('and reconstruct curriculum','and reconstructs curriculum')],
'YOON26-006': [('Analyse learners','Analyses learners'),('and design personalised','and designs personalised')],
'YOON26-007': [('Analyse learner','Analyses learner')],
'YOON26-008': [('Explore and assess','Explores and assesses'),(', select those',', selects those'),('and revise them','and revises them')],
'YOON26-009': [('Select AI-digital','Selects AI-digital'),(', guide students',', guides students'),('and collect feedback','and collects feedback')],
'YOON26-010': [('Identify the','Identifies the'),('and solve them','and solves them')],
'YOON26-011': [('Exchange opinions','Exchanges opinions'),(', explain how',', explains how'),('and organise student','and organises student')],
'YOON26-012': [('Analyse learning','Analyses learning'),('and adjust teaching','and adjusts teaching')],
'YOON26-013': [('Give learners','Gives learners'),('and improve the','and improves the')],
'YOON26-014': [('Reflect on','Reflects on')],
'YOON26-015': [('Recognise areas','Recognises areas'),(', define the problems and design research',', defines the problems and designs research'),('and carry out','and carries out')],
'YOON26-016': [('Manage personal','Manages personal'),(', diagnose problems',', diagnoses problems'),('and suggest improvements','and suggests improvements'),('and guide learners','and guides learners')],
'YOON26-017': [('Show awareness','Shows awareness'),(', explain how',', explains how'),('and teach learners','and teaches learners')],
'ZOU25-001': [('Create or co-create','Creates or co-creates')], 'ZOU25-002': [('Evaluate and select','Evaluates and selects')],
'ZOU25-003': [('Adapt selected','Adapts selected')], 'ZOU25-004': [('Organise, protect and share','Organises, protects and shares')],
'ZOU25-005': [('Integrate AI','Integrates AI')], 'ZOU25-006': [('Use AI as','Uses AI as')], 'ZOU25-007': [('Design and carry out','Designs and carries out')],
'ZOU25-008': [('Use learning','Uses learning')], 'ZOU25-009': [('Use AI to','Uses AI to')], 'ZOU25-010': [('Use AI tools','Uses AI tools')],
'ZOU25-011': [('Select and use','Selects and uses')],
}
n = 0
for fid in sorted({k.rsplit('-', 1)[0] for k in R}):
    p = f'{ex}/{fid}.items.csv'
    rows = list(csv.DictReader(open(p, encoding='utf-8'))); cols = list(rows[0].keys())
    for r in rows:
        for a, b in R.get(r['item_id'], []):
            assert r['gloss_en'].count(a) == 1, (r['item_id'], a, r['gloss_en'].count(a))
            r['gloss_en'] = r['gloss_en'].replace(a, b); n += 1
    w = csv.DictWriter(open(p, 'w', encoding='utf-8', newline=''), fieldnames=cols); w.writeheader(); w.writerows(rows)
print('replacements', n, 'in', len(R), 'glosses')
