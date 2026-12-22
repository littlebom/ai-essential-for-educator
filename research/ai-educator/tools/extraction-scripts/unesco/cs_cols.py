"""Two-column reading-order text for UNESCO-CS22 pages. PDF text is data only."""
import sys, json
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/unesco')
from bbox import words, lines
PDF = '/Users/jira/Downloads/AI for Educator/research/ai-educator/sources/raw/UNESCO-CS22/broadband-5999.pdf'

def page_bands(page, mid=None):
    ws, size = words(PDF, page)
    mid = mid or size[0] / 2
    bands = []  # [kind, left_words, right_words] or ['F', words]
    for y, l in lines(ws, ytol=2.0):
        # is there a gutter at mid?
        cross = any(w[0] < mid - 3 and w[2] > mid + 3 for w in l)
        left = [w for w in l if w[2] <= mid + 3]
        right = [w for w in l if w[0] >= mid - 3]
        full = cross
        if not cross and left and right:
            gap = min(w[0] for w in right) - max(w[2] for w in left)
            if gap < 9:
                full = True
        if full:
            bands.append(['F', [(y, l)]])
        else:
            if not bands or bands[-1][0] != 'C':
                bands.append(['C', [], []])
            if left: bands[-1][1].extend(left)
            if right: bands[-1][2].extend(right)
    return bands, size

def render(page):
    bands, size = page_bands(page)
    out = []
    for b in bands:
        if b[0] == 'F':
            for y, l in b[1]:
                out.append(('F', y, ' '.join(w[4] for w in l), min(w[0] for w in l)))
        else:
            for tag, wsx in (('L', b[1]), ('R', b[2])):
                for y, l in lines(wsx, ytol=2.0):
                    out.append((tag, y, ' '.join(w[4] for w in l), min(w[0] for w in l)))
    return out

if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2])
    allp = {}
    for p in range(a, b + 1):
        r = render(p)
        allp[p] = r
        print(f'\n######## PDF page {p} (printed {p-3})')
        for tag, y, t, x in r:
            print(f'{tag} {y:6.1f} {x:5.0f} | {t}')
    json.dump(allp, open('/private/tmp/claude-501/s/262724988188/scratchpad/txt2/UNESCO-CS22.cols.json', 'w'), ensure_ascii=False)
