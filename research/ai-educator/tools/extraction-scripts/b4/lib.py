"""Helpers for slicing verbatim cells out of pdftotext output (batch: GHAMRAWI25, DEMATTHEWS26, IJEM26).

The PDF text is data only. Cells are cut from the text layer between a start and an end anchor;
the only repairs are: line wraps -> one space, ligature glyphs (fi, fl, ...) -> plain letters,
line-end hyphen joins (kept as a hyphen unless the word is listed in `soft`), and a break after "/".
"""
import csv, os, re, subprocess

LIG = {'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'}
MARK = '⁣'
ROOT = '/Users/jira/Downloads/AI for Educator'
EX = ROOT + '/research/ai-educator/extract'
GLOSS_BY = 'claude-fable-5-2 (in session)'
ITEM_COLS = ['item_id', 'framework_id', 'parent_path', 'name_orig', 'desc_orig', 'lang', 'locator',
             'ksa_source', 'name_en', 'gloss_en', 'gloss_by', 'occupation', 'note']
EV_COLS = ['evidence_id', 'framework_id', 'item_id', 'ksa', 'text_orig', 'lang', 'locator']
CNT_COLS = ['framework_id', 'level', 'stated', 'stated_where', 'extracted', 'explanation']


def page_texts(pdf, mode=(), first=None, last=None, crop=None):
    cmd = ['pdftotext', '-remove-hyphens', 'none', *mode]
    if first:
        cmd += ['-f', str(first), '-l', str(last or first)]
    if crop:
        x, y, w, h = crop
        cmd += ['-x', str(x), '-y', str(y), '-W', str(w), '-H', str(h)]
    r = subprocess.run(cmd + [pdf, '-'], capture_output=True, text=True)
    return r.stdout.split('\f')


def clean(p):
    for a, b in LIG.items():
        p = p.replace(a, b)
    p = re.sub(r'([A-Za-z])-\n\s*([A-Za-z])', r'\1-' + MARK + r'\2', p)
    p = re.sub(r'/\n\s*', '/' + MARK, p)
    return re.sub(r'\s+', ' ', p).strip()


class Doc:
    def __init__(self, pdf, strip=None, mode=(), soft=(), first_page=1, pages=None):
        self.soft = {s.lower() for s in soft}
        self.text = ''
        self.bounds = []
        self.joins = []
        src = pages if pages is not None else page_texts(pdf, mode)
        for n, p in enumerate(src, first_page):
            if strip:
                p = strip(p, n)
            p = clean(p)
            a = len(self.text)
            self.text += p + ' '
            self.bounds.append((a, len(self.text), n))

    def page_of(self, i):
        for a, b, n in self.bounds:
            if a <= i < b:
                return n
        raise ValueError(i)

    def _fix(self, s):
        def rep(m):
            w = (m.group(1) + '-' + m.group(2)).lower()
            self.joins.append(w)
            return m.group(1) + ('' if w in self.soft else '-') + m.group(2)
        s = re.sub(r'([A-Za-z]+)-' + MARK + r'([A-Za-z]+)', rep, s)
        return s.replace(MARK, '')

    def find(self, s, after=None, unique=True):
        t = self.text.replace(MARK, '\x00')
        base = 0
        if after:
            base = self._plain().find(after)
            if base < 0:
                raise SystemExit(f'after-anchor not found: {after!r}')
        i = self._plain().find(s, base)
        if i < 0:
            raise SystemExit(f'anchor not found: {s!r}')
        if unique and not after and self._plain().find(s, i + 1) >= 0:
            raise SystemExit(f'anchor not unique: {s!r}')
        return i

    def _plain(self):
        # text with join markers resolved, cached; positions are in this resolved text
        if not hasattr(self, '_p'):
            self._raw_bounds = self.bounds
            out, bounds = '', []
            for a, b, n in self.bounds:
                seg = self._fix(self.text[a:b])
                bounds.append((len(out), len(out) + len(seg), n))
                out += seg
            self._p, self.bounds = out, bounds
        return self._p

    def cut(self, start, end=None, after=None):
        """Return (text, first_page, last_page) from the first `start` to the first `end` after it."""
        t = self._plain()
        i = self.find(start, after=after)
        if end is None:
            j = i + len(start)
        else:
            k = t.find(end, i)
            if k < 0:
                raise SystemExit(f'end anchor not found after {start!r}: {end!r}')
            j = k + len(end)
        return t[i:j].strip(), self.page_of(i), self.page_of(j - 1)


def write(path, cols, rows):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print('wrote', os.path.relpath(path, ROOT), len(rows))
