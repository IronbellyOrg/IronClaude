def136c8b9aee76e36f0f5469b0ac5a56fe0e36d
Review one task for spec compliance.

Task brief: T4 (AC ids T4.AC1.. in the order of the bullets under 'Acceptance criteria:')

## Task 4: Send nothing when today's figures could not be saved (fault 3)

Depends on: Task 3

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `_fill_and_send` (line 937): today the result of `update_record(store, filing, fields, figures)` at line 968 is ignored, so when the trial lock is busy for longer than `LOCK_SECONDS` (line 64) the requests still go out while today's figures and the held-back list are never saved (the sender's later save at line 605 carries neither). When that call returns False, do not call `launch`: try once to record `not_sent("not_saved")` with the same fields and figures, and return the reason `not_saved`, so the status line of `start` ends with `; this one not run: not_saved`. If that second save also fails, the record stays `started` and reads as `did_not_finish` after `STALE_SECONDS`, as an abandoned record does today.

Add a test in `tests/skills/test_issue_jev_trial.py` near `test_a_filing_is_recorded_with_todays_figures` (line 911), using the fixtures `armed` and `fake` and `monkeypatch`: make `jev.update_record` return False for the call that carries `today` figures without a `status`, and let the other calls through.

Acceptance criteria:
- When the save of today's figures fails, the stand-in server receives no request (`fake.requests == []`), the line ends with `; this one not run: not_saved`, and the record reads `not_run` with reason `not_saved`, `requests_sent` 0 and today's figures filled.
- When the lock is free nothing changes: `test_a_filing_is_recorded_with_todays_figures` and `test_an_ok_filing_sends_every_issue_but_the_secret_one` pass unchanged.
- The new test fails before the change (a request reaches the stand-in server) and passes after; runs saved as `./artifacts/t4-red.log` and `./artifacts/t4-green.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110
Global constraints: - Trial state: the Jev trial of issue 1728 is NOT switched on (it waits for the owner; coordinator direction of 2026-12-25, and the accuracy check found no trial folder). This fix therefore lands before the trial starts and changes no behaviour partway through its 20 filings.
- Never run the `arm`, `start`, `send` or `report` command of the script against the real trial folder (`.dev/issues/1728/jev-trial/` of the main checkout), and make no call to the Jev service. Tests use pytest temporary folders and the local stand-in server that the test file already has (`Fake`, fixture `fake`).
- Only two files change: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` and `tests/skills/test_issue_jev_trial.py`. The script stays standard library only. `TARGET = 20` is not changed (`tests/skills/test_decide_pipeline_suite.py` pins it).
- Every fault gets a failing-first test: write the test, see it fail on the unchanged script, then fix. Two faults (the cut-off reply of Task 6 and the repeated position number of Task 3) were confirmed by reading only, so their failing run is the first proof that they exist; save each failing run and each passing run under `./artifacts/`.
- No fault is recorded as accepted: all eight are fixed. The one stated limit is in Task 6.
- Never write a real secret or key value into a test, a comment or a report; tests use the placeholder key the test file already uses.
- The machine is busy: while building, run only `uv run pytest tests/skills/test_issue_jev_trial.py`. Use `uv` for every Python command.
- Fix the root cause once in the shared function; keep the existing error handling and the existing status words that other tests pin.
Start sha: def136c8b9aee76e36f0f5469b0ac5a56fe0e36d
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
index d4c3e2032..07297d9bb 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
@@ -968,8 +968,12 @@ def _fill_and_send(store: Path, filing: str, draft: Path, text: str) -> str | No
     if reason:
         update_record(store, filing, {**fields, **not_sent(reason)}, figures)
         return reason
-    update_record(store, filing, fields, figures)
-    decoded = [body.decode("utf-8") for body in bodies]
+    if not update_record(store, filing, fields, figures):
+        # Today's figures were not saved (a busy lock): the sender's later save
+        # carries none of them, so nothing is sent. One more try to say why.
+        update_record(store, filing, {**fields, **not_sent("not_saved")}, figures)
+        return "not_saved"
+    decoded =[body.decode("utf-8") for body in bodies]
     launch({"store": str(store), "filing": filing, "bodies": decoded})
     return None
 
diff --git a/tests/skills/test_issue_jev_trial.py b/tests/skills/test_issue_jev_trial.py
index 5b38b93de..0fea7ffc9 100644
--- a/tests/skills/test_issue_jev_trial.py
+++ b/tests/skills/test_issue_jev_trial.py
@@ -943,6 +943,30 @@ def test_a_filing_is_recorded_with_todays_figures(repo, armed, fake, capsys):
     assert got["withheld"] == []
 
 
+def test_figures_that_could_not_be_saved_send_nothing(
+    repo, armed, fake, capsys, monkeypatch
+):
+    real, sent = jev.update_record, []
+
+    def busy(store, filing, fields, today=None):  # the lock is busy for one save
+        if today and "status" not in fields:
+            return False
+        return real(store, filing, fields, today)
+
+    monkeypatch.setattr(jev, "update_record", busy)
+    monkeypatch.setattr(jev, "launch", sent.append)  # the sender is another process
+    draft = _filing(repo)
+    expected = jev.today(draft)
+    line = _start(draft, capsys)
+    assert [job["filing"] for job in sent] == [] and fake.requests == []
+    assert line == "filing 1 of 20, 1 not run; this one not run: not_saved"
+    record = _wait(armed)
+    got = record["jev"]
+    assert (got["status"], got["reason"]) == ("not_run", "not_saved")
+    assert (got["requests_planned"], got["requests_sent"]) == (1, 0)
+    assert record["today"] == expected
+
+
 def _every_field(record):
     assert set(record) == {"id", "started", "position", "today", "jev"}
     assert set(record["today"]) == set(jev.TODAY_FIELDS)

