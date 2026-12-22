import csv, re, sys
def n(s): return re.sub(r'\s+', ' ', s).strip()
srcs = {p: n(open(p, encoding='utf-8').read()) for p in sys.argv[1:]}
ROOT = 'research/ai-educator/extract'
items = list(csv.DictReader(open(f'{ROOT}/YOON26.items.csv', encoding='utf-8', newline='')))
ev = list(csv.DictReader(open(f'{ROOT}/YOON26.evidence.csv', encoding='utf-8', newline='')))
cells = [(r['item_id'], r['name_orig']) for r in items] + [(r['evidence_id'], r['text_orig']) for r in ev]
for p, s in srcs.items():
    miss = [(i, t) for i, t in cells if n(t) not in s]
    print(p.split('/')[-1], 'cells', len(cells), 'exact substring found', len(cells) - len(miss), 'missing', miss)
# parent_path parts
for r in items:
    for part in r['parent_path'].split(' > '):
        for p, s in srcs.items():
            assert part in s, (part, p)
print('parent_path parts all found in both texts')
# evidence numbering: each indicator preceded by its number in source
s = list(srcs.values())[0]
bad = [e['evidence_id'] for e in ev if (re.search(r'indicator (\d)', e['locator']).group(1) + '. ' + e['text_orig']) not in s]
print('indicator number + text not found:', bad)
