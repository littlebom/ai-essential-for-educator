import sys
p = 'build_l4_four.py'
s = open(p, encoding='utf-8').read()
R = [
 ("Equips teachers, leaders and students to make informed choices that protect personal data and shape their intended digital profile.",
  "Equips teachers, leaders and students to choose wisely how to protect personal data and to shape the digital profile they want.", 1),
 ("'Inclusive online spaces and healthy balance'", "'Inclusive online spaces, balanced technology use'", 1),
 ("taking account of participants\\' cultural, social-emotional and learning needs.",
  "with regard for participants\\' learning needs and their cultural and emotional circumstances.", 1),
 ("Builds task-specific rubrics and assessment tools to judge how effective and reliable generative AI tools are for administrative and support work.",
  "Creates rubrics and other assessment instruments fitted to particular tasks and uses them to judge how effective and reliable generative AI tools are for administrative and support work.", 1),
 ("Weighs the ethical implications of using AI in academic work, including privacy, data security and algorithmic bias.",
  "Considers the ethics of AI use in academic work, including privacy, data security and algorithmic bias.", 2),
 ("Gains practical experience with AI technologies through workshop-style sessions and applies it to",
  "Builds practical familiarity with AI technologies in workshop-style sessions and applies it to", 2),
 ("weighs the benefits and harms of AI for people, society and the environment before deciding to use it.",
  "weighs what AI gains and costs people, society and the environment before deciding to use it.", 1),
]
for a, b, n in R:
    if s.count(a) != n:
        sys.exit('count mismatch: ' + a + ' ' + str(s.count(a)))
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('edited', len(R))
