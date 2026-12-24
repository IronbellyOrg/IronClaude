"""Tests for vcs_evidence.py: the guard rules, the refusal line and the summary header."""

from __future__ import annotations

import ast
import importlib
import importlib.util
import sys

import pytest

from .conftest import ROOT, SCRIPTS

TASK = ".dev/tasks/to-do/pkg"
MODULE = SCRIPTS / "vcs_evidence.py"
MIRROR = ROOT / "plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py"
LONG = "a line\n" * 3000


@pytest.fixture
def evidence(scripts_dir):
    return importlib.import_module("vcs_evidence")


def verdict(evidence, path, content, size=None, **flags):
    size = len(content.encode()) if size is None else size
    return evidence.decide(evidence.Fact(path, content, size, **flags))


SHA = "a" * 64
RAW = f".dev/evidence/owner/run-20261223T000000Z-abcd1234.log sha256={SHA}"


def summary(kind="command", code="0", result="pass", complete="yes", first=""):
    return (
        f"{first}argv: uv run pytest -q\n"
        f"exit code: {code}\n"
        f"result: {result}\n"
        f"complete: {complete}\n"
        f"summary: kind={kind} kept=2 of=40 truncated=yes\n"
        f"raw: {RAW} bytes=900 lines=40 redactions=unknown\n"
        f"@@ raw 3-4 sha256={SHA}\n"
        "one\n"
        "two\n"
    )


NOTE = f"{TASK}/artifacts/t1.md"
RETRIES = f"{TASK}/artifacts/retries/T1"


# rule id -> rows of (path, content, refusing rule or None)
TABLE = {
    "E4": [
        (".dev/evidence/owner/run.log", "x\n", "E4"),
        (".dev/evidence/owner/spec.md", "x\n", "E4"),
        (".dev/evidence/.gitignore", "*\n", "E4"),
        (".dev/evidence-notes.md", "x\n", None),
    ],
    "H1": [
        (NOTE, summary(), None),
        (f"{RETRIES}/attempt-1.md", summary(), None),
        (NOTE, summary(complete="maybe"), "H1"),
        (".dev/implement/run-1234/t1.md", summary(complete="maybe"), "H1"),
        (NOTE, summary().replace("raw: ", "was: "), "H1"),
        # one sign alone
        (NOTE, f"raw: {RAW}\n", "H1"),
        (NOTE, "summary: kind=command\n", "H1"),
        (NOTE, "@@ raw 1-2\n", "H1"),
        # only capture writes these names, so a header is always due
        (f"{RETRIES}/extras-1.md", "text\n", "H1"),
        (f"{RETRIES}/extras-1-2.md", "text\n", "H1"),
        (f"{RETRIES}/attempt-1.md", "text\n", "H1"),
        (f"{RETRIES}/attempt-1.md", LONG, "H1"),  # H1 comes before E1
        # not checked
        (NOTE, "LC-1 result: not run\nargv: x\nissue: pending coordinator\n", None),
        (f"{TASK}/artifacts/old-plan.md", "summary: kind=command\n", None),
        (NOTE, "# Note\n\n```text\nsummary: kind=command\n@@ raw 1-2\n```\n", None),
        (NOTE, "````\n```\n@@ raw 1-2\n````\n", None),
        (NOTE, "```\nx\n```\n@@ raw 1-2\n", "H1"),
        (NOTE, "```x``` done\n@@ raw 1-2\n", "H1"),  # inline code opens no fence
        (NOTE, "~~~ a `b`\n@@ raw 1-2\n~~~\n", None),
        (f"{TASK}/notes.md", "summary: kind=command\n", None),
        (".dev/issues/1/artifacts/t1.md", "summary: kind=command\n", None),
    ],
    "E1": [
        (f"{TASK}/artifacts/run.log", LONG, "E1"),
        (f"{TASK}/artifacts/run.log", "x\n", None),
        (f"{TASK}/notes.md", LONG, None),
        ("src/run.log", LONG, None),
    ],
    "X1": [
        (".dev/releases/r1/artifacts/fixture-a.log", LONG, None),
        (".dev/releases/a/b/artifacts/c/fixture-a.log", LONG, None),
        (".dev/releases/artifacts/fixture-a.log", LONG, None),
        (".dev/releases/r1/fixture-a.log", LONG, "E1"),
        (".dev/releases/r1/artifacts/other.log", LONG, "E1"),
        (f"{TASK}/artifacts/fixture-a.log", LONG, "E1"),
    ],
}


def test_rule_ids_are_unique_and_all_tabled(evidence):
    assert len(set(evidence.RULE_IDS)) == len(evidence.RULE_IDS)
    assert set(TABLE) == set(evidence.RULE_IDS)


