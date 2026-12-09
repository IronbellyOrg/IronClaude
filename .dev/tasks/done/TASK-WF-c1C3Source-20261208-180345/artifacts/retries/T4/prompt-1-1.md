9ef197753acc609d19b4a59c16412d49b381681d
Review one task for spec compliance.

Task brief: (task id T4; AC ids T4.AC1.. in the order of the Acceptance criteria bullets)
## Task 4: Add the unknown-row count to the relay summary

Depends on: Task 3

Source requirement R4(a). In `src/superclaude/cli/asks/relay.py`, function `send`: when the scan is `coverage-unknown` and the sweep payload's `ask_coverage` is a dict whose `unknown_rows` is a list, add the key `unknown_rows` (the length of that list) to the summary; add nothing when the scan is complete, when the payload has no `ask_coverage` (an older sweep) or when `unknown_rows` is not a list. The keys `scan`, `relayed`, `failed`, `skipped` and their values do not change. In `tests/asks/test_asks.py` add tests beside the existing `send` tests (for example `test_send_relays_each_ask_once_with_the_question_and_options_in_order`): an incomplete payload with two unknown rows gives `scan: coverage-unknown` and `unknown_rows: 2`; a complete payload has no `unknown_rows` key; a payload without `ask_coverage` has none. In `tests/paid/test_harness.py` add one case to the `parse_relay_summary` tests showing that a summary with the extra `unknown_rows` key still parses to the same four keys plus that key.

Dependents that must keep working: `relay_command` in `src/superclaude/cli/asks/commands.py` (it prints the summary), `parse_relay_summary` in `tests/paid/harness.py` (read by `Suite.relay_pass_summary` and `sender_summary`), and the existing `send` tests in `tests/asks/test_asks.py`.

