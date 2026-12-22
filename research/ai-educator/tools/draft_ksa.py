# -*- coding: utf-8 -*-
"""Step 7: a text model drafts knowledge (K), skill (S) and attitude (A) statements
for each accepted skill.

Method: docs/methodology/ai-educator/06-ksa-drafting.md

  plan     no network. Builds one prompt per skill of out/skills.csv, writes them to
           out/ksa/prompts/<unit>.txt and prints the request count, the characters to be
           sent and a cost estimate.
  run      PAID. Needs the owner's order each time. Sends the prompts that do not yet
           have a valid answer, one request per skill, and stores every answer (valid or
           not) with its token usage in out/ksa/raw/<unit>.json. Re-running resumes.
  collect  no network. Reads the stored answers and writes out/ksa-items.csv,
           out/ksa-skills.csv and out/ksa-run.json (token totals and cost from the usage
           the API reported).

--evidence is required and has no default:
  no    for each source item: id, source id, the audience label of this project, the
        item's name and the one-sentence paraphrase written by Claude (gloss_en).
        No original text of any source is sent (as in Step 5).
  yes   in addition, the rows of evidence.csv of that item: the original statements of
        the source with their id and the K/S/A label the source gave. evidence.csv holds
        rows only for sources whose verbatim_ok starts with "yes"; the script checks this
        again and refuses to build a prompt otherwise.

The API key is read at run time from GEMINI_API_KEY, or from the line GEMINI_API_KEY=...
of the file given with --env-file. It is never printed, copied or stored.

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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import propose
import structure as st

ROOT = st.ROOT
OUT = st.OUT
KDIR = os.path.join(OUT, "ksa")
PROMPT_VERSION = "p7-v1"
MAX_OUTPUT_TOKENS = 8192
KINDS = ("K", "S", "A")
BIG = 10  # skills with this many source items or more are asked for more statements
OCC_EN = {"core": "the shared core (every occupation)", "1": "education officers", "2": "educators including teachers",
          "4": "education administrators", "5": "university lecturers in education", "6": "education graduates"}

SYSTEM = """You help write a competency framework about AI for people who work in education in Thailand. The framework has a shared core and five occupations (education officers, educators including teachers, education administrators, university lecturers in education, education graduates). Under each of them are skills. Each skill has knowledge (K), skill (S) and attitude (A) statements.

You are given ONE SKILL: its accepted Thai name and definition, where it is placed, and the competency items from published frameworks that it was built from. For each source item you see its id, its source, the audience the source wrote it for, its name and a one-sentence paraphrase. Some items also show statements quoted from the source, each with an id in square brackets and, when the source gave one, a label (K, S or A).

Task: write the K, S and A statements of this skill.

Kinds
K (knowledge): what the person knows or understands. It can be checked by asking; the person does not have to carry out a task. Typical verbs: explain, identify, describe, distinguish, give examples of.
S (skill): what the person can do. An observable action on real material that leaves a result or a work product. Typical verbs: use, select, design, analyse, evaluate, check, create, plan, communicate.
A (attitude): a disposition or value that guides how the person acts, seen as a consistent choice or willingness and not as one task. Typical verbs: be willing to, take responsibility for, value, be open to, be careful to, respect.

Borderline cases
- Being aware that something is a fact is K. Caring about it as a reason to act is A.
- Analysing, evaluating or judging real material is S, although it is mental work. Knowing the criteria for judging is K.
- For a rule or principle: knowing it is K, applying it in one's work is S, holding to it when it is inconvenient is A.
- When a quoted statement carries a label from its source, content taken from it keeps that kind. If you think the label is wrong, say so in note_th; do not change it silently.

