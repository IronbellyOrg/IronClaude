f04596533a1d2f8e9785cce16060a8a14d743676
Review one task for spec compliance.

Task brief: T2 (AC ids T2.AC1.. in the order of the bullets under 'Acceptance criteria:')

## Task 2: Treat an empty `--draft` value as a refused first call (fault 5)

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `_arm` (line 1101): today `if args.draft` sends an empty `--draft ""` value to `read_check`, the second call, which can switch the trial on. Decide by whether the option was given (`args.draft is not None`): an option given with an empty or whitespace-only value prints `refused: no_draft`, exits 1, and calls neither `begin_check` nor `read_check`.

Add a test in `tests/skills/test_issue_jev_trial.py` near `_arm` (line 1191) that puts a passed `check.json` in the trial folder (as `test_an_old_pending_check_fails_as_unfinished` at line 1350 writes one by hand), runs `jev.main(["arm", "--draft", ""])`, and checks the output and the folder.

Acceptance criteria:
- `arm --draft ""` prints `refused: no_draft`, exits 1 and leaves the trial folder unchanged: with a passed check on disk no `config.json` appears.
- `arm` with no `--draft` option and `arm --draft <folder>` behave as before: every existing `arm` test passes unchanged.
- The new test fails before the change and passes after; runs saved as `./artifacts/t2-red.log` and `./artifacts/t2-green.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110
Global constraints: - Trial state: the Jev trial of issue 1728 is NOT switched on (it waits for the owner; coordinator direction of 2026-12-25, and the accuracy check found no trial folder). This fix therefore lands before the trial starts and changes no behaviour partway through its 20 filings.
- Never run the `arm`, `start`, `send` or `report` command of the script against the real trial folder (`.dev/issues/1728/jev-trial/` of the main checkout), and make no call to the Jev service. Tests use pytest temporary folders and the local stand-in server that the test file already has (`Fake`, fixture `fake`).
- Only two files change: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` and `tests/skills/test_issue_jev_trial.py`. The script stays standard library only. `TARGET = 20` is not changed (`tests/skills/test_decide_pipeline_suite.py` pins it).
- Every fault gets a failing-first test: write the test, see it fail on the unchanged script, then fix. Two faults (the cut-off reply of Task 6 and the repeated position number of Task 3) were confirmed by reading only, so their failing run is the first proof that they exist; save each failing run and each passing run under `./artifacts/`.
- No fault is recorded as accepted: all eight are fixed. The one stated limit is in Task 6.
- Never write a real secret or key value into a test, a comment or a report; tests use the placeholder key the test file already uses.
- The machine is busy: while building, run only `uv run pytest tests/skills/test_issue_jev_trial.py`. Use `uv` for every Python command.
- Fix the root cause once in the shared function; keep the existing error handling and the existing status words that other tests pin.
Start sha: f04596533a1d2f8e9785cce16060a8a14d743676
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
index ef2397b09..3964a5105 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
@@ -1108,7 +1108,12 @@ def read_check() -> str:
 
 def _arm(args) -> int:
     try:
-        line = begin_check(Path(args.draft)) if args.draft else read_check()
+        if args.draft is None:
+            line = read_check()
+        elif args.draft.strip():
+            line = begin_check(Path(args.draft))
+        else:  # an option given empty is a broken first call, never the second
+            line = "refused: no_draft"
     except Exception as error:  # the message could quote a file or a reply
         line = f"refused: error_{type(error).__name__}"
     print(line)
diff --git a/tests/skills/test_issue_jev_trial.py b/tests/skills/test_issue_jev_trial.py
index 2d72ba2b9..a0afff051 100644
--- a/tests/skills/test_issue_jev_trial.py
+++ b/tests/skills/test_issue_jev_trial.py
@@ -1203,6 +1203,19 @@ def _answered(store):
     pytest.fail("the check was never answered")
 
 
