#!/usr/bin/env python3
"""Step 7 check: how close is the English text of each drafted statement to the wording
of the sources that the model was shown?

    python3 -I tools/ksa_overlap.py     -> out/ksa-overlap.csv

For each statement: the longest run of consecutive words (lower case, punctuation removed)
that its text_en shares with an English quoted statement (evidence.csv) or an item name of
the same skill. A long run means the statement follows a source sentence closely, against
rule 6 of the prompt ("write new sentences"). Thai text is not compared. No network.
"""
import collections
import csv
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import structure as st

FLAG = 8  # runs of this many words or more are listed for reading


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def toks(s):
    return re.findall(r"[a-z0-9']+", s.lower())


def longest(a, b):
    best = 0
    idx = collections.defaultdict(list)
    for j, x in enumerate(b):
        idx[x].append(j)
    prev = {}
    for x in a:
        cur = {}
        for j in idx.get(x, []):
            cur[j] = prev.get(j - 1, 0) + 1
            best = max(best, cur[j])
        prev = cur
    return best


def main():
    rows = read(os.path.join(st.OUT, "ksa-items.csv"))
    skills = {r["unit"]: r for r in read(os.path.join(st.OUT, "skills.csv"))}
    items = {r["item_id"]: r for r in read(os.path.join(st.ROOT, "items.csv"))}
    by_item = collections.defaultdict(list)
    for e in read(os.path.join(st.ROOT, "evidence.csv")):
        if e["lang"] == "en":
            by_item[e["item_id"]].append(e)
    out = []
    for r in rows:
        a = toks(r["text_en"])
        best, src = 0, ""
        for i in skills[r["unit"]]["items"].split("|"):
            for e in by_item[i]:
                n = longest(a, toks(e["text_orig"]))
                if n > best:
                    best, src = n, e["evidence_id"]
            n = longest(a, toks(items[i]["name_en"]))
            if n > best:
                best, src = n, i + " (item name)"
        out.append({"ksa_id": r["ksa_id"], "unit": r["unit"], "kind": r["kind"], "words_en": len(a),
                    "longest_shared_run": best, "closest_source_text": src,
                    "source": src.split(" ")[0].rsplit("-", 2 if "-e" in src else 1)[0] if src else "",
                    "text_en": r["text_en"]})
    dest = os.path.join(st.OUT, "ksa-overlap.csv")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(sorted(out, key=lambda r: (-r["longest_shared_run"], r["ksa_id"])))
    dist = collections.Counter(min(r["longest_shared_run"], 10) for r in out)
    flagged = [r for r in out if r["longest_shared_run"] >= FLAG]
    print("statements %d | longest shared run (10 = 10 or more): %s" % (len(out), sorted(dist.items())))
    print("runs of %d words or more: %d | by source: %s" % (
        FLAG, len(flagged), collections.Counter(r["source"] for r in flagged).most_common()))
    print("of these, share of the statement's own words: at least half in %d" % sum(
        1 for r in flagged if r["longest_shared_run"] * 2 >= r["words_en"]))
    print("wrote out/ksa-overlap.csv | sha256", hashlib.sha256(open(dest, "rb").read()).hexdigest())


if __name__ == "__main__":
    main()
