import sys, re
AREAS=['Technical Understanding','Evaluative Skills','Practical Application','Ethical Considerations']
for path in sys.argv[1:]:
    lines=open(path,encoding='utf-8').read().split('\n')
    part=None; area=None; rows={}
    for ln in lines:
        s=ln.strip()
        if 'educause.edu/content' in ln or '| EDUCAUSE' in ln: continue
        if re.match(r'^Suggested \w+ Outcomes$',s): part='outcomes'; area=None; continue
        if re.match(r'^\w+ Competencies$',s): part='competencies'; area=None; continue
        if s in AREAS: area=s; continue
        if s in ('Notes','Conclusion') : part=None
        if not part or not area or not s: continue
        if s.startswith('Competency'): continue
        # first-column label fragments: text starting before column 30 and short
        m=re.match(r'^( {0,22})(\S.{0,26}?)(?:\s{3,}|$)',ln)
        if m and len(m.group(2))<=24 and not m.group(2).endswith('.'):
            rows.setdefault((part,area),[]).append(m.group(2).strip())
    print('==',path.split('-')[-1])
    for part in ('competencies','outcomes'):
        for a in AREAS:
            fr=rows.get((part,a),[])
            print(f'  {part:12} {a:24} label-fragments={len(fr)} :: '+' | '.join(fr))
