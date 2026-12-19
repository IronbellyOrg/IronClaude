0a293012c72b2f3f043fc3b867142eb2d94cf801
Review one task for spec compliance.

Task brief: ## Task 15: Copy each grown source to its mirror every tick

Depends on: Task 3, Task 12

In `src/superclaude/cli/asks/decision_store.py` add `copy_mirror(source, coordinator)` and call it from `AsksRelayModule.output` after the forward reader (requirements section 6.7 steps 1, 2 and 5, section 6.4). Read the source up to its last LF under the source lock (these committed bytes are what a mirror must equal; an unterminated final fragment is neither copied nor compared, review M-1), release it, then take the destination folder's lock and replace the mirror (temporary file plus `os.replace`) only when the current mirror is a byte prefix of the source; no operation holds two locks. A mirror that is not a byte prefix is kept and reported with reason token `mirror_diverged`; when the source holds a newer `repaired` event the old mirror is renamed `<name>.diverged-<UTC time>.jsonl` and a fresh copy is written. A mirror is bound to its source by the hash of the source's first line; a reused worktree name with a different first line gets the mirror name `<worktree-name>.<first 8 hex of that hash>.jsonl`. Each mirror carries its source's size cap; the Coordinator folder total only warns at 75 percent of `MAX_FOLDER_BYTES` and never refuses a copy. When the Coordinator lookup of Task 3 fails, copy nothing and record the reason token. The copy takes the remaining module time as an argument (the asks module budget `timeout_s=45.0`, `module.py:225`) and starts a source only when at least a named reserve is left (a constant stated in the task, no less than 5 seconds, the NFR-006 figure; M-3); otherwise it skips that source this tick and records `mirror_pending`, and the next tick copies it. The check sits before each source and again before the `os.replace` of the temporary file. Extend `tests/asks/test_decision_rollup.py`.

