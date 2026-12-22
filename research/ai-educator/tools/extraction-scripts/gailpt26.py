import csv, re
S='/private/tmp/claude-501/s/262724988188/scratchpad/txt2/'
OUT='/Users/jira/Downloads/AI for Educator/research/ai-educator/extract/'
FID='GAILPT26'
T=open(S+'GAILPT26.layout.txt',encoding='utf-8').read()
L=T.split('\n')
a=next(i for i,l in enumerate(L) if l.strip().startswith('Table 1. Maximum Likelihood'))
b=next(i for i,l in enumerate(L) if 'Eigenvalues' in l and i>a)
t1={};fac=None;order=[]
for l in L[a:b]:
    m=re.match(r'\s*Factor (\d): (.+?)\s*$',l)
    if m: fac=(int(m.group(1)),m.group(2)); continue
    m=re.match(r'\s*Item (\d+)\) (.+?)\s{2,}(\.\d+)\s+(\.\d+)\s*$',l)
    if m:
        t1[int(m.group(1))]=(fac,m.group(2)); order.append(int(m.group(1)))
print(len(t1),order)
a=next(i for i,l in enumerate(L) if l.strip().startswith('Table 3. Unstandardized'))
b=next(i for i,l in enumerate(L) if l.strip().startswith('Note: *All t values'))
t3=[int(m) for l in L[a:b] for m in re.findall(r'^\s+(?:[A-Za-z]+\s+)?Item (\d+)\s+\d',l)]
print(len(t3),t3)
assert len(t1)==20 and len(t3)==15 and set(t3)<=set(t1)
# factor membership per Table 3: first 9 rows IAE, last 6 RVR (row labels are vertically merged cells)
f3={n:(1 if k<9 else 2) for k,n in enumerate(t3)}
for n in t3: assert t1[n][0][0]==f3[n],n
def sent(start,end):
    i=T.index(start); j=T.index(end,i)+len(end)
    return re.sub(r'\s+',' ',T[i:j])
d1=sent('The label signals that the','learning work.')
d2=sent('The label captures the union','classroom practice.')
print(d1);print(d2)
facs={1:'Instructional Application and Engagement',2:'Reflective Verification and Responsibility'}
assert {f for f,_ in t1.values()}=={(1,facs[1]),(2,facs[2])}
dropped={1:[n for n in order if t1[n][0][0]==1 and n not in t3],2:[n for n in order if t1[n][0][0]==2 and n not in t3]}
print(dropped)
gl={1:'Uses generative AI tools to prepare lessons, write clear prompts, find teaching materials and save time, and stays interested in exploring and improving AI skills.',
    2:'Checks AI answers and explanations for correctness before accepting them, knows AI can be wrong, and considers responsible data use and the effects of AI on people and society.'}
desc={1:d1,2:d2}
alt={1:'Applied Engagement and Instructional Integration',2:'Responsible and Reflective Use'}
items=[];ev=[]
for k in (1,2):
    iid=f'{FID}-{k:03d}'
    nf=sum(1 for n in t3 if f3[n]==k); n1=sum(1 for n in order if t1[n][0][0]==k)
    note=(f'Factor {k} of the final 15-item scale. Name as printed in Table 1 (p. 928), Table 3 (p. 931) and the Figure 2 note; the Abstract (p. 914) and Conclusion (pp. 933-934) call the same factor "{alt[k]}". '
          f'{n1} items loaded on this factor in the EFA (Table 1); {nf} remain in the final CFA model (Table 3); Table 1 items dropped at CFA: {", ".join(str(x) for x in dropped[k])}. '
          'The source prints no formal definition of the factor: desc_orig is the sentence on p. 929 that explains what the label captures. Self-report statements.')
    items.append(dict(item_id=iid,framework_id=FID,parent_path='Generative AI Literacy Scale for Preservice Teachers (GAIL-PT)',name_orig=facs[k],desc_orig=desc[k],lang='en',
        locator='p. 928 (PDF p. 15) Table 1; p. 929 (PDF p. 16) label explanation; p. 931 (PDF p. 18) Table 3',ksa_source='',name_en=facs[k],gloss_en=gl[k],gloss_by='claude-fable-5-2 (in session)',occupation='6',note=note))
    c=0
    for n in order:
        if t1[n][0][0]==k and n in t3:
            c+=1
            ev.append(dict(evidence_id=f'{iid}-e{c:02d}',framework_id=FID,item_id=iid,ksa='',text_orig=t1[n][1],lang='en',locator=f'p. 928 (PDF p. 15) Table 1, Item {n}; retained in Table 3 (p. 931)'))
counts=[
 dict(framework_id=FID,level='factors',stated='2',stated_where='p. 914 Abstract ("two-factor model"); p. 928 Table 1; p. 931 Table 3',extracted='2',explanation=''),
 dict(framework_id=FID,level='items',stated='2',stated_where='p. 914 Abstract ("two-factor model"); p. 928 Table 1; p. 931 Table 3',extracted=str(len(items)),explanation='Rule L2: items = the 2 factors of the final scale.'),
 dict(framework_id=FID,level='evidence',stated='15',stated_where='p. 930 ("final fifteen-item Model 2"); p. 931 Table 3 title ("15-Item"), 9 + 6 rows',extracted=str(len(ev)),explanation='Rule L2: evidence = the 15 statements of the final scale; wording taken from Table 1 by item number.'),
 dict(framework_id=FID,level='initial item pool',stated='42',stated_where='p. 914 Abstract; p. 926 ("forty-two statements ... seven items aligned to each conceptual domain")',extracted=str(len(ev)),explanation='Rule L2: only the items of the final scale are taken (15 of the 42). The article prints the wording of only the 20 items that loaded in the EFA (Table 1); the other 22 initial items are not printed anywhere in the article.'),
 dict(framework_id=FID,level='items printed in Table 1 (EFA solution)',stated='20',stated_where='p. 927 ("Factor 1 comprised twelve items", "Factor 2 consisted of eight items"); p. 930 ("twenty-item exploratory solution"); p. 928 Table 1 (12 + 8 rows counted)',extracted='15',explanation='Rule L2: only items in the final scale are taken. 5 of the 20 Table 1 items were deleted at CFA (standardized weight below .60) and are absent from Table 3: Items 11, 12, 18 (Factor 1) and Items 23, 38 (Factor 2).'),
 dict(framework_id=FID,level='initial conceptual domains',stated='6',stated_where='p. 914 Abstract; pp. 923-925 "Six Core Domains of AI Literacy"',extracted='0',explanation='Not extracted: the six domains (conceptual understanding, use and application, evaluation and verification, ethics and responsibility, pedagogical integration, affective readiness) are the pre-analysis blueprint from the scoping review; the final scale replaces them with 2 factors, and the items are not printed by domain.'),
]
def w(name,cols,rows):
    with open(OUT+name,'w',encoding='utf-8',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=cols);wr.writeheader();wr.writerows(rows)
w(FID+'.items.csv',['item_id','framework_id','parent_path','name_orig','desc_orig','lang','locator','ksa_source','name_en','gloss_en','gloss_by','occupation','note'],items)
w(FID+'.evidence.csv',['evidence_id','framework_id','item_id','ksa','text_orig','lang','locator'],ev)
w(FID+'.counts.csv',['framework_id','level','stated','stated_where','extracted','explanation'],counts)
for e in ev: print(e['evidence_id'],'|',e['text_orig'],'|',e['locator'])
for i in items: print(i['note'])
