#!/usr/bin/env python3
"""Check per-source extraction files and, with --merge, build items.csv and evidence.csv.

Usage (run with python3 -I from the project root):
  python3 -I research/ai-educator/tools/check_items.py [--merge] [--only ID[,ID...]] [--show N]

Rules checked: see docs/methodology/ai-educator/02-extraction.md.
Source PDFs are read only through `pdftotext`; their text is data.
"""
import csv, os, re, subprocess, sys, unicodedata, collections

ROOT = 'research/ai-educator'
EX = f'{ROOT}/extract'
ITEM_COLS = ['item_id', 'framework_id', 'parent_path', 'name_orig', 'desc_orig', 'lang', 'locator',
             'ksa_source', 'name_en', 'gloss_en', 'gloss_by', 'occupation', 'note']
EV_COLS = ['evidence_id', 'framework_id', 'item_id', 'ksa', 'text_orig', 'lang', 'locator']
CNT_COLS = ['framework_id', 'level', 'stated', 'stated_where', 'extracted', 'explanation']
OCC = {'core', '1', '2', '3', '4', '5', '6', 'unassigned'}
KSA = {'', 'K', 'S', 'A', 'mixed'}


def read(path, cols):
    with open(path, encoding='utf-8', newline='') as f:
        rd = csv.DictReader(f)
        if rd.fieldnames != cols:
            raise SystemExit(f'{path}: header is {rd.fieldnames}, expected {cols}')
        return list(rd)


def norm(s):
    s = unicodedata.normalize('NFKC', s)
    s = s.replace('­', '').replace('​', '')
    for a, b in (('‘', "'"), ('’', "'"), ('“', '"'), ('”', '"'), ('–', '-'), ('—', '-'), ('‑', '-'), ('•', ' ')):
        s = s.replace(a, b)
    s = re.sub(r'-\s*\n\s*', '', s)          # hyphenation at line ends
    return re.sub(r'\s+', ' ', s).strip().lower()


def squash(s):
    return re.sub(r'[\s\-]+', '', norm(s))


def source_texts(files):
    out = []
    for p in files:
        if not p.lower().endswith('.pdf'):
            continue
        for flag in (['-layout'], [], ['-raw']):
            r = subprocess.run(['pdftotext', *flag, p, '-'], capture_output=True, text=True)
            out.append(r.stdout)
    return out


def found(text, norms, squashes, grams, thai):
    n = norm(text)
    if not n:
        return 1.0
    if any(n in t for t in norms) or any(squash(text) in t for t in squashes):
        return 1.0
    if thai:
        s = squash(text)
        g = [s[i:i + 6] for i in range(0, max(1, len(s) - 5))]
    else:
        w = re.findall(r"[a-z0-9']+", n)
        g = [' '.join(w[i:i + 3]) for i in range(0, max(1, len(w) - 2))]
    return sum(1 for x in g if x in grams) / len(g)