+def test_an_empty_draft_value_is_a_refused_first_call(repo, capsys, monkeypatch):
+    store = jev.store_dir()
+    store.mkdir(parents=True)
+    jev.write_json(store / "check.json", {"status": "passed", "started": time.time()})
+    monkeypatch.setattr(jev, "launch", lambda job: pytest.fail("sent"))
+    before = _snapshot(store)
+    for value in ("", "  "):
+        capsys.readouterr()
+        assert jev.main(["arm", "--draft", value]) == 1
+        assert capsys.readouterr().out == "refused: no_draft\n"
+    assert _snapshot(store) == before  # the passed check switched nothing on
+
+
 @pytest.mark.parametrize(
     ("break_it", "reason"),
     [

New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-042539/artifacts/t2-green.log (package path ./artifacts/t2-green.log), full contents:
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1742/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1742
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 121 items / 97 deselected / 24 selected

tests/skills/test_issue_jev_trial.py::test_every_worktree_shares_the_main_checkout_folder PASSED [  4%]
tests/skills/test_issue_jev_trial.py::test_no_folder_without_a_main_checkout PASSED [  8%]
tests/skills/test_issue_jev_trial.py::test_only_a_check_with_joined_rulings_counts PASSED [ 12%]
tests/skills/test_issue_jev_trial.py::test_the_switch_on_check_result_goes_to_check_json PASSED [ 16%]
tests/skills/test_issue_jev_trial.py::test_today_reads_the_figures_of_a_checked_draft PASSED [ 20%]
tests/skills/test_issue_jev_trial.py::test_an_empty_draft_value_is_a_refused_first_call PASSED [ 25%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[config-already_set_up] PASSED [ 29%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[check-already_set_up] PASSED [ 33%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[record-already_set_up] PASSED [ 37%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[url-no_key] PASSED [ 41%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[key-no_key] PASSED [ 45%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[main-no_main_checkout] PASSED [ 50%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[foreign-wrong_repository] PASSED [ 54%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[limit-over_token_limit] PASSED [ 58%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_refuses_and_sends_nothing[few-too_few_issues] PASSED [ 62%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_returns_while_the_service_holds_its_reply PASSED [ 66%]
tests/skills/test_issue_jev_trial.py::test_a_passed_check_switches_the_trial_on_and_takes_no_place PASSED [ 70%]
tests/skills/test_issue_jev_trial.py::test_a_second_switch_on_while_paused_is_refused PASSED [ 75%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[reply-wrong_ranking] PASSED [ 79%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[reply-bad_reply0] PASSED [ 83%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[reply-bad_reply1] PASSED [ 87%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[reply-bad_reply2] PASSED [ 91%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[<lambda>-http_500] PASSED [ 95%]
tests/skills/test_issue_jev_trial.py::test_an_old_pending_check_fails_as_unfinished PASSED [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1742
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================= 24 passed, 97 deselected, 1 warning in 2.18s =================
rc=0

New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-042539/artifacts/t2-red.log (package path ./artifacts/t2-red.log), full contents:
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1742/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1742
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 121 items / 120 deselected / 1 selected

tests/skills/test_issue_jev_trial.py::test_an_empty_draft_value_is_a_refused_first_call FAILED [100%]

=================================== FAILURES ===================================
______________ test_an_empty_draft_value_is_a_refused_first_call _______________
/home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/skills/test_issue_jev_trial.py:1214: in test_an_empty_draft_value_is_a_refused_first_call
    assert jev.main(["arm", "--draft", value]) == 1
E   AssertionError: assert 0 == 1
E    +  where 0 = <function main at 0x71dbd207f2e0>(['arm', '--draft', ''])
E    +    where <function main at 0x71dbd207f2e0> = jev.main
----------------------------- Captured stdout call -----------------------------
trial on
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1742
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/skills/test_issue_jev_trial.py::test_an_empty_draft_value_is_a_refused_first_call
================= 1 failed, 120 deselected, 1 warning in 0.74s =================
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
