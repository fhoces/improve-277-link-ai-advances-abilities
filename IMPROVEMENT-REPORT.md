# Improvement report: linking advances in AI to occupational abilities

| | |
|---|---|
| Study | A Method to Link Advances in Artificial Intelligence to Occupational Abilities |
| Authors | Edward W. Felten, Manav Raj and Robert Seamans, 2018 |
| Version used | The authors' draft of 21 December 2017, "Linking Advances in Artificial Intelligence to Skills, Occupations, and Industries". The published article (AEA Papers and Proceedings 108, 54-57, https://doi.org/10.1257/pandp.20181021) was not read |
| Census score before | 4 of 7: licensed software (needs Stata) |
| Census score after | 6 of 7: the main table comes out from the authors' inputs. Marks: "our translation", "slopes taken as shipped", "compared with the December 2017 draft" |
| Date | 22 December 2026 |
| Done by | Claude Opus 5.6 (translation, checks, report); a second check by another Claude Opus 5.6 agent on the same day; plan by Claude Fable 5.2, under the census project's improvement protocol |
| Cost | 2.54 dollars at API list prices: 1.30 for the code and its checks and 1.24 for the second check, both of 22 December |

## 1. Summary
The authors published their code and inputs, but the code runs only in Stata, a licensed program, and leaves out the import of the data
and the names of the occupations. This repository translates it to Python and adds both. The ten most and ten least impacted
occupations come out as printed in the authors' December 2017 draft, all 20 in the same order. The 16 slopes, the measured rates of
progress in AI that drive the result, are taken as the authors ship them. The published article was not read.

