c941888fb1ad0b3adac5893df8ac87dc58b65bfd
Review one task for spec compliance.

Task brief: ## Task 2: Add the expired flag and the Expired line to the sweep report

Depends on: Task 1

In src/superclaude/cli/sweep/report.py add `ASK_EXPIRY_S = 72 * 3600` beside the ask limits (lines 92 and 93) and a helper `_ask_expired(row, ctx)` that is true only when the row's `last_activity` (read with `getattr(row.row, "last_activity", None)`, because several report tests build `SimpleNamespace` rows) is not None and `ctx.now - last_activity` in seconds is greater than the limit; an equal, a future or a missing value is false. In `to_json` (line 972) add `"expired": bool` to every ask entry of the asks list comprehension (lines 1051 to 1085), computed from the row `r` that `_open_asks` (line 338) kept for that ask, so the flag and the ask's own `row_id` come from the same row. In `_asks` (line 383) keep the ask in the table and add one line after it, `Expired (session idle over 72 hours; unanswered, not relayed): <ask ids>`, printed only when at least one ask is expired; the line must not contain the words `Ask coverage unknown` (the relay reads the report text for that mark, src/superclaude/cli/asks/relay.py line 50).

In tests/sweep/test_report.py add `"expired": False` to the whole-dict ask expectation (lines 616 to 638) and add these tests:
- test_an_ask_idle_exactly_72_hours_is_not_expired
- test_an_ask_idle_72_hours_and_one_second_is_expired
- test_an_ask_without_last_activity_is_not_expired
- test_an_ask_with_a_future_last_activity_is_not_expired
- test_the_expired_line_appears_once_with_the_ask_ids_and_the_ask_stays_in_the_table
- test_the_expired_line_is_absent_when_nothing_is_expired

