235aa77d6fabd0649c13b6d498a2bb065d55ca75
Review one task for spec compliance.

Task brief: ## Task 14: Show the short code in the relay body

Depends on: Task 6, Task 9, Task 11

In `src/superclaude/cli/asks/relay.py` extend `format_body(row: dict)` (line 330) with an optional second argument `code=None` and, when a code is given, append `Code: <code>` to the second line (the `Kind: ... Handle: ... First seen: ...` line, line 334); line 1 `[ASK-RELAY] <ask id>` stays exactly as is. In `send` (line 424; `format_body` is called at line 478) read the code from the ledger `asked` event of that ask through a small lookup function of `decision_ingest.py` and pass it; when the ledger has no `asked` line for the ask (ledger unwritten), omit the code. The two existing test callers call `format_body` with one argument and must keep passing: `tests/engine/test_allowlist_asks.py:205` and `tests/engine/test_callsite_inventory.py:236`. Extend `tests/asks/test_asks.py` with a body test.

Covers: REQ-989003, REQ-989006

Acceptance criteria:
- `uv run pytest tests/asks tests/engine -q` passes; a relay body for an ask with a ledger `asked` event has the code on line 2 and the same line 1, question and options as before.
- A relay body for an ask with no ledger line is byte-identical to today's body.
- The code on the body equals the code stored in that ask's `asked` event (the owner can point at the question by its code).
- Package gate (package 3, Tasks 9 to 14): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).

AC ids (source order): T14.AC1; T14.AC2; T14.AC3; T14.AC4
T14.AC1 = `uv run pytest tests/asks tests/engine -q` passes; a relay body for an ask with a ledger `asked` event has the code on line 2 and the same line 1, question and options as before.
T14.AC2 = A relay body for an ask with no ledger line is byte-identical to today's body.
T14.AC3 = The code on the body equals the code stored in that ask's `asked` event (the owner can point at the question by its code).
T14.AC4 = Package gate (package 3, Tasks 9 to 14): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 235aa77d6fabd0649c13b6d498a2bb065d55ca75
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decision_ingest.py b/src/superclaude/cli/asks/decision_ingest.py
index 210bc1d1c..61c4ac7d1 100644
--- a/src/superclaude/cli/asks/decision_ingest.py
+++ b/src/superclaude/cli/asks/decision_ingest.py
@@ -194,6 +194,29 @@ def _read_ledger(
     return fold(pairs), {e["event_id"] for _, r in pairs for e in r.events}
 
 
+def asked_code(ask: dict[str, Any], sources: SourceMap | None) -> str | None:
+    """The code of the ``asked`` event of ``ask`` (a store row or a scan ask), or None.
+
+    The relay body shows it (requirements 7.5). It reads the one file ``record_scan`` wrote the ask
+    to: the source of the ask's worktree (found by its ``project_key``), else ``Coordinator.jsonl``,
+    through ``read_source``. None when the lookup has no ``SourceMap``, when the file or the line is
+    missing or damaged, and on any error: it never raises into ``relay.send``.
+    """
+    try:
+        if sources is None or isinstance(sources.registered, Failure):
+            return None
+        dest = _destination(_worktree_of(ask, sources.registered), sources.coordinator)
+        if isinstance(dest, Failure):
+            return None
+        for event in read_source(dest).events:
+            if event["event"] == "asked" and event["ask_id"] == ask.get("ask_id"):
+                code = event.get("code")
+                return code if isinstance(code, str) and code else None
+    except Exception:  # a failed lookup is "no code", never a failed send
+        return None
+    return None
+
+
 def _asked(
     ask: dict[str, Any],
     code: str,
diff --git a/src/superclaude/cli/asks/module.py b/src/superclaude/cli/asks/module.py
index b294a8b42..ecba8a243 100644
--- a/src/superclaude/cli/asks/module.py
+++ b/src/superclaude/cli/asks/module.py
@@ -210,6 +210,7 @@ class AsksRelayModule:
                 lambda: (payload, ""),
                 run_id=result.run_id,
                 ready=lambda: call_timeout(ctx, wanted) >= wanted,
+                sources=sources,
             )
         except LockTimeout:
             return ModuleOutput(ok=False, payload=None, reason=REASON_LOCK, exit_code=3)
diff --git a/src/superclaude/cli/asks/relay.py b/src/superclaude/cli/asks/relay.py
index 024675b15..73ab0fc22 100644
--- a/src/superclaude/cli/asks/relay.py
+++ b/src/superclaude/cli/asks/relay.py
@@ -21,6 +21,7 @@ from collections.abc import Callable
 from dataclasses import dataclass
 from datetime import datetime
 from pathlib import Path
+from typing import TYPE_CHECKING
 
 from superclaude.cli.engine.orca import orca_runner
 from superclaude.cli.engine.state import LockTimeout
@@ -29,9 +30,12 @@ from superclaude.cli.sweep import ledger as run_ledger
 from superclaude.cli.sweep.contract import ASK_SOURCE_PREFIXES
 from superclaude.cli.sweep.scope import project_scope
 
-from . import store
+from . import decision_ingest, store
 from .policy import ASK_READ_ORCA, ASK_SEND, checked_runner
 
+if TYPE_CHECKING:
+    from .decision_ingest import SourceMap
+
 # The two checked runners of this file: each checks its argv first, then calls ``orca_runner`` as
 # this module names it at that moment (so a test that patches ``relay.orca_runner`` still lands).
 read_runner = checked_runner(ASK_READ_ORCA, lambda: orca_runner)
@@ -327,11 +331,16 @@ def project_run_from_reply(code: int, out: str, name: str) -> Discovery:
     )
 
 
