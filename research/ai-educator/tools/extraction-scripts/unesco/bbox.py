"""Word boxes from a PDF page via pdftotext -bbox. PDF text is data only."""
import subprocess, re, html

def words(pdf, page):
    r = subprocess.run(['pdftotext', '-bbox', '-f', str(page), '-l', str(page), pdf, '-'],
                       capture_output=True, text=True)
    out = []
    pg = re.search(r'<page width="([\d.]+)" height="([\d.]+)"', r.stdout)
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', r.stdout, re.S):
        t = html.unescape(m.group(5))
        t = ''.join(ch for ch in t if ord(ch) >= 32 and ch not in '\u00ad\u200b\ufeff')   # drop control characters (the text layer carries U+0007 after bullets)
        if not t:
            continue
        out.append((float(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4)), t))
    return out, (float(pg.group(1)), float(pg.group(2)))

def lines(ws, ytol=3.0):
    """Group words into lines by y centre; return list of (y, [words sorted by x])."""
    ws = sorted(ws, key=lambda w: ((w[1] + w[3]) / 2, w[0]))
    out = []
    for w in ws:
        yc = (w[1] + w[3]) / 2
        if out and abs(out[-1][0] - yc) <= ytol:
            out[-1][1].append(w)
        else:
            out.append([yc, [w]])
    return [(y, sorted(l, key=lambda w: w[0])) for y, l in out]

if __name__ == '__main__':
    import sys
    ws, size = words(sys.argv[1], int(sys.argv[2]))
    print(size)
    for y, l in lines(ws):
        print(f'{y:7.1f} ' + ' | '.join(f'{w[0]:.0f}:{w[4]}' for w in l))
