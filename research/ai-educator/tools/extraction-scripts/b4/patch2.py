s = open('gh.py', encoding='utf-8').read()
old = """stated_where='Table 4 p.11, column "Role suggested by the domain"'"""
assert old in s
s = s.replace(old, """stated_where='five roles are stated (p.1, p.9); Table 4 p.11 prints one statement per role in column "Role suggested by the domain"'""")
open('gh.py', 'w', encoding='utf-8').write(s)
s = open('dm.py', encoding='utf-8').read()
old = """stated_where='Table 1 pp.7-8, column "Brief description"'"""
assert old in s
s = s.replace(old, """stated_where='six domains are stated (p.1); Table 1 pp.7-8 prints one "Brief description" per domain'""")
open('dm.py', 'w', encoding='utf-8').write(s)
