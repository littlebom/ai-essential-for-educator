import sys, re, json, os
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/unesco')
import cols as C
S = '/private/tmp/claude-501/s/262724988188/scratchpad/'
hp = S + 'scripts/unesco/t_hyph.json'
keep = json.load(open(hp)) if os.path.exists(hp) else {}
pages = json.load(open(S + 'txt2/UNESCO-T.cols.json'))
blocks = []
for p in pages:
    c = p['cols']
    w = f"p{p['printed']}"
    aspect = C.join(c[0], keep, w + ' aspect')
    comp = C.join(c[1], keep, w + ' comp')
    m = re.match(r'(\d\.\d) (.*?): (.*)$', comp)
    cg = C.join(c[2], keep, w + ' CG'); lo = C.join(c[3], keep, w + ' LO')
    def split(t, pre):
        parts = re.split(rf'(?=(?<![\w(]){pre}\d\.\d\.\d )', t)
        parts = [x.strip() for x in parts if x.strip()]
        return parts
    blocks.append({'printed': p['printed'], 'pdf_page': p['pdf_page'], 'aspect': aspect, 'code': m.group(1), 'name': m.group(2), 'desc': m.group(3),
                   'cg': split(cg, 'CG'), 'lo': split(lo, 'LO')})
json.dump(blocks, open(S + 'txt2/UNESCO-T.blocks.json', 'w'), ensure_ascii=False, indent=1)
for b in blocks:
    print(f"\n=== p{b['printed']} [{b['aspect']}] {b['code']} | {b['name']} |")
    print('  DESC:', b['desc'])
    for x in b['cg'] + b['lo']: print('  -', x)
print('\nHYPH')
for h in C.HY: print(h)
