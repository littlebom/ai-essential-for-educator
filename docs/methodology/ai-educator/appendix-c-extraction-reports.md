# ภาคผนวก ค: รายงานของผู้ช่วยย่อยในขั้นที่ 3 (ตามตัวอักษร)

คัดจากบันทึกเซสชันด้วยสคริปต์ `research/ai-educator/tools/export_session_records.py` ไม่ได้แก้ไขถ้อยคำ (ตัดเฉพาะการเยื้องบรรทัดที่ระบบเติม)

เป็นรายงานของโมเดล ไม่ใช่ข้อเท็จจริงที่ตรวจแล้วทุกข้อ: สิ่งที่ Claude ตรวจซ้ำเองระบุไว้ในบท `02-extraction.md`

ข้อควรรู้: รายงานของชุด AILIT26/SAIL26 บรรยายการสกัด SAIL26 แบบ 116 ข้อ ซึ่งถูกถอนและแทนด้วยระดับ key idea 29 รายการ; รายงานของชุด ISTE24 บรรยายแหล่งที่เจ้าของงานลดเป็นแหล่งอ้างอิงภายหลัง

## ค.1 กลุ่มนักศึกษาครู: INSAARD26, PINGMUANG26, MAILSPT26, GAILPT26

เวลาที่ได้รับ (UTC): 2026-12-15T13:40:53.792Z

````text
All four sources are extracted and the checker reports 0 errors. The only LOW cells are the 60 Thai cells of INSAARD26, all of which I confirm correct against the page images.

Files are in `/Users/jira/Downloads/AI for Educator/research/ai-educator/extract/` (`<ID>.items.csv`, `.evidence.csv`, `.counts.csv` for each id). Build scripts are in `/private/tmp/claude-501/s/262724988188/scratchpad/scripts/` (`insaard26.py`, `insaard_fix.py`, `pingmuang26.py`, `mailspt26.py`, `gailpt26.py`). Nothing outside `extract/` was edited.

## Checker final lines
```
id            verb items evid cells exact near low errors
GAILPT26      yes      2   15    19    19    0   0      0
INSAARD26     yes     15   45    60     0    0  60      0
MAILSPT26     yes      5   30    40    40    0   0      0
PINGMUANG26   yes      4   39    47    47    0   0      0
TOTAL sources 4 | items 26 | evidence 129 | errors 0
```

## INSAARD26 (Thai, occupation 6)
- **Level:** items are the 15 components, with the 5 dimensions as `parent_path`; evidence is the 45 indicators. L1 and L2 give the same result here.
- **Counts (stated / extracted):** dimensions 5 / 5 (in `parent_path`), items 15 / 15, evidence 45 / 45. No mismatch. The numbers are stated on pp. 2, 3 and 4 ("5 ด้าน 15 องค์ประกอบ 45 ตัวบ่งชี้ รวม 45 ข้อ"); Table 1 is on pp. 5-7.
- **Text-layer repair:** the PDF text layer doubles every Thai vowel and tone mark and inserts U+FFFD. I repaired it by script (drop U+FFFD, collapse doubled marks). No wording was changed.
- **LOW verdict:** all 60 Thai verbatim cells (15 `name_orig`, 45 `text_orig`) are LOW at 0.27-0.49, as expected. I read every component name and indicator against 260-dpi renders of pp. 5-7 and they match. All 60 cells are also found exactly in the repaired text of all three pdftotext modes.
- **Departures from your brief:**
  - `name_en` is the source's own English label printed in parentheses in Table 1 (e.g. "Human Agency", "AI–Pedagogy Integration"), not my translation. `name_orig` is the Thai part only; the full printed string is quoted in `note`.
  - `desc_orig` is blank for all 15: the article prints no definition of any component.
  - `ksa_source` is blank: the source tags nothing.
- **Not extracted:** the 5 dimensions as separate rows; they have no definitions of their own.
- **Defects found:**
  - Dimension 5 is named "AI เพื่อการพัฒนาวิชาชีพ (AI for professional learning)" on p. 2 but "การใช้ AI เพื่อการพัฒนาวิชาชีพ" in Table 1 and elsewhere. On p. 4 the dimension names use "ปัญญาประดิษฐ์" where Table 1 uses "AI".
  - Component 15 uses "AI" in its name where its two sibling components use "ปัญญาประดิษฐ์" (kept as printed).
  - The Thai and English abstracts (p. 1) give SD = 0.61 for dimension 4 and 0.59 for dimension 3; Table 1 (p. 6) prints 0.60 for both.
  - p. 4: "ค่า IOC รายข้ออยู่ระหว่าง 1.00" gives a range with only one end.
  - The CFA (Table 8, p. 12) uses only the 5 dimension scores as observed variables. The 15-component level is not tested statistically in the article.
- **Unsure:** the 15 English labels look like the UNESCO teacher framework's 15 blocks. A plain grep of the UNESCO-T text found 10 of the 15 labels and missed 5, possibly because of line wraps; I did not investigate further.

## PINGMUANG26 (English, occupation 6;2)
- **Level:** L2. Items are the 4 constructs; evidence is the 39 Appendix statements.
- **Counts (stated / extracted):**

| Level | Stated | Extracted | Explanation |
|---|---|---|---|
| constructs / items | 4 | 4 | |
| evidence | 39 (8, 12, 7, 12) | 39 | |
| initial pool | 42 (9, 12, 9, 12; p. 6) | 39 | 3 items removed |
| items removed | 3 (p. 7) | 0 | named by code only (PEDA 9, RECO 9, PEDA 1); wording not printed |

- **Names and definitions:** `name_orig` follows the Appendix headings ("AI Recognition" and so on); Table 1 prints them in lower case with a code, e.g. "AI recognition (RECO)", which is recorded in `note`. `desc_orig` is the Table 1 definition, sliced from the right-hand column by script; all cells match exactly.
- **Defects found:**
  - The Appendix renumbers AI Pedagogy 1-7 while Table 5 (p. 9) keeps codes PEDA 2-PEDA 8. The mapping between the two is not printed; a one-to-one mapping in order is my guess.
  - The abstract says the reduction from 42 to 39 happened "in the EFA"; p. 7 says it followed EFA, CFA and item-total criteria.
  - p. 6: seniors are given as "220 (73.33%)", which is impossible given the other percentages.
  - Table 4 column heads (Aware, Know, Apply, Ethic) do not match the construct codes.
- **Not extracted:** nothing else in the article looks like a competency list.

## MAILSPT26 (English wording only, occupation 6)
- **Level:** L2. Items are the 5 dimensions; evidence is the 30 retained items from the English column of Appendix B, with the code in the locator (e.g. "item a01 … article code a1").
- **Names and order (confirmed from the article):** Ethical Use, Metacognitive Monitoring (Monitor), Motivational Regulation (Motivate), Behavioral Regulation (Regulate), Critical Evaluation (Evaluate). Tables and Appendix B use the short labels Monitor, Motivate, Regulate, Evaluate, not "Monitoring / Motivation / Regulation / Evaluation".
- **`desc_orig`:** the single defining sentence "The … dimension …" from article pp. 3-4, checked against the page image. The article continues with more explanation, which I did not include.
- **Reconciliation:** the 30 codes in Table 5 (p. 10), Table 8 (p. 12) and Table 18 (p. 17) are the same set, and they equal the 30 rows marked "Retained after EFA = Yes" in Appendix A and Appendix B. Retained: a01, a04-a08; b01-b06; c01, c03, c04, c06-c08; d01-d06; e01-e04, e07, e08. The article writes codes without the leading zero (a1).
- **Pool size:** the article states 60 (abstract, p. 5, Table 2). Appendix B prints 60 coded rows, 12 per construct, on supplement pp. 2-3; I counted them on the page images and by script. The earlier count of 54 was wrong.
- **Counts (stated / extracted):**

| Level | Stated | Extracted | Explanation |
|---|---|---|---|
| dimensions / items | 5 | 5 | |
| evidence | 30 | 30 | |
| initial pool | 60 | 30 | 20 not selected by experts, 10 removed after EFA |
| selected by experts | 40 | 30 | removed after EFA: a02, a03, b07, b08, c02, c05, d07, d08, e05, e06 (same ten as article p. 8) |
| judgment quiz items | 15 | 0 | separate instrument |

- **Not extracted:**
  - The Turkish wording of the 30 items.
  - The 30 dropped pool items.
  - The 15-item scenario quiz in Appendix C (supplement pp. 4-7), which is a criterion measure and not part of the scale.
- **Defects:** none found in the source. pdftotext drops real hyphens at line ends in the article ("researchteam", "nearzero"); this does not affect any extracted cell.
- **Scope note:** the scale measures AI use in the student teacher's own learning, not teaching with AI (recorded in `note`).

## GAILPT26 (English, occupation 6)
- **Level:** L2. Items are the 2 factors, named as Tables 1 and 3 print them; evidence is the 15 final statements, worded from Table 1 by item number. Locators read "p. 928 (PDF p. 15) Table 1, Item n; retained in Table 3 (p. 931)".
- **Factor membership (Table 3 checked on the page image, 9 + 6):**
  - Instructional Application and Engagement: Items 5, 41, 28, 24, 19, 31, 13, 32, 17.
  - Reflective Verification and Responsibility: Items 33, 34, 37, 36, 29, 21.
- **Counts (stated / extracted):**

