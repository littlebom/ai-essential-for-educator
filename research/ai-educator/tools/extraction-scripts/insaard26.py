import csv, re, sys
sys.path.insert(0,'/private/tmp/claude-501/s/262724988188/scratchpad/scripts')
from insaard_fix import fix
S='/private/tmp/claude-501/s/262724988188/scratchpad/txt2/'
OUT='/Users/jira/Downloads/AI for Educator/research/ai-educator/extract/'
FID='INSAARD26'
pages=fix(open(S+'INSAARD26.layout.txt',encoding='utf-8').read()).split('\f')
dims=[];comps=[];inds=[]
for pg in (5,6,7):
    p=pages[pg-1]; i=p.index('Table 1')
    j=p.index('ภาพรวมสมรรถนะนักศึกษาวิชาชีพครูด้านปัญญาประดิษฐ์',i) if pg==7 else len(p)
    lines=[l for l in p[i:j].split('\n') if l.strip()]
    k=0
    while k<len(lines):
        l=lines[k].strip(); k+=1
        m=re.match(r'ด้านที่ (\d) (.+?)\s{2,}(\d\.\d\d)\s+(\d\.\d\d)$',l)
        if m: dims.append(dict(n=int(m.group(1)),name=m.group(2),page=pg,M=m.group(3),SD=m.group(4))); continue
        m=re.match(r'(\d)\.(\d) (.+?)\s{2,}(\d\.\d\d)\s+(\d\.\d\d)$',l)
        if m:
            inds.append(dict(d=int(m.group(1)),i=int(m.group(2)),text=m.group(3),page=pg,comp=len(comps))); continue
        if re.match(r'[฀-๿]',l) and '(' in l and not re.search(r'\d\.\d\d$',l) and not l.startswith('ประเด็น') and not l.startswith('ผลการวิเคราะห์'):
            while l.count('(')>l.count(')'):
                l+=' '+lines[k].strip(); k+=1
            m=re.match(r'(.+?) \(([A-Za-z][^()]*)\)$',l); assert m,l
            comps.append(dict(th=m.group(1),en=m.group(2),page=pg,d=dims[-1]['n'] if (pg!=7) else 5,printed=l)); continue
print(len(dims),len(comps),len(inds))
assert len(dims)==5 and len(comps)==15 and len(inds)==45
for c,cp in enumerate(comps,1):
    mine=[x for x in inds if x['comp']==c]
    assert len(mine)==3 and all(x['d']==cp['d'] for x in mine),(c,mine)
    assert [x['i'] for x in mine]==[(c-1)%3*3+1+t for t in range(3)]
# sanity of repaired Thai
MARK='[ัิ-ฺ็-๎ำ]'
for s in [d['name'] for d in dims]+[c['th'] for c in comps]+[x['text'] for x in inds]:
    assert '�' not in s
    assert not re.search('('+MARK+r')\1',s),s
    assert not re.search('[่-๋][ัิ-ู]',s),s      # tone mark before a vowel mark
    assert not re.search(r'(^|[\s(])'+MARK,s),s                              # mark without a base consonant
    assert not re.search(r'[ก-ฮ] [ก-ฮ] [ก-ฮ] ',s),s  # letter-spaced text