@pytest.mark.parametrize(
    "path, content, rule",
    [row for rows in TABLE.values() for row in rows],
    ids=[f"{key}-{n}" for key, rows in TABLE.items() for n in range(len(rows))],
)
def test_rule_table(evidence, path, content, rule):
    got = verdict(evidence, path, content)
    if rule is None:
        assert got == evidence.Allow()
    else:
        assert got.rule == rule


@pytest.mark.parametrize("tail, count", [("", 1000), ("x\n", 1001), ("x", 1001)])
def test_line_limit(evidence, tail, count):
    got = verdict(evidence, f"{TASK}/run.log", "x\n" * 1000 + tail)
    if count > 1000:
        assert got == evidence.Refuse("E1", "1001 lines", "1000 lines")
    else:
        assert got == evidence.Allow()


def test_byte_limit(evidence):
    path = f"{TASK}/run.log"
    assert verdict(evidence, path, "x" * 200_000) == evidence.Allow()
    assert verdict(evidence, path, "x" * 200_001) == evidence.Refuse(
        "E1", "200001 bytes", "200000 bytes"
    )
    # ``size`` is the blob size, not the length of the decoded text.
    assert verdict(evidence, path, "x", size=200_001) != evidence.Allow()


@pytest.mark.parametrize(
    "path, content",
    [
        (f"{TASK}/artifacts/retries/review-input-T3-A2.md", "a line\n" * 5241),
        (
            f"{TASK}/artifacts/t3-lc1.md",
            "# Results\n\n" + "tests/test_a.py::test_one PASSED\n" * 2000,
        ),
    ],
    ids=["review-input", "pytest-output"],
)
def test_bulky_generated_files_are_refused(evidence, path, content):
    assert verdict(evidence, path, content).rule == "E1"


@pytest.mark.parametrize(
    "path, content",
    [
        (f"{TASK}/prior-findings.md", LONG),
        (f"{TASK}/artifacts/plan.diff", "diff --git a/x b/x\n" + LONG),
        (f"{TASK}/artifacts/old-plan.md", LONG),
        (".dev/brainstorms/run/transcript.md", LONG),
        (f"{TASK}/artifacts/commit-refused-1.log", "a line\n" * 40),
    ],
    ids=["prior-findings", "plan-diff", "old-plan", "brainstorm", "small-log"],
)
def test_planning_and_small_files_are_allowed(evidence, path, content):
    assert verdict(evidence, path, content) == evidence.Allow()


def test_moves_copies_and_deletions(evidence):
    old = ".dev/tasks/to-do/pkg/artifacts/run.log"
    new = ".dev/tasks/done/pkg/artifacts/run.log"
    assert verdict(evidence, new, LONG, moved_unchanged=True) == evidence.Allow()
    # The same old content copied to a new path is not a move.
    assert verdict(evidence, ".dev/tasks/to-do/other/run.log", LONG).rule == "E1"
    assert verdict(evidence, old, "", deleted=True) == evidence.Allow()
    spool = ".dev/evidence/o/a.log"
    assert verdict(evidence, spool, "", deleted=True) == evidence.Allow()
    broken = "summary: kind=command\n"
    moved = ".dev/tasks/done/pkg/artifacts/t1.md"
    assert verdict(evidence, moved, broken, moved_unchanged=True) == evidence.Allow()
    assert verdict(evidence, moved, broken).rule == "H1"


def test_decide_range_gives_one_verdict_per_fact_in_order(evidence):
    facts = [
        evidence.Fact(f"{TASK}/a.log", "x\n", 2),
        evidence.Fact(f"{TASK}/b.log", LONG, len(LONG)),
    ]
    assert evidence.decide_range(iter(facts)) == [evidence.decide(f) for f in facts]
    assert evidence.decide_range([]) == []


def test_header_refusal_line_names_the_reason_and_forbids_a_repair(evidence):
    refusal = verdict(evidence, NOTE, "summary: kind=SENTINEL\n")
    assert evidence.refusal_line(NOTE, refusal) == (
        f"EVIDENCE-H1: {NOTE} summary header: no-header; leave this file and report "
        "it; never wrap it with --from or a copy"
    )


def test_refusal_line_has_no_file_content(evidence):
    path = f"{TASK}/run.log"
    refusal = verdict(evidence, path, "SENTINEL\n" * 1001)
    assert evidence.refusal_line(path, refusal) == (
        f"EVIDENCE-E1: {path} 1001 lines > 1000 lines; write raw output with "
        "'superclaude evidence capture' and commit the summary"
    )


