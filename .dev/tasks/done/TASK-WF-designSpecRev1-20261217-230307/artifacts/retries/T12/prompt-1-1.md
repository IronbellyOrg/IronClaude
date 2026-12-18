8df4b1cf18f09dc9ecafd80e0a80adaac3f74614
Review one task for spec compliance.

Task brief: ## Task 12: Hook the ledger steps into the asks engine module

Depends on: Task 11

In `src/superclaude/cli/asks/module.py` change `AsksRelayModule.output` (lines 108 to 148): call `decision_ingest.record_scan` before `relay.send` (line 117), then the forward reader after it, under a time check against the module budget (`SPEC timeout_s=45.0`, line 225, inside the engine tick budget validated at `src/superclaude/cli/engine/registry.py:34`). A failed append never blocks the relay of that ask (design section 5.1, decision D-2): the run is `degraded` with new reason token `ledger_unwritten` and the append is retried on the next tick from the same payload. Add reason tokens next to `REASON_*` at lines 60 to 65 and state one order for the single `reason` slot of `ModuleOutput` (set at lines 128 to 146; M-3): the four relay reasons keep their order and win; then `ledger_unwritten`, `lock_timeout` (use for ledger locks), `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `mirror_diverged`, `mirror_pending` (produced by Task 15) and the token of a stopped forward read; every ledger token present also goes in a `ledger_reasons` list in the module payload so none is hidden. Extend the existing `env` fixture of `tests/asks/test_module_relay.py` (its tests use `root=env.tmp`, which is not a git checkout, and assert the exact reason, lines 71 to 76 and 150 to 239) with a fake git answer for the `worktree list` template and a healthy temporary Coordinator source, so the old reason assertions stay as written (M-7), and add missing-checkout and simultaneous relay-and-ledger failure cases. Do not register a new module (`MODULES` at `src/superclaude/cli/engine/registry.py:13-17` is unchanged). Extend `tests/asks/test_module_relay.py`; run `tests/engine/test_registry_modules.py`, `test_allowlist_asks.py`, `test_allowlist_isolation.py` and `test_callsite_inventory.py`.

Covers: REQ-989001, REQ-989002

Acceptance criteria:
- `uv run pytest tests/asks tests/engine -q` passes; a tick over a fixture scan writes one `asked` per ask before the relay of that ask is sent (check A) and a second tick over the same scan writes nothing new and sends nothing new.
- With the ledger forced to fail (lock held), the relay is still sent for the ask, the module output carries reason `ledger_unwritten`, and the next tick writes the missing `asked` line.
- The ledger work for 2,000 open entries finishes within 5 seconds in a test (NFR-006), and no new engine module, timer or wake is registered (check H).
- The old reason assertions of `tests/asks/test_module_relay.py` pass unchanged on the extended fixture; a run with a relay reason and a ledger token reports the relay reason in `reason` and the ledger token in `ledger_reasons`; with the relay healthy and the ledger forced to fail, `reason` is `ledger_unwritten`.

AC ids (source order): T12.AC1; T12.AC2; T12.AC3; T12.AC4
T12.AC1 = `uv run pytest tests/asks tests/engine -q` passes; a tick over a fixture scan writes one `asked` per ask before the relay of that ask is sent (check A) and a second tick over the same scan writes nothing new and sends nothing new.
T12.AC2 = With the ledger forced to fail (lock held), the relay is still sent for the ask, the module output carries reason `ledger_unwritten`, and the next tick writes the missing `asked` line.
T12.AC3 = The ledger work for 2,000 open entries finishes within 5 seconds in a test (NFR-006), and no new engine module, timer or wake is registered (check H).
T12.AC4 = The old reason assertions of `tests/asks/test_module_relay.py` pass unchanged on the extended fixture; a run with a relay reason and a ledger token reports the relay reason in `reason` and the ledger token in `ledger_reasons`; with the relay healthy and the ledger forced to fail, `reason` is `ledger_unwritten`.
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 8df4b1cf18f09dc9ecafd80e0a80adaac3f74614
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/module.py b/src/superclaude/cli/asks/module.py
index 4788f961d..b294a8b42 100644
--- a/src/superclaude/cli/asks/module.py
+++ b/src/superclaude/cli/asks/module.py
@@ -15,11 +15,18 @@ starts no sweep of its own. The four stages:
   Run ledger, send each unrelayed ask once to the Run. Before every send it asks whether the module still
   has the 30 s an Orca call can take, so a send is never started that the deadline would cut short.
 
-Reason tokens (``engine status`` shows them): ``scan_failed`` and ``lock_timeout`` end ``failed``;
-``run_mismatch`` (no coordinator Run and no single Run in the scan), ``send_failed`` (a send was not
-accepted), ``coverage_unknown`` (the scan could not tell it saw every ask) and ``send_deferred`` (the
-time budget ran out before an ask's send, so its delivery is still pending) end ``degraded``. The
-send carries ``--from ask-relay`` (``policy.ASK_FROM``): the tick has no terminal.
+The decision ledger (issue 989) adds two steps around the relay in ``output``: ``record_scan`` appends an
+``asked`` event for each own-project ask before ``relay.send`` runs, and the forward transcript reader
+runs after it, on the time the module has left. A ledger step that fails never stops the relay (design
+decision D-2): the run ends ``degraded`` with a ledger token, and the next tick writes what is missing.
+
+Reason tokens (``engine status`` shows them): ``scan_failed`` and ``lock_timeout`` (the relay's own lock)
+end ``failed``; ``run_mismatch`` (no coordinator Run and no single Run in the scan), ``send_failed`` (a
+send was not accepted), ``coverage_unknown`` (the scan could not tell it saw every ask) and
+``send_deferred`` (the time budget ran out before an ask's send, so its delivery is still pending) end
+``degraded``, and so do the ledger tokens below. The ``reason`` slot holds one token, the first present
+in ``REASON_ORDER``; the payload's ``ledger_reasons`` lists every ledger token present. The send carries
+``--from ask-relay`` (``policy.ASK_FROM``): the tick has no terminal.
 
 ``AsksModule`` and ``run_check`` are the manual ``asks relay --check``: ``relay.check`` called whole. It
 stays a command a person can run; nothing schedules it any more.
@@ -31,6 +38,7 @@ test that patches them there still lands.
 from __future__ import annotations
 
 import functools
+from collections.abc import Iterable
 from dataclasses import dataclass
 from datetime import datetime
 from pathlib import Path
@@ -44,11 +52,13 @@ from superclaude.cli.engine.contract import (
     ModuleOutput,
     ModuleSpec,
     call_timeout,
+    remaining_s,
 )
-from superclaude.cli.engine.state import LockTimeout
+from superclaude.cli.engine.state import LOCK_TIMEOUT_SECONDS, LockTimeout
 from superclaude.cli.sweep import ledger as run_ledger
 
-from . import relay, store
+from . import decision_ingest, decision_store, relay, store
+from .decision_store import Failure, Source
 from .policy import (  # noqa: F401  (the policies are named here: they are this module's data)
     ASK_CONTROL,
     ASK_READ_GIT,
@@ -66,6 +76,81 @@ REASON_COVERAGE = "coverage_unknown"
 REASON_DEFERRED = (
     "send_deferred"  # an ask waited because the time budget ran out before its send
 )
+# The decision ledger tokens (issue 989). ``REASON_LOCK`` is also the token of a busy ledger lock.
+REASON_LEDGER = (
+    "ledger_unwritten"  # an ask has no durable ``asked`` line yet; retried next tick
+)
+REASON_CHECKOUT_MISSING = "coordinator_checkout_missing"
+REASON_CHECKOUT_AMBIGUOUS = "coordinator_checkout_ambiguous"
+REASON_MIRROR_DIVERGED = "mirror_diverged"  # produced by the mirror copy (Task 15)
+REASON_MIRROR_PENDING = "mirror_pending"  # produced by the mirror copy (Task 15)
+# The token of a stopped forward read: the label ``ForwardResult.behind`` stands for (requirements
+# 6.11 step 6), set when the read stopped before the end of a transcript or before a transcript.
+REASON_CURSOR_BEHIND = "cursor_behind"
+
+# The one order of the single ``reason`` slot of ``ModuleOutput`` (review finding M-3): the four relay
+# reasons keep their order and win; then the ledger tokens in this order.
+RELAY_REASONS = (REASON_RUN, REASON_SEND, REASON_COVERAGE, REASON_DEFERRED)
+LEDGER_REASONS = (
+    REASON_LEDGER,
+    REASON_LOCK,
+    REASON_CHECKOUT_MISSING,
+    REASON_CHECKOUT_AMBIGUOUS,
+    REASON_MIRROR_DIVERGED,
+    REASON_MIRROR_PENDING,
+    REASON_CURSOR_BEHIND,
+)
+REASON_ORDER = (*RELAY_REASONS, *LEDGER_REASONS)
+
+LEDGER_RESERVE_S = (
+    5.0  # time the forward read leaves for the work after it (NFR-006 floor, M-3)
+)
+_NOT_LOSS = "transcript_unreadable"  # a transcript that vanished between listing and read loses nothing
+
+# The git runner of the ledger lookups, read at call time so a test can replace it. It checks every
+# argv against the module's git allowlist before a process starts.
+git_runner = decision_store.default_git_runner
+
+
+def pick_reason(present: Iterable[str]) -> str | None:
+    """The first token of ``REASON_ORDER`` among ``present``, or None."""
+    found = set(present)
+    return next((t for t in REASON_ORDER if t in found), None)
+
+
+def _loss_tokens(unwritten: Iterable[Any], lock_timeout: bool) -> set[str]:
+    """The ledger tokens of what a ledger step could not write."""
+    lost = [u.reason for u in unwritten if u.reason != _NOT_LOSS]
+    tokens = {
+        r for r in lost if r in (REASON_CHECKOUT_MISSING, REASON_CHECKOUT_AMBIGUOUS)
+    }
+    if lost:
+        tokens.add(REASON_LEDGER)
+    if lock_timeout:
+        tokens.add(REASON_LOCK)
+    return tokens
+
+
+def _transcripts(registered: list[Source]) -> list[Path]:
+    """The transcripts of the registered checkouts, newest first (the sweep's folder rule).
+
+    A project folder that is a symlink to another folder is never read, as in ``probes._read_transcripts``.
+    """
+    projects = Path.home() / ".claude" / "projects"
+    found: list[tuple[float, Path]] = []
+    for source in registered:
+        folder = projects / relay._project_key(str(source.root))
+        try:
+            if folder.resolve() != projects.resolve() / folder.name:
+                continue
+            for entry in folder.glob("*.jsonl"):
+                if entry.is_file() and not entry.is_symlink():
+                    found.append((entry.stat().st_mtime, entry))
+        except OSError:
+            continue
+    return [
+        path for _, path in sorted(found, key=lambda item: (-item[0], str(item[1])))
+    ]
 
 
 @dataclass(frozen=True)
@@ -114,6 +199,9 @@ class AsksRelayModule:
         run_ledger_file = params.get("run_ledger_file") or run_ledger.ledger_path(None)
         wanted = orca.ORCA_TIMEOUT_SECONDS
         payload = result.payload
+        sources, ledger = self._lookup(ctx)
+        if sources is not None:
+            ledger |= self._record(payload, result.run_id, sources, ctx)
         try:
             summary = relay.send(
                 ctx.now.replace(microsecond=0),
@@ -125,16 +213,17 @@ class AsksRelayModule:
             )
         except LockTimeout:
             return ModuleOutput(ok=False, payload=None, reason=REASON_LOCK, exit_code=3)
-        no_run = result.run_id is None and relay.single_run(payload) is None
-        reason = None
-        if no_run:
-            reason = REASON_RUN
-        elif summary["failed"]:
-            reason = REASON_SEND
-        elif summary["scan"] != "complete":
-            reason = REASON_COVERAGE
-        elif summary["deferred"]:
-            reason = REASON_DEFERRED
+        if sources is not None:
+            ledger |= self._forward(result.run_id, sources, ctx)
+        present = set(ledger)
+        if result.run_id is None and relay.single_run(payload) is None:
+            present.add(REASON_RUN)
+        if summary["failed"]:
+            present.add(REASON_SEND)
+        if summary["scan"] != "complete":
+            present.add(REASON_COVERAGE)
+        if summary["deferred"]:
+            present.add(REASON_DEFERRED)
         return ModuleOutput(
             ok=True,
             payload={
@@ -143,11 +232,84 @@ class AsksRelayModule:
                 "failed": len(summary["failed"]),
                 "skipped": len(summary["skipped"]),
                 "deferred": len(summary["deferred"]),
+                "ledger_reasons": [t for t in LEDGER_REASONS if t in ledger],
             },
-            reason=reason,
+            reason=pick_reason(present),
             exit_code=0,
         )
 
+    def _lookup(
+        self, ctx: ModuleContext
+    ) -> tuple[decision_ingest.SourceMap | None, set[str]]:
+        """The registered checkouts and the Coordinator checkout, and the tokens they already carry."""
+        try:
+            sources = decision_ingest.source_map(git_runner, ctx.root)
+        except (
+            Exception
+        ):  # a ledger fault never stops the relay (D-2); the run is degraded
+            return None, {REASON_LEDGER}
+        coordinator = sources.coordinator
+        found = set()
+        if isinstance(coordinator, Failure) and coordinator.reason in (
+            REASON_CHECKOUT_MISSING,
+            REASON_CHECKOUT_AMBIGUOUS,
+        ):
+            found.add(coordinator.reason)
+        return sources, found
+
+    def _record(
+        self,
+        payload: dict[str, Any],
+        run_id: str | None,
+        sources: decision_ingest.SourceMap,
+        ctx: ModuleContext,
+    ) -> set[str]:
+        """Step 1: one ``asked`` per ask, before the relay. Returns the ledger tokens of what failed."""
+        try:
+            summary = decision_ingest.record_scan(
+                payload,
+                ctx.now.replace(microsecond=0),
+                sources=sources,
+                run_id=run_id,
+                lock_timeout=ctx.params.get(
+                    "ledger_lock_timeout", LOCK_TIMEOUT_SECONDS
+                ),
+            )
+        except Exception:  # D-2: the relay still goes out
+            return {REASON_LEDGER}
+        return _loss_tokens(summary.unwritten, summary.lock_timeout)
+
+    def _forward(
+        self, run_id: str | None, sources: decision_ingest.SourceMap, ctx: ModuleContext
+    ) -> set[str]:
+        """Step 3: the forward transcript read, on the time left; it runs after the relay."""
+        if isinstance(sources.registered, Failure):
+            return {
+                REASON_LEDGER
+            }  # the checkouts could not be listed: no transcript is known
+        transcripts = _transcripts(sources.registered)
+        if not transcripts:
+            return set()
+        budget = remaining_s(ctx) - LEDGER_RESERVE_S
+        if budget <= 0:
+            return {REASON_CURSOR_BEHIND}
+        reader = decision_ingest.ForwardReader(
+            ctx.state_dir / decision_ingest.CURSOR_NAME,
+            sources=sources,
+            run_id=run_id,
+            lock_timeout=ctx.params.get("ledger_lock_timeout", LOCK_TIMEOUT_SECONDS),
+        )
+        try:
+            out = reader.read(
+                transcripts, budget_s=budget, now=ctx.now.replace(microsecond=0)
+            )
+        except Exception:  # D-2
+            return {REASON_LEDGER}
+        tokens = _loss_tokens(out.unwritten, out.lock_timeout)
+        if out.behind:
+            tokens.add(REASON_CURSOR_BEHIND)
+        return tokens
+
 
 class AsksModule:
     """``asks relay --check`` behind the four-stage contract (the manual precheck)."""
diff --git a/tests/asks/test_module_relay.py b/tests/asks/test_module_relay.py
index 6749d0e4e..333b11c77 100644
--- a/tests/asks/test_module_relay.py
+++ b/tests/asks/test_module_relay.py
@@ -9,18 +9,29 @@ from __future__ import annotations
 
 import json
 import time
+from pathlib import Path
 
 import pytest
 
+from superclaude.cli.asks import decision_ingest, relay, store
 from superclaude.cli.asks import module as ask_module
-from superclaude.cli.asks import relay, store
+from superclaude.cli.asks.decision_fold import fold
+from superclaude.cli.asks.decision_store import LOCK_NAME, read_source
 from superclaude.cli.coord_watch import target as watch_target
-from superclaude.cli.engine import worker
+from superclaude.cli.engine import registry, worker
 from superclaude.cli.engine.contract import ModuleContext, ModuleOutput
-from superclaude.cli.engine.state import LockTimeout, read_module_state, root_key
+from superclaude.cli.engine.state import (
+    LockTimeout,
+    locked,
+    read_module_state,
+    root_key,
+)
 from superclaude.cli.sweep import ledger as run_ledger
 
+from . import test_decision_matching as tm
 from .test_asks import NOW, RUN, an_ask, payload_of
+from .test_decision_append import lines_of
+from .test_decision_rollup import FakeGit, porcelain
 
 OTHER = "run_ffffffffffff"
 MODULE = ask_module.MODULE
@@ -29,7 +40,13 @@ ASK_ID = "ask1:S1:rec:u-1#0"
 
 @pytest.fixture
 def env(tmp_path, monkeypatch):
-    """Ledgers under tmp_path, a recording Orca runner and a settable coordinator-Run lookup."""
+    """Ledgers under tmp_path, a recording Orca runner and a settable coordinator-Run lookup.
+
+    The decision ledger (issue 989) is healthy here: a fake git answer lists the checkout of the
+    engine root (``e.main``), one worktree (``e.work``) and the Coordinator checkout (``e.coordinator``),
+    all under ``tmp_path``, and the home folder holds no transcript. The old reason assertions below
+    therefore see no ledger token.
+    """
     asks_file = tmp_path / "state" / "asks.json"
     run_file = tmp_path / "state" / "run-ledger.json"
     run_file.parent.mkdir(parents=True)
@@ -61,10 +78,31 @@ def env(tmp_path, monkeypatch):
         found,
     )
     e.tmp = tmp_path
+    base = tmp_path.resolve()
+    e.main, e.work, e.coordinator = (
+        base,  # the engine root of ``ctx_of``
+        base / "worktrees" / "issue-989",
+        base / "worktrees" / "Coordinator",
+    )
+    for folder in (e.work, e.coordinator):
+        folder.mkdir(parents=True)
+    e.git = FakeGit(
+        porcelain(
+            (e.main, "master"),
+            (e.work, "ironbelly/issue-989"),
+            (e.coordinator, "Coordinator"),
+        )
+    )
+    monkeypatch.setattr(ask_module, "git_runner", e.git)
+    monkeypatch.setenv("HOME", str(base / "home"))
+    for folder in (e.main, e.work, e.coordinator, Path.home()):
+        assert base in (folder, *folder.parents)  # every writable root is temporary
+    e.work_file = e.work / ".dev" / "decisions" / "issue-989.jsonl"
+    e.coordinator_file = e.coordinator / ".dev" / "decisions" / "Coordinator.jsonl"
     return e
 
 
-def ctx_of(env, scan, *, seconds_left=100.0, now=NOW, upstream=True):
+def ctx_of(env, scan, *, seconds_left=100.0, now=NOW, upstream=True, **params):
     hand_off = (
         {"sweep": ModuleOutput(True, {"sweep": scan}, None, 0)} if upstream else {}
     )
@@ -73,7 +111,11 @@ def ctx_of(env, scan, *, seconds_left=100.0, now=NOW, upstream=True):
         deadline=time.monotonic() + seconds_left,
         root=env.tmp,
         state_dir=env.tmp / "state",
-        params={"ledger_file": env.asks_file, "run_ledger_file": env.run_file},
+        params={
+            "ledger_file": env.asks_file,
+            "run_ledger_file": env.run_file,
+            **params,
+        },
         upstream=hand_off,
     )
 
@@ -241,3 +283,235 @@ def test_the_worker_maps_the_output_to_the_state_record(
         worker.module_state_path(root_key(root), "asks", env.tmp / "engine-state")
     )
     assert record is not None and record.status == status
+
+
+# =====================================================================================
+# The decision ledger steps of ``output`` (issue 989, Task 12; checks A and H, NFR-006).
+# Every ledger file, transcript and cursor sits under ``tmp_path`` (the ``env`` fixture asserts it).
+# The tests that carry no ``stand_in`` mark build no successful tool result.
+# =====================================================================================
+
+
+def work_ask(env, ask_id=ASK_ID, **kw):
+    """An ask of the project of ``env.work``, the one registered worktree of the fake answer."""
+    return an_ask(ask_id, project_key=relay._project_key(str(env.work)), **kw)
+
+
+def work_scan(env, tmp_path, asks, **kw):
+    scan = payload_of(tmp_path, asks, **kw)
+    scan["scope"]["root"] = str(env.work)
+    return scan
+
+
+def asked_ids(path):
+    return [e["ask_id"] for e in lines_of(path) if e["event"] == "asked"]
+
+
+def tape_of(env, session, *records):
+    """A transcript of ``session`` in the project folder of ``env.work`` (under the temporary home)."""
+    folder = Path.home() / ".claude" / "projects" / relay._project_key(str(env.work))
+    folder.mkdir(parents=True, exist_ok=True)
+    path = folder / f"{session}.jsonl"
+    path.write_text("".join(json.dumps(r) + "\n" for r in records))
+    assert env.tmp.resolve() in path.resolve().parents
+    return path
+
+
+def test_a_tick_writes_one_asked_per_ask_before_it_is_sent_and_a_second_tick_writes_nothing(
+    env, tmp_path, monkeypatch
+):
+    other = "ask1:S1:rec:u-2#0"
+    scan = work_scan(env, tmp_path, [work_ask(env), work_ask(env, other)])
+    unspied = relay.orca_runner
+    at_send: list[list[str]] = []
+
+    def spy(argv):
+        if argv[:2] == ["orchestration", "send"]:
+            at_send.append(
+                asked_ids(env.work_file)
+            )  # what the ledger holds as the send starts
+        return unspied(argv)
+
+    monkeypatch.setattr(relay, "orca_runner", spy)
+
+    first = run_module(ctx_of(env, scan))
+    held = env.work_file.read_bytes()
+    second = run_module(ctx_of(env, scan))
+
+    assert (first.reason, first.payload["relayed"]) == (None, 2)
+    assert at_send == [[ASK_ID, other], [ASK_ID, other]]  # both written before any send
+    assert asked_ids(env.work_file) == [ASK_ID, other]
+    assert (second.reason, second.payload["relayed"]) == (None, 0)
+    assert env.work_file.read_bytes() == held and len(sends(env)) == 2
+    assert first.payload["ledger_reasons"] == second.payload["ledger_reasons"] == []
+
+
+def test_a_busy_ledger_still_relays_the_ask_and_the_next_tick_writes_the_missing_line(
+    env, tmp_path
+):
+    scan = work_scan(env, tmp_path, [work_ask(env)])
+    env.work_file.parent.mkdir(parents=True)
+
+    with locked(env.work_file, lock_name=LOCK_NAME):
+        held = run_module(ctx_of(env, scan, ledger_lock_timeout=0.2))
+
+    assert (held.ok, held.reason) == (True, ask_module.REASON_LEDGER)
+    assert held.payload["ledger_reasons"] == ["ledger_unwritten", "lock_timeout"]
+    assert held.payload["relayed"] == 1 and len(sends(env)) == 1
+    assert not env.work_file.exists()
+
+    later = run_module(ctx_of(env, scan))
+
+    assert (later.ok, later.reason, later.payload["ledger_reasons"]) == (True, None, [])
+    assert asked_ids(env.work_file) == [ASK_ID]
+    assert later.payload["relayed"] == 0 and len(sends(env)) == 1  # sent once only
+
+
+def test_a_relay_reason_and_a_ledger_token_report_the_relay_reason_and_list_both(
+    env, tmp_path
+):
+    scan = work_scan(env, tmp_path, [work_ask(env)])
+    env.answers["orca"] = (1, "")  # the send is refused
+    env.work_file.parent.mkdir(parents=True)
+
+    with locked(env.work_file, lock_name=LOCK_NAME):
+        out = run_module(ctx_of(env, scan, ledger_lock_timeout=0.2))
+
+    assert (out.ok, out.reason) == (True, ask_module.REASON_SEND)
+    assert out.payload["ledger_reasons"] == ["ledger_unwritten", "lock_timeout"]
+    assert out.payload["failed"] == 1
+
+
+def test_a_missing_coordinator_checkout_is_a_token_and_the_relay_still_goes_out(
+    env, tmp_path
+):
+    env.git.listing = porcelain((env.main, "master"), (env.work, "ironbelly/issue-989"))
+    scan = work_scan(env, tmp_path, [work_ask(env)])  # the ask resolves to its worktree
+
+    out = run_module(ctx_of(env, scan))
+
+    assert (out.ok, out.reason) == (True, ask_module.REASON_CHECKOUT_MISSING)
+    assert out.payload["ledger_reasons"] == ["coordinator_checkout_missing"]
+    assert asked_ids(env.work_file) == [ASK_ID] and len(sends(env)) == 1
+
+
+def test_an_ambiguous_coordinator_checkout_and_an_unplaced_ask_fail_the_ledger_not_the_relay(
+    env, tmp_path
+):
+    second = env.coordinator.parent / "Coordinator-2"
+    second.mkdir()
+    env.git.listing = porcelain(
+        (env.main, "master"), (env.coordinator, "Coordinator"), (second, "Coordinator")
+    )
+    scan = payload_of(
+        tmp_path, [an_ask()]
+    )  # no registered worktree has this ask's project
+
+    out = run_module(ctx_of(env, scan))
+
+    assert (out.ok, out.reason) == (True, ask_module.REASON_LEDGER)
+    assert out.payload["ledger_reasons"] == [
+        "ledger_unwritten",
+        "coordinator_checkout_ambiguous",
+    ]
+    assert len(sends(env)) == 1 and not env.coordinator_file.exists()
+
+
+def test_a_listing_that_fails_degrades_the_run_and_still_relays(env, tmp_path):
+    env.git.listing = 1  # the worktree listing fails
+    scan = work_scan(env, tmp_path, [work_ask(env)])
+
+    out = run_module(ctx_of(env, scan))
+
+    assert (out.ok, out.reason) == (True, ask_module.REASON_LEDGER)
+    assert out.payload["ledger_reasons"] == ["ledger_unwritten"]
+    assert len(sends(env)) == 1
+
+
+def test_the_reason_slot_has_one_order_and_the_relay_reasons_win():
+    assert ask_module.REASON_ORDER == (
+        "run_mismatch",
+        "send_failed",
+        "coverage_unknown",
+        "send_deferred",
+        "ledger_unwritten",
+        "lock_timeout",
+        "coordinator_checkout_missing",
+        "coordinator_checkout_ambiguous",
+        "mirror_diverged",
+        "mirror_pending",
+        "cursor_behind",
+    )
+    pick = ask_module.pick_reason
+    assert pick(()) is None
+    assert pick({"cursor_behind", "mirror_pending", "lock_timeout"}) == "lock_timeout"
+    assert pick({"mirror_diverged", "coverage_unknown"}) == "coverage_unknown"
+    assert pick({"send_deferred", "run_mismatch", "ledger_unwritten"}) == "run_mismatch"
+
+
+def test_the_forward_read_after_the_relay_records_an_ask_the_scan_never_showed(
+    env, tmp_path
+):
+    tape = tape_of(env, "S2", tm.says("aaaa1111", "Approve the plan?", 1))
+    scan = work_scan(
+        env, tmp_path, []
+    )  # an empty complete scan: the ask is in the transcript
+
+    first = run_module(ctx_of(env, scan))
+    held = env.work_file.read_bytes()
+    second = run_module(ctx_of(env, scan))
+
+    assert (first.ok, first.reason) == (True, None)
+    assert asked_ids(env.work_file) == ["ask1:S2:rec:aaaa1111#0"]
+    cursor = env.tmp / "state" / decision_ingest.CURSOR_NAME
+    assert str(tape) in json.loads(cursor.read_text())["transcripts"]
+    assert second.reason is None and env.work_file.read_bytes() == held
+    assert sends(env) == []  # the forward read only writes the ledger
+
+
+def test_a_forward_read_with_no_time_left_ends_degraded_cursor_behind(env, tmp_path):
+    tape_of(env, "S2", tm.says("aaaa1111", "Approve the plan?", 1))
+    scan = work_scan(env, tmp_path, [])
+
+    out = run_module(
+        ctx_of(env, scan, seconds_left=4.0)
+    )  # under the 5 s the reader leaves
+
+    assert (out.ok, out.reason) == (True, ask_module.REASON_CURSOR_BEHIND)
+    assert out.payload["ledger_reasons"] == ["cursor_behind"]
+    assert not env.work_file.exists()
+
+
+def test_the_ledger_work_for_2000_open_entries_finishes_within_five_seconds(
+    env, tmp_path
+):
+    asks = [work_ask(env, f"ask1:S1:rec:u-{i}#0") for i in range(2000)]
+    scan = work_scan(env, tmp_path, asks)
+    sources = decision_ingest.source_map(env.git, env.main)
+    # the 2,000 open entries are built by real appends (about 5 ms each, so the build is not timed)
+    built = decision_ingest.record_scan(scan, NOW, sources=sources)
+    assert (built.asked, built.unwritten) == (2000, [])
+    assert len(fold([("issue-989", read_source(env.work_file))]).outstanding) == 2000
+    tape_of(env, "S2", tm.says("aaaa1111", "Approve the plan?", 1))
+    ctx = ctx_of(env, scan)
+
+    began = time.monotonic()
+    # the ledger steps of one tick over the 2,000 open entries: step 1 and the forward read
+    recorded = MODULE._record(scan, RUN, sources, ctx)
+    read = MODULE._forward(RUN, sources, ctx)
+    ledger_s = time.monotonic() - began
+
+    assert (recorded, read) == (set(), set())
+    assert ledger_s < 5.0, f"{ledger_s:.2f} s for 2,000 open entries"
+    assert len(asked_ids(env.work_file)) == 2001  # the transcript's ask was written too
+
+
+def test_no_new_engine_module_timer_or_wake_is_registered():
+    assert registry.MODULES == (
+        "superclaude.cli.sweep.module:SPEC",
+        "superclaude.cli.asks.module:SPEC",
+        "superclaude.cli.coord_watch.module:SPEC",
+    )
+    assert [s.name for s in registry.modules()] == ["sweep", "asks", "coord_watch"]
+    assert ask_module.SPEC.needs == ("sweep",)
+    assert ask_module.SPEC.trigger == "engine-tick"


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- AsksRelayModule.output (src/superclaude/cli/asks/module.py): used only by the engine through MODULES in src/superclaude/cli/engine/registry.py (unchanged) and by tests/asks/test_module_relay.py. REASON_ORDER, pick_reason and ledger_reasons are new and referenced only in module.py and test_module_relay.py.
- The engine pin tests tests/engine/test_registry_modules.py, test_allowlist_asks.py, test_allowlist_isolation.py, test_callsite_inventory.py, test_callsite_static.py and test_import_boundaries.py were run by the implementer and are unchanged (git diff shows no change to them in this task).
- Task evidence: the implementer's log is .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t12-test.log (128 passed in the module tests; 1173 passed in tests/asks plus tests/engine; ruff check and format pass).
- Known risk reported by the implementer: the first tick that writes 2,000 new asked events took about 10.8 s (fsync per append), and record_scan has no time budget. The task's 5-second criterion is about the work over a ledger that already holds 2,000 open entries.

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
