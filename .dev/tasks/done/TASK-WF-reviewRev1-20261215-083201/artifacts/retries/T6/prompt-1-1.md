73404b484e36094d62851f28a24eb41e09613802
Review one task for spec compliance.

Task brief: ## Task 6: Add the stale and missing installed-hook cases to the parity tests

Depends on: Task 5

Covers review finding CR-08 (see ./source.md section 7 row CR-08; section 8 item 4).

The `hooks_dir` fixture in `tests/identity/conftest.py` always copies the current source hooks, so `installed_hooks` in `scripts/staging_parity.py` is never tested on a bad folder. In `tests/identity/test_staging_parity.py` add cases that change the `hooks_dir` folder before calling `run_parity(*_FULL)`: a hook file removed (Python `Path.unlink` on the copy inside the temporary folder) expecting `installed-hooks` `FAIL` and the message naming that file; a version stamp lowered to an older number (the stamp line matches `# launch-level-guard-version: <n>` or `# launch-level-pre-push-version: <n>`, see `_STAMP`) expecting `FAIL` with both stamps in the message; and a line tagged `identity-floor` with the staging branch name removed expecting `FAIL` with `an identity-floor line lacks staging`. The healthy case stays as it is.

Acceptance criteria (ids in source order):
T6.AC1: All three new cases are preservation cases: they pass against the current script, because they test behaviour that exists. Their own proof that they can fail: each one fails when the matching check in `installed_hooks` is temporarily weakened; the weakened-run output is saved as `./artifacts/t6-mutation.log` and the script itself is left unchanged.
T6.AC2: `tests/identity/conftest.py` fixtures other than test-local edits are unchanged, and every other test in the file still passes.
Global constraints: ## Constraints
- Add no size, line-count or file-count limit anywhere: no new test, constant or sentence that caps a skill, command, reference, plan or diff. Existing assertions and guidance of that kind are for issue 1379 and pull request 1381 to remove or keep; this plan edits none of them and does not remove the developer guide's real size guidance (group C of the review's section 6). Judge the pr-submit skill against the practice of the eight top skills (issue, brainstorm, workflow, implement, pr-submit, post-release, troubleshoot, reflect) and the developer guide checklist, not against figures.
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and confirm with `make verify-sync`. Stage no path of the project's `.claude` mirror except `.claude/settings.json`. Do not edit `CLAUDE.md` (guard tests tied to issue 769 refuse it); any patch it needs goes under `./artifacts/` and is listed in the pull request body as waiting for the issue 769 owner.
- Use `uv run` for every Python and test command. Use no `rm` command: scratch folders come from `mktemp -d` and stay; a test may remove its own temporary files with Python code inside `tmp_path`.
- Shared files (`tests/skills/test_worker_contract.py`, `src/superclaude/core/HOW-WE-WORK.md`, `CHANGELOG.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`) are edited by other workers at the same time: keep every addition on a conflict and merge `origin/integration` before each push.
- Phases 1, 2 and 5 touch the runbook, the parity script, their tests and the disposition records. Phases 3 and 4 touch the pr-submit skill, command, references, user guides and `tests/pr_submit`. The two groups share no file, so they may go out as separate pull requests, each cut from `origin/integration` and never stacked on another pull request's branch, each opened through `/sc:pr-submit --monitor 3`. Nothing is merged. The only writes to GitHub that the tasks make themselves are the one issue filed in Task 14 and the one comment posted in Task 15; every other GitHub write goes through the pull requests.
- Create nothing on GitHub for OI-1: the staging branch, its ruleset, the hook install, the vendor bot settings and the parity run are owner-run admin work and stay OWNER-GATED. Issue 1268 stays open and no text says staging is ready.
- Owner choices taken without asking, on the authority of the launch prompt of issue 1388 and rule 4 of the brief (take the review's recommendation, or the safer option, and record it with what flipping it would change): they are recorded under "Answered by the builder" in `.dev/issues/1388/progress.md`. CR-02 records the freeze by reusing the existing `run_started` event (a lost flag fails open to level 3, so recording is the safer option); CR-03 gives the fallback review the level `L1+` and a frozen run passes `--no-remediation-offer`; CR-04 appends one clause to the Wave 4 bullet and leaves the plan gate line and its registry key alone; CR-05 rejects an empty reference instead of picking another merged pull request; CR-09 adds the pattern test and leaves the three loaders as they are.
- Tests are split by what they guard. A defect case guards a behaviour that is wrong today: it fails before the change and passes after it. A preservation case guards a behaviour that already works and must keep working: it passes before and after the change. Each task that adds tests names its preservation cases in its acceptance criteria and saves the run taken before the fix as `./artifacts/t<N>-before.log` (N is the task number; the log shows the defect cases failing and the preservation cases passing); the fix saves the passing run as `./artifacts/t<N>-after.log`. A task whose tests are all preservation cases says so and gives its own proof that the tests can fail.
- The final whole-plan checks belong to the executor: the full repository suite, lint (`make lint`), the format check and `make verify-sync`, with the actual command output saved under `./artifacts/`. They also include a search of `./artifacts/` and of the pull request body text written at the pull request step, which must find no sentence that calls the reference-model tests a live run (P1).
Start sha: 73404b484e36094d62851f28a24eb41e09613802
Diff against the start snapshot: diff --git a/tests/identity/test_staging_parity.py b/tests/identity/test_staging_parity.py
index 39e4e59f5..046bed577 100644
--- a/tests/identity/test_staging_parity.py
+++ b/tests/identity/test_staging_parity.py
@@ -329,3 +329,45 @@ def test_ci_checks_an_empty_proof_set_fails(run_parity, tests_jobs):
 def test_ci_checks_unreadable_job_answers_are_never_a_pass(run_parity):
     _, statuses, _ = run_parity(*_FULL, overrides={"/jobs": (500, None)})
     assert statuses["ci-checks"] != "PASS"
+
+
+# installed-hooks on a bad folder (issue 1388, CR-08): the hooks_dir fixture copies the current source hooks, so
+# each case spoils the copy before the run. These cases test behaviour the script already has.
+def _installed_hooks_line(lines):
+    return next(ln for ln in lines if " installed-hooks:" in ln)
+
+
+def test_installed_hooks_a_removed_hook_file_fails_and_is_named(run_parity, hooks_dir):
+    (hooks_dir / "launch-level-guard.sh").unlink()
+    _, statuses, lines = run_parity(*_FULL)
+    assert statuses["installed-hooks"] == "FAIL"
+    assert "launch-level-guard.sh" in _installed_hooks_line(lines)
+
+
+def test_installed_hooks_a_lowered_version_stamp_fails_with_both_stamps(
+    run_parity, hooks_dir
+):
+    path = hooks_dir / "launch-level-pre-push.sh"
+    text = path.read_text(encoding="utf-8")
+    stamp = next(
+        ln for ln in text.splitlines() if "launch-level-pre-push-version:" in ln
+    )
+    version = int(stamp.rsplit(":", 1)[1])
+    lowered = f"# launch-level-pre-push-version: {version - 1}"
+    path.write_text(text.replace(stamp, lowered, 1), encoding="utf-8")
+    _, statuses, lines = run_parity(*_FULL)
+    assert statuses["installed-hooks"] == "FAIL"
+    line = _installed_hooks_line(lines)
+    assert lowered in line and stamp in line
+
+
+def test_installed_hooks_a_floor_line_without_staging_fails(run_parity, hooks_dir):
+    path = hooks_dir / "launch-level-guard.sh"
+    spoiled = [
+        ln.replace("staging", "stage") if "identity-floor" in ln else ln
+        for ln in path.read_text(encoding="utf-8").splitlines()
+    ]
+    path.write_text("\n".join(spoiled) + "\n", encoding="utf-8")
+    _, statuses, lines = run_parity(*_FULL)
+    assert statuses["installed-hooks"] == "FAIL"
+    assert "an identity-floor line lacks staging" in _installed_hooks_line(lines)

--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t6-mutation.log
MUTATION: a missing installed hook file counts as fine
TEST: test_installed_hooks_a_removed_hook_file_fails_and_is_named
SCRATCH: /tmp/impl-1388/mut/mut.j_pbrngv
      - FAIL
      + PASS
/tmp/impl-1388/mut/mut.j_pbrngv/tests/identity/test_staging_parity.py:343: AssertionError: assert 'PASS' == 'FAIL'
=========================== short test summary info ============================
FAILED ../../../../../../tmp/impl-1388/mut/mut.j_pbrngv/tests/identity/test_staging_parity.py::test_installed_hooks_a_removed_hook_file_fails_and_is_named
1 failed, 39 deselected in 1.27s
CAUGHT: yes

MUTATION: the version stamp comparison is dropped
TEST: test_installed_hooks_a_lowered_version_stamp_fails_with_both_stamps
SCRATCH: /tmp/impl-1388/mut/mut.xm78wr0f
      - FAIL
      + PASS
/tmp/impl-1388/mut/mut.xm78wr0f/tests/identity/test_staging_parity.py:359: AssertionError: assert 'PASS' == 'FAIL'
=========================== short test summary info ============================
FAILED ../../../../../../tmp/impl-1388/mut/mut.xm78wr0f/tests/identity/test_staging_parity.py::test_installed_hooks_a_lowered_version_stamp_fails_with_both_stamps
1 failed, 39 deselected in 1.27s
CAUGHT: yes

MUTATION: the identity-floor check is dropped
TEST: test_installed_hooks_a_floor_line_without_staging_fails
SCRATCH: /tmp/impl-1388/mut/mut.x0806s2u
      - FAIL
      + PASS
/tmp/impl-1388/mut/mut.x0806s2u/tests/identity/test_staging_parity.py:372: AssertionError: assert 'PASS' == 'FAIL'
=========================== short test summary info ============================
FAILED ../../../../../../tmp/impl-1388/mut/mut.x0806s2u/tests/identity/test_staging_parity.py::test_installed_hooks_a_floor_line_without_staging_fails
1 failed, 39 deselected in 1.31s
CAUGHT: yes

caught 3 of 3


--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t6-after.log

============================== 89 passed in 9.72s ==============================

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: no symbol of product code changed in this task (tests only). The mutation proof ran on scratch copies of scripts/staging_parity.py under /tmp/impl-1388/mut/ (never in the repository); sha256 of scripts/staging_parity.py before and after the mutation run is identical (script-sha check printed OK).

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
