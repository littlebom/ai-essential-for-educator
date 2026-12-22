"""For cells that are not exact substrings: check that the cell is a concatenation of at most N pieces each found verbatim in the source text."""
import sys, csv, importlib.util
ROOT = '/Users/jira/Downloads/AI for Educator/'
spec = importlib.util.spec_from_file_location('chk', ROOT + 'research/ai-educator/tools/check_items.py')
chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk)
fid = sys.argv[1]
man = [r for r in csv.DictReader(open(ROOT + 'research/ai-educator/manifest.csv', encoding='utf-8')) if r['source_id'] == fid]
files = [ROOT + ('' if r['location'] == 'project root' else r['location'] + '/') + r['filename'] for r in man]
sq = [chk.squash(t) for t in chk.source_texts(files)]
items = list(csv.DictReader(open(ROOT + f'research/ai-educator/extract/{fid}.items.csv', encoding='utf-8')))
ev = list(csv.DictReader(open(ROOT + f'research/ai-educator/extract/{fid}.evidence.csv', encoding='utf-8')))
cells = [(r['item_id'], 'name', r['name_orig'], r['locator']) for r in items] + [(r['item_id'], 'desc', r['desc_orig'], r['locator']) for r in items if r['desc_orig']] + [(r['evidence_id'], 'text', r['text_orig'], r['locator']) for r in ev]
bad = 0
for i, c, t, loc in cells:
    s = chk.squash(t)
    if any(s in x for x in sq): continue
    pieces = []; pos = 0
    while pos < len(s):
        best = 0
        for x in sq:
            lo, hi = 0, len(s) - pos
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if s[pos:pos + mid] in x: lo = mid
                else: hi = mid - 1
            best = max(best, lo)
        if best == 0:
            pieces.append(('MISSING', s[pos:pos + 30])); pos += 1; break
        pieces.append(best); pos += best
    flag = '' if all(isinstance(p, int) and p >= 12 for p in pieces) and len(pieces) <= 4 else '  <<< CHECK'
    if flag: bad += 1
    print(i, c, 'pieces', pieces, '|', loc[-40:], flag)
print('to check:', bad)
