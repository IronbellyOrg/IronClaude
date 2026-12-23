22b99aaebc3100cfa06e1525e4ea336116114349
Review one task for spec compliance.

Task brief: 
## Task 2: Implement the ledger parser in the producer module

Depends on: Task 1

Create `src/superclaude/contracts/progress.py` with the constants `PROGRESS_SCHEMA_VERSION = 1` (named so that it does not clash with the `SCHEMA_VERSION` that other modules assign; D-006), `LEDGER_BOUND_BYTES` (2 MiB), `STAGE_FILE_BOUND_BYTES` (256) and `SWEEP_FILE_BUDGET_BYTES` (1.75 MiB, the design budget below the observer's 2 MiB cap), the frozen dataclasses `TaskCounts` and `LedgerFacts`, and the pure function `parse_ledger(text) -> LedgerFacts` that follows section 4.2 of `./source.md`: strict UTF-8 and one terminating newline, nine compiled patterns re-implemented from `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` (header, start, verdict, Ruling, retry, halt, `PLAN:` pin, `FINAL:` and the archive marker; the header, the `PLAN:` pin, the `FINAL:` line and the archive marker are bookkeeping records that are legal but add no task fact), per-task latest start, latest verdict, Ruling and last record, done when the latest verdict is `complete` and the latest start precedes it, an orphan `complete` counted as done and added to `unstarted`, a new start after a complete reopening the task, blocked when the last record after the latest start is a `blocked` verdict or a halt, retrying when it is a retry line. A line matching no pattern gives reason `ledger-nonconforming` with the first bad line number and no counts; a cut last line gives `ledger-truncated`. The module imports only the standard library at module level (Task 5 adds the one function that imports `jsonschema` inside its body). Add the grammar pin test in `tests/test_progress.py`: it reads every fenced line of `ledger.md` that begins with `^` at test time (nine pattern lines, whether or not they sit behind a `ledger-grammar-block` marker) and asserts that each of the nine patterns in `progress.py` equals one of them.

Covers: REQ-1099002, REQ-1099003

Acceptance criteria:
- T2.AC1: A fixture ledger with four tasks (two complete, one blocked, one retrying) yields complete 2, blocked 1, retrying 1; a second parse of the same text yields an equal result. A task with no ledger record is not seen by this parser: counting it as open belongs to Task 3, which adds the plan headings.
- T2.AC2: A ledger holding the header line, a `PLAN:` pin, task records, a `FINAL:` line and an archive marker is conforming: the header and the three other bookkeeping lines are legal and add no task fact.
- T2.AC3: A repeated re-review `complete` line for one task counts that task once; a task completed and then started again is not done; an orphan `complete` is done and adds 1 to `unstarted`; blocked, then a Ruling, then `complete` is done and adds 1 to `ruled`; blocked then a retry line is `retrying`, not blocked.
- T2.AC4: A ledger whose last line is cut gives reason `ledger-truncated` and no new completion; a ledger with the line `T28-followup: note` gives reason `ledger-nonconforming` with that line number.
- T2.AC5: The pin test fails when any one of the nine patterns in `progress.py` (including the start, verdict and Ruling patterns) is edited to drift from `ledger.md`, and passes on the unedited module.
- T2.AC6: An AST test asserts `progress.py` imports nothing from `superclaude.cli`, from any skill script or from the observer.
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: 22b99aaebc3100cfa06e1525e4ea336116114349
Diff against the start snapshot: 
diff --git a/src/superclaude/contracts/progress.py b/src/superclaude/contracts/progress.py
new file mode 100644
index 000000000..6d364cf70
--- /dev/null
+++ b/src/superclaude/contracts/progress.py
@@ -0,0 +1,265 @@
+"""Pure producer of the progress contract (issue 1099).
+
+Pure functions that turn text into counts and states: no I/O, no process, no git.
+Layer 2 of the design: the sweep reads files and passes their text in, the observer
+only consumes the document. This module imports only the standard library at module
+level (the one strict validator imports ``jsonschema`` inside its body) and nothing
+from ``superclaude.cli``, from any skill script or from the observer.
+
+The ledger grammar is the one written in
+``src/superclaude/skills/sc-implement-protocol/refs/ledger.md``; the nine patterns
+below are re-implemented from it and a test pins each one to that file.
+"""
+
+from __future__ import annotations
+
+import re
+from dataclasses import dataclass
+
+# The only place the integer is defined. Named so that it does not clash with the
+# ``SCHEMA_VERSION`` that other modules assign.
+PROGRESS_SCHEMA_VERSION = 1
+LEDGER_BOUND_BYTES = 2 * 1024 * 1024  # per input; over it the package is unknown
+STAGE_FILE_BOUND_BYTES = 256
+SWEEP_FILE_BUDGET_BYTES = (
+    1835008  # 1.75 MiB, the design budget below the observer's 2 MiB cap
+)
+
+# --------------------------------------------------------------------------- ledger grammar
+
+# The nine pattern lines of ``refs/ledger.md`` (header, start, verdict, Ruling, retry, halt,
+# PLAN pin, FINAL, archive marker), copied byte for byte. A test reads that file and compares.
+LEDGER_PATTERN_TEXTS: tuple[str, ...] = (
+    r"^# implement ledger — source: .+ — created: [0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$",
+    r"^T([0-9A-Za-z.-]+): start sha=([0-9a-f]{40}|nogit)$",
+    r"^T([0-9A-Za-z.-]+): (complete|blocked) verdict=(compliant|missing|extra|misunderstood|cannot-verify) ac=([^ ]+) evidence=(.+) extras=lint:(pass|fail|skip),typecheck:(pass|fail|skip),test:(pass|fail|skip|unrelated-red) files=(.+)$",
+    r"^T([0-9A-Za-z.-]+): Ruling: .+ — .+ — .+$",
+    r"^T([0-9A-Za-z.-]+): retry n=([345]) (?:step=open checkpoint=([0-9a-f]{40}) tier=([A-Za-z0-9_]+)|step=revert brief=(\S+) supersedes=(T[0-9A-Za-z.-]+_brief-[34]\.md|none)|step=review)$",
+    r"^T([0-9A-Za-z.-]+): halt review=([2-5]) reason=([a-z][a-z-]*)$",
+    r"^PLAN: sha256=[0-9a-f]{64} source_sha256=[0-9a-f]{64}$",
+    r"^FINAL: (pass|issues) evidence=.+ state=[0-9a-f]{64}$",
+    r"^ARCHIVE: (start|failed|Ruling:) .+$",
+)
+(
+    _HEADER,
+    _START,
+    _VERDICT,
+    _RULING,
+    _RETRY,
+    _HALT,
+    _PLAN_PIN,
+    _FINAL,
+    _ARCHIVE,
+) = (re.compile(p) for p in LEDGER_PATTERN_TEXTS)
+
+_PIN_HASHES = re.compile(r"^PLAN: sha256=([0-9a-f]{64}) source_sha256=([0-9a-f]{64})$")
+_FINAL_STATUS = re.compile(r"^FINAL: (pass|issues) ")
+
+
+@dataclass(frozen=True)
+class TaskCounts:
+    total: int
+    complete: int
+    open: int
+    blocked: int
+    ruled: int
+    retrying: int
+    unstarted: int
+
+
+@dataclass(frozen=True)
+class LedgerFacts:
+    """What one ledger text says. ``state`` is ``ok`` or ``unknown`` (then ``reason`` is set)."""
+
+    state: str
+    reason: str | None
+    bad_line: int | None
+    counts: TaskCounts | None
+    task_ids: tuple[str, ...] = ()
+    done_ids: tuple[str, ...] = ()
+    started: bool = False  # at least one ``T<id>: start`` line
+    pin: tuple[str, str] | None = None  # the latest PLAN pin: (plan sha, source sha)
+    final_pass: bool = (
+        False  # a ``FINAL: pass`` line after the last task or PLAN record
+    )
+    archive_marker: bool = False  # any ARCHIVE line
+    retries: int = 0  # retry lines with ``step=open`` (one per retry attempt)
+
+
+def _unknown(reason: str, line: int | None) -> LedgerFacts:
+    return LedgerFacts(state="unknown", reason=reason, bad_line=line, counts=None)
+
+
+class _Task:
+    __slots__ = (
+        "last_start",
+        "last_verdict",
+        "last_status",
+        "last_record",
+        "blocked_seen",
+        "ruling_after_block",
+        "ruled",
+    )
+
+    def __init__(self) -> None:
+        self.last_start: int | None = None
+        self.last_verdict: int | None = None
+        self.last_status: str | None = None
+        self.last_record: str | None = (
+            None  # verdict-blocked | verdict-complete | retry | halt | start
+        )
+        self.blocked_seen = False
+        self.ruling_after_block = False
+        self.ruled = False
+
+
+def parse_ledger(text: str | bytes) -> LedgerFacts:
+    """Parse one ledger text. Pure and total: it never raises.
+
+    Strict UTF-8 and one terminating newline; every line must match one of the nine
+    patterns. A line that matches none gives ``ledger-nonconforming`` with its line number
+    and no counts; a last line without its newline gives ``ledger-truncated``; text over
+    ``LEDGER_BOUND_BYTES`` gives ``ledger-over-bound``.
+    """
+    try:
+        raw = text.encode("utf-8") if isinstance(text, str) else bytes(text)
+    except (UnicodeError, TypeError, ValueError):
+        return _unknown("ledger-nonconforming", 1)
+    if len(raw) > LEDGER_BOUND_BYTES:
+        return _unknown("ledger-over-bound", None)
+    lines_raw = raw.split(b"\n")
+    if lines_raw and lines_raw[-1] == b"":
+        lines_raw.pop()
+        terminated = True
+    else:
+        terminated = False
+    if not lines_raw:
+        return _unknown("ledger-truncated", None)
+    lines: list[str] = []
+    for number, chunk in enumerate(lines_raw, 1):
+        try:
+            lines.append(chunk.decode("utf-8"))
+        except UnicodeDecodeError:
+            return _unknown("ledger-nonconforming", number)
+
+    tasks: dict[str, _Task] = {}
+    pin: tuple[str, str] | None = None
+    started = False
+    archive_marker = False
+    retries = 0
+    final_pass = False
+    last_task_or_pin = -1
+    final_at = -1
+    for number, line in enumerate(lines, 1):
+        if _HEADER.match(line):
+            continue
+        if _PLAN_PIN.match(line):
+            m = _PIN_HASHES.match(line)
+            assert m is not None
+            pin = (m.group(1), m.group(2))
+            last_task_or_pin = number
+            continue
+        if _FINAL.match(line):
+            fm = _FINAL_STATUS.match(line)
+            final_pass = bool(fm and fm.group(1) == "pass")
+            final_at = number
+            continue
+        if _ARCHIVE.match(line):
+            archive_marker = True
+            continue
+        m = _START.match(line)
+        if m:
+            task = tasks.setdefault(m.group(1), _Task())
+            task.last_start = number
+            task.last_record = "start"
+            task.blocked_seen = False
+            task.ruling_after_block = False
+            started = True
+            last_task_or_pin = number
+            continue
+        m = _VERDICT.match(line)
+        if m:
+            task = tasks.setdefault(m.group(1), _Task())
+            task.last_verdict = number
+            task.last_status = m.group(2)
+            task.last_record = "verdict-" + m.group(2)
+            if m.group(2) == "blocked":
+                task.blocked_seen = True
+                task.ruling_after_block = False
+            else:
+                task.ruled = task.blocked_seen and task.ruling_after_block
+            last_task_or_pin = number
+            continue
+        m = _RULING.match(line)
+        if m:
+            task = tasks.setdefault(m.group(1), _Task())
+            if task.blocked_seen:
+                task.ruling_after_block = True
+            task.last_record = (
+                "ruling"  # neither blocked nor retrying until the next record
+            )
+            last_task_or_pin = number
+            continue
+        m = _RETRY.match(line)
+        if m:
+            task = tasks.setdefault(m.group(1), _Task())
+            task.last_record = "retry"
+            if "step=open" in line:
+                retries += 1
+            last_task_or_pin = number
+            continue
+        m = _HALT.match(line)
+        if m:
+            task = tasks.setdefault(m.group(1), _Task())
+            task.last_record = "halt"
+            last_task_or_pin = number
+            continue
+        if not terminated and number == len(lines):
+            return _unknown(
+                "ledger-truncated", number
+            )  # a cut last line matches no pattern
+        return _unknown("ledger-nonconforming", number)
+    if not terminated:
+        return _unknown("ledger-truncated", len(lines))
+
+    done: list[str] = []
+    blocked = retrying = ruled = unstarted = 0
+    for task_id, t in tasks.items():
+        is_done = (
+            t.last_status == "complete"
+            and t.last_verdict is not None
+            and (t.last_start is None or t.last_start < t.last_verdict)
+        )
+        if is_done:
+            done.append(task_id)
+            if t.last_start is None:
+                unstarted += 1
+            if t.ruled:
+                ruled += 1
+        elif t.last_record in ("verdict-blocked", "halt"):
+            blocked += 1
+        elif t.last_record == "retry":
+            retrying += 1
+    total = len(tasks)
+    counts = TaskCounts(
+        total=total,
+        complete=len(done),
+        open=total - len(done),
+        blocked=blocked,
+        ruled=ruled,
+        retrying=retrying,
+        unstarted=unstarted,
+    )
+    return LedgerFacts(
+        state="ok",
+        reason=None,
+        bad_line=None,
+        counts=counts,
+        task_ids=tuple(tasks),
+        done_ids=tuple(done),
+        started=started,
+        pin=pin,
+        final_pass=final_pass and final_at > last_task_or_pin,
+        archive_marker=archive_marker,
+        retries=retries,
+    )
diff --git a/tests/test_progress.py b/tests/test_progress.py
index d62fd0b4d..74c2123a4 100644
--- a/tests/test_progress.py
+++ b/tests/test_progress.py
@@ -2,13 +2,17 @@
 
 from __future__ import annotations
 
+import ast
 import copy
 import json
+import re
 from pathlib import Path
 
 import pytest
 from jsonschema import Draft7Validator
 
+from superclaude.contracts import progress
+
 REPO = Path(__file__).resolve().parents[1]
 SCHEMA_PATH = REPO / "src" / "superclaude" / "contracts" / "progress.schema.json"
 
@@ -169,3 +173,194 @@ def test_schema_text_names_no_report_entry_work_report_or_session_id() -> None:
         "sessionid",
     ):
         assert banned not in text, banned
