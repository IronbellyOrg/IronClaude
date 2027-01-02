"""Tests for the progress contract: schema file and pure producer (issue 1099)."""

from __future__ import annotations

import ast
import copy
import dataclasses
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

import pytest
from jsonschema import Draft7Validator

from superclaude.contracts import progress

REPO = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO / "src" / "superclaude" / "contracts" / "progress.schema.json"


# --------------------------------------------------------------------------- Task 1: schema


def _schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def _example() -> dict:
    """A minimal valid document, built by hand."""
    return {
        "schemaVersion": 1,
        "producer": {"name": "superclaude sweep", "version": "example"},
        "projectKey": "example-project",
        "revision": "facts-7",
        "generatedAt": "2026-12-22T20:00:01Z",
        "observedAt": "2026-12-22T20:00:00Z",
        "coverage": "complete",
        "project": {
            "activeWorktrees": 2,
            "unknownWorktrees": 0,
            "omittedWorktrees": 0,
            "finishedOrIdleWorktrees": 0,
            "tasks": {"total": 4, "complete": 2, "open": 2, "blocked": 1, "ruled": 0},
            "stageCounts": {"spec": 1, "implement": 1},
        },
        "worktrees": [
            {
                "worktreeKey": "example-spec",
                "label": "example-spec",
                "active": True,
                "stage": {"word": "spec", "index": 1, "of": 3},
                "basis": "artifact-presence",
                "signals": {"retries": 0, "lastChangeAt": None},
                "steps": [
                    {"name": "seed-brief", "state": "present"},
                    {"name": "merged-requirements", "state": "absent"},
                ],
                "packages": [],
            },
            {
                "worktreeKey": "example-impl",
                "label": "example-impl",
                "active": True,
                "stage": {"word": "implement", "index": 2, "of": 3},
                "basis": "ledger+plan",
                "signals": {"retries": 0, "lastChangeAt": None},
                "steps": [],
                "packages": [
                    {
                        "packageKey": "example-package",
                        "planRevision": "plan-a",
                        "sourceRevision": "source-a",
                        "inputRevision": "inputs-b",
                        "stage": {"index": 2, "of": 3},
                        "phase": "running",
                        "state": "ok",
                        "reason": None,
                        "tasks": {
                            "total": 4,
                            "complete": 2,
                            "open": 2,
                            "blocked": 1,
                            "ruled": 0,
                            "retrying": 0,
                            "unstarted": 0,
                        },
                        "spec": None,
                    }
                ],
            },
        ],
    }


def _errors(doc: object) -> list[str]:
    return sorted(e.message for e in Draft7Validator(_schema()).iter_errors(doc))


def test_schema_file_parses_and_is_a_valid_draft7_schema() -> None:
    schema = _schema()
    Draft7Validator.check_schema(schema)
    assert schema["$schema"].endswith("draft-07/schema#")
    assert "PROPOSED, not an Orca contract" in schema["description"]


def test_minimal_document_validates() -> None:
    assert _errors(_example()) == []


@pytest.mark.parametrize(
    "mutate",
    [
        lambda d: d.update({"surprise": 1}),
        lambda d: d.update({"schemaVersion": 2}),
        lambda d: d["worktrees"][1]["packages"][0].update({"state": "sleeping"}),
        lambda d: d["project"].update({"percent": 50}),
        lambda d: d["worktrees"][1]["packages"][0].update({"percent": 50}),
        lambda d: d["worktrees"][1]["packages"][0]["tasks"].update({"percent": 50}),
    ],
    ids=[
        "unknown-key",
        "schema-version-2",
        "unknown-state",
        "stored-percent-project",
        "stored-percent-package",
        "stored-percent-tasks",
    ],
)
def test_invalid_documents_fail(mutate) -> None:
    doc = copy.deepcopy(_example())
    mutate(doc)
    assert _errors(doc) != []


def test_unknown_package_is_null_plus_a_reason() -> None:
    doc = _example()
    pkg = doc["worktrees"][1]["packages"][0]
    pkg.update(
        {
            "tasks": None,
            "state": "unknown",
            "reason": "ledger-truncated",
            "phase": "not-started",
        }
    )
    assert _errors(doc) == []
    pkg["phase"] = None
    assert _errors(doc) != [], "phase is a closed enum and never null"


def test_worktree_reason_is_a_closed_enum() -> None:
    doc = _example()
    row = doc["worktrees"][0]
    row.update({"active": None, "reason": "unread"})
    assert _errors(doc) == []
    row["reason"] = "the git call took too long"
    assert _errors(doc) != []
    row["reason"] = None
    assert _errors(doc) == []


def test_schema_text_names_no_report_entry_work_report_or_session_id() -> None:
    text = (
        SCHEMA_PATH.read_text(encoding="utf-8")
        .lower()
        .replace("-", " ")
        .replace("_", " ")
    )
    for banned in (
        "report entry",
        "report entries",
        "work report",
        "session id",
        "sessionid",
    ):
        assert banned not in text, banned


# --------------------------------------------------------------------------- Task 2: ledger parser

PROGRESS_PY = REPO / "src" / "superclaude" / "contracts" / "progress.py"
LEDGER_MD = (
    REPO
    / "src"
    / "superclaude"
    / "skills"
    / "sc-implement-protocol"
    / "refs"
    / "ledger.md"
)
SHA = "0" * 40
HEADER = "# implement ledger — source: ./plan.md — created: 2026-12-23T00:00:00Z"
PIN = "PLAN: sha256=" + "a" * 64 + " source_sha256=" + "b" * 64


def _start(n: str) -> str:
    return f"T{n}: start sha={SHA}"


def _done(n: str, status: str = "complete", verdict: str = "compliant") -> str:
    return (
        f"T{n}: {status} verdict={verdict} ac=T{n}.AC1 evidence=a.py:1,T{n}.AC1@a.py:1 "
        "extras=lint:skip,typecheck:skip,test:skip files=a.py"
    )


def _ruling(n: str) -> str:
    return f"T{n}: Ruling: accept it — because — cost-if-wrong: none"


def _retry(n: str) -> str:
    return f"T{n}: retry n=3 step=open checkpoint={SHA} tier=T2Model02"


