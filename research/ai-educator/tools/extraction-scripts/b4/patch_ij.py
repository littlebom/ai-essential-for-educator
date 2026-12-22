L = open('ij.py', encoding='utf-8').read().split('\n')
assert L[7].startswith('REPAIR = ') and L[10].strip() == 'p = p.replace(a, b)' and L[17].startswith('def cell') and L[20].startswith('ROWY')
L[7] = "REPAIR = {r'G\\u20ac\\s?o\\u00e7en\\s+and\\s+D\\u20ac\\s?o\\ufffd\\s?ger': 'G\\u00f6\\u00e7en and D\\u00f6\\u011fer', r'Holmstr\\u20ac\\s?om': 'Holmstr\\u00f6m'}"
L[10] = "        p = re.sub(a, b, p)"
L[17:21] = [
 "import subprocess",
 "def cell(x, w, y0, y1):",
 "    # crop at 720 dpi so that row boundaries (9 pt line pitch) can be set to a tenth of a point",
 "    r = subprocess.run(['pdftotext', '-remove-hyphens', 'none', '-r', '720', '-f', '4', '-l', '4', '-x', str(x * 10), '-y', str(round((y0 - 1.0) * 10)),",
 "                        '-W', str(w * 10), '-H', str(round((y1 - y0) * 10)), PDF, '-'], capture_output=True, text=True)",
 "    return clean(fix(r.stdout.replace('\\f', ''))).replace(MARK, '')",
 "ROWY = [290.6, 317.5, 353.3, 380.3, 416.1, 443.0, 478.9, 515.5]",
]
s = '\n'.join(L)
old = "print('joins:', sorted(set(D.joins)))"
assert old in s
s = s.replace(old, old + """
bad = [e['evidence_id'] for e in ev if len(e['text_orig']) >= 330 or '\\u20ac' in e['text_orig'] or '\\ufffd' in e['text_orig']]
if bad:
    raise SystemExit('suspicious cells: ' + ', '.join(bad))""")
s = s.replace("for e in ev: print(e['evidence_id'], '|', e['text_orig'], '||', e['locator'][:22])", "for e in ev: print(e['evidence_id'], '|', e['text_orig'][:400], '||', e['locator'][:22])")
open('ij.py', 'w', encoding='utf-8').write(s)
