#!/usr/bin/env python3
"""Step 8: look for drafted K/S/A statements that say the same thing.

  plan    no network: counts requests, estimates tokens and cost (the dry-run)
  embed   calls the embedding API (metered): needs --order "<owner's words>"
  pairs   cosine for all pairs of statements, from the stored vectors
          -> out/ksa-pairs.csv (the highest pairs, for reading)

Both the English and the Thai text of every statement are embedded (two texts per
statement), with the model and task wording of Step 4 (embed_pairs.py). The threshold of
Step 4 (0.875) was set on source items, not on these statements, and is shown only as a
reference line: the pairs are for reading, a score alone removes nothing.

Run: python3 -I research/ai-educator/tools/ksa_dups.py plan --env-file <file>
Standard library only. The API key is handled as in embed_pairs.py.
"""
import argparse
import collections
import csv
import hashlib
import json
import math
import operator
import os
import shutil
import sys
import time
import urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import embed_pairs as ep

OUT = ep.OUT
LANGS = ("en", "th")


def load(a):
    with open(os.path.join(OUT, "ksa-items.csv"), encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    texts = []
    for r in rows:
        for lang in LANGS:
            t = (ep.PREFIX2 if ep.uses_prefix(a.model) else "") + r["text_" + lang].strip()
            texts.append({"item_id": "%s#%s" % (r["ksa_id"], lang), "ksa_id": r["ksa_id"], "lang": lang, "unit": r["unit"],
                          "kind": r["kind"], "text": r["text_" + lang].strip(), "_text": t,
                          "_sha": hashlib.sha256(t.encode("utf-8")).hexdigest()})
    return rows, texts


def cache_path(a):
    return os.path.join(OUT, "embeddings", "ksa__%s__%s__%d.jsonl" % (a.model, a.task, a.dim))


def cmd_plan(a):
    rows, texts = load(a)
    cache = ep.load_cache(cache_path(a))
    todo = [t for t in texts if cache.get(t["item_id"], {}).get("text_sha256") != t["_sha"]]
    chars = sum(len(t["_text"]) for t in todo)
    n = len(rows)
    print("DRY-RUN (no network call was made)")
    print("statements %d | texts to embed %d (English and Thai) | already stored %d" % (n, len(texts), len(texts) - len(todo)))
    print("requests needed %d (one text per request)" % len(todo))
    print("model / task / dimensions: %s / %s / %d" % (a.model, a.task, a.dim))
    print("characters to send %d (longest text %d)" % (chars, max(len(t["_text"]) for t in texts)))
    for lang in LANGS:
        print("  %s: %d characters" % (lang, sum(len(t["_text"]) for t in todo if t["lang"] == lang)))
    lo, hi = chars / 4.0, chars / 1.5
    print("tokens, estimated %d to %d (characters / 4 to characters / 1.5; Thai text can take more tokens per character)" % (lo, hi))
    print("price used USD %.2f per 1M input tokens | cost, estimated USD %.4f to %.4f" % (a.price, lo * a.price / 1e6, hi * a.price / 1e6))
    print("pairs to score per language: %d" % (n * (n - 1) // 2))
    print("vector file about %.0f MB | free disk %.1f GB" % (len(texts) * a.dim * 11 / 1e6, shutil.disk_usage(ep.ROOT).free / 1e9))
    print("api key available: %s" % ("yes" if ep.find_key(a) else "no"))


def cmd_embed(a):
    if not a.order:
        sys.exit("refused: this makes metered API calls. Pass --order with the owner's order, after a dry-run.")
    key = ep.find_key(a)
    if not key:
        sys.exit("no API key found")
    if shutil.disk_usage(ep.ROOT).free < 300e6:
        sys.exit("less than 300 MB free disk: stopped before any call")
    rows, texts = load(a)
    path = cache_path(a)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    cache = ep.load_cache(path)
    todo = [t for t in texts if cache.get(t["item_id"], {}).get("text_sha256") != t["_sha"]]
    if a.limit:
        todo = todo[:a.limit]
    print("order: %s" % a.order)
    print("requests to make: %d" % len(todo))
    made = fail = 0
    with open(path, "a", encoding="utf-8") as f:
        for t in todo:
            vals = None
            for attempt in range(6):
                try:
                    made += 1
                    vals = ep.call(a.model, key, t["_text"], a.task, a.dim)["embedding"]["values"]
                    break
                except urllib.error.HTTPError as e:
                    if e.code in (429, 500, 503):
                        time.sleep(min(60, 2 ** attempt * 2))
                        continue
                    print("HTTP %d on %s: stopped" % (e.code, t["item_id"]))
                    print(e.read().decode("utf-8", "replace")[:400])
                    break
                except (urllib.error.URLError, TimeoutError):
                    time.sleep(min(60, 2 ** attempt * 2))
            if vals is None:
                fail += 1
                print("failed: %s (stopping; rerun to resume)" % t["item_id"])
                break
            if len(vals) != a.dim:
                sys.exit("unexpected dimensions %d on %s" % (len(vals), t["item_id"]))
            f.write(json.dumps({"item_id": t["item_id"], "text_sha256": t["_sha"], "model": a.model, "task": a.task,
                                "dim": a.dim, "values": [round(v, 8) for v in vals]}) + "\n")
            f.flush()
            time.sleep(a.sleep)
    cache = ep.load_cache(path)
    done = sum(1 for t in texts if cache.get(t["item_id"], {}).get("text_sha256") == t["_sha"])
    print("requests made (including retries): %d | failed texts: %d | stored: %d of %d" % (made, fail, done, len(texts)))


def cmd_pairs(a):
    rows, texts = load(a)
    cache = ep.load_cache(cache_path(a))
    miss = [t["item_id"] for t in texts if cache.get(t["item_id"], {}).get("text_sha256") != t["_sha"]]
    if miss:
        sys.exit("vectors missing or stale for %d texts, e.g. %s" % (len(miss), miss[:3]))
    info = {r["ksa_id"]: r for r in rows}
    score = {}
    for lang in LANGS:
        sel = [t for t in texts if t["lang"] == lang]
        vec = {}
        for t in sel:
            v = cache[t["item_id"]]["values"]
            n = math.sqrt(sum(x * x for x in v))
            vec[t["ksa_id"]] = [x / n for x in v]
        ids = [t["ksa_id"] for t in sel]
        for i in range(len(ids)):
            vi = vec[ids[i]]
            for j in range(i + 1, len(ids)):
                score.setdefault((ids[i], ids[j]), {})[lang] = sum(map(operator.mul, vi, vec[ids[j]]))
    allp = sorted(score.items(), key=lambda kv: -max(kv[1].values()))
    for lang in LANGS:
        sc = sorted(v[lang] for v in score.values())
        print("%s: pairs %d | score min %.4f median %.4f max %.4f | at or above 0.95: %d, 0.90: %d, 0.875: %d, 0.85: %d" % (
            lang, len(sc), sc[0], sc[len(sc) // 2], sc[-1], sum(1 for x in sc if x >= 0.95), sum(1 for x in sc if x >= 0.90),
            sum(1 for x in sc if x >= 0.875), sum(1 for x in sc if x >= 0.85)))
    keep = [(k, v) for k, v in allp if max(v.values()) >= a.list_from][:a.top] or allp[:a.top]
    dest = os.path.join(OUT, "ksa-pairs.csv")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["a", "b", "score_en", "score_th", "same_skill", "same_kind", "kind_a", "kind_b",
                    "text_th_a", "text_th_b", "text_en_a", "text_en_b"])
        for (x, y), v in keep:
            w.writerow([x, y, "%.4f" % v["en"], "%.4f" % v["th"], "yes" if info[x]["unit"] == info[y]["unit"] else "no",
                        "yes" if info[x]["kind"] == info[y]["kind"] else "no", info[x]["kind"], info[y]["kind"],
                        info[x]["text_th"], info[y]["text_th"], info[x]["text_en"], info[y]["text_en"]])
    c = collections.Counter(("same skill" if info[x]["unit"] == info[y]["unit"] else "other skill",
                             "same kind" if info[x]["kind"] == info[y]["kind"] else "other kind") for (x, y), v in keep)
    print("pairs listed for reading (highest of the two scores at or above %.3f, at most %d): %d | %s" % (
        a.list_from, a.top, len(keep), dict(c)))
    print("wrote out/ksa-pairs.csv | sha256", hashlib.sha256(open(dest, "rb").read()).hexdigest())


def main():
    p = argparse.ArgumentParser()
    p.add_argument("cmd", choices=["plan", "embed", "pairs"])
    p.add_argument("--model", default="gemini-embedding-2")
    p.add_argument("--task", default="SEMANTIC_SIMILARITY")
    p.add_argument("--dim", type=int, default=3072)
    p.add_argument("--price", type=float, default=None)
    p.add_argument("--env-file", default="")
    p.add_argument("--order", default="")
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--sleep", type=float, default=0.25)
    p.add_argument("--list-from", type=float, default=0.875)
    p.add_argument("--top", type=int, default=150)
    a = p.parse_args()
    if ep.uses_prefix(a.model) and a.task == "SEMANTIC_SIMILARITY":
        a.task = "sentence-similarity-prefix"
    if a.price is None:
        a.price = 0.20 if ep.uses_prefix(a.model) else 0.15
    {"plan": cmd_plan, "embed": cmd_embed, "pairs": cmd_pairs}[a.cmd](a)


if __name__ == "__main__":
    main()
