"""Show which verbatim cells are not exact substrings of the pdftotext output, and the longest matching prefix/suffix."""
import sys, csv, importlib.util, collections
ROOT = '/Users/jira/Downloads/AI for Educator/'
spec = importlib.util.spec_from_file_location('chk', ROOT + 'research/ai-educator/tools/check_items.py')
chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk)
fid = sys.argv[1]
man = [r for r in csv.DictReader(open(ROOT + 'research/ai-educator/manifest.csv', encoding='utf-8')) if r['source_id'] == fid]
files = [ROOT + ('' if r['location'] == 'project root' else r['location'] + '/') + r['filename'] for r in man]
texts = chk.source_texts(files)
sq = [chk.squash(t) for t in texts]
items = list(csv.DictReader(open(ROOT + f'research/ai-educator/extract/{fid}.items.csv', encoding='utf-8')))
ev = list(csv.DictReader(open(ROOT + f'research/ai-educator/extract/{fid}.evidence.csv', encoding='utf-8')))
cells = [(r['item_id'], 'name', r['name_orig']) for r in items] + [(r['item_id'], 'desc', r['desc_orig']) for r in items if r['desc_orig']] + [(r['evidence_id'], 'text', r['text_orig']) for r in ev]
n = 0
for i, c, t in cells:
    s = chk.squash(t)
    if any(s in x for x in sq): continue
    n += 1
    # longest prefix found in any text
    best = 0; bt = None
    for x in sq:
        lo, hi = 0, len(s)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if s[:mid] in x: lo = mid
            else: hi = mid - 1
        if lo > best: best, bt = lo, x
    print(f'{i} {c}: len {len(s)}, prefix ok {best}; cell continues: ...{s[max(0,best-25):best]}|{s[best:best+40]}')
    if bt is not None and best > 20:
        k = bt.find(s[:best]); print('     source continues:', bt[k+best:k+best+60])
print('not exact:', n)
