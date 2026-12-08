f8adc6ad8f443a7729ccbc1183df48900f2c4aa5
Review one task for spec compliance.

Task brief: 
T8 (source plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-084418/TASK-WF-issueSummary-20261203-084418.md)
Task 8: Add the command to HOW-WE-WORK and its routing tests

Depends on: Task 4

Add a `/sc:coordinator` row to the `other-commands:v1` table of `src/superclaude/core/HOW-WE-WORK.md` (alphabetical, after `/sc:closeout`): the long-running session of one project that plans work, starts one worker per Task and reads each worker's report, opened by a person, never a worker, with the skeleton status stated plainly ("wave bodies arrive with later items"). Copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` as the repo rule says, and re-run the level-table copy into `src/superclaude/core/CLAUDE.md` only if the level table text changed (it does not here, so leave that file alone). Edit `tests/core/test_how_we_work_routing_table.py` (`_OTHER_COMMANDS` set) and `tests/recommend/test_routing_refresh.py` (`_POST_REFRESH_ADDITIONS` set) to include `sc:coordinator` (M1: that set holds `sc:`-prefixed names) and `coordinator` (M1: that set holds bare names) respectively.

Acceptance criteria:
T8.AC1: `uv run pytest tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py -v` passes.
T8.AC2: The two HOW-WE-WORK copies are byte-identical.
Global constraints: 
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`; never stage anything under `.claude/` (the project rule in CLAUDE.md). Skill and command text uses installed paths only (`~/.claude/skills/sc-coordinator-protocol/...`, with the project `.claude/skills/...` copy named second); no `src/superclaude/` path appears in them.
- This item is the skeleton. Wave bodies belong to later items: wave 0 (load Orca's orchestration guide) to issue 785, the per-step verb column to issue 787, the blocks inside `SKILL.md` to issues 783 and 784, ref text to issues 786, 788 to 795 and 799 to 801. Each ref therefore holds only its heading, a one-line purpose, its commands, its template, its ending check and a line naming the owning issue, and is declared as scaffolding in its own text. No ref may carry a rule copied from the removed design text.
- Wave rules the skeleton must not contradict (SPEC FR-01, SEC-01, FR-35, OD-7, SEC-11): an assignment is not the trigger, no standing merge or close, a hand-back needs re-approval, no interrupt, no tag or publish. Wave names are labels taken from the plan flow in SPEC lines 140 to 158 and the S04 rows; later items may rename them with the table test still passing.
- Activation lives in the command file, not in `SKILL.md` (the issue's premise was wrong: no `SKILL.md` has an Activation heading, 25 command files do). The "Activation section" requirement is met by `commands/coordinator.md`, and the glossary line of decision D08 stays with that command.
- The command takes no flags in this item. The flags of SPEC FR-24 (`--wake`, `--hourly`, `--resume`, `--take`, `--sub`) arrive with their own items.
- The runtime kill-and-restart test of stub-first files (S04-F10 done-when, SPEC S15a) needs a running coordinator and is out of scope; this item makes the templates stub-first and tests that statically.
Start sha: f8adc6ad8f443a7729ccbc1183df48900f2c4aa5
Diff against the start snapshot: 
diff --git a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
index ecc70c8a9..81ea64434 100644
--- a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+++ b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
@@ -295,6 +295,7 @@ Additional operations and explicit coordination choices. These entries can be re
 |---|---|
 | `/sc:agent` | Explicit session controller: inspect status, orient, then wait for the task. It is self-contained, not a missing protocol. Startup announcements do not prove automatic activation. |
 | `/sc:closeout` | Settle a pull request that already merged (`/sc:closeout <PR>`, with optional `--issue`, `--dispatch` and `--entry-key`): it checks the merge is real, decides whether the issue is done and closes it or leaves it open with a note of what remains, then settles the work report entry and the worker's Orca task and prints one result block. It starts after a merge and never merges. For a person or a coordinator, never a worker. |
+| `/sc:coordinator` | Open the coordinator session of one project (`/sc:coordinator`, no flags yet): it plans work, starts one worker per Task, reads each worker's report and waits for the person where the plan says so. This version is the layout skeleton only: wave bodies arrive with later items. A person opens it, never a worker. |
 | `/sc:git` | Local git operations from a line a person types: `status` (the default), `add`, `commit` with `--message` or `--smart-commit`, `branch list`, `create` or `switch`, and `submodule status`, `update` (with `--url`) or `commit-pointer`. Status-only stays inspection; a commit needs authorization. Do not append push, merge or PR creation. `branch cleanup` only points to `/sc:worktrees`, which does the cleanup. For a person, never a worker. Native tools may be enough. |
 | `/sc:graph` | Check whether this worktree's code-graph index is ready (`/sc:graph status`, the default); `/sc:graph init` is the manual indexing path for a worktree the session-start hook did not index, since the hook indexes new checkouts by default. |
 | `/sc:impact` | Report what depends on named symbols or on a diff (`--diff <base>`), production and test dependents with call-site checks, plus an advisory test list with `--tests`; it writes `impact.md` and `return-contract.yaml` and changes no code. |
diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index ecc70c8a9..81ea64434 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -295,6 +295,7 @@ Additional operations and explicit coordination choices. These entries can be re
 |---|---|
 | `/sc:agent` | Explicit session controller: inspect status, orient, then wait for the task. It is self-contained, not a missing protocol. Startup announcements do not prove automatic activation. |
 | `/sc:closeout` | Settle a pull request that already merged (`/sc:closeout <PR>`, with optional `--issue`, `--dispatch` and `--entry-key`): it checks the merge is real, decides whether the issue is done and closes it or leaves it open with a note of what remains, then settles the work report entry and the worker's Orca task and prints one result block. It starts after a merge and never merges. For a person or a coordinator, never a worker. |
+| `/sc:coordinator` | Open the coordinator session of one project (`/sc:coordinator`, no flags yet): it plans work, starts one worker per Task, reads each worker's report and waits for the person where the plan says so. This version is the layout skeleton only: wave bodies arrive with later items. A person opens it, never a worker. |
 | `/sc:git` | Local git operations from a line a person types: `status` (the default), `add`, `commit` with `--message` or `--smart-commit`, `branch list`, `create` or `switch`, and `submodule status`, `update` (with `--url`) or `commit-pointer`. Status-only stays inspection; a commit needs authorization. Do not append push, merge or PR creation. `branch cleanup` only points to `/sc:worktrees`, which does the cleanup. For a person, never a worker. Native tools may be enough. |
 | `/sc:graph` | Check whether this worktree's code-graph index is ready (`/sc:graph status`, the default); `/sc:graph init` is the manual indexing path for a worktree the session-start hook did not index, since the hook indexes new checkouts by default. |
 | `/sc:impact` | Report what depends on named symbols or on a diff (`--diff <base>`), production and test dependents with call-site checks, plus an advisory test list with `--tests`; it writes `impact.md` and `return-contract.yaml` and changes no code. |
diff --git a/tests/core/test_how_we_work_routing_table.py b/tests/core/test_how_we_work_routing_table.py
index 794eec2b8..0e60f2afc 100644
--- a/tests/core/test_how_we_work_routing_table.py
+++ b/tests/core/test_how_we_work_routing_table.py
@@ -26,6 +26,7 @@ _OTHER_BEGIN, _OTHER_END = "<!-- other-commands:v1 -->", "<!-- /other-commands -
 # Additional operations and explicit coordination, not an Other-only namespace.
 _OTHER_COMMANDS = {
     "sc:closeout",
+    "sc:coordinator",
     "sc:git",
     "sc:graph",
     "sc:impact",
diff --git a/tests/recommend/test_routing_refresh.py b/tests/recommend/test_routing_refresh.py
index 74985fa0e..ae16e0703 100644
--- a/tests/recommend/test_routing_refresh.py
+++ b/tests/recommend/test_routing_refresh.py
@@ -34,7 +34,7 @@ _PACKAGE = "TASK-RESEARCH-recommend-refresh-20261024-044336"
 # issue #302 adds /sc:issue, issue #668 adds /sc:closeout and issue #687 adds
 # /sc:worktrees. The package is frozen, so the shipped set is compared minus these
 # additions.
-_POST_REFRESH_ADDITIONS = {"closeout", "graph", "impact", "issue", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip
+_POST_REFRESH_ADDITIONS = {"closeout", "coordinator", "graph", "impact", "issue", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip
 # Commands removed after the frozen package was written: /sc:spawn (replaced by
 # Orca), build, save, load, improve, cli-portify, index, index-repo and
 # review-translation (moved to the snapshot fork) went in 6.0.0, as did the roadmap,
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
