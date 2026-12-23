9ffafde20afb1eee16d62f7262700ec4d3f27842
Review one task for spec compliance.

Task brief: 
## Task 6: Add the progress field and the bounded input reader to the sweep probes

Depends on: Task 5

Edit `src/superclaude/cli/sweep/models.py`: `WorktreeState` (line 339) gets a trailing field `progress: WorktreeFacts | None = None`, so every existing constructor call stays valid. Edit `src/superclaude/cli/sweep/probes.py`: add `read_progress_inputs(path, packages, changed, branch, budget)` (section 3.3 of `./source.md`) and call it from `_read_worktree` (line 1402) right after `_worktree_state` has the status (line 1429), so both `collect` (line 2050) and `read_worktree` (line 1433) receive the facts. The four exits that go through `_failed_worktree` (lines 1411, 1416, 1421 and 1427; line 1416 is the budget-spent exit) never reach line 1429, so `_failed_worktree` (line 1439) attaches `unknown_worktree(worktree_key, label, reason)` from Task 4, with the key and label taken from the worktree path it already holds (R2:F8), to the state it builds (only the Task 1 `reason` words, D-007: `worktree-not-readable` for the `os.stat` exit and for a failed git call that is not a budget cut, `git-filter-blocked` for the filter exit, `unscanned-budget` for the two budget exits; no free text is published) and starts no new read; `progress` is therefore None only for states built outside `_read_worktree`. The new reads run only after the status was read. It reads, bounded and inside the worktree root, for each bound package its plan, `source.md`, `return-contract.yaml` and `progress.md`, hashes the bytes with SHA-256, and reads the set as a pair with one retry (extending `_stable`, line 793, from one path to a set of paths) and then `conflict`. It reads `.dev/issues/<N>/stage.md`, else `stage.done`, where `<N>` is the `issue-<N>` part of the branch, opened with `O_NOFOLLOW | O_NONBLOCK`, only when it is a regular file, at most 256 bytes, and only when its first line matches `^stage: [a-z][a-z-]{0,31}$`; otherwise the stage word is null with reason `stage-unreadable`, carried in the worktree-level `reason` of Task 1 (R1:F3). When the sweep budget is spent or `git status` was not read, the worktree is `unknown` and coverage becomes `partial`. It runs no process and calls no git beyond the status call that already exists.

Covers: REQ-1099001, REQ-1099003

Acceptance criteria:
- T6.AC1: `uv run pytest tests/sweep -q` passes with no edit to any existing test, which shows that every existing `WorktreeState(...)` construction still works without the new argument; dependents checked: `tests/sweep/test_report.py:219`, `tests/sweep/test_classify.py:2276` and `tests/asks/test_asks.py:1941`.
- T6.AC2: New tests in `tests/sweep/test_probes_allowlist.py` show that a stage file that is a FIFO, a symlink, longer than 256 bytes, has a bad first line, or reads `stage: submit` is handled as stated: the first four give `stage-unreadable`, the last gives the free word `submit`.
- T6.AC3: A plan or ledger that changes between the two reads of the pair gives `conflict` with null counts after exactly one retry.
- T6.AC4: A worktree whose `git status` could not be read, or whose budget is spent, comes back from each of the four `_failed_worktree` exits with unknown facts (`active` null, a reason, coverage `partial`) and with no new read started (a wrapped-`open` check shows no progress read on the budget-spent exit).
- T6.AC5: Start state: none, launch path unchanged: src/superclaude/cli/sweep/module.py:406
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: 9ffafde20afb1eee16d62f7262700ec4d3f27842
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index 3b2c4f175..4306f424d 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -14,9 +14,13 @@ import re
 from dataclasses import dataclass, field
 from datetime import datetime, timedelta
 from pathlib import Path
+from typing import TYPE_CHECKING
 
 from .scope import ProjectScope
 
+if TYPE_CHECKING:  # annotation only: the data model imports no type at run time
+    from superclaude.contracts.progress import WorktreeFacts
+
 JSON_SCHEMA_VERSION = 1
 
 # Shared by ``probes`` (which reads a contract through a row's report folder) and