| Level | Stated | Extracted | Explanation |
|---|---|---|---|
| factors / items | 2 | 2 | |
| evidence | 15 | 15 | |
| initial pool | 42 | 15 | 22 items are not printed anywhere |
| printed in Table 1 | 20 (12 + 8) | 15 | dropped at CFA: Items 11, 12, 18 (F1) and 23, 38 (F2) |
| initial conceptual domains | 6 | 0 | pre-analysis blueprint, pp. 923-925; items not printed by domain |

- **Factor-name inconsistency (in `note`):** the Abstract (p. 914) and Conclusion (pp. 933-934) call the factors "Applied Engagement and Instructional Integration" and "Responsible and Reflective Use". Tables 1 and 3, the Figure 2 note and the body text use the names I extracted.
- **Decision for you on `desc_orig`:** the source gives no formal factor definition. I filled `desc_orig` with the verbatim sentence on p. 929 that explains each label ("The label signals that the latent trait captures …" and "The label captures the union of …"), and flagged this in `note`. Blank the two cells if you want strict definitions only.
- **Other defects:**
  - p. 928 lists only five of the six original domains ("conceptual understanding" is missing) and says "five distinct strands".
  - The Table 1 title says "42-Item" but the table lists 20.
  - Table 3 repeats the same critical ratio for two pairs of items (Items 5 and 17: 10.748; Items 21 and 33: 13.034), a possible typo.

## Decisions to confirm
- INSAARD26 `name_en` uses the source's printed English labels in place of my translation.
- GAILPT26 `desc_orig` holds label-explanation sentences in place of formal definitions.
- For non-extracted levels in the counts files (initial pools and the like), `extracted` is the number of those entries present in my evidence file (e.g. pool 42 → 39), each with an explanation.
````

## ค.2 AILIT26, SAIL26

เวลาที่ได้รับ (UTC): 2026-12-15T13:41:40.520Z

````text
REPORT: AILIT26 and SAIL26 extraction (both occupation = core)

Both sources are extracted and the checker passes with 0 errors and 0 LOW cells. Four things need the owner's attention:
- AILIT26: the file prints no competence total; I count 19.
- SAIL26: the items are 116 level statements, not 29 competencies (a level-rule judgement).
- SAIL26: `parent_path` has four parts, not the three you specified.
- SAIL26: the PDF's embedded licence is CC BY-NC-ND 4.0, which differs from the register's CC BY-NC 4.0.

Checker (final run, after the last write of every file):
```
id            verb items evid cells exact near low errors
AILIT26       yes     19  170   189   189    0   0      0
SAIL26        yes    116    0   116   116    0   0      0
TOTAL sources 2 | items 135 | evidence 170 | errors 0
```
No LOW lines, so there are no confirmed-artefact cells to list.

## AILIT26 (AILF_en.pdf, 64 PDF pages; printed page = PDF page - 2)

**Structure (verified)**
- 4 domains, each with numbered competences: Engage with AI 7, Create with AI 4, Manage AI 4, Shape AI 4.
- Each competence is printed twice: in a domain list page (pp. 27, 33, 37, 41) and as a heading (pp. 28-43). A script comparison found the two wordings identical.
- Under each heading the file prints a mapping line (Knowledge by code, Skills and Attitudes by name), then three Learner Expectations (Basic, Intermediate, Advanced), each with one "In the Classroom" scenario.
- Knowledge, Skills and Attitudes are defined on pp. 19-24: 17 Knowledge statements (coded 1.1-4.3), 7 Skills, 6 Attitudes.

**Competence count**
- The file prints no total anywhere. I searched the full text for digits and number words next to "competence(s)".
- The only stated number is "four domains" (p. 8, also p. 25).
- My count is 19, which matches the EC news page; 17, 22 and 23 do not match this file. `stated` is left blank in the counts file.

**Level taken**
- L1: competence = item (19). `parent_path` = domain; `desc_orig` is blank because the file prints no description separate from the statement.
- `name_orig` is the printed heading including the source's code, e.g. "Engage with AI 1: Recognise AI's role…"; `name_en` = `name_orig`.
- `ksa_source` = "mixed" for all 19. This is my reading: p. 9 says Competences "integrate" knowledge, skills and disposition, and each one is tagged with all three. Blank them if you consider that an interpretation.
- L3 for Learner Expectations: the three level descriptors are evidence rows with `ksa` blank and the level in `locator`. Your brief did not mention them; they can be filtered on `ksa` = "" or on `locator`.

**K/S/A mapping: yes, the file maps them to individual competences**

| Evidence type | Rows | Distinct statements used |
|---|---|---|
| Knowledge (K) | 37 | 16 of 17 |
| Skills (S) | 36 | 7 of 7 |
| Attitudes (A) | 40 | 6 of 6 |
| Learner Expectations (blank) | 57 | 19 x 3 |
| Total | 170 | |

- A statement mapped to several competences is repeated once per competence (e.g. Knowledge 1.4 appears 6 times, "Responsible" 12 times).
- K rows hold the full statement with its code and in-text citations, as printed.
- S rows hold only the bold "Name: definition" statement. The 10 guiding questions and the explanatory paragraph under each skill are not extracted.
- A rows hold the paragraph under the attitude name. The name is in `locator`, not in `text_orig`, because the source prints no punctuation between name and paragraph and I did not want to add any.
- Knowledge 3.4 (p. 20) is referenced by no competence. I wrote it to `AILIT26.unlinked-evidence.csv` as AILIT26-u001, with a counts row "unlinked evidence" = 1, so that nothing is dropped. This goes slightly beyond your rule, which reserved that file for the case of no mapping at all.

**Counts, stated vs extracted**

| Level | Stated | Extracted |
|---|---|---|
| domains | 4 (p. 8) | 4 |
| items | none | 19 |
| evidence | none | 170 |
| knowledge statements | none | 16 used (17 printed) |
| skills | none | 7 |
| attitudes | none | 6 |
| learner expectations | none | 57 |
| learning scenarios | none | 0 extracted; 57 counted in the file |
| unlinked evidence | none | 1 |

No stated number differs from the extracted one.

**Looked like competency lists, not extracted**
- 57 learning scenarios.
- Skills guiding questions and explanatory paragraphs.
- Domain taglines and descriptions (pp. 8, 25, 26, 32, 36, 40).
- Figure 4 topic lists (p. 16).
- Annex 2 development principles and research themes.
- Glossary.

**Licence printed in the file (imprint page, PDF p. 2)**
"© OECD / European Union, 2026" and "Attribution 4.0 International (CC BY 4.0)". The licence excludes third-party material and the logos and cover image.

**Defects in the source**
- p. 39, Manage AI 4 mapping line prints the attitude "Adaptive" with a trailing full stop; the Attitudes list has only "Adaptable". I attached the "Adaptable" paragraph and flagged it in the item note and the evidence locator. Verified on the page image; the reading is mine.
- Knowledge 3.4 is never mapped to a competence.
- p. 20 cites "Bengio et al., 2024"; the reference list (p. 44) gives 2025.
- p. 19 box prints "United Nations Environmental Programme"; the reference list has "Environment".
- p. 42, Shape AI 2 Intermediate: "an AI system performance" (no possessive). Kept verbatim.
- p. 29, Engage with AI 4 Intermediate: "too narrow and too general". I suspect "or" was intended, but that is a guess; kept verbatim.
- p. 34: "e.g.," where the rest of the file uses "e.g.".
- Imprint: "European Commision's".
- Text layer only: the list pages 27, 33, 37, 41 carry invisible stray characters after some statements ("e", "1", "ge 1"). I took the text from the headings instead.
- Line-end hyphens kept as compounds after checking: AI-generated, non-human, rules-based, task-specific, trade-offs.

## SAIL26 (SAIL_2026_caeai_100584.pdf, 39 PDF pages; printed page = PDF page - 3)

**Structure (verified against page images of Figures 1-3 and all of Appendix A)**
- 3 domains > 6 categories > 29 numbered "key ideas" (Figure 3).
- Appendix A (pp. 27-35) is organised level by level. Under every key idea at every level there is exactly one bulleted competency statement.
- Levels: "AI Literacy Level 1 - Understand and Explore AI", "AI Literacy Level 2 - Apply and Integrate AI", "AI Literacy Level 3 - Evaluate and Create AI", "Level AI++ - Transform and Develop AI (Beyond AI Literacy)".
- Nothing is printed below the statement, so there are no evidence rows.

**Level taken: L1, each statement = item (116)**
- The source calls each level statement a "competency" (Section 5.3; Figure 3 caption: "key ideas… within which the competencies are defined at each level"). The named rows are "key ideas", not competencies.
- The closest alternative is L3: 29 key ideas as items with 4 level statements each as evidence. One sentence supports that reading (p. 15: "Each competency is mapped across the four levels… using a set of key ideas"). This is a judgement call for the owner.
- `parent_path` = domain > category > key idea > level. You specified domain > category > level; I inserted the key idea because it is a real printed level and makes the 29-row roll-up a prefix match. Category is still part 2 and level is the last part.
- `name_en` = `name_orig`; `desc_orig` and `ksa_source` are blank (the source tags nothing as K/S/A).
- The 29 AI++ items are extracted under L5 with a note, because the source says this level is beyond AI literacy.

**Counts, stated vs extracted**

| Level | Stated | Extracted |
|---|---|---|
| domains | 3 (Section 5.2, p. 14) | 3 |
| categories | 6 (Section 5.2, p. 14) | 6 |
| levels | 4, "four (three plus one)" (pp. 13-14) | 4 |
| key ideas | none (numbered 1-29) | 29 |
| items | none | 116 |
| evidence | none | 0 |

No mismatches.

