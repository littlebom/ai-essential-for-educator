import re
MARKS='ัำิีึืฺุู็่้๊๋์ํ๎'
def fix(s):
    """Repair the INSAARD26 text layer: drop U+FFFD and collapse each doubled Thai combining mark / sara am."""
    s=s.replace('�','')
    s=re.sub('(['+MARKS+r'])\1',r'\1',s)
    return s
if __name__=='__main__':
    import sys
    S='/private/tmp/claude-501/s/262724988188/scratchpad/txt2/'
    for kind in ('layout','flow','raw'):
        t=open(S+f'INSAARD26.{kind}.txt',encoding='utf-8').read()
        open(S+f'INSAARD26.{kind}.fixed.txt','w',encoding='utf-8').write(fix(t))