## 2. What the authors published
A package at openICPSR (project 114437, https://doi.org/10.3886/E114437V1, downloaded 22 December 2026): one Stata program, its four
inputs, a workbook on scheduled changes of the BLS occupation definitions, and a readme. It holds no log and no output.

- The article's page at the American Economic Association lists this package and no online appendix (read 19 November 2026).
- The article itself needs a sign-in there, and the journal's PDF page refused the script (19 November 2026).
- A later package by the same authors (AIOE-Data on GitHub) belongs to their 2021 paper. It was not used, as input or as check.
- The authors' own pages were not searched.

## 3. What was improved
The code is in `improved/code/`.

- **The occupation scores in Python.** `01_occupation_scores.py` translates lines 7 to 97 and 151 to 155 of the Stata program. Each AI category
  has a slope, its measured rate of progress. A matrix links the 16 categories to 52 abilities. The score of an occupation adds up its
  abilities, each weighted by its importance and its level in O*NET.
- **The missing import.** The same script reads the four inputs directly. The authors' readme says their code does not include this step.
- **The names.** The authors' program ends with codes and scores. The script adds the titles, so the result can be read against Table 2.
- **The check marks and the correlation.** `03_definition_change.py` computes the marks of Table 2 for a scheduled change of definition, and
  the correlation of the score with them. The package has no code for this.
- **The industry scores.** `04_industry_scores.py` translates lines 99 to 147. The shipped data do not fit that part of the program as written, so three choices
  were needed (section 6).

## 4. How it was checked
The implementing agent ran every check. A second agent ran everything again from the package's own zip file and got the same outputs. It
read both tables on the draft's pages, and wrote the calculation once more from the Stata program, command by command.

| Check | Result |
|---|---|
| **Table 2, ten most impacted occupations (names and order)** | passed: 10 of 10 |
| **Table 2, ten least impacted occupations (names and order)** | passed: 10 of 10 |
| Slopes in the package against Table 1 of the draft | passed: 16 of 16 (the repository keeps a fingerprint of the printed values, not the table) |
| Matrix: the combined sheet is the mean of the four coder sheets | passed: 832 of 832 cells |
| Number of occupations in the authors' comment, 773 | passed |
| Marks for a scheduled definition change, Table 2 | passed: 20 of 20 |
| Correlation with a scheduled definition change, 0.0735 (p = 0.0412) in the draft | close, not equal: 0.0728 (p = 0.0435) on 770 occupations, 1 percent below |
| O*NET codes missing from the industry data, 3 in the authors' comment | passed |
| Industry data codes missing from O*NET, 31 in the authors' comment | failed: 50 |
| Scores computed a second time in R, all 773 codes (`test/check_independent.R`) | passed: equal to 14 decimals, same order |
| Scores computed a third time, also with Stata's lower precision (second agent) | passed: same order of all 773 codes |
| Industry scores computed a second time (second agent) | passed: 290 industries, same values and order |
| A changed slope, two swapped occupations and a changed formula must stop the run (`test/negative_test.sh`) | passed, after a correction: `run_all.sh` first reported the last two and went on |

**How close the ranks are.** Table 2 prints no scores, so names and order are all that can be compared. The tenth and eleventh occupations
differ by 0.0075 at the top and 0.0032 at the bottom, on scores from 1.4 to 6.5. The closest pair inside a list differs by 0.0005 (ranks 8 and 9 at both ends).
There are no ties.

**The names.** One printed title is cut: the draft shows "Locker Room, Coatroom, and Dressing Room", and the full title ends in
"Attendants". It was counted as the same. The ninth most impacted occupation, the supervisors of fire fighting workers, carries this title in
the BLS list only. O*NET splits it in two occupations with other titles, and the score is their mean. The other 19 titles are the same in
O*NET and in the BLS list. No title was changed.

**On the correlation.** The authors' workbook says some occupations were adjusted by hand, and points to a sheet that is not in the package. These adjustments
were not imitated. They may explain the gap, but this was not tested. By arithmetic, the printed correlation and p-value go together for 771
to 773 occupations, and 770 were used here.

**On the 31.** No error was found in the code. The shipped file holds 820 detailed occupation codes, and 770 of them have a score, which
leaves 50. Of these, 47 are "All Other" groups, for which O*NET gives no abilities. The comment implies 801 codes (770 plus 31). The second agent
counted in four other ways: all rows (623 codes), rows with an employment number (50), rows with a wage number (49), and unmatched rows
in place of codes (1,871). None gives 31. The data file behind the comment was probably not the shipped one: the program drops five variables that the shipped
file does not hold. The reason stays open. These codes hold 2 percent of the employment in the file. They drop out of the industry scores and do
not touch Table 2. They are listed in `out/unmatched_codes.csv`.

## 5. What it does not do
- It does not compute the 16 slopes. They come as typed numbers in the package. The draft describes how they were made too loosely to
  write code from.
- It does not compare with the published article, whose table may differ from the draft's. The abstract of the article speaks of 2010 to
  2015, the draft of 2010 to 2016.
- It does not compute the forward-looking simulations (Tables 3 and 4 of the draft) or the correlation with wages.
- The industry scores are compared with no printed result.
- It does not test the method. The matrix rests on the judgment of four coders, and the authors call the score itself arbitrary.

## 6. Choices the paper does not state
All are in `out/choices.tsv`. Settled: the draft's Table 2 is the target, because the published article was not read. The article's own
table may differ from the draft's, and this was not compared.

The other choices: number 1 of the least impacted is taken as the lowest score, which the draft does not say; the combined sheet of the matrix is used; no O*NET row is dropped for low quality, as in the authors' program; titles come from the BLS
list of 2010, and from O*NET for the three codes not in it. In the industry part, only rows marked "detailed" are kept (the authors' comment
says so, their code does not do it), one line that drops variables absent from the data is skipped, and cells with a symbol in place of a number count as missing.

One difference between the text and the program: the draft says each ability is weighted by its "prevalence and importance" (page 7). The
program uses the O*NET scales Level and Importance, and so does the translation.

## 7. How to get the data
Everything is in the authors' package at openICPSR, free with an account: Felten, Raj and Seamans, https://doi.org/10.3886/E114437V1. Its licence
file puts the code under the Modified BSD License and the data under CC BY 4.0. This repository holds no input data. The draft was read from a saved copy.

## 8. How to run it
Python 3.11 with openpyxl 3.1.5 and scipy 1.13.1. For the second calculation, R 4.4.0 with readxl 1.4.3 and data.table 1.16.4.

    sh run_all.sh <input folder> <output folder>

From the folder `improved/`. The input folder holds the four files of the inner zip and the BLS workbook. The run stops with an error when Table 2 or the second
calculation does not match. A run from a clean copy gave the same outputs, file by file.

## 9. Files
- `improved/code/`: the scripts, and the printed Table 2 they are compared with (titles and marks).
- `improved/test/`: the second calculation in R, and the test with planted errors (`sh test/negative_test.sh <input folder>`).
- `improved/out/`: the scores, the comparison with Table 2, the correlation, the industry scores, the checks and the choices.
- `improved/run_all.sh`, `improved/requirements.txt`, `improved/README.md`.
