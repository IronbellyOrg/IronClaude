405d891919fb47d49f0bb36ba879b23199661055
Review one task for spec compliance.

Task brief: 
T13: Document that `archive` never evaluates idle floor and pinning, with a guide test (item 12)
Edit `docs/user-guide/commands.md`: the `--as <label>` row of the options table (currently line 661, ends "`retire --as` keeps the idle floor and the pinning keeps. A worktree holding a nested checkout ...") and the eight-rules paragraph (currently line 664, ends "For `retire --as` the other rules apply as written."); find both by their text, the line numbers moved after commit 94f406cbd. Insert the corrected sentence S, which carries Low finding two, once right after "`retire --as` keeps the idle floor and the pinning keeps." in the row, and once right after "For `retire --as` the other rules apply as written." in the paragraph: S = "`archive` stops only for rules 1 to 5; under `--as` it also stops for a process inside the worktree or a failed process scan; the idle floor and pinning never block a save." S matches `scripts/worktree_cleanup.py` (`archive` stops when `d.rule < 6` at 4826; under `--as` it stops on a failed process scan at 4833-4839 and on a process inside at 4840-4848). The shared rules block `RULES_UNDER_AS` must stay verbatim and the command file `src/superclaude/commands/worktrees.md` is not edited. Add `test_guide_distinguishes_archive_save_from_retire_idle_and_pinning` to `tests/commands/test_worktrees_command.py`: read the guide section like `test_the_rule_changes_under_as_are_one_shared_block_in_both_surfaces` (164-168), assert `section.count(S) == 2` and `RULES_UNDER_AS in section`, and assert the script text holds `in use: the process scan failed` and `d.rule is not None and d.rule < 6`, so the sentence cannot drift from the code.

Acceptance criteria:
T13.AC1: The new test fails on the parent commit (S is absent) and passes after (`./artifacts/t13-red.log`); `test_the_rule_changes_under_as_are_one_shared_block_in_both_surfaces` and `test_the_shared_block_matches_the_script` pass unchanged.
T13.AC2: The sentence names the failed process scan, so it is accurate for the case Low finding two raised, and it is present exactly twice in the guide's `/sc:worktrees` section.
T13.AC3: `uv run pytest tests/worktree_cleanup tests/commands`, `uv run ruff check` and `uv run ruff format --check src/ tests/` pass for the whole change.
Global constraints: 
## Constraints

- Scope: `scripts/worktree_cleanup.py` (save step only), `tests/worktree_cleanup/`, one test in `tests/commands/test_worktrees_command.py`, and two sentences of `docs/user-guide/commands.md`. Nothing else changes.
- MR in the tasks below means `.dev/brainstorms/20261204-091840-worktree-archive-secret-leak-gaps/merged-requirements.md`, the normative requirements the source design points at. It holds the exact regexes, probe table, tree-parser contract, reason strings, test names and test-list edits. "Design" means `./source.md`. Line numbers in `scripts/worktree_cleanup.py` and in the test files were read at commit 94f406cbd and still hold at the time of writing; re-read each range before editing it.
- The two Low findings of review 1206 (Augment on MR) are part of this plan and take precedence over MR where they differ. Finding one: the documentation-host exemption of MR section 4 allows at most nine labels before `.test`, `.example`, `.invalid` or `.localhost`, so a valid name such as `a.b.c.d.e.f.g.h.i.j.test` is refused; Task 5 widens the bound. Finding two: MR's sentence S for item 12 omits that `archive --as` also stops when the process scan fails; Task 13 uses the corrected sentence. The same review's High finding (the cut-tail pattern anchored at the start of the tail) was checked and does not reproduce, because the pattern has no start anchor and is applied with `search`; no task changes it.
- No `--force`, no `git branch -D`, no new file deletion in production code. Test fixtures act only inside their own temporary repositories.
- Every refusal reason names a path, a patch, a folder, a tree-entry part or an index part, never matched text.
- Each task lands as its own commit in task order. An extraction task is behaviour-preserving: every existing test passes unchanged. Each fix task holds its tests, and each of its red tests is run against the parent commit and observed failing before the fix is kept; the evidence goes to `./artifacts/` as the task says.
- Gates that every task must leave green: `uv run pytest tests/worktree_cleanup tests/commands`, `uv run ruff check`, `uv run ruff format --check src/ tests/`.
- One new git read shape (`ls-files -z --cached`, nested folders only) and one changed tail (`--root` on `_LOCAL_PATHS_TAIL`); no other git command or shape is added.
- Items 8, 10 and 11 of issue 1168 are closed as accepted with the one-line reasons of MR section 10 and change no code or test: a quoted non-ASCII staged binary path still refuses and names the path (Task 7 extends the same refusal to unstaged changes), a save with only local commits writes no paths file and its reader treats a missing file as empty, and an untracked or tracked `.superclaude/.gitignore` stays counted as saved state. Those reasons, the follow-up candidates of MR section 21 and the red-run evidence go into the pull request description; no follow-up issue is filed by this work.
Start sha: 405d891919fb47d49f0bb36ba879b23199661055
Diff against the start snapshot: 
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 438ba36ec..29da72f3f 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -658,10 +658,10 @@ Full option list: `~/.claude/commands/sc/release-split.md`.
 | `retire <worktree>` | Removes one worktree whose work is safe. Run it from outside that worktree. It takes a path or a unique folder name |
 | `prune` | Applies the same decision to every worktree. Without `--apply` it prints the table and writes `prune-<UTC stamp>.md` and `.json` under `--out`; with `--apply` it removes the removable ones |
 | `--apply` | Actually removes (`retire` and `prune`). Without it nothing is removed, closed or cleared |
