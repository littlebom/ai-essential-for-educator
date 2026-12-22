#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Step 4.3: stratified random sample of cross-source pairs for the owner to label.

Run from the project root:  python3 -I research/ai-educator/tools/pilot_sample.py
Reads out/pairs.csv (pilot_pool = yes only). Writes out/pilot-pairs.csv in shuffled
order. Refuses to overwrite a file that already holds owner answers.
Band edges and sizes were fixed on 2026-12-15 from pair counts per band only,
before any pair was looked at (03-clustering.md, decision 12).
"""
import csv, os, random, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEED = 20261215
BANDS = [  # (low, high, pairs to sample)
    (0.65, 0.75, 5), (0.75, 0.80, 5), (0.80, 0.85, 6), (0.85, 0.875, 8),
    (0.875, 0.90, 8), (0.90, 0.925, 10), (0.925, 1.0001, 10),
]
COLS = ['pilot_id', 'item_a', 'framework_a', 'item_b', 'framework_b', 'score', 'band', 'band_pairs',
        'band_sampled', 'weight', 'owner_answer', 'answered', 'note']


def main():
    out = os.path.join(ROOT, 'out', 'pilot-pairs.csv')
    if os.path.exists(out):
        with open(out, encoding='utf-8', newline='') as f:
            if any(r.get('owner_answer', '').strip() for r in csv.DictReader(f)):
                sys.exit('refused: out/pilot-pairs.csv already holds owner answers')
    with open(os.path.join(ROOT, 'out', 'pairs.csv'), encoding='utf-8', newline='') as f:
        pool = [r for r in csv.DictReader(f) if r['pilot_pool'] == 'yes']
    pool.sort(key=lambda r: (r['item_a'], r['item_b']))  # order independent of score
    rng = random.Random(SEED)
    picked = []
    for lo, hi, k in BANDS:
        band = [r for r in pool if lo <= float(r['score']) < hi]
        take = rng.sample(band, min(k, len(band)))
        label = '%.3f-%.3f' % (lo, min(hi, 1.0))
        for r in take:
            a, b = (r['item_a'], r['framework_a']), (r['item_b'], r['framework_b'])
            if rng.random() < 0.5:
                a, b = b, a
            picked.append({'item_a': a[0], 'framework_a': a[1], 'item_b': b[0], 'framework_b': b[1],
                           'score': r['score'], 'band': label, 'band_pairs': len(band), 'band_sampled': len(take),
                           'weight': '%.4f' % (len(band) / len(take)), 'owner_answer': '', 'answered': '', 'note': ''})
        print('%s  pairs %6d  sampled %2d' % (label, len(band), len(take)))
    rng.shuffle(picked)
    for n, r in enumerate(picked, 1):
        r['pilot_id'] = 'P%02d' % n
    with open(out, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(picked)
    items = {r['item_a'] for r in picked} | {r['item_b'] for r in picked}
    print('pilot pairs %d | distinct items %d | seed %d | written out/pilot-pairs.csv' % (len(picked), len(items), SEED))


if __name__ == '__main__':
    main()
