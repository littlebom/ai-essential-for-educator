"""Count contextual activities (bold run-in titles) in the 4th column of UNESCO-T tables. Not extracted; count only."""
import subprocess, re, json, html
S = '/private/tmp/claude-501/s/262724988188/scratchpad/'
PDF = '/Users/jira/Downloads/AI for Educator/7 Unesco AI Literacy for teacher.pdf'
tot = 0
for page in range(27, 42):
    x = subprocess.run(['pdftohtml', '-xml', '-i', '-stdout', '-f', str(page), '-l', str(page), PDF], capture_output=True, text=True).stdout
    els = [(int(m.group(1)), int(m.group(2)), m.group(3)) for m in re.finditer(r'<text top="(\d+)" left="(\d+)"[^>]*>(.*?)</text>', x, re.S)]
    hdr = [e for e in els if 'CONTEXTUAL' in e[2]]
    left0 = min(e[1] for e in hdr) - 4
    ytop = max(e[0] for e in els if 'changes)' in e[2])
    col = sorted([e for e in els if e[1] >= left0 and e[0] > ytop + 5 and e[0] < 960], key=lambda e: (e[0], e[1]))
    n = 0; prev_bold = False; titles = []
    for top, left, t in col:
        txt = html.unescape(re.sub(r'<[^>]+>', '', t)).strip()
        if not txt: continue
        bold = '<b>' in t
        if bold and not prev_bold:
            n += 1; titles.append(txt)
        if txt not in (':',):
            prev_bold = bold
    tot += n
    print(page + 1, n, titles)
print('TOTAL', tot)
