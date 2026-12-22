"""Translation of 20181021_simulation_code.do, lines 7 to 97 and 151 to 155.
Usage: python3 -I 01_occupation_scores.py <folder of inputs> <folder of outputs>"""
import csv, hashlib, os, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import check, save_checks, write, sheet, clean
IN, OUT = sys.argv[1:3]
HERE = os.path.dirname(os.path.abspath(__file__))
save_checks(os.path.join(OUT, "checks_scores.csv"))
p = lambda f: os.path.join(IN, f)
o = lambda f: os.path.join(OUT, f)

# Slopes (do-file line 7), against Table 1 of the draft. The table is not copied here: only two fingerprints (sha256) of
# the printed names and of the printed values (four decimals) are kept, and the slopes of the package must give the same ones.
NAMES_SHA = "5b3467d055bab4597b7b343ce67fbb6a9b793c37fcc0f22a49037857c7eb31db"
VALUES_SHA = "b3b6b8b8d0da7ff695cce3363d25a64c32b1c19351b29175eb667b7212116718"
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
with open(p("preliminary_slopes.csv"), newline="", encoding="utf-8-sig") as f:
    slopes = {r["abilities"]: float(r["Score"]) for r in csv.DictReader(f)}
low = sorted(k.lower() for k in slopes)
check("slopes: rows", len(slopes), 16)
check("slopes: names equal to the draft's Table 1", sha("\n".join(low)) == NAMES_SHA, True)
# 16 when all values, rounded to four decimals, are the printed ones; 0 when the fingerprint differs
same = sha("\n".join(f"{k.lower()}={slopes[k]:.4f}" for k in sorted(slopes, key=str.lower))) == VALUES_SHA
check("slopes: values within half a unit of the fourth decimal of Table 1", 16 if same else 0, 16)

# Matrix (do-file line 9): sheet Combined, cached values, and the mean of the four coder sheets
M = sheet(p("mapping_matrix.xlsx"), "Combined")
names = [n for n in M[0][2:] if n is not None]
check("matrix: rows by ability columns", (len(M) - 1, len(names)), (16, 52))
matrix = {r[1]: [float(v) for v in r[2:54]] for r in M[1:]}
check("matrix: category names equal to the slopes file", sorted(matrix) == sorted(slopes), True)
coders = [sheet(p("mapping_matrix.xlsx"), index=i) for i in (1, 2, 3, 4)]
for c in coders:
    check("matrix: coder sheet has the same header and category names",
          (list(c[0][:54]) == list(M[0][:54]), [r[1] for r in c[1:]] == [r[1] for r in M[1:]]), (True, True))
agree = 0
for i, r in enumerate(M[1:], 1):
    for j in range(2, 54):
        cells = [(c[i][j] if j < len(c[i]) else None) or 0 for c in coders]
        agree += abs(sum(cells) / 4 - r[j]) < 1e-12
check("matrix: cells where the cached value is the mean of the four coder sheets", agree, 832)
check("matrix: values", sorted({v for r in matrix.values() for v in r}), [0, .25, .5, .75, 1])

# Score of each ability (do-file lines 14 to 25)
ability = {clean(n): sum(slopes[k] * matrix[k][j] for k in slopes) for j, n in enumerate(names)}
check("abilities: scores", len(ability), 52)
write(o("ability_scores.csv"), ["ability", "score"], [(k, repr(v)) for k, v in ability.items()])

# O*NET abilities (do-file lines 34 to 69)
R = sheet(p("onet_skills_occupations.xlsx"), "Abilities")
h = {n: i for i, n in enumerate(R[0])}
R = R[1:]
c_, t_, e_, s_, v_ = (h[k] for k in ("O*NET-SOC Code", "Title", "Element Name", "Scale Name", "Data Value"))
val = {"Importance": {}, "Level": {}}
title = {}
for r in R:
    val[r[s_]][(r[c_], clean(r[e_]))] = float(r[v_])
    title[r[c_]] = r[t_]
imp, lev = val["Importance"], val["Level"]
check("O*NET: rows, occupations, elements", (len(R), len(title), len({k[1] for k in imp})), (100464, 966, 52))
check("O*NET: rows for importance and for level", (len(imp), len(lev)), (50232, 50232))
check("O*NET: largest level and importance", (max(lev.values()), max(imp.values())), (6.38, 5.0))
check("O*NET: ability names equal to the matrix", {k[1] for k in imp} == set(ability) and set(imp) == set(lev), True)

# Weighted sum over the abilities (do-file lines 60 to 80)
onet = defaultdict(float)
for (code, el), x in imp.items():
    onet[code] += (lev[(code, el)] / 7) * (x / 5) * ability[el]
check("O*NET: occupations with a score", len(onet), 966)
write(o("onet_scores.csv"), ["onet_soc_code", "title", "score"], [(k, title[k], repr(v)) for k, v in sorted(onet.items())])

# Unweighted mean within the first seven characters of the code (do-file lines 83 to 97)
groups = defaultdict(list)
for code in sorted(onet):
    groups[code[:7]].append(code)
check("codes of seven characters", len(groups), 773)
check("codes that are a mean of more than one O*NET code", sum(len(g) > 1 for g in groups.values()), 96)

# Titles: not in the authors' code (out/choices.tsv)
B = sheet(p("20181021_bls_code_changes.xlsx"), "2010_code_changes")
bls = {r[0]: r[1] for r in B[1:]}
rows = []
for code, g in groups.items():
    t = bls.get(code)
    rows.append((code, t or " / ".join(title[x] for x in g), sum(onet[x] for x in g) / len(g), len(g), "BLS" if t else "O*NET"))
check("codes with a title in the BLS file", sum(r[4] == "BLS" for r in rows), 770)

# From high to low (do-file line 153)
rows.sort(key=lambda r: (-r[2], r[0]))
write(o("occupation_scores.csv"), ["rank", "occ_code", "title", "score", "onet_codes", "title_source"],
      [(i, r[0], r[1], repr(r[2]), r[3], r[4]) for i, r in enumerate(rows, 1)])
save_checks()
