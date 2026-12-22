import sys, re, json
sys.path.insert(0, '/private/tmp/claude-501/s/262724988188/scratchpad/scripts/unesco')
import cols as C
PDF = '/Users/jira/Downloads/AI for Educator/7 Unesco AI Literacy for teacher.pdf'
HEADS = ['TEACHER', 'CURRICULAR', 'LEARNING', 'CONTEXTUAL']
keep = json.load(open('/private/tmp/claude-501/s/262724988188/scratchpad/scripts/unesco/t_hyph.json')) if len(sys.argv) > 1 else None
res = []
for page in range(27, 42):
    cols = C.page_columns(PDF, page, HEADS, debug=True)
    res.append({'pdf_page': page, 'printed': page + 1, 'cols': cols})
    for i, c in enumerate(cols):
        print(f'--- p{page} col{i}')
        for l in c: print('   ', l)
json.dump(res, open('/private/tmp/claude-501/s/262724988188/scratchpad/txt2/UNESCO-T.cols.json', 'w'), ensure_ascii=False, indent=1)
