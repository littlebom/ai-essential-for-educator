import sys, re
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/b4')
from lib import *
PDF = ROOT + '/ijem-04-2026-0573en.pdf'
pages = []
for n in range(1, 16):
    x = 44 if n % 2 == 0 else 95
    pages.append(page_texts(PDF, first=n, crop=(x, 62, 356, 600))[0])
for n in (5, 8, 9):
    print('=====', n); print(pages[n-1][:1500] if n != 8 else pages[n-1][-1700:])
t = ' '.join(pages)
for m in re.finditer(r'G.{0,3}o.en and D.{0,6}ger|Holmstr.{0,3}m|[^\x00-\x7f]', t):
    pass
import collections
print(collections.Counter(re.findall(r'[^\x00-\x7f]', t)).most_common(40))
print(set(re.findall(r'G\S{0,3}o\S{0,2}en and D\S{0,3}o\S{0,3}\s?ger|Holmstr\S{0,3}m', t)))
