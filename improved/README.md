# Linking advances in AI to occupations: the scores in Python

An improvement of the reproducibility of Felten, Raj and Seamans, "A Method to Link Advances in Artificial Intelligence to
Occupational Abilities", AEA Papers and Proceedings 108, 2018. The authors' code is in Stata. This is our translation to Python, not the
authors' code. What was done and how it was checked: [../IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

**Result.** The ten most and the ten least impacted occupations come out as printed in Table 2 of the authors' December 2017 draft: the
same 20 names, in the same order. The published article was not read. The 16 slopes of progress in AI are taken as the authors ship them:
this code does not compute them.

## Run

1. Get the authors' package (see the top `README.md`; it needs a free account).
2. Put the four files of `20181021_simulation_inputs.zip` and `20181021_bls_code_changes.xlsx` in one folder.
3. Install the packages: `pip install -r requirements.txt`. The last check also needs R with readxl and data.table.
4. Run it from this folder:

        sh run_all.sh <input folder> <output folder>

It takes under a minute, and stops with an error when Table 2 or the second calculation in R does not match. The line `RESULT: match`
is the comparison with Table 2. One count ends with FAILED, and it is in the optional industry part: 50 codes of the industry data have
no O*NET score, and the authors' comment says 31.
To see that planted errors are caught: `sh test/negative_test.sh <input folder>`.

## Files

- `code/`: the four scripts, `common.py`, and `targets_table2.csv` (the titles and marks printed in the draft's Table 2).
- `test/`: the second calculation in R, and the test with planted errors.
- `out/`: our outputs: the scores, the comparison with Table 2, the correlation, the industry scores, the checks, and `choices.tsv`
  (the choices the paper and the code do not settle).

No input data is in this repository.
