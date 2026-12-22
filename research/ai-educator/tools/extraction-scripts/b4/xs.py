import subprocess, re, sys, collections
pdf = sys.argv[1]
for p in [int(x) for x in sys.argv[2].split(',')]:
    out = subprocess.run(['pdftotext','-f',str(p),'-l',str(p),'-bbox',pdf,'-'],capture_output=True,text=True).stdout
    xs = collections.Counter(); xe = collections.Counter(); ys=[]
    for m in re.finditer(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<', out):
        xs[round(float(m.group(1)))] += 1; xe[round(float(m.group(3)))] += 1; ys.append(float(m.group(2)))
    print(p, 'xmin common', xs.most_common(6), 'xmax common', xe.most_common(6), 'y', min(ys), max(ys))
