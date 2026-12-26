"""Parse the merged verdict of the debate, check its shape, and copy it and the merge log one folder up."""
import re
import shutil
from pathlib import Path

import yaml

A = Path(__file__).resolve().parent.parent / "adversarial"
D = A / "adversarial"
ROOT = Path(__file__).resolve().parents[7]
IDS = ["B1", "B2", "B3"] + ["M%d" % i for i in range(1, 9)] + ["N1", "N2", "N3", "N4"]
v = yaml.safe_load((D / "merged-verdict.yaml").read_text(encoding="utf-8"))
assert v["merge_method"] == "adversarial" and v["verdict"] == "FAIL", (v["merge_method"], v["verdict"])
assert len(v["source_cards"]) == 2
ids = [f["id"] for f in v["merged_findings"]]
assert ids == IDS, ids
plan = (D / "refactor-plan.md").read_text(encoding="utf-8")
wanted = re.findall(r">>>(.*?)<<<", plan, flags=re.S)
got = "\n".join(f["disposition"]["recommended_fix"] or "" for f in v["merged_findings"])
missing = [w[:60] for w in wanted if w not in got]
assert not missing, missing
for f in v["merged_findings"]:
    assert f["blocking"] == f["id"].startswith("B"), f["id"]
    assert f["citations"], f["id"]
    assert f["disposition"]["recommended_fix"] or f["id"] == "N4", f["id"]
    for c in f["citations"]:
        n = len((ROOT / c["path"]).read_text(encoding="utf-8").splitlines())
        assert 1 <= c["line_start"] <= c["line_end"] <= n, (f["id"], c)
assert [p["id"] for p in v["probe_followups"]] == ["INV-%03d" % i for i in range(1, 15)]
assert len(v["rejected_changes"]) == 8
for name in ("merged-verdict.yaml", "merge-log.md"):
    shutil.copyfile(D / name, A / name)
print("ok", ids, "fix texts", len(wanted), "rejected", len(v["rejected_changes"]), "probe", len(v["probe_followups"]),
      "citations", sum(len(f["citations"]) for f in v["merged_findings"]))