def test_summary_header_is_read(evidence):
    assert evidence.parse_summary_header(summary()) == {
        "argv": "uv run pytest -q",
        "exit_code": 0,
        "result": "pass",
        "complete": True,
        "kind": "command",
        "kept": 2,
        "of": 40,
        "truncated": True,
        "raw_path": RAW.split()[0],
        "sha256": SHA,
        "bytes": 900,
        "lines": 40,
        "redactions": None,
        "first_lines": [],
    }


@pytest.mark.parametrize(
    "fields, reason",
    [
        ({"complete": "no"}, "incomplete-pass"),
        ({"code": "none", "result": "fail"}, "no-exit-code"),
        ({"code": "none", "result": "interrupted", "complete": "no"}, None),
        ({"code": "none", "result": "not-run"}, None),
        ({"kind": "pytest", "code": "5", "result": "not-run"}, None),
        ({"kind": "pytest", "code": "5"}, "pytest-exit-5-is-not-run"),
        ({"kind": "pytest", "code": "5", "result": "fail"}, "pytest-exit-5-is-not-run"),
        ({"code": "5", "result": "fail"}, None),
    ],
)
def test_summary_header_consistency(evidence, fields, reason):
    got = evidence.parse_summary_header(summary(**fields))
    if reason is None:
        assert got["result"] == fields["result"]
    else:
        assert got == evidence.HeaderError(reason)


@pytest.mark.parametrize(
    "old, new, reason",
    [
        ("two\n", "two", "not-exactly-one-final-line-feed"),
        ("two\n", "two\n\n", "not-exactly-one-final-line-feed"),
        ("one\n", "one\r\n", "raw-carriage-return"),
        ("one\n", "o\rne\n", "raw-carriage-return"),
        (f"log sha256={SHA}", f"log sha256={SHA[:-1]}", "bad-raw-line"),
        (f"log sha256={SHA}", f"log sha256={SHA[:-1]}g", "bad-raw-line"),
        ("evidence/owner/", "evidence/../", "bad-raw-line"),
        ("bytes=900", "bytes=-1", "bad-raw-line"),
        ("kept=2", "kept=two", "bad-summary-line"),
        ("@@ raw 3-4", "@@ raw 4-3", "bad-block-range"),
        ("@@ raw 3-4", "@@ raw 0-1", "bad-block-range"),
        ("@@ raw 3-4", "@@ raw 3", "bad-block-line"),
        ("complete: yes", "complete: maybe", "bad-complete-line"),
        ("complete: yes\n", "", "no-header"),
        (f"raw: {RAW}", f"was: {RAW}", "no-header"),
    ],
)
def test_malformed_summary_is_rejected_by_name(evidence, old, new, reason):
    text = summary().replace(old, new)
    assert text != summary()
    assert evidence.parse_summary_header(text) == evidence.HeaderError(reason)


def test_copied_lines_are_not_read_as_block_lines(evidence):
    text = summary().replace("two\n", "@@ raw 9-1 quoted output\n")
    assert not isinstance(evidence.parse_summary_header(text), evidence.HeaderError)


@pytest.mark.parametrize(
    "first",
    [
        "LC-1 result: works\nargv: uv run pytest -q\n",  # kept above the header
        "LC-1 result: works\n",  # line two is the header's own ``argv:``
    ],
)
def test_launch_evidence_shape(evidence, first):
    text = summary(result="fail", code="1", first=first)
    got = evidence.parse_summary_header(text)
    assert text.split("\n")[1].startswith("argv: ")
    assert got["result"] == "fail"
    assert got["first_lines"] == first.splitlines()
    assert got["first_lines"][0] == "LC-1 result: works"


@pytest.mark.parametrize(
    "present, matches, status",
    [
        (True, True, "available"),
        (True, False, "mismatch"),
        (False, False, "unavailable"),
        (False, True, "unavailable"),
    ],
)
def test_raw_status(evidence, present, matches, status):
    header = evidence.parse_summary_header(summary(result="pass"))
    # A typed ``pass`` never turns lost or changed raw bytes into a pass.
    assert evidence.raw_status(header, present, matches) == status


def test_module_imports_only_the_standard_library():
    names = set()
    for node in ast.walk(ast.parse(MODULE.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            assert node.level == 0
            names.add(node.module)
    assert {name.split(".")[0] for name in names} <= sys.stdlib_module_names


def test_module_loads_by_file_path():
    spec = importlib.util.spec_from_file_location("vcs_evidence_by_path", MODULE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # not added to sys.modules, on purpose
    assert module.decide(module.Fact("a.py", "", 0)) == module.Allow()


def test_plugin_copy_is_byte_identical():
    assert MIRROR.read_bytes() == MODULE.read_bytes()
