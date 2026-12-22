import sys, re, json, collections
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/unesco')
import cs_struct
S = '/private/tmp/claude-501/s/262724988188/scratchpad/'
items = cs_struct.parse()
doc = open(S + 'txt2/UNESCO-CS22.txt').read()
toks = collections.Counter(re.sub(r"^[^\w]+|[^\w]+$", '', t).lower() for t in doc.split())
dic = set(w.strip().lower() for w in open('/usr/share/dict/words'))
cases = collections.OrderedDict()
def scan(lines_, where):
    for a, b in zip(lines_, lines_[1:]):
        if a.rstrip().endswith('-'):
            wa = a.split()[-1]; wb = b.split()[0]
            key = wa + '|' + wb
            j = re.sub(r"[^\w-]+$", '', (wa[:-1] + wb)).lower(); k = re.sub(r"[^\w-]+$", '', (wa + wb)).lower()
            cases.setdefault(key, []).append((where, toks[j], toks[k], j in dic or j.rstrip('s') in dic))
for it in items:
    for b in it['desc_bullets']: scan(b['lines'], it['name'] + ' desc')
    for lv, bl in it['levels'].items():
        for b in bl: scan(b['lines'], it['name'] + ' ' + lv)
for k, v in cases.items():
    w, nj, nk, d = v[0]
    verdict = 'JOIN' if (nj > 0 or d) and nk == 0 else ('KEEP' if nk > 0 and nj == 0 and not d else '??')
    print(f'{verdict:5} {k:40} joined_in_doc={nj} hyph_in_doc={nk} dict={d}  x{len(v)}  {w}')