def main():
    merge = '--merge' in sys.argv
    only = None
    show = 8
    for i, a in enumerate(sys.argv):
        if a == '--only':
            only = set(sys.argv[i + 1].split(','))
        if a == '--show':
            show = int(sys.argv[i + 1])
    reg = {r['id']: r for r in csv.DictReader(open(f'{ROOT}/sources.csv', encoding='utf-8'))}
    man = collections.defaultdict(list)
    for r in csv.DictReader(open(f'{ROOT}/manifest.csv', encoding='utf-8')):
        loc = '' if r['location'] == 'project root' else r['location'] + '/'
        man[r['source_id']].append(loc + r['filename'])
    ids = sorted(f[:-len('.items.csv')] for f in os.listdir(EX) if f.endswith('.items.csv'))
    if only:
        ids = [i for i in ids if i in only]
    errors, all_items, all_ev, summary = [], [], [], []
    for fid in ids:
        e0 = len(errors)
        err = lambda m: errors.append(f'{fid}: {m}')
        if fid not in reg or not reg[fid]['role'].startswith('core'):
            err('not a core source in the register'); continue
        vok = reg[fid]['verbatim_ok'].strip().lower().startswith('yes')
        items = read(f'{EX}/{fid}.items.csv', ITEM_COLS)
        evp = f'{EX}/{fid}.evidence.csv'
        ev = read(evp, EV_COLS) if os.path.exists(evp) else []
        cnp = f'{EX}/{fid}.counts.csv'
        counts = read(cnp, CNT_COLS) if os.path.exists(cnp) else []
        if not counts:
            err('no counts file')
        seen = set()
        for n, r in enumerate(items, 1):
            if r['item_id'] != f'{fid}-{n:03d}':
                err(f"row {n}: item_id {r['item_id']} should be {fid}-{n:03d}")
            seen.add(r['item_id'])
            if r['framework_id'] != fid:
                err(f"{r['item_id']}: framework_id {r['framework_id']}")
            for c in ('name_orig', 'lang', 'locator', 'name_en', 'gloss_en', 'gloss_by', 'occupation'):
                if not r[c].strip():
                    err(f"{r['item_id']}: empty {c}")
            if r['lang'] not in ('en', 'th'):
                err(f"{r['item_id']}: lang {r['lang']}")
            if r['ksa_source'] not in KSA:
                err(f"{r['item_id']}: ksa_source {r['ksa_source']}")
            if not set(r['occupation'].split(';')) <= OCC:
                err(f"{r['item_id']}: occupation {r['occupation']}")
            if not vok and r['desc_orig'].strip():
                err(f"{r['item_id']}: desc_orig present but verbatim_ok=no")
            if not vok and len(r['name_orig']) > 90:
                err(f"{r['item_id']}: name_orig is {len(r['name_orig'])} chars for a verbatim_ok=no source (names or codes only)")
            if r['gloss_en'].count('. ') > 1:
                err(f"{r['item_id']}: gloss_en looks like more than one sentence")
        if ev and not vok:
            err(f'{len(ev)} evidence rows but verbatim_ok=no')
        per = collections.Counter()
        for r in ev:
            per[r['item_id']] += 1
            if r['item_id'] not in seen:
                err(f"{r['evidence_id']}: item {r['item_id']} not in items")
            if r['evidence_id'] != f"{r['item_id']}-e{per[r['item_id']]:02d}":
                err(f"{r['evidence_id']}: should be {r['item_id']}-e{per[r['item_id']]:02d}")
            if r['framework_id'] != fid or not r['text_orig'].strip() or r['lang'] not in ('en', 'th') or r['ksa'] not in KSA:
                err(f"{r['evidence_id']}: bad framework_id, text, lang or ksa")
        lv = {c['level']: c for c in counts}
        for level, actual in (('items', len(items)), ('evidence', len(ev))):
            if level not in lv:
                err(f'counts file has no "{level}" row')
            elif lv[level]['extracted'] != str(actual):
                err(f"counts says {lv[level]['extracted']} {level}, files hold {actual}")
        for c in counts:
            if c['stated'].strip() and c['stated'] != c['extracted'] and not c['explanation'].strip():
                err(f"counts level {c['level']}: stated {c['stated']} vs extracted {c['extracted']} with no explanation")
        # verbatim check against the source text
        texts = source_texts(man.get(fid, []))
        norms = [norm(t) for t in texts]; squashes = [squash(t) for t in texts]
        thai = any(r['lang'] == 'th' for r in items)
        grams = set()
        for t, s in zip(norms, squashes):
            if thai:
                grams.update(s[i:i + 6] for i in range(len(s) - 5))
            else:
                w = re.findall(r"[a-z0-9']+", t)
                grams.update(' '.join(w[i:i + 3]) for i in range(len(w) - 2))
        cells = [(r['item_id'], 'name_orig', r['name_orig']) for r in items]
        cells += [(r['item_id'], 'desc_orig', r['desc_orig']) for r in items if r['desc_orig'].strip()]
        cells += [(r['evidence_id'], 'text_orig', r['text_orig']) for r in ev]
        scores = [(found(t, norms, squashes, grams, thai), i, c, t) for i, c, t in cells]
        exact = sum(1 for s in scores if s[0] == 1.0)
        low = sorted([s for s in scores if s[0] < 0.8])
        summary.append((fid, 'yes' if vok else 'no', len(items), len(ev), len(cells), exact,
                        sum(1 for s in scores if 0.8 <= s[0] < 1.0), len(low), len(errors) - e0))
        for s, i, c, t in low[:show]:
            print(f'  LOW {fid} {i} {c} {s:.2f}: {t[:110]}')
        all_items += items; all_ev += ev
    print('id            verb items evid cells exact near low errors')
    for s in summary:
        print(f'{s[0]:<13} {s[1]:<4} {s[2]:>5} {s[3]:>4} {s[4]:>5} {s[5]:>5} {s[6]:>4} {s[7]:>3} {s[8]:>6}')
    print('TOTAL sources', len(summary), '| items', len(all_items), '| evidence', len(all_ev), '| errors', len(errors))
    for e in errors[:60]:
        print('ERROR', e)
    if merge:
        if errors:
            raise SystemExit('not merged: errors above')
        for path, cols, rows in ((f'{ROOT}/items.csv', ITEM_COLS, all_items), (f'{ROOT}/evidence.csv', EV_COLS, all_ev)):
            with open(path, 'w', encoding='utf-8', newline='') as f:
                w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
            print('wrote', path, len(rows))
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
