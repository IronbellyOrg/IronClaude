"""Small synthetic routing controls, not proof about authentic records."""

import ast
from pathlib import Path

import pytest

from tests.estimate.test_evidence_separation import invoke
from tests.skills.test_issue_estimate_apply import (
    NULL_OWNERS,
    _apply,
    _family,
    _summary_with_type,
    _write_env,
)

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    "issue_type,word",
    [
        (c["issue_type"], c["complexity"])
        for c in _family()["classes"]
        if isinstance(c["issue_type"], str)
    ],
)
def test_synthetic_classes_with_null_owner_values_are_thin(tmp_path, issue_type, word):
    env = _write_env(
        tmp_path, owners=NULL_OWNERS, word=word, summary=_summary_with_type(issue_type)
    )
    result = _apply(env)
    assert result["status"] == "ok" and result["phase"] == 1
    assert result["thin"] is True
    assert result["working_time"] is None and result["projected_hours"] is None
    assert "owner values not set: floor, primary_idle_s, clock_end" in result["basis"]
    assert not result["basis"].startswith("no table")
    assert "p50" not in env.summary.read_text()


def test_authentic_checks_only_live_in_explicit_acceptance():
    for ordinary, historical, function in (
        (
            "tests/org_rulesets/test_page.py",
            "test_org_rulesets_privacy.py",
            "test_no_real_private_repo_name_is_written_in_a_tracked_file",
        ),
        (
            "tests/skills/test_issue_estimate_apply.py",
            "test_issue_estimate_apply.py",
            "test_every_class_of_the_shipped_table_gets_the_phase_3_headline_under_the_shipped_constants",
        ),
    ):

        def names(path):
            return {
                n.name
                for n in ast.parse(path.read_text()).body
                if isinstance(n, ast.FunctionDef)
            }

        assert function not in names(ROOT / ordinary)
        assert function in names(ROOT / "acceptance/estimate" / historical)


def test_missing_private_summary_is_incomplete_before_acceptance(tmp_path):
    # Deliberately invalid content: exercise presence validation only, never history.
    for name in (
        "policy.json",
        "policy-hash.txt",
        "subsystems.json",
        "evidence/estimator-status.md",
        "evidence/registry-per-claim.md",
    ):
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("SYNTHETIC: NOT HISTORICAL EVIDENCE\n")
    result = invoke("--evidence-dir", tmp_path)
    assert result.returncode != 0
    assert "INCOMPLETE:" in result.stdout + result.stderr
    assert "evidence/issue-838-summary.md" in result.stdout + result.stderr
    assert "passed" not in result.stdout
