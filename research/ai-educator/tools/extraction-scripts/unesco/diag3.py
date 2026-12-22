"""List cells the checker itself scores below 1.0, using the checker's own functions."""
import sys, csv, importlib.util, re
ROOT = '/Users/jira/Downloads/AI for Educator/'
spec = importlib.util.spec_from_file_location('chk', ROOT + 'research/ai-educator/tools/check_items.py')
chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk)
for fid in sys.argv[1:]:
    man = [r for r in csv.DictReader(open(ROOT + 'research/ai-educator/manifest.csv', encoding='utf-8')) if r['source_id'] == fid]
    files = [ROOT + ('' if r['location'] == 'project root' else r['location'] + '/') + r['filename'] for r in man]
    texts = chk.source_texts(files)
    norms = [chk.norm(t) for t in texts]; squashes = [chk.squash(t) for t in texts]
    grams = set()
    for t in norms:
        w = re.findall(r"[a-z0-9']+", t); grams.update(' '.join(w[i:i + 3]) for i in range(len(w) - 2))
    items = list(csv.DictReader(open(ROOT + f'research/ai-educator/extract/{fid}.items.csv', encoding='utf-8')))
    ev = list(csv.DictReader(open(ROOT + f'research/ai-educator/extract/{fid}.evidence.csv', encoding='utf-8')))
    cells = [(r['item_id'], 'name_orig', r['name_orig']) for r in items] + [(r['item_id'], 'desc_orig', r['desc_orig']) for r in items if r['desc_orig']] + [(r['evidence_id'], 'text_orig', r['text_orig']) for r in ev]
    for i, c, t in cells:
        s = chk.found(t, norms, squashes, grams, False)
        if s < 1.0:
            n = chk.norm(t); w = re.findall(r"[a-z0-9']+", n)
            miss = [' '.join(w[k:k + 3]) for k in range(len(w) - 2) if ' '.join(w[k:k + 3]) not in grams]
            print(f'{fid} {i} {c} {s:.3f} missing 3-grams: {miss}')
    print(fid, 'control chars in source text modes:', [t.count(chr(7)) for t in texts])
