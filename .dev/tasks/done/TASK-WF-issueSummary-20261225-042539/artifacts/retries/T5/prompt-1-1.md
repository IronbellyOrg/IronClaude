6e73b6d64f1a7854980b7ea97e075e8c7ad12713
Review one task for spec compliance.

Task brief: T5 (AC ids T5.AC1.. in the order of the bullets under 'Acceptance criteria:')

## Task 5: Print the filing's place, never `skipped`, once it is counted (fault 2)

Depends on: Task 4

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `start` (line 974) and its caller `_start` (line 1006): today an error raised after the record was made is re-raised at line 994 and `_start` prints `skipped`, although the filing took one of the 20 places; the same happens for an error in the lines that build the status line after the requests went out (lines 997 to 1003). Change `start` so that from the moment `create_record` returned `counted` it always returns a line that starts with `filing <position> of 20`: an error in `_fill_and_send` is recorded as today (`not_sent("error_<class name>")`, with the save itself guarded) and becomes the reason shown as `; this one not run: error_<class name>`; an error while counting the not-run filings or writing the report adds `; count unavailable: error_<class name>` instead of raising. The error's message is never printed, only its class name, as everywhere else in the script. `skipped` remains only for a filing that takes no place: another repository, no joined rulings, a busy lock in `create_record`, another project's issue list, or an error before the record exists.

Change `test_an_error_after_the_record_leaves_it_not_run` in `tests/skills/test_issue_jev_trial.py` (line 1053), which expects `skipped` today, to expect `filing 1 of 20, 1 not run; this one not run: error_JSONDecodeError` and keep its other assertions. Add a second test with the fixtures `armed` and `fake`: let the filing send normally, make `jev.read_records` raise after `_fill_and_send` returned (monkeypatch), and check the line.

Acceptance criteria:
- An error after the record is made and before sending prints `filing 1 of 20, 1 not run; this one not run: error_JSONDecodeError`, exit code 0, and the record reads `not_run` with that reason and `requests_sent` 0.
- An error after the requests went out prints a line that starts with `filing 1 of 20` and contains `count unavailable: error_`, exit code 0, and the stand-in server received the requests.
- The filings that take no place still print `skipped`: `test_any_error_before_a_record_still_exits_zero` (line 1065), `test_another_repository_or_a_foreign_url_leaves_no_record` (line 1070) and `test_off_without_settings_and_skipped_without_rulings` (line 900) pass unchanged.
- `src/superclaude/skills/sc-issue-protocol/refs/create.md` line 49 only repeats the line and needs no change; it is not edited.
- The changed test and the new test fail before the change and pass after; runs saved as `./artifacts/t5-red.log` and `./artifacts/t5-green.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110
Global constraints: - Trial state: the Jev trial of issue 1728 is NOT switched on (it waits for the owner; coordinator direction of 2026-12-25, and the accuracy check found no trial folder). This fix therefore lands before the trial starts and changes no behaviour partway through its 20 filings.
- Never run the `arm`, `start`, `send` or `report` command of the script against the real trial folder (`.dev/issues/1728/jev-trial/` of the main checkout), and make no call to the Jev service. Tests use pytest temporary folders and the local stand-in server that the test file already has (`Fake`, fixture `fake`).
- Only two files change: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` and `tests/skills/test_issue_jev_trial.py`. The script stays standard library only. `TARGET = 20` is not changed (`tests/skills/test_decide_pipeline_suite.py` pins it).
- Every fault gets a failing-first test: write the test, see it fail on the unchanged script, then fix. Two faults (the cut-off reply of Task 6 and the repeated position number of Task 3) were confirmed by reading only, so their failing run is the first proof that they exist; save each failing run and each passing run under `./artifacts/`.
- No fault is recorded as accepted: all eight are fixed. The one stated limit is in Task 6.
- Never write a real secret or key value into a test, a comment or a report; tests use the placeholder key the test file already uses.
- The machine is busy: while building, run only `uv run pytest tests/skills/test_issue_jev_trial.py`. Use `uv` for every Python command.
- Fix the root cause once in the shared function; keep the existing error handling and the existing status words that other tests pin.
Start sha: 6e73b6d64f1a7854980b7ea97e075e8c7ad12713
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
index 07297d9bb..a567e71e5 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
@@ -973,7 +973,7 @@ def _fill_and_send(store: Path, filing: str, draft: Path, text: str) -> str | No
         # carries none of them, so nothing is sent. One more try to say why.
         update_record(store, filing, {**fields, **not_sent("not_saved")}, figures)
         return "not_saved"
-    decoded =[body.decode("utf-8") for body in bodies]
+    decoded = [body.decode("utf-8") for body in bodies]
     launch({"store": str(store), "filing": filing, "bodies": decoded})
     return None
 
@@ -993,20 +993,26 @@ def start(draft: Path) -> str:
         return f"full; report: {store / REPORT_NAME}"
     if outcome != "counted":
         return outcome
+    # From here on the filing holds a place, so the line always names it.
     try:
         reason = _fill_and_send(store, filing, draft, text)
     except Exception as error:
