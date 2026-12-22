# Improvement of "A Method to Link Advances in Artificial Intelligence to Occupational Abilities" (Felten, Raj and Seamans)

AEA Papers and Proceedings 108, 2018, https://doi.org/10.1257/pandp.20181021. The version read is the authors' December 2017 draft.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: our translation to
Python of the authors' Stata program, with the data import and the occupation titles it lacks, and checks against Table 2 of the draft.
Everything is in `improved/`. It holds none of the authors' materials and no input data.

## Where to get the original materials

- **The authors' package** (code, inputs, workbook on BLS code changes, readme): openICPSR project 114437, https://doi.org/10.3886/E114437V1.
  A free sign-in is needed. Cite it as: Felten, Edward W., Raj, Manav, and Seamans, Robert. Replication data for: A Method to Link
  Advances in Artificial Intelligence to Occupational Abilities. Nashville, TN: American Economic Association [publisher], 2018. Ann Arbor,
  MI: Inter-university Consortium for Political and Social Research [distributor], 2019-10-12. Its licence file puts the code under the
  Modified BSD License and the data under CC BY 4.0. The files used (sha256) are:

  | File | Bytes | sha256 |
  |---|---|---|
  | 20181021_simulation_code.do | 5,705 | cad0c02cd2ce30d9ed398a501dcf84dc73513b83a34832191da5b2a5e8fc8aeb |
  | 20181021_simulation_inputs.zip | 19,330,335 | 430afb88bcfe481e495b47c24da712ac12cf066a72a45e74bda0e1851840312e |
  | 20181021_bls_code_changes.xlsx | 219,059 | 59c304b0ffe3681351796458bafb6f7328551ccae78d9bf13c9eee298c6cafc2 |
  | Read-Me.pdf | 36,559 | d2f3a5fef6e18e9d6991ec53b43834cb64284a303dfc616a0872a2b7aa8f7ccd |

- **The paper**: the published article, https://doi.org/10.1257/pandp.20181021 (a sign-in is needed at the American Economic Association).
  The comparison is made with Table 2 of the authors' December 2017 draft, "Linking Advances in Artificial Intelligence to Skills,
  Occupations, and Industries", because the published article was not read.
- **Inputs**: the four files of `20181021_simulation_inputs.zip` (mapping_matrix.xlsx, onet_skills_occupations.xlsx,
  preliminary_slopes.csv, oes_4dnaics.xlsx) and `20181021_bls_code_changes.xlsx`, all from the package above. No other input is used.

## Running

Python 3.11 with the packages in `improved/requirements.txt`, and R with readxl and data.table for the second calculation. Unzip the
package, unzip `20181021_simulation_inputs.zip`, put its four files and the BLS workbook in one folder, and from `improved/` run:

    sh run_all.sh <input folder> <output folder>      # under a minute
    sh test/negative_test.sh <input folder>           # planted errors must be caught
