"""Tests for vcs_evidence.py: the flat limit and which files are generated artifacts."""

from __future__ import annotations

import importlib

import pytest

# Content that the content rule alone would class as generated.
RESULTS = "tests/test_a.py::test_one PASSED\n" * 3
TASK = ".dev/tasks/to-do/pkg"


@pytest.fixture
def evidence(scripts_dir):
    return importlib.import_module("vcs_evidence")


def test_limits(evidence):
    assert (evidence.LINE_LIMIT, evidence.BYTE_LIMIT) == (1000, 200000)


# Each row would be generated without the planning list (by name or by content).
@pytest.mark.parametrize(
    "path",
    [
        ".dev/brainstorms/run/transcript.md",
        ".dev/design/prompt-a.md",
        ".dev/research/artifacts/notes.txt",
        f"{TASK}/source.md",
        f"{TASK}/artifacts/gate-plan-v2.md",
        f"{TASK}/artifacts/old-plan.md",
        f"{TASK}/artifacts/plan.diff",
        f"{TASK}/prior-findings.md",
        f"{TASK}/progress.md",
        ".dev/releases/r1/merged-requirements.md",
        ".dev/releases/r1/spec.md",
        ".dev/releases/r1/prompt-design.md",
        f"{TASK}/TASK-WF-x.md",
        ".dev/issues/1/prompt_brief-1.md",
        ".dev/issues/1/attempt-brief.md",
        ".dev/issues/1/transcript-spec-v2.md",
    ],
)
def test_planning_document_wins(evidence, path):
    assert evidence.is_generated_artifact(path, RESULTS) is False


@pytest.mark.parametrize(
    "path",
    [
        # logs, also inside the planning folders
        ".dev/x/run.log",
        ".dev/x/run.jsonl",
        ".dev/brainstorms/run.log",
        ".dev/design/run.jsonl",
        ".dev/research/run.log",
        # test output
        ".dev/x/gate-1.md",
        ".dev/x/t3-lc1.md",
        # transcripts
        ".dev/x/agent-transcript.md",
        # saved prompts
        ".dev/x/prompt-t1.md",
        ".dev/x/qa-prompt-t1.md",
        ".dev/x/review-input-T3-A2.md",
        # raw captures
        ".dev/x/extras-1.md",
        ".dev/x/attempt-2.md",
        ".dev/x/change.diff",
        ".dev/x/table.tsv",
        *(
            f".dev/x/{folder}/raw.{suffix}"
            for folder in ("artifacts", "retries/T1")
            for suffix in ("txt", "out", "json", "tar", "tgz", "gz", "zip")
        ),
    ],
)
def test_generated_by_name(evidence, path):
    assert evidence.is_generated_artifact(path, "short\n") is True


def test_generated_by_diff_first_line(evidence):
    body = "diff --git a/x b/x\n+y\n"
    assert evidence.is_generated_artifact(".dev/x/change.md", body) is True
    assert evidence.is_generated_artifact(".dev/x/change.md", "Text\n" + body) is False


@pytest.mark.parametrize(
    "path",
    [
        # source files, whatever their name
        *(
            f".dev/x/artifacts/transcript.{suffix}"
            for suffix in ("py", "sh", "js", "ts", "yaml", "yml", "toml")
        ),
        ".dev/x/transcripts.py",
        # outside .dev/
        "docs/run.log",
        "src/pkg/.dev/run.log",
        "artifacts/raw.txt",
    ],
)
def test_never_generated(evidence, path):
    assert evidence.is_generated_artifact(path, RESULTS) is False


@pytest.mark.parametrize(
    "path",
    [
        ".dev/x/review-report.md",
        ".dev/x/repair-1.md",
        ".dev/x/notes.md",
        ".dev/x/data.bin",
        ".dev/x/data.json",
        ".dev/x/notes.txt",
    ],
)
def test_unknown_kind_is_not_generated(evidence, path):
    assert evidence.is_generated_artifact(path, "A sentence.\n" * 2000) is False


@pytest.mark.parametrize(
    "line",
    [
        "tests/test_a.py::test_one PASSED",
        "tests/test_a.py::test_one[a b] FAILED    [ 50%]",
        "tests/test_a.py::TestA::test_one ERROR",
        "tests/test_a.py::test_one SKIPPED (no git)",
        "PASSED tests/test_a.py::test_one",
        "FAILED tests/test_a.py::test_one - AssertionError",
        "ERROR tests/test_a.py::test_one",
        "2026-01-01T00:00:00Z started",
        "[2026-01-01 00:00:00] started",
        "INFO started",
        "DEBUG: started",
        "WARNING[core] started",
        "ERROR failed",
        "user: hello",
        "assistant: hello",
        "system: hello",
        "tool: hello",
    ],
)
def test_long_ordinary_file_mostly_output_after_heading(evidence, line):
    content = "# Results\n\n" + f"{line}\n" * 1500
    assert evidence.is_generated_artifact(f"{TASK}/results.md", content) is True


def test_long_document_quoting_a_few_result_lines_is_allowed(evidence):
    content = "# Rollout\n" + "A planning sentence.\n" * 1494 + RESULTS + "INFO x\n" * 2
    assert len(content.splitlines()) == 1500
    path = f"{TASK}/rollout.md"
    assert evidence.is_generated_artifact(path, content) is False


def test_most_means_more_than_half_of_non_blank_lines(evidence):
    half = "INFO x\n" * 2 + "\n\n\n" + "text\n" * 2
    assert evidence.is_generated_artifact(".dev/x/a.md", half) is False
    assert evidence.is_generated_artifact(".dev/x/a.md", half + "INFO x\n") is True
    assert evidence.is_generated_artifact(".dev/x/a.md", "") is False
