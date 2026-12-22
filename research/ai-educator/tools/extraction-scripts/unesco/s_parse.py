import sys, re, json
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/unesco')
import cols as C
from bbox import words
PDF = '/Users/jira/Downloads/AI for Educator/6 Unesco AI Literacy for student.pdf'
HEADS = ['STUDENT', 'CURRICULAR', 'SUGGESTED', 'LEARNING']
res = []
for page in range(28, 52):
    ws, size = words(PDF, page)
    cols = C.page_columns(PDF, page, HEADS, debug=True, ends=('adapted.)', 'methods.)', 'should…)'), ymax=size[1] - 40, minh=8)
    res.append({'pdf_page': page, 'printed': page + 1, 'cols': cols})
    for i, c in enumerate(cols):
        print(f'--- p{page} (printed {page+1}) col{i}')
        for l in c: print('   ', l)
json.dump(res, open('/private/tmp/claude-501/s/262724988188/scratchpad/txt2/UNESCO-S.cols.json', 'w'), ensure_ascii=False, indent=1)
