1b32c557eb39bb99ac6c7413b48964213eb6a97f
Review one task for spec compliance.

Task brief: 
## Task 3: Implement plan task ids and package measurement

Depends on: Task 2

In `src/superclaude/contracts/progress.py` add the frozen dataclass `PackageFacts` (the package result of section 3.1 of `./source.md`, used here first; R2:F11), `plan_task_ids(plan_text)` and `measure_package(...)` (which returns `PackageFacts`) as in section 4.3 of `./source.md`. Task ids come from a re-implementation of `_TASK_HEADING` (defined at `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:68`: `^#{2,6}\s+(?:Task\s+|T)([0-9][0-9A-Za-z.-]*?)(?::|\s|$)`, multi-line) and are returned without the `T` prefix so they compare directly with ledger ids. A package is measured only when it is managed (front matter `schema: workflow-plan/1.2` and `slug` equal to the package id, and a contract file present); otherwise reason `unsupported-plan` with null counts. Pins: before the first start line a differing hash is a legal re-pin; after it the latest `PLAN:` pin must equal the plan hash and source hash passed in, else state `conflict` with reason `plan-changed` or `source-changed` and null counts. Duplicate headings and ledger ids outside the plan give `conflict`; a valid plan with no ledger means zero complete. Compute `open = total - done` and the `phase` values `not-started`, `running`, `blocked`, `awaiting-final`, `complete`, `archived`. Add the parity test T31 in `tests/test_progress.py`: the same fixture packages run through the producer, `unattended_report.py` and `archive_workspace.py` (both in `src/superclaude/skills/sc-implement-protocol/scripts/`, imported only by the test) give the same task sets, done ids and pin verdicts, and the known orphan-completion difference is asserted, not hidden.

Covers: REQ-1099002

Acceptance criteria:
- T3.AC1: A plan with an empty set of task headings or with only checkbox lines gives null counts and stage index null, never `0 tasks` and never stage 3; a checkbox-only research file gives reason `unsupported-plan`.
- T3.AC2: A plan hash that differs from the pin before the first start line is a legal re-pin and counts are shown; a plan or source change after the first start gives `conflict` with null counts and never an old numerator over a new denominator.
- T3.AC3: A ledger over 2 MiB gives reason `ledger-over-bound` and unknown counts; it is never counted from its tail.
- T3.AC4: A task is running (D-002) when its latest start has no later verdict; a `retrying` task counts as running. `blocked` is any blocked task and no running task (section 4.3 of `./source.md`).
- T3.AC5: A four-task plan with two completed tasks, one blocked and one untouched (no ledger record at all) gives total 4, complete 2, open 2 and phase `blocked` (D-002); a second fixture with two completed tasks, one started task with no verdict and one untouched task gives phase `running`, and the same fixture with the started task replaced by a `retrying` task also gives `running` (D-002); all four complete with no `FINAL:` line gives phase `awaiting-final`.
- T3.AC6: The parity test passes on the fixture set and records the orphan-completion difference between the producer and the archive helper.
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: 1b32c557eb39bb99ac6c7413b48964213eb6a97f
Diff against the start snapshot: 
diff --git a/src/superclaude/contracts/progress.py b/src/superclaude/contracts/progress.py
index 6d364cf70..640da59ea 100644
--- a/src/superclaude/contracts/progress.py
+++ b/src/superclaude/contracts/progress.py
@@ -13,6 +13,7 @@ below are re-implemented from it and a test pins each one to that file.
 
 from __future__ import annotations
 
+import hashlib
 import re
 from dataclasses import dataclass
 
@@ -84,6 +85,9 @@ class LedgerFacts:
     )
     archive_marker: bool = False  # any ARCHIVE line
     retries: int = 0  # retry lines with ``step=open`` (one per retry attempt)
+    running: int = (
+        0  # tasks whose latest start has no later verdict, plus retrying tasks
+    )
 
 
 def _unknown(reason: str, line: int | None) -> LedgerFacts:
@@ -223,7 +227,7 @@ def parse_ledger(text: str | bytes) -> LedgerFacts:
         return _unknown("ledger-truncated", len(lines))
 
     done: list[str] = []
-    blocked = retrying = ruled = unstarted = 0
+    blocked = retrying = ruled = unstarted = started_open = 0
     for task_id, t in tasks.items():
         is_done = (
             t.last_status == "complete"
@@ -240,6 +244,10 @@ def parse_ledger(text: str | bytes) -> LedgerFacts:
             blocked += 1
         elif t.last_record == "retry":
             retrying += 1
+        elif t.last_start is not None and (
+            t.last_verdict is None or t.last_verdict < t.last_start
+        ):
+            started_open += 1
     total = len(tasks)
     counts = TaskCounts(
         total=total,
@@ -262,4 +270,178 @@ def parse_ledger(text: str | bytes) -> LedgerFacts:
         final_pass=final_pass and final_at > last_task_or_pin,
         archive_marker=archive_marker,
         retries=retries,
+        running=started_open + retrying,
+    )
+
+
+# --------------------------------------------------------------------------- plan and package
+
+# Re-implemented from ``_TASK_HEADING`` of the archive helper (a parity test compares them).
+_TASK_HEADING = re.compile(
+    r"^#{2,6}\s+(?:Task\s+|T)([0-9][0-9A-Za-z.-]*?)(?::|\s|$)", re.M
+)
+_FRONT = re.compile(r"^---\n(.*?)\n---\n", re.S)
+
+PHASES = (
+    "not-started",
+    "running",
+    "blocked",
+    "awaiting-final",
+    "complete",
+    "archived",
+)
+
+
+@dataclass(frozen=True)
+class PackageFacts:
+    """The package result (section 3.1 of the design): counts, state and reason, never a percent.
+
+    Unknown is ``tasks`` None plus a ``reason``; ``phase`` is then ``not-started`` because the
+    closed ``phase`` enum has no null.
+    """
+
+    package_key: str
+    plan_revision: str
+    source_revision: str
+    input_revision: str
+    stage_index: int | None
+    phase: str
+    state: str  # ok | unknown | conflict | error
+    reason: str | None
+    tasks: TaskCounts | None
+    spec: tuple[int, int] | None = None
+
+
+def plan_task_ids(plan_text: str) -> tuple[tuple[str, ...], str | None]:
+    """Task ids of a managed plan, without the ``T`` prefix so they compare with ledger ids.
+
+    Returns ``(ids, reason)``: reason ``unsupported-plan`` when the plan has no task heading
+    (a checkbox-only file included) and ``duplicate-task-id`` when a heading repeats.
+    """
+    if not isinstance(plan_text, str):
+        return (), "unsupported-plan"
+    ids = tuple(m.group(1) for m in _TASK_HEADING.finditer(plan_text))
+    if not ids:
+        return (), "unsupported-plan"
+    if len(set(ids)) != len(ids):
+        return ids, "duplicate-task-id"
+    return ids, None
+
+
+def _front_matter(text: str) -> dict[str, str]:
+    m = _FRONT.match(text)
+    out: dict[str, str] = {}
+    if m:
+        for line in m.group(1).splitlines():
+            key, sep, value = line.partition(":")
+            if sep and not line.startswith((" ", "-", "#")):
+                out[key.strip()] = value.strip().strip("\"'")
+    return out
+
+
+def _digest(*parts: str) -> str:
+    return hashlib.sha256("\n".join(parts).encode("utf-8")).hexdigest()[:16]
+
+
+def _phase(counts: TaskCounts, ledger: LedgerFacts, archived: bool) -> str:
+    if archived:
+        return "archived"
+    if counts.total > 0 and counts.open == 0:
+        return "complete" if ledger.final_pass else "awaiting-final"
+    if ledger.running > 0:
+        return "running"
+    if counts.blocked > 0:
+        return "blocked"
+    if not ledger.started and counts.complete == 0:
+        return "not-started"
+    return "running"  # started, some tasks done, none running or blocked right now
+
+
+def measure_package(
+    *,
+    package_key: str,
+    plan_text: str,
+    plan_sha: str,
+    source_sha: str,
+    ledger_text: str | None,
+    ledger_failed: str | None,
+    contract_present: bool = True,
+    archived: bool = False,
+) -> PackageFacts:
+    """Measure one package from the text of its files; pure, never raises.
+
+    ``ledger_failed`` is the reason the caller could not read the ledger (for example
+    ``ledger-over-bound``); the package is then unknown. A package is measured only when it
+    is managed (front matter ``schema: workflow-plan/1.2``, ``slug`` equal to the package id
+    and a contract file present), otherwise ``unsupported-plan``.
+    """
+    ledger_bytes = ledger_text if isinstance(ledger_text, str) else ""
+    revisions = {
+        "plan_revision": plan_sha[:16],
+        "source_revision": source_sha[:16],
+        "input_revision": _digest(plan_sha, source_sha, _digest(ledger_bytes)),
+    }
+
+    def unknown(state: str, reason: str) -> PackageFacts:
+        return PackageFacts(
+            package_key=package_key,
+            stage_index=None,
+            phase="not-started",
+            state=state,
+            reason=reason,
+            tasks=None,
+            **revisions,
+        )
+
+    front = _front_matter(plan_text) if isinstance(plan_text, str) else {}
+    if (
+        front.get("schema") != "workflow-plan/1.2"
+        or front.get("slug") != package_key
+        or not contract_present
+    ):
+        return unknown("unknown", "unsupported-plan")
+    ids, reason = plan_task_ids(plan_text)
+    if reason == "duplicate-task-id":
+        return unknown("conflict", reason)
+    if reason is not None:
+        return unknown("unknown", reason)
+    if ledger_failed is not None:
+        return unknown("unknown", ledger_failed)
+    if ledger_text is None:
+        counts = TaskCounts(len(ids), 0, len(ids), 0, 0, 0, 0)
+        ledger = LedgerFacts("ok", None, None, counts)
+    else:
+        ledger = parse_ledger(ledger_text)
+        if ledger.state != "ok" or ledger.counts is None:
+            return unknown("unknown", ledger.reason or "ledger-nonconforming")
+        if not set(ledger.task_ids) <= set(ids):
+            return unknown("conflict", "unknown-task-id")
+        if ledger.started:
+            if ledger.pin is None:
+                return unknown("unknown", "ledger-nonconforming")
+            if ledger.pin[0] != plan_sha:
+                return unknown("conflict", "plan-changed")
+            if ledger.pin[1] != source_sha:
+                return unknown("conflict", "source-changed")
+    done = len(ledger.done_ids)
+    base = ledger.counts
+    assert base is not None
+    counts = TaskCounts(
+        total=len(ids),
+        complete=done,
+        open=len(ids) - done,
+        blocked=base.blocked,
+        ruled=base.ruled,
+        retrying=base.retrying,
+        unstarted=base.unstarted,
+    )
+    stage_index = 3 if counts.open == 0 else 2
+    return PackageFacts(
+        package_key=package_key,
+        stage_index=stage_index,
+        phase=_phase(counts, ledger, archived),
+        state="ok",
+        reason=None,
+        tasks=counts,
+        **revisions,
     )
diff --git a/tests/test_progress.py b/tests/test_progress.py
index 74c2123a4..2a079f161 100644
--- a/tests/test_progress.py
+++ b/tests/test_progress.py
@@ -4,8 +4,11 @@ from __future__ import annotations
 
 import ast
 import copy
+import hashlib
+import importlib.util
 import json
 import re
+import sys
 from pathlib import Path
 
 import pytest
@@ -352,6 +355,249 @@ def test_the_pin_fails_when_one_pattern_drifts(index: int) -> None:
     assert _pin_drift(tuple(patterns), markdown) == [patterns[index]]
 
 
+# --------------------------------------------------------------------------- Task 3: plan and package
+
+SLUG = "TASK-WF-testPkg-20261223-000000"
+SOURCE = "# Summary: source\n"
+SCRIPTS = REPO / "src" / "superclaude" / "skills" / "sc-implement-protocol" / "scripts"
+
+
+def _sha(text: str) -> str:
+    return hashlib.sha256(text.encode("utf-8")).hexdigest()
+
+
+def _plan(
+    count: int = 4, *, slug: str = SLUG, schema: str = "workflow-plan/1.2"
+) -> str:
+    head = (
+        f"---\nschema: {schema}\nslug: {slug}\nsource: ./source.md\n---\n\n# Plan\n\n"
+    )
+    body = "".join(
+        f"## Task {i}: step {i}\n\nDo step {i}.\n\n" for i in range(1, count + 1)
+    )
+    return head + "## Phase 1: all\n\n" + body
+
+
+def _pin(plan: str, source: str = SOURCE) -> str:
+    return f"PLAN: sha256={_sha(plan)} source_sha256={_sha(source)}"
+
+
+def _measure(plan: str, ledger: str | None, **kw) -> progress.PackageFacts:
+    args = dict(
+        package_key=SLUG,
+        plan_text=plan,
+        plan_sha=_sha(plan),
+        source_sha=_sha(SOURCE),
+        ledger_text=ledger,
+        ledger_failed=None,
+    )
+    args.update(kw)
+    return progress.measure_package(**args)
+
+
+def test_a_plan_without_task_headings_is_unknown_never_zero_tasks() -> None:
+    empty = _plan(0)
+    checkbox = _plan(0) + "- [ ] first\n- [x] second\n"
+    for plan in (empty, checkbox):
+        facts = _measure(plan, None)
+        assert (facts.state, facts.reason) == ("unknown", "unsupported-plan")
+        assert facts.tasks is None and facts.stage_index is None
+    research = "# Research\n\n- [ ] one\n- [x] two\n"
+    facts = _measure(research, None)
+    assert (facts.reason, facts.tasks, facts.stage_index) == (
+        "unsupported-plan",
+        None,
+        None,
+    )
+    assert progress.plan_task_ids(checkbox) == ((), "unsupported-plan")
+
+
+def test_an_unmanaged_plan_is_unsupported() -> None:
+    wrong_slug = _plan(2, slug="TASK-WF-other-20261223-000000")
+    assert _measure(wrong_slug, None).reason == "unsupported-plan"
+    assert (
+        _measure(_plan(2, schema="workflow-plan/1.1"), None).reason
+        == "unsupported-plan"
+    )
+    assert _measure(_plan(2), None, contract_present=False).reason == "unsupported-plan"
+
+
+def test_pins_a_repin_before_the_first_start_and_a_conflict_after_it() -> None:
+    plan = _plan(3)
+    stale = "PLAN: sha256=" + "e" * 64 + " source_sha256=" + _sha(SOURCE)
+    before = _measure(plan, _ledger(stale))
+    assert before.state == "ok" and before.tasks is not None and before.tasks.total == 3
+    after = _measure(plan, _ledger(stale, _start("1")))
+    assert (after.state, after.reason, after.tasks) == (
+        "conflict",
+        "plan-changed",
+        None,
+    )
+    assert after.stage_index is None
+    other_source = "PLAN: sha256=" + _sha(plan) + " source_sha256=" + "e" * 64
+    changed = _measure(plan, _ledger(other_source, _start("1")))
+    assert (changed.state, changed.reason, changed.tasks) == (
+        "conflict",
+        "source-changed",
+        None,
+    )
+    ok = _measure(plan, _ledger(_pin(plan), _start("1")))
+    assert ok.state == "ok"
+
+
+def test_a_ledger_over_the_bound_is_unknown_and_never_read_from_its_tail() -> None:
+    plan = _plan(2)
+    big = (
+        _ledger(_pin(plan), _start("1"), _done("1")) + "x" * progress.LEDGER_BOUND_BYTES
+    )
+    facts = _measure(plan, big)
+    assert (facts.state, facts.reason, facts.tasks) == (
+        "unknown",
+        "ledger-over-bound",
+        None,
+    )
+    reader = _measure(plan, None, ledger_failed="ledger-over-bound")
+    assert (reader.reason, reader.tasks) == ("ledger-over-bound", None)
+
+
+def test_duplicate_headings_and_foreign_ledger_ids_conflict() -> None:
+    plan = _plan(2) + "## Task 2: again\n\nx\n"
+    facts = _measure(plan, None)
+    assert (facts.state, facts.reason, facts.tasks) == (
+        "conflict",
+        "duplicate-task-id",
+        None,
+    )
+    plan2 = _plan(2)
+    foreign = _measure(plan2, _ledger(_pin(plan2), _start("9"), _done("9")))
+    assert (foreign.state, foreign.reason, foreign.tasks) == (
+        "conflict",
+        "unknown-task-id",
+        None,
+    )
+
+
+def test_phases_and_totals() -> None:
+    plan = _plan(4)
+    pin = _pin(plan)
+    blocked = _measure(
+        plan,
+        _ledger(pin, _start("1"), _done("1"), _start("2"), _done("2"), _start("3"), _done("3", "blocked", "missing")),
+    )  # fmt: skip
+    t = blocked.tasks
+    assert t is not None and (t.total, t.complete, t.open, t.blocked) == (4, 2, 2, 1)
+    assert blocked.phase == "blocked" and blocked.stage_index == 2
+    running = _measure(
+        plan,
+        _ledger(pin, _start("1"), _done("1"), _start("2"), _done("2"), _start("3")),
+    )
+    assert running.phase == "running"
+    retrying = _measure(
+        plan,
+        _ledger(pin, _start("1"), _done("1"), _start("2"), _done("2"), _start("3"), _done("3", "blocked", "missing"), _retry("3")),
+    )  # fmt: skip
+    assert (
+        retrying.phase == "running"
+        and retrying.tasks is not None
+        and retrying.tasks.retrying == 1
+    )
+    all_done = [
+        _start(str(i)) if j == 0 else _done(str(i)) for i in range(1, 5) for j in (0, 1)
+    ]
+    awaiting = _measure(plan, _ledger(pin, *all_done))
+    assert awaiting.phase == "awaiting-final" and awaiting.stage_index == 3
+    final = "FINAL: pass evidence=a.py:1 state=" + "c" * 64
+    assert _measure(plan, _ledger(pin, *all_done, final)).phase == "complete"
+    assert (
+        _measure(plan, _ledger(pin, *all_done, final), archived=True).phase
+        == "archived"
+    )
+    fresh = _measure(plan, _ledger(pin))
+    assert (
+        fresh.phase == "not-started"
+        and fresh.tasks is not None
+        and fresh.tasks.complete == 0
+    )
+    assert _measure(plan, None).phase == "not-started"
+
+
+def _load(name: str):
+    spec = importlib.util.spec_from_file_location(
+        f"ic1099_{name}", SCRIPTS / f"{name}.py"
+    )
+    module = importlib.util.module_from_spec(spec)
+    sys.modules[spec.name] = module
+    spec.loader.exec_module(module)
+    return module
+
+
+def _write_package(root: Path, plan: str, ledger: str) -> Path:
+    pkg = root / SLUG
+    pkg.mkdir()
+    (pkg / f"{SLUG}.md").write_text(plan, encoding="utf-8")
+    (pkg / "source.md").write_text(SOURCE, encoding="utf-8")
+    (pkg / "return-contract.yaml").write_text(
+        f'contract_version: "1.1"\nslug: {SLUG}\nstatus: success\n', encoding="utf-8"
+    )
+    (pkg / "progress.md").write_text(ledger, encoding="utf-8")
+    return pkg
+
+
+def _helper_view(pkg: Path):
+    """What the archive helper reads from a package: task ids, done ids, pin verdict."""
+    aw = _load("archive_workspace")
+    plan = (pkg / f"{SLUG}.md").read_text(encoding="utf-8")
+    tasks = {m.group(1) for m in aw._TASK_HEADING.finditer(plan)}
+    recs = aw._parse_ledger(pkg / "progress.md")
+    latest: dict[str, str] = {}
+    for kind, m, _line in recs:
+        if kind == "start":
+            latest.pop(m.group(1), None)
+        elif kind == "verdict":
+            latest[m.group(1)] = m.group(2)
+    done = {t for t, status in latest.items() if status == "complete"}
+    pins = [m.groups() for kind, m, _ in recs if kind == "plan"]
+    pinned = bool(pins) and pins[-1] == (
+        aw._sha(pkg / f"{SLUG}.md"),
+        aw._sha(pkg / "source.md"),
+    )
+    return tasks, done, "ok" if pinned else "changed"
+
+
+def test_parity_with_the_archive_and_report_helpers(tmp_path: Path) -> None:  # T31
+    aw, ur = _load("archive_workspace"), _load("unattended_report")
+    assert progress._TASK_HEADING.pattern == aw._TASK_HEADING.pattern
+    plan = _plan(3)
+    pin = _pin(plan)
+    fixtures = {
+        "partial": _ledger(pin, _start("1"), _done("1"), _start("2")),
+        "finished": _ledger(pin, *[r for i in "123" for r in (_start(i), _done(i))], "FINAL: pass evidence=a.py:1 state=" + "c" * 64),
+        "blocked-ruled": _ledger(pin, _start("1"), _done("1", "blocked", "missing"), _ruling("1"), _done("1", "complete", "missing")),
+        "orphan": _ledger(pin, _start("1"), _done("1"), _done("2")),
+        "plan-changed": _ledger("PLAN: sha256=" + "e" * 64 + " source_sha256=" + _sha(SOURCE), _start("1"), _done("1")),
+    }  # fmt: skip
+    for name, ledger in fixtures.items():
+        root = tmp_path / name
+        root.mkdir()
+        pkg = _write_package(root, plan, ledger)
+        helper_tasks, helper_done, helper_pin = _helper_view(pkg)
+        records = ur.read_ledger(pkg / "progress.md")
+        report_done = set(ur.ledger_facts(records)["complete"])
+        ids, _ = progress.plan_task_ids(plan)
+        facts = progress.parse_ledger(ledger)
+        mine = _measure(plan, ledger)
+        assert set(ids) == helper_tasks, name
+        assert ("ok" if mine.state == "ok" else "changed") == helper_pin, name
+        if name == "orphan":
+            # the known difference: the archive helper and the producer count a completion
+            # with no start as done, the report helper does not; the producer also reports it
+            assert set(facts.done_ids) == helper_done == {"1", "2"}
+            assert report_done == {"1"}
+            assert mine.tasks is not None and mine.tasks.unstarted == 1
+        else:
+            assert set(facts.done_ids) == helper_done == report_done, name
+
+
 def test_producer_imports_nothing_from_cli_skills_or_the_observer() -> None:
     tree = ast.parse(PROGRESS_PY.read_text(encoding="utf-8"))
     imported: list[str] = []


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed symbols are new or only extended inside the new module src/superclaude/contracts/progress.py (LedgerFacts gained a trailing field with a default; measure_package, plan_task_ids and PackageFacts are new). A Grep for contracts.progress, LedgerFacts, PackageFacts and measure_package finds no importer outside tests/test_progress.py, so no dependent is missing from the diff.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