Covers: REQ-989001, REQ-989003

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py -v` passes with check O fixtures: a grown source reaches its mirror within one tick; a non-prefix mirror is kept and reported `mirror_diverged`; after a `repaired` event the old mirror is renamed and a fresh copy written; a reused worktree name gets a hash-suffixed mirror; the folder total only warns.
- A crash between the temporary file and `os.replace` leaves the old mirror intact and the next tick completes the copy; resolved events (answers) remain in the mirror (the roll-up on the Coordinator branch keeps resolved history).
- `Coordinator.jsonl` is never copied over itself and is read as a registered source.
- A controlled clock that expires before a source copies nothing further and reports `mirror_pending`; one that expires while a source near `MAX_SOURCE_BYTES` is read leaves the old mirror intact and reports `mirror_pending`; the next tick completes the copy.

AC ids (source order): T15.AC1; T15.AC2; T15.AC3; T15.AC4
T15.AC1 = `uv run pytest tests/asks/test_decision_rollup.py -v` passes with check O fixtures: a grown source reaches its mirror within one tick; a non-prefix mirror is kept and reported `mirror_diverged`; after a `repaired` event the old mirror is renamed and a fresh copy written; a reused worktree name gets a hash-suffixed mirror; the folder total only warns.
T15.AC2 = A crash between the temporary file and `os.replace` leaves the old mirror intact and the next tick completes the copy; resolved events (answers) remain in the mirror (the roll-up on the Coordinator branch keeps resolved history).
T15.AC3 = `Coordinator.jsonl` is never copied over itself and is read as a registered source.
T15.AC4 = A controlled clock that expires before a source copies nothing further and reports `mirror_pending`; one that expires while a source near `MAX_SOURCE_BYTES` is read leaves the old mirror intact and reports `mirror_pending`; the next tick completes the copy.
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 0a293012c72b2f3f043fc3b867142eb2d94cf801
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decision_store.py b/src/superclaude/cli/asks/decision_store.py
index 7886859d2..1a09319bf 100644
--- a/src/superclaude/cli/asks/decision_store.py
+++ b/src/superclaude/cli/asks/decision_store.py
@@ -5,8 +5,8 @@
 repairs a torn tail, writes one UTF-8 line, and fsyncs before it reports success. It never
 rewrites a byte: a source only grows. ``read_source`` streams a source and reports damage
 (requirements 6.5, 6.6); ``registered_sources`` and ``coordinator_checkout`` find the sources and
-the Coordinator checkout from ``git worktree list`` (requirements 6.1, 6.2). Later tasks add the
-mirror copies to this module.
+the Coordinator checkout from ``git worktree list`` (requirements 6.1, 6.2). ``copy_mirror`` keeps
+each worktree source's byte mirror in the Coordinator folder (requirements 6.7 steps 1, 2 and 5).
 """
 
 from __future__ import annotations
@@ -19,6 +19,7 @@ import re
 import subprocess
 from collections.abc import Callable
 from dataclasses import dataclass, field
+from datetime import datetime, timezone
 from pathlib import Path
 from typing import Any
 
@@ -33,6 +34,7 @@ from superclaude.cli.engine.state import (
 
 from .decision_record import (
     MAX_EVENT_BYTES,
+    MAX_FOLDER_BYTES,
     MAX_SOURCE_BYTES,
     RECORD_VERSION,
     Problem,
@@ -57,6 +59,9 @@ _OCTAL_ESCAPE = re.compile(r"\\([0-7]{3})")
 # Named so a test can make one short or failing without touching the process-wide ``os``.
 _write = os.write
 _fsync = os.fsync
+_replace = (
+    os.replace
+)  # the one step a mirror copy cannot take back: a test makes it raise
 
 
 @dataclass(frozen=True)
@@ -644,3 +649,254 @@ def read_registered(source: Source, coordinator: Checkout | None) -> ReadResult:
             problems=[Problem(str(source.path), FILE_LEVEL, "missing_source")]
         )
     return ReadResult()
+
+
+# ------------------------------------------------------------------- mirror copy
+
+MIRROR_DIVERGED = "mirror_diverged"
+MIRROR_PENDING = "mirror_pending"
+# A source is started, and a replace is made, only with this many seconds of the module budget
+# left: the NFR-006 figure (requirements 11.1, M-3 of the design review). Never below 5.
+MIRROR_RESERVE_S = 5.0
+_COPY_CHUNK = 1 << 20
+_TEMP_SUFFIX = (
+    ".tmp"  # one temporary file per mirror, so a stale one is overwritten, not piled up
+)
+
+
+@dataclass(frozen=True)
+class CopyResult:
+    """What one ``copy_mirror`` call did to one source's mirror.
+
+    ``status``: ``copied`` (the mirror now equals the committed bytes), ``current`` (nothing to do:
+    the mirror already equals them, the source is empty or was never created, or it is the
+    Coordinator's own file), ``diverged`` (the mirror is not a byte prefix and was kept; ``reason``
+    ``mirror_diverged``), ``pending`` (the time reserve was missing; ``reason`` ``mirror_pending``) or
+    ``failed`` (``reason`` is ``lock_timeout``, ``oversized``, ``symlink``, ``not_local_disk`` or
+    ``io_error``; the old mirror is untouched and the next tick tries again). ``renamed`` is the
+    ``.diverged-<time>`` file a repair re-copy made. ``folder_warning`` is true when the
+    Coordinator folder holds 75 percent of ``MAX_FOLDER_BYTES`` or more; it never stops a copy.
+    """
+
+    status: str
+    mirror: Path | None = None
+    reason: str | None = None
+    renamed: Path | None = None
+    folder_warning: bool = False
+
+
+def _first_line_hash(data: bytes) -> str | None:
+    """SHA-256 (hex) of the first line without its LF, or None when ``data`` is empty."""
+    if not data:
+        return None
+    return hashlib.sha256(data.split(b"\n", 1)[0]).hexdigest()
+
+
+def _mirror_first_line(path: Path) -> str | None:
+    with open(path, "rb") as handle:
+        return _first_line_hash(handle.readline(MAX_EVENT_BYTES + 2))
+
+
+def _committed(path: Path, lock_timeout: float) -> bytes | CopyResult:
+    """The source's bytes up to its last LF, read under the source lock (requirements 6.7 step 1).
+
+    An unterminated final fragment is uncommitted and is left out. The lock is released before this
+    returns, so no caller holds two locks.
+    """
+    with private_umask(), locked(path, LOCK_NAME, lock_timeout):
+        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
+        with os.fdopen(fd, "rb") as handle:
+            if os.fstat(handle.fileno()).st_size > MAX_SOURCE_BYTES:
+                return CopyResult(
+                    "failed", reason="oversized"
+                )  # a mirror carries its source's cap
+            data = handle.read()
+    return data[: data.rfind(b"\n") + 1]
+
+
+def _compare(mirror: Path, data: bytes) -> str:
+    """``absent``, ``equal``, ``prefix`` (a shorter byte prefix of ``data``) or ``diverged``."""
+    try:
+        fd = os.open(mirror, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
+    except FileNotFoundError:
+        return "absent"
+    view = memoryview(data)
+    pos = 0
+    with os.fdopen(fd, "rb") as handle:
+        if os.fstat(handle.fileno()).st_size > len(data):
+            return "diverged"
+        while chunk := handle.read(_COPY_CHUNK):
+            if view[pos : pos + len(chunk)] != chunk:
+                return "diverged"
+            pos += len(chunk)
+    return "equal" if pos == len(data) else "prefix"
+
+
+def _repaired_ids(data: bytes) -> set[str]:
+    found: set[str] = set()
+    for raw in data.split(b"\n"):
+        if b'"repaired"' not in raw:
+            continue
+        try:
+            event = json.loads(raw)
+        except ValueError:
+            continue
+        if isinstance(event, dict) and event.get("event") == "repaired":
+            if isinstance(event.get("event_id"), str):
+                found.add(event["event_id"])
+    return found
+
+
+def _mirror_path(source: Source, coordinator: Checkout, digest: str) -> Path:
+    """Where this source's mirror lives (requirements 6.1): ``<name>.jsonl``, or, when that file is
+    another worktree's (a different first line) or is the Coordinator's own source,
+    ``<name>.<first 8 hex of the digest>.jsonl``."""
+    plain = coordinator.folder / f"{source.name}.jsonl"
+    suffixed = coordinator.folder / f"{source.name}.{digest[:8]}.jsonl"
+    if suffixed.is_symlink() or plain.is_symlink():
+        raise OSError(errno.ELOOP, "mirror is a symlink")
+    if suffixed.exists():
+        return suffixed
+    if plain == coordinator.source_path:
+        return suffixed  # a worktree named like the Coordinator's source never writes over it
+    if os.path.lexists(plain) and _mirror_first_line(plain) not in (None, digest):
+        return suffixed  # a worktree name reused after an earlier worktree was retired
+    return plain
+
+
+def _free_name(folder: Path, name: str, stamp: str) -> Path:
+    target = folder / f"{name}.diverged-{stamp}.jsonl"
+    count = 1
+    while os.path.lexists(target):
+        count += 1
+        target = folder / f"{name}.diverged-{stamp}-{count}.jsonl"
+    return target
+
+
+def _folder_warning(folder: Path) -> bool:
+    """True at 75 percent of ``MAX_FOLDER_BYTES`` (requirements 6.4); only a warning, never a refusal."""
+    total = 0
+    try:
+        for entry in folder.iterdir():
+            if entry.name.endswith(".jsonl") and entry.is_file():
+                total += entry.stat().st_size
+    except OSError:
+        return False
+    return total * 4 >= MAX_FOLDER_BYTES * 3
+
+
+def _install(
+    source: Source,
+    coordinator: Checkout,
+    data: bytes,
+    remaining: Callable[[], float],
+    lock_timeout: float,
+    now: datetime,
+) -> CopyResult:
+    """Under the destination folder's lock: replace the mirror with ``data`` when it is a prefix."""
+    folder = coordinator.folder
+    with private_umask(), locked(coordinator.source_path, LOCK_NAME, lock_timeout):
+        mirror = _mirror_path(source, coordinator, _first_line_hash(data) or "")
+        state = _compare(mirror, data)
+        if state == "equal":
+            return CopyResult("current", mirror)
+        if state == "diverged":
+            # Requirements 6.7 step 2: kept, unless the source holds a repaired event the mirror lacks.
+            if not _repaired_ids(data) - _repaired_ids(mirror.read_bytes()):
+                return CopyResult("diverged", mirror, MIRROR_DIVERGED)
+        tmp = folder / f".{mirror.name}{_TEMP_SUFFIX}"
+        fd = os.open(
+            tmp,
+            os.O_WRONLY | os.O_CREAT | os.O_TRUNC | os.O_NOFOLLOW | os.O_CLOEXEC,
+            0o600,
+        )
+        renamed = None
+        try:
+            try:
+                _write_all(fd, data)
+                _fsync(fd)
+            finally:
+                os.close(fd)
+            if (
+                remaining() < MIRROR_RESERVE_S
+            ):  # the second time check, before the replace
+                tmp.unlink(missing_ok=True)
+                return CopyResult("pending", mirror, MIRROR_PENDING)
+            if state == "diverged":
+                stamp = now.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
+                renamed = _free_name(folder, source.name, stamp)
+                os.rename(mirror, renamed)
+            _replace(tmp, mirror)
+        except BaseException:
+            tmp.unlink(missing_ok=True)
+            raise
+        _fsync_dir(folder)
+        return CopyResult("copied", mirror, renamed=renamed)
+
+
+def copy_mirror(
+    source: Source,
+    coordinator: Checkout,
+    remaining: Callable[[], float],
+    *,
+    lock_timeout: float = LOCK_TIMEOUT_SECONDS,
+    now: datetime | None = None,
+) -> CopyResult:
+    """Copy ``source``'s committed bytes over its byte mirror in the Coordinator folder (requirements
+    6.7 steps 1, 2 and 5, 6.4).
+
+    ``remaining`` returns the seconds left of the module's time budget. A source is started only when
+    ``MIRROR_RESERVE_S`` are left, and the check is made again before the ``os.replace`` of the
+    temporary file; otherwise nothing changes and the result is ``pending`` (the next tick copies).
+    The source is read up to its last LF under its own lock, which is released before the
+    destination folder's lock is taken: no operation holds two locks. The mirror is replaced only
+    when it is a byte prefix of those bytes; one that is not is kept (``diverged``), or, when the
+    source holds a ``repaired`` event the mirror lacks, renamed ``<name>.diverged-<UTC time>.jsonl``
+    and written afresh. The Coordinator's own source is never copied over itself. A source file that
+    was never created is an empty ledger and needs no mirror.
+    """
+    if source.root.resolve() == coordinator.root.resolve():
+        return CopyResult("current")
+    if not os.path.lexists(source.path):
+        return CopyResult("current")
+    if remaining() < MIRROR_RESERVE_S:
+        return CopyResult("pending", reason=MIRROR_PENDING)
+    try:
+        if any(
+            p.is_symlink()
+            for p in (
+                source.path,
+                source.path.parent,
+                coordinator.folder,
+                coordinator.folder / LOCK_NAME,
+            )
+        ):
+            return CopyResult("failed", reason="symlink")
+        if _on_network_fs(coordinator.folder):
+            return CopyResult("failed", reason="not_local_disk")
+        data = _committed(source.path, lock_timeout)
+        if isinstance(data, CopyResult):
+            return data
+        if not data:
+            return CopyResult("current")
+        done = _install(
+            source,
+            coordinator,
+            data,
+            remaining,
+            lock_timeout,
+            now or utc_now(),
+        )
+    except LockTimeout:
+        return CopyResult("failed", reason="lock_timeout")
+    except OSError as exc:
+        return CopyResult(
+            "failed", reason="symlink" if exc.errno == errno.ELOOP else "io_error"
+        )
+    return CopyResult(
+        done.status,
+        done.mirror,
+        done.reason,
+        done.renamed,
+        _folder_warning(coordinator.folder),
+    )
diff --git a/src/superclaude/cli/asks/module.py b/src/superclaude/cli/asks/module.py
index ecba8a243..e124310a5 100644
--- a/src/superclaude/cli/asks/module.py
+++ b/src/superclaude/cli/asks/module.py
@@ -17,7 +17,8 @@ starts no sweep of its own. The four stages:
 
 The decision ledger (issue 989) adds two steps around the relay in ``output``: ``record_scan`` appends an
 ``asked`` event for each own-project ask before ``relay.send`` runs, and the forward transcript reader
-runs after it, on the time the module has left. A ledger step that fails never stops the relay (design
+runs after it, on the time the module has left, and the mirror copy of each registered source into the
+Coordinator folder runs last, with its own time reserve (``decision_store.MIRROR_RESERVE_S``). A ledger step that fails never stops the relay (design
 decision D-2): the run ends ``degraded`` with a ledger token, and the next tick writes what is missing.
 
 Reason tokens (``engine status`` shows them): ``scan_failed`` and ``lock_timeout`` (the relay's own lock)
@@ -82,8 +83,12 @@ REASON_LEDGER = (
 )
 REASON_CHECKOUT_MISSING = "coordinator_checkout_missing"
 REASON_CHECKOUT_AMBIGUOUS = "coordinator_checkout_ambiguous"
-REASON_MIRROR_DIVERGED = "mirror_diverged"  # produced by the mirror copy (Task 15)
-REASON_MIRROR_PENDING = "mirror_pending"  # produced by the mirror copy (Task 15)
+REASON_MIRROR_DIVERGED = (
+    decision_store.MIRROR_DIVERGED
+)  # a mirror that is not a byte prefix
+REASON_MIRROR_PENDING = (
+    decision_store.MIRROR_PENDING
+)  # a mirror not brought up to date this tick
 # The token of a stopped forward read: the label ``ForwardResult.behind`` stands for (requirements
 # 6.11 step 6), set when the read stopped before the end of a transcript or before a transcript.
 REASON_CURSOR_BEHIND = "cursor_behind"
@@ -214,8 +219,11 @@ class AsksRelayModule:
             )
         except LockTimeout:
             return ModuleOutput(ok=False, payload=None, reason=REASON_LOCK, exit_code=3)
+        folder_warning = False
         if sources is not None:
             ledger |= self._forward(result.run_id, sources, ctx)
+            mirror_tokens, folder_warning = self._mirror(sources, ctx)
+            ledger |= mirror_tokens
         present = set(ledger)
         if result.run_id is None and relay.single_run(payload) is None:
             present.add(REASON_RUN)
@@ -234,6 +242,7 @@ class AsksRelayModule:
                 "skipped": len(summary["skipped"]),
                 "deferred": len(summary["deferred"]),
                 "ledger_reasons": [t for t in LEDGER_REASONS if t in ledger],
+                "mirror_folder_warning": folder_warning,
             },
             reason=pick_reason(present),
             exit_code=0,
@@ -311,6 +320,46 @@ class AsksRelayModule:
             tokens.add(REASON_CURSOR_BEHIND)
         return tokens
 
+    def _mirror(
+        self, sources: decision_ingest.SourceMap, ctx: ModuleContext
+    ) -> tuple[set[str], bool]:
+        """Step 4: copy each registered source over its mirror in the Coordinator folder (requirements
+        6.7 step 1). Runs last, after the forward reader, on the time the module has left (design
+        6.4): a source is started only with ``MIRROR_RESERVE_S`` left, else it is ``mirror_pending``.
+        Returns the ledger tokens and whether the Coordinator folder passed 75 percent of its cap."""
+        coordinator = sources.coordinator
+        if isinstance(
+            coordinator, Failure
+        ):  # nothing is copied; the lookup's own token is kept
+            known = (REASON_CHECKOUT_MISSING, REASON_CHECKOUT_AMBIGUOUS)
+            return {
+                coordinator.reason if coordinator.reason in known else REASON_LEDGER
+            }, False
+        if isinstance(sources.registered, Failure):
+            return {REASON_LEDGER}, False
+        lock_timeout = ctx.params.get("ledger_lock_timeout", LOCK_TIMEOUT_SECONDS)
+        tokens: set[str] = set()
+        warning = False
+        try:
+            for source in sources.registered:
+                copied = decision_store.copy_mirror(
+                    source,
+                    coordinator,
+                    lambda: remaining_s(ctx),
+                    lock_timeout=lock_timeout,
+                    now=ctx.now,
+                )
+                warning = warning or copied.folder_warning
+                if copied.status == "diverged":
+                    tokens.add(REASON_MIRROR_DIVERGED)
+                elif copied.status in ("pending", "failed"):
+                    tokens.add(REASON_MIRROR_PENDING)
+                    if copied.reason == "lock_timeout":
+                        tokens.add(REASON_LOCK)
+        except Exception:  # D-2: a ledger fault never stops the relay
+            tokens.add(REASON_LEDGER)
+        return tokens, warning
+
 
 class AsksModule:
     """``asks relay --check`` behind the four-stage contract (the manual precheck)."""
diff --git a/tests/asks/test_decision_rollup.py b/tests/asks/test_decision_rollup.py
index b9633b23c..9c20c0c3e 100644
--- a/tests/asks/test_decision_rollup.py
+++ b/tests/asks/test_decision_rollup.py
@@ -1,19 +1,29 @@
-"""The streaming reader and the source lookups of the decision ledger (issue 989, Task 3).
+"""The streaming reader, the source lookups and the mirror copy of the decision ledger (issue 989,
+Tasks 3 and 15).
 
 Every test writes under ``tmp_path``; the ``root`` fixture asserts it (M-7). The git reads are
-made by a fake runner, except one test that runs the real runner on a throwaway repository.
+made by a fake runner, except one test that runs the real runner on a throwaway repository. The
+mirror tests pass a controllable clock into ``copy_mirror`` and never sleep.
 """
 
 from __future__ import annotations
 
+import contextlib
+import errno
+import hashlib
 import json
 import os
+import stat
 import subprocess
+import time
+from datetime import datetime, timezone
 from pathlib import Path
 
 import pytest
 
+from superclaude.cli.asks import decision_ingest
 from superclaude.cli.asks import decision_store as ds
+from superclaude.cli.asks import module as ask_module
 from superclaude.cli.asks.decision_record import MAX_EVENT_BYTES, build_event_id
 from superclaude.cli.asks.decision_store import (
     Checkout,
@@ -28,7 +38,8 @@ from superclaude.cli.asks.decision_store import (
 )
 from superclaude.cli.asks.policy import ASK_ROOT_GIT, ASK_WORKTREE_GIT
 from superclaude.cli.engine.allowlist import ArgvRejected, check
-from tests.asks.test_decision_append import AT, BY, asked
+from superclaude.cli.engine.contract import ModuleContext
+from tests.asks.test_decision_append import AT, BY, answered, asked
 
 ORIGIN = "https://github.com/IronbellyOrg/IronClaude.git\n"
 
@@ -526,3 +537,636 @@ def test_the_coordinators_own_source_has_no_mirror(root):
     own = Source("Coordinator", coord.root)
     assert own.path == coord.source_path
     assert read_registered(own, coord).problems == []
+
+
+# ------------------------------------------------------------- the mirror copy
+# Check O of the requirements (14.3): a grown source reaches its mirror, a non-prefix mirror is kept,
+# a repair re-copy renames the old mirror, a reused name gets a hash suffix, the folder only warns.
+
+STAMP_NOW = datetime(2026, 12, 18, 10, 15, 0, tzinfo=timezone.utc)
+PLENTY = lambda: 100.0  # noqa: E731  (a clock with all the time in the world)
+
+
+class Clock:
+    """The remaining module time, as a function of how often it has been asked (never sleeps)."""
+
+    def __init__(self, *answers: float, then: float):
+        self.answers = list(answers)
+        self.then = then
+        self.asked = 0
+
+    def __call__(self) -> float:
+        self.asked += 1
+        return self.answers.pop(0) if self.answers else self.then
+
+
+class World:
+    """One registered worktree, a Coordinator checkout, and helpers over their files."""
+
+    def __init__(self, base: Path):
+        self.base = base
+        self.coord = Checkout(base / "Coordinator")
+        self.src = Source("issue-989", base / "issue-989")
+
+    def worktree(self, name: str) -> Source:
+        return Source(name, self.base / name)
+
+    @property
+    def mirror(self) -> Path:
+        return self.coord.folder / "issue-989.jsonl"
+
+    def grow(self, *numbers: int, src: Source | None = None) -> None:
+        for n in numbers:
+            result = append((src or self.src).path, asked(n), by=BY)
+            assert result.status == "appended"
+
+    def copy(self, remaining=PLENTY, src: Source | None = None, **kw) -> ds.CopyResult:
+        kw.setdefault("now", STAMP_NOW)
+        return ds.copy_mirror(src or self.src, self.coord, remaining, **kw)
+
+    def folder_names(self) -> list[str]:
+        return sorted(p.name for p in self.coord.folder.iterdir())
+
+
+@pytest.fixture
+def world(root: Path) -> World:
+    made = World(root)
+    for folder in (made.coord.root, made.src.root):
+        assert (
+            root.resolve() in folder.resolve().parents
+        )  # every writable root is temporary
+    return made
+
+
+def digest_of(path: Path) -> str:
+    return hashlib.sha256(path.read_bytes().split(b"\n", 1)[0]).hexdigest()
+
+
+def test_the_reserve_is_a_named_constant_of_at_least_five_seconds():
+    assert ds.MIRROR_RESERVE_S >= 5.0
+    assert ask_module.REASON_MIRROR_DIVERGED == ds.MIRROR_DIVERGED == "mirror_diverged"
+    assert ask_module.REASON_MIRROR_PENDING == ds.MIRROR_PENDING == "mirror_pending"
+
+
+def test_a_grown_source_reaches_its_mirror_within_one_tick(world):
+    world.grow(0, 1)
+
+    first = world.copy()
+
+    assert (first.status, first.mirror, first.reason) == ("copied", world.mirror, None)
+    assert world.mirror.read_bytes() == world.src.path.read_bytes()
+    assert stat.S_IMODE(world.mirror.stat().st_mode) == 0o600
+    assert stat.S_IMODE(world.coord.folder.stat().st_mode) == 0o700
+    # nothing new: nothing written
+    held = world.mirror.stat().st_mtime_ns
+    again = world.copy()
+    assert again.status == "current" and world.mirror.stat().st_mtime_ns == held
+    # growth reaches the mirror at the next call, as a byte prefix extension
+    world.grow(2)
+    assert world.copy().status == "copied"
+    assert world.mirror.read_bytes() == world.src.path.read_bytes()
+    assert world.folder_names() == [
+        "decisions.lock",
+        "issue-989.jsonl",
+    ]  # no temporary file left
+
+
+def test_resolved_events_stay_in_the_mirror(world):
+    world.grow(0)
+    assert append(world.src.path, answered("approved"), by=BY).ok
+    world.copy()
+
+    got = read_source(world.mirror)
+
+    assert [e["event"] for e in got.events] == ["asked", "answered"]
+    assert got.events[1]["answer"] == "approved"
+    assert got.problems == []
+
+
+def test_an_unterminated_final_fragment_is_neither_copied_nor_compared(world):
+    world.grow(0)
+    committed = world.src.path.read_bytes()
+    with open(world.src.path, "ab") as handle:
+        handle.write(b'{"v":1,"event":"ask')  # a crash in the middle of a line
+
+    first = world.copy()
+
+    assert first.status == "copied" and world.mirror.read_bytes() == committed
+    # the fragment makes the file longer than the mirror, which is neither a change nor a divergence
+    assert world.copy().status == "current"
+    # a mirror that holds the whole committed prefix is never "not a prefix" because of the fragment
+    assert world.mirror.read_bytes() == committed
+
+
+def test_a_source_that_is_only_a_fragment_or_empty_or_never_created_has_no_mirror(
+    world,
+):
+    assert world.copy().status == "current"  # never created: an empty ledger
+    world.src.path.parent.mkdir(parents=True)
+    world.src.path.write_bytes(b"")
+    assert world.copy().status == "current"
+    world.src.path.write_bytes(b'{"v":1,"event":"ask')
+    assert world.copy().status == "current"
+    assert not world.coord.folder.exists()
+
+
+def test_a_mirror_that_is_not_a_byte_prefix_is_kept_and_reported(world):
+    world.grow(0, 1)
+    first_line = world.src.path.read_bytes().split(b"\n", 1)[0] + b"\n"
+    world.coord.folder.mkdir(parents=True)
+    world.mirror.write_bytes(first_line + b'{"someone":"edited the mirror"}\n')
+    before = world.mirror.read_bytes()
+
+    got = world.copy()
+
+    assert (got.status, got.reason, got.mirror) == (
+        "diverged",
+        "mirror_diverged",
+        world.mirror,
+    )
+    assert got.renamed is None
+    assert world.mirror.read_bytes() == before  # kept, untouched
+    assert world.folder_names() == ["decisions.lock", "issue-989.jsonl"]
+    # a mirror longer than its source is not a prefix either
+    world.mirror.write_bytes(world.src.path.read_bytes() + b'{"extra":1}\n')
+    assert world.copy().reason == "mirror_diverged"
+
+
+def damaged_then_repaired(world) -> bytes:
+    """Copy a source with a damaged interior line, then repair it the way ``repair`` leaves it:
+    the valid prefix, the replayed input, a ``repaired`` event. Returns the mirror made before."""
+    world.grow(0)
+    with open(world.src.path, "ab") as handle:
+        handle.write(b"garbage\n")
+    world.grow(1)
+    assert world.copy().status == "copied"
+    old = world.mirror.read_bytes()
+    prefix = old.split(b"\n", 1)[0] + b"\n"
+    world.src.path.write_bytes(prefix)
+    world.grow(1)
+    assert append(world.src.path, repaired(len(prefix)), by=BY).ok
+    return old
+
+
+def test_after_a_repaired_event_the_old_mirror_is_renamed_and_a_fresh_copy_written(
+    world,
+):
+    old = damaged_then_repaired(world)
+    assert not old.startswith(
+        world.src.path.read_bytes()
+    )  # the mirror is no longer a prefix
+
+    got = world.copy()
+
+    renamed = world.coord.folder / "issue-989.diverged-20261218T101500Z.jsonl"
+    assert (got.status, got.renamed, got.reason) == ("copied", renamed, None)
+    assert renamed.read_bytes() == old  # the evidence is kept whole
+    assert world.mirror.read_bytes() == world.src.path.read_bytes()
+    # the next tick has nothing to do: the repaired event is in the mirror now
+    assert world.copy().status == "current"
+    assert world.folder_names() == [
+        "decisions.lock",
+        "issue-989.diverged-20261218T101500Z.jsonl",
+        "issue-989.jsonl",
+    ]
+
+
+def test_a_mirror_that_already_holds_the_repaired_event_is_not_renamed_again(world):
+    damaged_then_repaired(world)
+    world.copy()
+    world.mirror.write_bytes(
+        world.src.path.read_bytes() + b"tampered afterwards\n"
+    )  # still holds the repaired line, but is no prefix
+
+    got = world.copy()
+
+    assert (got.status, got.reason, got.renamed) == (
+        "diverged",
+        "mirror_diverged",
+        None,
+    )
+    assert len(list(world.coord.folder.glob("*.diverged-*"))) == 1
+
+
+def test_two_repair_copies_in_one_second_do_not_overwrite_each_other(world):
+    damaged_then_repaired(world)
+    world.copy()
+    other = world.coord.folder / "issue-989.diverged-20261218T101500Z.jsonl"
+    tampered = world.mirror.read_bytes().split(b"\n", 1)[0] + b"\nx\n"
+    world.mirror.write_bytes(
+        tampered
+    )  # to be renamed next: no prefix, and a newer repair
+    assert append(
+        world.src.path,
+        {**repaired(5), "event_id": "repaired:issue-989.jsonl:later"},
+        by=BY,
+    ).ok
+
+    got = world.copy()
+
+    assert (
+        got.renamed
+        == world.coord.folder / "issue-989.diverged-20261218T101500Z-2.jsonl"
+    )
+    assert other.exists() and got.renamed.read_bytes() == tampered
+
+
+def test_a_reused_worktree_name_gets_a_hash_suffixed_mirror(world):
+    old_worktree = asked(7, question="A question of the retired worktree")
+    world.coord.folder.mkdir(parents=True)
+    old_source = world.src.root.parent / "old" / "issue-989.jsonl"
+    assert append(old_source, old_worktree, by=BY).ok
+    world.mirror.write_bytes(old_source.read_bytes())  # the retired worktree's mirror
+    world.grow(0, 1)  # the new worktree of the same name has another first line
+    plain = world.mirror.read_bytes()
+
+    got = world.copy()
+
+    suffixed = world.coord.folder / f"issue-989.{digest_of(world.src.path)[:8]}.jsonl"
+    assert (got.status, got.mirror, got.reason) == ("copied", suffixed, None)
+    assert suffixed.read_bytes() == world.src.path.read_bytes()
+    assert (
+        world.mirror.read_bytes() == plain
+    )  # the retired worktree's history is untouched
+    # never "diverged": the next ticks keep using the suffixed file, and growth reaches it
+    world.grow(2)
+    assert (
+        world.copy().mirror == suffixed
+        and suffixed.read_bytes() == world.src.path.read_bytes()
+    )
+    assert world.coord.mirrors_of("issue-989") == sorted([world.mirror, suffixed])
+
+
+def test_the_coordinators_own_source_is_never_copied_over_itself_and_is_read_as_a_source(
+    world,
+):
+    own = Source("Coordinator", world.coord.root)
+    assert own.path == world.coord.source_path
+    assert append(own.path, asked(5), by=BY).ok
+    held = own.path.read_bytes()
+    stamp = own.path.stat().st_mtime_ns
+
+    got = world.copy(src=own)
+
+    assert (got.status, got.mirror) == ("current", None)
+    assert own.path.read_bytes() == held and own.path.stat().st_mtime_ns == stamp
+    assert world.folder_names() == ["Coordinator.jsonl", "decisions.lock"]
+    # it is read like any registered source, from its own file
+    assert len(read_registered(own, world.coord).events) == 1
+    # a worktree of another path that is also called "Coordinator" never writes over it
+    other = Source("Coordinator", world.base / "elsewhere" / "Coordinator")
+    assert append(other.path, asked(6), by=BY).ok
+    got = world.copy(src=other)
+    assert got.status == "copied" and got.mirror.name != "Coordinator.jsonl"
+    assert own.path.read_bytes() == held
+
+
+def test_the_folder_total_only_warns_at_75_percent_and_never_refuses_a_copy(
+    world, monkeypatch
+):
+    world.grow(0)
+    size = len(world.src.path.read_bytes())
+
+    assert world.copy().folder_warning is False  # far below 75 percent of 256 MiB
+
+    monkeypatch.setattr(
+        ds, "MAX_FOLDER_BYTES", size * 4 // 3 + 4
+    )  # the total is 75 percent or more
+    world.grow(1)
+    warned = world.copy()
+    assert (warned.status, warned.folder_warning) == ("copied", True)
+
+    monkeypatch.setattr(
+        ds, "MAX_FOLDER_BYTES", 10
+    )  # the total is far over the cap: still copied
+    world.grow(2)
+    over = world.copy()
+    assert (over.status, over.folder_warning) == ("copied", True)
+    assert world.mirror.read_bytes() == world.src.path.read_bytes()
+
+
+def test_a_mirror_carries_the_cap_of_its_source(world, monkeypatch):
+    world.grow(0)
+    monkeypatch.setattr(ds, "MAX_SOURCE_BYTES", len(world.src.path.read_bytes()) - 1)
+
+    got = world.copy()
+
+    assert (got.status, got.reason) == ("failed", "oversized")
+    assert not world.coord.folder.exists() or not world.mirror.exists()
+
+
+# ---- a crash between the temporary file and os.replace
+
+
+def test_a_crash_between_the_temporary_file_and_the_replace_leaves_the_old_mirror(
+    world, monkeypatch
+):
+    world.grow(0)
+    assert world.copy().status == "copied"
+    old = world.mirror.read_bytes()
+    world.grow(1)
+    seen: list[bytes] = []
+
+    def crash(tmp, target):
+        seen.append(
+            Path(tmp).read_bytes()
+        )  # the whole new copy is on disk, not yet in place
+        raise OSError(errno.EIO, "power cut")
+
+    monkeypatch.setattr(ds, "_replace", crash)
+
+    got = world.copy()
+
+    assert (got.status, got.reason) == ("failed", "io_error")
+    assert seen == [world.src.path.read_bytes()]
+    assert world.mirror.read_bytes() == old  # still a byte prefix of its source
+    assert world.src.path.read_bytes().startswith(old)
+    assert world.folder_names() == ["decisions.lock", "issue-989.jsonl"]
+
+    monkeypatch.undo()  # the next tick
+    done = world.copy()
+    assert (
+        done.status == "copied"
+        and world.mirror.read_bytes() == world.src.path.read_bytes()
+    )
+
+
+def test_a_killed_process_leaves_a_stale_temporary_file_that_the_next_copy_overwrites(
+    world,
+):
+    world.grow(0)
+    world.coord.folder.mkdir(parents=True)
+    stale = world.coord.folder / ".issue-989.jsonl.tmp"
+    stale.write_bytes(b"half a copy from a process that was killed " * 50)
+
+    got = world.copy()
+
+    assert (
+        got.status == "copied"
+        and world.mirror.read_bytes() == world.src.path.read_bytes()
+    )
+    assert not stale.exists()
+
+
+def test_a_crash_that_is_not_an_oserror_still_leaves_no_temporary_file(
+    world, monkeypatch
+):
+    class Killed(BaseException):
+        pass
+
+    world.grow(0)
+
+    def crash(tmp, target):
+        raise Killed
+
+    monkeypatch.setattr(ds, "_replace", crash)
+    with pytest.raises(Killed):
+        world.copy()
+    assert not world.mirror.exists()
+    assert world.folder_names() == ["decisions.lock"]
+
+
+# ---- the time reserve
+
+
+def test_a_clock_that_expires_before_a_source_copies_nothing_further(world):
+    other = world.worktree("issue-7")
+    world.grow(0)
+    world.grow(3, src=other)
+    # the first source starts with time to spare and ends with time to spare; the second starts short
+    clock = Clock(
+        ds.MIRROR_RESERVE_S, ds.MIRROR_RESERVE_S, then=ds.MIRROR_RESERVE_S - 0.1
+    )
+
+    first = world.copy(clock)
+    second = world.copy(clock, src=other)
+
+    assert first.status == "copied"  # exactly the reserve is enough
+    assert (second.status, second.reason) == ("pending", "mirror_pending")
+    assert not (world.coord.folder / "issue-7.jsonl").exists()
+    world.grow(
+        1
+    )  # the first source grows meanwhile: still no time, so its mirror stays behind
+    assert world.copy(clock).status == "pending"
+    assert world.mirror.read_bytes() != world.src.path.read_bytes()
+    # the next tick, with time again, copies both
+    assert world.copy().status == "copied" and world.copy(src=other).status == "copied"
+
+
+def test_the_check_runs_before_each_source_and_again_before_the_replace(world):
+    world.grow(0)
+    clock = Clock(then=100.0)
+
+    world.copy(clock)
+
+    assert clock.asked == 2  # once before the source, once before the os.replace
+    world.grow(1)
+    clock = Clock(then=100.0)
+    assert world.copy(clock).status == "copied" and clock.asked == 2
+    clock = Clock(then=100.0)
+    assert (
+        world.copy(clock).status == "current" and clock.asked == 1
+    )  # nothing to replace
+
+
+def test_a_clock_that_expires_while_a_large_source_is_read_keeps_the_old_mirror(
+    world, monkeypatch
+):
+    world.grow(0)
+    assert world.copy().status == "copied"
+    old = world.mirror.read_bytes()
+    line = b'{"v":1,"event":"flagged","pad":"' + b"x" * 200 + b'"}\n'
+    with open(world.src.path, "ab") as handle:
+        handle.write(line * 18)  # a source near the (lowered) cap of one mirror
+    size = world.src.path.stat().st_size
+    monkeypatch.setattr(ds, "MAX_SOURCE_BYTES", size + 100)
+    # time to spare when the source is started, none left by the time the new copy is ready
+    clock = Clock(100.0, then=0.5)
+
+    got = world.copy(clock)
+
+    assert (got.status, got.reason) == ("pending", "mirror_pending")
+    assert world.mirror.read_bytes() == old
+    assert world.folder_names() == [
+        "decisions.lock",
+        "issue-989.jsonl",
+    ]  # temporary file removed
+    # the next tick completes the copy
+    done = world.copy()
+    assert (
+        done.status == "copied"
+        and world.mirror.read_bytes() == world.src.path.read_bytes()
+    )
+
+
+# ---- one lock at a time, and a busy lock
+
+
+def test_no_operation_holds_two_locks(world, monkeypatch):
+    world.grow(0, 1)
+    held: list[Path] = []
+    log: list[tuple[str, str]] = []
+    real = ds.locked
+
+    @contextlib.contextmanager
+    def tracking(path, lock_name, timeout=10):
+        with real(path, lock_name, timeout):
+            held.append(Path(path))
+            log.append(("take", str(Path(path).parent)))
+            assert len(held) == 1, f"two locks held at once: {held}"
+            try:
+                yield
+            finally:
+                held.pop()
+
+    monkeypatch.setattr(ds, "locked", tracking)
+
+    assert world.copy().status == "copied"
+
+    assert log == [
+        (
+            "take",
+            str(world.src.root / ".dev" / "decisions"),
+        ),  # the source lock, released first
+        ("take", str(world.coord.folder)),  # then the destination folder's lock
+    ]
+
+
+@pytest.mark.parametrize("which", ["source", "destination"])
+def test_a_busy_lock_is_a_retryable_failure_and_changes_nothing(world, which):
+    world.grow(0)
+    assert world.copy().status == "copied"
+    old = world.mirror.read_bytes()
+    world.grow(1)
+    busy = world.src.path if which == "source" else world.coord.source_path
+
+    with ds.locked(busy, ds.LOCK_NAME):
+        got = world.copy(lock_timeout=0.2)
+
+    assert (got.status, got.reason) == ("failed", "lock_timeout")
+    assert world.mirror.read_bytes() == old
+    assert world.copy().status == "copied"
+
+
+def test_a_symlinked_mirror_is_refused_and_nothing_is_written_through_it(world, root):
+    world.grow(0)
+    world.coord.folder.mkdir(parents=True)
+    target = root / "elsewhere.jsonl"
+    target.write_bytes(b"precious\n")
+    world.mirror.symlink_to(target)
+
+    got = world.copy()
+
+    assert (got.status, got.reason) == ("failed", "symlink")
+    assert target.read_bytes() == b"precious\n"
+
+
+# ---- the module step: tokens, the Coordinator lookup failure, the module's clock
+
+
+def ctx_for(root: Path, *, seconds_left: float = 100.0, **params) -> ModuleContext:
+    return ModuleContext(
+        now=STAMP_NOW,
+        deadline=time.monotonic() + seconds_left,
+        root=root,
+        state_dir=root / "state",
+        params=params,
+    )
+
+
+def source_map_of(
+    world, *sources: Source, coordinator=None
+) -> decision_ingest.SourceMap:
+    return decision_ingest.SourceMap(
+        list(sources), world.coord if coordinator is None else coordinator
+    )
+
+
+def test_the_module_step_copies_every_registered_source_and_reports_nothing_when_healthy(
+    world, root
+):
+    other = world.worktree("issue-7")
+    world.grow(0)
+    world.grow(3, src=other)
+    own = Source("Coordinator", world.coord.root)
+    append(own.path, asked(5), by=BY)
+    sources = source_map_of(world, own, world.src, other)
+
+    tokens, warning = ask_module.MODULE._mirror(sources, ctx_for(root))
+
+    assert (tokens, warning) == (set(), False)
+    assert (
+        world.coord.folder / "issue-989.jsonl"
+    ).read_bytes() == world.src.path.read_bytes()
+    assert (
+        world.coord.folder / "issue-7.jsonl"
+    ).read_bytes() == other.path.read_bytes()
+    assert world.folder_names() == [
+        "Coordinator.jsonl",
+        "decisions.lock",
+        "issue-7.jsonl",
+        "issue-989.jsonl",
+    ]
+
+
+def test_a_failed_coordinator_lookup_copies_nothing_and_records_its_token(world, root):
+    world.grow(0)
+    for failure, token in (
+        (Failure("coordinator_checkout_missing"), "coordinator_checkout_missing"),
+        (Failure("coordinator_checkout_ambiguous"), "coordinator_checkout_ambiguous"),
+        (Failure("origin_unreadable"), "ledger_unwritten"),
+        (Failure("worktree_list_failed"), "ledger_unwritten"),
+    ):
+        sources = source_map_of(world, world.src, coordinator=failure)
+        assert ask_module.MODULE._mirror(sources, ctx_for(root)) == ({token}, False)
+    assert not world.coord.folder.exists()
+    sources = decision_ingest.SourceMap(Failure("worktree_list_failed"), world.coord)
+    assert ask_module.MODULE._mirror(sources, ctx_for(root)) == (
+        {"ledger_unwritten"},
+        False,
+    )
+
+
+def test_the_module_step_reports_the_diverged_and_pending_tokens(world, root):
+    world.grow(0, 1)
+    first_line = world.src.path.read_bytes().split(b"\n", 1)[0] + b"\n"
+    world.coord.folder.mkdir(parents=True)
+    world.mirror.write_bytes(first_line + b"not the second line\n")
+    sources = source_map_of(world, world.src)
+
+    assert ask_module.MODULE._mirror(sources, ctx_for(root)) == (
+        {"mirror_diverged"},
+        False,
+    )
+    # under the reserve of the module's own budget: pending, and nothing is touched
+    world.mirror.write_bytes(first_line)
+    short = ctx_for(root, seconds_left=ds.MIRROR_RESERVE_S - 1.0)
+    assert ask_module.MODULE._mirror(sources, short) == ({"mirror_pending"}, False)
+    assert world.mirror.read_bytes() == first_line
+    # a busy lock is the lock token and the mirror is still not current
+    with ds.locked(world.src.path, ds.LOCK_NAME):
+        busy = ask_module.MODULE._mirror(
+            sources, ctx_for(root, ledger_lock_timeout=0.2)
+        )
+    assert busy == ({"lock_timeout", "mirror_pending"}, False)
+    # the next tick completes the copy
+    assert ask_module.MODULE._mirror(sources, ctx_for(root)) == (set(), False)
+    assert world.mirror.read_bytes() == world.src.path.read_bytes()
+
+
+def test_the_module_step_reports_the_folder_warning_and_survives_a_fault(
+    world, root, monkeypatch
+):
+    world.grow(0)
+    sources = source_map_of(world, world.src)
+    monkeypatch.setattr(ds, "MAX_FOLDER_BYTES", 10)
+    assert ask_module.MODULE._mirror(sources, ctx_for(root)) == (set(), True)
+
+    def boom(*a, **k):
+        raise RuntimeError("a ledger fault")
+
+    monkeypatch.setattr(ds, "copy_mirror", boom)
+    assert ask_module.MODULE._mirror(sources, ctx_for(root)) == (
+        {"ledger_unwritten"},
+        False,
+    )
diff --git a/tests/asks/test_module_relay.py b/tests/asks/test_module_relay.py
index b796431f6..6ce7b3c93 100644
--- a/tests/asks/test_module_relay.py
+++ b/tests/asks/test_module_relay.py
@@ -527,3 +527,71 @@ def test_no_new_engine_module_timer_or_wake_is_registered():
     assert [s.name for s in registry.modules()] == ["sweep", "asks", "coord_watch"]
     assert ask_module.SPEC.needs == ("sweep",)
     assert ask_module.SPEC.trigger == "engine-tick"
+
+
+# =====================================================================================
+# The mirror copy step of ``output`` (issue 989, Task 15; requirements 6.7 steps 1, 2 and 5, check O).
+# =====================================================================================
+
+
+def test_a_grown_source_reaches_its_mirror_in_the_same_tick_and_after_the_relay(
+    env, tmp_path
+):
+    scan = work_scan(env, tmp_path, [work_ask(env)])
+    mirror = env.coordinator / ".dev" / "decisions" / "issue-989.jsonl"
+
+    first = run_module(ctx_of(env, scan))
+
+    assert (first.ok, first.reason) == (True, None)
+    assert mirror.read_bytes() == env.work_file.read_bytes() != b""
+    assert first.payload["mirror_folder_warning"] is False
+    assert len(sends(env)) == 1 and not env.coordinator_file.exists()
+    held = mirror.stat().st_mtime_ns
+    second = run_module(ctx_of(env, scan))  # nothing grew: nothing is written
+    assert (second.reason, mirror.stat().st_mtime_ns) == (None, held)
+
+
+def test_a_diverged_mirror_ends_degraded_and_the_relay_still_goes_out(env, tmp_path):
+    scan = work_scan(env, tmp_path, [work_ask(env)])
+    run_module(ctx_of(env, scan))
+    mirror = env.coordinator / ".dev" / "decisions" / "issue-989.jsonl"
+    first_line = env.work_file.read_bytes().split(b"\n", 1)[0] + b"\n"
+    mirror.write_bytes(first_line + b"edited by hand\n")
+    env.work_file.write_bytes(env.work_file.read_bytes() * 1)  # unchanged source
+
+    out = run_module(ctx_of(env, scan))
+
+    assert (out.ok, out.reason) == (True, ask_module.REASON_MIRROR_DIVERGED)
+    assert out.payload["ledger_reasons"] == ["mirror_diverged"]
+    assert mirror.read_bytes() == first_line + b"edited by hand\n"
+
+
+def test_a_missing_coordinator_checkout_copies_nothing_and_keeps_its_token(
+    env, tmp_path
+):
+    env.git.listing = porcelain((env.main, "master"), (env.work, "ironbelly/issue-989"))
+    scan = work_scan(env, tmp_path, [work_ask(env)])
+
+    out = run_module(ctx_of(env, scan))
+
+    assert out.payload["ledger_reasons"] == ["coordinator_checkout_missing"]
+    assert not (env.coordinator / ".dev").exists()
+
+
+def test_a_module_budget_under_the_reserve_leaves_the_mirror_pending_and_the_next_tick_copies(
+    env, tmp_path
+):
+    scan = work_scan(env, tmp_path, [work_ask(env)])
+    mirror = env.coordinator / ".dev" / "decisions" / "issue-989.jsonl"
+
+    # 4 s left: the source line is written by step 1, the send waits (the relay reason wins the
+    # single slot), and the copy is skipped under its 5 s reserve and listed as pending
+    short = run_module(ctx_of(env, scan, seconds_left=4.0))
+
+    assert (short.ok, short.reason) == (True, ask_module.REASON_DEFERRED)
+    assert short.payload["ledger_reasons"] == ["mirror_pending"]
+    assert env.work_file.exists() and not mirror.exists()
+
+    later = run_module(ctx_of(env, scan))
+
+    assert later.reason is None and mirror.read_bytes() == env.work_file.read_bytes()


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- copy_mirror, CopyResult, MIRROR_RESERVE_S, MIRROR_DIVERGED, MIRROR_PENDING, _replace (all new in src/superclaude/cli/asks/decision_store.py): the only production caller is AsksRelayModule._mirror in src/superclaude/cli/asks/module.py (called from output after _forward). Tasks 16 and 17 will call copy_mirror (retire_copy) later.
- module.py REASON_MIRROR_DIVERGED and REASON_MIRROR_PENDING were string constants before this task; they now alias the store's constants (same values, mirror_diverged and mirror_pending). REASON_ORDER and pick_reason are meant to be unchanged: verify that from the diff.
- The module payload gained one key, mirror_folder_warning (the plan asks only that the 75 percent folder total "only warns"; the implementer needed a place to report it).
- Implementer's choices to judge against the acceptance criteria and the plan text (blocking only when a criterion or the plan's stated behaviour is not met): remaining is a callable returning seconds left (so it can be asked before each source and again before os.replace); the first-line hash is taken without the LF (the requirements are silent); a source with no committed bytes is skipped before the time check; a failed copy (busy lock, symlink, oversize, I/O error) reports mirror_pending and a busy lock also adds lock_timeout; origin_unreadable and worktree_list_failed map to ledger_unwritten; when a repair changes a source's first line, the old mirror is left alone and a hash-suffixed mirror is written (not handled as diverged).
- No lock may be held while another is taken (plan: no operation holds two locks); check the code path for this, not only the test.
- Engine pin tests (test_registry_modules.py, test_allowlist_asks.py, test_allowlist_isolation.py, test_callsite_inventory.py, test_callsite_static.py, test_import_boundaries.py) were run by the implementer and need no change (131 passed).
- Task evidence: implementer's log .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t15-test.log (89 passed in the rollup and module-relay files; 1221 passed in tests/asks plus tests/engine; ruff check and format pass). The package gate runs after Task 17, not now.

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
