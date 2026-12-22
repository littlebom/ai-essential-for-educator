import csv, os
ROOT = '/Users/jira/Downloads/AI for Educator/research/ai-educator/extract/'
ITEM_COLS = ['item_id', 'framework_id', 'parent_path', 'name_orig', 'desc_orig', 'lang', 'locator',
             'ksa_source', 'name_en', 'gloss_en', 'gloss_by', 'occupation', 'note']
EV_COLS = ['evidence_id', 'framework_id', 'item_id', 'ksa', 'text_orig', 'lang', 'locator']
CNT_COLS = ['framework_id', 'level', 'stated', 'stated_where', 'extracted', 'explanation']
GLOSS_BY = 'claude-fable-5-2 (in session)'

def write(fid, items, ev, counts):
    for name, cols, rows in (('items', ITEM_COLS, items), ('evidence', EV_COLS, ev), ('counts', CNT_COLS, counts)):
        path = f'{ROOT}{fid}.{name}.csv'
        with open(path, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            for r in rows:
                assert set(r) == set(cols), (name, set(r) ^ set(cols))
                w.writerow(r)
        print('wrote', path, len(rows))

def pp(pages, offset):
    """printed pages list -> 'p.28 (PDF p.27)' ; offset = printed - pdf"""
    a, b = min(pages), max(pages)
    if a == b:
        return f'p.{a} (PDF p.{a - offset})'
    return f'pp.{a}-{b} (PDF pp.{a - offset}-{b - offset})'
