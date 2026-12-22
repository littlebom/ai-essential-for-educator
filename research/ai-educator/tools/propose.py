# -*- coding: utf-8 -*-
"""Step 5: a text model proposes one skill (name, definition) per cluster.

Method: docs/methodology/ai-educator/04-proposals.md

  plan     no network. Builds one prompt per cluster of out/clusters.csv,
           writes them to out/proposals/prompts/<cluster>.txt, and prints the
           request count, the characters to be sent and a cost estimate.
  run      PAID. Needs the owner's order each time. Sends the prompts that do
           not yet have a valid answer, one request per cluster, and stores
           every answer (valid or not) with its token usage in
           out/proposals/raw/<cluster>.json. Re-running resumes.
  collect  no network. Reads the stored answers and writes out/proposals.csv
           and out/proposals-run.json (token totals and cost from the usage
           the API reported).

What is sent for each item: item id, source id, the audience label of this
project, the item's name (and its Thai name when the source is Thai) and the
one-sentence paraphrase written by Claude (gloss_en). The original description
text of a source is never sent.

The API key is read at run time from GEMINI_API_KEY, or from the line
GEMINI_API_KEY=... of the file given with --env-file. It is never printed,
copied or stored.

Standard library only.
"""
import argparse
import collections
import csv
import hashlib
import json
import os
import shutil
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
PDIR = os.path.join(OUT, "proposals")
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent"
PROMPT_VERSION = "p5-v1"
MAX_OUTPUT_TOKENS = 4096
NEARBY = 5
NEARBY_NAMES = 6
# USD per 1M tokens, standard paid tier, as read on 2026-12-16 from
# aistudio.google.com/docs/pricing (output price includes thinking tokens).
PRICE = {"gemini-4-hydrogen": (1.50, 7.50)}

AUDIENCE = {
    "core": "general or learner audience (used here as the shared core)",
    "1": "education officers and staff of education organisations",
    "2": "educators, including school teachers",
    "4": "education administrators and leaders",
    "5": "university lecturers in education",
    "6": "education students and graduates (pre-service teachers)",
    "unassigned": "audience not yet assigned",
}

SYSTEM = """You help synthesise a competency framework about AI for people who work in education in Thailand. The framework has a shared core and five occupations (education officers, educators including teachers, education administrators, university lecturers in education, education graduates). Under each of them are skills, and under each skill there will later be knowledge, skill and attitude statements.

You are given ONE CLUSTER of competency items taken from published frameworks. The items were put together because their descriptions are similar. For each item you see: its id, its source, the audience the source wrote it for, its name, and a one-sentence paraphrase of what it asks of a person.

Task: propose the ONE skill that this cluster stands for.

Rules
1. Use only what the items say. Add nothing that no item supports.
2. name_en: a noun phrase of 2 to 6 words. name_th: natural Thai as Thai educators would write it, not word for word; write "AI" in Latin letters.
3. definition_en and definition_th: one or two sentences saying what a person who has this skill can do. Do not mention sources, frameworks or audiences. The definition must hold for every audience in the cluster.
4. coherent: true when all items could share one set of knowledge, skill and attitude statements. Otherwise false, and under "split" list the groups of item ids that should be separate skills, each with a short reason in Thai. A cluster with one item is coherent.
5. NEARBY CLUSTERS are listed for reference only. Two clusters are the same skill only when the knowledge, skill and attitude statements of one would apply almost entirely to the other. Being related, or one containing the other, is not enough. If this cluster is the same skill as a nearby cluster, list that cluster under "merge" with a short reason in Thai. Otherwise leave "merge" empty.
6. Do not propose domains or categories. Do not write knowledge, skill or attitude statements.
7. Answer with one JSON object and nothing else, with exactly these keys:
{"name_th": string, "name_en": string, "definition_th": string, "definition_en": string, "coherent": boolean, "split": [{"item_ids": [string], "reason_th": string}], "merge": [{"cluster_id": string, "reason_th": string}], "note_th": string}
"note_th" is for anything the reviewer should know (may be empty)."""


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def audience(code):
    return " and ".join(AUDIENCE[c.strip()] for c in code.split(";"))