-        update_record(store, filing, not_sent(f"error_{type(error).__name__}"))
-        maybe_report(store)
-        raise
+        reason = f"error_{type(error).__name__}"
+        try:
+            update_record(store, filing, not_sent(reason))
+        except Exception:  # the record then reads as did_not_finish
+            pass
     if reason == "foreign":
         return "skipped"
-    not_run = sum(r["jev"]["status"] == "not_run" for r in read_records(store))
-    line = f"filing {position} of {TARGET}, {not_run} not run"
-    if reason:
-        line += f"; this one not run: {reason}"
-    if maybe_report(store):
-        line += f"; report: {store / REPORT_NAME}"
+    line = f"filing {position} of {TARGET}"
+    own = f"; this one not run: {reason}" if reason else ""
+    try:
+        not_run = sum(r["jev"]["status"] == "not_run" for r in read_records(store))
+        line, own = f"{line}, {not_run} not run{own}", ""
+        if maybe_report(store):
+            line += f"; report: {store / REPORT_NAME}"
+    except Exception as error:  # the message could quote a stored file
+        line += f"{own}; count unavailable: error_{type(error).__name__}"
     return line
 
 
diff --git a/tests/skills/test_issue_jev_trial.py b/tests/skills/test_issue_jev_trial.py
index 0fea7ffc9..afb37aeca 100644
--- a/tests/skills/test_issue_jev_trial.py
+++ b/tests/skills/test_issue_jev_trial.py
@@ -868,6 +868,8 @@ def test_the_report_command_prints_the_count_then_the_path(capsys):
 LINE = re.compile(
     r"jev trial: off|skipped|already counted|full(; report: \S+)?"
     r"|filing \d+ of 20, \d+ not run(; this one not run: \w+)?(; report: \S+)?"
+    r"|filing \d+ of 20(, \d+ not run)?(; this one not run: \w+)?"
+    r"; count unavailable: error_\w+"
 )
 
 