+
+
+# --------------------------------------------------------------------------- Task 2: ledger parser
+
+PROGRESS_PY = REPO / "src" / "superclaude" / "contracts" / "progress.py"
+LEDGER_MD = (
+    REPO
+    / "src"
+    / "superclaude"
+    / "skills"
+    / "sc-implement-protocol"
+    / "refs"
+    / "ledger.md"
+)
+SHA = "0" * 40
+HEADER = "# implement ledger — source: ./plan.md — created: 2026-12-23T00:00:00Z"
+PIN = "PLAN: sha256=" + "a" * 64 + " source_sha256=" + "b" * 64
+
+
+def _start(n: str) -> str:
+    return f"T{n}: start sha={SHA}"
+
+
+def _done(n: str, status: str = "complete", verdict: str = "compliant") -> str:
+    return (
+        f"T{n}: {status} verdict={verdict} ac=T{n}.AC1 evidence=a.py:1,T{n}.AC1@a.py:1 "
+        "extras=lint:skip,typecheck:skip,test:skip files=a.py"
+    )
+
+
+def _ruling(n: str) -> str:
+    return f"T{n}: Ruling: accept it — because — cost-if-wrong: none"
+
+
+def _retry(n: str) -> str:
+    return f"T{n}: retry n=3 step=open checkpoint={SHA} tier=T2Model02"
+
+
+def _ledger(*records: str, header: bool = True) -> str:
+    rows = ([HEADER] if header else []) + list(records)
+    return "\n".join(rows) + "\n"
+
+
+def test_four_task_ledger_counts_and_is_repeatable() -> None:
+    text = _ledger(
+        PIN,
+        _start("1"), _done("1"),
+        _start("2"), _done("2"),
+        _start("3"), _done("3", "blocked", "missing"),
+        _start("4"), _done("4", "blocked", "missing"), _retry("4"),
+    )  # fmt: skip
+    first = progress.parse_ledger(text)
+    assert first.state == "ok" and first.reason is None
+    counts = first.counts
+    assert counts is not None
+    assert (counts.total, counts.complete, counts.open) == (4, 2, 2)
+    assert (counts.blocked, counts.retrying) == (1, 1)
+    assert progress.parse_ledger(text) == first
+    assert first.retries == 1 and first.started and first.pin == ("a" * 64, "b" * 64)
+
+
+def test_bookkeeping_records_are_legal_and_add_no_task_fact() -> None:
+    final = "FINAL: pass evidence=a.py:1 state=" + "c" * 64
+    archive = "ARCHIVE: start id=TASK-WF-x-20261223-000000 token=0123456789abcdef"
+    text = _ledger(PIN, _start("1"), _done("1"), final, archive)
+    facts = progress.parse_ledger(text)
+    assert facts.state == "ok"
+    assert facts.counts is not None and facts.counts.total == 1
+    assert facts.final_pass and facts.archive_marker
+    # a task record after the FINAL makes it stale
+    stale = progress.parse_ledger(
+        _ledger(PIN, _start("1"), _done("1"), final, _start("2"))
+    )
+    assert stale.state == "ok" and not stale.final_pass
+
+
+def test_task_state_rules() -> None:
+    twice = progress.parse_ledger(_ledger(_start("1"), _done("1"), _done("1")))
+    assert twice.counts is not None and (twice.counts.total, twice.counts.complete) == (
+        1,
+        1,
+    )
+    reopened = progress.parse_ledger(_ledger(_start("1"), _done("1"), _start("1")))
+    assert reopened.counts is not None and reopened.counts.complete == 0
+    orphan = progress.parse_ledger(_ledger(_done("7")))
+    assert orphan.counts is not None
+    assert (orphan.counts.complete, orphan.counts.unstarted) == (1, 1)
+    ruled = progress.parse_ledger(
+        _ledger(_start("2"), _done("2", "blocked", "missing"), _ruling("2"), _done("2", "complete", "missing"))
+    )  # fmt: skip
+    assert ruled.counts is not None
+    assert (ruled.counts.complete, ruled.counts.ruled, ruled.counts.blocked) == (
+        1,
+        1,
+        0,
+    )
+    unruled = progress.parse_ledger(
+        _ledger(_start("3"), _done("3", "blocked", "missing"))
+    )
+    assert (
+        unruled.counts is not None
+        and unruled.counts.blocked == 1
+        and unruled.counts.ruled == 0
+    )
+    retry_after_block = progress.parse_ledger(
+        _ledger(_start("4"), _done("4", "blocked", "missing"), _retry("4"))
+    )
+    assert retry_after_block.counts is not None
+    assert (retry_after_block.counts.retrying, retry_after_block.counts.blocked) == (
+        1,
+        0,
+    )
+    halted = progress.parse_ledger(
+        _ledger(_start("5"), "T5: halt review=2 reason=budget")
+    )
+    assert halted.counts is not None and halted.counts.blocked == 1
+    # a Ruling is the last record: the task is open, neither blocked nor retrying
+    ruled_block = progress.parse_ledger(
+        _ledger(_start("6"), _done("6", "blocked", "missing"), _ruling("6"))
+    )
+    assert ruled_block.counts is not None
+    assert (ruled_block.counts.blocked, ruled_block.counts.open) == (0, 1)
+    ruled_halt = progress.parse_ledger(
+        _ledger(_start("7"), "T7: halt review=2 reason=budget", _ruling("7"))
+    )
+    assert ruled_halt.counts is not None and ruled_halt.counts.blocked == 0
+
+
+def test_cut_last_line_is_truncated_and_a_stray_line_is_nonconforming() -> None:
+    full = _ledger(_start("1"), _done("1"))
+    cut = full[:-9]
+    truncated = progress.parse_ledger(cut)
+    assert (truncated.state, truncated.reason, truncated.counts) == (
+        "unknown",
+        "ledger-truncated",
+        None,
+    )
+    assert progress.parse_ledger("").reason == "ledger-truncated"
+    stray = _ledger(_start("1"), "T28-followup: note")
+    bad = progress.parse_ledger(stray)
+    assert (bad.reason, bad.bad_line, bad.counts) == ("ledger-nonconforming", 3, None)
+    assert progress.parse_ledger(b"\xff\xfe\n").reason == "ledger-nonconforming"
+    over = progress.parse_ledger("x" * (progress.LEDGER_BOUND_BYTES + 1))
+    assert over.reason == "ledger-over-bound"
+
+
+def _fenced_pattern_lines(markdown: str) -> list[str]:
+    lines, fenced = [], False
+    for line in markdown.splitlines():
+        if line.startswith("```"):
+            fenced = not fenced
+        elif fenced and line.startswith("^"):
+            lines.append(line)
+    return lines
+
+
+def _pin_drift(patterns: tuple[str, ...], markdown: str) -> list[str]:
+    """Patterns that no fenced pattern line of the ledger grammar equals."""
+    grammar = set(_fenced_pattern_lines(markdown))
+    return [p for p in patterns if p not in grammar]
+
+
+def test_the_nine_patterns_equal_the_grammar_of_ledger_md() -> None:
+    markdown = LEDGER_MD.read_text(encoding="utf-8")
+    patterns = progress.LEDGER_PATTERN_TEXTS
+    assert len(patterns) == 9 and len(_fenced_pattern_lines(markdown)) == 9
+    assert _pin_drift(patterns, markdown) == []
+
+
+@pytest.mark.parametrize("index", range(9))
+def test_the_pin_fails_when_one_pattern_drifts(index: int) -> None:
+    markdown = LEDGER_MD.read_text(encoding="utf-8")
+    patterns = list(progress.LEDGER_PATTERN_TEXTS)
+    patterns[index] = (
+        patterns[index].replace("[0-9a-f]", "[0-9a-g]").replace("T(", "t(") + "x"
+    )
+    assert _pin_drift(tuple(patterns), markdown) == [patterns[index]]
+
+
+def test_producer_imports_nothing_from_cli_skills_or_the_observer() -> None:
+    tree = ast.parse(PROGRESS_PY.read_text(encoding="utf-8"))
+    imported: list[str] = []
+    for node in ast.walk(tree):
+        if isinstance(node, ast.Import):
+            imported += [a.name for a in node.names]
+        elif isinstance(node, ast.ImportFrom):
+            imported.append(node.module or "")
+    for name in imported:
+        assert not re.match(r"superclaude\.(cli|skills)", name), name
+        assert "archive_workspace" not in name and "unattended_report" not in name, name
+        assert "observe" not in name and "sweep" not in name, name


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Q2b: src/superclaude/contracts/progress.py is a new module. A Grep for contracts.progress, LedgerFacts and parse_ledger finds no importer of it in src or tests; the only other parse_ledger is an unrelated function inside the skill script src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py, which does not import this module. Nothing depends on it yet.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/contracts/progress.py b/src/superclaude/contracts/progress.py
index 692820798..6d364cf70 100644
--- a/src/superclaude/contracts/progress.py
+++ b/src/superclaude/contracts/progress.py
@@ -195,6 +195,9 @@ def parse_ledger(text: str | bytes) -> LedgerFacts:
             task = tasks.setdefault(m.group(1), _Task())
             if task.blocked_seen:
                 task.ruling_after_block = True
