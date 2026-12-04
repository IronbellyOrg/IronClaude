import json

import pytest

from acceptance.estimate.inputs import evidence_root
from superclaude.cli.estimate import visibility

DATASET = evidence_root() / "dataset"
COMMITTED = [
    p
    for name in ("survey.json", "manifest.json", "acquire-summary.json")
    for p in sorted(DATASET.glob(f"*/{name}"))
]
if not COMMITTED:
    raise pytest.UsageError("INCOMPLETE: no historical privacy documents supplied")


@pytest.mark.parametrize("path", COMMITTED, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_a_committed_file_holds_no_non_public_row_but_the_aggregate(path):
    doc = json.loads(path.read_text(encoding="utf-8"))
    for r in doc.get("repositories", []):
        if r.get("visibility") != visibility.PUBLIC:
            assert r["repository"] == visibility.NON_PUBLIC_AGGREGATE, path
    assert not [
        k
        for k in doc.get("source_hashes", {})
        if k.startswith("raw/")
        and not any(
            k == f"raw/{r['repository']}"
            for r in doc["repositories"]
            if r.get("visibility") == visibility.PUBLIC
        )
    ], path
