a47fe326151f97caa10c9d149600702fcdf57527
Review one task for spec compliance.

Task brief: ## Task 10: Add the missing words to the command's Will Not line, test first

Depends on: Task 9

Covers review findings CR-11 and CR-13 (see ./source.md section 7 rows CR-11 and CR-13).

First add the command pins in `tests/pr_submit/test_static_grep.py` (find how that file reads command files such as `src/superclaude/commands/auggie-review.md` and read `src/superclaude/commands/pr-submit.md` the same way). Both are defect cases: the command's Will Not line for `--frozen-head` contains `merge the base into the PR head`, and the same line contains `the local checkout may be rebased at level 0; the pull request head is not`. Run them against the unmodified command and save the output as `./artifacts/t10-before.log`.

Then in `src/superclaude/commands/pr-submit.md` edit that Will Not line (the line that lists edit, commit, push, reply, resolve, re-trigger and draft changes) to add `merge the base into the PR head` and the rebase sentence.

Acceptance criteria (ids in source order):
T10.AC1: The two pins fail before the edit and pass after it, with both runs saved under `./artifacts/`.
T10.AC2: The whole `tests/pr_submit` folder passes after this task.
T10.AC3: The command holds no protocol logic added by this task (the thin-command rule of the developer guide): it carries two clauses, not a rule.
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
Start sha: a47fe326151f97caa10c9d149600702fcdf57527
Diff against the start snapshot: diff --git a/src/superclaude/commands/pr-submit.md b/src/superclaude/commands/pr-submit.md
index 56f45e7f9..1087a6bbc 100644
--- a/src/superclaude/commands/pr-submit.md
+++ b/src/superclaude/commands/pr-submit.md
@@ -124,7 +124,7 @@ Do NOT attempt to execute the monitor using only this command file. The determin
 
 **Will:** open the PR on the resolved origin repo with `--repo <owner/repo>` pinned on every `gh` call (the pin is computed from origin, never bare); arm an in-session monitor at L1+ that handles the Augment and Codex reviews the same way (one poll snapshot, merged results, one fix commit per cycle, reply to and resolve every remediated, verified thread of either reviewer, one re-trigger comment per present reviewer); verify before remediating; respect the ordinal ceiling; after a clean review or `terminal_augment_no_response`, wait on PR checks (silence is wait-only, never claimed as `terminal_clean` for the review).
 
-**Will Not:** run headless / imply a daemon; push to an upstream parent remote or to the repo's default/protected branch; force-push; push any commit besides the cycle's one fix commit (it halts with `push_range_mismatch` instead, so unreviewed local commits are never published), except a conflict cycle's one merge commit, whose parents must be exactly the PR head and the recorded base tip (`merge_parent_ok`); rebase a published PR head (at L1+ the create path no longer rebases); emit `--depth quick --fix`; apply edits at L1 or push/reply at L2. With `--frozen-head`, never edit, commit, push, reply, resolve, re-trigger a reviewer or toggle draft state, at any `--monitor` value. A run with `--worktree` never runs a git, make or uv command in any other folder.
+**Will Not:** run headless / imply a daemon; push to an upstream parent remote or to the repo's default/protected branch; force-push; push any commit besides the cycle's one fix commit (it halts with `push_range_mismatch` instead, so unreviewed local commits are never published), except a conflict cycle's one merge commit, whose parents must be exactly the PR head and the recorded base tip (`merge_parent_ok`); rebase a published PR head (at L1+ the create path no longer rebases); emit `--depth quick --fix`; apply edits at L1 or push/reply at L2. With `--frozen-head`, never edit, commit, push, reply, resolve, re-trigger a reviewer, toggle draft state or merge the base into the PR head, at any `--monitor` value (the local checkout may be rebased at level 0; the pull request head is not). A run with `--worktree` never runs a git, make or uv command in any other folder.
 
 ## Related Commands
 
