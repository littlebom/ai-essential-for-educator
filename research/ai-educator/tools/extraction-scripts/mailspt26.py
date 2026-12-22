import csv, re, subprocess
S='/private/tmp/claude-501/s/262724988188/scratchpad/txt2/'
ROOT='/Users/jira/Downloads/AI for Educator/research/ai-educator/'
OUT=ROOT+'extract/'
FID='MAILSPT26'
SUP=ROOT+'sources/raw/MAILSPT26/Supplementary_file_1.pdf'
def run(*a): return subprocess.run(['pdftotext',*a],capture_output=True,text=True).stdout
# ---- Appendix B: code + English column, cropped (x 86-288 pt), pages 2-3
eng={};page={}
for pg in (2,3):
    cur=None
    for l in run('-layout','-f',str(pg),'-l',str(pg),'-x','86','-y','0','-W','202','-H','792',SUP,'-').split('\n'):
        m=re.match(r'\s*([a-e]\d\d)\s+(\S.*)$',l)
        if m:
            cur=m.group(1); assert cur not in eng; eng[cur]=m.group(2).strip(); page[cur]=pg
        elif cur and l.strip() and pg==page[cur]:
            eng[cur]+=' '+l.strip()
# repair the one end-of-line hyphen that belongs to the word (checked on the page: "AI-" / "generated content")
for k,v in eng.items():
    if re.search(r'- ',v): print('HYPHEN-SPACE',k,v)
eng['e06']=eng['e06'].replace('AI- generated','AI-generated')
print('Appendix B rows:',len(eng),{c:sum(1 for k in eng if k[0]==c) for c in 'abcde'})
# ---- flags from Appendix B (full-page layout) and Appendix A
full=run('-layout',SUP,'-').split('\f')
def flags(text):
    out={}
    for l in text.split('\n'):
        m=re.match(r'\s*(?:Ethical Use|Monitor|Motivate|Regulate|Evaluate)?\s*([a-e]\d\d)\s.*?\s(Yes|No)(?:\s+(Yes|No))?\s*$',l)
        if m: out[m.group(1)]=(m.group(2),m.group(3) or '')
    return out
fa=flags(full[0]); fb=flags(full[1]+full[2])
print('flags A',len(fa),'flags B',len(fb),'equal',fa==fb)
assert len(fa)==60 and len(fb)==60 and fa==fb and set(fb)==set(eng)
sel=[k for k in sorted(fb) if fb[k][0]=='Yes']; ret=[k for k in sorted(fb) if fb[k][1]=='Yes']
print('selected',len(sel),'retained',len(ret),ret)
assert all(fb[k][1]=='' for k in fb if fb[k][0]=='No')
# ---- article codes: Tables 5, 8, 18 and scoring text
art=open(S+'MAILSPT26.layout.txt',encoding='utf-8').read().split('\f')
def codes(p): return re.findall(r'^\s*(?:Evaluate|Ethical use|Regulate|Monitor|Motivate)?\s*([a-e]\d)\s+\d\.\d',p.replace('\u2003',' ').replace('\u00a0',' ').replace('\x07',' '),flags=re.M)
t5=codes(art[9]); t8=codes(art[11]); t18=codes(art[16])
print('T5',len(t5),'T8',len(t8),'T18',len(t18))
norm=lambda c:f'{c[0]}{int(c[1:]):02d}'
assert len(t5)==len(t8)==len(t18)==30
assert set(map(norm,t5))==set(map(norm,t8))==set(map(norm,t18))==set(ret)
print('article codes == Appendix B retained: True')
removed_article=['a2','a3','b7','b8','c2','c5','d7','d8','e5','e6']
assert sorted(map(norm,removed_article))==sorted(set(sel)-set(ret))
# ---- definitions from the article (flow text), checked against the page image
flow=re.sub(r'\s+',' ',open(S+'MAILSPT26.flow.txt',encoding='utf-8').read())
defs={
 'a':'The Ethical Use dimension encompasses transparency, authorship, independent work, fairness, disclosure, and compliance with course or institutional expectations.',
 'b':'The Metacognitive Monitoring (Monitor) dimension concerns the metacognitive use of AI to assess what is understood, what remains unclear, and what requires further study.',
 'c':'The Motivational Regulation (Motivate) dimension therefore assesses the strategic use of AI for motivational regulation, rather than motivation toward AI itself or emotional dependence on AI.',
 'd':'The Behavioral Regulation (Regulate) dimension assesses AI-supported planning and behavioral regulation.',
 'e':'The Critical Evaluation (Evaluate) dimension involves checking accuracy, comparing AI responses with reliable sources, identifying unsupported claims, and questioning outputs before using them.'}
for k,d in defs.items(): assert d in flow,(k,d)
dims=[('a','Ethical Use','Ethical Use','p. 4 "Ethical use" (definition)',
       'Uses AI tools in coursework honestly by following course rules and academic integrity policies, doing independent work where required, and not presenting AI-generated work as their own.'),
      ('b','Metacognitive Monitoring (Monitor)','Monitor','p. 3 "Metacognitive monitoring (monitor)" (definition)',
       'Uses AI tools to check their own understanding of a topic, notice gaps and confusion, and review progress while working on a learning task.'),
      ('c','Motivational Regulation (Motivate)','Motivate','p. 3 "Motivational regulation (motivate)" (definition)',
       'Uses AI tools to keep up their own motivation, effort and confidence when study tasks feel difficult or unappealing.'),
      ('d','Behavioral Regulation (Regulate)','Regulate','p. 4 "Behavioral regulation (regulate)" (definition)',
       'Uses AI tools to plan and organise their own study by identifying resources, dividing assignments into steps, setting priorities and scheduling time.'),
      ('e','Critical Evaluation (Evaluate)','Evaluate','p. 4 "Critical evaluation (evaluate)" (definition)',
       'Checks AI-generated information for accuracy, relevance and agreement with reliable academic sources before accepting or using it.')]
