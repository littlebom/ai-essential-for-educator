import subprocess, sys, glob
F = glob.glob('dematthews*.pdf')[0]
for p, x, y, W, H, name in [(7,40,95,105,560,'DOMAIN'),(7,145,95,155,560,'BRIEF'),(7,300,95,185,560,'SUB'),
                            (8,36,95,105,140,'DOMAIN'),(8,140,95,155,140,'BRIEF'),(8,295,95,190,140,'SUB')]:
    r = subprocess.run(['pdftotext','-remove-hyphens','none','-f',str(p),'-l',str(p),'-x',str(x),'-y',str(y),'-W',str(W),'-H',str(H),F,'-'],capture_output=True,text=True)
    print(f'=== p{p} {name}'); print(r.stdout)