diff --git a/tests/pr_submit/test_static_grep.py b/tests/pr_submit/test_static_grep.py
index 89d442347..ab81ee633 100644
--- a/tests/pr_submit/test_static_grep.py
+++ b/tests/pr_submit/test_static_grep.py
@@ -1005,6 +1005,25 @@ def test_the_frozen_bullet_names_the_conflict_skip_and_no_design_item_id():
     assert "item PS-1b of the design" not in bullet
 
 
+def _command_frozen_will_not():
+    command = (REPO_ROOT / "src/superclaude/commands/pr-submit.md").read_text(
+        encoding="utf-8"
+    )
+    will_not = next(ln for ln in command.splitlines() if ln.startswith("**Will Not:**"))
+    return will_not[will_not.index("With `--frozen-head`") :]
+
+
+def test_the_command_will_not_line_names_the_base_merge():
+    assert "merge the base into the PR head" in _command_frozen_will_not()
+
+
+def test_the_command_will_not_line_says_the_checkout_may_be_rebased_at_level_0():
+    assert (
+        "the local checkout may be rebased at level 0; the pull request head is not"
+        in _command_frozen_will_not()
+    )
+
+
 def test_the_frozen_will_not_line_says_the_checkout_may_be_rebased_at_level_0():
     line = _skill_line("- With `--frozen-head`, at any `--monitor` value")
     assert (

--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t10-before.log
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.3.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.3.0
collected 37 items

tests/pr_submit/test_static_grep.py ..................................FF [ 97%]
.                                                                        [100%]

=================================== FAILURES ===================================
E   AssertionError: assert 'merge the base into the PR head' in 'With `--frozen-head`, never edit, commit, push, reply, resolve, re-trigger a reviewer or toggle draft state, at any `--monitor` value. A run with `--worktree` never runs a git, make or uv command in any other folder.'
     +  where 'With `--frozen-head`, never edit, commit, push, reply, resolve, re-trigger a reviewer or toggle draft state, at any `--monitor` value. A run with `--worktree` never runs a git, make or uv command in any other folder.' = _command_frozen_will_not()
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_static_grep.py:1017: AssertionError: assert 'merge the base into the PR head' in 'With `--frozen-head`, never edit, commit, push, reply, resolve, re-trigger a reviewer or toggle draft state, at any `--monitor` value. A run with `--worktree` never runs a git, make or uv command in any other folder.'
E   AssertionError: assert 'the local checkout may be rebased at level 0; the pull request head is not' in 'With `--frozen-head`, never edit, commit, push, reply, resolve, re-trigger a reviewer or toggle draft state, at any `--monitor` value. A run with `--worktree` never runs a git, make or uv command in any other folder.'
     +  where 'With `--frozen-head`, never edit, commit, push, reply, resolve, re-trigger a reviewer or toggle draft state, at any `--monitor` value. A run with `--worktree` never runs a git, make or uv command in any other folder.' = _command_frozen_will_not()
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_static_grep.py:1021: AssertionError: assert 'the local checkout may be rebased at level 0; the pull request head is not' in 'With `--frozen-head`, never edit, commit, push, reply, resolve, re-trigger a reviewer or toggle draft state, at any `--monitor` value. A run with `--worktree` never runs a git, make or uv command in any other folder.'
=========================== short test summary info ============================
FAILED tests/pr_submit/test_static_grep.py::test_the_command_will_not_line_names_the_base_merge
FAILED tests/pr_submit/test_static_grep.py::test_the_command_will_not_line_says_the_checkout_may_be_rebased_at_level_0
========================= 2 failed, 35 passed in 0.69s =========================


--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t10-after.log
........................................................................ [ 98%]
............................................                             [100%]

================= 4101 passed, 26 skipped in 77.08s (0:01:17) ==================

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep floor): text-only task. Tests reading src/superclaude/commands/pr-submit.md: tests/pr_submit/test_static_grep.py (the two new pins and the older command-names-the-flag pin), tests/skills/test_worker_contract.py (write-verb audit over src/superclaude/commands; the new clause carries no git or gh token). t10-after.log is the run of tests/pr_submit and tests/skills/test_worker_contract.py: 4101 passed, 26 skipped. The command edit adds two clauses to one existing sentence of the Will Not line and no section or rule.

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
