"""Routing checks with temporary synthetic inputs, never authentic acceptance."""

import ast
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
ACCEPTANCE = ROOT / "acceptance" / "estimate"


def invoke(*args):
    return subprocess.run(
        [sys.executable, "-m", "pytest", str(ACCEPTANCE), *map(str, args), "-q"],
        cwd=ROOT,
        env=os.environ.copy(),
        capture_output=True,
        text=True,
    )


@pytest.mark.parametrize(
    "kind", ["unspecified", "missing", "empty", "checkout", "ancestor", "symlink"]
)
def test_missing_or_unsafe_evidence_is_incomplete_not_success(tmp_path, kind):
    args = []
    if kind != "unspecified":
        directory = tmp_path / "evidence"
        if kind in {"empty", "symlink"}:
            directory.mkdir()
        if kind == "symlink":
            (directory / "linked").symlink_to(ROOT, target_is_directory=True)
        if kind == "checkout":
            directory = ROOT
        if kind == "ancestor":
            directory = ROOT.parent
        args = ["--evidence-dir", directory]
    result = invoke(*args)
    assert result.returncode != 0
    assert "INCOMPLETE:" in result.stdout + result.stderr
    assert "passed" not in result.stdout


def test_external_synthetic_layout_collects_checks_but_does_not_run_acceptance(
    tmp_path,
):
    # Content is deliberately not valid historical evidence. Collection only.
    paths = [
        "policy.json",
        "policy-hash.txt",
        "subsystems.json",
        "evidence/estimator-status.md",
        "evidence/registry-per-claim.md",
        "evidence/issue-838-summary.md",
        "dataset/4af79006e845/raw-manifest.json",
    ] + [
        f"dataset/4ee616f7a807/{name}"
        for name in (
            "dataset.jsonl",
            "manifest.json",
            "rejects.jsonl",
            "table.json",
            "table-report.md",
            "survey.json",
            "acquire-summary.json",
        )
    ]
    for name in paths:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("SYNTHETIC: NOT HISTORICAL EVIDENCE\n")
    (tmp_path / "dataset/4af79006e845/raw").mkdir()
    result = invoke("--evidence-dir", tmp_path, "--collect-only")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "test_stored_issue_289_is_not_proven_at_create" in result.stdout
    assert (
        "test_shipped_table_matches_the_registry_and_the_definitions" in result.stdout
    )
    assert "test_every_owner_value_is_stated_and_equals_the_block" in result.stdout
    assert "passed" not in result.stdout


def test_incomplete_synthetic_raw_pages_cannot_reach_historical_assertion(tmp_path):
    tree = ast.parse((ACCEPTANCE / "test_records.py").read_text())
    check = next(n for n in tree.body if isinstance(n, ast.FunctionDef))
    stored = tmp_path / "dataset/synthetic/raw/IronbellyOrg__IronClaude"
    (stored / "index").mkdir(parents=True)
    namespace = {"ESTIMATION": tmp_path, "Path": Path, "pytest": pytest}
    exec(
        compile(
            ast.Module(body=[check], type_ignores=[]), "raw presence check", "exec"
        ),
        namespace,
    )
    with pytest.raises(pytest.fail.Exception, match="INCOMPLETE:.*timeline pages"):
        namespace[check.name]()


def test_historical_checks_are_not_in_ordinary_collection():
    for name in (
        "test_records.py",
        "test_table.py",
        "test_classify_paths.py",
        "test_estimate_table.py",
        "test_committed_privacy.py",
    ):
        source = ast.parse((ROOT / "tests" / "estimate" / name).read_text())
        names = {n.name for n in source.body if isinstance(n, ast.FunctionDef)}
        historical = ast.parse((ACCEPTANCE / name).read_text())
        moved = {
            n.name
            for n in historical.body
            if isinstance(n, ast.FunctionDef) and n.name.startswith("test_")
        }
        assert moved
        assert not names & moved
    assert not (ROOT / "tests/estimate/test_estimator_status.py").exists()
    assert not (ROOT / "tests/estimate/test_raw_manifest.py").exists()


def test_acceptance_has_no_skip_or_checkout_record_fallback():
    for path in ACCEPTANCE.glob("*.py"):
        text = path.read_text()
        assert "pytest.skip(" not in text
        assert "pytest.mark.skip" not in text
        assert 'REPO_ROOT / ".dev"' not in text


def test_synthetic_manifest_exercises_integrity_helper_without_certifying_history(
    tmp_path,
):
    # Loading just the helper avoids configuring or running historical acceptance.
    text = (ACCEPTANCE / "test_raw_manifest.py").read_text()
    tree = ast.parse(text)
    helper = next(
        n
        for n in tree.body
        if isinstance(n, ast.FunctionDef) and n.name == "build_manifest"
    )
    import hashlib
    import json

    namespace = {"hashlib": hashlib, "json": json}
    exec(
        compile(ast.Module(body=[helper], type_ignores=[]), "manifest helper", "exec"),
        namespace,
    )
    (tmp_path / "sample.txt").write_text("synthetic input\n")
    before = namespace["build_manifest"](tmp_path)
    assert json.loads(before)["files"][0]["path"] == "sample.txt"
    (tmp_path / "sample.txt").write_text("changed synthetic input\n")
    assert namespace["build_manifest"](tmp_path) != before
