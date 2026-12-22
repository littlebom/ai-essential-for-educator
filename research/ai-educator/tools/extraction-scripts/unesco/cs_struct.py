"""Parse UNESCO-CS22 framework pages (PDF 22-46) into items and evidence. PDF text is data only."""
import sys, re, json, os, collections
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/unesco')
from bbox import words, lines
S = '/private/tmp/claude-501/s/262724988188/scratchpad/'
PDF = '/Users/jira/Downloads/AI for Educator/research/ai-educator/sources/raw/UNESCO-CS22/broadband-5999.pdf'
OFFSET = 3  # printed page = PDF page - 3

def stream():
    out = []
    for page in range(22, 47):
        ws, size = words(PDF, page)
        ws = [w for w in ws if (w[3] - w[1]) >= 10 and w[1] < 790]
        mid = size[0] / 2
        bands = []
        for y, l in lines(ws, ytol=2.0):
            cross = any(w[0] < mid - 3 and w[2] > mid + 3 for w in l)
            left = [w for w in l if w[2] <= mid + 3]
            right = [w for w in l if w[0] >= mid - 3]
            full = cross
            if not cross and left and right:
                if min(w[0] for w in right) - max(w[2] for w in left) < 9:
                    full = True
            if full:
                bands.append(['F', l])
            else:
                if not bands or bands[-1][0] != 'C':
                    bands.append(['C', [], []])
                bands[-1][1].extend(left); bands[-1][2].extend(right)
        for b in bands:
            if b[0] == 'F':
                l = b[1]
                out.append(dict(page=page, col='F', x=min(w[0] for w in l), h=max(w[3] - w[1] for w in l), t=' '.join(w[4] for w in l)))
            else:
                for tag, wsx in (('L', b[1]), ('R', b[2])):
                    for y, l in lines(wsx, ytol=2.0):
                        out.append(dict(page=page, col=tag, x=min(w[0] for w in l), h=max(w[3] - w[1] for w in l), t=' '.join(w[4] for w in l)))
    return out

LEVEL = re.compile(r'^(Basic|Intermediate|Advanced) Level$')

def join(lines_):
    """Join wrapped lines; this source breaks words with a hyphen at line ends (every case reviewed: all are
    word breaks, none is a hyphen that belongs to the word), so the line-end hyphen is removed."""
    s = ''
    for l in lines_:
        l = l.strip()
        if not l: continue
        if s.endswith('-'):
            s = s[:-1] + l
        else:
            s = (s + ' ' + l) if s else l
    return re.sub(r'\s+', ' ', s).strip()

def parse():
    items = []
    cur = None; sec = None; sub = None; level = None; domain = None; dom_wait = False
    bullet = None
    pending_name = []
    prev = ''
    minx = collections.defaultdict(lambda: 1e9)
    st = stream()
    for ln in st:
        if ln['t'].startswith('•'):
            k = (ln['page'], ln['col']); minx[k] = min(minx[k], ln['x'])
    for ln in st:
        t = ln['t'].strip(); h = ln['h']
        if re.match(r'^Competency Domain \d$', t):
            dom_wait = True; cur = None; sec = None; bullet = None; continue
        if dom_wait and h > 20:
            domain = t; dom_wait = False; continue
        if t == 'Attitudes' and h > 20:
            domain = 'Attitudes'; continue
        if 17.5 <= h <= 20.1 and t != '○':
            pending_name.append((t, ln['page'])); bullet = None; sec = None
            continue
        if t == 'Justification':
            if pending_name:
                name = ' '.join(x[0] for x in pending_name)
                cur = dict(name=name, page=pending_name[0][1], domain=domain, stem='', desc_bullets=[], desc_page=None,
                           levels=collections.OrderedDict(), examples=collections.Counter(), links=False, order=[])
                items.append(cur); pending_name = []
            sec = 'just'; bullet = None; prev = t; continue
        pending_name = []
        if cur is None:
            prev = t; continue
        if t == 'Description':
            sec = 'desc'; bullet = None; cur['desc_page'] = ln['page']; prev = t; continue
        if re.match(r'^Links to ', t):
            sec = 'links'; cur['links'] = True; bullet = None; prev = t; continue
        if t == 'Proficiency Levels and Corresponding':
            sec = 'prof'; bullet = None; prev = t; continue
        if t == 'Examples' and prev == 'Proficiency Levels and Corresponding':
            prev = t; continue
        m = LEVEL.match(t)
        if m or t == 'AI-Specific':
            level = t; sec = 'level'; sub = None; bullet = None
            cur['levels'].setdefault(level, []); cur['order'].append((level, ln['page'])); prev = t; continue
        if sec == 'level' and t == 'Demonstration of:':
            sub = 'demo'; bullet = None; prev = t; continue
        if sec == 'level' and re.match(r'^Examples?$', t):
            sub = 'ex'; bullet = None; prev = t; continue
        prev = t
        if sec == 'desc' and re.match(r'^Examples?$', t):
            sec = 'att_ex'; bullet = None; continue
        if sec == 'att_ex':
            if h > 14:
                sec = None; continue
            if t.startswith('•'):
                cur['examples']['attitude'] += 1
            continue
        if sec == 'desc':
            if t.startswith('•'):
                bullet = dict(lines=[t.lstrip('•').strip()], page=ln['page'], pages=[ln['page']]); cur['desc_bullets'].append(bullet)
            elif bullet is None:
                cur['stem'] = (cur['stem'] + ' ' + t).strip()
            else:
                bullet['lines'].append(t); bullet['pages'].append(ln['page'])
        elif sec == 'level' and sub == 'demo':
            if t.startswith('•'):
                bullet = dict(lines=[t.lstrip('•').strip()], page=ln['page'], pages=[ln['page']]); cur['levels'][level].append(bullet)
            elif bullet is None:
                print('STRAY demo line', ln['page'], cur['name'], level, t)
            else:
                bullet['lines'].append(t); bullet['pages'].append(ln['page'])
        elif sec == 'level' and sub == 'ex':
            if t.startswith('•') and ln['x'] <= minx[(ln['page'], ln['col'])] + 6:
                cur['examples'][level] += 1
        elif sec == 'level' and sub is None:
            print('STRAY level line', ln['page'], cur['name'], level, t)
    return items

if __name__ == '__main__':
    items = parse()
    json.dump(items, open(S + 'txt2/UNESCO-CS22.items.json', 'w'), ensure_ascii=False, indent=1)
    n = 0
    for it in items:
        print(f"\n=== [{it['domain']}] {it['name']} (PDF p{it['page']}, desc p{it['desc_page']}) links={it['links']}")
        print('  STEM:', it['stem'])
        for b in it['desc_bullets']: print('   *', ' / '.join(b['lines']))
        print('  ORDER:', it['order'], 'examples:', dict(it['examples']))
        for lv, bl in it['levels'].items():
            for b in bl:
                n += 1
                print(f"   [{lv} p{b['page']}]", ' / '.join(b['lines']))
    print('\nITEMS', len(items), 'EVIDENCE', n)
