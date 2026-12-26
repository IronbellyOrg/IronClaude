"""Parse the merged verdict of the debate, check its shape, and copy it and the merge log one folder up."""
import shutil
from pathlib import Path

import yaml

A = Path(__file__).resolve().parent.parent / "adversarial"
D = A / "adversarial"
v = yaml.safe_load((D / "merged-verdict.yaml").read_text(encoding="utf-8"))
assert v["merge_method"] == "adversarial" and v["verdict"] == "FAIL", (v["merge_method"], v["verdict"])
assert len(v["source_cards"]) == 2
ids = [f["id"] for f in v["merged_findings"]]
assert ids == ["B1", "B2", "B3", "B4", "B5", "B6", "M1", "M2", "M3", "N1", "N2"], ids
for f in v["merged_findings"]:
    assert f["blocking"] == f["id"].startswith("B"), f["id"]
    assert f["citations"], f["id"]
    assert f["disposition"]["recommended_fix"] or f["id"] == "N2", f["id"]
for name in ("merged-verdict.yaml", "merge-log.md"):
    shutil.copyfile(D / name, A / name)
print("ok", ids, "rejected", len(v["rejected_changes"]), "probe", len(v["probe_followups"]),
      "citations", sum(len(f["citations"]) for f in v["merged_findings"]))