def _ledger(*records: str, header: bool = True) -> str:
    rows = ([HEADER] if header else []) + list(records)
    return "\n".join(rows) + "\n"


def test_four_task_ledger_counts_and_is_repeatable() -> None:
    text = _ledger(
        PIN,
        _start("1"), _done("1"),
        _start("2"), _done("2"),
        _start("3"), _done("3", "blocked", "missing"),
        _start("4"), _done("4", "blocked", "missing"), _retry("4"),
    )  # fmt: skip
    first = progress.parse_ledger(text)
    assert first.state == "ok" and first.reason is None
    counts = first.counts
    assert counts is not None
    assert (counts.total, counts.complete, counts.open) == (4, 2, 2)
    assert (counts.blocked, counts.retrying) == (1, 1)
    assert progress.parse_ledger(text) == first
    assert first.retries == 1 and first.started and first.pin == ("a" * 64, "b" * 64)


def test_bookkeeping_records_are_legal_and_add_no_task_fact() -> None:
    final = "FINAL: pass evidence=a.py:1 state=" + "c" * 64
    archive = "ARCHIVE: start id=TASK-WF-x-20261223-000000 token=0123456789abcdef"
    text = _ledger(PIN, _start("1"), _done("1"), final, archive)
    facts = progress.parse_ledger(text)
    assert facts.state == "ok"
    assert facts.counts is not None and facts.counts.total == 1
    assert facts.final_pass and facts.archive_marker
    # a task record after the FINAL makes it stale
    stale = progress.parse_ledger(
        _ledger(PIN, _start("1"), _done("1"), final, _start("2"))
    )
    assert stale.state == "ok" and not stale.final_pass


def test_task_state_rules() -> None:
    twice = progress.parse_ledger(_ledger(_start("1"), _done("1"), _done("1")))
    assert twice.counts is not None and (twice.counts.total, twice.counts.complete) == (
        1,
        1,
    )
    reopened = progress.parse_ledger(_ledger(_start("1"), _done("1"), _start("1")))
    assert reopened.counts is not None and reopened.counts.complete == 0
    orphan = progress.parse_ledger(_ledger(_done("7")))
    assert orphan.counts is not None
    assert (orphan.counts.complete, orphan.counts.unstarted) == (1, 1)
    ruled = progress.parse_ledger(
        _ledger(_start("2"), _done("2", "blocked", "missing"), _ruling("2"), _done("2", "complete", "missing"))
    )  # fmt: skip
    assert ruled.counts is not None
    assert (ruled.counts.complete, ruled.counts.ruled, ruled.counts.blocked) == (
        1,
        1,
        0,
    )
    unruled = progress.parse_ledger(
        _ledger(_start("3"), _done("3", "blocked", "missing"))
    )
    assert (
        unruled.counts is not None
        and unruled.counts.blocked == 1
        and unruled.counts.ruled == 0
    )
    retry_after_block = progress.parse_ledger(
        _ledger(_start("4"), _done("4", "blocked", "missing"), _retry("4"))
    )
    assert retry_after_block.counts is not None
    assert (retry_after_block.counts.retrying, retry_after_block.counts.blocked) == (
        1,
        0,
    )
    halted = progress.parse_ledger(
        _ledger(_start("5"), "T5: halt review=2 reason=budget")
    )
    assert halted.counts is not None and halted.counts.blocked == 1
    # a Ruling is the last record: the task is open, neither blocked nor retrying
    ruled_block = progress.parse_ledger(
        _ledger(_start("6"), _done("6", "blocked", "missing"), _ruling("6"))
    )
    assert ruled_block.counts is not None
    assert (ruled_block.counts.blocked, ruled_block.counts.open) == (0, 1)
    ruled_halt = progress.parse_ledger(
        _ledger(_start("7"), "T7: halt review=2 reason=budget", _ruling("7"))
    )
    assert ruled_halt.counts is not None and ruled_halt.counts.blocked == 0


def test_cut_last_line_is_truncated_and_a_stray_line_is_nonconforming() -> None:
    full = _ledger(_start("1"), _done("1"))
    cut = full[:-9]
    truncated = progress.parse_ledger(cut)
    assert (truncated.state, truncated.reason, truncated.counts) == (
        "unknown",
        "ledger-truncated",
        None,
    )
    assert progress.parse_ledger("").reason == "ledger-truncated"
    stray = _ledger(_start("1"), "T28-followup: note")
    bad = progress.parse_ledger(stray)
    assert (bad.reason, bad.bad_line, bad.counts) == ("ledger-nonconforming", 3, None)
    assert progress.parse_ledger(b"\xff\xfe\n").reason == "ledger-nonconforming"
    over = progress.parse_ledger("x" * (progress.LEDGER_BOUND_BYTES + 1))
    assert over.reason == "ledger-over-bound"


def _fenced_pattern_lines(markdown: str) -> list[str]:
    lines, fenced = [], False
    for line in markdown.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        elif fenced and line.startswith("^"):
            lines.append(line)
    return lines


def _pin_drift(patterns: tuple[str, ...], markdown: str) -> list[str]:
    """Patterns that no fenced pattern line of the ledger grammar equals."""
    grammar = set(_fenced_pattern_lines(markdown))
    return [p for p in patterns if p not in grammar]


def test_the_nine_patterns_equal_the_grammar_of_ledger_md() -> None:
    markdown = LEDGER_MD.read_text(encoding="utf-8")
    patterns = progress.LEDGER_PATTERN_TEXTS
    assert len(patterns) == 9 and len(_fenced_pattern_lines(markdown)) == 9
    assert _pin_drift(patterns, markdown) == []


@pytest.mark.parametrize("index", range(9))
def test_the_pin_fails_when_one_pattern_drifts(index: int) -> None:
    markdown = LEDGER_MD.read_text(encoding="utf-8")
    patterns = list(progress.LEDGER_PATTERN_TEXTS)
    patterns[index] = (
        patterns[index].replace("[0-9a-f]", "[0-9a-g]").replace("T(", "t(") + "x"
    )
    assert _pin_drift(tuple(patterns), markdown) == [patterns[index]]


# --------------------------------------------------------------------------- Task 3: plan and package

