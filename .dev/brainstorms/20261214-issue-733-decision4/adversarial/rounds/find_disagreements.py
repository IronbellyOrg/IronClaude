"""List criterion IDs where pass 1 and pass 2 verdicts differ. Stdlib only, read-only except its JSON output."""
import json
import sys
from pathlib import Path

FOLDER = Path(sys.argv[1])
ROUNDS = FOLDER / "adversarial" / "rounds"
CANDS = json.loads((FOLDER / "adversarial" / "candidate-inputs.json").read_text())
out = {}
total = 0
for n, cid in enumerate(CANDS, start=1):
    p1 = {r["id"]: r for r in json.loads((ROUNDS / f"pass-1-variant-{n}.json").read_text())}
    p2 = {r["id"]: r for r in json.loads((ROUNDS / f"pass-2-variant-{n}.json").read_text())}
    assert len(p1) == 30 and len(p2) == 30 and set(p1) == set(p2), cid
    rows = []
    for k in p1:
        if p1[k]["verdict"] != p2[k]["verdict"]:
            rows.append({
                "id": k,
                "pass_1": p1[k],
                "pass_2": p2[k],
            })
    out[cid] = rows
    total += len(rows)
    print(cid, "disagreements:", [r["id"] for r in rows])
(ROUNDS / "disagreements.json").write_text(json.dumps(out, indent=2) + "\n")
print("total", total)
