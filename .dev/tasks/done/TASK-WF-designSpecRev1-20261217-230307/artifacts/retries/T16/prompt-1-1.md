e4a8f61c1bfd89b5f36e070045041266e429decb
Review one task for spec compliance.

Task brief: ## Task 16: Add the operator repair function

Depends on: Task 3, Task 15

In `src/superclaude/cli/asks/decision_store.py` add `repair(source, *, original_copy_dir)` following requirements section 6.8: preserve the original as a private evidence copy, validate a replacement holding the valid prefix, atomically replace the source under the same lock, replay the original input with its unchanged `event_id`, then append a `repaired` event (written by `repair`) naming the evidence copy and the valid byte count. Never run it automatically. The command wrapper `asks repair` is created and registered in Task 17 together with `decision_commands.py` (M-2); flags beyond the source path and the evidence-copy directory are not fixed by the requirements (design section 13, decision D-1). Extend `tests/asks/test_decision_rollup.py`.

Covers: REQ-989001

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py -v` passes: a source with a damaged interior line is repaired to its valid prefix, the evidence copy keeps the original bytes, the `repaired` event is last, and the fold afterwards lists the same open ask ids as before the damage.
- A repair never runs on a source that is not damaged and never deletes the evidence copy.
- A mirror that is no longer a byte prefix after a repair is handled by the mirror rules of Task 15.

AC ids (source order): T16.AC1; T16.AC2; T16.AC3
T16.AC1 = `uv run pytest tests/asks/test_decision_rollup.py -v` passes: a source with a damaged interior line is repaired to its valid prefix, the evidence copy keeps the original bytes, the `repaired` event is last, and the fold afterwards lists the same open ask ids as before the damage.
T16.AC2 = A repair never runs on a source that is not damaged and never deletes the evidence copy.
T16.AC3 = A mirror that is no longer a byte prefix after a repair is handled by the mirror rules of Task 15.
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: e4a8f61c1bfd89b5f36e070045041266e429decb
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decision_store.py b/src/superclaude/cli/asks/decision_store.py
index 1a09319bf..37979a4b6 100644
--- a/src/superclaude/cli/asks/decision_store.py
+++ b/src/superclaude/cli/asks/decision_store.py
@@ -7,6 +7,7 @@ rewrites a byte: a source only grows. ``read_source`` streams a source and repor
 (requirements 6.5, 6.6); ``registered_sources`` and ``coordinator_checkout`` find the sources and
 the Coordinator checkout from ``git worktree list`` (requirements 6.1, 6.2). ``copy_mirror`` keeps
 each worktree source's byte mirror in the Coordinator folder (requirements 6.7 steps 1, 2 and 5).
+``repair`` is the one operator-run function that replaces a source (requirements 6.8); no tick calls it.
 """
 
 from __future__ import annotations
@@ -19,7 +20,7 @@ import re
 import subprocess
 from collections.abc import Callable
 from dataclasses import dataclass, field
-from datetime import datetime, timezone
+from datetime import datetime, timedelta, timezone
 from pathlib import Path
 from typing import Any
 
@@ -900,3 +901,242 @@ def copy_mirror(
         done.renamed,
         _folder_warning(coordinator.folder),
     )
+
+
+# ---------------------------------------------------------------------- repair
+
+
+@dataclass(frozen=True)
+class RepairResult:
+    """What ``repair`` did, for the ``asks repair`` command to map to an exit code (Task 17).
+
+    ``status`` is one of three:
+
+    * ``repaired`` (exit 0): the source now holds its valid prefix, the replayed lines and the
+      ``repaired`` event last; ``evidence_copy`` is the private copy of the original bytes.
+    * ``refused`` (exit 2): nothing changed, neither the source nor the evidence directory.
+      ``reason``: ``not_damaged`` (a repair never runs on a source with no unacknowledged
+      unreadable line, or one that does not exist), ``newer_version`` (a line written by a newer
+      format would be dropped, so the operator upgrades first), ``symlink``, ``not_local_disk``.
+    * ``failed`` (exit 3): not acknowledged as a success. ``reason``: ``lock_timeout`` and
+      ``evidence_unwritable`` (the evidence directory or file cannot be made) change nothing;
+      ``validation_failed`` and ``io_error`` before the replace change nothing either. After the
+      replace a failure is ``replay_incomplete`` (a replayed line or the ``repaired`` event could not
+      be written): ``changed`` is True and ``evidence_copy`` holds the original bytes.
+
+    ``valid_bytes`` is the length of the kept prefix, ``replayed`` the lines re-appended after it, and
+    ``skipped`` the ``event_id`` of each later valid line that ``append`` refused as a conflict (it
+    stays in the evidence copy only). ``changed`` is True once the source was replaced.
+    """
+
+    status: str
+    reason: str | None = None
+    detail: str | None = None
+    evidence_copy: Path | None = None
+    valid_bytes: int | None = None
+    replayed: int = 0
+    skipped: tuple[str, ...] = ()
+    changed: bool = False
+
+    @property
+    def ok(self) -> bool:
+        return self.status == "repaired"
+
+
+class _ReplayFailed(Exception):
+    """A replayed line or the ``repaired`` event could not be written after the replace."""
+
+
+def _save_evidence(
+    folder: Path, name: str, original: bytes, now: datetime, taken: set[str]
+) -> tuple[Path, str]:
+    """Write ``original`` to a new private file ``<name>.evidence-<UTC time>`` in ``folder``.
+
+    The file is made with ``O_EXCL``, so an existing file is never overwritten; when the name (or the
+    ``repaired`` event id of that time) is taken the time moves on one second. Returns the path and
+    the time text that the ``repaired`` event shares. A partial file this call made is removed, and
+    no other file is ever deleted.
+    """
+    folder.mkdir(
+        parents=True, exist_ok=True
+    )  # new folders are 0700: the caller holds private_umask
+    folder = folder.absolute()
+    while True:
+        stamp = iso_utc(now)
+        path = folder / f"{name}.evidence-{stamp}"
+        if build_event_id("repaired", source=name, time=stamp) in taken:
+            now += timedelta(seconds=1)
+            continue
+        try:
+            fd = os.open(
+                path,
+                os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC,
+                0o600,
+            )
+        except FileExistsError:
+            now += timedelta(seconds=1)
+            continue
+        try:
+            try:
+                _write_all(fd, original)
+                _fsync(fd)
+            finally:
+                os.close(fd)
+            _fsync_dir(folder)
+        except BaseException:
+            path.unlink(missing_ok=True)
+            raise
+        return path, stamp
+
+
+def _put(source: Path, event: dict, by: str) -> AppendResult:
+    """``append`` for a caller that already holds the source lock."""
+    line = _serialize(event, by)
+    if isinstance(line, AppendResult):
+        return line
+    return _append_locked(source, line, by)
+
+
+def _replay_and_record(
+    source: Path, later: list[dict], repaired: dict
+) -> tuple[int, tuple[str, ...]]:
+    """Re-append each later valid line with its unchanged ``event_id``, then the ``repaired`` event."""
+    replayed, skipped = 0, []
+    for event in later:
+        result = _put(source, event, event["by"])
+        if result.status == "appended":
+            replayed += 1
+        elif result.status == "refused" and result.reason in (
+            "event_conflict",
+            "payload_conflict",
+        ):
+            skipped.append(event["event_id"])  # a duplicate (same body) is harmless
+        elif not result.ok:
+            raise _ReplayFailed(f"{event['event_id']}: {result.reason}")
+    done = _put(source, repaired, "repair")
+    if not done.ok:
+        raise _ReplayFailed(f"{repaired['event_id']}: {done.reason}")
+    return replayed, tuple(skipped)
+
+
+def _repair_locked(
+    source: Path, original_copy_dir: Path, now: datetime
+) -> RepairResult:
+    read = read_source(source)
+    if read.file_problems:
+        return RepairResult("failed", "io_error", read.file_problems[0].reason)
+    if read.skipped_newer:
+        return RepairResult("refused", "newer_version")
+    if not read.damage:
+        return RepairResult("refused", "not_damaged")
+    valid = min(
+        p.offset for p in read.damage
+    )  # the first unreadable line ends the prefix
+    original = source.read_bytes()
+    taken = {e["event_id"] for e in read.events if e["event"] == "repaired"}
+    try:
+        evidence, stamp = _save_evidence(
+            original_copy_dir, source.name, original, now, taken
+        )
+    except OSError as exc:
+        return RepairResult(
+            "failed", "evidence_unwritable", f"{type(exc).__name__}: {exc}"
+        )
+    tmp = source.parent / f".{source.name}.repair{_TEMP_SUFFIX}"
+    try:
+        fd = os.open(
+            tmp,
+            os.O_WRONLY | os.O_CREAT | os.O_TRUNC | os.O_NOFOLLOW | os.O_CLOEXEC,
+            0o600,
+        )
+        try:
+            _write_all(fd, original[:valid])
+            _fsync(fd)
+        finally:
+            os.close(fd)
+        # Step 3: the replacement is judged by the same reader that found the damage.
+        check_read = read_source(tmp)
+        if (
+            check_read.damage
+            or check_read.file_problems
+            or check_read.skipped_newer
+            or check_read.fragment is not None
+            or check_read.bytes_read != valid
+        ):
+            tmp.unlink(missing_ok=True)
+            return RepairResult(
+                "failed",
+                "validation_failed",
+                "the valid prefix does not read clean",
+                evidence,
+                valid,
+            )
+        _replace(tmp, source)  # step 4: atomic, under the lock the caller holds
+    except BaseException:
+        tmp.unlink(missing_ok=True)
+        raise
+    try:
+        _fsync_dir(source.parent)
+        later = [
+            e for e, at in zip(read.events, read.offsets, strict=True) if at >= valid
+        ]
+        record = {
+            "event": "repaired",
+            "event_id": build_event_id("repaired", source=source.name, time=stamp),
+            "ask_id": None,
+            "at": stamp,
+            "source": source.name,
+            "evidence_copy": str(evidence),
+            "valid_bytes": valid,
+        }
+        replayed, skipped = _replay_and_record(source, later, record)
+    except (_ReplayFailed, OSError) as exc:
+        return RepairResult(
+            "failed", "replay_incomplete", str(exc), evidence, valid, changed=True
+        )
+    return RepairResult(
+        "repaired", None, None, evidence, valid, replayed, skipped, True
+    )
+
+
+def repair(
+    source: Path,
+    *,
+    original_copy_dir: Path,
+    lock_timeout: float = LOCK_TIMEOUT_SECONDS,
+    now: datetime | None = None,
+) -> RepairResult:
+    """The operator repair of a damaged source (requirements 6.8; invariant I4 of section 13.1).
+
+    Run only by the ``asks repair`` command; nothing in the module or the engine tick calls it.
+    Everything happens under the source's ``decisions.lock``:
+
+    1. a source with no unacknowledged unreadable line is refused (``not_damaged``), changing nothing;
+    2. the original bytes are copied to a new private file ``<source name>.evidence-<UTC time>`` in
+       ``original_copy_dir`` (mode 0600, never overwritten, never deleted by this code);
+    3. a replacement holding the bytes before the first damaged line (``valid_bytes``) is written next
+       to the source and read back with ``read_source``;
+    4. ``os.replace`` swaps it in and the folder is fsynced;
+    5. every later line that is itself a valid record is re-appended with its unchanged ``event_id``
+       (``append``'s idempotence makes a repeat harmless); what the original held beyond that, the
+       damaged lines and an unterminated final fragment, stays in the evidence copy only;
+    6. the ``repaired`` event (``by`` ``repair``, ``source``, ``evidence_copy``, ``valid_bytes``) goes
+       last, so the lines from ``valid_bytes`` on are acknowledged by section 6.5.
+
+    A mirror that stops being a byte prefix is handled by ``copy_mirror`` (section 6.7 step 2).
+    The result type documents the three outcomes the command maps to exit 0, 2 and 3.
+    """
+    source = Path(source)
+    if not os.path.lexists(source):
+        return RepairResult("refused", "not_damaged", "the source does not exist")
+    if any(p.is_symlink() for p in (source, source.parent, source.parent / LOCK_NAME)):
+        return RepairResult("refused", "symlink")
+    if _on_network_fs(source):
+        return RepairResult("refused", "not_local_disk")
+    try:
+        with private_umask(), locked(source, LOCK_NAME, lock_timeout):
+            return _repair_locked(source, Path(original_copy_dir), now or utc_now())
+    except LockTimeout:
+        return RepairResult("failed", "lock_timeout")
+    except OSError as exc:
+        return RepairResult("failed", "io_error", f"{type(exc).__name__}: {exc}")
diff --git a/tests/asks/test_decision_rollup.py b/tests/asks/test_decision_rollup.py
index 9c20c0c3e..fe1f20e53 100644
--- a/tests/asks/test_decision_rollup.py
+++ b/tests/asks/test_decision_rollup.py
@@ -1,5 +1,5 @@
-"""The streaming reader, the source lookups and the mirror copy of the decision ledger (issue 989,
-Tasks 3 and 15).
+"""The streaming reader, the source lookups, the mirror copy and the operator repair of the decision
+ledger (issue 989, Tasks 3, 15 and 16).
 
 Every test writes under ``tmp_path``; the ``root`` fixture asserts it (M-7). The git reads are
 made by a fake runner, except one test that runs the real runner on a throwaway repository. The
@@ -24,7 +24,12 @@ import pytest
 from superclaude.cli.asks import decision_ingest
 from superclaude.cli.asks import decision_store as ds
 from superclaude.cli.asks import module as ask_module
-from superclaude.cli.asks.decision_record import MAX_EVENT_BYTES, build_event_id
+from superclaude.cli.asks.decision_fold import fold
+from superclaude.cli.asks.decision_record import (
+    MAX_EVENT_BYTES,
+    build_event_id,
+    evidence_ref,
+)
 from superclaude.cli.asks.decision_store import (
     Checkout,
     Failure,
@@ -1170,3 +1175,397 @@ def test_the_module_step_reports_the_folder_warning_and_survives_a_fault(
         {"ledger_unwritten"},
         False,
     )
+
+
+# ---- the operator repair (requirements 6.8, Task 16)
+
+GARBAGE = b'{"v":1,"event":"asked", this line is damaged\n'
+
+
+def answer_for(n: int) -> dict:
+    """The owner's answer to ``asked(n)``."""
+    ask_id = asked(n)["ask_id"]
+    event = answered()
+    event["ask_id"] = ask_id
+    event["event_id"] = build_event_id(
+        "answered", ask_id=ask_id, ref=evidence_ref(event["evidence"])
+    )
+    return event
+
+
+def build_ledger(path: Path, items: list[tuple[str, object]]) -> None:
+    """Write ``("ok", event)`` through ``append`` and ``("bad", raw bytes)`` as they are."""
+    path.parent.mkdir(parents=True, exist_ok=True)
+    for kind, item in items:
+        if kind == "bad":
+            with open(path, "ab") as handle:
+                handle.write(item)
+        else:
+            # a chat answer is written by a coordinator: the replay must keep that writer
+            by = "coordinator:main" if item["event"] == "answered" else BY
+            assert append(path, item, by=by).status == "appended"
+
+
+def good_events() -> list[dict]:
+    # five asks' worth of history: asks 0, 2 and 3 stay open, ask 1 is answered
+    return [asked(0), asked(1), asked(2), answer_for(1), asked(3)]
+
+
+def damaged_items(at: int) -> list[tuple[str, object]]:
+    items: list[tuple[str, object]] = [("ok", e) for e in good_events()]
+    items.insert(at, ("bad", GARBAGE))
+    return items
+
+
+def open_ids(path: Path) -> list[str]:
+    return [r.ask_id for r in fold([(path.name, read_source(path))]).outstanding]
+
+
+@pytest.fixture
+def evidence_dir(world: World, root: Path) -> Path:
+    path = root / "evidence"
+    assert root.resolve() in path.resolve().parents  # every writable root is temporary
+    return path
+
+
+def events_of(path: Path) -> list[dict]:
+    got = read_source(path)
+    assert got.damage == [] and got.file_problems == []
+    return got.events
+
+
+@pytest.mark.parametrize("at", [0, 2, 5], ids=["first_line", "interior", "last_line"])
+def test_a_damaged_source_is_repaired_to_its_valid_prefix_and_keeps_its_open_asks(
+    world, evidence_dir, root, at
+):
+    twin = root / "twin" / "issue-989.jsonl"
+    build_ledger(twin, [("ok", e) for e in good_events()])
+    build_ledger(world.src.path, damaged_items(at))
+    original = world.src.path.read_bytes()
+    prefix = b"".join(original.splitlines(keepends=True)[:at])
+    before = fold([(world.src.path.name, read_source(world.src.path))])
+    assert not before.complete  # the damage is visible before the repair
+
+    got = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)
+
+    assert got.ok and got.status == "repaired" and got.changed
+    assert (
+        got.valid_bytes == len(prefix) and got.replayed == 5 - at and got.skipped == ()
+    )
+    stamp = "2026-12-18T10:15:00Z"
+    assert got.evidence_copy == evidence_dir / f"issue-989.jsonl.evidence-{stamp}"
+    assert (
+        got.evidence_copy.read_bytes() == original
+    )  # the evidence keeps every original byte
+    assert stat.S_IMODE(got.evidence_copy.stat().st_mode) == 0o600
+    assert stat.S_IMODE(evidence_dir.stat().st_mode) == 0o700
+    assert stat.S_IMODE(world.src.path.stat().st_mode) == 0o600
+    # the source holds the valid prefix, the replayed lines with their ids, and the repaired event last
+    assert world.src.path.read_bytes().startswith(prefix)
+    assert GARBAGE not in world.src.path.read_bytes()
+    events = events_of(world.src.path)
+    assert [e["event_id"] for e in events[:-1]] == [
+        e["event_id"] for e in good_events()
+    ]
+    last = events[-1]
+    assert (last["event"], last["by"], last["ask_id"], last["at"]) == (
+        "repaired",
+        "repair",
+        None,
+        stamp,
+    )
+    assert last["event_id"] == f"repaired:issue-989.jsonl:{stamp}"
+    assert last["source"] == "issue-989.jsonl"
+    assert last["evidence_copy"] == str(got.evidence_copy)
+    assert last["valid_bytes"] == len(prefix)
+    # the fold lists the same open asks as the same history without the damage
+    after = fold([(world.src.path.name, read_source(world.src.path))])
+    assert after.complete
+    assert (
+        open_ids(world.src.path)
+        == open_ids(twin)
+        == [asked(n)["ask_id"] for n in (0, 2, 3)]
+    )
+    assert [r.ask_id for r in after.resolved] == [asked(1)["ask_id"]]
+    assert sorted(p.name for p in world.src.path.parent.iterdir()) == [
+        "decisions.lock",
+        "issue-989.jsonl",
+    ]  # no temporary file is left
+
+
+def test_a_prefix_that_holds_an_acknowledged_torn_tail_is_still_a_valid_prefix(
+    world, evidence_dir
+):
+    build_ledger(world.src.path, [("ok", asked(0))])
+    with open(world.src.path, "ab") as handle:
+        handle.write(b'{"v":1,"event":"ask')  # a crash in the middle of a line
+    build_ledger(world.src.path, [("ok", asked(1)), ("bad", GARBAGE), ("ok", asked(2))])
+    assert read_source(world.src.path).damage != []
+    garbage_at = world.src.path.read_bytes().index(GARBAGE)
+
+    got = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)
+
+    assert got.ok and got.valid_bytes == garbage_at and got.replayed == 1
+    after = read_source(world.src.path)
+    assert (
+        after.damage == [] and after.problems != []
+    )  # the torn line is listed, acknowledged
+    assert [e["event"] for e in after.events] == [
+        "asked",
+        "flagged",
+        "asked",
+        "asked",
+        "repaired",
+    ]
+    assert open_ids(world.src.path) == [asked(n)["ask_id"] for n in (0, 1, 2)]
+
+
+def test_a_source_that_is_not_damaged_is_refused_and_nothing_changes(
+    world, evidence_dir, root
+):
+    # a source that was never created, a clean one, one with only an unterminated fragment, and one
+    # whose only bad line a torn_tail flag acknowledges
+    assert (
+        ds.repair(world.src.path, original_copy_dir=evidence_dir).reason
+        == "not_damaged"
+    )
+    assert not world.src.path.parent.exists() and not evidence_dir.exists()
+    cases = {}
+    for name, items in {
+        "clean": [("ok", e) for e in good_events()],
+        "fragment": [("ok", asked(0)), ("bad", b'{"v":1,"event":"ask')],
+        "torn": [("ok", asked(0)), ("bad", b'{"v":1,"event":"ask'), ("ok", asked(1))],
+    }.items():
+        src = root / name / "issue-989.jsonl"
+        build_ledger(src, items)
+        cases[name] = src
+    assert read_source(cases["torn"]).problems != []  # a covered problem, not damage
+
+    for name, src in cases.items():
+        held = src.read_bytes()
+        folder = sorted(p.name for p in src.parent.iterdir())
+
+        got = ds.repair(src, original_copy_dir=evidence_dir, now=STAMP_NOW)
+
+        assert (got.status, got.reason, got.changed) == (
+            "refused",
+            "not_damaged",
+            False,
+        ), name
+        assert got.evidence_copy is None
+        assert (
+            src.read_bytes() == held
+            and sorted(p.name for p in src.parent.iterdir()) == folder
+        )
+    assert not evidence_dir.exists()  # not even the evidence directory is made
+
+
+def test_a_second_repair_of_a_repaired_source_is_refused(world, evidence_dir):
+    build_ledger(world.src.path, damaged_items(2))
+    first = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)
+    assert first.ok
+    held = world.src.path.read_bytes()
+
+    again = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)
+
+    assert (again.status, again.reason) == ("refused", "not_damaged")
+    assert world.src.path.read_bytes() == held
+    assert list(evidence_dir.iterdir()) == [first.evidence_copy]
+
+
+def test_the_evidence_copy_is_never_overwritten_or_deleted(world, evidence_dir):
+    build_ledger(world.src.path, damaged_items(2))
+    first_original = world.src.path.read_bytes()
+    first = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)
+    # the same second again: a new damage, and a file already sits at the first evidence name
+    with open(world.src.path, "ab") as handle:
+        handle.write(GARBAGE)
+    build_ledger(world.src.path, [("ok", asked(9))])
+    second_original = world.src.path.read_bytes()
+
+    second = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)
+
+    assert first.ok and second.ok and first.evidence_copy != second.evidence_copy
+    assert first.evidence_copy.read_bytes() == first_original  # untouched
+    assert second.evidence_copy.read_bytes() == second_original
+    assert second.evidence_copy.name == "issue-989.jsonl.evidence-2026-12-18T10:15:01Z"
+    ids = [e["event_id"] for e in events_of(world.src.path) if e["event"] == "repaired"]
+    assert ids == [
+        "repaired:issue-989.jsonl:2026-12-18T10:15:00Z",
+        "repaired:issue-989.jsonl:2026-12-18T10:15:01Z",
+    ]
+    assert len(list(evidence_dir.iterdir())) == 2
+
+
+def test_an_unwritable_evidence_directory_fails_and_changes_nothing(world, root):
+    build_ledger(world.src.path, damaged_items(2))
+    held = world.src.path.read_bytes()
+    folder = sorted(p.name for p in world.src.path.parent.iterdir())
+    blocker = root / "not-a-folder"
+    blocker.write_text("a file where the evidence folder would go")
+
+    got = ds.repair(world.src.path, original_copy_dir=blocker / "evidence")
+
+    assert (got.status, got.reason, got.changed) == (
+        "failed",
+        "evidence_unwritable",
+        False,
+    )
+    assert not got.ok and got.evidence_copy is None
+    assert world.src.path.read_bytes() == held
+    assert sorted(p.name for p in world.src.path.parent.iterdir()) == folder
+    assert blocker.read_text() == "a file where the evidence folder would go"
+
+
+def test_a_lock_held_past_its_timeout_fails_and_changes_nothing(world, evidence_dir):
+    build_ledger(world.src.path, damaged_items(2))
+    held = world.src.path.read_bytes()
+
+    with ds.locked(world.src.path, ds.LOCK_NAME):
+        got = ds.repair(
+            world.src.path, original_copy_dir=evidence_dir, lock_timeout=0.2
+        )
+
+    assert (got.status, got.reason, got.changed) == ("failed", "lock_timeout", False)
+    assert world.src.path.read_bytes() == held and not evidence_dir.exists()
+    assert ds.repair(
+        world.src.path, original_copy_dir=evidence_dir
+    ).ok  # a later run works
+
+
+def test_a_crash_at_the_replace_leaves_the_source_whole_and_the_evidence_kept(
+    world, evidence_dir, monkeypatch
+):
+    build_ledger(world.src.path, damaged_items(2))
+    held = world.src.path.read_bytes()
+
+    def crash(tmp, target):
+        raise OSError(errno.EIO, "disk gone")
+
+    monkeypatch.setattr(ds, "_replace", crash)
+
+    got = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)
+
+    assert (got.status, got.reason, got.changed) == ("failed", "io_error", False)
+    assert world.src.path.read_bytes() == held
+    assert sorted(p.name for p in world.src.path.parent.iterdir()) == [
+        "decisions.lock",
+        "issue-989.jsonl",
+    ]
+    [kept] = evidence_dir.iterdir()  # written before the replace, never deleted
+    assert kept.read_bytes() == held
+
+
+def test_a_failure_after_the_replace_is_reported_with_the_evidence(
+    world, evidence_dir, monkeypatch
+):
+    build_ledger(world.src.path, damaged_items(2))
+    held = world.src.path.read_bytes()
+    prefix = b"".join(held.splitlines(keepends=True)[:2])
+
+    def disk_full(*args, **kw):
+        raise OSError(errno.ENOSPC, "no space left")
+
+    monkeypatch.setattr(ds, "_put", disk_full)
+
+    got = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)
+
+    assert (got.status, got.reason, got.changed) == (
+        "failed",
+        "replay_incomplete",
+        True,
+    )
+    assert not got.ok and got.valid_bytes == len(prefix)
+    assert world.src.path.read_bytes() == prefix  # nothing was acknowledged as repaired
+    assert (
+        got.evidence_copy.read_bytes() == held
+    )  # every later line is still in the evidence
+
+
+def test_a_source_with_a_line_of_a_newer_version_is_refused(world, evidence_dir):
+    newer = (
+        json.dumps({"v": 2, "event": "asked", "event_id": "asked:x"}).encode() + b"\n"
+    )
+    build_ledger(world.src.path, [("ok", asked(0)), ("bad", GARBAGE), ("bad", newer)])
+    held = world.src.path.read_bytes()
+
+    got = ds.repair(world.src.path, original_copy_dir=evidence_dir)
+
+    assert (got.status, got.reason, got.changed) == ("refused", "newer_version", False)
+    assert world.src.path.read_bytes() == held and not evidence_dir.exists()
+
+
+def test_a_later_line_that_conflicts_with_a_kept_one_is_skipped_and_listed(
+    world, evidence_dir
+):
+    other = asked(0, question="Another question under the same ask id")
+    build_ledger(
+        world.src.path,
+        [("ok", asked(0)), ("bad", GARBAGE), ("bad", line(other)), ("ok", asked(1))],
+    )
+
+    got = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)
+
+    assert got.ok and got.skipped == (asked(0)["event_id"],) and got.replayed == 1
+    assert (
+        json.loads(got.evidence_copy.read_bytes().splitlines()[2])["question"]
+        == other["question"]
+    )
+    events = events_of(world.src.path)
+    assert events[-1]["event"] == "repaired"
+    assert open_ids(world.src.path) == [asked(n)["ask_id"] for n in (0, 1)]
+
+
+def test_a_symlinked_source_is_refused(world, evidence_dir, root):
+    build_ledger(root / "real.jsonl", damaged_items(2))
+    world.src.path.parent.mkdir(parents=True)
+    world.src.path.symlink_to(root / "real.jsonl")
+    held = (root / "real.jsonl").read_bytes()
+
+    got = ds.repair(world.src.path, original_copy_dir=evidence_dir)
+
+    assert (got.status, got.reason) == ("refused", "symlink")
+    assert (root / "real.jsonl").read_bytes() == held and not evidence_dir.exists()
+
+
+def test_a_mirror_that_is_no_longer_a_byte_prefix_after_a_repair_is_renamed_and_copied_afresh(
+    world, evidence_dir
+):
+    build_ledger(world.src.path, damaged_items(2))
+    assert world.copy().status == "copied"  # the damaged bytes reach the mirror
+    old = world.mirror.read_bytes()
+    assert old == world.src.path.read_bytes()
+
+    got = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)
+
+    assert got.ok
+    assert not old.startswith(world.src.path.read_bytes())  # the repair rewrote bytes
+    copied = world.copy()
+    renamed = world.coord.folder / "issue-989.diverged-20261218T101500Z.jsonl"
+    assert (copied.status, copied.renamed, copied.reason) == ("copied", renamed, None)
+    assert renamed.read_bytes() == old  # the old mirror is kept whole
+    assert (
+        world.mirror.read_bytes() == world.src.path.read_bytes()
+    )  # and a fresh copy written
+    assert world.copy().status == "current"
+    assert world.folder_names() == [
+        "decisions.lock",
+        "issue-989.diverged-20261218T101500Z.jsonl",
+        "issue-989.jsonl",
+    ]
+
+
+def test_nothing_in_the_module_or_the_tick_calls_the_repair():
+    import re
+
+    cli = Path(ds.__file__).parent.parent
+    call = re.compile(
+        r"\brepair\(|decision_store import[^\n]*\brepair\b|\bds\.repair\b"
+    )
+    callers = [
+        path.relative_to(cli).as_posix()
+        for path in cli.rglob("*.py")
+        if path.name not in ("decision_store.py", "decision_commands.py")
+        and call.search(path.read_text(encoding="utf-8"))
+    ]
+    assert callers == []


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- repair, RepairResult and the helpers _repair_locked etc. are new in src/superclaude/cli/asks/decision_store.py. There is no production caller yet: Task 17 adds decision_commands.py with the `asks repair` command that maps RepairResult to exit 0 (repaired), 2 (refused) and 3 (failed). A test in tests/asks/test_decision_rollup.py checks that no other module under src/superclaude/cli calls repair (excluding decision_commands.py).
- Mirror rules for a repaired source are Task 15's copy_mirror (unchanged here).
- Implementer's choices to judge against the plan text and requirements section 6.8 (merged-requirements.md line ~419, "Recovery from damage is an explicit operator repair ... preserve the original as a private evidence copy, validate a replacement containing the valid prefix, atomically replace the source under the same lock, replay the original source input with its unchanged event_id, then append a repaired event"): a source holding a newer-version line is refused (the replay cannot write it); a later line whose event_id conflicts with a kept line is skipped and listed in `skipped`; an evidence or repaired event id name that is taken moves on one second; an incomplete evidence file that this call just created is removed (no other file is ever deleted); the whole repair holds one source lock and writes through the internal locked append path; the order is replace with the prefix, then replay, then the repaired event, so a disk failure in the middle of the replay leaves only the prefix in the live source and the later valid lines only in the evidence copy (result `failed`, reason `replay_incomplete`, changed=True).
- Implementer states: the first-line-damaged case is tested for repair itself, but not the mirror copy that follows (Task 15 would then pick a hash-suffixed mirror). Judge whether an acceptance criterion requires it.
- Engine pin tests needed no change. Task evidence: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t16-test.log (77 passed in the rollup file; 1237 passed in tests/asks plus tests/engine; ruff check and format pass). The package gate runs after Task 17.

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
