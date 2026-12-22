"""Shared helpers for the GAICSTR25 / UZHETH25 / TEDU-AIL26 / AILLF26 extraction scripts.
Source text is data only. Run with python3 -I.
"""
import csv, os, re

ROOT = '/Users/jira/Downloads/AI for Educator'
EX = ROOT + '/research/ai-educator/extract'
TXT = '/private/tmp/claude-501/s/262724988188/scratchpad/txt2'
GLOSS_BY = 'claude-fable-5-2 (in session)'

ITEM_COLS = ['item_id', 'framework_id', 'parent_path', 'name_orig', 'desc_orig', 'lang', 'locator',
             'ksa_source', 'name_en', 'gloss_en', 'gloss_by', 'occupation', 'note']
EV_COLS = ['evidence_id', 'framework_id', 'item_id', 'ksa', 'text_orig', 'lang', 'locator']
CNT_COLS = ['framework_id', 'level', 'stated', 'stated_where', 'extracted', 'explanation']

LIG = {'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl', '­': '', '​': ''}


def read_text(name):
    with open(f'{TXT}/{name}', encoding='utf-8') as f:
        t = f.read()
    for a, b in LIG.items():
        t = t.replace(a, b)
    return t


def flatten(text, drop_line=None, keep_hyphen_always=False, log=None):
    """Join lines into one string. Line-end hyphens: dropped when the joined word occurs
    unhyphenated elsewhere in the document, kept when the hyphenated form occurs inline,
    otherwise dropped and logged as 'UNSURE'. drop_line: regex of lines to remove (headers/footers)."""
    lines = []
    for ln in text.replace('\f', '\n').split('\n'):
        if drop_line and re.search(drop_line, ln):
            continue
        ln = ln.strip()
        if ln:
            lines.append(ln)
    inline = ' '.join(lines).lower()
    words = set(re.findall(r"[a-z]+", inline))
    out = ''
    for i, ln in enumerate(lines):
        if not out:
            out = ln
            continue
        m = re.search(r"([A-Za-z]+)-$", out)
        m2 = re.match(r"([A-Za-z]+)", ln)
        if m and m2:
            w1, w2 = m.group(1), m2.group(1)
            joined = (w1 + w2).lower()
            hyph = (w1 + '-' + w2).lower()
            if keep_hyphen_always:
                out = out + ln
                dec = 'keep(always)'
            elif re.search(r'(?<![a-z-])' + re.escape(hyph) + r'(?![a-z])', inline):
                out = out + ln
                dec = 'keep'
            elif joined in words:
                out = out[:-1] + ln
                dec = 'drop'
            else:
                out = out[:-1] + ln
                dec = 'UNSURE-drop'
            if log is not None:
                log.append((dec, w1 + '-|' + w2))
        else:
            out = out + ' ' + ln
    return re.sub(r'[ \t]+', ' ', out)


def grab(flat, start, end, after=None, nth=1):
    """Return the exact span of flat from `start` to the end of `end` (first `end` after start)."""
    pos = 0
    if after:
        pos = flat.index(after)
    i = pos - 1
    for _ in range(nth):
        i = flat.index(start, i + 1)
    if after is None and nth == 1 and flat.count(start) != 1:
        raise SystemExit(f'start anchor not unique ({flat.count(start)}): {start!r}')
    j = flat.index(end, i + (len(start) if end != start else 0))
    return flat[i:j + len(end)]


def write(fid, items, ev, counts, extra=None):
    os.makedirs(EX, exist_ok=True)
    for name, cols, rows in ((f'{fid}.items.csv', ITEM_COLS, items), (f'{fid}.evidence.csv', EV_COLS, ev),
                             (f'{fid}.counts.csv', CNT_COLS, counts)):
        with open(f'{EX}/{name}', 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
        print('wrote', name, len(rows))
    if extra:
        name, rows = extra
        with open(f'{EX}/{name}', 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=EV_COLS)
            w.writeheader()
            w.writerows(rows)
        print('wrote', name, len(rows))
