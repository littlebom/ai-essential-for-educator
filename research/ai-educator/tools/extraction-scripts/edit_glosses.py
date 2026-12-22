import sys
p = 'build_l4_four.py'
s = open(p, encoding='utf-8').read()
R = [
 ("Makes sure all students actively use technology for learning and develop digital citizenship skills.",
  "Sees to it that technology is used actively in every student\\'s learning and that students grow as digital citizens."),
 ("Demonstrates safe, ethical and lawful technology use and a critical reading of digital content.",
  "Sets a personal example of using technology within safety, ethical and legal bounds and of reading digital content critically."),
 ("Guides students to use digital tools and content safely, lawfully and ethically.",
  "Coaches students toward responsible habits with digital tools and content, covering safety, legality and ethics."),
 ("Leads teams in setting fair technology policies that support effective learning.",
  "Steers working groups to write technology policies that are fair to all and serve learning."),
 ("Safeguards privacy and security by seeing that students and staff follow sound data-management policies.",
  "Enforces compliance with privacy and data-management rules among students and staff so that personal information stays secure."),
 ("Promotes fair use of digital learning tools and content that meets every learner\\'s needs.",
  "Helps the school use digital tools and content fairly, so that each learner\\'s needs are served."),
 ("Builds a supportive coaching culture that helps teachers and leaders reach shared and personal goals.",
  "Creates an encouraging climate for coaching in which staff pursue both the common vision and their own targets."),
 ("Demonstrates to teachers how instructional design principles produce effective digital learning environments.",
  "Shows teachers, by example, how to apply instructional design principles when building digital learning environments."),
 ("Helps teachers read qualitative and quantitative data to guide decisions and support each student\\'s learning.",
  "Helps teachers make sense of numeric and descriptive evidence so that their decisions fit individual students."),
 ("Works with teachers so that students can use their own learning data to set goals and track progress.",
  "Works with teachers on getting students to read their own learning data for goal-setting and self-monitoring."),
 ("Works with teachers, leaders and students to encourage inclusive online spaces and balanced technology use.",
  "Joins teachers, leaders and students in making online spaces welcoming to all and keeping technology use in healthy proportion."),
 ("Uses technology routinely to reflect on own practice for personal and professional growth.",
  "Reflects on own work as a habit, with digital tools as an aid, in order to keep growing personally and professionally."),
 ("Takes regular part in online professional networks to learn with, and mentor, other professionals.",
  "Belongs to online professional communities and uses them regularly for peer learning and for mentoring others."),
 ("Sets personal goals for keeping up with emerging learning technologies, new pedagogy and learning science.",
  "Plans own learning so as to stay informed about new educational technology, teaching innovations and findings on how people learn."),
 ("Demonstrates and encourages creative expression as a way to convey ideas, knowledge and connections.",
  "Shows and cultivates creativity in students as a means of communicating what they think and know."),
 ("Demonstrates and encourages careful handling of personal data and digital identity, and keeps student data protected.",
  "Handles personal information and online identity carefully as an example to others, and protects data about students."),
 ("Demonstrates balanced and inclusive technology use for solving problems and bringing the community together.",
  "Sets a personal example of healthy, inclusive technology use directed at solving problems and strengthening community ties."),
 ("Secures devices, connectivity, inclusive digital materials and learning environments suited to all students.",
  "Provides for every student the devices, internet access, inclusive digital materials and learning settings they need."),
 ("Agrees goals with teachers, reviews what worked and keeps improving coaching and teaching.",
  "Agrees joint goals with teachers and uses reflection on what went well to keep raising the quality of coaching and teaching."),
]
for a, b in R:
    if s.count(a) != 1:
        sys.exit('not unique: ' + a)
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('edited', len(R))
