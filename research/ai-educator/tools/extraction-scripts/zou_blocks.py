import re, subprocess, html, sys
PDF = sys.argv[1]
def blocks(page):
    x = subprocess.run(['pdftotext', '-bbox-layout', '-f', str(page), '-l', str(page), PDF, '-'], capture_output=True, text=True, check=True).stdout
    out = []
    for bm in re.finditer(r'<block xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</block>', x, re.S):
        lines = []
        for lm in re.finditer(r'<line [^>]*>(.*?)</line>', bm.group(5), re.S):
            ws = [html.unescape(w) for w in re.findall(r'<word [^>]*>(.*?)</word>', lm.group(1))]
            lines.append(' '.join(ws))
        out.append((float(bm.group(1)), float(bm.group(2)), float(bm.group(3)), float(bm.group(4)), lines))
    return out
for pg in map(int, sys.argv[2:]):
    print('=== page', pg)
    for b in blocks(pg):
        print('%.0f,%.0f-%.0f,%.0f' % b[:4], b[4])
