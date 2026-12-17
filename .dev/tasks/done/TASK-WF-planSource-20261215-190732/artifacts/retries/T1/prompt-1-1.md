fb7f3566d9750daa63023f552fe6ea912ebb3ac9
Review one task for spec compliance.

Task brief: ## Task 1: Add the standing record, creation marker and state file store

Create the package `src/superclaude/cli/coord_standing/` with `__init__.py` (empty for now) and `store.py`. `store.py` holds the per-project files kept in a state directory (default `${HOME}/.aidev/coordinator-ensure`, overridable by a parameter): the standing record (session id, who started it, when), the creation marker, and the state file `standing-<repo>.state.json` holding `waiting_since` and `last_alert` (times). Pick the record and marker file names here (for example `standing-<repo>.record.json` and `standing-<repo>.marker`) and pin them in tests. Write the record and the state file with `write_atomic` from `src/superclaude/cli/engine/state.py` (:65) and create the marker with an exclusive create (`O_CREAT | O_EXCL`) so exactly one caller wins; reuse `private_umask` (:109) for file modes. Reading a corrupt or unreadable record, marker directory or state file raises one typed error that the decision code maps to `unknown`, and the readers write nothing. The functions are: read and write the record, remove the record, try to create the marker (returns written or already-spent), remove the marker, read and write the state times.

Covers: REQ-1399004

Acceptance criteria:
- `tests/cli/test_coordinator_standing_store.py` passes with `uv run pytest tests/cli/test_coordinator_standing_store.py -v` and shows that the first marker creation succeeds, a second one reports already spent, and two concurrent creations produce exactly one winner (the limit of one automatically created session).
- A corrupt record file, an unparseable state file and an unreadable state directory each raise the typed error and leave the files unchanged (test asserts byte equality before and after).
- The record and state files are written atomically (no `.tmp` file survives a forced failure) and with a private mode; the test checks the mode.
- Removing the record leaves the marker and the state file in place, and removing the marker leaves the record in place.

AC ids (source order): T1.AC1, T1.AC2, T1.AC3, T1.AC4
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: fb7f3566d9750daa63023f552fe6ea912ebb3ac9
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_standing/__init__.py b/src/superclaude/cli/coord_standing/__init__.py
new file mode 100644
index 000000000..6823de329
--- /dev/null
+++ b/src/superclaude/cli/coord_standing/__init__.py
@@ -0,0 +1 @@
+"""``superclaude coordinator-standing``: which coordinator session is the standing one (issue 1399)."""

