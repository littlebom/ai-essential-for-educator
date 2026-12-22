import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
rows = []
for ln in t.split('\n'):
    m = re.search(r'(\d\.[A-C]\.\d\.\d)\s+(\d+)\s+(.*)$', ln)
    if m:
        nums = re.findall(r'\d\.\d\d', m.group(3))
        rows.append((m.group(1), int(m.group(2)), 'Added' in m.group(3), nums))
print(len(rows))
low = [(c, n, nums[-1]) for c, n, a, nums in rows if float(nums[-1]) < 0.75]
print('added', sum(1 for r in rows if r[2]), [r[0] for r in rows if r[2]])
print('round-2 CVR < 0.75:', len(low), low)
print('round-1 rows with values:', sum(1 for r in rows if len(r[3]) == 8))
for r in rows: print(r)