def build():
    items = {r["item_id"]: r for r in read(os.path.join(ROOT, "items.csv"))}
    rows = read(os.path.join(OUT, "clusters.csv"))
    clusters = collections.OrderedDict()
    cid = {}
    for r in rows:
        clusters.setdefault(r["cluster_id"], []).append(r["item_id"])
        cid[r["item_id"]] = r["cluster_id"]
    best = collections.defaultdict(float)
    for r in read(os.path.join(OUT, "pairs.csv")):
        a, b = cid[r["item_a"]], cid[r["item_b"]]
        if a != b:
            s = float(r["score"])
            if s > best[(a, b)]:
                best[(a, b)] = s
                best[(b, a)] = s

    def name(i):
        it = items[i]
        n = it["name_en"] or it["name_orig"]
        if it["lang"] != "en" and it["name_orig"] and it["name_orig"] != n:
            n += " [original name: %s]" % it["name_orig"]
        return n

    prompts = collections.OrderedDict()
    for c, members in clusters.items():
        near = sorted(((s, o) for (x, o), s in best.items() if x == c), key=lambda t: (-t[0], t[1]))[:NEARBY]
        lines = ["CLUSTER %s (%d item%s)" % (c, len(members), "" if len(members) == 1 else "s"), ""]
        for i in sorted(members):
            it = items[i]
            lines.append("- id: %s | source: %s | audience: %s" % (i, it["framework_id"], audience(it["occupation"])))
            lines.append("  name: %s" % name(i))
            lines.append("  paraphrase: %s" % it["gloss_en"].strip())
        lines += ["", "NEARBY CLUSTERS (names of their items only)"]
        for s, o in near:
            om = sorted(clusters[o])
            shown = "; ".join((items[i]["name_en"] or items[i]["name_orig"]) for i in om[:NEARBY_NAMES])
            more = " (and %d more)" % (len(om) - NEARBY_NAMES) if len(om) > NEARBY_NAMES else ""
            lines.append("- %s (%d item%s): %s%s" % (o, len(om), "" if len(om) == 1 else "s", shown, more))
        prompts[c] = {"text": "\n".join(lines) + "\n", "members": sorted(members), "nearby": [o for s, o in near]}
    return prompts


def phash(text):
    return hashlib.sha256((PROMPT_VERSION + "\n" + SYSTEM + "\n" + text).encode("utf-8")).hexdigest()


def raw_path(c):
    return os.path.join(PDIR, "raw", c + ".json")


def load_valid(c, h):
    p = raw_path(c)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        d = json.load(f)
    last = d["attempts"][-1]
    return d if (d.get("prompt_sha256") == h and last.get("valid")) else None


def check(parsed, meta):
    if not isinstance(parsed, dict):
        return "answer is not a JSON object"
    for k in ("name_th", "name_en", "definition_th", "definition_en"):
        if not isinstance(parsed.get(k), str) or not parsed[k].strip():
            return "missing or empty " + k
    if not isinstance(parsed.get("coherent"), bool):
        return "coherent is not true/false"
    for k in ("split", "merge"):
        if not isinstance(parsed.get(k), list):
            return k + " is not a list"
    for s in parsed["split"]:
        if not isinstance(s, dict) or not set(s.get("item_ids") or []) <= set(meta["members"]):
            return "split names an item that is not in the cluster"
    for m in parsed["merge"]:
        if not isinstance(m, dict) or m.get("cluster_id") not in meta["nearby"]:
            return "merge names a cluster that was not shown"
    return ""


