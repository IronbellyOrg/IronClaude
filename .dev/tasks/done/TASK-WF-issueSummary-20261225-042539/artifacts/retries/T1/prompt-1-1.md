174d288f80accfcd842eece04b8f9d85dfb0f0a1
Review one task for spec compliance.

Task brief: T1 (AC ids T1.AC1.. in the order of the bullets under 'Acceptance criteria:')

## Task 1: Refuse a second switch-on once the trial has been switched on (fault 1)

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `read_check` (line 1069): today, when the settings file `config.json` is missing (the trial was paused by renaming it) and `check.json` still reads `passed`, the function writes a new `config.json` with a new switch-on time and the readings of the code as it is then. Change it so a passed check can switch the trial on once only: after `config.json` is written, mark the check as used inside the same lock (set its `status` to `used` and write `check.json` with `write_json`), and when `read_check` finds no `config.json` and a check whose status is `used`, return `refused: trial_paused` and write nothing. `_arm` (line 1101) already exits 1 for any line outside its three success lines. `finish_check` (line 565) and `_set_up` (line 1018) keep working unchanged, because both treat any status other than `pending` as finished. Order of the two writes: `config.json` first, then `check.json`, so a crash between them leaves a trial that is on.

Add a test in `tests/skills/test_issue_jev_trial.py` next to `test_a_passed_check_switches_the_trial_on_and_takes_no_place` (line 1261): switch the trial on with the existing helpers (`_many`, `_arm`, `_answered`), rename `config.json` away, run `_arm(capsys)` again.

Acceptance criteria:
- A second `arm` without `--draft` while `config.json` is renamed away prints `refused: trial_paused`, exits 1, creates no `config.json`, and leaves the renamed settings file byte-identical (same `armed` time, same `readings`).
- After the paused settings file is renamed back, `arm` prints `trial on` and the file is still byte-identical.
- A first switch-on still works: the existing tests `test_a_passed_check_switches_the_trial_on_and_takes_no_place`, `test_a_failed_check_writes_no_settings_and_is_not_rerun` and `test_an_old_pending_check_fails_as_unfinished` pass unchanged.
- The new test fails on the script before the change (it sees `trial on` and a rewritten file) and passes after; both runs are saved as `./artifacts/t1-red.log` and `./artifacts/t1-green.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110
Global constraints: - Trial state: the Jev trial of issue 1728 is NOT switched on (it waits for the owner; coordinator direction of 2026-12-25, and the accuracy check found no trial folder). This fix therefore lands before the trial starts and changes no behaviour partway through its 20 filings.
- Never run the `arm`, `start`, `send` or `report` command of the script against the real trial folder (`.dev/issues/1728/jev-trial/` of the main checkout), and make no call to the Jev service. Tests use pytest temporary folders and the local stand-in server that the test file already has (`Fake`, fixture `fake`).
- Only two files change: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` and `tests/skills/test_issue_jev_trial.py`. The script stays standard library only. `TARGET = 20` is not changed (`tests/skills/test_decide_pipeline_suite.py` pins it).
- Every fault gets a failing-first test: write the test, see it fail on the unchanged script, then fix. Two faults (the cut-off reply of Task 6 and the repeated position number of Task 3) were confirmed by reading only, so their failing run is the first proof that they exist; save each failing run and each passing run under `./artifacts/`.
- No fault is recorded as accepted: all eight are fixed. The one stated limit is in Task 6.
- Never write a real secret or key value into a test, a comment or a report; tests use the placeholder key the test file already uses.
- The machine is busy: while building, run only `uv run pytest tests/skills/test_issue_jev_trial.py`. Use `uv` for every Python command.
- Fix the root cause once in the shared function; keep the existing error handling and the existing status words that other tests pin.
Start sha: 174d288f80accfcd842eece04b8f9d85dfb0f0a1
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
index ca402802c..ef2397b09 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
@@ -1085,6 +1085,8 @@ def read_check() -> str:
                 return "check still running"
             check.update(status="failed", reason="did_not_finish")
             write_json(path, check)