diff --git a/src/superclaude/cli/coord_standing/store.py b/src/superclaude/cli/coord_standing/store.py
new file mode 100644
index 000000000..5d3d51dfb
--- /dev/null
+++ b/src/superclaude/cli/coord_standing/store.py
@@ -0,0 +1,227 @@
+"""The files of ``superclaude coordinator-standing`` (issue 1399, Task 1).
+
+Three small files per project live in one state directory (default ``${HOME}/.aidev/coordinator-ensure``):
+
+* ``standing-<repo>.record.json``: the standing record (session id, who started it, when);
+* ``standing-<repo>.marker``: the creation marker. It is made with an exclusive create, so exactly one
+  caller wins, and only a person removes it (``clear --marker``);
+* ``standing-<repo>.state.json``: ``waiting_since`` and ``last_alert``, the only state of the alert step.
+
+A record, marker or state file that cannot be read raises ``StandingStateError``; the decision code maps
+it to the answer ``unknown``. The readers write nothing. A repo name that could leave the state directory
+raises ``StandingUsageError`` (a refused argument).
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import re
+import stat
+from datetime import datetime
+from pathlib import Path
+
+from superclaude.cli.engine.clock import iso_utc, parse_time, utc_now
+from superclaude.cli.engine.state import private_umask, write_atomic
+
+RECORD_SCHEMA = "coordinator-standing-record/1"
+STATE_SCHEMA = "coordinator-standing-state/1"
+_REPO_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")
+
+
+class StandingStateError(Exception):
+    """A record, marker or state file (or the folder that holds them) is unreadable, corrupt or not writable."""
+
+
+class StandingUsageError(ValueError):
+    """A refused argument, for example a repo name that is not a plain name."""
+
+
+def default_state_dir() -> Path:
+    """``${HOME}/.aidev/coordinator-ensure``."""
+    return Path.home() / ".aidev" / "coordinator-ensure"
+
+
+def _dir(state_dir: str | os.PathLike | None) -> Path:
+    return Path(state_dir) if state_dir else default_state_dir()
+
+
+def _name(repo: str) -> str:
+    if not isinstance(repo, str) or _REPO_RE.fullmatch(repo) is None:
+        raise StandingUsageError(f"not a plain repo name: {repo!r}")
+    return repo
+
+
+def record_path(repo: str, state_dir: str | os.PathLike | None = None) -> Path:
+    return _dir(state_dir) / f"standing-{_name(repo)}.record.json"
+
+
+def marker_path(repo: str, state_dir: str | os.PathLike | None = None) -> Path:
+    return _dir(state_dir) / f"standing-{_name(repo)}.marker"
+
+
+def state_path(repo: str, state_dir: str | os.PathLike | None = None) -> Path:
+    return _dir(state_dir) / f"standing-{_name(repo)}.state.json"
+
+
+def _read_json(path: Path) -> dict | None:
+    """The JSON object in ``path``; None when the file does not exist; the typed error for anything else."""
+    try:
+        text = path.read_text(encoding="utf-8")
+    except FileNotFoundError:
+        return None
+    except (OSError, UnicodeDecodeError) as exc:
+        raise StandingStateError(f"{path.name} is unreadable ({type(exc).__name__})") from exc
+    try:
+        data = json.loads(text)
+    except (ValueError, RecursionError) as exc:
+        raise StandingStateError(f"{path.name} is not JSON") from exc
+    if not isinstance(data, dict):
+        raise StandingStateError(f"{path.name} is not a JSON object")
+    return data
+
+
+def _write(path: Path, data: dict) -> None:
+    try:
+        with private_umask():
+            write_atomic(path, data)
+    except OSError as exc:
+        raise StandingStateError(f"{path.name} could not be written ({type(exc).__name__})") from exc
+
+
+# --- the standing record ---------------------------------------------------------------------
+
+
+def read_record(repo: str, state_dir: str | os.PathLike | None = None) -> dict | None:
+    """The standing record (``session_id``, ``started_by``, ``recorded_at``), or None when there is none."""
+    path = record_path(repo, state_dir)
+    data = _read_json(path)
+    if data is None:
+        return None
+    if data.get("schema") != RECORD_SCHEMA:
+        raise StandingStateError(f"{path.name} has an unknown schema")
+    for key in ("session_id", "started_by"):
+        if not isinstance(data.get(key), str) or not data[key]:
+            raise StandingStateError(f"{path.name}: {key} is missing or not a string")
+    if parse_time(data.get("recorded_at")) is None:
+        raise StandingStateError(f"{path.name}: recorded_at is not a time")
+    return data
+
+
+def write_record(
+    repo: str,
+    session_id: str,
+    started_by: str,
+    state_dir: str | os.PathLike | None = None,
+    now: datetime | None = None,
+) -> dict:
+    """Write the standing record atomically (file 0o600) and return it."""
+    if not isinstance(session_id, str) or not session_id.strip():
+        raise StandingUsageError("session id is empty")
+    data = {
+        "schema": RECORD_SCHEMA,
+        "session_id": session_id.strip(),
+        "started_by": started_by,
+        "recorded_at": iso_utc(now or utc_now()),
+    }
+    _write(record_path(repo, state_dir), data)
+    return data
+
+
+def remove_record(repo: str, state_dir: str | os.PathLike | None = None) -> bool:
+    """Remove only the record. True when a file was removed."""
+    return _remove(record_path(repo, state_dir))
+
+
+# --- the creation marker ---------------------------------------------------------------------
+
+
+def marker_spent(repo: str, state_dir: str | os.PathLike | None = None) -> bool:
+    """True when the creation marker exists. An unreadable folder or a marker that is not a plain file raises."""
+    path = marker_path(repo, state_dir)
+    try:
+        mode = os.lstat(path).st_mode
+    except FileNotFoundError:
+        return False
+    except OSError as exc:
+        raise StandingStateError(f"{path.name} cannot be checked ({type(exc).__name__})") from exc
+    if not stat.S_ISREG(mode):
+        raise StandingStateError(f"{path.name} is not a plain file")
+    return True
+
+
+def try_create_marker(
+    repo: str, state_dir: str | os.PathLike | None = None, now: datetime | None = None
+) -> bool:
+    """Create the marker with ``O_CREAT | O_EXCL``. True when this call wrote it, False when it was already spent."""
+    path = marker_path(repo, state_dir)
+    try:
+        with private_umask():
+            path.parent.mkdir(parents=True, exist_ok=True)
+            fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
+    except FileExistsError:
+        return False
+    except OSError as exc:
+        raise StandingStateError(f"{path.name} could not be created ({type(exc).__name__})") from exc
+    try:
+        with os.fdopen(fd, "w", encoding="utf-8") as handle:
+            handle.write(iso_utc(now or utc_now()) + "\n")
+    except OSError as exc:  # the marker exists (it is spent) even if its time could not be written
+        raise StandingStateError(f"{path.name} could not be written ({type(exc).__name__})") from exc
+    return True
+
+
+def remove_marker(repo: str, state_dir: str | os.PathLike | None = None) -> bool:
+    """Remove only the marker. True when a file was removed."""
+    return _remove(marker_path(repo, state_dir))
+
+
+def _remove(path: Path) -> bool:
+    try:
+        path.unlink()
+    except FileNotFoundError:
+        return False
+    except OSError as exc:
+        raise StandingStateError(f"{path.name} could not be removed ({type(exc).__name__})") from exc
+    return True
+
+
+# --- the waiting state ------------------------------------------------------------------------
+
+
+def read_times(
+    repo: str, state_dir: str | os.PathLike | None = None
+) -> tuple[datetime | None, datetime | None]:
+    """``(waiting_since, last_alert)`` as aware datetimes; ``(None, None)`` when there is no state file."""
+    path = state_path(repo, state_dir)
+    data = _read_json(path)
+    if data is None:
+        return None, None
+    if data.get("schema") != STATE_SCHEMA:
+        raise StandingStateError(f"{path.name} has an unknown schema")
+    found: list[datetime | None] = []
+    for key in ("waiting_since", "last_alert"):
+        value = data.get(key)
+        if value is None:
+            found.append(None)
+            continue
+        parsed = parse_time(value)
+        if parsed is None:
+            raise StandingStateError(f"{path.name}: {key} is neither null nor a time")
+        found.append(parsed)
+    return found[0], found[1]
+
+
+def write_times(
+    repo: str,
+    waiting_since: datetime | None,
+    last_alert: datetime | None,
+    state_dir: str | os.PathLike | None = None,
+) -> None:
+    """Write ``waiting_since`` and ``last_alert`` atomically (file 0o600); None is written as null."""
+    data = {
+        "schema": STATE_SCHEMA,
+        "waiting_since": iso_utc(waiting_since) if waiting_since else None,
+        "last_alert": iso_utc(last_alert) if last_alert else None,
+    }
+    _write(state_path(repo, state_dir), data)

diff --git a/tests/cli/test_coordinator_standing_store.py b/tests/cli/test_coordinator_standing_store.py
new file mode 100644
index 000000000..08c28f8d9
--- /dev/null
+++ b/tests/cli/test_coordinator_standing_store.py
@@ -0,0 +1,208 @@
+"""Task 1 of issue 1399: the standing record, creation marker and state file store."""
+
+from __future__ import annotations
+
+import os
+import stat
+import threading
+from datetime import datetime, timezone
+
+import pytest
+
+from superclaude.cli.coord_standing import store
+
+NOW = datetime(2026, 12, 15, 12, 0, 0, tzinfo=timezone.utc)
+LATER = datetime(2026, 12, 16, 13, 0, 0, tzinfo=timezone.utc)
+needs_user = pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")
+
+
+def _snapshot(path):
+    return {p.name: p.read_bytes() for p in path.iterdir() if p.is_file()}
+
+
+def test_file_names_are_pinned(tmp_path):
+    assert store.record_path("Repo", tmp_path) == tmp_path / "standing-Repo.record.json"
+    assert store.marker_path("Repo", tmp_path) == tmp_path / "standing-Repo.marker"
+    assert store.state_path("Repo", tmp_path) == tmp_path / "standing-Repo.state.json"
+
+
+@pytest.mark.parametrize("bad", ["", "../x", "a/b", ".hidden", "a b", "x" * 80])
+def test_a_repo_name_that_could_leave_the_folder_is_refused(tmp_path, bad):
+    with pytest.raises(store.StandingUsageError):
+        store.record_path(bad, tmp_path)
+
+
+def test_default_state_dir_is_under_home(monkeypatch, tmp_path):
+    monkeypatch.setenv("HOME", str(tmp_path))
+    assert store.default_state_dir() == tmp_path / ".aidev" / "coordinator-ensure"
+
+
+def test_first_marker_succeeds_and_second_reports_spent(tmp_path):
+    assert store.marker_spent("Repo", tmp_path) is False
+    assert store.try_create_marker("Repo", tmp_path, NOW) is True
+    assert store.marker_spent("Repo", tmp_path) is True
+    assert store.try_create_marker("Repo", tmp_path, NOW) is False
+
+
+def test_two_concurrent_creations_have_exactly_one_winner(tmp_path):
+    results: list[bool] = []
+    barrier = threading.Barrier(8)
+
+    def go():
+        barrier.wait()
+        results.append(store.try_create_marker("Repo", tmp_path))
+
+    threads = [threading.Thread(target=go) for _ in range(8)]
+    for t in threads:
+        t.start()
+    for t in threads:
+        t.join()
+    assert sorted(results) == [False] * 7 + [True]
+
+
+def test_marker_is_private(tmp_path):
+    store.try_create_marker("Repo", tmp_path)
+    assert stat.S_IMODE(store.marker_path("Repo", tmp_path).stat().st_mode) == 0o600
+
+
+def test_record_round_trip_and_private_mode(tmp_path):
+    assert store.read_record("Repo", tmp_path) is None
+    written = store.write_record("Repo", "sess-1", "person", tmp_path, NOW)
+    got = store.read_record("Repo", tmp_path)
+    assert got == written
+    assert got["session_id"] == "sess-1" and got["started_by"] == "person"
+    assert got["recorded_at"] == "2026-12-15T12:00:00Z"
+    path = store.record_path("Repo", tmp_path)
+    assert stat.S_IMODE(path.stat().st_mode) == 0o600
+
+
+def test_state_times_round_trip_private_and_null(tmp_path):
+    assert store.read_times("Repo", tmp_path) == (None, None)
+    store.write_times("Repo", NOW, LATER, tmp_path)
+    assert store.read_times("Repo", tmp_path) == (NOW, LATER)
+    assert stat.S_IMODE(store.state_path("Repo", tmp_path).stat().st_mode) == 0o600
+    store.write_times("Repo", None, None, tmp_path)
+    assert store.read_times("Repo", tmp_path) == (None, None)
+
+
+def test_state_dir_is_private_when_created(tmp_path):
+    target = tmp_path / "new"
+    store.write_record("Repo", "s", "p", target)
+    assert stat.S_IMODE(target.stat().st_mode) == 0o700
+
+
+@pytest.mark.parametrize(
+    "body",
+    [b"{not json", b"[]", b'{"schema": "other/9"}', b'{"schema": "coordinator-standing-record/1"}',
+     b'{"schema": "coordinator-standing-record/1", "session_id": "s", "started_by": "p", "recorded_at": "x"}',
+     b"\xff\xfe"],
+)
+def test_a_corrupt_record_raises_and_changes_nothing(tmp_path, body):
+    path = store.record_path("Repo", tmp_path)
+    path.write_bytes(body)
+    before = _snapshot(tmp_path)
+    with pytest.raises(store.StandingStateError):
+        store.read_record("Repo", tmp_path)
+    assert _snapshot(tmp_path) == before
+
+
+@pytest.mark.parametrize(
+    "body",
+    [b"nope", b"[1]", b'{"schema": "wrong"}',
+     b'{"schema": "coordinator-standing-state/1", "waiting_since": "yesterday", "last_alert": null}'],
+)
+def test_an_unparseable_state_file_raises_and_changes_nothing(tmp_path, body):
+    store.state_path("Repo", tmp_path).write_bytes(body)
+    before = _snapshot(tmp_path)
+    with pytest.raises(store.StandingStateError):
+        store.read_times("Repo", tmp_path)
+    assert _snapshot(tmp_path) == before
+
+
+def test_a_marker_that_is_a_directory_raises(tmp_path):
+    store.marker_path("Repo", tmp_path).mkdir()
+    with pytest.raises(store.StandingStateError):
+        store.marker_spent("Repo", tmp_path)
+    assert store.try_create_marker("Repo", tmp_path) is False  # exclusive create still never overwrites
+
+
+@needs_user
+def test_an_unreadable_state_directory_raises_and_changes_nothing(tmp_path):
+    folder = tmp_path / "state"
+    folder.mkdir()
+    store.write_record("Repo", "s", "p", folder, NOW)
+    store.write_times("Repo", NOW, None, folder)
+    before = _snapshot(folder)
+    folder.chmod(0)
+    try:
+        for call in (
+            lambda: store.read_record("Repo", folder),
+            lambda: store.read_times("Repo", folder),
+            lambda: store.marker_spent("Repo", folder),
+        ):
+            with pytest.raises(store.StandingStateError):
+                call()
+    finally:
+        folder.chmod(0o700)
+    assert _snapshot(folder) == before
+
+
+@needs_user
+def test_an_unwritable_state_directory_raises(tmp_path):
+    folder = tmp_path / "state"
+    folder.mkdir()
+    folder.chmod(0o500)
+    try:
+        with pytest.raises(store.StandingStateError):
+            store.write_record("Repo", "s", "p", folder)
+        with pytest.raises(store.StandingStateError):
+            store.try_create_marker("Repo", folder)
+        with pytest.raises(store.StandingStateError):
+            store.write_times("Repo", NOW, None, folder)
+    finally:
+        folder.chmod(0o700)
+
+
+def test_a_forced_failure_leaves_no_temp_file_and_the_old_file(tmp_path, monkeypatch):
+    store.write_record("Repo", "old", "p", tmp_path, NOW)
+    before = _snapshot(tmp_path)
+
+    def boom(*_a, **_k):
+        raise OSError("disk full")
+
+    monkeypatch.setattr(os, "replace", boom)
+    with pytest.raises(store.StandingStateError):
+        store.write_record("Repo", "new", "p", tmp_path, LATER)
+    with pytest.raises(store.StandingStateError):
+        store.write_times("Repo", NOW, None, tmp_path)
+    assert not [p for p in tmp_path.iterdir() if ".tmp" in p.name]
+    assert _snapshot(tmp_path) == before
+
+
+def test_removing_the_record_keeps_marker_and_state(tmp_path):
+    store.write_record("Repo", "s", "p", tmp_path, NOW)
+    store.try_create_marker("Repo", tmp_path)
+    store.write_times("Repo", NOW, None, tmp_path)
+    assert store.remove_record("Repo", tmp_path) is True
+    assert store.read_record("Repo", tmp_path) is None
+    assert store.marker_spent("Repo", tmp_path) is True
+    assert store.read_times("Repo", tmp_path) == (NOW, None)
+    assert store.remove_record("Repo", tmp_path) is False
+
+
+def test_removing_the_marker_keeps_record_and_state(tmp_path):
+    store.write_record("Repo", "s", "p", tmp_path, NOW)
+    store.try_create_marker("Repo", tmp_path)
+    store.write_times("Repo", NOW, None, tmp_path)
+    assert store.remove_marker("Repo", tmp_path) is True
+    assert store.marker_spent("Repo", tmp_path) is False
+    assert store.read_record("Repo", tmp_path)["session_id"] == "s"
+    assert store.read_times("Repo", tmp_path) == (NOW, None)
+    assert store.remove_marker("Repo", tmp_path) is False
+
+
+def test_repos_do_not_share_files(tmp_path):
+    store.write_record("A", "sa", "p", tmp_path, NOW)
+    store.try_create_marker("A", tmp_path)
+    assert store.read_record("B", tmp_path) is None
+    assert store.marker_spent("B", tmp_path) is False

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
