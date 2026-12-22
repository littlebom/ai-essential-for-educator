import importlib.util, csv, re, sys, collections
spec = importlib.util.spec_from_file_location('chk', 'research/ai-educator/tools/check_items.py')
chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk)
ROOT = 'research/ai-educator'
man = collections.defaultdict(list)
for r in csv.DictReader(open(f'{ROOT}/manifest.csv', encoding='utf-8')):
    loc = '' if r['location'] == 'project root' else r['location'] + '/'
    man[r['source_id']].append(loc + r['filename'])
for fid in sys.argv[1:]:
    items = list(csv.DictReader(open(f'{ROOT}/extract/{fid}.items.csv', encoding='utf-8', newline='')))
    ev = list(csv.DictReader(open(f'{ROOT}/extract/{fid}.evidence.csv', encoding='utf-8', newline='')))
    texts = chk.source_texts(man[fid])
    norms = [chk.norm(t) for t in texts]; squashes = [chk.squash(t) for t in texts]
    grams = set()
    for t in norms:
        w = re.findall(r"[a-z0-9']+", t); grams.update(' '.join(w[i:i+3]) for i in range(len(w)-2))
    cells = [(r['item_id'], 'name_orig', r['name_orig']) for r in items] + [(r['item_id'], 'desc_orig', r['desc_orig']) for r in items if r['desc_orig']] + [(r['evidence_id'], 'text_orig', r['text_orig']) for r in ev]
    for i, c, t in cells:
        s = chk.found(t, norms, squashes, grams, False)
        if 0.8 <= s < 1.0:
            # find first trigram not in grams
            w = re.findall(r"[a-z0-9']+", chk.norm(t)); miss = [' '.join(w[k:k+3]) for k in range(len(w)-2) if ' '.join(w[k:k+3]) not in grams]
            print('NEAR', fid, i, c, round(s, 3), '| missing trigrams:', miss[:8], '| len', len(t))