-| `--as <label>` | `archive` and `retire` only, never `prune` or `list`. The label is one of `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` or `landed-pr<N>`. The reason is typed by a person. `archive --as` is a dry run until `--apply`; with it, it also saves tracked edits as patches and commits on no remote branch as a bundle. A possible secret refuses the save, and an open issue refuses both verbs. A process inside, or a failed process scan, refuses `archive --as` even with an Orca terminal open; `retire --as` treats a process inside as it does without `--as`. `retire --as` keeps the idle floor and the pinning keeps. A worktree holding a nested checkout is saved by `archive --as` but still kept by `retire --as` |
+| `--as <label>` | `archive` and `retire` only, never `prune` or `list`. The label is one of `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` or `landed-pr<N>`. The reason is typed by a person. `archive --as` is a dry run until `--apply`; with it, it also saves tracked edits as patches and commits on no remote branch as a bundle. A possible secret refuses the save, and an open issue refuses both verbs. A process inside, or a failed process scan, refuses `archive --as` even with an Orca terminal open; `retire --as` treats a process inside as it does without `--as`. `retire --as` keeps the idle floor and the pinning keeps. `archive` stops only for rules 1 to 5; under `--as` it also stops for a process inside the worktree or a failed process scan; the idle floor and pinning never block a save. A worktree holding a nested checkout is saved by `archive --as` but still kept by `retire --as` |
 | `--out <dir>` | The folder for the table files and the per-repo lock files. Never inside a worktree. Default `~/.local/state/worktree-cleanup` |
 
-**The eight rules.** A worktree is removed only when all of these hold, and the first one that fails is the reason shown: (1) it is a linked worktree of one of our repos, not the main checkout, not the folder you run in, not locked and not detached; (2) its own pull request is merged, judged from the pull request and not from commit ancestry; (3) nothing was added after that pull request; (4) every issue it relates to is closed; (5) nothing unsaved is in it, which means no changed tracked file, no untracked file outside `.dev/` and no ignored file that is not build output; (6) nothing but its own Orca terminals is using it; (7) it has been idle for the idle floor (7 days) and is not new; (8) it is not pinned in Orca and has no keep file. Anything the command cannot read counts as a reason to keep the worktree. Under `--as <label>` four rules change. Rule 1 no longer keeps a detached worktree when the label is `detached`. Rule 2 is the label: `closed-pr<N>` needs pull request N on this worktree's branch closed without merging, `landed-pr<N>` needs it merged, and the other four labels need no pull request. Rule 3 keeps the worktree only when the commits on no remote branch could not be counted. Rule 5 no longer keeps changed tracked files. For `retire --as` the other rules apply as written.
+**The eight rules.** A worktree is removed only when all of these hold, and the first one that fails is the reason shown: (1) it is a linked worktree of one of our repos, not the main checkout, not the folder you run in, not locked and not detached; (2) its own pull request is merged, judged from the pull request and not from commit ancestry; (3) nothing was added after that pull request; (4) every issue it relates to is closed; (5) nothing unsaved is in it, which means no changed tracked file, no untracked file outside `.dev/` and no ignored file that is not build output; (6) nothing but its own Orca terminals is using it; (7) it has been idle for the idle floor (7 days) and is not new; (8) it is not pinned in Orca and has no keep file. Anything the command cannot read counts as a reason to keep the worktree. Under `--as <label>` four rules change. Rule 1 no longer keeps a detached worktree when the label is `detached`. Rule 2 is the label: `closed-pr<N>` needs pull request N on this worktree's branch closed without merging, `landed-pr<N>` needs it merged, and the other four labels need no pull request. Rule 3 keeps the worktree only when the commits on no remote branch could not be counted. Rule 5 no longer keeps changed tracked files. For `retire --as` the other rules apply as written. `archive` stops only for rules 1 to 5; under `--as` it also stops for a process inside the worktree or a failed process scan; the idle floor and pinning never block a save.
 
 **What a removal does, in order:**
 