**Items per level:** 29 each at Level 1, Level 2, Level 3 and AI++, so 87 are within AI literacy and 29 are beyond it.

**Items per category**

| Domain | Category | Key ideas | Items |
|---|---|---|---|
| AI Concepts | The Impacts of AI | 5 | 20 |
| AI Concepts | What AI Is and How It Works | 3 | 12 |
| Application of AI and Technical Skills | Cognitive Skills | 5 | 20 |
| Application of AI and Technical Skills | Applied Skills | 6 | 24 |
| AI Digital Citizenship | Social, Cultural, and Ethical Issues | 6 | 24 |
| AI Digital Citizenship | Risks and Mitigations | 4 | 16 |

**Looked like competency lists, not extracted**
- Table 1 (p. 10): round-1 Delphi themes with statement counts 26 + 29 + 23 + 26 + 14 = 118. This is interim data, not the framework; the closeness to 116 is coincidental.
- Interim level and category names from rounds 2-3 (pp. 11-13).
- The four level description paragraphs (Appendix A and Figure 1).
- Category descriptions in Figure 2, which is an image with no text layer.
- The three requirements for a universal framework (p. 6).

**Licence**
- The only line printed on the pages is "© 2026 Published by Elsevier Ltd." (cover page). No CC licence is printed.
- The PDF's embedded XMP metadata carries `license_ref` http://creativecommons.org/licenses/by-nc-nd/4.0/.
- The register says "CC BY-NC 4.0 (repository record)". The ND difference matters for reuse; please check.
- Every page is watermarked "Journal Pre-proof" and footed "Classification: In-Confidence".

**Defects in the source**
- Key idea 9 is "Understanding AI in Use" in Figure 3 (p. 16) and at Level 1 (p. 27), but "AI in Use" at Level 2, Level 3 and AI++ (pp. 29, 31, 33). I used the Figure 3 name in `parent_path` and noted the variant on the three items.
- The first domain is "AI Concepts" in Section 5.2 and Figures 2-3, "Concepts" in the Appendix A headings, and "Concepts of AI" on p. 18. I used "AI Concepts".
- p. 18 calls two categories "domain".
- Six statements have no final full stop (SAIL26-009, 016, 063, 082, 098, 111). Kept as printed.
- Four bullets hold two statements joined by ";" (002, 007, 060, 061; 060 has a capital "Analyse" after the semicolon). Kept as one item each, with a note.
- Level descriptions differ between Figure 1 and Appendix A (e.g. Level 3).
- Section numbering: two sections are numbered 1.3, and there is no 7.1.
- Text layer: watermark letters interleave with the text. I removed them by parsing line geometry.

**Register confirmation:** "17 experts" is confirmed in the article: 83 invited, 17 completed all three rounds (p. 8; n=17 again on p. 20).

## Verified vs judgement

**Verified**
- All counts above.
- Every verbatim cell matches the PDF text exactly (checker).
- All 116 SAIL statements and the structure were compared with page images.
- AILit pp. 27, 28, 37-39, 42-43 were checked on page images.
- The licence lines and the SAIL XMP licence.

**Judgement or unsure**
- L1 vs L3 for SAIL26.
- The four-part `parent_path` for SAIL26.
- `ksa_source` = "mixed" for AILIT26.
- Reading "Adaptive" as "Adaptable".
- Using only the bold statement for Skills.
- Including Learner Expectations as evidence.
- Putting Knowledge 3.4 in the unlinked file.
- Glosses are my wording (third-person verb first); the SAIL ones stay close to the source because the statements are already single verb-led sentences.

**Files (all in /Users/jira/Downloads/AI for Educator/research/ai-educator/extract/)**
- AILIT26.items.csv
- AILIT26.evidence.csv
- AILIT26.counts.csv
- AILIT26.unlinked-evidence.csv
- SAIL26.items.csv
- SAIL26.evidence.csv (header only)
- SAIL26.counts.csv

Scripts are in /private/tmp/claude-501/s/262724988188/scratchpad/scripts/ (ailsail_bbox.py, ailit26_extract.py, sail26_extract.py). No register, manifest, docs, checker or other source's files were touched.
````

## ค.3 แหล่งที่เก็บข้อความไม่ได้: ISTE24, EDUCAUSE24, TPQIAI, DP24

เวลาที่ได้รับ (UTC): 

````text
All four sources are extracted and the checker passes with 0 errors and 0 LOW cells: 140 items in total (ISTE24 73, EDUCAUSE24 36, TPQIAI 25, DP24 6), no evidence rows.

Files are in `/Users/jira/Downloads/AI for Educator/research/ai-educator/extract/`: `<ID>.items.csv`, `<ID>.evidence.csv` (header only), `<ID>.counts.csv` for each of the four ids. The build script is `/private/tmp/claude-501/s/262724988188/scratchpad/scripts/build_l4_four.py`. Nothing else in the project was touched.

## Checker output (final)
```
id            verb items evid cells exact near low errors
DP24          no       6    0     6     6    0   0      0
EDUCAUSE24    no      36    0    36    36    0   0      0
ISTE24        no      73    0    73    73    0   0      0
TPQIAI        no      25    0    25    25    0   0      0
TOTAL sources 4 | items 140 | evidence 0 | errors 0
```
No LOW cells remain. The LOW lines you expected did not occur: EDUCAUSE24 prints a name for every competency, so no codes were assigned, and the TPQIAI text layer needed no character correction.

## ISTE24 (rule L4; item = indicator, name_orig = printed code such as "2.1.a.")
The file prints no counts at any level; all counts are mine from the printed codes, checked against page images of pp.5-10.

| Section | Standards | Indicators | Per standard | Pages | Occupation |
|---|---|---|---|---|---|
| Educators | 7 | 24 | 3,3,4,4,3,4,3 | 5-6 | 2 |
| Education Leaders | 5 | 23 | 5,5,5,4,4 | 7-8 | 4 |
| Coaches | 7 | 26 | 5,3,4,4,3,3,4 | 9-10 | 3 |

- **Regex counts:** all three sections match the earlier unverified counts.
- **Not extracted:** Students (7 standards / 28 indicators, pp.3-4), recorded as "not extracted: owner ruled it reference"; the 19 standard statements are not stored.
- **Sections row:** stated 4 vs extracted 3, explained. The 4 comes from the four section lines in the Contents (p.2), not from a printed numeral.
- **Group headings:** Educators has two unnumbered headings, "Empowered Professional" (2.1-2.3, p.5) and "Learning Catalyst" (2.4-2.7, p.6). I kept parent_path in your form ("Educators > 2.1 Learner") and put the heading in note and in a counts row.
- **Defects found:**
  - p.7: the text of indicator 3.1.e repeats the statement of standard 3.1 word for word, including the subject "Leaders". It is kept as an item under L5 and flagged in its note.
  - p.6: indicators 2.4.d and 2.5.b begin with "Educators" instead of a verb.
  - p.6: the statement of standard 2.6 cites the "2016 ISTE Standards for Students" in a 2024 edition.
- The content is general educational technology; no indicator mentions AI.

## EDUCAUSE24 (rule L4; item = competency, name_orig = printed name)
The pages print no counts; all counts are mine from the table rows.

| Audience | Areas | Competencies | Outcome rows (not stored) | Occupation |
|---|---|---|---|---|
| Student | 4 | 12 | 12 (2, 4, 3, 3 by area) | core |
| Faculty | 4 | 12 | 12 (3 per area) | 5 |
| Staff | 4 | 12 | 9 (no table for Ethical Considerations) | 1 |

- **Totals:** 36 competencies and 33 outcome rows, both matching the register.
- **Not stored:** the 36 descriptions, the three audience definitions, and the outcome tables.
- **Repeated names:** several names recur across audiences (for example "Hands-On Experience" for all three, "Fundamentals of AI" for Student and Faculty). Each is a separate item with a note.
- **Inconsistencies found:**
  - Student outcomes do not map one to one onto competencies: "Application of AI Tools" has no outcome row (p.6), and "Fact-Checking and AI Hallucination" is an outcome row with no competency (p.7).
  - Faculty p.8: the outcome printed for "Course Design and Development" is about project-based learning.
  - The Defining page labels the areas Technical / Evaluative / Practical / Ethical, while the audience pages use Technical Understanding / Evaluative Skills / Practical Application / Ethical Considerations.
- **L5 flags in notes:** "Hands-On Experience" (three times) and Student "Project-Based Learning" are worded as provision or method rather than ability.
- **Guess, not verified:** Student p.3 "modifying the quality of AI-generated content" may be a typo, since the Faculty page says "evaluate".

## TPQIAI (rule L4; item = element of competence, name_orig = code + Thai name, lang th, occupation core)
The register's 9 units / 25 elements is verified.

| Book | Qualification | Units | Elements (per unit) | Performance criteria (not stored) | Skill / knowledge lines (not stored) |
|---|---|---|---|---|---|
| 7057 | General users | 7001-7003 | 10 (2,4,4) | 49 | 10 / 17 |
| 7058 | Business users | 7004-7006 | 9 (5,2,2) | 25 | 9 / 9 |
| 7059 | Power users | 7007-7009 | 6 (2,2,2) | 32 | 6 / 6 |