Acceptance criteria:
- T2.AC1: `to_json` carries `"expired": true` for an ask whose session was last active more than 72 hours before `ctx.now` and `false` for exactly 72 hours, no last activity and a future last activity (src/superclaude/cli/sweep/report.py, tests/sweep/test_report.py).
- T2.AC2: The text report lists an expired ask once in its table and prints the Expired line naming the ask id, and prints no such line when no ask is expired; existing report text tests stay unchanged.
- T2.AC3: Dependents that must keep working: the callers of `to_json` in src/superclaude/cli/sweep/module.py (`output_step`, `output`) and src/superclaude/cli/sweep/commands.py, and the test callers of `to_json`; run uv run pytest tests/sweep -q.
Global constraints: - Owner rulings of 2026-12-18 bind this plan: repeats of one unanswered question count as one outstanding question; a question from a session idle more than 72 hours expires (listed as unanswered, not re-asked, never settled or closed); no rule for questions settled elsewhere is built.
- Only marker asks are merged. Dispatch, selection and file asks are left alone: a dispatch or selection ask settles only by its own tool result and the decision-ledger reader strips results, so merging them would drop an answered event.
- The sweep and the decision-ledger reader differ on a person's reply between two equal copies. The sweep keeps open asks only, so marker, reply, marker gives one ask, the later copy. The ledger reader cuts the transcript at each reply and gives two. The source text that says the reply "still leaves two asks" is true at ledger level only; every test in this plan asserts each result at its own level.
- The change touches only the files named in the tasks. Seven of them lie outside the allowed file list of the issue: src/superclaude/cli/sweep/report.py, src/superclaude/cli/sweep/contract.py, src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py, tests/sweep/test_report.py, tests/sweep/test_relay_contract.py and tests/sweep/test_cli_contract.py. The coordinator acknowledges them before work starts.
- Size rule: the diff stays under 400 changed lines, deleted lines included, not counting files under .dev/tasks. The expected size is 460 to 530 lines, so Phase 4 (Task 5 and its tests) is expected to go to a second pull request. The closing acceptance of Task 5 counts the whole diff of all five tasks once and writes the count to ./artifacts/diff-count.md; the delivery rule below acts on that count after the executor has finished. Source line 41 overrides the earlier review's M4 (source line 71), which put the count before Task 5. (M1) The optional skip in the `check` precheck is not built, because it changes no exit code.
- Delivery rule (run by the worker after the executor has finished and archived the package; it is not a task and sits in no acceptance check): read the count in `./artifacts/diff-count.md`. Under 400: open one pull request. At 400 or more: split by file. The first pull request holds every changed file except src/superclaude/cli/asks/decision_ingest.py and tests/asks/test_decision_cursor.py. The second holds those two files and is based on the first branch, not on integration, because Task 5 imports `_marker_key` of Task 1. Each pull request is counted against its own base with the count rule above; if the first pull request alone reaches 400, the worker stops and reports the count to the coordinator instead of opening it. The executor commits nothing unless asked, so all five tasks end in one uncommitted tree: the worker builds the first branch from it without the two Task 5 files, reruns make test, make lint and make verify-sync there, and only then opens the first pull request. Both descriptions carry the split notice and the phase numbering above. (M2)
- Phase numbering: the source calls the decision-ledger guard its phase 3; this plan calls it Phase 4 because the standard depth needs four phases. The pull request description says "decision-ledger guard (source phase 3, plan Phase 4)".
- New tests are named by test id in the tasks and run by those ids. A run with `-k stale` proves nothing, because three older tests in tests/asks already contain that word.
- The pull request description carries these duties. First, the proposed rule for questions settled elsewhere, which is not built: a question is settled elsewhere when the issue or pull request it names is closed or merged, read by the coordinator and never by the relay. Second, the seven outside files above. Third, the split notice when Phase 4 goes to a second pull request, with the numbering above. Fourth, the known limits: the merge keeps the earliest copy's id only while that copy is inside the 4 MiB transcript tail window; `last_activity` counts machine records, so a session woken every day never expires; after deploy, rows already stored for repeated copies close as `reply_observed` on a complete scan; `record_scan` and the forward reader write rows from different earliest copies, so two rows remain possible; the forward reader guard sees a person's reply only inside the current batch.
Start sha: c941888fb1ad0b3adac5893df8ac87dc58b65bfd
Diff against the start snapshot: (the files are live in the working tree at /home/coder/workspaces/worktrees/IronClaude/issue-1452; this is `git diff c941888fb1ad0b3adac5893df8ac87dc58b65bfd -- src/superclaude/cli/sweep/report.py tests/sweep/test_report.py`)
```diff
diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index 20eddfe3f..f8a500bcd 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -91,6 +91,8 @@ SP24_LINE = (
 ASK_SOURCE_PREFIXES = ("claude project ", "transcript ")
 ASK_DELIVERY_LIMIT_S = 600
 ASK_DEGRADED_LIMIT_S = 900
+# Owner ruling D2 of issue 1452: a question from a session idle for more than 72 hours is not re-asked.
+ASK_EXPIRY_S = 72 * 3600
 ASKS_HEADING = "## Asks waiting for the owner"
 ASKS_NONE = (
     "None found in the transcript tails read. This is not an all-clear: an ask outside "
@@ -365,6 +367,15 @@ def _past_degraded_limit(age: int | None) -> bool | None:
     return None if age is None else age > ASK_DEGRADED_LIMIT_S
 
 
+def _ask_expired(row: object, ctx: SweepContext) -> bool:
+    """True when the ask's session was last active more than ``ASK_EXPIRY_S`` before ``ctx.now``.
+
+    An equal, a future or a missing ``last_activity`` is not expired. ``getattr`` because several
+    report tests build their rows from ``SimpleNamespace``."""
+    last = getattr(getattr(row, "row", None), "last_activity", None)
+    return last is not None and (ctx.now - last).total_seconds() > ASK_EXPIRY_S
+
+
 def _sanitized(value: object) -> object:
     """A parsed value with every string sanitized, lists and objects walked, other values kept."""
     if isinstance(value, str):
@@ -419,6 +430,13 @@ def _asks(result: SweepResult, ctx: SweepContext) -> str:
                 + " |"
             )
         out += lines
+        expired = [cell(ask.ask_id) for ask, r, _ in items if _ask_expired(r, ctx)]
+        if expired:
+            out += [
+                "",
+                "Expired (session idle over 72 hours; unanswered, not relayed): "
+                + ", ".join(expired),
+            ]
     else:
         out.append(ASKS_NONE)
     unknown = sorted(r.row.row_id for r in result.rows if r.row.ask_coverage_unknown)
@@ -1073,6 +1091,8 @@ def to_json(
                 "quality": [sanitize(q) for q in ask.quality],
                 "repairs": None if ask.repairs is None else sanitize(ask.repairs),
                 "fields": None if ask.fields is None else _sanitized(ask.fields),
+                # the ask's session was last active more than 72 hours before the sweep (issue 1452)
+                "expired": _ask_expired(r, ctx),
                 # the Claude project folder of the session's transcript (None when the row
                 # has no transcript): lets the ask relay keep only its own project's asks
                 "project_key": (
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index 70e5ed1e7..73e5609d1 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -579,9 +579,17 @@ def an_ask(**kw) -> AskEvidence:
     return AskEvidence(**base)
 
 
-def ask_row(row_id: str = "transcript:S1", *asks: AskEvidence) -> ClassifiedRow:
+def ask_row(
+    row_id: str = "transcript:S1", *asks: AskEvidence, last: datetime | None = None
+) -> ClassifiedRow:
     return crow(
-        row_id, WAITING, "terminal_ask", kind="a", asks=asks, transcript_readable=True
+        row_id,
+        WAITING,
+        "terminal_ask",
+        kind="a",
+        asks=asks,
+        transcript_readable=True,
+        last=last,
     )
 
 
@@ -634,6 +642,7 @@ def test_marker_ask_is_listed_with_age_flag_and_the_question(ctx):
                 "quality": [],
                 "repairs": None,
                 "fields": None,
+                "expired": False,
             }
         ]
     )
@@ -727,6 +736,64 @@ def test_one_ask_held_by_two_rows_is_one_entry_and_oldest_asks_come_first(ctx):
     assert len(report.to_json(result, ctx, "/r.md")["asks"]) == 2
 
 
+# --- the 72 hour expiry of an ask (issue 1452) ----------------------------------------------------------
+
+EXPIRED_LINE = "Expired (session idle over 72 hours; unanswered, not relayed):"
+
+
+def expired_of(ctx, last: datetime | None) -> bool:
+    result = result_of(ctx, [ask_row("transcript:S1", an_ask(), last=last)])
+    return report.to_json(result, ctx, "/r.md")["asks"][0]["expired"]
+
+
+def test_an_ask_idle_exactly_72_hours_is_not_expired(ctx):
+    assert expired_of(ctx, ctx.now - timedelta(hours=72)) is False
+
+
+def test_an_ask_idle_72_hours_and_one_second_is_expired(ctx):
+    assert expired_of(ctx, ctx.now - timedelta(hours=72, seconds=1)) is True
+
+
+def test_an_ask_without_last_activity_is_not_expired(ctx):
+    assert expired_of(ctx, None) is False
+
+
+def test_an_ask_with_a_future_last_activity_is_not_expired(ctx):
+    assert expired_of(ctx, ctx.now + HOUR) is False
+
+
+def test_the_expired_line_appears_once_with_the_ask_ids_and_the_ask_stays_in_the_table(
+    ctx,
+):
+    old = ctx.now - timedelta(hours=80)
+    result = result_of(
+        ctx,
+        [
+            ask_row("transcript:S1", an_ask(), last=old),
+            ask_row("transcript:S3", an_ask(ask_id="ask1:S3:rec:u-3#0"), last=old),
+            ask_row("transcript:S4", an_ask(ask_id="ask1:S4:rec:u-4#0"), last=ctx.now),
+        ],
+    )
+    section = block(report.render(result, ctx), ASKS)
+    lines = [ln for ln in section.splitlines() if ln.startswith(EXPIRED_LINE)]
+    assert len(lines) == 1
+    assert "ask1:S1:rec:u-1#0" in lines[0] and "ask1:S3:rec:u-3#0" in lines[0]
+    assert "ask1:S4:rec:u-4#0" not in lines[0]
+    assert "Ask coverage unknown" not in lines[0]
+    ((_, body),) = tables(section)
+    assert {b["Ask ID"] for b in body} == {
+        "ask1:S1:rec:u-1#0",
+        "ask1:S3:rec:u-3#0",
+        "ask1:S4:rec:u-4#0",
+    }
+
+
+def test_the_expired_line_is_absent_when_nothing_is_expired(ctx):
+    result = result_of(ctx, [ask_row("transcript:S1", an_ask(), last=ctx.now)])
+    assert EXPIRED_LINE not in report.render(result, ctx)
+    assert EXPIRED_LINE not in report.render(empty_result(ctx), ctx)
+
+
 LAPSE = "last sweep older than the delivery limit"
 
 
```
Codegraph context: index_state: stale, checked_at: 2026-12-20T00:25:30Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1452, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1452. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the dependents of `to_json` not in the diff are src/superclaude/cli/sweep/module.py (`output_step`, `output`) and src/superclaude/cli/sweep/commands.py, read-only consumers of the JSON; `_asks` is called only from `render`.
Orchestrator facts for the diff (context, not an AC): this is a re-review of the task after the archive FINAL flagged the saved prompt of its first review as differing from the template (the parenthesis before the colon of the diff line). The reviewed diff is `git diff c941888fb1ad0b3adac5893df8ac87dc58b65bfd -- src/superclaude/cli/sweep/report.py tests/sweep/test_report.py` against the working tree, so edits by later tasks to the same paths are in it; judge only this task's acceptance criteria, against the files as they are now. End-state gate, logs in /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-205846/artifacts/: t5c-gate-summary.txt (lint exit 0, verify-sync exit 0, uv run pytest tests/asks exit 0, make test exit 2), t5c-make-test.log (line 43170: 6 failed, 42923 passed). The six failures are the environment failures the coordinator accepted in writing: tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval and ::test_ruff_passes_on_real_adapter_module (ruff is not a python module in the venv), tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755, tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755 and tests/skills/test_release_testing_build_template.py::test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n (files are mode 700 here), and tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified (also fails on the base commit); none of those files is in any task's diff. Where an acceptance criterion says the gate must pass, an end state whose only failures are those six counts as the accepted outcome; cite t5c-gate-summary.txt and t5c-make-test.log. Earlier gate logs (t4-*, t5-*, t5b-*) were taken before the stale ignored dev copies were removed and are history.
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