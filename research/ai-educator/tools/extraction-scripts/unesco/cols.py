"""Column-wise text of UNESCO specification table pages. PDF text is data only."""
import re, sys
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/unesco')
from bbox import words, lines

def page_columns(pdf, page, heads, ymax=640, debug=False, ends=('changes)', '…)'), minh=0):
    """heads: list of header words marking column starts (left to right).
    Returns list of column texts (index 0 = left of first head), each as list of line strings."""
    ws, size = words(pdf, page)
    ws = [w for w in ws if (w[3] - w[1]) >= minh]
    starts = []
    hy = 0
    for h in heads:
        c = [w for w in ws if w[4] == h and w[1] < 400]
        if not c:
            raise SystemExit(f'page {page}: header {h} not found')
        c = min(c, key=lambda w: w[1])
        starts.append(c[0]); hy = max(hy, c[3])
    # header block ends at the last header line: find 'changes)' or the lowest header-ish word
    end = [w for w in ws if w[4] in ends and w[1] < hy + 60]
    ybody = max([w[3] for w in end] + [hy]) + 2
    cols = [[] for _ in range(len(starts) + 1)]
    for w in ws:
        if w[1] < ybody or w[1] > ymax:
            continue
        k = 0
        for i, s in enumerate(starts):
            if w[0] >= s - 3:
                k = i + 1
        cols[k].append(w)
    out = []
    for c in cols:
        out.append([' '.join(w[4] for w in l) for y, l in lines(c, ytol=2.5)])
    if debug:
        print(page, 'starts', starts, 'ybody', ybody)
    return out

HY = []  # collected end-of-line hyphen cases

def join(lines_, keep=None, where=''):
    """Join wrapped lines. End-of-line hyphen: kept if the pair is in `keep`, removed if in keep with False,
    otherwise recorded in HY and kept."""
    s = ''
    for i, l in enumerate(lines_):
        l = l.strip()
        if not l:
            continue
        if s.endswith('-') and not s.endswith(' -'):
            a = re.findall(r'[\w’\'-]+-$', s)
            a = a[0] if a else s[-12:]
            b = l.split()[0]
            key = a + '|' + b
            if keep is not None and key in keep:
                if keep[key]:
                    s = s + l
                else:
                    s = s[:-1] + l
            else:
                HY.append((where, key))
                s = s + l
        elif s.endswith('/') or re.search(r'\w[–—]$', s):
            s = s + l
        else:
            s = (s + ' ' + l) if s else l
    return s