+            task.last_record = (
+                "ruling"  # neither blocked nor retrying until the next record
+            )
             last_task_or_pin = number
             continue
         m = _RETRY.match(line)
diff --git a/tests/test_progress.py b/tests/test_progress.py
index 964070d7d..74c2123a4 100644
--- a/tests/test_progress.py
+++ b/tests/test_progress.py
@@ -289,6 +289,16 @@ def test_task_state_rules() -> None:
         _ledger(_start("5"), "T5: halt review=2 reason=budget")
     )
     assert halted.counts is not None and halted.counts.blocked == 1
+    # a Ruling is the last record: the task is open, neither blocked nor retrying
+    ruled_block = progress.parse_ledger(
+        _ledger(_start("6"), _done("6", "blocked", "missing"), _ruling("6"))
+    )
+    assert ruled_block.counts is not None
+    assert (ruled_block.counts.blocked, ruled_block.counts.open) == (0, 1)
+    ruled_halt = progress.parse_ledger(
+        _ledger(_start("7"), "T7: halt review=2 reason=budget", _ruling("7"))
+    )
+    assert ruled_halt.counts is not None and ruled_halt.counts.blocked == 0
 
 
 def test_cut_last_line_is_truncated_and_a_stray_line_is_nonconforming() -> None:

Earlier blocking findings of this start (empty on the first review): 
F2.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/contracts/progress.py:193-199 anchor="follows section 4.2 of `./source.md`" chk=n,n,n,y family=ledger-last-record fix=in the Ruling branch set task.last_record to "ruling", so a task whose last record is a Ruling is neither blocked nor retrying; add tests: start, blocked, Ruling gives blocked 0, and start, halt, Ruling gives blocked 0 covers="follows section 4.2 of `./source.md`" first=A1 origin=new: The Ruling branch never updates last_record, so a task that is blocked and then has a Ruling (no complete yet) still counts as blocked, but section 4.2 names Ruling as a last-record kind, which makes the task open and not blocked.

Saved-probe re-check hit locations (may be empty): 
98:        "last_record",
108:        self.last_record
174:            task.last_record = "start"
185:            task.last_record = "verdict-" + m.group(2)
198:            task.last_record = (
206:            task.last_record = "retry"
214:            task.last_record = "halt"
239:        elif t.last_record in ("verdict-blocked", "halt")
241:        elif t.last_record == "retry"


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