Acceptance criteria:
- The three new `send` tests pass and show the key present only for the incomplete case; the existing `send` tests pass unchanged.
- The new `parse_relay_summary` case passes, and `uv run pytest tests/asks tests/paid -q` passes.
Global constraints: - Scope: `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/models.py` (a comment), `src/superclaude/cli/asks/relay.py` (one additive summary key), `tests/sweep/`, `tests/asks/`, `tests/paid/`, `docs/user-guide/commands.md` and this package. `src/superclaude/core/WORKER-CONTRACT.md` stays as it is (its S14 rule, "a cut tail is known only when a person's reply is in it", is unchanged). No `.claude/` path is edited or staged; the one permitted `.claude/` write is `make sync-dev`, which rewrites only gitignored `.claude/` copies and stages nothing, and only when `make test` fails on the stale-copy check (Task 5).
- Tasks 1 to 5 are free: no model call, no spend. Task 6 is the only spend and starts only on the go of the coordinator (COORD-IronClaude), as its stop rule says. The owner's standing rule (relayed 2026-12-08) is that live runs are approved; the repo default caps of `tests/paid/budget.py` apply (25 USD, 22 USD admission, 600 calls, 540 admission, at most 2 failed cases) and no `IRONCLAUDE_PAID_*` cap variable is set.
- Task 6 runs C0 to C6 once and is never repeated: no second run to chase a green result, and a failed case is a finding.
- The work goes on branch `ironbelly/issue-1142-c1c3` (from `origin/integration`). The executor commits nothing and opens no pull request. After Task 6, outside the executor, the pull request is opened with `/sc:pr-submit --monitor 3` into `integration` on IronbellyOrg/IronClaude; its commit also holds the untracked evidence folders `.dev/issues/1142/` and `.dev/reflect/pre-briefFixSource-20261208152948/` and this plan's own review output; `.dev/tasks` is staged; no merge, no issue close, no tag.
- This changes a documented product limit (the 256 KiB window is a value "proposed (DESIGN 17 open item 19)"), so the owner may prefer another design; the plan is implemented only on the coordinator's go.
- UNVERIFIED until settled: that a 4 MiB window keeps one sweep inside its 90 s budget (Task 3); that C1's own relay pass was `coverage-unknown` for the same reason (its summary was never saved; Task 5 saves it); that with a complete scan C1 reaches `reply_observed` and C3 passes (Task 6); and whether the wider-than-asks coverage scope, recorded in the source and not fixed here, hits a real coordinator.
- Tests to change are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
Start sha: 9ef197753acc609d19b4a59c16412d49b381681d
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/relay.py b/src/superclaude/cli/asks/relay.py
index e8bf79178..c43b70f70 100644
--- a/src/superclaude/cli/asks/relay.py
+++ b/src/superclaude/cli/asks/relay.py
@@ -232,6 +232,12 @@ def send(
     summary["scan"] = "complete" if complete else "coverage-unknown"
     if complete:
         summary["last_scan_recorded"] = run_ledger.record_scan(run_ledger_file, now)
+    else:
+        # Issue 1142: say how many rows made the scan unknown, so a failed pass explains itself.
+        coverage = payload.get("ask_coverage")
+        rows = coverage.get("unknown_rows") if isinstance(coverage, dict) else None
+        if isinstance(rows, list):
+            summary["unknown_rows"] = len(rows)
     run_id = single_run(payload)
     for row in store.pending_relays(ledger_file, now, run_id):
         ask_id = row["ask_id"]
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index 037920574..8da307b88 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -318,6 +318,49 @@ def test_send_relays_each_ask_once_with_the_question_and_options_in_order(
     assert first["scan"] == "complete" and first["last_scan_recorded"] is True
 
 
+def send_summary(files, payload: dict) -> dict:
+    ledger_file, run_file = files
+    return relay.send(
+        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (True, "m")
+    )
+
+
+def test_send_reports_the_unknown_row_count_of_an_incomplete_scan(tmp_path, files):
+    """Issue 1142: a coverage-unknown summary says how many rows made the scan unknown."""
+    payload = payload_of(tmp_path, [], unknown=True)
+    payload["ask_coverage"] = {
+        "complete": False,
+        "unknown_rows": ["transcript:a", "transcript:b"],
+        "unscanned_sources": [],
+    }
+    out = send_summary(files, payload)
+    assert out["scan"] == "coverage-unknown" and out["unknown_rows"] == 2
+    assert {"relayed", "failed", "skipped"} <= set(out)  # the other keys are unchanged
+
+
+def test_send_has_no_unknown_row_count_for_a_complete_scan(tmp_path, files):
+    payload = payload_of(tmp_path, [])
+    payload["ask_coverage"] = {
+        "complete": True,
+        "unknown_rows": [],
+        "unscanned_sources": [],
+    }
+    out = send_summary(files, payload)
+    assert out["scan"] == "complete" and "unknown_rows" not in out
+
+
+def test_send_has_no_unknown_row_count_without_a_usable_ask_coverage(tmp_path, files):
+    older = payload_of(
+        tmp_path, [], unknown=True
+    )  # an older sweep: no ask_coverage key
+    out = send_summary(files, older)
+    assert out["scan"] == "coverage-unknown" and "unknown_rows" not in out
+    malformed = payload_of(tmp_path, [])
+    malformed["ask_coverage"] = {"complete": False, "unknown_rows": "none"}
+    out = send_summary(files, malformed)
+    assert out["scan"] == "coverage-unknown" and "unknown_rows" not in out
+
+
 def test_a_refused_send_is_reported_and_retried_on_the_next_pass(tmp_path, files):
     ledger_file, run_file = files
     payload = payload_of(tmp_path, [an_ask()])
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 9c142cb2f..26e02a716 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -1454,6 +1454,22 @@ def test_parse_relay_summary_joins_wrapped_lines_and_takes_the_last_summary():
     )
 
 
+def test_parse_relay_summary_keeps_the_unknown_rows_key():
+    """Issue 1142: the extra key of a coverage-unknown summary parses with the four others."""
+    summary = {
+        "scan": "coverage-unknown",
+        "relayed": [],
+        "failed": [],
+        "skipped": [],
+        "unknown_rows": 3,
+    }
+    text = json.dumps(summary)
+    wrapped = "\n".join(text[i : i + 17] for i in range(0, len(text), 17))
+    parsed = harness.parse_relay_summary(f"$ run\n{wrapped}\n$ ")
+    assert parsed == summary
+    assert {"scan", "relayed", "failed", "skipped"} <= set(parsed)
+
+
 def test_parse_relay_summary_is_none_for_text_that_holds_no_summary():
     assert harness.parse_relay_summary("") is None
     assert harness.parse_relay_summary("$ ls\nfile.txt\n") is None

Codegraph context
index_state: fresh
checked_at: 2026-12-08T18:14:54Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents of `send` (src/superclaude/cli/asks/relay.py) that are not in the diff (context only): `relay_command` in src/superclaude/cli/asks/commands.py:44 prints the summary dict as JSON (no code change needed); `one_pass` in tests/paid/test_terminal_asks_real.py:721 and `parse_relay_summary` in tests/paid/harness.py:226 read the printed summary and require only the keys scan, relayed, failed, skipped; the existing send tests in tests/asks/test_asks.py (test_a_foreign_ask_is_never_recorded_or_sent, test_send_with_no_single_run_sends_nothing_and_says_so, test_a_failed_scan_sends_nothing, test_send_relays_each_ask_once_with_the_question_and_options_in_order, test_another_runs_backlog_is_neither_sent_nor_a_reason_to_run, test_a_refused_send_is_reported_and_retried_on_the_next_pass). `uv run pytest tests/asks tests/paid -q`: 207 passed, 8 skipped (the skipped ones are the paid suite without its switch).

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