New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-042539/artifacts/t4-green.log (package path ./artifacts/t4-green.log), full contents:
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1742/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1742
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 123 items / 86 deselected / 37 selected

tests/skills/test_issue_jev_trial.py::test_each_size_limit_holds_at_the_limit_and_fails_one_above[FILING_TOKENS] PASSED [  2%]
tests/skills/test_issue_jev_trial.py::test_filing_id_ignores_the_heading_and_blank_lines PASSED [  5%]
tests/skills/test_issue_jev_trial.py::test_the_same_filing_is_counted_once PASSED [  8%]
tests/skills/test_issue_jev_trial.py::test_a_removed_record_never_gives_two_filings_one_position PASSED [ 10%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-http_402-1000] PASSED [ 13%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-http_429-1000] PASSED [ 16%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-http_529-1000] PASSED [ 18%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-http_302-1000] PASSED [ 21%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_0] PASSED [ 24%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_1] PASSED [ 27%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_2] PASSED [ 29%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_3] PASSED [ 32%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_4] PASSED [ 35%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_5] PASSED [ 37%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_6] PASSED [ 40%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-2000] PASSED [ 43%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[reply-bad_reply-2000_0] PASSED [ 45%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[reply-bad_reply-2000_1] PASSED [ 48%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[reply-bad_reply-2000_2] PASSED [ 51%]
tests/skills/test_issue_jev_trial.py::test_thirty_seconds_a_request_and_three_hundred_a_filing PASSED [ 54%]
tests/skills/test_issue_jev_trial.py::test_no_usable_filing_cannot_be_judged PASSED [ 56%]
tests/skills/test_issue_jev_trial.py::test_the_sender_that_finishes_the_twentieth_record_reports PASSED [ 59%]
tests/skills/test_issue_jev_trial.py::test_a_filing_is_recorded_with_todays_figures PASSED [ 62%]
tests/skills/test_issue_jev_trial.py::test_figures_that_could_not_be_saved_send_nothing PASSED [ 64%]
tests/skills/test_issue_jev_trial.py::test_an_ok_filing_sends_every_issue_but_the_secret_one PASSED [ 67%]
tests/skills/test_issue_jev_trial.py::test_a_filing_with_nothing_to_send_is_not_a_usable_run[records0-withheld0] PASSED [ 70%]
tests/skills/test_issue_jev_trial.py::test_a_filing_with_nothing_to_send_is_not_a_usable_run[records1-withheld1] PASSED [ 72%]
tests/skills/test_issue_jev_trial.py::test_an_oversize_later_request_sends_nothing[FILING_TOKENS] PASSED [ 75%]
tests/skills/test_issue_jev_trial.py::test_a_twentieth_filing_that_sends_nothing_still_reports PASSED [ 78%]
tests/skills/test_issue_jev_trial.py::test_the_draft_folder_is_never_written[off] PASSED [ 81%]
tests/skills/test_issue_jev_trial.py::test_the_draft_folder_is_never_written[agreeing] PASSED [ 83%]
tests/skills/test_issue_jev_trial.py::test_the_draft_folder_is_never_written[failing] PASSED [ 86%]
tests/skills/test_issue_jev_trial.py::test_the_draft_folder_is_never_written[disagreeing] PASSED [ 89%]
tests/skills/test_issue_jev_trial.py::test_the_trial_folder_holds_no_issue_or_description_text[200] PASSED [ 91%]
tests/skills/test_issue_jev_trial.py::test_the_trial_folder_holds_no_issue_or_description_text[500] PASSED [ 94%]
tests/skills/test_issue_jev_trial.py::test_start_returns_while_the_service_holds_its_reply PASSED [ 97%]
tests/skills/test_issue_jev_trial.py::test_the_sender_has_its_own_session_and_no_output PASSED [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1742
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================= 37 passed, 86 deselected, 1 warning in 3.20s =================
rc=0

New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-042539/artifacts/t4-red.log (package path ./artifacts/t4-red.log), full contents:
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1742/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1742
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 123 items / 122 deselected / 1 selected

tests/skills/test_issue_jev_trial.py::test_figures_that_could_not_be_saved_send_nothing FAILED [100%]

=================================== FAILURES ===================================
______________ test_figures_that_could_not_be_saved_send_nothing _______________
/home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/skills/test_issue_jev_trial.py:961: in test_figures_that_could_not_be_saved_send_nothing
    assert [job["filing"] for job in sent] == [] and fake.requests == []
E   AssertionError: assert (['0e590a30da8803e6'] == []
E     
E     Left contains one more item: '0e590a30da8803e6'
E     
E     Full diff: (-: missing in left side, +: extra in left side)
E     - []
E     + [
E     +     '0e590a30da8803e6',
E     + ])
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1742
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/skills/test_issue_jev_trial.py::test_figures_that_could_not_be_saved_send_nothing
================= 1 failed, 122 deselected, 1 warning in 0.35s =================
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
