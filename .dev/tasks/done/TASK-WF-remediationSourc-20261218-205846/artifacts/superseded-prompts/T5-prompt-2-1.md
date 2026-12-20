6511d92e0f7a8aaf2e0ae5fd8801f1301a56d5c1
Review one task for spec compliance.

Task brief: ## Task 5: Guard the decision-ledger forward reader against repeats arriving in later reads

Depends on: Task 4

In src/superclaude/cli/asks/decision_ingest.py, in `ForwardReader._one` (line 1016), inside the loop over `_all_asks(usable, session)` (line 1055) and before a `held is None` ask is treated as new (line 1061), skip a marker ask when a cursor `pending` view of kind marker holds the same question and no person's reply (`_is_human_reply`, already imported) lies before the ask's record in this batch. The question comparison uses the key helper `_marker_key` of Task 1 on both sides (read `_block_text` in src/superclaude/cli/sweep/asks.py to see what the helper needs for a view's stored question) and has no `payload_hash` fallback, because a built view always carries its raw question. The skipped ask writes no `asked` event, enters neither `built` nor the views, and the old pending view stays waiting so a later reply still settles it. Add two `shortcut:` comments there. First, the guard sees a person's reply only inside the current batch, so a question mark reply or a machine record reply in an earlier read keeps the old view pending, and `_settle` and the guard also differ on a question mark reply inside the batch (decision_ingest.py lines 633 to 661). Second, `record_scan` and the forward reader write rows from different earliest copies, so one question can still get two rows.

In tests/asks/test_decision_cursor.py add these tests, using the helpers `world`, `tape_path`, `put`, `tick`, `asked_events` and the builders of tests/asks/test_decision_matching.py (`says`, `person`):
- test_three_ticks_of_one_repeated_marker_question_write_one_asked_event (each tick reads one equal marker copy with an `isMeta` wake record between)
- test_a_persons_reply_between_two_copies_gives_two_asked_events
- test_a_different_question_after_a_pending_one_is_still_recorded
- test_a_later_reply_in_a_later_tick_settles_the_old_pending_view_after_a_skipped_copy

Acceptance criteria:
- T5.AC1: Three ticks of the forward reader over one repeated marker question leave one open row in the folded decision ledger, where the unmodified reader wrote three (src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py).
- T5.AC2: A person's reply between two copies still gives two rows, and the old pending view is still settled by a later reply, also when the reply arrives in a later tick.
- T5.AC3: Run uv run pytest tests/asks -q, then make test, make lint and make verify-sync; all pass, and the changed files outside .dev/tasks are all named in this plan.
- T5.AC4: Count the whole diff of Tasks 1 to 5 by the count rule of the Size rule constraint and write the number to ./artifacts/diff-count.md. This step only records the count; it moves, restores and opens nothing. (M1)
Global constraints: - Owner rulings of 2026-12-18 bind this plan: repeats of one unanswered question count as one outstanding question; a question from a session idle more than 72 hours expires (listed as unanswered, not re-asked, never settled or closed); no rule for questions settled elsewhere is built.
- Only marker asks are merged. Dispatch, selection and file asks are left alone: a dispatch or selection ask settles only by its own tool result and the decision-ledger reader strips results, so merging them would drop an answered event.
- The sweep and the decision-ledger reader differ on a person's reply between two equal copies. The sweep keeps open asks only, so marker, reply, marker gives one ask, the later copy. The ledger reader cuts the transcript at each reply and gives two. The source text that says the reply "still leaves two asks" is true at ledger level only; every test in this plan asserts each result at its own level.
- The change touches only the files named in the tasks. Seven of them lie outside the allowed file list of the issue: src/superclaude/cli/sweep/report.py, src/superclaude/cli/sweep/contract.py, src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py, tests/sweep/test_report.py, tests/sweep/test_relay_contract.py and tests/sweep/test_cli_contract.py. The coordinator acknowledges them before work starts.
- Size rule: the diff stays under 400 changed lines, deleted lines included, not counting files under .dev/tasks. The expected size is 460 to 530 lines, so Phase 4 (Task 5 and its tests) is expected to go to a second pull request. The closing acceptance of Task 5 counts the whole diff of all five tasks once and writes the count to ./artifacts/diff-count.md; the delivery rule below acts on that count after the executor has finished. Source line 41 overrides the earlier review's M4 (source line 71), which put the count before Task 5. (M1) The optional skip in the `check` precheck is not built, because it changes no exit code.
- Delivery rule (run by the worker after the executor has finished and archived the package; it is not a task and sits in no acceptance check): read the count in `./artifacts/diff-count.md`. Under 400: open one pull request. At 400 or more: split by file. The first pull request holds every changed file except src/superclaude/cli/asks/decision_ingest.py and tests/asks/test_decision_cursor.py. The second holds those two files and is based on the first branch, not on integration, because Task 5 imports `_marker_key` of Task 1. Each pull request is counted against its own base with the count rule above; if the first pull request alone reaches 400, the worker stops and reports the count to the coordinator instead of opening it. The executor commits nothing unless asked, so all five tasks end in one uncommitted tree: the worker builds the first branch from it without the two Task 5 files, reruns make test, make lint and make verify-sync there, and only then opens the first pull request. Both descriptions carry the split notice and the phase numbering above. (M2)
- Phase numbering: the source calls the decision-ledger guard its phase 3; this plan calls it Phase 4 because the standard depth needs four phases. The pull request description says "decision-ledger guard (source phase 3, plan Phase 4)".
- New tests are named by test id in the tasks and run by those ids. A run with `-k stale` proves nothing, because three older tests in tests/asks already contain that word.
- The pull request description carries these duties. First, the proposed rule for questions settled elsewhere, which is not built: a question is settled elsewhere when the issue or pull request it names is closed or merged, read by the coordinator and never by the relay. Second, the seven outside files above. Third, the split notice when Phase 4 goes to a second pull request, with the numbering above. Fourth, the known limits: the merge keeps the earliest copy's id only while that copy is inside the 4 MiB transcript tail window; `last_activity` counts machine records, so a session woken every day never expires; after deploy, rows already stored for repeated copies close as `reply_observed` on a complete scan; `record_scan` and the forward reader write rows from different earliest copies, so two rows remain possible; the forward reader guard sees a person's reply only inside the current batch.
Start sha: 6511d92e0f7a8aaf2e0ae5fd8801f1301a56d5c1
Diff against the start snapshot (the files are live in the working tree at /home/coder/workspaces/worktrees/IronClaude/issue-1452):
```diff
diff --git a/src/superclaude/cli/asks/decision_ingest.py b/src/superclaude/cli/asks/decision_ingest.py
index 61c4ac7d1..b17cb923d 100644
--- a/src/superclaude/cli/asks/decision_ingest.py
+++ b/src/superclaude/cli/asks/decision_ingest.py
@@ -75,8 +75,10 @@ from superclaude.cli.engine.state import (
 )
 from superclaude.cli.sweep.asks import (
     _PENDING_RESULT,
+    AskEvidence,
     _blocks,
     _is_human_reply,
+    _marker_key,
     _result_text,
     _text_of,
     _usable,
@@ -829,6 +831,41 @@ def _build(ask: Any, records: list[dict[str, Any]], session: str) -> tuple[dict,
     return payload, view
 
 
+def _repeats_pending(
+    ask: Any, pending: list[dict[str, Any]], usable: list[dict[str, Any]]
+) -> bool:
+    """True when a marker ``ask`` only repeats a marker view that the cursor still holds pending.
+
+    A person's reply before the ask's own record in this batch makes it a new question again. The
+    question is compared by ``_marker_key`` on both sides; a view always carries its raw question,
+    so there is no ``payload_hash`` fallback (issue 1452, owner ruling D1).
+
+    shortcut: the guard sees a person's reply only inside the current batch, so a question mark
+    reply or a machine record reply in an earlier read keeps the old view pending, and ``_settle``
+    and this guard also differ on a question mark reply inside the batch (see ``_settle``); carry
+    the last reply in the cursor if a real transcript shows it.
+    shortcut: ``record_scan`` and the forward reader write rows from different earliest copies, so
+    one question can still get two rows; give the sweep copy's id to the reader if that shows up.
+    """
+    if ask.kind != "marker":
+        return False
+    key = _marker_key(ask)
+    if not key[0]:
+        return False
+    at = _position(usable, ask.ask_id)
+    if at < 0 or any(_is_human_reply(r) for r in usable[:at]):
+        return False
+    return any(
+        v["kind"] == "marker"
+        and isinstance(v.get("question"), str)
+        and _marker_key(
+            AskEvidence(ask_id=v["ask_id"], kind="marker", question=v["question"])
+        )
+        == key
+        for v in pending
+    )
+
+
 def _settled_by(ask: Any, records: list[dict[str, Any]]) -> str | None:
     """The ``uuid`` of the record that settled ``ask`` inside ``records`` (the detector's rule)."""
     first = next((i for i, r in enumerate(records) if r["uuid"] == ask.record_uuid), -1)
@@ -1053,6 +1090,8 @@ class ForwardReader:
         events: list[dict[str, Any]] = []
         built: list[tuple[Any, dict, dict, dict]] = []
         for ask in _all_asks(usable, session):
+            if _repeats_pending(ask, pending, usable):
+                continue  # an equal copy of a still-pending question: no event, no new view
             payload, view = _build(ask, usable, session)
             ask_id = payload["ask_id"]
             held = state.rows.get(ask_id)
diff --git a/tests/asks/test_decision_cursor.py b/tests/asks/test_decision_cursor.py
index b93b01751..848c0792d 100644
--- a/tests/asks/test_decision_cursor.py
+++ b/tests/asks/test_decision_cursor.py
@@ -1333,3 +1333,73 @@ def test_a_second_pass_over_the_check_a_transcript_writes_nothing(world, tmp_pat
     ]  # the marker copy is no fourth ask
     again = tick(world, tmp_path, tape)
     assert again.asks == [] and snapshot(world) == written
+
+
+# ----------------------------- a repeated marker question across reads (issue 1452, owner ruling D1)
+
+REPEATED = "Which rollout order should the release train use?"
+
+
+def wake(uuid: str, minute: int) -> dict:
+    """An injected wake record: a user record with ``isMeta``, never a person's reply."""
+    return {
+        "type": "user",
+        "uuid": uuid,
+        "timestamp": f"2026-12-18T08:{minute:02d}:00Z",
+        "isMeta": True,
+        "message": {"role": "user", "content": "wake up"},
+    }
+
+
+def pending_ids(world: World, tmp_path: Path, tape: Path) -> list[str]:
+    return [v["ask_id"] for v in cursor_entry(world, tmp_path, tape)["pending"]]
+
+
+def test_three_ticks_of_one_repeated_marker_question_write_one_asked_event(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    for k in range(3):  # each tick reads one equal copy, with a wake record before it
+        put(tape, wake(f"w{k}", 3 * k), tm.says(f"c{k}", REPEATED, 3 * k + 1))
+        tick(world, tmp_path, tape)
+    [event] = asked_events(world.w1_file)
+    assert event["ask_id"] == f"ask1:{SESSION}:rec:c0#0"  # the earliest copy
+    assert outstanding_ids(world) == [event["ask_id"]]  # one open row, not three
+    assert pending_ids(world, tmp_path, tape) == [event["ask_id"]]
+
+
+def test_a_persons_reply_between_two_copies_gives_two_asked_events(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+    put(tape, tm.says("c0", REPEATED, 1))
+    tick(world, tmp_path, tape)
+    put(tape, tm.person("p1", "Take the first order.", 2), tm.says("c1", REPEATED, 3))
+    tick(world, tmp_path, tape)
+    ids = [e["ask_id"] for e in asked_events(world.w1_file)]
+    assert ids == [f"ask1:{SESSION}:rec:c0#0", f"ask1:{SESSION}:rec:c1#0"]
+
+
+def test_a_different_question_after_a_pending_one_is_still_recorded(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+    put(tape, tm.says("c0", REPEATED, 1))
+    tick(world, tmp_path, tape)
+    put(tape, wake("w1", 2), tm.says("c1", "Which branch should I use?", 3))
+    tick(world, tmp_path, tape)
+    ids = [e["ask_id"] for e in asked_events(world.w1_file)]
+    assert ids == [f"ask1:{SESSION}:rec:c0#0", f"ask1:{SESSION}:rec:c1#0"]
+
+
+def test_a_later_reply_in_a_later_tick_settles_the_old_pending_view_after_a_skipped_copy(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    old = f"ask1:{SESSION}:rec:c0#0"
+    put(tape, tm.says("c0", REPEATED, 1))
+    tick(world, tmp_path, tape)
+    put(tape, wake("w1", 2), tm.says("c1", REPEATED, 3))  # an equal copy: skipped
+    tick(world, tmp_path, tape)
+    assert pending_ids(world, tmp_path, tape) == [old]  # the old view stays waiting
+    put(tape, tm.person("p1", "Take the first order.", 4))  # the reply, one read later
+    tick(world, tmp_path, tape)
+    assert [e["ask_id"] for e in flags_of(world.w1_file, "unverified_source")] == [old]
+    assert pending_ids(world, tmp_path, tape) == []  # the reply settled it
+    assert [e["ask_id"] for e in asked_events(world.w1_file)] == [old]
```
Codegraph context: index_state: stale, checked_at: 2026-12-20T00:25:30Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1452, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1452. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the dependents of `ForwardReader._one` not in the diff are `ForwardReader.read` and the callers of the forward reader in src/superclaude/cli/asks/module.py (read-only users of its result); `_marker_key` (Task 1, src/superclaude/cli/sweep/asks.py) is imported by the new helper `_repeats_pending`.
Orchestrator facts for the diff (context, not an AC): the gate of Task 5 ran after the code was final; its logs are in /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-205846/artifacts/: t5b-gate-summary.txt (lint exit 0, verify-sync exit 2, uv run pytest tests/asks exit 0, make test exit 2), t5b-pytest-asks.log, t5b-make-test.log (line 43422: 7 failed, 42922 passed) and t5b-make-verify-sync.log. A first run of the same gate (t5-*.log) showed one more failure, tests/engine/test_import_boundaries.py::test_the_ask_package_imports_from_outside_itself_only_what_is_listed, because decision_ingest.py imported `AskEvidence` from sweep.models; the import now comes through superclaude.cli.sweep.asks and the second run (t5b) no longer fails it. Six of the seven failures of t5b are the environment failures the coordinator accepted (two tests need ruff as a python module, three expect script mode 755 and this checkout has 700, one builds a temporary repo that adds an ignored local file), named in /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/issues/1452/worker-debug/regression/gate-notes.md. The seventh, tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero, and the verify-sync exit 2 come from local ignored files under .claude that have no source in src (for example .claude/hooks/scripts/iterplan-worker-guard.sh); this diff touches no skill or hook, and the launch guard blocks the worker from removing them. The closing count step of Task 5 is recorded in /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-205846/artifacts/diff-count.md (739 changed lines against origin/integration).
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T5.AC3 at=.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-205846/artifacts/t5b-make-test.log:43422 anchor="make test, make lint and make verify-sync; all pass" chk=y,n,n,n family=gate-env fix=none in the code: the seventh failure and the verify-sync exit 2 come from local ignored files of the dev copy folder that the launch guard blocks the worker from removing first=A1 origin=new: make test ended with 7 failed (six accepted environment failures plus tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero) and make verify-sync exited 2

Saved-probe re-check hit locations (may be empty): 1:lint exit=0
2:verify-sync exit=2
3:asks exit=0
4:test exit=2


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
