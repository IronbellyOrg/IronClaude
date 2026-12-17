"""Issue 772: the ``steps-check`` verb of ``superclaude issue-pipeline``."""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline.cli import issue_pipeline_group

VALID = (
    "/model claude-gw-tier2\n\n# Next steps for #9\n\n"
    "Plan boundary: after step 1\nStage: plan\nLevel: worktree\n\n"
    "1. `/sc:workflow @.dev/issues/9/issue-summary.md`\n"
)


def _run(*args: str):
    return CliRunner().invoke(issue_pipeline_group, ["steps-check", *args])


def _args(path: Path, stage: str = "plan", level: str = "worktree") -> list[str]:
    return ["--next-steps", str(path), "--stage", stage, "--level", level]


@pytest.fixture
def file(tmp_path: Path) -> Path:
    path = tmp_path / "next-steps.md"
    path.write_text(VALID)
    return path


def test_the_verb_is_in_help() -> None:
    out = CliRunner().invoke(issue_pipeline_group, ["--help"]).output
    assert "steps-check" in out


def test_a_valid_file_prints_ok_and_the_hash_of_its_bytes(file: Path) -> None:
    res = _run(*_args(file))
    assert res.exit_code == 0, res.output
    assert res.output == f"ok sha256={hashlib.sha256(file.read_bytes()).hexdigest()}\n"


def test_a_refusal_prints_the_reason_and_exits_1(file: Path) -> None:
    res = _run(*_args(file, stage="spec"))
    assert res.exit_code == 1
    assert res.output == "refused:next-steps-stage-mismatch\n"
    res = _run(*_args(file, level="full"))
    assert (res.exit_code, res.output) == (1, "refused:next-steps-level-mismatch\n")


def test_a_missing_path_is_next_steps_missing(tmp_path: Path) -> None:
    res = _run(*_args(tmp_path / "nope.md"))
    assert (res.exit_code, res.output) == (1, "refused:next-steps-missing\n")


def test_an_unreadable_path_is_next_steps_unreadable(tmp_path: Path) -> None:
    res = _run(*_args(tmp_path))  # a directory cannot be read as a file
    assert (res.exit_code, res.output) == (1, "refused:next-steps-unreadable\n")


def test_a_non_utf8_file_is_unreadable_and_no_file_text_is_printed(
    tmp_path: Path,
) -> None:
    bad = tmp_path / "next-steps.md"
    bad.write_bytes(b"\xff\xfe SECRET")
    res = _run(*_args(bad))
    assert (res.exit_code, res.output) == (1, "refused:next-steps-unreadable\n")


def test_the_verb_writes_nothing(file: Path, tmp_path: Path) -> None:
    before = {
        p.name: (p.stat().st_mtime_ns, p.read_bytes()) for p in tmp_path.iterdir()
    }
    _run(*_args(file))
    _run(*_args(file, stage="debug"))
    after = {p.name: (p.stat().st_mtime_ns, p.read_bytes()) for p in tmp_path.iterdir()}
    assert after == before


def test_stage_and_level_are_closed_choices(file: Path) -> None:
    assert _run(*_args(file, stage="build")).exit_code == 2
    assert _run(*_args(file, level="turbo")).exit_code == 2
    assert _run("--stage", "plan", "--level", "none").exit_code == 2  # no --next-steps
