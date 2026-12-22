s = open('gh.py', encoding='utf-8').read()
def rep(old, new):
    global s
    assert old in s, old; s = s.replace(old, new)
rep("""F={f} of 12 principals ({pct}%, as printed)')""", """F={f} of 12 principals ({pct}% as printed; matched to the theme by row order)')""")
rep("""        notes.append('desc_orig sentence runs from the left to the right column of p.11; the two parts were joined')""",
    """        notes.append('desc_orig sentence runs from the left to the right column of p.11; the two parts were joined')
        notes.append('evidence e02 ends without a full stop in the source (p.7: "... adaptation of GAI technologies As a result, ...")')""")
open('gh.py', 'w', encoding='utf-8').write(s)
