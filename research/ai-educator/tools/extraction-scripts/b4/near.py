import sys, csv, re, collections, importlib.util
spec = importlib.util.spec_from_file_location('chk', 'research/ai-educator/tools/check_items.py'); chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk)
man = collections.defaultdict(list)
for r in csv.DictReader(open('research/ai-educator/manifest.csv', encoding='utf-8')):
    man[r['source_id']].append(('' if r['location'] == 'project root' else r['location'] + '/') + r['filename'])
for fid in ['GHAMRAWI25', 'DEMATTHEWS26', 'IJEM26']:
    texts = chk.source_texts(man[fid]); norms = [chk.norm(t) for t in texts]; sq = [chk.squash(t) for t in texts]
    grams = set()
    for t in norms:
        w = re.findall(r"[a-z0-9']+", t); grams.update(' '.join(w[i:i+3]) for i in range(len(w)-2))
    cells = []
    for r in csv.DictReader(open(f'research/ai-educator/extract/{fid}.items.csv', encoding='utf-8')):
        cells += [(r['item_id'], 'name_orig', r['name_orig']), (r['item_id'], 'desc_orig', r['desc_orig'])]
    for f in ('evidence', 'unlinked-evidence'):
        for r in csv.DictReader(open(f'research/ai-educator/extract/{fid}.{f}.csv', encoding='utf-8')):
            cells.append((r['evidence_id'], 'text_orig', r['text_orig']))
    for i, c, t in cells:
        if not t.strip(): continue
        s = chk.found(t, norms, sq, grams, False)
        if s < 1.0:
            w = re.findall(r"[a-z0-9']+", chk.norm(t)); miss = [' '.join(w[k:k+3]) for k in range(len(w)-2) if ' '.join(w[k:k+3]) not in grams]
            print(fid, i, c, f'{s:.2f}', 'missing trigrams:', miss[:6])
