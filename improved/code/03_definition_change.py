"""Second check (tier 2): the marks of Table 2 and the correlation with a scheduled definition change.
Usage: python3 -I 03_definition_change.py <folder of inputs> <folder of outputs>
Plain result on every code found in both files; the hand adjustments of the authors' Note sheet are not imitated."""
import csv, os, sys
from scipy.stats import pearsonr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import check, save_checks, write, sheet
IN, OUT = sys.argv[1:3]; HERE = os.path.dirname(os.path.abspath(__file__))
save_checks(os.path.join(OUT, "checks_definition_change.csv"))
rd = lambda f: list(csv.DictReader(open(f, newline="", encoding="utf-8")))
B = sheet(os.path.join(IN, "20181021_bls_code_changes.xlsx"), "2010_code_changes")
c = B[0].index("Definition Change")
D = {r[0]: r[c] for r in B[1:]}
check("BLS: codes, ones, zeros", (len(D), sum(v == 1 for v in D.values()), sum(v == 0 for v in D.values())), (820, 194, 626))
S = rd(os.path.join(OUT, "occupation_scores.csv")); T = rd(os.path.join(HERE, "targets_table2.csv"))
marks = 0
for t in T:
    k = int(t["position"]); s = S[k - 1] if t["side"] == "most" else S[-k]
    marks += D[s["occ_code"]] == int(t["definition_change"])
check("Table 2: definition change marks equal to the printed ones", marks, 20, stop=False)
m = [(float(s["score"]), D[s["occ_code"]]) for s in S if s["occ_code"] in D]
r, p = pearsonr(*zip(*m))
write(os.path.join(OUT, "correlation.csv"),
      ["measure", "computed", "printed_in_draft", "difference_percent"],
      [("Pearson correlation", repr(r), 0.0735, round(100 * (r / 0.0735 - 1), 2)), ("p-value", repr(p), 0.0412, ""),
       ("occupations used", len(m), "not stated", ""),
       ("codes with no BLS row", " ".join(s["occ_code"] for s in S if s["occ_code"] not in D), "", "")])
print(open(os.path.join(OUT, "correlation.csv")).read())
save_checks()
