"""Parse the merged verdict of the debate, check its shape, and copy it and the merge log one folder up."""
import shutil
from pathlib import Path

import yaml

A = Path(__file__).resolve().parent.parent / "adversarial"
D = A / "adversarial"
ROOT = Path(__file__).resolve().parents[7]
TEST_ID = "tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback"
v = yaml.safe_load((D / "merged-verdict.yaml").read_text(encoding="utf-8"))
assert v["merge_method"] == "adversarial" and v["verdict"] == "FAIL", (v["merge_method"], v["verdict"])
assert len(v["source_cards"]) == 2
ids = [f["id"] for f in v["merged_findings"]]
assert ids == ["B1", "B2", "B3", "M1", "M2", "M3", "N1"], ids
for f in v["merged_findings"]:
    assert f["blocking"] == f["id"].startswith("B"), f["id"]
    assert f["citations"], f["id"]
    assert f["disposition"]["recommended_fix"] or f["id"] == "N1", f["id"]
    for c in f["citations"]:
        n = len((ROOT / c["path"]).read_text(encoding="utf-8").splitlines())
        assert 1 <= c["line_start"] <= c["line_end"] <= n, (f["id"], c)
b3 = next(f for f in v["merged_findings"] if f["id"] == "B3")["disposition"]["recommended_fix"]
assert b3.count(TEST_ID) >= 4 and "`ID`" not in b3, b3.count(TEST_ID)
assert [p["id"] for p in v["probe_followups"]] == ["INV-%03d" % i for i in range(1, 10)]
assert len(v["rejected_changes"]) == 6
for name in ("merged-verdict.yaml", "merge-log.md"):
    shutil.copyfile(D / name, A / name)
print("ok", ids, "rejected", len(v["rejected_changes"]), "probe", len(v["probe_followups"]),
      "citations", sum(len(f["citations"]) for f in v["merged_findings"]))
