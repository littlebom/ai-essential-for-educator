s = open('dm.py', encoding='utf-8').read()
old = """ (0, 5): 'body list adds "tool" ("tool selection, design, and refinement")',"""
assert old in s
s = s.replace(old, """ (0, 4): 'body list adds "tool" ("tool selection, design, and refinement")',
 (0, 5): 'body list adds "particularly" ("Promote inclusive practices, particularly for historically marginalized groups")',
 (1, 3): 'Table 1 prints "policy refinement", body list "refinement processes for AI usage and AI policies"',""")
open('dm.py', 'w', encoding='utf-8').write(s)
