"""Authentic registry and historical classifier parity acceptance."""

import json

import pytest

from acceptance.estimate.inputs import evidence_root
from superclaude.cli.estimate import classify_paths as cp
from tests.skills.test_issue_estimate_lookup import _REPO_ROOT, _output, el

_REAL_REGISTRY = evidence_root() / "subsystems.json"
_SNAPSHOT = evidence_root() / "dataset/4ee616f7a807/dataset.jsonl"


def test_real_registry_layout_source_test_sync_copy_and_mirror_count_one(tmp_path):
    out = _output(
        tmp_path,
        [
            "src/superclaude/skills/sc-workflow-protocol/SKILL.md",
            "tests/skills/test_workflow_plan.py",
            ".claude/skills/sc-workflow-protocol/SKILL.md",
            "plugins/superclaude/skills/sc-workflow-protocol/SKILL.md",
        ],
    )
    result = el.classify_file(
        out, "ironbellyorg/ironclaude", str(_REPO_ROOT), [], None, str(_REAL_REGISTRY)
    )
    assert result["entries"] == ["workflow-and-implementation"]
    assert result["count"] == 1 and result["word"] == "not-complex"


# --- classify: cross-check against the package classifier --------------------------


def _snapshot_rows():
    if not _SNAPSHOT.is_file() or not _REAL_REGISTRY.is_file():
        pytest.fail("INCOMPLETE: snapshot and registry are required")
    with _SNAPSHOT.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def _real_registries():
    package = cp.load_registry(_REAL_REGISTRY)
    script, cause = el.load_registry(_REAL_REGISTRY, "IronbellyOrg/IronClaude")
    assert script is not None, cause
    return package, script


def test_cross_check_against_the_package_classifier_on_the_snapshot():
    rows = [r for r in _snapshot_rows() if r["subsystems"]["basis"] == "paths"]
    package_registry, script_registry = _real_registries()
    differences = []
    for row in rows:
        sub = row["subsystems"]
        truncated = {p["number"]: p["files_truncated"] for p in sub["prs"]}
        prs = [
            {
                "number": pr["number"],
                "paths": pr["changed_paths"],
                "files_truncated": truncated[pr["number"]],
            }
            for pr in row["merged_prs"]
        ]
        expected = cp.classify_change(prs, package_registry, sub["flag_labels"])
        every = [p for pr in prs for p in pr["paths"]]
        got = el.structural_result(every, script_registry, sub["flag_labels"])
        if (got["entries"], got["word"], got["count"]) != (
            expected["entries"],
            expected["structural"],
            expected["entry_count"],
        ):
            differences.append(row["record_key"])
    print(f"CROSS-CHECK compared={len(rows)} differences={len(differences)}")
    assert len(rows) == 50
    assert differences == []


def test_cross_check_records_without_a_linked_pull_request():
    rows = [r for r in _snapshot_rows() if r["subsystems"]["basis"] == "no-linked-pr"]
    package_registry, script_registry = _real_registries()
    for row in rows:
        flags = row["subsystems"]["flag_labels"]
        expected = cp.classify_change([], package_registry, flags)
        got = el.structural_result([], script_registry, flags)
        assert row["merged_prs"] == [] and got["entries"] == expected["entries"] == []
        assert got["basis_hint"] == "no predicted paths"
        if flags:  # a flag makes both complex
            assert got["word"] == expected["structural"] == "complex"
        else:  # the script says not-complex where the package gives no word
            assert got["word"] == "not-complex"
            assert expected["structural"] is None
            assert row["subsystems"]["structural"] is None
    print(f"CROSS-CHECK no-linked-pr records={len(rows)}")
    assert len(rows) == 5
