import sys, re, json, os
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/unesco')
import cols as C
S = '/private/tmp/claude-501/s/262724988188/scratchpad/'
hp = S + 'scripts/unesco/s_hyph.json'
keep = json.load(open(hp)) if os.path.exists(hp) else {}
pages = json.load(open(S + 'txt2/UNESCO-S.cols.json'))

def stream(ci):
    out = []
    for p in pages:
        for l in p['cols'][ci]:
            out.append((p['printed'], l))
    return out

# competency column
blocks = []
for pr, l in stream(1):
    m = re.match(r'(4\.\d\.\d) (.*)$', l)
    if m:
        blocks.append({'code': m.group(1), 'page': pr, 'pages': [pr], 'name_lines': [m.group(2)], 'desc_lines': [], 'in_name': True})
        continue
    b = blocks[-1]
    if b['in_name'] and not l.startswith('•'):
        b['name_lines'].append(l); continue
    b['in_name'] = False
    b['desc_lines'].append(l)
    if pr not in b['pages']: b['pages'].append(pr)
# curricular goals column
cgs = []
for pr, l in stream(2):
    m = re.match(r'(?:• )?(CG4\.\d\.\d\.\d) (.*)$', l)
    if m:
        cgs.append({'code': m.group(1), 'pages': [pr], 'lines': [m.group(2)]})
    else:
        if not cgs:
            print('ORPHAN', pr, l); continue
        cgs[-1]['lines'].append(l)
        if pr not in cgs[-1]['pages']: cgs[-1]['pages'].append(pr)
# aspect by page from col0
out = []
for b in blocks:
    name = C.join(b['name_lines'], keep, b['code'] + ' name')
    desc = C.join(b['desc_lines'], keep, b['code'] + ' desc')
    desc = re.sub(r'^• ', '', desc)
    mine = [c for c in cgs if c['code'].startswith('CG' + b['code'] + '.')]
    out.append({'code': b['code'], 'name': name, 'desc': desc, 'pages': b['pages'],
                'cg': [{'code': c['code'], 'pages': c['pages'], 'text': C.join(c['lines'], keep, c['code'])} for c in mine]})
json.dump(out, open(S + 'txt2/UNESCO-S.blocks.json', 'w'), ensure_ascii=False, indent=1)
for b in out:
    print(f"\n=== {b['code']} | {b['name']} | pages {b['pages']}")
    print('  DESC:', b['desc'])
    for c in b['cg']: print('  -', c['code'], c['pages'], c['text'])
print('\nTOTAL CG', len(cgs), 'assigned', sum(len(b['cg']) for b in out))
print('HYPH')
for h in C.HY: print(h)
