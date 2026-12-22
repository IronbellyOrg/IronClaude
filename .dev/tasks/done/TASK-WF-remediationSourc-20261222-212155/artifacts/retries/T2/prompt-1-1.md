2f9e3966db928d36b17fe271457bdd193f2c159a
Review one task for spec compliance.

Task brief: Task T2 of /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/TASK-WF-remediationSourc-20261222-212155.md (section "## Task 2: Add the `skills get` and `skills list` pairs to the source hook"). Its text: In src/superclaude/hooks/scripts/launch-level-guard.sh, the Orca arm matches the first two non-option words after `orca` against a closed read-only list in `case "$LL_W1 $LL_W2" in` (line 623). The list runs over lines 624-625 and ends with `'orchestration worker-show')`. Add `'skills get'` and `'skills list'` as two more alternatives at the end of line 625, in the same style as the existing pairs (`... | 'orchestration worker-show' | 'skills get' | 'skills list')`). They then share the arm body at lines 626-627, which adds the ESCAPE class when `LL_GLOB` is 1 and otherwise allows the call. Do not touch lines 585-586 (where `LL_GLOB` is set), the default arm at lines 630-633 or the decision table at line 967. Bare `orca` and an absolute path to the shim need no extra code, because line 592 (`b=${w##*/}`) already reduces both to `orca`.
AC ids:
T2.AC1: Line 625 of `src/superclaude/hooks/scripts/launch-level-guard.sh` lists `'skills get'` and `'skills list'` after `'orchestration worker-show'`, and `git diff` for this file shows only that one line changed.
T2.AC2: `orca skills install`, `orca skills update`, `orca skills share` and `orca skills installed` still reach the default arm at line 632, because their pair is not on the list, so they stay in the ESCAPE class.
T2.AC3: The version stamp on line 10 still reads `# launch-level-guard-version: 6`.
T2.AC4: Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-guard.sh:625
Global constraints: Change only these files: src/superclaude/hooks/scripts/launch-level-guard.sh, plugins/superclaude/hooks/scripts/launch-level-guard.sh, tests/hooks/test_launch_level_guard.py and tests/hooks/test_launch_level_guard_worker.py. Leave the version stamp `# launch-level-guard-version: 6` (line 10 of both hook files) as it is. Do not change the deny message text of any message id; tests compare it byte for byte. Do not add a new `case` arm or a new code path in the hook: the two new pairs join the existing closed read-only list, so the glob rule that already guards that list applies to them unchanged. Never stage anything under `.claude/`.
Start sha: 2f9e3966db928d36b17fe271457bdd193f2c159a
Diff against the start snapshot: git diff 2f9e3966db928d36b17fe271457bdd193f2c159a -- src/superclaude/hooks/scripts/launch-level-guard.sh

diff --git a/src/superclaude/hooks/scripts/launch-level-guard.sh b/src/superclaude/hooks/scripts/launch-level-guard.sh
@@ -622,7 +622,7 @@ if [ "$LL_BRANCH" = tool ]; then
                         done
                         case "$LL_W1 $LL_W2" in
                         'status '* | 'help '* | '--version '* | 'worktree current' | 'worktree list' | 'worktree show' | 'terminal list' | 'terminal show' | 'terminal read' | \
-                            'orchestration check' | 'orchestration inbox' | 'orchestration run-current' | 'orchestration task-list' | 'orchestration worker-show')
+                            'orchestration check' | 'orchestration inbox' | 'orchestration run-current' | 'orchestration task-list' | 'orchestration worker-show' | 'skills get' | 'skills list')
                             # the word view drops * ? [ {, so a glob could be an option the guard never saw
                             [ "$LL_GLOB" = 0 ] || LL_CLASSES+='ESCAPE ' ;;
                         'orchestration send' | 'orchestration ask') LL_SA=1 ;; # G2: decided on the raw command after the word loops

Codegraph context: index_state: fresh; checked_at: 2026-12-22T21:34:21Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1636; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1636. Standing line: call codegraph only when index_state: fresh, never to widen scope. Q2b: the hook is bash, which codegraph does not index, so Q2b ran on the Grep/Read floor. The other file that must carry the same line is the plugin mirror plugins/superclaude/hooks/scripts/launch-level-guard.sh, which the plan reserves for Task 3 (it is intentionally not edited in this task). The guard tests that exercise the new pairs are added by Tasks 1, 4, 5 and 6 of the plan.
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
