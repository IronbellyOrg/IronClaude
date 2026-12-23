acb87a3b677df2747d5ed9086cd5adaf0ec1032b
Review one task for spec compliance.

Task brief: Task T3 of /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/TASK-WF-remediationSourc-20261222-212155.md (section "## Task 3: Make the plugin mirror identical to the source hook"). Its text: Make the same one-line edit in `plugins/superclaude/hooks/scripts/launch-level-guard.sh` (line 625), so that file is byte-identical to `src/superclaude/hooks/scripts/launch-level-guard.sh`. Two existing tests require the identity: `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` in `tests/hooks/test_launch_level_guard.py` (line 4929) and `test_guard_and_plugin_mirror_are_byte_identical` in `tests/hooks/test_launch_level_guard_l2_tokens.py` (line 149). Then refresh the development copies with `make sync-dev` so that `make verify-sync` compares the new source hook with `.claude/`; those copies are gitignored output and are never staged.
AC ids:
T3.AC1: `cmp src/superclaude/hooks/scripts/launch-level-guard.sh plugins/superclaude/hooks/scripts/launch-level-guard.sh` prints nothing and exits 0.
T3.AC2: `uv run pytest tests/hooks/test_launch_level_guard.py::test_the_guard_and_its_mirror_carry_stamp_six_and_agree tests/hooks/test_launch_level_guard_l2_tokens.py::test_guard_and_plugin_mirror_are_byte_identical -q` passes with no edit to either test.
T3.AC3: After `make sync-dev`, `make verify-sync` reports no drift for the hooks section.
T3.AC4: Start state: none, launch path unchanged: plugins/superclaude/hooks/scripts/launch-level-guard.sh:625
Global constraints: Change only these files: src/superclaude/hooks/scripts/launch-level-guard.sh, plugins/superclaude/hooks/scripts/launch-level-guard.sh, tests/hooks/test_launch_level_guard.py and tests/hooks/test_launch_level_guard_worker.py. Leave the version stamp `# launch-level-guard-version: 6` (line 10 of both hook files) as it is. Do not change the deny message text of any message id; tests compare it byte for byte. Do not add a new `case` arm or a new code path in the hook. Never stage anything under `.claude/`; `make sync-dev` output there is a gitignored development copy.
Start sha: acb87a3b677df2747d5ed9086cd5adaf0ec1032b
Diff against the start snapshot: git diff acb87a3b677df2747d5ed9086cd5adaf0ec1032b -- plugins/superclaude/hooks/scripts/launch-level-guard.sh

diff --git a/plugins/superclaude/hooks/scripts/launch-level-guard.sh b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
@@ -622,7 +622,7 @@ if [ "$LL_BRANCH" = tool ]; then
                         done
                         case "$LL_W1 $LL_W2" in
                         'status '* | 'help '* | '--version '* | 'worktree current' | 'worktree list' | 'worktree show' | 'terminal list' | 'terminal show' | 'terminal read' | \
-                            'orchestration check' | 'orchestration inbox' | 'orchestration run-current' | 'orchestration task-list' | 'orchestration worker-show')
+                            'orchestration check' | 'orchestration inbox' | 'orchestration run-current' | 'orchestration task-list' | 'orchestration worker-show' | 'skills get' | 'skills list')
                             # the word view drops * ? [ {, so a glob could be an option the guard never saw
                             [ "$LL_GLOB" = 0 ] || LL_CLASSES+='ESCAPE ' ;;
                         'orchestration send' | 'orchestration ask') LL_SA=1 ;; # G2: decided on the raw command after the word loops

New untracked evidence file of this task (read it; it holds the command outputs of the checks, one `<name>-rc=<n>` line per command: cmp, pytest, make sync-dev, make verify-sync): /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-212155/artifacts/t3-checks.log

Codegraph context: index_state: fresh; checked_at: 2026-12-22T21:34:21Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1636; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1636. Standing line: call codegraph only when index_state: fresh, never to widen scope. Q2b: the hook is bash, which codegraph does not index, so Q2b ran on the Grep/Read floor. The source hook already carries the same edit from Task 2 (reviewed and complete before this task started); the two named mirror tests are the dependents and are listed in AC2.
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
