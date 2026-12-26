"""Second report draft: finding ids as in the merged review (M1..M5, N1) plus a findings block.

The block is the merged review's findings-v2 block with (a) the one citation the evidence
validator dropped removed from M1 and (b) an `anchor` per finding, copied exactly from the plan,
so the plan-repair script can look each finding up in the plan text.
"""
import json
import re
import sys
from pathlib import Path

out = Path(sys.argv[1])
plan = Path(sys.argv[2]).read_text()
anchors = {
    "M1": "- The swapped rows of the lists named above.",
    "M2": '+ "orca-ide status " * 5000',
    "M3": "- The swapped rows of `BLOCKED`.",
    "M4": "Depends on: Task 4",
    "M5": "(near lines 1696 and 2044)",
    "N1": "under the same limit as the existing rows.",
}
merged = (out / "adversarial/merged-review.md").read_text()
block = re.search(r"^```findings-v2\n(.*?)^```", merged, re.M | re.S).group(1)
lines = []
for raw in block.splitlines():
    obj = json.loads(raw)
    assert anchors[obj["id"]] in plan, obj["id"]
    if obj["id"] == "M1":
        obj["citations"] = [c for c in obj["citations"] if not (c["role"] == "spec" and c["line_start"] == 54)]
    obj = {"id": obj["id"], "anchor": anchors[obj["id"]], **{k: v for k, v in obj.items() if k != "id"}}
    lines.append(json.dumps(obj, ensure_ascii=False))
assert len(lines) == 6
text = (out / "REPORT.md").read_text()
for k in range(1, 6):
    text = text.replace(f"F-{k} (M{k})", f"M{k}").replace(f"F-{k}", f"M{k}")
text = text.replace("F-6 (N1)", "N1").replace("F-6", "N1")
text = text.replace("(ids there are M1 to M5 and N1; M1 to N1 here, in the same order)", "(same finding ids)")
assert not re.search(r"\bF-\d", text)
text = text.rstrip("\n") + "\n\n## Findings block\n\n```findings-v2\n" + "\n".join(lines) + "\n```\n"
(out / "REPORT.md.draft").write_text(text)
print("ok", len(text))