SLUG = "TASK-WF-testPkg-20261223-000000"
SOURCE = "# Summary: source\n"
SCRIPTS = REPO / "src" / "superclaude" / "skills" / "sc-implement-protocol" / "scripts"


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _plan(
    count: int = 4, *, slug: str = SLUG, schema: str = "workflow-plan/1.2"
) -> str:
    head = (
        f"---\nschema: {schema}\nslug: {slug}\nsource: ./source.md\n---\n\n# Plan\n\n"
    )
    body = "".join(
        f"## Task {i}: step {i}\n\nDo step {i}.\n\n" for i in range(1, count + 1)
    )
    return head + "## Phase 1: all\n\n" + body


def _pin(plan: str, source: str = SOURCE) -> str:
    return f"PLAN: sha256={_sha(plan)} source_sha256={_sha(source)}"


def _measure(plan: str, ledger: str | None, **kw) -> progress.PackageFacts:
    args = dict(
        package_key=SLUG,
        plan_text=plan,
        plan_sha=_sha(plan),
        source_sha=_sha(SOURCE),
        ledger_text=ledger,
        ledger_failed=None,
    )
    args.update(kw)
    return progress.measure_package(**args)


def test_a_plan_without_task_headings_is_unknown_never_zero_tasks() -> None:
    empty = _plan(0)
    checkbox = _plan(0) + "- [ ] first\n- [x] second\n"
    for plan in (empty, checkbox):
        facts = _measure(plan, None)
        assert (facts.state, facts.reason) == ("unknown", "unsupported-plan")
        assert facts.tasks is None and facts.stage_index is None
    research = "# Research\n\n- [ ] one\n- [x] two\n"
    facts = _measure(research, None)
    assert (facts.reason, facts.tasks, facts.stage_index) == (
        "unsupported-plan",
        None,
        None,
    )
    assert progress.plan_task_ids(checkbox) == ((), "unsupported-plan")


def test_an_unmanaged_plan_is_unsupported() -> None:
    wrong_slug = _plan(2, slug="TASK-WF-other-20261223-000000")
    assert _measure(wrong_slug, None).reason == "unsupported-plan"
    assert (
        _measure(_plan(2, schema="workflow-plan/1.1"), None).reason
        == "unsupported-plan"
    )
    assert _measure(_plan(2), None, contract_present=False).reason == "unsupported-plan"


def test_pins_a_repin_before_the_first_start_and_a_conflict_after_it() -> None:
    plan = _plan(3)
    stale = "PLAN: sha256=" + "e" * 64 + " source_sha256=" + _sha(SOURCE)
    before = _measure(plan, _ledger(stale))
    assert before.state == "ok" and before.tasks is not None and before.tasks.total == 3
    after = _measure(plan, _ledger(stale, _start("1")))
    assert (after.state, after.reason, after.tasks) == (
        "conflict",
        "plan-changed",
        None,
    )
    assert after.stage_index is None
    other_source = "PLAN: sha256=" + _sha(plan) + " source_sha256=" + "e" * 64
    changed = _measure(plan, _ledger(other_source, _start("1")))
    assert (changed.state, changed.reason, changed.tasks) == (
        "conflict",
        "source-changed",
        None,
    )
    ok = _measure(plan, _ledger(_pin(plan), _start("1")))
    assert ok.state == "ok"


def test_task_records_without_a_start_line_are_still_held_to_the_pin() -> None:
    plan = _plan(3)
    for stale, reason in (
        ("PLAN: sha256=" + "e" * 64 + " source_sha256=" + _sha(SOURCE), "plan-changed"),
        ("PLAN: sha256=" + _sha(plan) + " source_sha256=" + "e" * 64, "source-changed"),
    ):
        facts = _measure(plan, _ledger(stale, _done("1")))
        assert (facts.state, facts.reason) == ("conflict", reason)
    unpinned = _measure(plan, _ledger(_done("1")))
    assert (unpinned.state, unpinned.reason) == ("unknown", "ledger-nonconforming")


def test_a_ledger_over_the_bound_is_unknown_and_never_read_from_its_tail() -> None:
    plan = _plan(2)
    big = (
        _ledger(_pin(plan), _start("1"), _done("1")) + "x" * progress.LEDGER_BOUND_BYTES
    )
    facts = _measure(plan, big)
    assert (facts.state, facts.reason, facts.tasks) == (
        "unknown",
        "ledger-over-bound",
        None,
    )
    reader = _measure(plan, None, ledger_failed="ledger-over-bound")
    assert (reader.reason, reader.tasks) == ("ledger-over-bound", None)


def test_duplicate_headings_and_foreign_ledger_ids_conflict() -> None:
    plan = _plan(2) + "## Task 2: again\n\nx\n"
    facts = _measure(plan, None)
    assert (facts.state, facts.reason, facts.tasks) == (
        "conflict",
        "duplicate-task-id",
        None,
    )
    plan2 = _plan(2)
    foreign = _measure(plan2, _ledger(_pin(plan2), _start("9"), _done("9")))
    assert (foreign.state, foreign.reason, foreign.tasks) == (
        "conflict",
        "unknown-task-id",
        None,
    )