diff --git a/tests/commands/test_worktrees_command.py b/tests/commands/test_worktrees_command.py
index 6b27dc57a..3b63ac9c1 100644
--- a/tests/commands/test_worktrees_command.py
+++ b/tests/commands/test_worktrees_command.py
@@ -168,6 +168,25 @@ def test_the_rule_changes_under_as_are_one_shared_block_in_both_surfaces():
     assert RULES_UNDER_AS in section
 
 
+ARCHIVE_SAVE_SENTENCE = (
+    "`archive` stops only for rules 1 to 5; under `--as` it also stops for a process "
+    "inside the worktree or a failed process scan; "
+    "the idle floor and pinning never block a save."
+)
+
+
+def test_guide_distinguishes_archive_save_from_retire_idle_and_pinning():
+    guide = GUIDE.read_text(encoding="utf-8")
+    section = guide.split("### `/sc:worktrees`", 1)[1].split("\n### ", 1)[0]
+    assert (
+        section.count(ARCHIVE_SAVE_SENTENCE) == 2
+    )  # the --as row and the rules paragraph
+    assert RULES_UNDER_AS in section  # the shared block stays verbatim
+    code = SCRIPT.read_text(encoding="utf-8")
+    assert "in use: the process scan failed" in code  # the failed scan stops a save
+    assert "d.rule is not None and d.rule < 6" in code  # rules 1 to 5 stop a save
+
+
 def test_the_shared_block_matches_the_script():
     """The labels and the detached skip that the block describes are in the script."""
     code = SCRIPT.read_text(encoding="utf-8")

=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t13-red.log (full contents, line-numbered) ===
1	
2	=================================== FAILURES ===================================
3	______ test_guide_distinguishes_archive_save_from_retire_idle_and_pinning ______
4	tests/commands/test_worktrees_command.py:181: in test_guide_distinguishes_archive_save_from_retire_idle_and_pinning
5	    assert section.count(ARCHIVE_SAVE_SENTENCE) == 2  # the --as row and the rules paragraph
6	    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
7	E   AssertionError: assert 0 == 2
8	E    +  where 0 = <built-in method count of str object at 0x60a31980d0e0>('`archive` stops only for rules 1 to 5; under `--as` it also stops for a process inside the worktree or a failed process scan; the idle floor and pinning never block a save.')
9	E    +    where <built-in method count of str object at 0x60a31980d0e0> = ' - Remove Merged Worktrees\n\n**When to use:** Git worktrees pile up after their pull requests merge. This command li...orktrees retire issue-687 --apply\n/sc:worktrees prune --out ~/worktree-reports\n```\n\n**MCP servers:** none\n\n---\n'.count
10	=========================== short test summary info ============================
11	FAILED tests/commands/test_worktrees_command.py::test_guide_distinguishes_archive_save_from_retire_idle_and_pinning
12	========================= 1 failed, 19 passed in 0.29s =========================
13	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t13-test.log (full contents, line-numbered) ===
1	tests/commands/test_routing_plugin_parity.py ......                      [ 88%]
2	tests/commands/test_sweep_command.py ................................... [ 90%]
3	........................................................................ [ 95%]
4	..............                                                           [ 96%]
5	tests/commands/test_workflow_command.py .......................          [ 98%]
6	tests/commands/test_worktrees_command.py ....................            [100%]
7	
8	======================= 1391 passed in 68.68s (0:01:08) ========================
9	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t13-lint.log (full contents, line-numbered) ===
1	All checks passed!
2	--- format check src/ tests/
3	unformatted: File would be reformatted
4	   --> src/superclaude/templates/documents/release-spec-template.md:140:18
5	    |
6	139 | ```python
7	    - {{SC_PLACEHOLDER:data_model_code}}
8	140 + {{SC_PLACEHOLDER: data_model_code}}
9	141 | ```
10	    |
11	
12	6 files would be reformatted, 1768 files already formatted
13	

Codegraph context
index_state=fresh checked_at=2026-12-04T18:09:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1168 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1168
call codegraph only when index_state: fresh, never to widen scope
Docs and tests only; no production symbol changed. The sentence describes scripts/worktree_cleanup.py: `d.rule is not None and d.rule < 6` (the archive stop, near line 5033) and the `--as` branch that refuses on a failed process scan (`in use: the process scan failed`, near line 5043) or a process inside. Dependent tests of the guide text, all unchanged and passing: test_the_rule_changes_under_as_are_one_shared_block_in_both_surfaces and test_the_shared_block_matches_the_script in tests/commands/test_worktrees_command.py. src/superclaude/commands/worktrees.md is not edited. Six files that `ruff format --check src/ tests/` reports as unformatted (src/superclaude/examples/release-spec-template.md, src/superclaude/skills/sc-pr-submit-protocol/SKILL.md, src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md, src/superclaude/skills/sc-validate-tests-protocol/SKILL.md, src/superclaude/templates/documents/release-spec-template.md, src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md) are not touched by this change.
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