- **Stated counts:** units are stated on p.3 of each book: 3 in 7057; 6 or 3 in 7058; 9, 3 or 6 in 7059. The larger numbers are pathways that add the other books' units, explained in counts. Element counts are not stated anywhere.
- **No overlap:** no unit or element code appears in more than one book, so nothing was merged.
- **Text layer:** every element name was compared with page images (functional map p.4 and section 11 of all nine units). The only defect is line breaks inside Thai words; no character was corrected, which is why all 25 are "exact". Each note says so.
- **Shortened name (your call):** element 70061's printed name is 106 characters with its code, over the 90 limit. name_orig keeps the code and the name through "(AI Governance Framework)", an exact prefix; the note explains and name_en translates the full name. The alternative is code only.
- **Key functions:** AIL011/012/013, one per book, are not in parent_path; each has a counts row.
- **ksa_source:** blank. Section 13 of each unit lists skills and knowledge per unit, but elements themselves are not tagged.
- **Skill/knowledge counts:** these come from the text layer and were checked on page images for six of nine units; 7003, 7007 and 7008 were not viewed.
- **Defects found:**
  - 7057 p.12: criterion 2.2 is missing its closing bracket.
  - "Ethic" is printed for "Ethics" in 70034 and elsewhere.
  - 7058: unit 7006 and element 70061 place "(AI Governance Framework)" at different points in otherwise parallel names.

## DP24 (rule L4; item = AI Literacy Practice, name only, occupation unassigned)
- **Practices:** stated 6 (title of Table 2, p.7), extracted 6. Names are as printed in Table 2 (pp.7-8) and are identical in Figure 2 (p.6) and Tables 5-7 (pp.19-22).
- **Not stored, with counts rows:**
  - look-fors: 23 (4,4,4,3,4,4), no stated count
  - practice descriptions: 6
  - Core Values: stated 2 (p.15)
  - Modes of Engagement: stated 3 (p.5)
  - Types of Use: stated 3 (pp.6, 17, 18)
  - practice-by-use application cells in Tables 5-7: 18
- **Inconsistencies found:**
  - pp.8-9: running text calls one practice "communication and expression", without "Digital".
  - Table 1 (p.6) prints the first core value as "Human Judgment"; p.15 prints "Centering Human Judgment".
  - p.17: typo "Problem Solving with A."
- The practices are framed as learner practices with student look-fors, written for education leaders; this is in each note.

## Unsure / for your decision
1. **Glosses of single-sentence sources.** ISTE indicators are one sentence each, so a one-sentence gloss carries the same content. I reworded the closest ones; the longest word run shared with the source is now 5 words for ISTE, EDUCAUSE and DP24. The exception is one 7-word run of technology terms in TPQIAI-004.
2. **Gloss voice.** Glosses start with a third-person verb ("Plans…", "Uses…"). If other sources use the base form, this is a mechanical change.
3. **TPQI glosses.** They summarise the topics of the performance criteria in my own words; no criterion is stored.
4. **ISTE parent_path.** It omits the dot after the standard code ("2.1 Learner", as in your example); the file prints "2.1. Learner". The locator carries the printed form.
````

## ค.4 กลุ่มครู: TAICS24, YOON26, ZOU25, TGAIC25

เวลาที่ได้รับ (UTC): 

````text
All four sources are extracted and the checker reports 0 errors; two results differ from the brief: ZOU25 has 11 competencies (66 evidence rows), not 12 (72), and TGAIC25 prints 8 item wordings, not 5.

Files are in `/Users/jira/Downloads/AI for Educator/research/ai-educator/extract/` as `<ID>.items.csv`, `<ID>.evidence.csv` and `<ID>.counts.csv` for TAICS24, YOON26, ZOU25 and TGAIC25. Scripts are in `/private/tmp/claude-501/s/262724988188/scratchpad/scripts/` (`extract_TAICS24.py`, `extract_YOON26.py`, `extract_ZOU25.py`, `extract_TGAIC25.py`, plus small verification scripts). Nothing outside `extract/` and the scratchpad was touched.

## Checker final lines
```
id            verb items evid cells exact near low errors
TAICS24       yes      6   24    36    34    2   0      0
TGAIC25       yes      5    8    18    18    0   0      0
YOON26        yes     17   51    68     0    1  67      0
ZOU25         yes     11   66    88    85    3   0      0
TOTAL sources 4 | items 39 | evidence 149 | errors 0
```

## TAICS24 (rule L2, a scale)
- **Level:** items are the 6 dimensions, named as in the Appendix headings, e.g. "AI knowledge (AIK)". `desc_orig` is the full "detailed explanation" bullet for each dimension in Section 5.2 (pp. 6678-6680). Evidence is the 24 Appendix statements, with the item code (AIK1 etc.) in the locator.
- **Counts:** items 6 stated / 6 extracted; evidence 24 / 24.
- **Not extracted:** Table 1 (p. 6674) prints 32 statements (27 initial + 5 added); the 8 without a final code were left out under L2. The source says 6 were eliminated and 6 revised or combined, but its mark column is not aligned with the rows, so which is which cannot be told. Counts rows record initial 27, eliminated 6, added 5, each with 0 extracted.
- **Source defects:**
  - The AIA dimension is called "AI assessments" (abstract), "AI assessment" (Appendix) and "AI evaluation" (Conclusions, p. 6681).
  - p. 6673 lists the codes as "AIK, AIP, AIA, AIA, HCE, PEN", with AIE missing.
  - p. 6678 writes "AIKE".
  - p. 6671 labels two research questions RQ1.
  - The PEN definition slips into first person ("expand my knowledge", "outside my institution"); kept as printed.
- **Near cells (2):** the AIA and PEN definitions cross a page break; both checked against the page text and correct. "self-assessment" and "well-being" keep their hyphens at line ends.

## YOON26 (rule L1, competencies)
- **Level:** items are the 17 competencies; `parent_path` is dimension > category. `desc_orig` is blank because no competency definition is printed anywhere (only dimension descriptions, p. 7). Evidence is the 51 behavioural indicators, with the leading "1. / 2. / 3." moved to the locator.
- **Counts:** items 17 / 17; evidence 51 / 51; dimensions 3 / 3 and categories 8 / 8 (held in `parent_path`); career stages 4 stated / 0 extracted.
- **Career stages:** the indicators do not differ by stage. The stages appear only as importance ratings per competency (Table 1, Fig. 2) and post-hoc comparisons (Table 3). Each evidence locator says "same indicator for all four career stages".
- **Codes are matched by order:** the docx has names but no codes, and the article has codes but no names. I assigned 1.A.1 … 3.B.2 by row order. The structure counts agree, and p. 13 names four codes in words (2.A.1 curriculum reconstruction, 2.A.2 personalised learning design, 2.A.3 assessment planning, 2.B.2 technical problem-solving) that fit. The other 13 rest on order alone.
- **LOW cells (67, plus 1 near):** all are names or indicators that exist only in `Table_1.docx`. Verdict: correct. They were sliced by script from `word/document.xml` and all 68 cells were found as exact substrings in two independent text conversions (`textutil` and the earlier `YOON26-supp.txt`). The docx has no tracked changes.
- **Source defects:**
  - In the docx Table A3, the three indicators under "AI–Digital-Based Instructional Reflection Competency" (3.A.1) are word-for-word those of "AI–Digital Privacy Protection Competency" (3.B.1). So there are 51 rows but 48 distinct wordings, and 3.A.1 has no reflection-specific indicator. Extracted as printed and flagged in `note`; the 3.A.1 gloss says so.
  - Article Table 2 (p. 10) prints code 2.A.2.3 twice and never 2.A.2.2.
  - The text (p. 8) says Round 1 had 47 items, 3 deleted, 7 added. Table 2 shows 46 in Round 1 (43 kept + 3 deleted) and 8 rows marked "Added". p. 7 speaks of "51 initial" statements.
  - The abstract and p. 13 say all indicators reached CVR ≥ 0.75, but 11 of 51 have Round-2 CVR below 0.75 in Table 2. All three indicators of 2.B.2 are among them (0.41, 0.50, 0.36). These are listed per item in `note`.
  - p. 12 says "nine" competencies differ significantly but lists ten in the text; Table 3 has nine.

## ZOU25 (rule L3, proficiency levels)
- **Level:** items are the competencies, with `parent_path` the area name as in the table captions. Evidence is each level descriptor; the locator gives table, page, row and level (A1–C2).
- **Counts:** items 12 stated (abstract p. 1, p. 11, p. 14) / 11 extracted; evidence has no printed total / 66 extracted (11 × 6, every table cell); areas 4 / 4; levels 6 / 6.
- **Why 11, not 12:** Fig. 4 (p. 5), the numbered headings 1.1–1.4, 2.1–2.2, 3.1–3.2, 4.1–4.3, and Tables 1–4 (4 + 2 + 2 + 3 rows) all give 11. The per-area statements agree ("four competencies", "two focal competencies" twice). No twelfth is listed anywhere.
- **Possible missing twelfth (a guess):** the closing paragraph on p. 11 names "Learners' digital competence development" alongside the Area 4 competencies. It has no heading, description or table row, so it was not extracted.
- **`desc_orig` choice, please confirm:** the source gives no short definition, so I took the whole explanatory text under each numbered heading, with paragraphs joined by a space. Lengths run from 561 to 3,164 characters. The six assessment strategies in 3.1 and the four sub-topics in 3.2 stay inside `desc_orig` rather than becoming evidence rows.
- **Not extracted:** the "six foundational elements" (Technological Knowledge, AI Literacy, Pedagogical Knowledge, Transversal Competence, Content Knowledge, Digital Competence; p. 6, Fig. 4). They are presented as supporting knowledge bases, are not counted among the competencies and have no descriptors. Recorded in counts as 6 stated / 0 extracted for the owner to decide. The Section 5 training-programme list is also not a competency list.
- **Source defects:**
  - Area 2 is "AI-assisted" in the heading, Fig. 4 and Table 2 but "AI-enhanced" on pp. 5, 6 and 14.
  - Area 3 is "AI-enhanced" in the heading, Fig. 4 and Table 3 but "AI-augmented" on pp. 5, 6 and 14.
  - Area 1 is "GAI-powered" in most places but "AI-powered" on p. 14.
  - Fig. 4 uses US spelling ("personalization", "Analyzing").
  - p. 11 says training covers "the three key areas" although there are four.
  - Areas 4.2 and 4.3 and several descriptors are specific to language teaching.
