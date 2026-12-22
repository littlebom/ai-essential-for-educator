#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Step 4: embed items and score cross-source pairs. Standard library only.

  plan    no network: counts requests, estimates tokens and cost (the dry-run)
  embed   calls the embedding API (metered): needs --order "<owner's words>"
  pairs   cosine for all cross-source pairs, from the stored vectors

Run from the project root:
  python3 -I research/ai-educator/tools/embed_pairs.py plan

The API key is read from the environment variable GEMINI_API_KEY, or from a
.env file given with --env-file (the line GEMINI_API_KEY=...), or from the file
named by GEMINI_API_KEY_FILE (default ~/.config/ai-educator/gemini.key).
It is sent in a request header, never printed and never written to a file.

Models: gemini-embedding-001 takes taskType in the request. gemini-embedding-2
does not (provider documentation read 2026-12-15): the task goes in the text as
the prefix "task: sentence similarity | query: ".
"""
import argparse, collections, csv, hashlib, json, math, operator, os, shutil, sys, time
import urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # research/ai-educator
OUT = os.path.join(ROOT, 'out')
BANDS = [(0.60, 0.70), (0.70, 0.75), (0.75, 0.80), (0.80, 0.85), (0.85, 0.90), (0.90, 1.0001)]
# Sources the owner ruled are one source for support counts (01-sources.md, decision 20).
# Pairs inside a group are scored but kept out of the pilot sample.
COUNT_WITH = [frozenset({'INSAARD26', 'UNESCO-T'})]
ENDPOINT = 'https://generativelanguage.googleapis.com/v1beta/models/%s:embedContent'


def read_csv(name):
    with open(os.path.join(ROOT, name), encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


PREFIX2 = 'task: sentence similarity | query: '


def uses_prefix(model):
    return model.startswith('gemini-embedding-2')


def load_items(a):
    items = read_csv('items.csv')
    excl = {r['item_id'] for r in read_csv('cluster-exclusions.csv')}
    keep = [r for r in items if r['item_id'] not in excl]
    for r in keep:
        base = r['name_en'].strip() + ': ' + r['gloss_en'].strip()
        r['_text'] = (PREFIX2 + base) if uses_prefix(a.model) else base
        r['_sha'] = hashlib.sha256(r['_text'].encode('utf-8')).hexdigest()
    return items, excl, keep


def cache_path(a):
    return os.path.join(OUT, 'embeddings', '%s__%s__%d.jsonl' % (a.model, a.task, a.dim))


def load_cache(path):
    got = {}
    if os.path.exists(path):
        with open(path, encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line:
                    o = json.loads(line)
                    got[o['item_id']] = o
    return got


def same_group(a, b):
    return any(a in g and b in g for g in COUNT_WITH)


def pair_counts(keep):
    n = len(keep)
    fw = collections.Counter(r['framework_id'] for r in keep)
    same = sum(v * (v - 1) // 2 for v in fw.values())
    grp = 0
    for g in COUNT_WITH:
        g = sorted(g)
        for i in range(len(g)):
            for j in range(i + 1, len(g)):
                grp += fw[g[i]] * fw[g[j]]
    return n * (n - 1) // 2, same, grp


def cmd_plan(a):
    items, excl, keep = load_items(a)
    path = cache_path(a)
    cache = load_cache(path)
    todo = [r for r in keep if cache.get(r['item_id'], {}).get('text_sha256') != r['_sha']]
    chars = sum(len(r['_text']) for r in todo)
    words = sum(len(r['_text'].split()) for r in todo)
    longest = max((len(r['_text']) for r in keep), default=0)
    allp, same, grp = pair_counts(keep)
    lo, hi = chars / 4.0, chars / 3.0
    free = shutil.disk_usage(ROOT).free
    print('DRY-RUN (no network call was made)')
    print('items in items.csv            %d' % len(items))
    print('excluded (cluster-exclusions) %d' % len(excl))
    print('items to embed                %d from %d sources' % (len(keep), len({r['framework_id'] for r in keep})))
    print('already stored for this model %d' % (len(keep) - len(todo)))
    print('requests needed               %d (one text per request)' % len(todo))
    print('model / task / dimensions     %s / %s / %d' % (a.model, a.task, a.dim))
    print('task sent as                  %s' % ('text prefix "%s"' % PREFIX2 if uses_prefix(a.model) else 'taskType field'))
    print('characters to send            %d (%d words; longest text %d characters)' % (chars, words, longest))
    print('tokens, estimated             %d to %d (characters / 4 to characters / 3; not a tokenizer count)' % (lo, hi))
    print('price used                    USD %.2f per 1M input tokens' % a.price)
    print('cost, estimated               USD %.4f to %.4f' % (lo * a.price / 1e6, hi * a.price / 1e6))
    print('pairs: all / same source / cross-source  %d / %d / %d' % (allp, same, allp - same))
    print('cross-source pairs kept out of the pilot sample (one-source groups)  %d' % grp)
    print('vector file                   %s (about %.0f MB when complete)' % (os.path.relpath(path, ROOT), len(keep) * a.dim * 11 / 1e6))
    print('free disk                     %.1f GB' % (free / 1e9))
    print('api key available             %s' % ('yes' if find_key(a) else 'no'))


def find_key(a):
    k = os.environ.get('GEMINI_API_KEY', '').strip()
    if k:
        return k
    if a.env_file and os.path.exists(a.env_file):
        with open(a.env_file, encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line.startswith('export '):
                    line = line[7:].strip()
                if line.startswith('GEMINI_API_KEY='):
                    v = line.split('=', 1)[1].strip().strip('"').strip("'")
                    if v:
                        return v
    p = os.environ.get('GEMINI_API_KEY_FILE') or os.path.expanduser('~/.config/ai-educator/gemini.key')
    if os.path.exists(p):
        with open(p, encoding='utf-8') as f:
            return f.read().strip()
    return ''


def call(model, key, text, task, dim):
    body = {'model': 'models/' + model, 'content': {'parts': [{'text': text}]}}
    if not uses_prefix(model):
        body['taskType'] = task
    if dim != 3072:
        body['outputDimensionality'] = dim
    req = urllib.request.Request(ENDPOINT % model, data=json.dumps(body).encode('utf-8'), method='POST',
                                 headers={'Content-Type': 'application/json', 'x-goog-api-key': key})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode('utf-8'))


def cmd_embed(a):
    if not a.order:
        sys.exit('refused: this makes metered API calls. Pass --order with the owner\'s order, after a dry-run.')
    key = find_key(a)
    if not key:
        sys.exit('no API key found (GEMINI_API_KEY or key file)')
    if shutil.disk_usage(ROOT).free < 300e6:
        sys.exit('less than 300 MB free disk: stopped before any call')
    _, _, keep = load_items(a)
    path = cache_path(a)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    cache = load_cache(path)
    todo = [r for r in keep if cache.get(r['item_id'], {}).get('text_sha256') != r['_sha']]
    if a.limit:
        todo = todo[:a.limit]
    print('order: %s' % a.order)
    print('requests to make: %d' % len(todo))
    made = fail = 0
    with open(path, 'a', encoding='utf-8') as f:
        for r in todo:
            vals = None
            for attempt in range(6):
                try:
                    made += 1
                    o = call(a.model, key, r['_text'], a.task, a.dim)
                    vals = o['embedding']['values']
                    break
                except urllib.error.HTTPError as e:
                    if e.code in (429, 500, 503):
                        time.sleep(min(60, 2 ** attempt * 2))
                        continue
                    print('HTTP %d on %s: stopped' % (e.code, r['item_id']))
                    print((e.read().decode('utf-8', 'replace'))[:400])
                    vals = None
                    break
                except (urllib.error.URLError, TimeoutError) as e:
                    time.sleep(min(60, 2 ** attempt * 2))
            if vals is None:
                fail += 1
                print('failed: %s (stopping; rerun to resume)' % r['item_id'])
                break
            if len(vals) != a.dim:
                sys.exit('unexpected dimensions %d on %s' % (len(vals), r['item_id']))
            f.write(json.dumps({'item_id': r['item_id'], 'text_sha256': r['_sha'], 'model': a.model, 'task': a.task,
                                'dim': a.dim, 'values': [round(v, 8) for v in vals]}) + '\n')
            f.flush()
            time.sleep(a.sleep)
    cache = load_cache(path)
    done = sum(1 for r in keep if cache.get(r['item_id'], {}).get('text_sha256') == r['_sha'])
    print('requests made (including retries): %d | failed items: %d | stored: %d of %d' % (made, fail, done, len(keep)))


def cmd_pairs(a):
    _, _, keep = load_items(a)
    cache = load_cache(cache_path(a))
    miss = [r['item_id'] for r in keep if cache.get(r['item_id'], {}).get('text_sha256') != r['_sha']]
    if miss:
        sys.exit('vectors missing or stale for %d items, e.g. %s' % (len(miss), miss[:3]))
    vec, norms = {}, []
    for r in keep:
        v = cache[r['item_id']]['values']
        n = math.sqrt(sum(x * x for x in v))
        norms.append(n)
        vec[r['item_id']] = [x / n for x in v]
    rows = []
    for i in range(len(keep)):
        ri = keep[i]
        vi = vec[ri['item_id']]
        for j in range(i + 1, len(keep)):
            rj = keep[j]
            if ri['framework_id'] == rj['framework_id']:
                continue
            s = sum(map(operator.mul, vi, vec[rj['item_id']]))
            rows.append((s, ri['item_id'], ri['framework_id'], rj['item_id'], rj['framework_id'],
                         'no' if same_group(ri['framework_id'], rj['framework_id']) else 'yes'))
    rows.sort(key=lambda x: (-x[0], x[1], x[3]))
    out = os.path.join(OUT, 'pairs.csv')
    if os.path.exists(out):
        os.makedirs(os.path.join(OUT, 'archive'), exist_ok=True)
        shutil.move(out, os.path.join(OUT, 'archive', 'pairs.%s.csv' % time.strftime('%Y%m%dT%H%M%S')))
    with open(out, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['item_a', 'framework_a', 'item_b', 'framework_b', 'score', 'pilot_pool'])
        for s, ia, fa, ib, fb, pool in rows:
            w.writerow([ia, fa, ib, fb, '%.6f' % s, pool])
    sc = [r[0] for r in rows]
    print('vector norms before normalising: min %.6f max %.6f' % (min(norms), max(norms)))
    print('cross-source pairs: %d | score min %.4f median %.4f max %.4f' % (len(rows), min(sc), sorted(sc)[len(sc) // 2], max(sc)))
    print('band          all pairs   in pilot pool')
    print('below 0.60    %9d   %9d' % (sum(1 for r in rows if r[0] < 0.60), sum(1 for r in rows if r[0] < 0.60 and r[5] == 'yes')))
    for lo, hi in BANDS:
        print('%.2f-%.2f     %9d   %9d' % (lo, min(hi, 1.0), sum(1 for r in rows if lo <= r[0] < hi),
                                          sum(1 for r in rows if lo <= r[0] < hi and r[5] == 'yes')))
    print('written: %s' % os.path.relpath(out, ROOT))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('cmd', choices=['plan', 'embed', 'pairs'])
    p.add_argument('--model', default='gemini-embedding-001')
    p.add_argument('--task', default='SEMANTIC_SIMILARITY')
    p.add_argument('--dim', type=int, default=3072)
    p.add_argument('--price', type=float, default=None, help='USD per 1M input tokens; default from the pricing page read 2026-12-15')
    p.add_argument('--env-file', default='', help='a .env file holding GEMINI_API_KEY')
    p.add_argument('--order', default='', help="the owner's order for the metered run, quoted")
    p.add_argument('--limit', type=int, default=0, help='embed at most this many items (for a first test)')
    p.add_argument('--sleep', type=float, default=0.25)
    a = p.parse_args()
    if uses_prefix(a.model) and a.task == 'SEMANTIC_SIMILARITY':
        a.task = 'sentence-similarity-prefix'
    if a.price is None:
        a.price = 0.20 if uses_prefix(a.model) else 0.15
    {'plan': cmd_plan, 'embed': cmd_embed, 'pairs': cmd_pairs}[a.cmd](a)


if __name__ == '__main__':
    main()
