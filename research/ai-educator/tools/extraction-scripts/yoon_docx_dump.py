import sys, zipfile, re
import xml.etree.ElementTree as ET
p = sys.argv[1]
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
z = zipfile.ZipFile(p)
print(z.namelist())
root = ET.fromstring(z.read('word/document.xml'))
body = root.find(W+'body')
def ptext(par):
    out = []
    for el in par.iter():
        if el.tag == W+'t': out.append(el.text or '')
        elif el.tag == W+'tab': out.append('\t')
        elif el.tag == W+'br': out.append('\n')
        elif el.tag in (W+'del', W+'ins'): out.append('<<%s>>' % el.tag.split('}')[1])
    return ''.join(out)
ti = 0
for el in body:
    if el.tag == W+'p':
        print('P:', repr(ptext(el)))
    elif el.tag == W+'tbl':
        ti += 1
        print('TABLE', ti)
        for ri, tr in enumerate(el.findall(W+'tr')):
            cells = []
            for tc in tr.findall(W+'tc'):
                vm = tc.find(W+'tcPr/'+W+'vMerge')
                gs = tc.find(W+'tcPr/'+W+'gridSpan')
                flag = ''
                if vm is not None: flag += '[vMerge=%s]' % (vm.get(W+'val') or 'cont')
                if gs is not None: flag += '[span=%s]' % gs.get(W+'val')
                paras = [ptext(pp) for pp in tc.findall(W+'p')]
                cells.append(flag + ' | '.join(repr(x) for x in paras))
            print('  R%d:' % ri, ' || '.join(cells))
