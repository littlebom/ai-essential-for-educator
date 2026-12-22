"""Longest run of consecutive words shared between our own-words cells and the source text (L4 check)."""
import csv, re, subprocess, collections
ROOT = 'research/ai-educator'
man = collections.defaultdict(list)
for r in csv.DictReader(open(f'{ROOT}/manifest.csv', encoding='utf-8')):
    loc = '' if r['location'] == 'project root' else r['location'] + '/'
    man[r['source_id']].append(loc + r['filename'])
def words(s):
    return re.findall(r"[a-z0-9']+", s.lower().replace('’', "'"))
for fid in ('ISTE24', 'EDUCAUSE24', 'TPQIAI', 'DP24'):
    src = []
    for p in man[fid]:
        for flag in (['-layout'], []):
            src.append(' '.join(words(subprocess.run(['pdftotext', *flag, p, '-'], capture_output=True, text=True).stdout)))
    rows = list(csv.DictReader(open(f'{ROOT}/extract/{fid}.items.csv', encoding='utf-8')))
    worst = []
    for r in rows:
        for col in ('gloss_en', 'name_en', 'note') if fid != 'EDUCAUSE24' and fid != 'DP24' else ('gloss_en', 'note'):
            w = words(r[col]); best = (0, '')
            for i in range(len(w)):
                for j in range(len(w), i + best[0], -1):
                    seg = ' ' + ' '.join(w[i:j]) + ' '
                    if any(seg in ' ' + t + ' ' for t in src):
                        best = (j - i, seg.strip()); break
            worst.append((best[0], r['item_id'], col, best[1]))
    worst.sort(reverse=True)
    print(fid, 'max shared run (words):')
    for x in worst[:8]:
        print('   ', x)