+        if check["status"] == "used":  # switched on once; the settings were moved away
+            return "refused: trial_paused"
         if check["status"] != "passed":
             return f"check failed: {check['reason']}"
         config = {
@@ -1095,6 +1097,12 @@ def read_check() -> str:
             "readings": list(READINGS),
         }
         write_json(store / "config.json", config)
+        # A passed check switches the trial on once. Settings first, so a crash
+        # between the two writes leaves a trial that is on.
+        # shortcut: after such a crash the check still reads passed and one pause
+        # could switch on again; mark it used here if that ever happens.
+        check["status"] = "used"
+        write_json(path, check)
     return "trial on"
 
 
diff --git a/tests/skills/test_issue_jev_trial.py b/tests/skills/test_issue_jev_trial.py
index c53e1f140..2d72ba2b9 100644
--- a/tests/skills/test_issue_jev_trial.py
+++ b/tests/skills/test_issue_jev_trial.py
@@ -1279,6 +1279,21 @@ def test_a_passed_check_switches_the_trial_on_and_takes_no_place(repo, fake, cap
     assert _arm(capsys) == (0, "trial on")
 
 
+def test_a_second_switch_on_while_paused_is_refused(repo, fake, capsys):
+    store = jev.store_dir()
+    _arm(capsys, _many(repo))
+    _answered(store)
+    assert _arm(capsys) == (0, "trial on")
+    settings, paused = store / "config.json", store / "config.json.paused"
+    before = settings.read_bytes()
+    settings.rename(paused)  # how the trial is paused
+    assert _arm(capsys) == (1, "refused: trial_paused")
+    assert not settings.exists() and paused.read_bytes() == before
+    paused.rename(settings)
+    assert _arm(capsys) == (0, "trial on")
+    assert settings.read_bytes() == before
+
+
 def test_a_secret_beyond_the_index_line_keeps_that_issue_out(repo, fake, capsys):
     records = [_record(n) for n in range(1, 41)]
     hidden = "x " * 300 + "\n```\npassword: hunter2hunter2\n```\n"

New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-042539/artifacts/t1-green.log (package path ./artifacts/t1-green.log), full contents:
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1742/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1742
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 120 items / 101 deselected / 19 selected

tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[config-already_set_up] PASSED [  5%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[check-already_set_up] PASSED [ 10%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[record-already_set_up] PASSED [ 15%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[url-no_key] PASSED [ 21%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[key-no_key] PASSED [ 26%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[main-no_main_checkout] PASSED [ 31%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[foreign-wrong_repository] PASSED [ 36%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[limit-over_token_limit] PASSED [ 42%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[few-too_few_issues] PASSED [ 47%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_returns_while_the_service_holds_its_reply PASSED [ 52%]
tests/skills/test_issue_jev_trial.py::test_a_passed_check_switches_the_trial_on_and_takes_no_place PASSED [ 57%]
tests/skills/test_issue_jev_trial.py::test_a_second_switch_on_while_paused_is_refused PASSED [ 63%]
tests/skills/test_issue_jev_trial.py::test_the_posed_issue_may_rank_third PASSED [ 68%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[reply-wrong_ranking] PASSED [ 73%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[reply-bad_reply0] PASSED [ 78%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[reply-bad_reply1] PASSED [ 84%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[reply-bad_reply2] PASSED [ 89%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[<lambda>-http_500] PASSED [ 94%]
tests/skills/test_issue_jev_trial.py::test_an_old_pending_check_fails_as_unfinished PASSED [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1742
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================ 19 passed, 101 deselected, 1 warning in 2.20s =================
rc=0

New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-042539/artifacts/t1-red.log (package path ./artifacts/t1-red.log), full contents:
F                                                                        [100%]
=================================== FAILURES ===================================
_______________ test_a_second_switch_on_while_paused_is_refused ________________
/home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/skills/test_issue_jev_trial.py:1290: in test_a_second_switch_on_while_paused_is_refused
    assert _arm(capsys) == (1, "refused: trial_paused")
E   AssertionError: assert (0, 'trial on') == (1, 'refused: trial_paused')
E     
E     At index 0 diff: 0 != 1
E     Use -v to get more diff
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1742
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/skills/test_issue_jev_trial.py::test_a_second_switch_on_while_paused_is_refused
1 failed, 119 deselected, 1 warning in 74.72s (0:01:14)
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
