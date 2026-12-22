"""Optional part (tier 3): translation of the do-file, lines 99 to 147. Nothing printed is compared.
Usage: python3 -I 04_industry_scores.py <folder of inputs> <folder of outputs>"""
import csv, os, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import check, save_checks, write, sheet
IN, OUT = sys.argv[1:3]
save_checks(os.path.join(OUT, "checks_industry.csv"))
S = {r["occ_code"]: float(r["score"]) for r in csv.DictReader(open(os.path.join(OUT, "occupation_scores.csv"), newline="", encoding="utf-8"))}
R = sheet(os.path.join(IN, "oes_4dnaics.xlsx"), "nat4d_dl_1")
h = {n.lower(): i for i, n in enumerate(R[0])}
check("OES: rows and columns", (len(R) - 1, len(h)), (91008, 24))
num = lambda v: float(v) if isinstance(v, (int, float)) else None
D = [r for r in R[1:] if r[h["occ_group"]] == "detailed"]
codes = {r[h["occ_code"]] for r in D}
print("detailed rows", len(D), "codes", len(codes))
check("O*NET codes not in the OES data", len(set(S) - codes), 3, stop=False)
check("OES codes not in the O*NET list", len(codes - set(S)), 31, stop=False)
write(os.path.join(OUT, "unmatched_codes.csv"), ["occ_code", "missing_from"],
      [(c, "OES") for c in sorted(set(S) - codes)] + [(c, "O*NET") for c in sorted(codes - set(S))])
emp, wag, name = defaultdict(float), defaultdict(float), {}
rows = []
for r in D:
    code = r[h["occ_code"]]
    if code not in S:
        continue
    n, e, a = r[h["naics"]], num(r[h["tot_emp"]]), num(r[h["a_mean"]])
    w = a * e if a is not None and e is not None else None
    name[n] = r[h["naics_title"]]
    emp[n] += e or 0; wag[n] += w or 0      # Stata sums leave missing values out
    rows.append((n, S[code], e, w))
E, W = defaultdict(float), defaultdict(float)
for n, s, e, w in rows:                     # missing products count as zero (do-file lines 130 and 132)
    if e is not None and emp[n]: E[n] += s * e / emp[n]
    if w is not None and wag[n]: W[n] += s * w / wag[n]
out = sorted(name, key=lambda n: (-E[n], -W[n]))
write(os.path.join(OUT, "industry_scores.csv"), ["rank", "naics", "naics_title", "ind_emp_effect", "ind_wage_effect"],
      [(i, n, name[n], repr(E[n]), repr(W[n])) for i, n in enumerate(out, 1)])
print("industries", len(out), "| zero scores:", sum(E[n] == 0 for n in out))
save_checks()
