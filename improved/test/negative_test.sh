#!/bin/sh
# Three planted errors. Each must make run_all.sh stop with an error; the unchanged code must not.
# Usage: sh test/negative_test.sh <folder of inputs>
IN=$(cd "$1" && pwd); D=$(cd "$(dirname "$0")/.." && pwd); T=$(mktemp -d); bad=0
fresh() { rm -rf "$T/repo" "$T/in"; mkdir "$T/repo" "$T/in"; cp -R "$D/code" "$D/test" "$D/run_all.sh" "$T/repo"; cp "$IN"/*.xlsx "$IN"/*.csv "$T/in"; }
try() { # name, expected (0 = runs, 1 = stops)
  sh "$T/repo/run_all.sh" "$T/in" "$T/out" > "$T/log" 2>&1 && got=0 || got=1
  if [ "$got" = "$2" ]; then echo "passed  $1"; else echo "FAILED  $1"; bad=1; fi; }
fresh; try "unchanged code runs to the end" 0
fresh; sed -i.bak 's/^image recognition,0.23/image recognition,0.24/' "$T/in/preliminary_slopes.csv"; try "a changed slope is caught" 1
fresh; sed -i.bak -e 's/^most,8,/most,X,/' -e 's/^most,9,/most,8,/' -e 's/^most,X,/most,9,/' "$T/repo/code/targets_table2.csv"; try "two swapped occupations are caught" 1
fresh; sed -i.bak 's/x \/ 5/x \/ 5.001/' "$T/repo/code/01_occupation_scores.py"; try "a changed formula is caught by the second calculation" 1
rm -rf "$T"; exit $bad