- **Near cells (3):** the descriptions of 1.4, 2.2 and 3.2 cross page or column breaks; all checked and correct.
- **Method note:** all four tables are printed rotated. Cells were rebuilt from `pdftotext -bbox-layout` blocks (one block per cell) and spot-checked against the layout text.

## TGAIC25 (rule L2, a scale; only printed statements)
- **Level:** items are the 5 dimensions, with name and `desc_orig` taken from Table 1 (p. 23371). `occupation` is "6;2".
- **Counts:** items 5 / 5; evidence 36 stated (Table 4: TP 5, PC 7, PS 8, GPD 8, REA 8) / 8 extracted; initial items 45 / 0; field-test items 38 / 0.
- **The 8 printed wordings:** 5 example items in Table 1, one per dimension, plus 3 statements quoted in Section 4.4 (p. 23373). S30 and S31 were kept in GPD; S22 was moved from PS to REA. Evidence per dimension: TP 1, PC 1, PS 1, GPD 3, REA 2.
- **Searched the whole file:** Tables 3 and 5 and Fig. 1 give codes only. The Appendix is Table 9, a review of other frameworks. No supplementary file is named.
- **Not extracted:** the pre-revision double-barrelled item quoted on p. 23372, which the authors split into three.
- **Unsure:** Table 1 is introduced alongside the initial 45-item instrument, so the article does not confirm that each example item survived into the final 36.
- **Inference on codes:** S22, S30 and S31 fit the 38-item field-test numbering, not the S1–S36 numbering of Tables 3 and 5. This follows from the dimension sizes in Table 4 and is noted in each locator.
- **Source defects:**
  - Fig. 1 (p. 23376) shows 7 items on GPD and 9 on REA; Table 4 on the same page says 8 and 8.
  - Alphas in the text (p. 23374: .90, .97, .97, .97, .95) differ from Table 4 (.90, .95, .95, .96, .94).
  - The discrimination index and item-total ranges in the text (1.67–2.37; 0.63–0.93) differ from Table 3 (1.26–1.75; 0.56–0.84).
  - The PS name varies: "preparing students best practice of GenAI" (pp. 23367, 23371) against "with effective practices" (abstract, Table 1).
  - The TP definition reads "awarding and selecting", possibly meant "being aware of"; kept as printed.
  - p. 23377 gives the AVE threshold as "0.05".
- **Checker:** all 18 cells exact.

## Across all four
- `ksa_source` and `ksa` are blank everywhere; none of the sources tags K, S or A. YOON26's Bloom-style dimension names are not K/S/A tags.
- `gloss_en` is one sentence starting with a verb; `gloss_by` is "claude-fable-5-2 (in session)"; `name_en` equals `name_orig`.
- The checker cannot detect a wrong hyphen, because it strips hyphens before comparing. I checked line-end hyphens by hand: true compounds were kept (self-assessment, well-being, GenAI-empowered, and the soft-hyphen-marked ones in ZOU25) and syllable breaks were removed.
````

## ค.5 กลุ่มอุดมศึกษา: GAICSTR25, UZHETH25, TEDU-AIL26, AILLF26

เวลาที่ได้รับ (UTC): 2026-12-15T13:44:21.715Z

````text
All four sources are extracted and the checker reports 0 errors: 32 items, 200 evidence rows, plus 3 unlinked rows for AILLF26 Table 9.

Files are in `/Users/jira/Downloads/AI for Educator/research/ai-educator/extract/`: `<ID>.items.csv`, `<ID>.evidence.csv`, `<ID>.counts.csv` for each source, and `AILLF26.unlinked-evidence.csv`. Scripts are in `/private/tmp/claude-501/s/262724988188/scratchpad/scripts/` (`g4_lib.py`, `g4_gaicstr25.py`, `g4_uzheth25.py`, `g4_tedu.py`, `g4_aillf26.py`). No registry, docs, checker or other source's files were touched.

Verbatim cells were sliced from pdftotext output by script, except the 12 Figure 2 bullets in AILLF26, which I typed from the rendered image.

## Checker final summary
```
id            verb items evid cells exact near low errors
AILLF26       yes     12   27    51    35    0  16      0
GAICSTR25     yes      9   35    53    52    1   0      0
TEDU-AIL26    yes      3   26    32    31    1   0      0
UZHETH25      yes      8  112   120   114    5   1      0
TOTAL sources 4 | items 32 | evidence 200 | errors 0
```

## GAICSTR25 (occupation 5)
**Structure (verified):** 4 domains, 9 dimensions, 35 first-person statements, all printed on pp.775-776 (PDF pp.7-8).

**Level:** L2. Items are the 9 dimensions, parent_path is the domain, evidence is the 35 final-scale statements.

| Level | Stated | Extracted |
|---|---|---|
| items (dimensions) | 9 (p.774) | 9 |
| evidence (statements) | 35 (p.774; Table 3 title p.786) | 35 (4,3,4,4,4,4,4,4,4) |
| domains | 4 (p.772) | 4, as parent_path |
| statements removed in development | none reported | 0 |

- **No mismatches.** The source gives no initial item-bank size and all 35 statements appear in the CFA table (Table 3), so nothing was dropped.
- **name_orig** comes from the framework statement on p.772; scale-heading variants are in `note`.
- **desc_orig** is the defining sentences on pp.772-773, with citations kept.
- **ksa_source** is blank; the source does not tag K/S/A.
- **Not extracted:** the UNESCO and Chiu et al. dimensions reviewed on p.771, which are other authors' frameworks.

**Source defects:**
- p.773: the GSI definition slips into first person ("interactivity of my teaching methods").
- p.773: "Moroever".
- p.776: the scale heading reads "GenAI data analysis (GDA)", against "GenAI for Data Analysis" on pp.772-773.
- p.785: "GenAI and its knowledge (GAG)" is a wrong abbreviation for GKG.
- p.775: GAS statement 2 writes "Gen-AI".
- Tables 1-4 list the dimensions in a different order from the scale (GAS, GSI, GLD; GDA before GRD).
- Statement labels (AIK1 and so on) are not printed beside the statements. My locators assign them by listing order, which is an assumption.

**Not exact (near 0.97, confirmed):** GAICSTR25-003 desc_orig runs across the page break 772/773.

## UZHETH25 (occupation 5)
**Structure (verified on page images):** 3 areas, 8 sub-competences, each a table of 3 rows (Knowledge, Skills, Attitude) by 3 levels (Acquire, Deepen, Create). That is 72 cells, all filled, not the 24 the register describes.

**Level:** L3, first case. The cells have no names of their own, so items are the 8 sub-competences and evidence is one row per sentence in each cell. The source separates statements inside a cell with full stops, not bullets.

- **K/S/A tagging:** the source tags it itself. Items have ksa_source = mixed; each evidence row has ksa = K, S or A from its row label. The level is in the locator.
- **desc_orig is blank** for all 8, because no sub-competence definition is printed. The area "Objective" paragraph is copied verbatim into each item's `note`, not into evidence. Say if you want it as desc_orig or evidence instead.

| Level | Stated | Extracted |
|---|---|---|
| items (sub-competences) | none printed (8 listed, p.4) | 8 |
| evidence (sentences) | none printed | 112 (Acquire 35, Deepen 41, Create 36; K 34, S 39, A 39) |
| areas | none printed | 3, as parent_path |
| levels | 3 (p.2) | 3 |
| cells | none printed | 72 |

**Checks and defects:**
- Cells were rebuilt from word coordinates (`pdftotext -bbox`), because six cells continue across page breaks. A word-multiset comparison against the raw-mode text showed no lost or added words.
- **Defect:** the C-1 heading (p.7) carries footnote marker "2", but no footnote 2 exists in the document.
- The row label "Knowledge" is wrapped as "Knowle/dge" in the PDF (layout only).

**LOW (confirmed correct):** UZHETH25-001-e11 "Design of AI-based solutions for specific challenges." (0.67) is split across pages 4/5.

**Near (0.80-0.92, all page-break cells, confirmed on page images):** 001-e07, 001-e09, 003-e03, 003-e05, 005-e08.

## TEDU-AIL26 (occupation 5)
**Structure (verified, pp.05-06):** section 4.2 announces "three core competencies", each with a heading and prose. Competency III is divided into two numbered sub-sections, 4.2.1 AI evaluation and 4.2.2 AI ethics.

**Level:** items are the 3 core competencies as instructed. name_orig is the heading without the roman numeral: "Foundational knowledge of AI", "AI Application or AI-enhanced teaching", "Evaluation & AI ethics". desc_orig is the opening defining sentence, or for III the whole three-sentence intro paragraph.

| Level | Stated | Extracted |
|---|---|---|
| items | 3 (p.05) | 3 |
| evidence | none printed | 26 |
| areas inside competency III | 2 (p.06) | 0 as items; used as evidence groups |

