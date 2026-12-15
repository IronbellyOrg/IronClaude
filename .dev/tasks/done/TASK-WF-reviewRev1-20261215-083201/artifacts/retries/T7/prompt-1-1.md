594bfcf1086fa1cce04ddf19da2b23b11326cc6c
Review one task for spec compliance.

Task brief: ## Task 7: Pin the branch-name pattern to the pre-push hook's copy

Depends on: Task 6

Covers review finding CR-09 (see ./source.md section 7 row CR-09; section 8 item 9).

In `tests/identity/test_roles_file.py` add a test that the pattern `BRANCH_NAME.pattern` of `src/superclaude/cli/branch_roles.py` equals the value of `L2_RE_BR` in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` and in its plugin copy `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`. Read the value through one small helper in the test file that takes the hook text, so a second test can hand it a copy whose pattern is changed and assert the comparison then fails. Do not merge the three loaders of `apply_org_rulesets` (`scripts/staging_parity.py`, `tests/identity/test_github_files_and_floors.py`, `tests/org_rulesets/conftest.py`): the review calls that optional and the recorded choice is to leave them.

Acceptance criteria (ids in source order):
T7.AC1: Both new tests are preservation cases (the real files agree today, so they pass before and after any change); the changed-copy test is the proof that the comparison can fail.
T7.AC2: No file outside `tests/identity/test_roles_file.py` changes in this task.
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
Start sha: 594bfcf1086fa1cce04ddf19da2b23b11326cc6c
Diff against the start snapshot: diff --git a/tests/identity/test_roles_file.py b/tests/identity/test_roles_file.py
index 6c319f332..3c8910946 100644
--- a/tests/identity/test_roles_file.py
+++ b/tests/identity/test_roles_file.py
@@ -126,3 +126,30 @@ def test_unbalanced_or_spaced_quote_is_rejected(tmp_path, value):
     _write(tmp_path, f"[roles]\n\tdevelopment = {value}\n")
     with pytest.raises(ValueError, match="plain branch name"):
         roles(tmp_path)
+
+
+# The pre-push hook keeps its own copy of the branch-name pattern (issue 1388, CR-09): the pattern of
+# branch_roles.py must equal it in the source hook and in its plugin copy.
+_HOOK_PATHS = (
+    "src/superclaude/hooks/scripts/launch-level-pre-push.sh",
+    "plugins/superclaude/hooks/scripts/launch-level-pre-push.sh",
+)
+
+
+def _hook_pattern(hook_text):
+    """The value of L2_RE_BR in the text of a pre-push hook."""
+    line = next(ln for ln in hook_text.splitlines() if ln.startswith("L2_RE_BR="))
+    return line.split("=", 1)[1].strip().strip("'")
+
+
+@pytest.mark.parametrize("hook", _HOOK_PATHS)
+def test_the_hook_pattern_equals_the_roles_reader_pattern(hook):
+    text = (_REPO / hook).read_text(encoding="utf-8")
+    assert _hook_pattern(text) == BRANCH_NAME.pattern
+
+
+def test_a_hook_copy_with_a_changed_pattern_does_not_match():
+    text = (_REPO / _HOOK_PATHS[0]).read_text(encoding="utf-8")
+    changed = text.replace("{0,254}", "{0,63}", 1)
+    assert changed != text
+    assert _hook_pattern(changed) != BRANCH_NAME.pattern

--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t7-after.log
tests/identity/test_roles_file.py ..................................     [100%]

============================= 34 passed in 10.18s ==============================

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: tests only, no product symbol changed. The diff touches only tests/identity/test_roles_file.py (git status shows no other file changed by this task).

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
