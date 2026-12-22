import subprocess, re, collections
out = subprocess.run(['pdftotext','-f','4','-l','4','-bbox','ijem-04-2026-0573en.pdf','-'],capture_output=True,text=True).stdout
rows = collections.defaultdict(lambda: collections.defaultdict(list))
for m in re.finditer(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<', out):
    x, y, w = float(m.group(1)), float(m.group(2)), m.group(5)
    if 240 < y < 520:
        col = 0 if x < 121 else 1 if x < 196 else 2 if x < 280 else 3
        rows[round(y,1)][col].append(w)
for y in sorted(rows):
    print(y, ' | '.join(' '.join(rows[y][c]) for c in range(3)))