**Evidence taken:**
- **(I): 9.** The comma list after "Topics to be covered may involve, but not limited to:", split at commas outside parentheses.
- **(II): 4.** The 3 bullets (Content generation, Teacher support, Students' support) and prompt engineering, as the naming sentence plus the "Prompting refers to…" sentence in one row.
- **(III): 13.**
  - 4.2.1 gives 5: sentence 1, three named AI limitations (hallucination, context insensitivity, role of training dataset), and sentence 3.
  - 4.2.2 gives 8: the defining sentence and 7 core topics.

**Left out, listed in notes and counts:**
- (I) second paragraph (advanced literacy, mathematics and statistics).
- (II) three "should" sentences on p.06: prompting needs experimentation; tool selection should be pedagogically driven; a reflective stance toward AI tools.
- Section 4.5, the teaching methods per competency.
- Section 4.1, the three AI readiness dimensions.
- Section 3 and Table 1, other authors' frameworks.

**Judgment calls:**
- **4.2.1 and 4.2.2 could be items.** The source calls AI ethics "This competency", so under L1 they qualify. I kept 3 items as instructed and flagged it in the note and counts.
- **Prompt engineering and the 4.2.1 sentences are borderline.** I included prompt engineering because it is named "a key skill" and defined. The two full sentences of 4.2.1 are included as the definition of the named area. Both are easy to drop.
- **The ethics topic count is a reading.** I split "privacy, data protection" into two and kept "AI's impact on agency, autonomy, and well-being" as one, giving 7. Other readings give 6 or 9.

**Source defects:**
- p.05: a stray "•" inside the topic sentence before "The history and evolution of AI".
- p.05: the Teacher support bullet repeats "automated grading" and has "lessen plan".
- p.06: "for and historically marginalized…" has words missing.
- p.06: "DAL-E".
- The competency names differ between the announcing sentence, the headings and section 4.5 ("AI Foundation", "AI use and applications", "AI Evaluation and Ethics").

**Not exact (near 0.97, confirmed):** TEDU-AIL26-002-e04 runs across the page break 05/06.

## AILLF26 (occupation 4)
**Structure (verified, all of section 5 and section 6 read):**
- 4 AI literacy dimensions, a numbered list with definitions (pp.19-20).
- 4 leadership domains, sections 5.3.1-5.3.4 (pp.20-21).
- 4 "operational competencies" under Decision-Making only (p.20).

No other domain names competencies:
- Ethical Governance lists five "operational areas" in one sentence.
- Policy Development lists seven governance-mechanism topics.
- Innovation lists six inclusions.

These are kept as whole-sentence evidence rows, not items.

**Items: 12**, in source order. parent_path is "AI literacy capability model (four AI literacy dimensions)", "Leadership Capability Domains", or "Leadership Capability Domains > Decision-Making > operational competencies".

| Level | Stated | Extracted |
|---|---|---|
| items | no total printed | 12 |
| AI literacy dimensions | 4 (p.18) | 4 |
| leadership domains | 4 (pp.18, 20) | 4 |
| operational competencies | 4 (p.20) | 4 |
| evidence | none printed | 27 (15 from text, 12 Figure 2 bullets) |
| unlinked evidence (Table 9) | none printed | 3 |
| Table 8 stages | none printed (numbered 1-5) | 0 — describes institutions |
| guiding principles | 5 (p.19) | 0 — design principles of the framework |
| section 6.3 recommendations | none printed (numbered 1-8) | 0 — addressed to institutions |

The only stated-versus-extracted mismatch across all four sources is the 5 guiding principles, explained in counts.

**Points needing your decision:**
- **Operational competencies share one defining sentence.** The source prints a single sentence for all four ("Together, these capabilities enable leaders to interpret…, identify…, combine…, and communicate…"). desc_orig repeats it in full for each. The matching clause is recorded in `note` as inferred from parallel order, not stated by the source.
- **Leadership domains are institutional functions.** The source says so on p.17 ("the four leadership domains describe the institutional functions…"), and Innovation is defined as "institutional capacity". I extracted them as asked, with an L5 note on items 005, 006, 011 and 012 for the owner.
- **Figure 2 bullets are included as evidence.** Each domain box has 3 bullets that exist only inside the raster image (p.18). I read them from a 220-dpi render and flagged them in the locators. Drop them if image text should not count.
- **Table 9 is 3 rows, one per role tier** (Operational, Middle, Senior Leaders). text_orig is the "Primary AI Responsibilities" cell, rebuilt from word coordinates. The locator carries the tier, example roles and the operational/strategic focus values. Each cell holds 4, 4 and 5 comma-separated responsibilities (13 in total); I did not split them.

**Evidence rules applied:**
- The p.17 contrast paragraph is taken as clauses, one per item it names.
- Sentences reporting survey or interview findings are not taken.
- Technical Understanding and the four operational competencies have no evidence rows.

**Not extracted:**
- Table 6 "Framework Refinement" column (provenance).
- The "institutional culture" outer layer of Figure 2 (Values, Leadership, Collaboration, Inclusion, Continuous Learning).
- Table 7, Table 8, the five guiding principles, and the eight recommendations in section 6.3.

**Source defects:**
- p.21: "AI supported processes" has no hyphen.
- The operational competencies are named only in lower case inside a sentence and never individually defined.
- Figure 2 calls AI literacy "(Central Competency)", while the text calls it a capability.

**LOW (16, all confirmed correct):**
- AILLF26-007 to 010 desc_orig (0.67): the shared sentence runs across the page break 20/21 and has real line-end hyphens in "AI-generated" and "AI-informed", which the checker's de-hyphenation strips.
- The 12 Figure 2 bullets (0.00): 005-e04 to e06, 006-e03 to e05, 011-e05 to e07, 012-e04 to e06. They are image text, absent from the text layer.

## Unsure / guesses
- **Hyphen repair** was done by rule: drop a line-end hyphen if the joined word occurs elsewhere in the document, keep it if the hyphenated form occurs inline. I reviewed every decision inside the extracted cells. Two words had no second occurrence and were dropped by judgment: "presentation" and "analytical" in GAICSTR25.
- **UZHETH25 page numbers:** for cells that span two pages, the locator gives the cell's page range, not the page of each sentence.
- **Figure 2 wording** was read by eye from the render. "Enables responsible, central AI adoption" is what the image shows; I could not cross-check it against any text layer.
````

## ค.6 กลุ่มผู้บริหาร: GHAMRAWI25, DEMATTHEWS26, IJEM26

เวลาที่ได้รับ (UTC): 2026-12-15T13:46:44.988Z

````text
All three sources are extracted and the checker passes with 0 errors; one LOW cell remains and I confirmed it against the page image.

```
id            verb items evid cells exact near low errors
DEMATTHEWS26  yes     29   28    57    57    0   0      0
GHAMRAWI25    yes     25   51   101    99    2   0      0
IJEM26        yes      7   55    69    63    5   1      0
TOTAL sources 3 | items 61 | evidence 134 | errors 0
```

Files are in `/Users/jira/Downloads/AI for Educator/research/ai-educator/extract/`: `<ID>.items.csv`, `.evidence.csv`, `.counts.csv` and `.unlinked-evidence.csv` for each source. The unlinked-evidence files for GHAMRAWI25 and IJEM26 were not asked for; delete them if unwanted. The checker does not read unlinked files, so I ran its matching functions over them separately. Build scripts are in `/private/tmp/claude-501/s/262724988188/scratchpad/scripts/b4/` (`lib.py`, `gh.py`, `dm.py`, `ij.py`).

Every verbatim cell was sliced from the PDF text layer by script. Repairs were limited to line wraps, ligature glyphs, joins across page or column breaks, and two garbled author names in IJEM26. No source tags K/S/A, so `ksa_source` and `ksa` are blank throughout; occupation is 4 and `name_en` equals `name_orig` for every item.

## GHAMRAWI25

**Structure (verified on pp.6, 10, 11).** Table 3 prints 21 themes in 5 categories. Table 4 maps 5 roles to 5 themes each. Each "<Role> role" section (pp.10-11) has one sentence per mapped theme.

**Level taken.** L1 with L5: 25 items, one per theme-role pairing as Table 4 prints them, with parent_path = role.

**Counts.**
| Level | Stated | Extracted |
|---|---|---|
| Roles | 5 (p.1, p.9) | 5 |
| Items | none printed | 25 |
| Unique themes | none printed | 23 |
| Evidence | none | 51 |
| Unlinked evidence (Table 4 role statements) | — | 5 |

- **Duplicates:** "Participation in virtual communities of practice" appears under Cultivator and Connector; "Engaging stakeholders early" under Champion and Connector. Both rows are kept and cross-referenced in note.
- **Themes only in Table 4:** Championing GAI benefits, Cultivating experimentation and exploration, and Facilitating partnerships are not in Table 3 and have no Findings subsection.
- **Not extracted:** "Lack of technical expertise" is in Table 3 but not mapped in Table 4; it is recorded in counts.

**Decisions for you to confirm.**
- **desc_orig:** I used the sentence in the role's own section that describes the theme in that role. It exists for all 25 pairings and differs between the two roles of a duplicated theme. The alternative was the theme's Findings description, which is missing for 3 themes and identical for duplicates.
- **Shared sentence:** items 009 and 010 share one source sentence that covers both themes.
- **Joined sentences:** item 012 (p.10 to p.11 across Table 4) and item 019 (across columns) were each joined from two parts.
- **Evidence:** authorial sentences from each theme's Findings subsection, with no interview quotes. For duplicated themes the evidence sits on the first item only (015 and 019), not copied to 024 and 025.
- **Left out:** one sentence on p.7 ("This strategic alignment … supportive of our initiatives.") is set as authorial text but speaks in the participant's voice.

**Marked "not competency-like" (7).** Each note says the role paragraph restates the theme as a leader action.
- From Table 3 "Challenges": 005 Ethical concerns, 007 Integration with existing systems, 010 Resistance to change.
- From Table 3 "Opportunities": 012 Professional development, 013 Mentorship and peer networks, 018 Continuous feedback, 023 Institutional support and policies.
- The four Opportunities flags may be over-cautious; that is my judgement, not something the source says.

**Looked like a list but not extracted.** Table 3 as such (superseded by Table 4), the interview schedule in Table 2, and the alternative role names on p.9 ("Initiator/Change Agent for Catalyst", and so on).

**Source defects.**
- p.8: the Challenges introduction names five themes including "data privacy concerns"; Table 3 and the subsections have four.
- Table 3/4 "Ethical concerns" is headed "Ethical considerations" on p.8.
- Spelling differs between tables: Table 3 prints "small scale trials", "Starting Small and Scaling Up" and "Engaging stake holders early".
- Table 3 prints 91.5% for 11 of 12 and 66.6% for 8 of 12.
- p.7: a full stop is missing ("…GAI technologies As a result"), and a quote reads "GAIning buy-in".
- p.4 gives the interview length twice ("approximately 35 min" and "39 min and 45 s").
- The F values in notes were matched to themes by row order, because Table 3's number cells are not ruled per theme.
- Registry mismatch: the PDF prints "PUBLISHED 30 May 2025"; sources.csv says 30 June 2025. I did not edit sources.csv.

**Non-exact cells.** GHAMRAWI25-012 desc_orig (0.90) and GHAMRAWI25-008-e03 (0.93) both cross a page break; the wording is correct.

## DEMATTHEWS26

**Structure (verified, Table 1 cells cropped column by column).** Table 1 (pp.7-8) gives, for each of 6 domains, a brief description and a semicolon-separated list of sub-practices. Each domain section in the body also ends with a bulleted list of the same practices in fuller wording.

**Level taken.** L1: items are the sub-practices, parent_path = domain as printed in Table 1 (for example "D1 Ethical AI Use").

**Counts.** The article states 6 domains and prints no total of sub-practices (searched).
| | D1 | D2 | D3 | D4 | D5 | D6 | Total |
|---|---|---|---|---|---|---|---|
| Table 1 | 6 | 5 | 4 | 5 | 4 | 4 | 28 |
| Body lists | 7 | 5 | 4 | 5 | 4 | 4 | 29 |

- **Items: 29.** These are the 28 Table 1 entries plus item 003, "Confer with district IT about acceptable use policies", which is printed only in the Domain 1 body list (p.6). I kept it under L5 and flagged it for you to rule; it is a practice, so it is not marked "not competency-like".
- **Evidence: 28.** One row per Table 1 item, holding the matching body bullet.
- **Unlinked evidence: 6.** The Table 1 "Brief description" of each domain.
- **Table 2:** counts row added, extracted 0.

**Decisions for you to confirm.**
- **name_orig** is the Table 1 wording, with the lowercase initials it prints and without the separating semicolons or final full stop. The body wording is in evidence e01.
- **desc_orig** is blank, because Table 1 gives no description per sub-practice.
- **Wording differences** between Table 1 and the body are in the notes of 11 items. Examples: 029 body adds "and data privacy standards"; 014 body adds "Regularly … algorithmic bias"; 012 "new" versus "emerging innovations".
- **Narrative paragraphs** were not mined for evidence, because their sentences are not attributable to a single sub-practice.

**Looked like a list but not extracted.** Table 2's "Relevant sub-practices" column rewords the practices and adds some with no Table 1 counterpart, such as "Embed AI strategically in SIP cycles" and "co-set AI norms with stakeholders". The five practitioner-review questions on p.5 were also left out.

**Source defects.**
- The Domain 1 list has 7 bullets against 6 in Table 1, and is split around Table 1 (bullets 6-7 are on p.8).
- Table 1, D3 brief description reads "safeguarding relationships, privacy, and bias".
- p.4: "both a technical process socio-organizational process" has words missing.

**Non-exact cells.** None in the checker. DEMATTHEWS26-u005 (unlinked, 0.93) crosses the Table 1 page break and is correct.

## IJEM26

**Structure (verified on pp.127, 128, 131-133).** The seven dimensions are named four different ways: in Table 2's "Theme" column, in the "Emerging dimensions" headings (1)-(7), in the list under "Framework structure and dimensions" (pp.131-132), and in Figure 2, which is an image with no text layer.

**Level taken.** L1: 7 items from the framework list, because that is where the dimensions are assigned to levels and defined. parent_path is Individual level (3), Organizational level (3) or Systemic level (1). desc_orig is the full list entry.

**Counts.**
| Level | Stated | Extracted |
|---|---|---|
| Dimensions (items) | 7 (pp.124, 126, 131) | 7 |
| Levels | 3 | 3 |
| Evidence | none | 55 |
| Unlinked evidence | — | 4 |

- **Evidence:** 14 Table 2 cells ("Description" and "Key focus" for each dimension; "Representative studies" holds only citations and was skipped), plus 41 sentences from each dimension's own subsection.
- **Sentence selection is my judgement:** I took sentences that say what the dimension consists of or what leaders, schools or systems do or need, and skipped those that only report gaps or the state of the literature.
- **Name correspondence is inferred:** the link between the three sets of names is evident from the wording, but the article prints no mapping. This is noted on every item.
- **Unlinked evidence:** the sentence defining the three levels and the three lead-in lines.

**Is every dimension a capacity of a person? No.**
- **Person capacities:** 001 AI literacy and data competence, 002 Ethical and responsible leadership, 003 Human-AI leadership symbiosis.
- **Marked "not competency-like":**
  - 005 Continuous professional development — the source calls it "a key condition"; it is training provided to leaders.
  - 006 Organizational readiness and culture — Table 2: "School-level conditions enabling AI adoption".
  - 007 Policy and governance for AI leadership — Table 2: "System-level conditions shaping AI integration".
- **Marked "borderline:" (not the L5 prefix):** 004 Decision-making and administration is defined as the function of AI as a decision-support tool, though the text does describe leaders using it.
- The glosses for 005-007 are phrased as the leader's part in the condition, and the notes say so.

**Source defects.**
- Dimension names are inconsistent across the four places. Example: "Policy, governance, and AI ecosystem" / "Policy and governance in AI-driven educational ecosystems" / "Policy and governance for AI leadership".
- p.125 text says the search identified 93 studies; Figure 1 says n = 92 (92 − 29 duplicates = 63).
- p.132 "Polat et al.., 2025"; p.133 a missing separator in "Adewale and Ndwandwe, 2025 Wollscheid et al., 2024".
- The text layer uses a Greek capital Tau for "T" in three words; none are in my cells.

**Remaining LOW and near cells, all confirmed correct.**
- **IJEM26-004-e07 (LOW, 0.79) and IJEM26-004-e04 (0.89):** the citation "Göçen and Döğer" is garbled in the text layer ("G€oçen and D€o�ger"). I restored it from the page; p.128 viewed.
- **IJEM26-006-e03 (0.92) and IJEM26-007-e07 (0.87):** "Holmström" is garbled the same way and restored; p.131 viewed.
- **IJEM26-002-e04 (0.96) and IJEM26-007-e05 (0.89):** each crosses a page break.

## Unsure, for your ruling
1. GHAMRAWI25: desc_orig as the role-paragraph sentence rather than the Findings description, and evidence not duplicated onto the second pairing.
2. GHAMRAWI25: whether the four "Opportunities" themes should carry the not-competency-like flag.
3. DEMATTHEWS26: Table 1 wording as name_orig (body wording as evidence) rather than the reverse, and whether item 003 stays.
4. IJEM26: the evidence sentence selection, and treating 004 as borderline rather than flagged.
````

## ค.7 กลุ่ม UNESCO: UNESCO-T, UNESCO-S, UNESCO-CS22

เวลาที่ได้รับ (UTC): 2026-12-15T13:47:05.274Z

````text
All three sources are extracted and the checker passes with 0 errors; one LOW cell remains, which I opened and confirmed correct.

Checker summary (final run, `--only UNESCO-T,UNESCO-S,UNESCO-CS22 --show 40`, exit 0):
```
  LOW UNESCO-CS22 UNESCO-CS22-013-e17 text_orig 0.71: ensuring the robustness of AI models to cybersecurity attacks
id            verb items evid cells exact near low errors
UNESCO-CS22   yes     19  182   220   216    3   1      0
UNESCO-S      yes     12   36    60    38   22   0      0
UNESCO-T      yes     15  117   147   147    0   0      0
TOTAL sources 3 | items 46 | evidence 335 | errors 0
```

Files are in `/Users/jira/Downloads/AI for Educator/research/ai-educator/extract/`: `<ID>.items.csv`, `<ID>.evidence.csv`, `<ID>.counts.csv` for UNESCO-T, UNESCO-S and UNESCO-CS22. Scripts are in `/private/tmp/claude-501/s/262724988188/scratchpad/scripts/unesco/`, working text in `/private/tmp/claude-501/s/262724988188/scratchpad/txt2/`. Nothing else in the project was edited.

## Decisions for you (each can be flipped)
- **Block names (UNESCO-T, UNESCO-S):** `name_orig` is the heading printed in the specification table, where `desc_orig` comes from. Table 1 prints a different name for 3 teacher blocks and 2 student blocks; the Table 1 name is in `note`. The Table 1 names are the ones usually cited, so say if you want those instead.
- **UNESCO-S has no learning objectives.** Its tables have columns for curricular goals, suggested pedagogical methods and learning environments only; p.27 leaves learning objectives to curriculum agencies. Evidence is curricular goals only.
- **UNESCO-CS22 evidence is the "Demonstration of:" bullets only.** Each level also prints "Examples" bullets (persona illustrations); I left them out as the counterpart of the contextual activities.
- **UNESCO-CS22 attitudes have no evidence rows.** They have no proficiency levels; their 15 "Description" bullets sit inside `desc_orig`. They could become evidence rows if you want them for K/S/A drafting.
- **UNESCO-CS22 item order follows the pages:** attitudes are 001–005 (pp.19–21), competencies 006–019 (pp.22–43).
- **UNESCO-CS22 `desc_orig` is the "Description" block** ("X is about:" plus its bullets, bullet marks kept). Figure #2 (p.18) also prints a one-line definition per competency; that is in `note`.
- **`ksa_source` is blank everywhere except "A" for the 5 attitudes.** CS22 footnote 79 (p.75) says the framework "merges skills and knowledge", which could justify "mixed" for the 14 competencies; I did not apply it because it is not a per-item tag.

## UNESCO-T
- **Level:** L3, second sentence. Each of the 15 blocks is separately named, so each is an item; `parent_path` is aspect > progression level; occupation 2.
- **Order:** as the specification prints them (Tables 2–4, pp.28–42), all five Acquire blocks, then Deepen, then Create.
- **Locators** give the printed page and the PDF page (printed = PDF + 1).

| Level | Stated | Extracted |
|---|---|---|
| aspects | 5 (p.21, Table 1 p.22) | 5 |
| progression levels | 3 (p.21) | 3 |
| items | 15 (pp.21, 22, 28) | 15 |
| evidence | none printed | 117 (57 curricular goals + 60 learning objectives) |

No mismatches.

**Not extracted:**
- 53 contextual activities (fourth column), by instruction; counted by bold titles.
- Section 3.3.1–3.3.3 (pp.25–27): 15 numbered statements, a second wording of the same 15 blocks without names. Noted on each item.
- Aspect descriptions (3.2.1–3.2.5), the six key principles of Chapter 2, and Table 5 (p.50, an assessment example): not competency items.

**Source defects:**
- Table 1 (p.22) and the specification disagree on three names:

| Block | Table 1 | Specification |
|---|---|---|
| 5.1 | AI enabling lifelong professional learning | Enabling lifelong professional learning (p.32) |
| 4.3 | AI-enhanced pedagogical transformation | AI-enhanced pedagogical innovation (p.41) |
| 5.3 | AI to support professional transformation | AI to support professional development (p.42) |

- The code LO3.2.3 is printed on two different objectives (p.35); both are extracted and the locator says which occurrence.
- Wording slips kept verbatim: "in in the classroom" (CG4.1.1, p.31); "as well critical thinking" (4.2 description, p.36); "high-stake examinations" (LO4.2.3, p.36); "simulate teachers to learn" (CG3.3.3, p.40); "simulating examples" (CG5.3.1, p.42).
- Uneven block sizes: 3 curricular goals in 2.2, 1.3 and 2.3 (4 elsewhere); learning objectives range from 3 to 6.

## UNESCO-S
- **Level:** L3, second sentence. 12 named blocks; `parent_path` is aspect > level; occupation core.
- **Locators:** printed = PDF + 1; blocks and goals that run over a page break carry both pages.

| Level | Stated | Extracted |
|---|---|---|
| aspects | 4 (p.18) | 4 |
| progression levels | 3 (p.18) | 3 |
| items | 12 (pp.18, 19) | 12 |
| evidence | none printed | 36 curricular goals (4 in 4.1.3, 2 in 4.2.4, 3 in each other block) |

No mismatches.

**Not extracted:**
- 39 pedagogical-method bullets and 44 learning-environment bullets (counted by bullet marks in the text layer).
- Chapter 3 section 3.3 (pp.22–26): a second, differently worded description of all 12 blocks. Noted on each item.
- p.72: 12 assessment-form names keyed 1.1–4.3 (for example "Conflict-based opinion taking"), and Table 5 (p.73 onward, example assessment tasks): assessment material, not competencies.

**Source defects:**
- Three names for one block: Table 1 (p.19) "Citizenship in the era of AI", section 3.3 (p.22) "Citizenship in the AI era", specification (p.45) "AI society citizenship".
- Table 1 prints "Iteration and feedback loops"; the specification (p.50) prints "Iteration and feedback".
- The 4.2.1 description (pp.37–38) is garbled: "decisions on that affect humanity" and "the illusive claims on about the use of outputs and as well as predictions". Kept verbatim; the p.22 version is clean.
- The 4.1.2 description (pp.31–32) lists five ethical principles, while CG4.1.2.2 on the same page and the p.23–24 version list six (sustainability separate).
- Other slips kept verbatim: "Student should be able" (p.47); "They are also be expected" (p.51); "Enable students’ to gain" and "or prioritizing safety first, or and inclusive access" (CG4.3.1.1, pp.45–46).
- CG4.2.3.3 (p.42) carries footnote markers 2–7; I left the superscripts out of `text_orig`.

## UNESCO-CS22
- **Level:** L1 for the 14 competencies, with level bullets as evidence per L3 first sentence; the 5 attitudes are kept under L5 with `parent_path` "Attitudes" and `ksa_source` A; occupation 1.
- **Level names** are those printed in the framework section: Basic Level, Intermediate Level, Advanced Level, plus the heading "AI-Specific" (named in the locator).
- **Locators:** printed = PDF − 3.

| Level | Stated | Extracted |
|---|---|---|
| competency domains | 3 (pp.8, 16) | 3 |
| attitudes | 5 (pp.8, 16, 19) | 5 |
| proficiency levels | 3 (p.16) | 3, plus "AI-Specific" under every competency |
| competencies | none printed | 14 (4 + 6 + 4; same 14 names in Figure #2) |
| items | none printed | 19 |
| evidence | none printed | 182 (Basic 33, Intermediate 41, Advanced 58, AI-Specific 50) |

No stated-versus-extracted mismatches.

**Not extracted:**
- 82 example bullets under competency levels and 10 under attitudes.
- "Justification" and "Links" paragraphs.
- Glossary entries (pp.75 onward), including one for "Creativity" worded differently from the attitude section.
- Recommendations 1.1–9.3: policy actions, not competencies.

**Source defects:**
- Level names are inconsistent: "Basic, Medium and Advanced" (p.8) and "MEDIUM" in Figure #2 (p.18), but "Intermediate" on p.16 and in every competency section.
- "AI-Specific" is called an "AI-specific level" on p.8 and "AI-specific competencies" on p.17.
- The units are called competencies, "skills" (p.16) and "competency areas and skills" (Figure #2).
- The glossary (p.76) renames the domains: "Digital perspective for decision-making", "digital use and governance", "digital innovation and management".
- Domain 1 order differs between Figure #2 (Problem identification first) and the body (Systems thinking first).
- The Figure #2 definition of Digital leadership is cut off: "Ability to develop a vision for digital".
- "Open data and open government" has the description stem "Open data is about:" (p.32).
- Iteration prints no examples at any level; seven competencies have no "Links" paragraph.
- Slips kept verbatim: "digital solutiowns" (p.16, not in any cell); "accessibility of governmental and ownership of public information" (p.32); "suggesting that legislative changes to old laws that are hindering" (p.36); "using of AI technology" (p.39).

## LOW and near cells
- **LOW, confirmed correct:** UNESCO-CS22-013-e17. The word is split across a page break ("cyberse-" at the foot of p.34, "curity attacks" at the top of p.35); seen on the page images.
- **CS22 near (3):**
  - 017-e10: the bullet runs from p.40 to p.41; page images viewed.
  - 016 `desc_orig`: footnote marker 25 after "People-centricity" left out.
  - 015 `desc_orig`: the only miss is where two bullets join.
- **UNESCO-S near (22):** 21 are blocks or goals that run over a page break; the other is CG4.2.3.3 with its footnote markers removed.

## Verified
- Every verbatim cell was sliced from the PDF word boxes by script; nothing was retyped.
- Both pieces of every page-break cell are verbatim in the PDF text, as is every CS22 description stem and bullet.
- All 104 distinct CS22 line-end hyphen joins were reviewed against the document's own spellings; all are word breaks, so the hyphen was removed (for example "policymaking", "skillsets", "anti-virus", "user-centricity").
- All 49 line-end hyphens in the UNESCO-T and UNESCO-S cells are compounds and were kept. The checker ignores hyphens, so this rests on my review, not on the checker.
- Opened as page images and matched to the cells: UNESCO-T pp.35, 41, 42; UNESCO-S pp.31, 32, 37, 38; CS22 pp.18–21, 34, 35, 40, 41.
- The CS22 text layer carries a control character (U+0007) after bullets; it is stripped from all cells.

## Not fully verified
- The counts of material not extracted (53, 39, 44, 82, 10) come from bold or bullet marks in the text layer, not a page-by-page count.
- Table 1 names and Figure #2 definitions in `note` were read from the page and text layer and typed in; `note` is not machine-checked.
- Whether the second LO3.2.3 was meant to be LO3.2.4 is my guess.
````
