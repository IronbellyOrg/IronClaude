697366af2603a49bf4506258eb75c9ac5d6456e9
Review one task for spec compliance.

Task brief: the whole section `## Task 5` of the plan file /home/coder/workspaces/worktrees/IronClaude/issue-1368/.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-043646/TASK-WF-regenerateSource-20261225-043646.md (read it in full; the AC ids are T5.AC1, T5.AC2, ... in the order of the items under its `Acceptance criteria:` line)
Global constraints: the whole section `## Constraints` of the same plan file /home/coder/workspaces/worktrees/IronClaude/issue-1368/.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-043646/TASK-WF-regenerateSource-20261225-043646.md
Start sha: 697366af2603a49bf4506258eb75c9ac5d6456e9
Diff against the start snapshot: saved in the file /home/coder/workspaces/worktrees/IronClaude/issue-1368/.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-043646/artifacts/diffs/T5-r2-1.diff (read it in full; it is `git diff` of the start snapshot against the reviewed tree 867a7bc09080b48321c5926530800088ea4c4d4a, new files included, for the touched files: src/superclaude/cli/coord_standing/commands.py, tests/cli/test_coordinator_standing_branch.py, tests/cli/test_coordinator_standing_interface_doc.py). The working tree at /home/coder/workspaces/worktrees/IronClaude/issue-1368 holds the reviewed state of those files.
Codegraph context
index_state: fresh
checked_at: 2026-12-25T04:58:38Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1368
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1368
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep of `coordinator_standing_group` and `EXIT_` over src/ and tests/, call sites read): src/superclaude/cli/coord_standing/__init__.py:3 (re-export), src/superclaude/cli/main.py:608-610 (registers the group), tests/cli/test_coordinator_standing_contract.py:335-337, tests/cli/test_coordinator_standing_commands.py:62, tests/cli/test_coordinator_standing_owned.py:174. None needs a change for one added command and one added exit-code constant. The affected-files run of this task is saved in ./artifacts/logs/t5-check.log of the package.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/cli/test_coordinator_standing_branch.py b/tests/cli/test_coordinator_standing_branch.py
index 4296462e0..737ac2d24 100644
--- a/tests/cli/test_coordinator_standing_branch.py
+++ b/tests/cli/test_coordinator_standing_branch.py
@@ -734,6 +734,7 @@ def test_branch_update_needs_a_target_and_an_existing_engine_root(
     repos, setup, tmp_path
 ):
     base = ["branch-update", "--worktree-path", str(repos.clone)]
+    base += ["--state-home", str(setup.state_home), "--ledger", str(setup.ledger)]
     no_target = run_command(*base, "--engine-root", str(setup.engine_root))
     assert no_target.exit_code == 2 and "--target" in no_target.output
     no_root = run_command(*base, "--target", "master")

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/cli/test_coordinator_standing_branch.py:736 anchor="each passing `--state-home` and `--ledger` under `tmp_path` and an `--engine-root` folder there" chk=n,n,n,y family=test-lock-locations fix=add "--state-home", str(setup.state_home), "--ledger", str(setup.ledger) to the `base` list of test_branch_update_needs_a_target_and_an_existing_engine_root covers="each passing `--state-home` and `--ledger` under `tmp_path`" first=A1 origin=new: the four usage-error runs of this test (lines 737, 739, 741, 745) pass neither --state-home nor --ledger, against the task's "each passing" wording. No real state is touched: three runs stop in click's option parsing, and the refused target "a b" raises at src/superclaude/cli/coord_standing/branch.py:100-101 before any lock is taken (locks start at :336). The breach is of wording only. Parent read-back: the anchor text is at line 136 of the plan file, inside Task 5.
Saved-probe re-check hit locations (may be empty): tests/cli/test_coordinator_standing_branch.py:677 tests/cli/test_coordinator_standing_branch.py:738 tests/cli/test_coordinator_standing_branch.py:740 tests/cli/test_coordinator_standing_branch.py:742 tests/cli/test_coordinator_standing_branch.py:746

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