dim_en={1:'Human-centered mindset',2:'Ethics of AI',3:'AI foundations and applications',4:'AI pedagogy',5:'AI for professional learning'}
gloss=[
 "Recognises that AI supports rather than replaces the teacher, and uses own judgement when weighing AI advice and deciding how to use AI in an educational context.",
 "Takes responsibility for the effects of using AI by checking the accuracy of AI output before using it and correcting errors that arise from its use.",
 "Considers the impact of AI on learners and society, promotes responsible use of AI for the common good, and attends to learners' equal access to AI technology.",
 "Knows the ethical principles for using AI and applies them by respecting other people's rights, privacy and dignity and by using AI transparently and with academic honesty.",
 "Uses AI safely and appropriately by taking care not to disclose personal data through AI systems and by weighing possible risks before use.",
 "Takes part in discussions about ethical AI use, supports the educational institution's AI guidelines, and advises others on using AI responsibly.",
 "Knows the basic concepts and working principles of AI, its role in education, and the AI tools that can be used for learning and teaching.",
 "Selects AI tools that fit an educational task, writes prompts that produce the intended output, and applies AI to support own learning.",
 "Uses AI to create learning media, creative work, and new ideas or educational innovations.",
 "Uses AI to help design learning activities, develop learning media suited to learners, and support the teaching practicum.",
 "Integrates AI into approaches to learning management, matches the choice of AI to learner characteristics, and designs activities that encourage learners to use AI creatively.",
 "Uses AI to develop new forms of learning and to foster analytical thinking and problem solving, and is ready to use AI to raise the quality of future learning management.",
 "Uses AI to learn new knowledge, follow developments in the teaching profession, and plan own development towards becoming a professional teacher.",
 "Uses AI to exchange learning with classmates or fellow professionals, support collaboration in a learning community, and share professional knowledge or experience.",
 "Adapts to changes in education brought about by AI, uses AI to solve problems in professional practice, and is ready to use AI to create future educational innovations.",
]
dname={d['n']:d['name'] for d in dims}
items=[];ev=[]
for c,cp in enumerate(comps,1):
    iid=f'{FID}-{c:03d}'; d=cp['d']; mine=[x for x in inds if x['comp']==c]
    first,last=f"{d}.{mine[0]['i']}",f"{d}.{mine[-1]['i']}"
    extra=''
    if c==15: extra=' This component name uses "AI" where the other two components of the dimension use "ปัญญาประดิษฐ์"; kept as printed. The dimension heading is on p. 6; this component is on the continuation of Table 1 on p. 7.'
    note=(f'Table 1 prints the name as "{cp["printed"]}"; name_orig is the Thai part, name_en is the source\'s own English label in the parentheses (not a translation by Claude). '
          f'Dimension {d} of 5 ("ด้านที่ {d} {dname[d]}"; English given on p. 2: {dim_en[d]}); component {(c-1)%3+1} of 3 in the dimension. The source prints no definition of the component (desc_orig blank); it is specified only by indicators {first}-{last}. '
          'The source tags no K/S/A. Built by the authors on the UNESCO AI Competency Framework for Teachers (2024). '
          'Thai text: the PDF text layer doubles every Thai vowel and tone mark and inserts U+FFFD; the cells were repaired by script (duplicates and U+FFFD removed) and checked character by character against the page image.'+extra)
    items.append(dict(item_id=iid,framework_id=FID,parent_path=dname[d],name_orig=cp['th'],desc_orig='',lang='th',
        locator=f'p. {cp["page"]} Table 1, ด้านที่ {d}, component heading above indicators {first}-{last}',ksa_source='',name_en=cp['en'],gloss_en=gloss[c-1],gloss_by='claude-fable-5-2 (in session)',occupation='6',note=note))
    for n,x in enumerate(mine,1):
        ev.append(dict(evidence_id=f'{iid}-e{n:02d}',framework_id=FID,item_id=iid,ksa='',text_orig=x['text'],lang='th',locator=f'p. {x["page"]} Table 1, indicator {x["d"]}.{x["i"]}'))
counts=[
 dict(framework_id=FID,level='dimensions',stated='5',stated_where='p. 2 Introduction ("5 ด้าน 15 องค์ประกอบ 45 ตัวบ่งชี้"); p. 4 research instrument; pp. 5-7 Table 1',extracted='5',explanation='The 5 dimensions are carried in parent_path, not as item rows.'),
 dict(framework_id=FID,level='items',stated='15',stated_where='p. 2 Introduction, p. 3 and p. 4 ("15 องค์ประกอบ"); pp. 5-7 Table 1 (3 component headings per dimension)',extracted=str(len(items)),explanation='Rules L1 and L2 give the same result here: items = the 15 components (lowest named level; the source calls them องค์ประกอบ); the 5 dimensions are parent_path.'),
 dict(framework_id=FID,level='evidence',stated='45',stated_where='p. 2 Introduction, p. 3 and p. 4 ("45 ตัวบ่งชี้ รวม 45 ข้อ"); pp. 5-7 Table 1 (indicators 1.1-5.9)',extracted=str(len(ev)),explanation='Evidence = the 45 indicators (the 45 statements of the rating-scale questionnaire), 3 per component, 9 per dimension.'),
]
def w(name,cols,rows):
    with open(OUT+name,'w',encoding='utf-8',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=cols);wr.writeheader();wr.writerows(rows)
w(FID+'.items.csv',['item_id','framework_id','parent_path','name_orig','desc_orig','lang','locator','ksa_source','name_en','gloss_en','gloss_by','occupation','note'],items)
w(FID+'.evidence.csv',['evidence_id','framework_id','item_id','ksa','text_orig','lang','locator'],ev)
w(FID+'.counts.csv',['framework_id','level','stated','stated_where','extracted','explanation'],counts)
for it in items: print(it['item_id'],'|',it['parent_path'],'|',it['name_orig'],'|',it['name_en'],'|',it['locator'])
for e in ev: print(e['evidence_id'],'|',e['text_orig'],'|',e['locator'])