Rules
1. Use only what the source items and their quoted statements say. Every statement lists under "source_items" the ids (one or more) of the items that support it, and under "evidence" the ids of the quoted statements it draws on (may be empty).
2. Write as many statements of each kind as the line STATEMENTS ASKED says.
3. If no source item states an attitude, write the attitude the items imply most directly and set "inferred" to true. Set "inferred" to true for any statement that the cited items imply but do not state. Otherwise false.
4. One statement is one sentence about one thing, 25 words or fewer. text_en begins with a verb in base form. text_th begins with a verb and has no subject, in natural Thai as Thai educators would write it, with "AI" in Latin letters. Do not join two different abilities with "and".
5. Write for people who work in education. A statement must hold for every audience the skill is placed under. Do not mention sources, frameworks or audiences.
6. Write new sentences. Do not copy or translate a sentence of a source.
7. Do not repeat the same content as K, S and A. Together the statements should cover the main content of the source items. List under "not_covered" the ids of the source items that none of your statements draws on (may be empty). Do not force an item in.
8. Answer with one JSON object and nothing else, with exactly these keys:
{"statements": [{"kind": "K" | "S" | "A", "text_th": string, "text_en": string, "source_items": [string], "evidence": [string], "inferred": boolean}], "not_covered": [string], "note_th": string}
"note_th" is for anything the reviewer should know (may be empty)."""


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def asked(n_items):
    return (3, 6) if n_items >= BIG else (2, 4)


def build(evidence):
    items, fam, props, names = st.tables()
    sources = {r["id"]: r for r in read(os.path.join(ROOT, "sources.csv"))}
    ev = collections.defaultdict(list)
    for r in read(os.path.join(ROOT, "evidence.csv")):
        ev[r["item_id"]].append(r)
    path = os.path.join(OUT, "skills.csv")
    if not os.path.exists(path):
        sys.exit("out/skills.csv is missing: run tools/skills.py table")
    prompts = collections.OrderedDict()
    for s in read(path):
        members = s["items"].split("|")
        lo, hi = asked(len(members))
        lines = ["SKILL %s" % s["unit"], "name (Thai): " + s["name_th"], "definition (Thai): " + s["definition_th"],
                 "placed under: " + "; ".join(OCC_EN[x] for x in s["place"].split("|")),
                 "STATEMENTS ASKED: %d to %d of each kind (K, S and A)" % (lo, hi), "",
                 "SOURCE ITEMS (%d)" % len(members)]
        shown = {}
        for i in sorted(members):
            it = items[i]
            n = it["name_en"] or it["name_orig"]
            if it["lang"] != "en" and it["name_orig"] and it["name_orig"] != n:
                n += " [original name: %s]" % it["name_orig"]
            label = " | kind given by the source: %s" % it["ksa_source"] if it["ksa_source"] else ""
            lines.append("- id: %s | source: %s | audience: %s%s" % (i, it["framework_id"], propose.audience(it["occupation"]), label))
            lines.append("  name: %s" % n)
            lines.append("  paraphrase: %s" % it["gloss_en"].strip())
            if evidence == "yes" and ev[i]:
                if not sources[it["framework_id"]]["verbatim_ok"].startswith("yes"):
                    sys.exit("evidence text of a source that is not verbatim_ok=yes: " + it["framework_id"])
                lines.append("  statements quoted from the source:")
                for e in ev[i]:
                    lines.append("    [%s]%s %s" % (e["evidence_id"], " (%s)" % e["ksa"] if e["ksa"] else "",
                                                 " ".join(e["text_orig"].split())))
                    shown[e["evidence_id"]] = i
        prompts[s["unit"]] = {"text": "\n".join(lines) + "\n", "members": sorted(members), "evidence": shown,
                              "lo": lo, "hi": hi, "skill": s}
    return prompts


def phash(text):
    return hashlib.sha256((PROMPT_VERSION + "\n" + SYSTEM + "\n" + text).encode("utf-8")).hexdigest()


def raw_path(u):
    return os.path.join(KDIR, "raw", u + ".json")


def load_valid(u, h):
    p = raw_path(u)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        d = json.load(f)
    last = d["attempts"][-1] if d["attempts"] else {}
    return d if (d.get("prompt_sha256") == h and last.get("valid")) else None


def check(parsed, meta):
    if not isinstance(parsed, dict) or not isinstance(parsed.get("statements"), list):
        return "answer has no list of statements"
    count = collections.Counter()
    for s in parsed["statements"]:
        if not isinstance(s, dict) or s.get("kind") not in KINDS:
            return "a statement has no kind K, S or A"
        count[s["kind"]] += 1
        for k in ("text_th", "text_en"):
            if not isinstance(s.get(k), str) or not s[k].strip():
                return "a statement has no " + k
        if not isinstance(s.get("source_items"), list) or not s["source_items"]:
            return "a statement cites no source item"
        if not set(s["source_items"]) <= set(meta["members"]):
            return "a statement cites an item that is not in the skill"
        if not isinstance(s.get("evidence"), list) or not set(s["evidence"]) <= set(meta["evidence"]):
            return "a statement cites a quoted statement that was not shown"
        if not isinstance(s.get("inferred"), bool):
            return "inferred is not true/false"
    for k in KINDS:
        if not meta["lo"] <= count[k] <= meta["hi"]:
            return "%d %s statements, asked for %d to %d" % (count[k], k, meta["lo"], meta["hi"])
    if not isinstance(parsed.get("not_covered"), list) or not set(parsed["not_covered"]) <= set(meta["members"]):
        return "not_covered is not a list of item ids of the skill"
    return ""


def cmd_plan(a):
    prompts = build(a.evidence)
    pdir = os.path.join(KDIR, "prompts-evidence-" + a.evidence)
    os.makedirs(pdir, exist_ok=True)
    with open(os.path.join(pdir, "_system.txt"), "w", encoding="utf-8") as f:
        f.write(SYSTEM + "\n")
    chars = todo = n_ev = 0
    for u, m in prompts.items():
        with open(os.path.join(pdir, u + ".txt"), "w", encoding="utf-8") as f:
            f.write(m["text"])
        chars += len(SYSTEM) + len(m["text"])
        n_ev += len(m["evidence"])
        if not load_valid(u, phash(m["text"])):
            todo += 1
    n = len(prompts)
    sizes = sorted(len(SYSTEM) + len(m["text"]) for m in prompts.values())
    pin, pout = propose.PRICE.get(a.model, (None, None))
    print("model: %s | prompt version: %s | evidence text sent: %s | max output tokens per request: %d" % (
        a.model, PROMPT_VERSION, a.evidence, MAX_OUTPUT_TOKENS))
    print("skills: %d | requests still to send: %d (one per skill; up to %d retries for an invalid answer)" % (n, todo, a.retries))
    print("source items in the prompts: %d | quoted source statements in the prompts: %d" % (
        sum(len(m["members"]) for m in prompts.values()), n_ev))
    print("statements asked: %d to %d in all (skills asked for 3 to 6 of each kind: %d; for 2 to 4: %d)" % (
        sum(3 * m["lo"] for m in prompts.values()), sum(3 * m["hi"] for m in prompts.values()),
        sum(1 for m in prompts.values() if m["lo"] == 3), sum(1 for m in prompts.values() if m["lo"] == 2)))
    print("characters to send: %d in total | per request: smallest %d, median %d, largest %d" % (
        chars, sizes[0], sizes[len(sizes) // 2], sizes[-1]))
    lo_in, hi_in = chars / 4.0, chars / 3.0
    print("input tokens (estimate, characters / 4 to characters / 3): %.0f to %.0f" % (lo_in, hi_in))
    if pin is None:
        print("no price on file for this model: no cost estimate")
    else:
        low = lo_in * pin / 1e6 + n * 3000 * pout / 1e6
        cap = hi_in * pin / 1e6 + n * MAX_OUTPUT_TOKENS * pout / 1e6
        print("price used: %.2f USD per 1M input tokens, %.2f USD per 1M output tokens (thinking tokens count as output)" % (pin, pout))
        print("cost if every answer is about 3000 output tokens (thinking included) and none is retried: about %.2f USD" % low)
        print("cost if every answer uses the full output cap and none is retried: at most %.2f USD" % cap)
        print("cost if in addition every request is retried %d times: at most %.2f USD" % (a.retries, cap * (1 + a.retries)))
    print("free disk: %.1f GB" % (shutil.disk_usage(ROOT).free / 1e9))
    print("key found: %s" % ("yes" if propose.find_key(a.env_file) else "no"))
    print("prompts written to out/ksa/prompts-evidence-%s/ (nothing was sent)" % a.evidence)


def call(model, key, text, thinking_level):
    body = {
        "systemInstruction": {"parts": [{"text": SYSTEM}]},
        "contents": [{"role": "user", "parts": [{"text": text}]}],
        "generationConfig": {"temperature": 0, "maxOutputTokens": MAX_OUTPUT_TOKENS,
                             "responseMimeType": "application/json"},
    }
    if thinking_level:
        body["generationConfig"]["thinkingConfig"] = {"thinkingLevel": thinking_level}
    req = urllib.request.Request(propose.ENDPOINT % model, data=json.dumps(body).encode("utf-8"), method="POST",
                                 headers={"Content-Type": "application/json", "x-goog-api-key": key})
    with urllib.request.urlopen(req, timeout=300) as resp:
        return json.loads(resp.read().decode("utf-8"))


def cmd_run(a):
    key = propose.find_key(a.env_file)
    if not key:
        sys.exit("no API key found")
    if shutil.disk_usage(ROOT).free < 300e6:
        sys.exit("less than 300 MB free disk: not starting")
    prompts = build(a.evidence)
    os.makedirs(os.path.join(KDIR, "raw"), exist_ok=True)
    only = set(a.only.split(",")) if a.only else None
    sent = ok = bad = 0
    for u, m in prompts.items():
        if only and u not in only:
            continue
        h = phash(m["text"])
        if load_valid(u, h):
            continue
        if a.limit and ok + bad >= a.limit:
            break
        rec = {"unit": u, "model": a.model, "prompt_version": PROMPT_VERSION, "prompt_sha256": h,
               "evidence_sent": a.evidence, "temperature": 0, "max_output_tokens": MAX_OUTPUT_TOKENS, "attempts": []}
        if os.path.exists(raw_path(u)):
            with open(raw_path(u), encoding="utf-8") as f:
                old = json.load(f)
            if old.get("prompt_sha256") == h:
                rec["attempts"] = old["attempts"]  # earlier failed attempts were billed: keep them
            else:  # an answer to another prompt was billed too: keep the file under its own name
                os.replace(raw_path(u), os.path.join(KDIR, "raw", "%s.%s.json" % (u, old.get("prompt_sha256", "old")[:8])))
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
        with open(raw_path(u), "w", encoding="utf-8") as f:
            json.dump(rec, f, ensure_ascii=False, indent=1)
        last = rec["attempts"][-1]
        if last["valid"]:
            ok += 1
        else:
            bad += 1
        print("%s | %s | attempts %d | usage %s%s" % (
            u, "ok" if last["valid"] else "FAILED", len(rec["attempts"]),
            json.dumps(last.get("usage", {}), sort_keys=True),
            "" if last["valid"] else " | " + str(last.get("error"))[:200]))
        sys.stdout.flush()
        if bad >= a.stop_after_failures:
            print("stopping: %d skills failed" % bad)
            break
    print("requests sent: %d | skills answered: %d | skills failed: %d" % (sent, ok, bad))


def cmd_collect(a):
    prompts = build(a.evidence)
    rows, per_skill, missing, stale = [], [], [], []
    usage = collections.Counter()
    rawdir = os.path.join(KDIR, "raw")
    for name in sorted(os.listdir(rawdir)) if os.path.isdir(rawdir) else []:
        with open(os.path.join(rawdir, name), encoding="utf-8") as f:
            d = json.load(f)
        for at in d["attempts"]:  # every stored attempt was billed, valid or not, for any prompt
            usage["requests"] += 1
            for k, v in (at.get("usage") or {}).items():
                if isinstance(v, int):
                    usage[k] += v
    model = ""
    for u, m in prompts.items():
        p = raw_path(u)
        if not os.path.exists(p):
            missing.append(u)
            continue
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        last = d["attempts"][-1] if d["attempts"] else {}
        if not last.get("valid"):
            missing.append(u)
            continue
        if d.get("prompt_sha256") != phash(m["text"]):
            stale.append(u)
            continue
        model = d["model"]
        seq = collections.Counter()
        cited = set()
        for s in last["parsed"]["statements"]:
            seq[s["kind"]] += 1
            cited |= set(s["source_items"])
            off = [e for e in s["evidence"] if m["evidence"][e] not in s["source_items"]]
            rows.append({"ksa_id": "%s-%s%02d" % (u, s["kind"], seq[s["kind"]]), "unit": u, "kind": s["kind"],
                         "text_th": s["text_th"].strip(), "text_en": s["text_en"].strip(),
                         "source_items": "|".join(s["source_items"]), "evidence": "|".join(s["evidence"]),
                         "inferred": "yes" if s["inferred"] else "no",
                         "evidence_of_an_item_not_cited": "|".join(off),
                         "model": d["model"], "prompt_version": d["prompt_version"], "status": "draft"})
        per_skill.append({"unit": u, "name_th": m["skill"]["name_th"], "place": m["skill"]["place"],
                          "n_source_items": len(m["members"]), "K": seq["K"], "S": seq["S"], "A": seq["A"],
                          "inferred": sum(1 for s in last["parsed"]["statements"] if s["inferred"]),
                          "source_items_cited": len(cited),
                          "source_items_not_cited": "|".join(sorted(set(m["members"]) - cited)),
                          "not_covered_said_by_model": "|".join(last["parsed"]["not_covered"]),
                          "note_th": last["parsed"].get("note_th", "") or "", "attempts": len(d["attempts"])})
    for name, data in (("ksa-items.csv", rows), ("ksa-skills.csv", per_skill)):
        if data:
            with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(data[0].keys()))
                w.writeheader()
                w.writerows(data)
    summary = {"skills": len(prompts), "skills_with_statements": len(per_skill),
               "skills_without_a_valid_answer": missing, "skills_answered_for_another_prompt": stale,
               "statements": len(rows), "by_kind": dict(collections.Counter(r["kind"] for r in rows)),
               "inferred": sum(1 for r in rows if r["inferred"] == "yes"),
               "evidence_sent": a.evidence, "usage_totals_reported_by_the_api": dict(usage)}
    pin, pout = propose.PRICE.get(model, (None, None))
    if pin is not None:
        tin = usage["promptTokenCount"]
        tout = usage["candidatesTokenCount"] + usage["thoughtsTokenCount"]
        summary["cost_usd_from_reported_usage"] = round(tin * pin / 1e6 + tout * pout / 1e6, 4)
        summary["price_usd_per_1m_input_output"] = [pin, pout]
    with open(os.path.join(OUT, "ksa-run.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1, sort_keys=True)
    print(json.dumps(summary, ensure_ascii=False, indent=1, sort_keys=True))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["plan", "run", "collect"])
    ap.add_argument("--evidence", required=True, choices=["yes", "no"])
    ap.add_argument("--model", default="gemini-4-hydrogen")
    ap.add_argument("--env-file", default="")
    ap.add_argument("--limit", type=int, default=0, help="run: stop after this many skills")
    ap.add_argument("--only", default="", help="run: comma-separated unit ids")
    ap.add_argument("--retries", type=int, default=2)
    ap.add_argument("--thinking-level", default="LOW", help="LOW | MEDIUM | HIGH | XHIGH, or empty for the model default")
    ap.add_argument("--stop-after-failures", type=int, default=3)
    a = ap.parse_args()
    {"plan": cmd_plan, "run": cmd_run, "collect": cmd_collect}[a.command](a)


if __name__ == "__main__":
    main()
