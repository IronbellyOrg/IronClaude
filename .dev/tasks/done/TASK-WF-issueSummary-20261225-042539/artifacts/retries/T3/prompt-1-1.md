c538fa45281f5c7afa3bef5511a3178d31d101d5
Review one task for spec compliance.

Task brief: T3 (AC ids T3.AC1.. in the order of the bullets under 'Acceptance criteria:')

## Task 3: Give each filing a position number no other record holds (fault 8)

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `create_record` (line 350): today a new record's position is the number of record files plus one. `_fill_and_send` (line 937) removes the record of another project's filing after it was counted, so when a later filing was counted in between, the next filing gets a position that an existing record already holds. Inside the same lock, read the `position` of each existing record file and give the new record the lowest number from 1 upward that no record holds. The `full` rule stays the count of record files against `TARGET`, so positions never exceed `TARGET`.

Add a test in `tests/skills/test_issue_jev_trial.py` near `test_the_same_filing_is_counted_once` (line 267) that reproduces the order of events with `create_record` alone in a temporary folder: count filing A, count filing B, delete A's record file (what the removal at line 942 does), count filing C.

Acceptance criteria:
- After the sequence A, B, remove A, C, the two remaining records hold different positions (B keeps 2, C gets 1), and `read_records` returns two records with distinct positions.
- `test_thirty_processes_leave_exactly_twenty_records` (line 257) still passes: 20 records with positions 1 to 20, each once.
- The new test fails before the change (B and C both hold 2) and passes after; runs saved as `./artifacts/t3-red.log` and `./artifacts/t3-green.log`. This is the first reproduction of a fault confirmed by reading only.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110
Global constraints: - Trial state: the Jev trial of issue 1728 is NOT switched on (it waits for the owner; coordinator direction of 2026-12-25, and the accuracy check found no trial folder). This fix therefore lands before the trial starts and changes no behaviour partway through its 20 filings.
- Never run the `arm`, `start`, `send` or `report` command of the script against the real trial folder (`.dev/issues/1728/jev-trial/` of the main checkout), and make no call to the Jev service. Tests use pytest temporary folders and the local stand-in server that the test file already has (`Fake`, fixture `fake`).
- Only two files change: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` and `tests/skills/test_issue_jev_trial.py`. The script stays standard library only. `TARGET = 20` is not changed (`tests/skills/test_decide_pipeline_suite.py` pins it).
- Every fault gets a failing-first test: write the test, see it fail on the unchanged script, then fix. Two faults (the cut-off reply of Task 6 and the repeated position number of Task 3) were confirmed by reading only, so their failing run is the first proof that they exist; save each failing run and each passing run under `./artifacts/`.
- No fault is recorded as accepted: all eight are fixed. The one stated limit is in Task 6.
- Never write a real secret or key value into a test, a comment or a report; tests use the placeholder key the test file already uses.
- The machine is busy: while building, run only `uv run pytest tests/skills/test_issue_jev_trial.py`. Use `uv` for every Python command.
- Fix the root cause once in the shared function; keep the existing error handling and the existing status words that other tests pin.
Start sha: c538fa45281f5c7afa3bef5511a3178d31d101d5
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
index 3964a5105..d4c3e2032 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
@@ -356,11 +356,14 @@ def create_record(store: Path, filing: str) -> tuple[str, int | None]:
         path.parent.mkdir(mode=0o700, exist_ok=True)
         if path.exists():
             return "already counted", None
-        count = len(list(path.parent.glob("*.json")))
-        if count >= TARGET or (store / REPORT_NAME).exists():
+        others = list(path.parent.glob("*.json"))
+        if len(others) >= TARGET or (store / REPORT_NAME).exists():
             return "full", None
-        write_json(path, new_record(filing, count + 1))
-        return "counted", count + 1
+        # A removed record frees its number: take the lowest one no record holds.
+        taken = {json.loads(p.read_text(encoding="utf-8"))["position"] for p in others}
+        position = min(set(range(1, TARGET + 1)) - taken)
+        write_json(path, new_record(filing, position))
+        return "counted", position
 
 
 def _stale(record: dict) -> bool:
diff --git a/tests/skills/test_issue_jev_trial.py b/tests/skills/test_issue_jev_trial.py
index a0afff051..5b38b93de 100644
--- a/tests/skills/test_issue_jev_trial.py
+++ b/tests/skills/test_issue_jev_trial.py
@@ -273,6 +273,18 @@ def test_the_same_filing_is_counted_once(tmp_path):
     assert len(jev.read_records(store)) == 1
 
 
+def test_a_removed_record_never_gives_two_filings_one_position(tmp_path):
+    store = tmp_path / "store"
+    assert jev.create_record(store, "a" * 16) == ("counted", 1)
+    assert jev.create_record(store, "b" * 16) == ("counted", 2)
+    jev.record_path(store, "a" * 16).unlink()  # another project's filing is removed
+    assert jev.create_record(store, "c" * 16) == ("counted", 1)
+    assert [(r["id"], r["position"]) for r in jev.read_records(store)] == [
+        ("c" * 16, 1),
+        ("b" * 16, 2),
+    ]
+
+
 def test_a_held_lock_gives_up_in_about_two_seconds(tmp_path):
     store = tmp_path / "store"
     jev.create_record(store, "a" * 16)

New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-042539/artifacts/t3-green.log (package path ./artifacts/t3-green.log), full contents:
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1742/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1742
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 122 items / 101 deselected / 21 selected

tests/skills/test_issue_jev_trial.py::test_only_the_trial_repository_gives_records PASSED [  4%]
tests/skills/test_issue_jev_trial.py::test_records_are_private_and_the_folder_is_ignored PASSED [  9%]
tests/skills/test_issue_jev_trial.py::test_thirty_processes_leave_exactly_twenty_records PASSED [ 14%]
tests/skills/test_issue_jev_trial.py::test_the_same_filing_is_counted_once PASSED [ 19%]
tests/skills/test_issue_jev_trial.py::test_a_removed_record_never_gives_two_filings_one_position PASSED [ 23%]
tests/skills/test_issue_jev_trial.py::test_a_held_lock_gives_up_in_about_two_seconds PASSED [ 28%]
tests/skills/test_issue_jev_trial.py::test_without_a_file_lock_nothing_is_recorded PASSED [ 33%]
tests/skills/test_issue_jev_trial.py::test_a_stale_record_reads_as_did_not_finish_and_stays_unwritten PASSED [ 38%]
tests/skills/test_issue_jev_trial.py::test_a_finished_record_and_a_reported_trial_are_never_written PASSED [ 42%]
tests/skills/test_issue_jev_trial.py::test_the_report_waits_for_twenty_finished_records_and_is_written_once PASSED [ 47%]
tests/skills/test_issue_jev_trial.py::test_the_sender_that_finishes_the_twentieth_record_reports PASSED [ 52%]
tests/skills/test_issue_jev_trial.py::test_a_filing_is_recorded_with_todays_figures PASSED [ 57%]
tests/skills/test_issue_jev_trial.py::test_no_key_is_counted_and_every_field_is_filled PASSED [ 61%]
tests/skills/test_issue_jev_trial.py::test_a_filing_with_nothing_to_send_is_not_a_usable_run[records0-withheld0] PASSED [ 66%]
tests/skills/test_issue_jev_trial.py::test_a_filing_with_nothing_to_send_is_not_a_usable_run[records1-withheld1] PASSED [ 71%]
tests/skills/test_issue_jev_trial.py::test_an_error_after_the_record_leaves_it_not_run PASSED [ 76%]
tests/skills/test_issue_jev_trial.py::test_any_error_before_a_record_still_exits_zero PASSED [ 80%]
tests/skills/test_issue_jev_trial.py::test_another_repository_or_a_foreign_url_leaves_no_record PASSED [ 85%]
tests/skills/test_issue_jev_trial.py::test_one_description_counts_once_and_a_twenty_first_is_full PASSED [ 90%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[record-already_set_up] PASSED [ 95%]
tests/skills/test_issue_jev_trial.py::test_without_a_file_lock_no_command_records_or_sends PASSED [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1742
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================ 21 passed, 101 deselected, 1 warning in 3.65s =================
rc=0

New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-042539/artifacts/t3-red.log (package path ./artifacts/t3-red.log), full contents:
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1742/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1742
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 122 items / 121 deselected / 1 selected

tests/skills/test_issue_jev_trial.py::test_a_removed_record_never_gives_two_filings_one_position FAILED [100%]

=================================== FAILURES ===================================
__________ test_a_removed_record_never_gives_two_filings_one_position __________
/home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/skills/test_issue_jev_trial.py:281: in test_a_removed_record_never_gives_two_filings_one_position
    assert jev.create_record(store, "c" * 16) == ("counted", 1)
E   AssertionError: assert ('counted', 2) == ('counted', 1)
E     
E     At index 1 diff: 2 != 1
E     
E     Full diff: (-: missing in left side, +: extra in left side)
E       (
E           'counted',
E     -     1,...
E     
E     ...Full output truncated, use '-vv' to show
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1742
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/skills/test_issue_jev_trial.py::test_a_removed_record_never_gives_two_filings_one_position
================= 1 failed, 121 deselected, 1 warning in 0.31s =================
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