@@ -354,6 +358,9 @@ class WorktreeState:
     # the status was not read or the value is not available.
     branch: str | None = None
     origin_repo: str | None = None
+    # Issue 1099: the progress facts of this worktree (``superclaude.contracts.progress``); None
+    # for a state built outside ``probes._read_worktree``. A default keeps every constructor call valid.
+    progress: WorktreeFacts | None = None
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 5473222fc..d4596a07c 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -15,6 +15,7 @@ import hashlib
 import json
 import os
 import re
+import stat as stat_codes
 import subprocess
 import threading
 import time
@@ -30,6 +31,7 @@ import yaml
 # Moved to the engine, same object; follow-up FU-5 (section 11 of the issue 1210 design) removes this re-export.
 from superclaude.cli.engine.allowlist import PR_LIST_LIMIT, check_gh, check_inbox_peek
 from superclaude.cli.engine.clock import parse_time
+from superclaude.contracts import progress as progress_contract
 
 from .asks import detect_asks, has_human_reply
 from .models import (
@@ -1399,6 +1401,249 @@ def _filter_blocks_status(path: Path, timeout: float) -> tuple[bool, str | None]
     return any(value in drivers for value in attrs[2::3]), origin
 
 
+# --- Progress inputs (issue 1099) -------------------------------------------------------
+
+_ISSUE_IN_BRANCH = re.compile(r"issue-([0-9]+)")
+_STAGE_LINE = re.compile(r"stage: [a-z][a-z-]{0,31}")
+
+
+def _nofollow_opener(path: str, flags: int) -> int:
+    """``open`` opener: never follow a symlink and never block on a FIFO."""
+    return os.open(path, flags | os.O_NOFOLLOW | os.O_NONBLOCK)
+
+
+def _read_regular(path: Path, root: Path, limit: int) -> bytes:
+    """At most ``limit`` bytes of a regular file inside ``root``.
+
+    Raises ``ReadFailed`` (outside the root, not a regular file, over the limit),
+    ``FileNotFoundError`` or ``OSError`` (a symlink, a directory, no permission).
+    """
+    _check_inside(path, root)
+    with open(path, "rb", opener=_nofollow_opener) as handle:
+        if not stat_codes.S_ISREG(os.fstat(handle.fileno()).st_mode):
+            raise ReadFailed("not a regular file")
+        data = handle.read(limit + 1)
+    if len(data) > limit:
+        raise ReadFailed("over the byte limit")
+    return data
+
+
+def _stat_key_or_none(path: Path) -> tuple[int, int] | None:
+    try:
+        return _stat_key(path)
+    except OSError:
+        return None
+
+
+def _stable_set(
+    paths: list[Path], read: Callable[[], object], budget: Budget | None = None
+) -> object:
+    """``_stable`` for a set of paths: ``read`` runs again once when any file changed meanwhile.
+
+    A second change, or a change with no budget left, is a conflict.
+    """
+    for _ in range(2):
+        before = tuple(_stat_key_or_none(p) for p in paths)
+        result = read()
+        if tuple(_stat_key_or_none(p) for p in paths) == before:
+            return result
+        if budget is not None and budget.spent():
+            break
+    raise ReadFailed("conflict: inconsistent observation")
+
+
+def _iso_utc(mtime_ns: int) -> str:
+    moment = datetime.fromtimestamp(mtime_ns / 1e9, timezone.utc)
+    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+def _conflict_facts(package_key: str) -> "progress_contract.PackageFacts":
+    return progress_contract.PackageFacts(
+        package_key=package_key,
+        plan_revision="",
+        source_revision="",
+        input_revision="",
+        stage_index=None,
+        phase="not-started",
+        state="conflict",
+        reason=None,
+        tasks=None,
+    )
+
+
+def _measure_bound(
+    root: Path, package_id: str, budget: Budget
+) -> tuple["progress_contract.PackageFacts", int, str | None]:
+    """The facts of one bound to-do package, its retry count and its ledger's change time.
+
+    The plan, ``source.md``, the contract and the ledger are read as a set with one retry; a
+    set that keeps changing is a conflict with no counts.
+    """
+    folder = root / ".dev" / "tasks" / "to-do" / package_id
+    names = (f"{package_id}.md", "source.md", CONTRACT_FILE, "progress.md")
+    paths = [folder / name for name in names]
+
+    def read() -> list[tuple[str, bytes | None]]:
+        out: list[tuple[str, bytes | None]] = []
+        for path in paths:
+            try:
+                out.append(
+                    (
+                        "ok",
+                        _read_regular(path, root, progress_contract.LEDGER_BOUND_BYTES),
+                    )
+                )
+            except FileNotFoundError:
+                out.append(("missing", None))
+            except ReadFailed as exc:
+                out.append(("over" if "limit" in str(exc) else "bad", None))
+            except OSError:
+                out.append(("bad", None))
+        return out
+
+    try:
+        got = _stable_set(paths, read, budget)
+    except ReadFailed:
+        return _conflict_facts(package_id), 0, None
+    (plan_s, plan_b), (src_s, src_b), (con_s, _con_b), (led_s, led_b) = got  # type: ignore[misc]
+    plan_text = plan_b.decode("utf-8", "replace") if plan_b is not None else ""
+    ledger_text: str | None = None
+    ledger_failed: str | None = None
+    if led_s == "ok" and led_b is not None:
+        try:
+            ledger_text = led_b.decode("utf-8")
+        except UnicodeDecodeError:
+            ledger_failed = "ledger-nonconforming"
+    elif led_s == "over":
+        ledger_failed = "ledger-over-bound"
+    elif led_s == "bad":
+        ledger_failed = "ledger-nonconforming"
+    facts = progress_contract.measure_package(
+        package_key=package_id,
+        plan_text=plan_text,
+        plan_sha=hashlib.sha256(plan_b or b"").hexdigest(),
+        source_sha=hashlib.sha256(src_b or b"").hexdigest(),
+        ledger_text=ledger_text,
+        ledger_failed=ledger_failed,
+        contract_present=con_s == "ok",
+    )
+    retries = 0
+    if facts.state == "ok" and ledger_text is not None:
+        retries = progress_contract.parse_ledger(ledger_text).retries
+    changed_at = None
+    key = _stat_key_or_none(paths[3])
+    if key is not None:
+        changed_at = _iso_utc(key[1])
+    return facts, retries, changed_at
+
+
+def _read_stage(root: Path, issue: int | None) -> tuple[str | None, str | None]:
+    """``(word, reason)`` of ``.dev/issues/<N>/stage.md``, else ``stage.done``.
+
+    A file that is not a regular file inside the root, a link, over 256 bytes, or whose first
+    line is not ``stage: <word>`` gives no word and the reason ``stage-unreadable``. No file at
+    all gives neither.
+    """
+    if issue is None:
+        return None, None
+    folder = root / ".dev" / "issues" / str(issue)
+    for name in ("stage.md", "stage.done"):
+        try:
+            data = _read_regular(
+                folder / name, root, progress_contract.STAGE_FILE_BOUND_BYTES
+            )
+        except FileNotFoundError:
+            continue
+        except (ReadFailed, OSError):
+            return None, "stage-unreadable"
+        first = data.split(b"\n", 1)[0].decode("utf-8", "replace")
+        if _STAGE_LINE.fullmatch(first):
+            return first[len("stage: ") :], None
+        return None, "stage-unreadable"
+    return None, None
+
+
+def read_progress_inputs(
+    path: Path,
+    packages: tuple[PackageRecord, ...],
+    changed: tuple[str, ...],
+    branch: str | None,
+    budget: Budget,
+) -> "progress_contract.WorktreeFacts":
+    """The progress facts of one worktree whose ``git status`` was read (section 3.3).
+
+    Every read is bounded, inside the worktree root and read-only; no process and no git call
+    is added. A worktree read after the budget is spent is unknown. Never raises.
+    """
+    key = path.name or str(path)
+    try:
+        if budget.spent():
+            return progress_contract.unknown_worktree(key, key, "unscanned-budget")
+        match = _ISSUE_IN_BRANCH.search(branch or "")
+        issue = int(match.group(1)) if match else None
+        facts: list[progress_contract.PackageFacts] = []
+        retries = 0
+        changed_at: str | None = None
+        finished_evidence = False
+        for record in packages:
+            if not _package_active(record, changed):
+                continue
+            if record.location == "done":
+                finished_evidence = True
+                continue
+            package, package_retries, package_changed = _measure_bound(
+                path, record.id, budget
+            )
+            facts.append(package)
+            retries += package_retries
+            if package_changed is not None and (
+                changed_at is None or package_changed > changed_at
+            ):
+                changed_at = package_changed
+        word, stage_reason = _read_stage(path, issue)
+        index, reason = progress_contract.stage_for(word, facts, None)
+        reason = stage_reason or reason
+        unfinished = [
+            f
+            for f in facts
+            if f.state == "ok" and f.phase not in ("complete", "archived")
+        ]
+        ambiguous = any(f.state != "ok" for f in facts)
+        if unfinished:
+            active: bool | None = True
+        elif ambiguous or stage_reason:
+            active = None
+        elif facts or finished_evidence or word is not None:
+            active = False
+        else:
+            active, reason = None, "no-evidence"
+        basis = "ledger+plan" if facts else ("stage-file" if word else "none")
+        return progress_contract.WorktreeFacts(
+            worktree_key=key,
+            label=key,
+            active=active,
+            stage_word=word,
+            stage_index=index,
+            basis=basis,
+            retries=retries,
+            last_change_at=changed_at,
+            steps=(),
+            packages=tuple(facts),
+            reason=reason,
+        )
+    except Exception:  # noqa: BLE001 - one worktree must never stop the sweep
+        return progress_contract.unknown_worktree(key, key, "unread")
+
+
+def _progress_reason(reason: str | None) -> str:
+    """The closed worktree ``reason`` word for the ``unscanned`` text of a failed read."""
+    if reason == "worktree not readable":
+        return "worktree-not-readable"
+    if reason == FILTER_REASON:
+        return "git-filter-blocked"
+    return "unscanned-budget"
+
+
 def _read_worktree(
     path: Path, budget: Budget
 ) -> tuple[WorktreeState, tuple[SourceCoverage, ...]]:
@@ -1427,6 +1672,10 @@ def _read_worktree(
         state, row = _failed_worktree(path, packages, name, reason)
         return state, (row, *package_rows)
     state = _worktree_state(path, parse_status(raw), packages, origin_repo)
+    facts = read_progress_inputs(
+        path, state.packages, state.changed_paths, state.branch, budget
+    )
+    state = replace(state, progress=facts)
     return state, (SourceCoverage(name, "read", None, None), *package_rows)
 
 
@@ -1440,6 +1689,9 @@ def _failed_worktree(
     path: Path, packages: tuple[PackageRecord, ...], name: str, reason: str | None
 ) -> tuple[WorktreeState, SourceCoverage]:
     state = _worktree_state(path, None, packages)
+    key = path.name or str(path)
+    unknown = progress_contract.unknown_worktree(key, key, _progress_reason(reason))
+    state = replace(state, progress=unknown)
     return state, SourceCoverage(name, "unscanned", None, reason)
 
 
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index c48184db6..ee9d5148a 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -4622,3 +4622,203 @@ def test_bind_run_fails_open_when_the_orca_argv_is_refused(
     assert str(exc.value).startswith("Orca unavailable")
     assert not str(exc.value).startswith("no Run bound")
     assert fake_run.calls == []  # no process was started
+
+
+# --- Progress inputs (issue 1099, Task 6) -----------------------------------------------
+
+PKG_ID = "TASK-WF-testPkg-20261223-000000"
+PIN_SOURCE = "# Summary: source\n"
+
+
+def _managed_package(sweep_root, ledger_body: str | None = ""):
+    """A managed to-do package: plan, ``source.md``, contract and a pinned ledger."""
+    import hashlib
+
+    plan = (
+        f"---\nschema: workflow-plan/1.2\nslug: {PKG_ID}\n---\n\n"
+        "## Task 1: one\n\nbody\n\n## Task 2: two\n\nbody\n"
+    )
+    header = "# implement ledger — source: ./plan.md — created: 2026-12-23T00:00:00Z\n"
+    pin = (
+        f"PLAN: sha256={hashlib.sha256(plan.encode()).hexdigest()} "
+        f"source_sha256={hashlib.sha256(PIN_SOURCE.encode()).hexdigest()}\n"
+    )
+    ledger = None if ledger_body is None else header + pin + ledger_body
+    folder = sweep_root.package(PKG_ID, ledger=ledger)
+    (folder / f"{PKG_ID}.md").write_text(plan, encoding="utf-8")
+    (folder / "source.md").write_text(PIN_SOURCE, encoding="utf-8")
+    (folder / "return-contract.yaml").write_text(
+        f'contract_version: "1.1"\nslug: {PKG_ID}\nstatus: success\n', encoding="utf-8"
+    )
+    return folder
+
+
+def _status(patch_git, sweep_root, branch="main", changed=()):
+    body = f"## {branch}\0" + "".join(f"?? {p}\0" for p in changed)
+    patch_git.respond(sweep_root.root, body)
+
+
+def _stage_file(root: Path, kind: str) -> None:
+    folder = root / ".dev" / "issues" / "7"
+    folder.mkdir(parents=True)
+    target = folder / "stage.md"
+    if kind == "fifo":
+        os.mkfifo(target)
+    elif kind == "symlink":
+        real = folder / "real.txt"
+        real.write_text("stage: submit\n", encoding="utf-8")
+        target.symlink_to(real)
+    elif kind == "long":
+        target.write_text("stage: submit\n" + "x" * 300, encoding="utf-8")
+    elif kind == "bad-line":
+        target.write_text("Stage: Submit\n", encoding="utf-8")
+    elif kind == "submit":
+        target.write_text("stage: submit\nsecond line is ignored\n", encoding="utf-8")
+
+
+@pytest.mark.parametrize("kind", ["fifo", "symlink", "long", "bad-line", "submit"])
+def test_the_stage_file_is_read_only_when_it_is_a_short_regular_file(
+    sweep_root, patch_git, clock, kind
+):
+    _stage_file(sweep_root.root, kind)
+    _status(patch_git, sweep_root, branch="issue-7")
+
+    state, _row = probes.read_worktree(sweep_root.root, probes.Budget(clock=clock))
+
+    facts = state.progress
+    assert facts is not None
+    if kind == "submit":
+        assert (facts.stage_word, facts.reason) == ("submit", None)
+        assert facts.active is False  # a stage file alone is finished-or-idle evidence
+    else:
+        assert (facts.stage_word, facts.reason) == (None, "stage-unreadable")
+
+
+def test_a_worktree_with_no_stage_file_and_no_package_has_no_word_and_no_reason(
+    sweep_root, patch_git, clock
+):
+    _status(patch_git, sweep_root, branch="issue-7")
+
+    state, _row = probes.read_worktree(sweep_root.root, probes.Budget(clock=clock))
+
+    assert state.progress.stage_word is None
+    assert state.progress.reason == "no-evidence" and state.progress.active is None
+
+
+def _bound_status(patch_git, sweep_root):
+    _status(
+        patch_git,
+        sweep_root,
+        changed=(f".dev/tasks/to-do/{PKG_ID}/progress.md",),
+    )
+
+
+def test_a_ledger_that_changes_during_the_pair_read_conflicts_after_one_retry(
+    sweep_root, patch_git, clock, monkeypatch
+):
+    folder = _managed_package(sweep_root)
+    _bound_status(patch_git, sweep_root)
+    reads_of_ledger: list[int] = []
+    real = probes._read_regular
+
+    def churning(path, root, limit):
+        data = real(path, root, limit)
+        if path.name == "progress.md" and path.parent == folder:
+            reads_of_ledger.append(1)
+            with open(path, "a", encoding="utf-8") as handle:
+                handle.write("# churn\n")
+        return data
+
+    monkeypatch.setattr(probes, "_read_regular", churning)
+
+    state, _row = probes.read_worktree(sweep_root.root, probes.Budget(clock=clock))
+
+    (package,) = state.progress.packages
+    assert (package.state, package.tasks) == ("conflict", None)
+    assert len(reads_of_ledger) == 2  # the first read and exactly one retry
+
+
+def test_a_set_that_settles_on_the_retry_is_measured(
+    sweep_root, patch_git, clock, monkeypatch
+):
+    folder = _managed_package(sweep_root)
+    _bound_status(patch_git, sweep_root)
+    real = probes._read_regular
+    seen: list[int] = []
+
+    def touch_once(path, root, limit):
+        data = real(path, root, limit)
+        if path.name == "progress.md" and path.parent == folder:
+            seen.append(1)
+            if len(seen) == 1:  # the file changes once, so the retry sees a stable set
+                stamp = path.stat().st_mtime_ns + 5_000_000_000
+                os.utime(path, ns=(stamp, stamp))
+        return data
+
+    monkeypatch.setattr(probes, "_read_regular", touch_once)
+
+    state, _row = probes.read_worktree(sweep_root.root, probes.Budget(clock=clock))
+
+    (package,) = state.progress.packages
+    assert package.state == "ok" and package.tasks is not None
+    assert (package.tasks.total, package.tasks.complete) == (2, 0)
+    assert len(seen) == 2
+
+
+FAILED_EXITS = ["not-readable", "budget-spent", "filter", "git-failed"]
+
+
+@pytest.mark.parametrize("exit_name", FAILED_EXITS)
+def test_each_failed_worktree_exit_gives_unknown_facts_and_starts_no_progress_read(
+    sweep_root, patch_git, clock, monkeypatch, exit_name
+):
+    from superclaude.contracts import progress as progress_contract
+
+    _managed_package(sweep_root)
+    _stage_file(sweep_root.root, "submit")
+    path = sweep_root.root
+    budget = probes.Budget(clock=clock)
+    expected = "unscanned-budget"
+    if exit_name == "not-readable":
+        path = sweep_root.root / "gone"
+        expected = "worktree-not-readable"
+    elif exit_name == "budget-spent":
+        budget = probes.Budget(total_s=0.5, clock=clock)
+    elif exit_name == "filter":
+        monkeypatch.setattr(probes, "_filter_blocks_status", lambda p, t: (True, None))
+        expected = "git-filter-blocked"
+    _status(patch_git, sweep_root, branch="issue-7")
+    if exit_name == "git-failed":
+        patch_git.respond(sweep_root.root, probes.GitCallFailed("exit 128"))
+        expected = "worktree-not-readable"
+    opened: list[str] = []
+    import builtins
+
+    real_open = builtins.open
+
+    def spy(file, *args, **kwargs):
+        opened.append(str(file))
+        return real_open(file, *args, **kwargs)
+
+    monkeypatch.setattr(probes, "open", spy, raising=False)
+
+    state, _row = probes.read_worktree(path, budget)
+
+    facts = state.progress
+    assert facts is not None
+    assert (facts.active, facts.reason, facts.packages) == (None, expected, ())
+    doc = progress_contract.build_document(
+        [facts],
+        producer={"name": "t", "version": "t"},
+        project_key="p",
+        observed_at="2026-12-23T00:00:00Z",
+        generated_at="2026-12-23T00:00:01Z",
+        discovered=1,
+        unreadable=0,
+    )
+    assert doc["coverage"] == "partial" and doc["project"]["unknownWorktrees"] == 1
+    assert not [
+        p
+        for p in opened
+        if p.endswith(("source.md", "stage.md", "return-contract.yaml"))
+    ]


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed symbols are WorktreeState (new trailing field progress with a default), probes._read_worktree, probes._failed_worktree and the new probes helpers. Grep over src: WorktreeState( is constructed only in probes._worktree_state (two places, no new argument needed); _failed_worktree is called from the four exits of _read_worktree (all four now carry unknown facts); _read_worktree is called by read_worktree and by collect (probes.py:2368), both unchanged. Dependents named by the task: tests/sweep/test_report.py:219, tests/sweep/test_classify.py:2276 and tests/asks/test_asks.py:1941 construct WorktreeState without the new argument; the whole of tests/sweep and tests/asks runs 2600 passed with no existing test edited (log: ./artifacts/t6-sweep-tests.log line 84, package .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-001711/artifacts/t6-sweep-tests.log). The report.to_json path does not read WorktreeState.progress yet (Task 9).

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
