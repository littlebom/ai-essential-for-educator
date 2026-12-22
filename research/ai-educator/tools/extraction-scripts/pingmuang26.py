import csv, re, sys
S='/private/tmp/claude-501/s/262724988188/scratchpad/txt2/'
OUT='/Users/jira/Downloads/AI for Educator/research/ai-educator/extract/'
FID='PINGMUANG26'
L=open(S+'PINGMUANG26.layout.txt',encoding='utf-8').read().split('\n')
# ---- Table 1 definitions: right column
a=next(i for i,l in enumerate(L) if l.startswith('Table 1: Summary definitions'))
b=next(i for i,l in enumerate(L) if l.startswith('3.      Method'))
rows=L[a+2:b]
col=min(l.index('Definitions') for l in rows if 'Definitions' in l)
defs=[];cur=None
for l in rows[1:]:
    left=l[:col].strip(); right=l[col:].strip()
    m=re.match(r'(AI (recognition|fundamental comprehension|pedagogy|ethical use))',left)
    if m:
        cur=[left,[]]; defs.append(cur)
    if right and cur is not None: cur[1].append(right)
defs=[(n,' '.join(p)) for n,p in defs]
for n,d in defs: print(n,'|',d,'\n')
# ---- Appendix
a=next(i for i,l in enumerate(L) if l.strip()=='Appendix')
app=[l.strip() for l in L[a:]]
groups=[];cur=None
for l in app:
    if not l or l=='Items' or l.startswith('www.ejel.org') or l.startswith('The Electronic Journal') : continue
    m=re.match(r'(AI [A-Za-z ]+) \((\d+) items\):$',l)
    if m:
        cur={'name':m.group(1),'n':int(m.group(2)),'items':[],'head':l}; groups.append(cur); continue
    if cur is None: continue
    m=re.match(r'(\d+)\. (.*)$',l)
    if m and int(m.group(1))==len(cur['items'])+1:
        cur['items'].append([int(m.group(1)),m.group(2)])
    else:
        cur['items'][-1][1]+=' '+l
for g in groups:
    print(g['name'],g['n'],len(g['items']))
    assert g['n']==len(g['items'])
meta={
 'AI Recognition':('RECO','Recognises what AI can offer, why it matters for teaching and learning, and what its limits are, and checks AI-produced results before using them.',
   'p. 5 Table 1 (definition); p. 17 Appendix (heading "AI Recognition (8 items)")',
   'Name as printed in the Appendix heading; Table 1 prints "AI recognition (RECO)". Initial scale had 9 items (p. 6); RECO 9 was removed after cross-loading (p. 7), 8 remain. Self-report statements.'),
 'AI Fundamental Comprehension':('COMP','Explains how AI and generative AI work, classifies AI types and capabilities, tells AI-generated content from human-made content, and justifies the choice of AI tools for learning design.',
   'p. 5 Table 1 (definition); p. 17 Appendix (heading "AI Fundamental Comprehension (12 items)")',
   'Name as printed in the Appendix heading; Table 1 prints "AI fundamental comprehension (COMP)". All 12 initial items retained. Self-report statements.'),
 'AI Pedagogy':('PEDA','Designs, organises, demonstrates and evaluates learning activities that use AI, and sets and explains boundaries for learners\' AI use.',
   'p. 5 Table 1 (definition); p. 18 Appendix (heading "AI Pedagogy (7 items)")',
   'Name as printed in the Appendix heading; Table 1 prints "AI pedagogy (PEDA)". Initial scale had 9 items (p. 6); PEDA 1 and PEDA 9 were removed after cross-loading (p. 7), 7 remain. The Appendix renumbers the 7 items 1-7, while Table 5 (p. 9) keeps the codes PEDA 2-PEDA 8; the article does not print the mapping between the two numberings. Self-report statements.'),
 'AI Ethical Use':('ETHIC','Uses AI ethically and critically by respecting copyright, privacy, institutional rules and provider conditions, disclosing AI use, supervising learners\' use, and thinking independently before turning to AI.',
   'p. 5 Table 1 (definition); p. 18 Appendix (heading "AI Ethical Use (12 items)")',
   'Name as printed in the Appendix heading; Table 1 prints "AI ethical use (ETHIC)". All 12 initial items retained. Self-report statements.'),
}
items=[];ev=[]
for k,g in enumerate(groups,1):
    code,gloss,loc,note=meta[g['name']]
    d=[d for n,d in defs if n.lower().startswith(g['name'].lower())]
    assert len(d)==1
    iid=f'{FID}-{k:03d}'
    items.append(dict(item_id=iid,framework_id=FID,parent_path='AI literacy for pre-service teachers',name_orig=g['name'],desc_orig=d[0],lang='en',locator=loc,ksa_source='',name_en=g['name'],gloss_en=gloss,gloss_by='claude-fable-5-2 (in session)',occupation='6;2',note=note))
    page=17 if k<=2 else 18
    for n,t in g['items']:
        ev.append(dict(evidence_id=f'{iid}-e{n:02d}',framework_id=FID,item_id=iid,ksa='',text_orig=t,lang='en',locator=f'p. {page} Appendix, {g["name"]}, item {n}'))
counts=[
 dict(framework_id=FID,level='constructs',stated='4',stated_where='p. 1 Abstract ("four constructs"); p. 5 Table 1',extracted=str(len(items)),explanation=''),
 dict(framework_id=FID,level='items',stated='4',stated_where='p. 1 Abstract ("four constructs"); p. 5 Table 1',extracted=str(len(items)),explanation='Rule L2: items = the 4 constructs of the scale.'),
 dict(framework_id=FID,level='evidence',stated='39',stated_where='p. 1 Abstract and p. 7 ("39 items"); Appendix headings 8 + 12 + 7 + 12',extracted=str(len(ev)),explanation='Rule L2: evidence = the 39 statements of the revised scale printed in the Appendix (8, 12, 7, 12).'),
 dict(framework_id=FID,level='initial item pool',stated='42',stated_where='p. 1 Abstract; p. 6 section 3.1.1 ("9 ... 12 ... 9 ... 12 ... total were 42 items")',extracted=str(len(ev)),explanation='Rule L2: only the items of the final scale are taken. 39 of the 42 initial items remain and are extracted; 3 were removed (PEDA 9, RECO 9, PEDA 1; p. 7) and their wording is not printed anywhere in the article (the Appendix prints only the 39 revised items).'),
 dict(framework_id=FID,level='items removed in development',stated='3',stated_where='p. 7 section 3.1.3 ("eliminated three items"; PEDA 9, RECO 9, PEDA 1)',extracted='0',explanation='Removed items are not part of the final scale (rule L2) and their wording is not printed: 1 from AI recognition (9 to 8) and 2 from AI pedagogy (9 to 7).'),
]
def w(name,cols,rows):
    with open(OUT+name,'w',encoding='utf-8',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=cols);wr.writeheader();wr.writerows(rows)
w(FID+'.items.csv',['item_id','framework_id','parent_path','name_orig','desc_orig','lang','locator','ksa_source','name_en','gloss_en','gloss_by','occupation','note'],items)
w(FID+'.evidence.csv',['evidence_id','framework_id','item_id','ksa','text_orig','lang','locator'],ev)
w(FID+'.counts.csv',['framework_id','level','stated','stated_where','extracted','explanation'],counts)
for e in ev: print(e['evidence_id'],e['text_orig'])
