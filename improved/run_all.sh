#!/bin/sh
# Usage: sh run_all.sh <folder with the four files of simulation_inputs.zip and the BLS workbook> <output folder>
set -e
D=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$2"
python3 -I "$D/code/01_occupation_scores.py" "$1" "$2"
# The two comparisons stop the run when they fail (a pipe into tee would hide it)
python3 -I "$D/code/02_compare_table2.py" "$2" > "$2/table2_comparison.txt" || { cat "$2/table2_comparison.txt"; exit 1; }
cat "$2/table2_comparison.txt"
python3 -I "$D/code/03_definition_change.py" "$1" "$2"
python3 -I "$D/code/04_industry_scores.py" "$1" "$2"
Rscript --vanilla "$D/test/check_independent.R" "$1" "$2" > "$2/check_independent.txt" || { cat "$2/check_independent.txt"; exit 1; }
cat "$2/check_independent.txt"