def test_phases_and_totals() -> None:
    plan = _plan(4)
    pin = _pin(plan)
    blocked = _measure(
        plan,
        _ledger(pin, _start("1"), _done("1"), _start("2"), _done("2"), _start("3"), _done("3", "blocked", "missing")),
    )  # fmt: skip
    t = blocked.tasks
    assert t is not None and (t.total, t.complete, t.open, t.blocked) == (4, 2, 2, 1)
    assert blocked.phase == "blocked" and blocked.stage_index == 2
    running = _measure(
        plan,
        _ledger(pin, _start("1"), _done("1"), _start("2"), _done("2"), _start("3")),
    )
    assert running.phase == "running"
    retrying = _measure(
        plan,
        _ledger(pin, _start("1"), _done("1"), _start("2"), _done("2"), _start("3"), _done("3", "blocked", "missing"), _retry("3")),
    )  # fmt: skip
    assert (
        retrying.phase == "running"
        and retrying.tasks is not None
        and retrying.tasks.retrying == 1
    )
    all_done = [
        _start(str(i)) if j == 0 else _done(str(i)) for i in range(1, 5) for j in (0, 1)
    ]
    awaiting = _measure(plan, _ledger(pin, *all_done))
    assert awaiting.phase == "awaiting-final" and awaiting.stage_index == 3
    final = "FINAL: pass evidence=a.py:1 state=" + "c" * 64
    assert _measure(plan, _ledger(pin, *all_done, final)).phase == "complete"
    assert (
        _measure(plan, _ledger(pin, *all_done, final), archived=True).phase
        == "archived"
    )
    fresh = _measure(plan, _ledger(pin))
    assert (
        fresh.phase == "not-started"
        and fresh.tasks is not None
        and fresh.tasks.complete == 0
    )
    assert _measure(plan, None).phase == "not-started"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(
        f"ic1099_{name}", SCRIPTS / f"{name}.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _write_package(root: Path, plan: str, ledger: str) -> Path:
    pkg = root / SLUG
    pkg.mkdir()
    (pkg / f"{SLUG}.md").write_text(plan, encoding="utf-8")
    (pkg / "source.md").write_text(SOURCE, encoding="utf-8")
    (pkg / "return-contract.yaml").write_text(
        f'contract_version: "1.1"\nslug: {SLUG}\nstatus: success\n', encoding="utf-8"
    )
    (pkg / "progress.md").write_text(ledger, encoding="utf-8")
    return pkg


def _helper_view(pkg: Path):
    """What the archive helper reads from a package: task ids, done ids, pin verdict."""
    aw = _load("archive_workspace")
    plan = (pkg / f"{SLUG}.md").read_text(encoding="utf-8")
    tasks = {m.group(1) for m in aw._TASK_HEADING.finditer(plan)}
    recs = aw._parse_ledger(pkg / "progress.md")
    latest: dict[str, str] = {}
    for kind, m, _line in recs:
        if kind == "start":
            latest.pop(m.group(1), None)
        elif kind == "verdict":
            latest[m.group(1)] = m.group(2)
    done = {t for t, status in latest.items() if status == "complete"}
    pins = [m.groups() for kind, m, _ in recs if kind == "plan"]
    pinned = bool(pins) and pins[-1] == (
        aw._sha(pkg / f"{SLUG}.md"),
        aw._sha(pkg / "source.md"),
    )
    return tasks, done, "ok" if pinned else "changed"


def test_parity_with_the_archive_and_report_helpers(tmp_path: Path) -> None:  # T31
    aw, ur = _load("archive_workspace"), _load("unattended_report")
    assert progress._TASK_HEADING.pattern == aw._TASK_HEADING.pattern
    plan = _plan(3)
    pin = _pin(plan)
    fixtures = {
        "partial": _ledger(pin, _start("1"), _done("1"), _start("2")),
        "finished": _ledger(pin, *[r for i in "123" for r in (_start(i), _done(i))], "FINAL: pass evidence=a.py:1 state=" + "c" * 64),
        "blocked-ruled": _ledger(pin, _start("1"), _done("1", "blocked", "missing"), _ruling("1"), _done("1", "complete", "missing")),
        "orphan": _ledger(pin, _start("1"), _done("1"), _done("2")),
        "plan-changed": _ledger("PLAN: sha256=" + "e" * 64 + " source_sha256=" + _sha(SOURCE), _start("1"), _done("1")),
    }  # fmt: skip
    for name, ledger in fixtures.items():
        root = tmp_path / name
        root.mkdir()
        pkg = _write_package(root, plan, ledger)
        helper_tasks, helper_done, helper_pin = _helper_view(pkg)
        records = ur.read_ledger(pkg / "progress.md")
        report_done = set(ur.ledger_facts(records)["complete"])
        ids, _ = progress.plan_task_ids(plan)
        facts = progress.parse_ledger(ledger)
        mine = _measure(plan, ledger)
        assert set(ids) == helper_tasks, name
        assert ("ok" if mine.state == "ok" else "changed") == helper_pin, name
        if name == "orphan":
            # the known difference: the archive helper and the producer count a completion
            # with no start as done, the report helper does not; the producer also reports it
            assert set(facts.done_ids) == helper_done == {"1", "2"}
            assert report_done == {"1"}
            assert mine.tasks is not None and mine.tasks.unstarted == 1
        else:
            assert set(facts.done_ids) == helper_done == report_done, name


# --------------------------------------------------------------------------- Task 4: stage and document

PRODUCER = {"name": "superclaude sweep", "version": "test"}


def _counts(total=4, complete=2, blocked=1, ruled=0, retrying=0, unstarted=0):
    return progress.TaskCounts(
        total, complete, total - complete, blocked, ruled, retrying, unstarted
    )


def _package(
    key="pkg-a", *, stage_index=2, state="ok", reason=None, tasks="default", **kw
):
    if tasks == "default":
        tasks = _counts()
    values = dict(
        package_key=key,
        plan_revision="plan-a",
        source_revision="source-a",
        input_revision="inputs-a",
        stage_index=stage_index,
        phase="running",
        state=state,
        reason=reason,
        tasks=tasks,
        spec=None,
    )
    values.update(kw)
    return progress.PackageFacts(**values)


def _worktree(key, packages=(), *, active=True, word="implement", label=None, **kw):
    index, reason = progress.stage_for(word, packages, None)
    values = dict(
        worktree_key=key,
        label=label or key,
        active=active,
        stage_word=word,
        stage_index=index,
        basis="ledger+plan",
        retries=0,
        last_change_at=None,
        steps=(),
        packages=tuple(packages),
        reason=reason,
    )
    values.update(kw)
    return progress.WorktreeFacts(**values)


def _build(
    rows,
    *,
    discovered=None,
    unreadable=0,
    generated="2026-12-23T00:00:01Z",
    observed="2026-12-23T00:00:00Z",
):
    return progress.build_document(
        rows,
        producer=PRODUCER,
        project_key="proj",
        observed_at=observed,
        generated_at=generated,
        discovered=len(rows) + unreadable if discovered is None else discovered,
        unreadable=unreadable,
    )


def test_stage_for_follows_the_stage_rules() -> None:
    open_pkg, done_pkg = _package(), _package(tasks=_counts(4, 4, 0))
    assert progress.stage_for("implement", [open_pkg], None) == (2, None)
    assert progress.stage_for("implement", [done_pkg], None) == (3, None)
    assert progress.stage_for("implement", [open_pkg, done_pkg], None) == (2, None)
    assert progress.stage_for("spec", [], None) == (1, None)
    assert progress.stage_for("research", [], None) == (1, None)
    assert progress.stage_for(None, [], (2, 4)) == (1, None)
    assert progress.stage_for("implement", [], None) == (None, "package-unbound")
    assert progress.stage_for("plan", [], None) == (None, "package-unbound")
    assert progress.stage_for("debug", [], None) == (None, "package-unbound")
    assert progress.stage_for("submit", [], None) == (None, None)
    unknown_pkg = _package(state="unknown", tasks=None, reason="ledger-truncated")
    assert progress.stage_for("implement", [unknown_pkg], None) == (None, None)


def test_a_shared_package_counts_once_and_differing_facts_are_excluded() -> None:
    same = _build([_worktree("a", [_package()]), _worktree("b", [_package()])])
    assert same["project"]["tasks"] == {
        "total": 4,
        "complete": 2,
        "open": 2,
        "blocked": 1,
        "ruled": 0,
    }
    assert same["coverage"] == "complete"
    other = _package(input_revision="inputs-b", tasks=_counts(4, 3, 0))
    differ = _build([_worktree("a", [_package()]), _worktree("b", [other])])
    assert differ["project"]["tasks"]["total"] == 0 and differ["coverage"] == "partial"
    states = {p["state"] for r in differ["worktrees"] for p in r["packages"]}
    assert states == {"conflict"}
    assert all(p["tasks"] is None for r in differ["worktrees"] for p in r["packages"])


def test_two_packages_in_one_worktree_add_and_the_label_says_so() -> None:
    doc = _build(
        [
            _worktree(
                "a",
                [_package("p1"), _package("p2", tasks=_counts(2, 1, 0))],
                label="feature",
            )
        ]
    )
    assert (
        doc["project"]["tasks"]["total"] == 6
        and doc["project"]["tasks"]["complete"] == 3
    )
    assert doc["worktrees"][0]["label"] == "feature +2 pkgs"
    single = _build([_worktree("a", [_package("p1")], label="feature")])
    assert single["worktrees"][0]["label"] == "feature"


def test_activity_buckets_and_the_discovered_count() -> None:
    rows = [
        _worktree("a", [_package()]),
        _worktree("b", [], active=False, word="submit"),
        _worktree("c", [], active=None, word=None),
        progress.unknown_worktree("d", "d", "unread"),
    ]
    doc = _build(rows, discovered=5, unreadable=1)
    project = doc["project"]
    assert (project["activeWorktrees"], project["finishedOrIdleWorktrees"]) == (1, 1)
    assert project["unknownWorktrees"] == 3  # two unknown rows plus one unreadable
    assert (
        sum(
            project[k]
            for k in (
                "activeWorktrees",
                "unknownWorktrees",
                "omittedWorktrees",
                "finishedOrIdleWorktrees",
            )
        )
        == 5
    )
    assert doc["coverage"] == "partial"
    bare = _worktree("e", [], word="implement")
    assert (bare.stage_index, bare.reason) == (None, "package-unbound")
    assert _build([bare])["worktrees"][0]["reason"] == "package-unbound"


def test_unknown_worktree_keeps_its_key_label_and_reason() -> None:
    unknown = progress.unknown_worktree("zz", "label zz", "git-filter-blocked")
    assert (unknown.worktree_key, unknown.label, unknown.active, unknown.packages) == (
        "zz",
        "label zz",
        None,
        (),
    )
    assert progress.unknown_worktree("zz", "l", "free text").reason == "unread"
    doc = _build(
        [
            progress.unknown_worktree("b", "b", "unread"),
            progress.unknown_worktree("a", "a", "no-evidence"),
        ]
    )
    assert [r["worktreeKey"] for r in doc["worktrees"]] == ["a", "b"]
    assert [r["reason"] for r in doc["worktrees"]] == ["no-evidence", "unread"]
    assert doc["project"]["unknownWorktrees"] == 2 and doc["coverage"] == "partial"


def test_stage_counts_use_the_word_not_the_index() -> None:
    two = _worktree("a", [_package("p1")])
    three = _worktree("b", [_package("p2", tasks=_counts(4, 4, 0), stage_index=3)])
    assert (two.stage_index, three.stage_index) == (2, 3)
    doc = _build([two, three])
    assert doc["project"]["stageCounts"] == {"implement": 2}


def test_revision_ignores_the_publication_times_and_follows_the_facts() -> None:
    rows = [_worktree("a", [_package()])]
    first = _build(
        rows, generated="2026-12-23T01:00:00Z", observed="2026-12-23T00:59:00Z"
    )
    second = _build(
        rows, generated="2026-12-23T02:00:00Z", observed="2026-12-23T01:59:00Z"
    )
    assert first["revision"] == second["revision"] and len(first["revision"]) == 16
    assert first["project"] == second["project"]
    changed = _build([_worktree("a", [_package(tasks=_counts(4, 3, 0))])])
    assert changed["revision"] != first["revision"]
    assert progress.document_revision(first) == first["revision"]


def test_display_order_is_blocked_then_stage_index_then_key() -> None:
    blocked = _worktree("z-blocked", [_package("p1")])
    late = _worktree("a-late", [_package("p2", tasks=_counts(4, 4, 0), stage_index=3)])
    early = _worktree("m-early", [_package("p3", tasks=_counts(4, 1, 0))])
    early2 = _worktree("b-early", [_package("p4", tasks=_counts(4, 1, 0))])
    nostage = _worktree("c-none", [], word="implement")
    doc = _build([late, nostage, early, blocked, early2])
    assert [r["worktreeKey"] for r in doc["worktrees"]] == [
        "z-blocked",
        "b-early",
        "m-early",
        "a-late",
        "c-none",
    ]


def test_no_percent_and_the_document_validates_against_the_schema() -> None:
    rows = [
        _worktree("a", [_package()]),
        _worktree(
            "b",
            [_package("p2", state="unknown", tasks=None, reason="ledger-truncated")],
        ),
        progress.unknown_worktree("c", "c", "unread"),
        _worktree("d", [], word="implement"),
    ]
    doc = _build(rows)
    assert "percent" not in json.dumps(doc).lower()
    assert _errors(doc) == []
    tasks = doc["project"]["tasks"]
    assert (
        tasks["complete"] + tasks["open"] == tasks["total"]
        and tasks["blocked"] <= tasks["open"]
    )
    assert progress.PROGRESS_SCHEMA_VERSION == doc["schemaVersion"]


# --------------------------------------------------------------------------- Task 5: fit, validate, consume


def _big_document(rows: int = 100, packages: int = 4) -> dict:
    worktrees = [
        _worktree(
            f"wt-{i:03d}",
            [
                _package(f"pkg-{i:03d}-{j}", tasks=_counts(10, 4, 1))
                for j in range(packages)
            ],
            label=f"worktree number {i:03d}",
        )
        for i in range(rows)
    ]
    return _build(worktrees)


def test_fit_budget_drops_rows_from_the_end_and_recomputes_the_revision() -> None:
    doc = _big_document()
    rest = 1_700_000
    limit = progress.SWEEP_FILE_BUDGET_BYTES
    assert rest + len(json.dumps(doc).encode()) > limit
    fitted, over = progress.fit_budget(doc, rest, limit)
    kept = fitted["worktrees"]
    assert 0 < len(kept) < 100 and over == 0
    assert fitted["project"]["omittedWorktrees"] == 100 - len(kept)
    assert fitted["coverage"] == "partial"
    assert [r["worktreeKey"] for r in kept] == [
        r["worktreeKey"] for r in doc["worktrees"][: len(kept)]
    ]
    assert rest + len(json.dumps(fitted).encode()) <= limit
    assert fitted["revision"] != doc["revision"] and fitted[
        "revision"
    ] == progress.document_revision(fitted)
    # tasks of the dropped rows leave the sums; the worktree counts are not decremented
    assert fitted["project"]["tasks"]["total"] == 10 * 4 * len(kept)
    assert fitted["project"]["activeWorktrees"] == doc["project"]["activeWorktrees"]
    assert (
        doc["project"]["omittedWorktrees"] == 0 and len(doc["worktrees"]) == 100
    )  # input untouched


def test_fit_budget_leaves_a_document_that_fits_and_reports_the_overage_when_nothing_helps() -> (
    None
):
    doc = _big_document(5)
    same, over = progress.fit_budget(doc, 10, progress.SWEEP_FILE_BUDGET_BYTES)
    assert same is doc and over == 0
    limit = progress.SWEEP_FILE_BUDGET_BYTES
    fitted, over = progress.fit_budget(_big_document(), limit + 5, limit)
    assert fitted["worktrees"] == [] and fitted["project"]["omittedWorktrees"] == 100
    assert over > 5 and over == limit + 5 + len(json.dumps(fitted).encode()) - limit


def test_validate_document_is_strict() -> None:
    assert progress.validate_document(_example()) == []
    assert progress.validate_document(_big_document(3)) == []
    bad = _example()
    bad["surprise"] = 1
    assert progress.validate_document(bad) != []
    assert progress.validate_document([]) != []


def test_parse_consumer_is_tolerant_and_keeps_unknown_fields_in_the_copy() -> None:
    raw = _example()
    raw["future"] = {"nested": ["a", "b"]}
    raw["worktrees"][1]["packages"][0]["phase"] = "sleeping"
    raw["worktrees"][1]["packages"][0]["extra"] = 7
    got = progress.parse_consumer(raw)
    assert got.state == "ok" and got.schema_version == 1 and got.coverage == "complete"
    package = got.worktrees[1].packages[0]
    assert (
        package.phase == "sleeping"
        and package.tasks is not None
        and package.tasks.total == 4
    )
    assert (
        got.project is not None
        and got.project.tasks is not None
        and got.project.tasks.complete == 2
    )
    assert sorted(got.project.stage_counts) == [("implement", 1), ("spec", 1)]
    assert got.document is not None
    assert got.document["future"] == {"nested": ["a", "b"]}
    assert got.document["worktrees"][1]["packages"][0]["extra"] == 7
    assert got.document is not raw and got.document["worktrees"] is not raw["worktrees"]


def test_parse_consumer_rejects_other_versions_and_non_objects_without_raising() -> (
    None
):
    v2 = _example()
    v2["schemaVersion"] = 2
    assert progress.parse_consumer(v2).state == "unsupported-version"
    assert progress.parse_consumer(v2).worktrees == ()
    for junk in ([], "text", 7, 1.5, True):
        assert progress.parse_consumer(junk).state == "invalid"
    assert progress.parse_consumer(None).state == "absent"
    assert progress.parse_consumer({"schemaVersion": "1"}).state == "invalid"
    assert progress.parse_consumer({"schemaVersion": 1}).state == "ok"
    ugly = _example()
    ugly["worktrees"] = [1, None, {"packages": "x", "steps": [1], "stage": 3}]
    ugly["project"] = {"tasks": {"total": "x"}, "stageCounts": []}
    assert progress.parse_consumer(ugly).state == "ok"


def test_parse_consumer_cleans_every_string_and_bounds_the_copy() -> None:
    raw = _example()
    raw["worktrees"][0]["label"] = "evil\x1b[31mred"
    raw["projectKey"] = "key\x1b[0m"
    clean = lambda s: s.replace("\x1b", "?")  # noqa: E731
    got = progress.parse_consumer(raw, clean)
    assert got.worktrees[0].label == "evil?[31mred" and got.project_key == "key?[0m"
    assert got.document is not None and "\x1b" not in json.dumps(got.document)
    deep: dict = {"schemaVersion": 1}
    node = deep
    for _ in range(40):
        node["n"] = {}
        node = node["n"]
    capped = progress.parse_consumer(deep)
    assert capped.state == "ok" and capped.document is None


def test_the_four_progress_constants_are_assigned_in_the_producer_only() -> None:
    names = {
        "PROGRESS_SCHEMA_VERSION",
        "LEDGER_BOUND_BYTES",
        "STAGE_FILE_BOUND_BYTES",
        "SWEEP_FILE_BUDGET_BYTES",
    }
    owners: dict[str, set[str]] = {n: set() for n in names}
    for path in (REPO / "src" / "superclaude").rglob("*.py"):
        try:
            text = path.read_text(encoding="utf-8")
            if not any(name in text for name in names):  # cheap filter before the parse
                continue
            tree = ast.parse(text)
        except (SyntaxError, UnicodeDecodeError):
            continue
        for node in ast.walk(tree):
            targets = []
            if isinstance(node, ast.Assign):
                targets = node.targets
            elif isinstance(node, (ast.AnnAssign, ast.AugAssign)):
                targets = [node.target]
            for target in targets:
                if isinstance(target, ast.Name) and target.id in names:
                    owners[target.id].add(str(path.relative_to(REPO)))
    for name in names:
        assert owners[name] == {"src/superclaude/contracts/progress.py"}, (
            name,
            owners[name],
        )


# --------------------------------------------------------------------------- Task 8: independence


def _independence_worktree(base: Path, noise: bool) -> Path:
    """A worktree with one bound package and a stage file; ``noise`` adds sessions, report
    entries and work report output that the facts must not depend on."""
    root = base / "wt"
    package_id = "TASK-WF-indep-20261223-000000"
    folder = root / ".dev" / "tasks" / "to-do" / package_id
    folder.mkdir(parents=True)
    plan = _plan(2, slug=package_id)
    (folder / f"{package_id}.md").write_text(plan, encoding="utf-8")
    (folder / "source.md").write_text(SOURCE, encoding="utf-8")
    (folder / "return-contract.yaml").write_text(
        f'contract_version: "1.1"\nslug: {package_id}\nstatus: success\n',
        encoding="utf-8",
    )
    (folder / "progress.md").write_text(
        _ledger(_pin(plan), _start("1"), _done("1")), encoding="utf-8"
    )
    issue = root / ".dev" / "issues" / "7"
    issue.mkdir(parents=True)
    (issue / "stage.md").write_text("stage: implement\n", encoding="utf-8")
    if noise:
        for rel, text in {
            ".dev/sessions/session-1.jsonl": '{"type": "user"}\n',
            ".dev/sessions/session-2.jsonl": '{"type": "user"}\n',
            ".dev/reports/entry-1.md": "# report entry\n",
            ".dev/run-contracts/run_1/receipt.yaml": "kept: yes\n",
            ".dev/work-report/output.md": "# work report\n",
        }.items():
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_text(text, encoding="utf-8")
    return root


def _facts_and_touched(root: Path, monkeypatch) -> tuple[object, list[str]]:
    import builtins
    import os

    from superclaude.cli.sweep import probes

    touched: list[str] = []
    real_open, real_scandir = builtins.open, os.scandir

    def spy_open(file, *args, **kwargs):
        touched.append(str(file))
        return real_open(file, *args, **kwargs)

    def spy_scandir(path="."):
        touched.append(str(path))
        return real_scandir(path)

    monkeypatch.setattr(probes, "open", spy_open, raising=False)
    monkeypatch.setattr(probes.os, "scandir", spy_scandir)
    changed = (".dev/tasks/to-do/TASK-WF-indep-20261223-000000/progress.md",)
    facts = probes.read_progress_inputs(
        root, probes.read_packages(root), changed, "issue-7", probes.Budget()
    )
    monkeypatch.setattr(probes.os, "scandir", real_scandir)
    return facts, touched


INPUT_ALLOWLIST = (
    re.compile(r"\.dev/tasks/(?:to-do|done)"),
    re.compile(
        r"\.dev/tasks/to-do/[^/]+/(?:[^/]+\.md|source\.md|return-contract\.yaml|progress\.md)"
    ),
    re.compile(r"\.dev/issues/[0-9]+/stage\.(?:md|done)"),
    # directory listings only: the names in one brainstorm folder and in its enrichment/
    re.compile(r"\.dev/brainstorms(?:/[^/]+(?:/enrichment)?)?"),
)


def _off_the_allowlist(root: Path, touched: list[str]) -> list[str]:
    bad = []
    for text in touched:
        try:
            relative = Path(text).resolve().relative_to(root.resolve()).as_posix()
        except ValueError:
            bad.append(text)
            continue
        if relative != "." and not any(p.fullmatch(relative) for p in INPUT_ALLOWLIST):
            bad.append(text)
    return bad


def test_the_probe_touches_only_input_paths_and_noise_does_not_change_the_facts(
    tmp_path, monkeypatch
) -> None:
    clean_root = _independence_worktree(tmp_path / "clean", noise=False)
    noisy_root = _independence_worktree(tmp_path / "noisy", noise=True)
    clean, clean_touched = _facts_and_touched(clean_root, monkeypatch)
    noisy, noisy_touched = _facts_and_touched(noisy_root, monkeypatch)
    assert _off_the_allowlist(clean_root, clean_touched) == []
    assert _off_the_allowlist(noisy_root, noisy_touched) == []
    assert clean == noisy and clean.active is True and clean.stage_word == "implement"
    docs = [_build([facts]) for facts in (clean, noisy)]
    assert docs[0]["worktrees"] == docs[1]["worktrees"]
    assert docs[0]["project"] == docs[1]["project"]
    assert docs[0]["revision"] == docs[1]["revision"]
    stray = [str(clean_root / ".dev" / "reports" / "x.md"), str(tmp_path / "else.txt")]
    assert _off_the_allowlist(clean_root, stray) == stray


def test_producer_imports_nothing_from_cli_skills_or_the_observer() -> None:
    tree = ast.parse(PROGRESS_PY.read_text(encoding="utf-8"))
    imported: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported += [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            imported.append(node.module or "")
    for name in imported:
        assert not re.match(r"superclaude\.(cli|skills)", name), name
        assert "archive_workspace" not in name and "unattended_report" not in name, name
        assert "observe" not in name and "sweep" not in name, name


def test_spec_milestones_count_artifact_presence_and_mark_a_skipped_step_missing() -> (
    None
):
    names = progress.SPEC_MILESTONES
    assert names == (
        "seed-brief",
        "enrichment",
        "merged-requirements",
        "return-contract",
    )
    full = dict.fromkeys(names, True)
    assert progress.spec_milestones(full) == (4, 4)
    assert {s for _, s in progress.spec_steps(full)} == {"present"}

    two = {"seed-brief": True, "merged-requirements": True}  # no enrichment file
    assert progress.spec_milestones(two) == (2, 4)
    assert progress.spec_steps(two) == (
        ("seed-brief", "present"),
        ("enrichment", "missing"),  # earlier than a present one: skipped, not counted
        ("merged-requirements", "present"),
        ("return-contract", "absent"),  # not written yet
    )

    assert progress.spec_milestones({}) == (0, 4)
    assert {s for _, s in progress.spec_steps({})} == {"absent"}
    assert progress.spec_milestones(None) is None  # another route: unknown sub-progress
    assert progress.spec_steps(None) == ()


def test_a_spec_row_reads_stage_one_of_three_and_validates_against_the_schema() -> None:
    present = {"seed-brief": True, "merged-requirements": True}
    spec = progress.spec_milestones(present)
    index, reason = progress.stage_for(None, [], spec)
    facts = progress.WorktreeFacts(
        worktree_key="wt",
        label="wt",
        active=True,
        stage_word=None,
        stage_index=index,
        basis="artifact-presence",
        retries=0,
        last_change_at=None,
        steps=progress.spec_steps(present),
        packages=(),
        reason=reason,
    )
    doc = _build([facts])
    row = doc["worktrees"][0]
    assert (row["stage"]["index"], row["stage"]["of"]) == (1, 3)
    assert row["basis"] == "artifact-presence"
    assert [s["state"] for s in row["steps"]] == [
        "present",
        "missing",
        "present",
        "absent",
    ]
    assert "%" not in json.dumps(doc)
    assert progress.validate_document(doc) == []


def test_the_consumer_reads_a_negative_number_as_unknown() -> None:
    raw = {
        "schemaVersion": 1,
        "project": {
            "activeWorktrees": -1,
            "unknownWorktrees": 0,
            "tasks": {"total": -5, "complete": 0, "open": 0, "blocked": 0, "ruled": 0},
            "stageCounts": {"spec": -2, "implement": 1},
        },
        "worktrees": [
            {
                "worktreeKey": "wt",
                "stage": {"word": "implement", "index": -1},
                "signals": {"retries": -3},
                "packages": [{"spec": {"completed": -1, "total": 4}}],
            }
        ],
    }

    got = progress.parse_consumer(raw)

    assert got.state == "ok"
    assert (got.project.active, got.project.unknown) == (None, 0)
    assert got.project.tasks is None  # one negative count makes the set unknown
    assert got.project.stage_counts == (("implement", 1),)
    row = got.worktrees[0]
    assert (row.stage_index, row.retries, row.packages[0].spec) == (None, None, None)
    assert progress.parse_consumer({"schemaVersion": -1}).state == "invalid"


@pytest.mark.parametrize("damaged", [{"retrying": -1}, {"unstarted": "x"}])
def test_the_consumer_rejects_a_damaged_detail_count(damaged: dict) -> None:
    counts = {"total": 2, "complete": 1, "open": 1, "blocked": 0, "ruled": 0}
    raw = {
        "schemaVersion": 1,
        "project": {"tasks": counts},
        "worktrees": [{"packages": [{"tasks": {**counts, **damaged}}]}],
    }

    got = progress.parse_consumer(raw)

    assert got.worktrees[0].packages[0].tasks is None
    # absent keys, as on project totals, still read as 0
    assert (got.project.tasks.retrying, got.project.tasks.unstarted) == (0, 0)


# --------------------------------------------------------------------------- issue 1173: task steps


def _steps_package(plan: str, ledger: str | None):
    plan = f"---\nschema: workflow-plan/1.2\nslug: pk\n---\n{plan}"
    text = None
    if ledger is not None:
        sha = "a" * 64
        text = f"PLAN: sha256={sha} source_sha256={'b' * 64}\n{ledger}"
    return progress.measure_package(
        package_key="pk",
        plan_text=plan,
        plan_sha="a" * 64,
        source_sha="b" * 64,
        ledger_text=text,
        ledger_failed=None,
    )


def test_task_steps_carry_the_four_states_and_the_titles():
    plan = "## Task 1: one\n## Task 2: two\n## Task 3: three\n## Task 4: four\n"
    sha = "c" * 40
    ledger = (
        f"T1: start sha={sha}\n"
        "T1: complete verdict=compliant ac=T1.AC1 evidence=a:1 "
        "extras=lint:skip,typecheck:skip,test:skip files=a\n"
        f"T2: start sha={sha}\n"
        "T2: halt review=2 reason=budget\n"
        f"T3: start sha={sha}\n"
    )
    assert _steps_package(plan, ledger).task_steps == (
        ("1", "one", "done"),
        ("2", "two", "failed"),
        ("3", "three", "running"),
        ("4", "four", "open"),
    )


def test_task_steps_are_capped_and_absent_for_an_unknown_package():
    plan = "".join(f"## Task {n}: {'x' * 200}\n" for n in range(1, 46))
    steps = _steps_package(plan, None).task_steps
    assert len(steps) == progress.TASK_STEPS_MAX
    assert len(steps[0][1]) == progress.TASK_STEP_NAME_MAX
    assert _steps_package("no headings\n", None).task_steps == ()


def test_task_steps_validate_are_consumed_and_are_dropped_before_any_row():
    facts = _steps_package("## Task 1: one\n", None)
    worktree = dataclasses.replace(
        progress.unknown_worktree("w", "w", "unread"),
        active=True,
        reason=None,
        packages=(facts,),
    )
    doc = progress.build_document(
        [worktree],
        producer={"name": "t", "version": "1"},
        project_key="/r",
        observed_at="2026-12-27T00:00:00Z",
        generated_at="2026-12-27T00:00:00Z",
        discovered=1,
        unreadable=0,
    )
    assert progress.validate_document(doc) == []
    consumed = progress.parse_consumer(doc)
    assert consumed.worktrees[0].packages[0].task_steps == (("1", "one", "open"),)
    size = len(json.dumps(doc, ensure_ascii=False).encode())
    fitted, over = progress.fit_budget(doc, 0, size - 10)
    assert over == 0
    assert len(fitted["worktrees"]) == 1
    assert "taskSteps" not in fitted["worktrees"][0]["packages"][0]