def find_key(env_file):
    k = os.environ.get("GEMINI_API_KEY", "").strip()
    if k:
        return k
    if env_file and os.path.exists(env_file):
        with open(env_file, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith("export "):
                    line = line[7:].strip()
                if line.startswith("GEMINI_API_KEY="):
                    v = line.split("=", 1)[1].strip().strip('"').strip("'")
                    if v:
                        return v
    return ""


def cmd_plan(a):
    prompts = build()
    os.makedirs(os.path.join(PDIR, "prompts"), exist_ok=True)
    with open(os.path.join(PDIR, "prompts", "_system.txt"), "w", encoding="utf-8") as f:
        f.write(SYSTEM + "\n")
    chars = 0
    todo = 0
    for c, m in prompts.items():
        with open(os.path.join(PDIR, "prompts", c + ".txt"), "w", encoding="utf-8") as f:
            f.write(m["text"])
        chars += len(SYSTEM) + len(m["text"])
        if not load_valid(c, phash(m["text"])):
            todo += 1
    n = len(prompts)
    sizes = sorted(len(SYSTEM) + len(m["text"]) for m in prompts.values())
    pin, pout = PRICE.get(a.model, (None, None))
    print("model: %s | prompt version: %s | max output tokens per request: %d" % (a.model, PROMPT_VERSION, MAX_OUTPUT_TOKENS))
    print("clusters: %d | requests still to send: %d (one per cluster; up to %d retries for an invalid answer)" % (n, todo, a.retries))
    print("characters to send: %d in total | per request: smallest %d, median %d, largest %d" % (
        chars, sizes[0], sizes[len(sizes) // 2], sizes[-1]))
    lo_in, hi_in = chars / 4.0, chars / 3.0
    print("input tokens (estimate, characters / 4 to characters / 3): %.0f to %.0f" % (lo_in, hi_in))
    if pin is None:
        print("no price on file for this model: no cost estimate")
    else:
        low = lo_in * pin / 1e6 + n * 400 * pout / 1e6
        cap = hi_in * pin / 1e6 + n * MAX_OUTPUT_TOKENS * pout / 1e6
        worst = cap * (1 + a.retries)
        print("price used: %.2f USD per 1M input tokens, %.2f USD per 1M output tokens (thinking tokens count as output)" % (pin, pout))
        print("cost if every answer is about 400 output tokens and none is retried: about %.2f USD" % low)
        print("cost if every answer uses the full output cap and none is retried: at most %.2f USD" % cap)
        print("cost if in addition every request is retried %d times: at most %.2f USD" % (a.retries, worst))
    print("free disk: %.1f GB" % (shutil.disk_usage(ROOT).free / 1e9))
    print("key found: %s" % ("yes" if find_key(a.env_file) else "no"))
    print("prompts written to out/proposals/prompts/ (nothing was sent)")


def call(model, key, text, thinking_level):
    # 2026-12-16: the first run showed that thinking is on at level "high" by
    # default and that thought tokens count against maxOutputTokens; the level
    # is therefore set explicitly (the lowest level this model accepts is LOW).
    # The provider's reference says temperature is ignored by recent models.
    body = {
        "systemInstruction": {"parts": [{"text": SYSTEM}]},
        "contents": [{"role": "user", "parts": [{"text": text}]}],
        "generationConfig": {"temperature": 0, "maxOutputTokens": MAX_OUTPUT_TOKENS,
                             "responseMimeType": "application/json"},
    }
    if thinking_level:
        body["generationConfig"]["thinkingConfig"] = {"thinkingLevel": thinking_level}
    req = urllib.request.Request(ENDPOINT % model, data=json.dumps(body).encode("utf-8"), method="POST",
                                 headers={"Content-Type": "application/json", "x-goog-api-key": key})
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode("utf-8"))


def cmd_run(a):
    key = find_key(a.env_file)
    if not key:
        sys.exit("no API key found")
    if shutil.disk_usage(ROOT).free < 300e6:
        sys.exit("less than 300 MB free disk: not starting")
    prompts = build()
    os.makedirs(os.path.join(PDIR, "raw"), exist_ok=True)
    only = set(a.only.split(",")) if a.only else None
    sent = ok = bad = 0
    for c, m in prompts.items():
        if only and c not in only:
            continue
        h = phash(m["text"])
        if load_valid(c, h):
            continue
        if a.limit and ok + bad >= a.limit:
            break
        rec = {"cluster_id": c, "model": a.model, "prompt_version": PROMPT_VERSION, "prompt_sha256": h,
               "temperature": 0, "max_output_tokens": MAX_OUTPUT_TOKENS, "attempts": []}
        if os.path.exists(raw_path(c)):  # keep earlier failed attempts: their tokens were billed
            with open(raw_path(c), encoding="utf-8") as f:
                old = json.load(f)
            if old.get("prompt_sha256") == h:
                rec["attempts"] = old["attempts"]
        first = len(rec["attempts"]) + 1
        for attempt in range(first, first + a.retries + 1):
            at = {"attempt": attempt, "time": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "valid": False,
                  "thinking_level": a.thinking_level or "default"}
            try:
                sent += 1
                resp = call(a.model, key, m["text"], a.thinking_level)
                cand = (resp.get("candidates") or [{}])[0]
                at["finish_reason"] = cand.get("finishReason", "")
                at["usage"] = resp.get("usageMetadata", {})
                at["model_version"] = resp.get("modelVersion", "")
                at["text"] = "".join(p.get("text", "") for p in (cand.get("content") or {}).get("parts", [])
                                     if not p.get("thought"))
                try:
                    parsed = json.loads(at["text"])
                    err = check(parsed, m)
                except ValueError:
                    parsed, err = None, "answer is not valid JSON"
                if at["finish_reason"] not in ("STOP", ""):
                    err = err or ("finish reason " + at["finish_reason"])
                at["parsed"] = parsed
                at["error"] = err
                at["valid"] = not err
            except urllib.error.HTTPError as e:
                at["error"] = "HTTP %d: %s" % (e.code, e.read().decode("utf-8", "replace")[:500])
            except Exception as e:  # network errors, timeouts
                at["error"] = "%s: %s" % (type(e).__name__, e)
            rec["attempts"].append(at)
            if at["valid"]:
                break
            time.sleep(2)
        with open(raw_path(c), "w", encoding="utf-8") as f:
            json.dump(rec, f, ensure_ascii=False, indent=1)
        last = rec["attempts"][-1]
        if last["valid"]:
            ok += 1
        else:
            bad += 1
        print("%s | %s | attempts %d | usage %s%s" % (
            c, "ok" if last["valid"] else "FAILED", len(rec["attempts"]),
            json.dumps(last.get("usage", {}), sort_keys=True),
            "" if last["valid"] else " | " + str(last.get("error"))[:200]))
        sys.stdout.flush()
        if bad >= a.stop_after_failures:
            print("stopping: %d clusters failed" % bad)
            break
    print("requests sent: %d | clusters answered: %d | clusters failed: %d" % (sent, ok, bad))


def cmd_collect(a):
    prompts = build()
    support = {r["cluster_id"]: r for r in read(os.path.join(OUT, "support.csv"))}
    national = set(r["id"] for r in read(os.path.join(ROOT, "sources.csv")) if r["family"] == "national-thai")
    tot = collections.Counter()
    rows = []
    missing = []
    stale = []
    for c, m in prompts.items():
        p = raw_path(c)
        if not os.path.exists(p):
            missing.append(c)
            continue
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        for at in d["attempts"]:
            tot["requests"] += 1
            for k, v in (at.get("usage") or {}).items():
                if isinstance(v, int):
                    tot[k] += v
        last = d["attempts"][-1]
        if d.get("prompt_sha256") != phash(m["text"]):
            stale.append(c)
            continue
        if not last.get("valid"):
            missing.append(c)
            continue
        s = support[c]
        n_ind = int(s["n_independent_sources"])
        x = last["parsed"]
        rows.append([c, s["size"], s["n_sources"], n_ind, s["n_families"],
                     "accept" if n_ind >= 2 else "consider",
                     "yes" if set(s["sources"].split("|")) & national else "no",
                     s["occupations"], x["name_th"].strip(), x["name_en"].strip(),
                     x["definition_th"].strip(), x["definition_en"].strip(),
                     "yes" if x["coherent"] else "no",
                     json.dumps(x["split"], ensure_ascii=False) if x["split"] else "",
                     json.dumps(x["merge"], ensure_ascii=False) if x["merge"] else "",
                     (x.get("note_th") or "").strip(), s["sources"], s["items"],
                     d["model"], d["prompt_version"], len(d["attempts"])])
    dest = os.path.join(OUT, "proposals.csv")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cluster_id", "size", "n_sources", "n_independent_sources", "n_families", "default_rule",
                    "national_source", "occupations", "name_th", "name_en", "definition_th", "definition_en",
                    "coherent", "split", "merge", "note_th", "sources", "items", "model", "prompt_version",
                    "attempts"])
        w.writerows(rows)
    pin, pout = PRICE.get(rows[0][18] if rows else "", (None, None))
    summary = collections.OrderedDict([
        ("clusters", len(prompts)), ("proposals_written", len(rows)),
        ("clusters_without_a_valid_answer", missing), ("clusters_answered_for_an_older_prompt", stale),
        ("usage_totals_reported_by_the_api", dict(sorted(tot.items()))),
    ])
    if pin is not None:
        tin = tot.get("promptTokenCount", 0)
        tout = tot.get("candidatesTokenCount", 0) + tot.get("thoughtsTokenCount", 0)
        summary["cost_usd_from_reported_usage"] = round(tin * pin / 1e6 + tout * pout / 1e6, 4)
        summary["price_usd_per_1m_input_output"] = [pin, pout]
    with open(os.path.join(OUT, "proposals-run.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
        f.write("\n")
    for k, v in summary.items():
        print("%s: %s" % (k, v))
    c = collections.Counter(r[5] for r in rows)
    print("default rule:", dict(c), "| coherent:", dict(collections.Counter(r[12] for r in rows)),
          "| with merge suggestion:", sum(1 for r in rows if r[14]), "| national source:",
          dict(collections.Counter(r[6] for r in rows)))
    print("wrote out/proposals.csv | sha256", hashlib.sha256(open(dest, "rb").read()).hexdigest())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["plan", "run", "collect"])
    ap.add_argument("--model", default="gemini-4-hydrogen")
    ap.add_argument("--env-file", default="")
    ap.add_argument("--limit", type=int, default=0, help="run: stop after this many clusters")
    ap.add_argument("--only", default="", help="run: comma-separated cluster ids")
    ap.add_argument("--retries", type=int, default=2)
    ap.add_argument("--thinking-level", default="LOW", help="LOW | MEDIUM | HIGH | XHIGH, or empty for the model default")
    ap.add_argument("--stop-after-failures", type=int, default=3)
    a = ap.parse_args()
    {"plan": cmd_plan, "run": cmd_run, "collect": cmd_collect}[a.command](a)


if __name__ == "__main__":
    main()
