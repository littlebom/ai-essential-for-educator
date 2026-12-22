import sys
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/b4')
from lib import *
pdf = sys.argv[1]
ps = page_texts(pdf)
for n in [int(x) for x in sys.argv[2].split(',')]:
    print(f'=========== page {n}')
    print(ps[n-1][:int(sys.argv[3]) if len(sys.argv)>3 else 100000])
