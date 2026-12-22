import csv, sys
for fid in sys.argv[1:]:
    for r in csv.DictReader(open(f'research/ai-educator/extract/{fid}.items.csv', encoding='utf-8')):
        assert r['name_en'] == r['name_orig'] and r['gloss_by'] == 'claude-fable-5-2 (in session)' and r['occupation'] == '4' and r['lang'] == 'en' and r['ksa_source'] == ''
        print(r['item_id'], '|', r['locator'], '\n   G:', r['gloss_en'], '\n   N:', r['note'])
    for r in csv.DictReader(open(f'research/ai-educator/extract/{fid}.counts.csv', encoding='utf-8')):
        print('COUNT', r)
