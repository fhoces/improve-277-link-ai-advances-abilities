"""Compares the two lists of ten with Table 2 of the December 2017 draft.
Usage: python3 -I 02_compare_table2.py <folder of outputs>
A row matches when the title is the printed one (the draft cuts "Attendants" from one title)."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import write
OUT = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(f, newline="", encoding="utf-8")))
S = rd(os.path.join(OUT, "occupation_scores.csv")); T = rd(os.path.join(HERE, "targets_table2.csv"))
same = lambda t, g: g == t or g == t + " Attendants"
out = []; good = {"most": 0, "least": 0}
for t in T:
    k = int(t["position"]); s = S[k - 1] if t["side"] == "most" else S[-k]
    ok = same(t["title"], s["title"]); good[t["side"]] += ok
    where = [i for i, r in enumerate(S, 1) if same(t["title"], r["title"])]
    where = where[0] if where else None
    pos = (where if t["side"] == "most" else len(S) + 1 - where) if where else "not found"
    out.append((t["side"], k, t["title"], s["occ_code"], s["title"], s["score"], "same" if ok else "DIFFERENT", pos))
    print(*out[-1], sep=" | ")
write(os.path.join(OUT, "table2_comparison.csv"),
      ["side", "position", "printed", "computed_code", "computed", "score", "result", "computed_position_of_printed"], out)
v = [float(r["score"]) for r in S]
print("positions equal: most", good["most"], "of 10, least", good["least"], "of 10")
for side in ("most", "least"):
    printed = {t["title"] for t in T if t["side"] == side}
    got = S[:10] if side == "most" else S[-10:]
    print(side, "printed names among the computed ten:", sum(any(same(t, g["title"]) for g in got) for t in printed))
print("score gap ranks 10 to 11, top:", v[9] - v[10], " bottom:", v[-11] - v[-10])
print("smallest gap inside the lists, top:", min(a - b for a, b in zip(v[:10], v[1:10])), " bottom:", min(a - b for a, b in zip(v[-10:], v[-9:])))
print("11th from each end:", S[10]["title"], "|", S[-11]["title"])
match = good == {"most": 10, "least": 10}
print("RESULT:", "match" if match else "NO MATCH")
sys.exit(0 if match else 1)