@@ -1089,7 +1091,8 @@ def test_an_oversize_later_request_sends_nothing(
 def test_an_error_after_the_record_leaves_it_not_run(repo, armed, fake, capsys):
     draft = _filing(repo)
     (draft / "shortlist.json").write_text("not json")
-    assert _start(draft, capsys) == "skipped"
+    line = _start(draft, capsys)  # it took a place, so it is never "skipped"
+    assert line == "filing 1 of 20, 1 not run; this one not run: error_JSONDecodeError"
     record = _wait(armed)
     _every_field(record)
     assert record["jev"]["reason"] == "error_JSONDecodeError"
@@ -1098,6 +1101,25 @@ def test_an_error_after_the_record_leaves_it_not_run(repo, armed, fake, capsys):
     assert record["jev"]["requests_sent"] == 0 and fake.requests == []
 
 
+def test_an_error_after_the_requests_went_out_still_prints_the_place(
+    repo, armed, fake, capsys, monkeypatch
+):
+    real = jev._fill_and_send
+
+    def fail(_store):
+        raise ValueError("text of a stored file")
+
+    def send_then_break(*args):
+        reason = real(*args)
+        monkeypatch.setattr(jev, "read_records", fail)  # the count breaks
+        return reason
+
+    monkeypatch.setattr(jev, "_fill_and_send", send_then_break)
+    line = _start(_filing(repo), capsys)
+    assert line == "filing 1 of 20; count unavailable: error_ValueError"
+    assert _wait(armed)["jev"]["status"] == "ok" and len(fake.requests) == 1
+
+
 def test_any_error_before_a_record_still_exits_zero(repo, capsys, monkeypatch):
     monkeypatch.setattr(jev, "store_dir", lambda: 1 / 0)
     assert _start(_filing(repo), capsys) == "skipped"

New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-042539/artifacts/t5-green.log (package path ./artifacts/t5-green.log), full contents:
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1742/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1742
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 124 items / 82 deselected / 42 selected

tests/skills/test_issue_jev_trial.py::test_each_size_limit_holds_at_the_limit_and_fails_one_above[FILING_TOKENS] PASSED [  2%]
tests/skills/test_issue_jev_trial.py::test_filing_id_ignores_the_heading_and_blank_lines PASSED [  4%]
tests/skills/test_issue_jev_trial.py::test_thirty_processes_leave_exactly_twenty_records PASSED [  7%]
tests/skills/test_issue_jev_trial.py::test_the_same_filing_is_counted_once PASSED [  9%]
tests/skills/test_issue_jev_trial.py::test_a_removed_record_never_gives_two_filings_one_position PASSED [ 11%]
tests/skills/test_issue_jev_trial.py::test_a_held_lock_gives_up_in_about_two_seconds PASSED [ 14%]
tests/skills/test_issue_jev_trial.py::test_without_a_file_lock_nothing_is_recorded PASSED [ 16%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-http_402-1000] PASSED [ 19%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-http_429-1000] PASSED [ 21%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-http_529-1000] PASSED [ 23%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-http_302-1000] PASSED [ 26%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_0] PASSED [ 28%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_1] PASSED [ 30%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_2] PASSED [ 33%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_3] PASSED [ 35%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_4] PASSED [ 38%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_5] PASSED [ 40%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_6] PASSED [ 42%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-2000] PASSED [ 45%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[reply-bad_reply-2000_0] PASSED [ 47%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[reply-bad_reply-2000_1] PASSED [ 50%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[reply-bad_reply-2000_2] PASSED [ 52%]
tests/skills/test_issue_jev_trial.py::test_a_reply_cut_off_partway_is_a_network_error PASSED [ 54%]
tests/skills/test_issue_jev_trial.py::test_a_network_error_is_not_run PASSED [ 57%]
tests/skills/test_issue_jev_trial.py::test_thirty_seconds_a_request_and_three_hundred_a_filing PASSED [ 59%]
tests/skills/test_issue_jev_trial.py::test_no_usable_filing_cannot_be_judged PASSED [ 61%]
tests/skills/test_issue_jev_trial.py::test_the_report_waits_for_twenty_finished_records_and_is_written_once PASSED [ 64%]
tests/skills/test_issue_jev_trial.py::test_off_without_settings_and_skipped_without_rulings PASSED [ 66%]
tests/skills/test_issue_jev_trial.py::test_a_filing_is_recorded_with_todays_figures PASSED [ 69%]
tests/skills/test_issue_jev_trial.py::test_an_ok_filing_sends_every_issue_but_the_secret_one PASSED [ 71%]
tests/skills/test_issue_jev_trial.py::test_a_filing_with_nothing_to_send_is_not_a_usable_run[records0-withheld0] PASSED [ 73%]
tests/skills/test_issue_jev_trial.py::test_a_filing_with_nothing_to_send_is_not_a_usable_run[records1-withheld1] PASSED [ 76%]
tests/skills/test_issue_jev_trial.py::test_an_oversize_later_request_sends_nothing[FILING_TOKENS] PASSED [ 78%]
tests/skills/test_issue_jev_trial.py::test_an_error_after_the_record_leaves_it_not_run PASSED [ 80%]
tests/skills/test_issue_jev_trial.py::test_an_error_after_the_requests_went_out_still_prints_the_place PASSED [ 83%]
tests/skills/test_issue_jev_trial.py::test_any_error_before_a_record_still_exits_zero PASSED [ 85%]
tests/skills/test_issue_jev_trial.py::test_another_repository_or_a_foreign_url_leaves_no_record PASSED [ 88%]
tests/skills/test_issue_jev_trial.py::test_one_description_counts_once_and_a_twenty_first_is_full PASSED [ 90%]
tests/skills/test_issue_jev_trial.py::test_a_twentieth_filing_that_sends_nothing_still_reports PASSED [ 92%]
tests/skills/test_issue_jev_trial.py::test_start_returns_while_the_service_holds_its_reply PASSED [ 95%]
tests/skills/test_issue_jev_trial.py::test_without_a_file_lock_no_command_records_or_sends PASSED [ 97%]
tests/skills/test_issue_jev_trial.py::test_a_failing_report_command_prints_only_the_error_class PASSED [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1742
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================= 42 passed, 82 deselected, 1 warning in 5.37s =================
rc=0

New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-042539/artifacts/t5-red.log (package path ./artifacts/t5-red.log), full contents:
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1742/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1742
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 124 items / 122 deselected / 2 selected

tests/skills/test_issue_jev_trial.py::test_an_error_after_the_record_leaves_it_not_run FAILED [ 50%]
tests/skills/test_issue_jev_trial.py::test_an_error_after_the_requests_went_out_still_prints_the_place FAILED [100%]

=================================== FAILURES ===================================
_______________ test_an_error_after_the_record_leaves_it_not_run _______________
/home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/skills/test_issue_jev_trial.py:1095: in test_an_error_after_the_record_leaves_it_not_run
    assert line == "filing 1 of 20, 1 not run; this one not run: error_JSONDecodeError"
E   AssertionError: assert 'skipped' == 'filing 1 of ...ONDecodeError'
E     
E     - filing 1 of 20, 1 not run; this one not run: error_JSONDecodeError
E     + skipped
_______ test_an_error_after_the_requests_went_out_still_prints_the_place _______
/home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/skills/test_issue_jev_trial.py:1119: in test_an_error_after_the_requests_went_out_still_prints_the_place
    assert line == "filing 1 of 20; count unavailable: error_ValueError"
E   AssertionError: assert 'skipped' == 'filing 1 of ...or_ValueError'
E     
E     - filing 1 of 20; count unavailable: error_ValueError
E     + skipped
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1742
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/skills/test_issue_jev_trial.py::test_an_error_after_the_record_leaves_it_not_run
FAILED tests/skills/test_issue_jev_trial.py::test_an_error_after_the_requests_went_out_still_prints_the_place
================= 2 failed, 122 deselected, 1 warning in 1.60s =================
rc=1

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