-def format_body(row: dict) -> str:
-    """The relay message: the id line, the handle, then the question and options word for word."""
+def format_body(row: dict, code: str | None = None) -> str:
+    """The relay message: the id line, the handle, then the question and options word for word.
+
+    ``code`` is the short code of the ask's ``asked`` ledger event (issue 989); with none the body is
+    what it always was.
+    """
     lines = [
         f"[ASK-RELAY] {row['ask_id']}",
-        f"Kind: {row.get('kind')}  Handle: {row.get('row_id')}  First seen: {row.get('first_seen')}",
+        f"Kind: {row.get('kind')}  Handle: {row.get('row_id')}  First seen: {row.get('first_seen')}"
+        + (f"  Code: {code}" if code else ""),
         "",
         str(row.get("question") or ""),
     ]
@@ -429,9 +438,13 @@ def send(
     sender: Sender = orca_send,
     run_id: str | None = None,
     ready: Callable[[], bool] | None = None,
+    sources: SourceMap | None = None,
 ) -> dict:
     """Relay every unrelayed ask once; return a summary dict (what the command prints).
 
+    ``sources`` is the decision ledger's ``SourceMap`` (the engine module has it): with it the body of
+    each ask shows the code of its ``asked`` event; without it, or with no line for the ask, no code.
+
     ``run_id`` names the Run to send to when the caller found it (the engine module); without it the
     one Run the scan read is used, and with none or several nothing is sent. ``ready`` is asked before
     each send (the engine module's time check): when it says no, the ask is deferred and stays pending,
@@ -474,8 +487,11 @@ def send(
                 ask_id
             )  # another pass holds it, or it is delivered
             continue
+        stored = store.read_store(ledger_file)["asks"][ask_id]
         ok, receipt = sender(
-            run_id, SUBJECT, format_body(store.read_store(ledger_file)["asks"][ask_id])
+            run_id,
+            SUBJECT,
+            format_body(stored, decision_ingest.asked_code(stored, sources)),
         )
         store.finish_relay(ledger_file, ask_id, now, ok, receipt)
         (summary["relayed"] if ok else summary["failed"]).append(
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index dc1b4b0c6..9ff999946 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -13,7 +13,8 @@ from pathlib import Path
 import pytest
 from click.testing import CliRunner
 
-from superclaude.cli.asks import commands, net, relay, store
+from superclaude.cli.asks import commands, decision_ingest, net, relay, store
+from superclaude.cli.asks.decision_store import Failure, Source, read_source
 from superclaude.cli.sweep import ledger as run_ledger
 
 NOW = datetime(2026, 11, 8, 12, 0, tzinfo=timezone.utc)
@@ -571,6 +572,133 @@ def test_send_relays_each_ask_once_with_the_question_and_options_in_order(
     assert first["scan"] == "complete" and first["last_scan_recorded"] is True
 
 
+# --- the short code on the relay body (issue 989, requirements 7.5) ---------------------
+
+
+def ledgered(tmp_path: Path, *asks: dict, record: bool = True):
+    """One registered worktree under ``tmp_path``, a scan of ``asks`` of it and its ``SourceMap``.
+
+    With ``record`` the scan is written to the decision ledger first, as the engine tick does.
+    """
+    work = tmp_path.resolve() / "worktrees" / "issue-989"
+    work.mkdir(parents=True)
+    assert tmp_path.resolve() in work.parents  # every writable root is temporary
+    sources = decision_ingest.SourceMap(
+        [Source(work.name, work)], Failure("coordinator_checkout_missing")
+    )
+    key = relay._project_key(str(work))
+    payload = payload_of(tmp_path, [{**a, "project_key": key} for a in asks])
+    payload["scope"]["root"] = str(work)
+    if record:
+        written = decision_ingest.record_scan(payload, NOW, sources=sources)
+        assert written.asked == len(asks) and not written.unwritten
+    return work, sources, payload
+
+
+def sent_bodies(files, payload, sources) -> dict[str, str]:
+    """Run ``relay.send`` with a spy for the Orca send; ``{ask id: body}`` of what it sent."""
+    ledger_file, run_file = files
+    bodies: dict[str, str] = {}
+
+    def spy(run_id, subject, body):
+        bodies[body.splitlines()[0].removeprefix("[ASK-RELAY] ")] = body
+        return True, "msg_1"
+
+    out = relay.send(
+        NOW, ledger_file, run_file, sweep_of(payload), spy, sources=sources
+    )
+    assert sorted(out["relayed"]) == sorted(bodies)
+    return bodies
+
+
+def stored_code(work: Path, ask_id: str) -> str:
+    events = read_source(work / ".dev" / "decisions" / "issue-989.jsonl").events
+    (asked,) = [e for e in events if e["event"] == "asked" and e["ask_id"] == ask_id]
+    return asked["code"]
+
+
+def test_format_body_adds_the_code_to_line_2_only_and_is_unchanged_without_one():
+    row = {
+        **an_ask(
+            "ask1:S2:tu:toolu_7",
+            "Push merge?",
+            options=[{"label": "Yes", "description": "go"}, {"label": "No"}],
+        ),
+        "first_seen": "2026-11-08T12:00:00Z",
+    }
+    plain = relay.format_body(row)
+    assert relay.format_body(row, None) == relay.format_body(row, "") == plain
+    coded = relay.format_body(row, "q-0a1b2c").splitlines()
+    plain_lines = plain.splitlines()
+    assert coded[0] == plain_lines[0] == "[ASK-RELAY] ask1:S2:tu:toolu_7"
+    assert coded[1] == plain_lines[1] + "  Code: q-0a1b2c"
+    assert coded[2:] == plain_lines[2:]  # question and options word for word
+
+
+def test_a_relayed_body_shows_the_ledger_code_on_line_2_and_changes_nothing_else(
+    tmp_path, files
+):
+    ask = an_ask(
+        "ask1:S2:tu:toolu_7",
+        "Push merge?",
+        kind="selection",
+        options=[
+            {"label": "Yes", "description": "push now"},
+            {"label": "No", "description": ""},
+        ],
+    )
+    work, sources, payload = ledgered(tmp_path, ask)
+    body = sent_bodies(files, payload, sources)[ask["ask_id"]]
+    row = store.read_store(files[0])["asks"][ask["ask_id"]]
+    code = stored_code(work, ask["ask_id"])
+    lines, plain = body.splitlines(), relay.format_body(row).splitlines()
+    assert code.startswith("q-") and lines[1].endswith(f"  Code: {code}")
+    assert lines[0] == plain[0] == "[ASK-RELAY] ask1:S2:tu:toolu_7"
+    assert lines[1] == plain[1] + f"  Code: {code}"
+    assert lines[2:] == plain[2:] and "1. Yes - push now" in lines and "2. No" in lines
+
+
+def test_a_body_with_no_ledger_line_is_byte_identical_to_the_old_body(tmp_path, files):
+    ask = an_ask("ask1:S2:tu:toolu_7", "Push merge?")
+    _, sources, payload = ledgered(
+        tmp_path, ask, record=False
+    )  # the ledger is unwritten
+    body = sent_bodies(files, payload, sources)[ask["ask_id"]]
+    row = store.read_store(files[0])["asks"][ask["ask_id"]]
+    assert body == relay.format_body(row) and "Code:" not in body
+
+
+def test_a_body_with_no_source_map_or_a_damaged_ledger_has_no_code_and_the_send_goes_out(
+    tmp_path, files
+):
+    ask = an_ask("ask1:S2:tu:toolu_7", "Push merge?")
+    work, sources, payload = ledgered(tmp_path, ask)
+    ledger = work / ".dev" / "decisions" / "issue-989.jsonl"
+    ledger.write_bytes(b"not json\n")  # the only line is damaged
+    assert decision_ingest.asked_code(ask, sources) is None
+    assert decision_ingest.asked_code(ask, None) is None
+    bodies = sent_bodies(files, payload, sources)
+    row = store.read_store(files[0])["asks"][ask["ask_id"]]
+    assert bodies[ask["ask_id"]] == relay.format_body(row)
+
+
+def test_the_code_on_the_body_is_the_code_of_the_asked_event_of_that_ask(
+    tmp_path, files
+):
+    one = an_ask("ask1:S1:rec:u-1#0", "First?")
+    two = an_ask("ask1:S1:rec:u-2#0", "Second?")
+    work, sources, payload = ledgered(tmp_path, one, two)
+    bodies = sent_bodies(files, payload, sources)
+    codes = {a["ask_id"]: stored_code(work, a["ask_id"]) for a in (one, two)}
+    assert len(set(codes.values())) == 2
+    for ask_id, code in codes.items():
+        assert bodies[ask_id].splitlines()[1].endswith(f"  Code: {code}")
+        # a key of no registered worktree falls to Coordinator.jsonl, which holds no such line
+        assert decision_ingest.asked_code(an_ask(ask_id), sources) is None
+    row_key = {"ask_id": one["ask_id"], "project_key": relay._project_key(str(work))}
+    assert decision_ingest.asked_code(row_key, sources) == codes[one["ask_id"]]
+
+
 def send_summary(files, payload: dict) -> dict:
     ledger_file, run_file = files
     return relay.send(
diff --git a/tests/asks/test_module_relay.py b/tests/asks/test_module_relay.py
index 333b11c77..b796431f6 100644
--- a/tests/asks/test_module_relay.py
+++ b/tests/asks/test_module_relay.py
@@ -346,6 +346,18 @@ def test_a_tick_writes_one_asked_per_ask_before_it_is_sent_and_a_second_tick_wri
     assert first.payload["ledger_reasons"] == second.payload["ledger_reasons"] == []
 
 
+def test_the_tick_sends_the_code_of_the_asked_event_on_line_2_of_the_body(
+    env, tmp_path
+):
+    scan = work_scan(env, tmp_path, [work_ask(env)])
+    run_module(ctx_of(env, scan))
+    (asked,) = [e for e in lines_of(env.work_file) if e["event"] == "asked"]
+    (argv,) = sends(env)
+    body = argv[argv.index("--body") + 1].splitlines()
+    assert body[0] == f"[ASK-RELAY] {ASK_ID}"
+    assert body[1].endswith(f"  Code: {asked['code']}")
+
+
 def test_a_busy_ledger_still_relays_the_ask_and_the_next_tick_writes_the_missing_line(
     env, tmp_path
 ):


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- relay.format_body(row, code=None): callers tests/engine/test_allowlist_asks.py:205, tests/engine/test_callsite_inventory.py:236, tests/asks/test_decision_authority.py:38 (import), relay.send at relay.py:494. The two engine callers pass one argument and must still pass.
- relay.send (src/superclaude/cli/asks/relay.py:433) gained an optional sources argument. Callers: src/superclaude/cli/asks/module.py:206 (passes sources), src/superclaude/cli/asks/commands.py:127 (the manual command, passes none, so no code in its bodies), and many calls in tests/asks/test_asks.py.
- decision_ingest.asked_code (src/superclaude/cli/asks/decision_ingest.py:197) is new.
- IMPORT CYCLE TO CHECK: relay.py now imports decision_ingest at module top (relay.py:33), while decision_ingest.py:88 has `from . import relay, store` and decision_store.py:44 has `from .relay import repo_name_from_origin`. The implementer says no cycle error appeared in any import order tried. Verify this yourself by importing each of superclaude.cli.asks.relay, superclaude.cli.asks.decision_ingest, superclaude.cli.asks.decision_store and superclaude.cli.asks.module first in a fresh interpreter (uv run --no-project is not needed; use `uv run python -I -c ...` from the repo root), and check that no name is used from the partly loaded module at import time.
- Package gate (make test, lint, sync-dev, verify-sync) is being run by the parent on this tree; its log will be .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t14-gate.log. Do not run it yourself and do not treat its absence as a defect of the task; the parent checks it.
- Task evidence: implementer's log .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t14-test.log (1190 passed in tests/asks plus tests/engine; engine pin tests 124 passed; ruff check and format pass).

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