items=[];ev=[]
for k,(c,name,short,loc,gloss) in enumerate(dims,1):
    iid=f'{FID}-{k:03d}'
    mine=[x for x in ret if x[0]==c]; assert len(mine)==6
    dropped_efa=[x for x in sel if x[0]==c and x not in ret]; notsel=[x for x in sorted(fb) if x[0]==c and fb[x][0]=='No']
    note=(f'Dimension of MAILS-PT (order as listed in the article: Ethical Use, Monitor, Motivate, Regulate, Evaluate). Name as printed in the Abstract and p. 3; tables and Appendix B print the short label "{short}". '
          f'Pool of 12 items ({c}01-{c}12); 8 selected by expert review; 6 retained after EFA: {", ".join(mine)}. Removed after EFA: {", ".join(dropped_efa)}; not selected by experts: {", ".join(notsel)}. '
          'The article writes item codes without the leading zero (a1), Appendix B with it (a01). desc_orig is the defining sentence only; the section continues with further explanation. '
          'The scale measures AI use in the student teacher\'s own learning, not teaching with AI. Self-report statements; item wording is printed only in Supplementary file 1.')
    items.append(dict(item_id=iid,framework_id=FID,parent_path='Multidimensional Aspects of AI Literacy Scale for Pre-Service Teachers (MAILS-PT)',name_orig=name,desc_orig=defs[c],lang='en',
        locator=f'fpsyg-2026-1948694.pdf {loc}; p. 8 Table 2; Supplementary_file_1.pdf pp. 2-3 Appendix B',ksa_source='',name_en=name,gloss_en=gloss,gloss_by='claude-fable-5-2 (in session)',occupation='6',note=note))
    for n,x in enumerate(mine,1):
        ev.append(dict(evidence_id=f'{iid}-e{n:02d}',framework_id=FID,item_id=iid,ksa='',text_orig=eng[x],lang='en',
            locator=f'Supplementary_file_1.pdf p. {page[x]} Appendix B, item {x}, English column (Retained after EFA = Yes); article code {x[0]}{int(x[1:])} in Tables 5, 8, 18'))
counts=[
 dict(framework_id=FID,level='dimensions',stated='5',stated_where='article p. 1 Abstract; p. 8 Table 2',extracted='5',explanation=''),
 dict(framework_id=FID,level='items',stated='5',stated_where='article p. 1 Abstract; p. 8 Table 2',extracted=str(len(items)),explanation='Rule L2: items = the 5 dimensions of the scale.'),
 dict(framework_id=FID,level='evidence',stated='30',stated_where='article p. 1 Abstract ("retained 30 items, six per dimension"); p. 8 Table 2 (Total, Retained after EFA = 30); p. 6 Scoring',extracted=str(len(ev)),
      explanation='Rule L2: evidence = the 30 retained items, English wording only. Reconciled: the 30 codes in article Table 5 (p. 10), Table 8 (p. 12) and Table 18 (p. 17) equal the 30 rows marked "Retained after EFA = Yes" in Appendix A and Appendix B of the supplement. The Turkish wording of the same 30 items is printed beside the English and was not extracted.'),
 dict(framework_id=FID,level='initial item pool',stated='60',stated_where='article p. 1 Abstract; p. 5 ("60 items, with 12 items for each of five dimensions"); p. 8 Table 2 (Total 60)',extracted='30',
      explanation='Appendix B (supplement pp. 2-3) prints 60 coded rows, 12 per construct (a01-a12 ... e01-e12), counted on the page images and by script; Appendix A (p. 1) lists the same 60 codes. Stated pool = rows counted. An earlier rough count of 54 rows was a text-parsing miss, not a defect of the source. Only the 30 retained items are extracted (rule L2); 30 pool items were dropped: 20 not selected by experts and 10 removed after EFA.'),
 dict(framework_id=FID,level='items selected by expert review (EFA candidates)',stated='40',stated_where='article p. 1 Abstract; p. 8 Table 2 (Total 40); p. 8 ("Of the 40 candidate items entered into EFA, 10 were removed")',extracted='30',
      explanation='40 rows are marked "Selected by expert opinion = Yes" in Appendix B (8 per construct). 10 of them were removed after EFA and are not extracted (rule L2): a02, a03, b07, b08, c02, c05, d07, d08, e05, e06 (article p. 8 lists the same ten as a2, a3, b7, b8, c2, c5, d7, d8, e5, e6).'),
 dict(framework_id=FID,level='judgment quiz items (AI-Assisted Learning Judgment Quiz)',stated='15',stated_where='article p. 1 Abstract; p. 6; supplement Appendix C (pp. 4-7)',extracted='0',
      explanation='Not extracted: a separate 15-item scenario-based multiple-choice quiz (3 per dimension) used as a concurrent criterion measure; it is not part of the MAILS-PT scale.'),
]
def w(name,cols,rows):
    with open(OUT+name,'w',encoding='utf-8',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=cols);wr.writeheader();wr.writerows(rows)
w(FID+'.items.csv',['item_id','framework_id','parent_path','name_orig','desc_orig','lang','locator','ksa_source','name_en','gloss_en','gloss_by','occupation','note'],items)
w(FID+'.evidence.csv',['evidence_id','framework_id','item_id','ksa','text_orig','lang','locator'],ev)
w(FID+'.counts.csv',['framework_id','level','stated','stated_where','extracted','explanation'],counts)
for e in ev: print(e['evidence_id'],'|',e['text_orig'],'|',e['locator'][:60])
