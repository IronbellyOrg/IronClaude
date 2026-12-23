"""List per-criterion verdicts of both passes and the disagreements. Usage: compare_passes.py <artifacts-dir>"""
import json
import sys
from pathlib import Path

A = Path(sys.argv[1])
p1 = json.loads((A / "scoring-pass-1.json").read_text())
p2 = json.loads((A / "scoring-pass-2.json").read_text())
IDS = [f"{d}-{i}" for d, n in (("COMP", 5), ("CORR", 5), ("STR", 5), ("CLR", 5), ("RISK", 5), ("INV", 5)) for i in range(1, n + 1)]
dis = []
for v in ("variant-1-original", "variant-2-original"):
    r1 = {r["id"]: r for r in p1[v]}
    r2 = {r["id"]: r for r in p2[v]}
    assert sorted(r1) == sorted(IDS) and len(p1[v]) == 30, (v, "pass1", sorted(set(IDS) ^ set(r1)))
    assert sorted(r2) == sorted(IDS) and len(p2[v]) == 30, (v, "pass2", sorted(set(IDS) ^ set(r2)))
    m1 = sum(r["verdict"] == "MET" for r in r1.values())
    m2 = sum(r["verdict"] == "MET" for r in r2.values())
    print(v, "pass1 MET", m1, "pass2 MET", m2)
    for i in IDS:
        if r1[i]["verdict"] != r2[i]["verdict"]:
            dis.append((v, i))
            print("DISAGREE", v, i, "| p1:", r1[i]["verdict"], "|", r1[i]["evidence"][:160], "| p2:", r2[i]["verdict"], "|", r2[i]["evidence"][:160])
    print(v, "MET per id (p1/p2):", " ".join(f"{i}:{r1[i]['verdict'][0]}{r2[i]['verdict'][0]}" for i in IDS))
(A / "disagreements.json").write_text(json.dumps(dis, indent=1) + "\n")
print(len(dis), "disagreements")
