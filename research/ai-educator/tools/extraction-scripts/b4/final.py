import csv, re, unicodedata, hashlib
for fid in ['GHAMRAWI25', 'DEMATTHEWS26', 'IJEM26']:
    for f in ('items', 'evidence', 'unlinked-evidence', 'counts'):
        p = f'research/ai-educator/extract/{fid}.{f}.csv'
        rows = list(csv.DictReader(open(p, encoding='utf-8', newline='')))
        bad = []
        for r in rows:
            for k, v in r.items():
                if '⁣' in v or '  ' in v or v != v.strip() or '\n' in v or '�' in v or '€' in v or unicodedata.normalize('NFC', v) != v or re.search('[ﬀ-ﬄ]', v):
                    bad.append((r.get('item_id') or r.get('evidence_id') or r.get('level'), k))
        print(p.split('/')[-1], len(rows), 'bad cells:', bad)
    it = list(csv.DictReader(open(f'research/ai-educator/extract/{fid}.items.csv', encoding='utf-8')))
    print('  flagged:', [(r['item_id'], r['name_orig']) for r in it if r['note'].startswith('not competency-like')])
    print('  gloss first words:', sorted({r['gloss_en'].split()[0] for r in it}))
r = [x for x in csv.DictReader(open('research/ai-educator/extract/DEMATTHEWS26.items.csv', encoding='utf-8')) if x['item_id'][-3:] in ('005', '006', '010')]
for x in r: print(x['item_id'], x['name_orig'], '=>', x['note'][-150:])
