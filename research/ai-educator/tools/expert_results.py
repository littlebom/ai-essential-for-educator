#!/usr/bin/env python3
"""Step 9: read the rating forms the experts sent back and compute the index per row.

    python3 -I tools/expert_results.py RETURNED_DIR OUT_DIR

RETURNED_DIR holds the returned .docx files and nothing else; they are outside files,
so this script uses the standard library only (a .docx is a zip of XML) and never runs
anything from that directory. OUT_DIR receives:

    expert-ratings.csv       one row per expert per rated row (rating, comment, problem)
    expert-ioc.csv           one row per group per rated row: n, counts, index, pass
    expert-open-answers.csv  text the expert typed outside the rating tables
    expert-files.csv         each file: group found, rows read, rows with a problem

Rules fixed by the owner on 2026-12-16, before any form was sent:
    rating  +1 / 0 / -1, exactly one mark per row
    index   sum of ratings / number of experts who rated the row
    pass    index >= 0.50
A row with no mark or more than one mark is not counted and is listed as a problem;
nothing is guessed. The expert is identified by the file name only.
"""
import csv
import hashlib
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "out")
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
RATED = ("statement", "skill_name_definition", "skill_placement")
SCORE = {"+1": 1, "0": 0, "-1": -1}
PASS_NUM, PASS_DEN = 1, 2          # index >= 0.50
MAX_XML = 30 * 1024 * 1024


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def text(el):
    return "".join(t.text or "" for t in el.iter(W + "t")).strip()


def blocks(path):
    """the body of a .docx as ('p', text) and ('tbl', rows of cell texts), in order"""
    with zipfile.ZipFile(path) as z:
        info = z.getinfo("word/document.xml")
        if info.file_size > MAX_XML:
            raise ValueError("document.xml is larger than expected")
        root = ET.fromstring(z.read(info))
    body = root.find(W + "body")
    for el in body:
        if el.tag == W + "p":
            yield "p", text(el)
        elif el.tag == W + "tbl":
            yield "tbl", [[text(c) for c in r.findall(W + "tc")] for r in el.findall(W + "tr")]


def strip_dots(s):
    return re.sub(r"[.…]{3,}", " ", s).strip()


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    manifest = read(os.path.join(OUT, "expert-form-items.csv"))
    want, kind, template = {}, {}, set()
    for m in manifest:
        if m["row_type"] in RATED:
            want.setdefault(m["group"], []).append(m["code"])
            kind[(m["group"], m["code"])] = m
    blank_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), "docs", "methodology", "ai-educator", "expert-forms")
    for g in want:
        for k, b in blocks(os.path.join(blank_dir, "expert-form-%s-draft.docx" % g)):
            if k == "p" and b:
                template.add(strip_dots(b))
    ratings, answers, files = [], [], []
    for name in sorted(os.listdir(src)):
        if not name.lower().endswith(".docx") or name.startswith("~$"):
            continue
        expert = os.path.splitext(name)[0]
        path = os.path.join(src, name)
        try:
            body = list(blocks(path))
        except Exception as e:  # a file that cannot be read is reported, not skipped silently
            files.append({"file": name, "group": "", "rows_read": 0, "rows_with_problem": 0, "problem": "cannot read: %s" % e, "sha256": ""})
            continue
        rows, last, typed = [], "", []
        for k, b in body:
            if k == "p":
                s = strip_dots(b)
                if not s:
                    continue
                if s in template:
                    last = s
                else:
                    typed.append((last, s))
                continue
            if not b or not b[0] or b[0][0] != "รหัส":
                continue
            head = b[0]
            cols = {h: i for i, h in enumerate(head) if h in SCORE}
            if len(cols) != 3:
                rows.append({"code": "?", "rating": "", "comment": "", "problem": "rating columns changed"})
                continue
            for r in b[1:]:
                marks = [h for h, i in cols.items() if i < len(r) and r[i]]
                prob = "" if len(marks) == 1 else ("no mark" if not marks else "more than one mark")
                rows.append({"code": r[0], "rating": SCORE[marks[0]] if len(marks) == 1 else "", "comment": r[-1] if len(r) > max(cols.values()) + 1 else "", "problem": prob})
        codes = [r["code"] for r in rows]
        group = next((g for g, c in want.items() if c == codes), "")
        prob = "" if group else "rows do not match any form (rows deleted, added or reordered)"
        for r in rows:
            ratings.append({"group": group, "expert": expert, "code": r["code"], "rating": r["rating"], "comment": r["comment"], "problem": r["problem"]})
        for q, a in typed:
            answers.append({"group": group, "expert": expert, "after_text": q[:80], "answer": a})
        files.append({"file": name, "group": group, "rows_read": len(rows), "rows_with_problem": sum(1 for r in rows if r["problem"]),
                      "problem": prob, "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest()})
    ioc = []
    for g, codes in want.items():
        n_files = sum(1 for f in files if f["group"] == g)
        for c in codes:
            got = [r["rating"] for r in ratings if r["group"] == g and r["code"] == c and r["rating"] != ""]
            n, s = len(got), sum(got)
            m = kind[(g, c)]
            ioc.append({"group": g, "code": c, "row_type": m["row_type"], "unit": m["unit"], "n_rated": n,
                        "plus1": got.count(1), "zero": got.count(0), "minus1": got.count(-1), "sum": s if n else "",
                        "index": "%.2f" % (s / n) if n else "", "passes": ("yes" if s * PASS_DEN >= n * PASS_NUM else "no") if n else "",
                        "n_not_counted": sum(1 for r in ratings if r["group"] == g and r["code"] == c and r["rating"] == ""),
                        "n_files": n_files, "all_experts_rated": "yes" if n and n == n_files else "no"})
    for fn, data in (("expert-ratings.csv", ratings), ("expert-ioc.csv", ioc), ("expert-open-answers.csv", answers), ("expert-files.csv", files)):
        p = os.path.join(out, fn)
        with open(p, "w", encoding="utf-8", newline="") as f:
            if data:
                w = csv.DictWriter(f, fieldnames=list(data[0].keys()))
                w.writeheader()
                w.writerows(data)
        print("wrote %s | rows %d | sha256 %s" % (fn, len(data), hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]))
    for f in files:
        print("file %s | group %s | rows read %d | rows with a problem %d | %s" % (f["file"], f["group"] or "?", f["rows_read"], f["rows_with_problem"], f["problem"] or "ok"))
    for g in want:
        r = [x for x in ioc if x["group"] == g and x["n_rated"]]
        if r:
            ns = sorted({x["n_rated"] for x in r})
            print("group %s | rows with ratings %d of %d | experts per row %s | pass %d | fail %d | rows not rated by every expert %d" % (
                g, len(r), len(want[g]), ns, sum(1 for x in r if x["passes"] == "yes"), sum(1 for x in r if x["passes"] == "no"),
                sum(1 for x in r if x["all_experts_rated"] == "no")))


if __name__ == "__main__":
    main()
