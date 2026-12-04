87218d78d49cd9d839db44796455d02207305532
Review one task for spec compliance.

Task brief: T16 (Task 16: Add the changelog entry)

Depends on: Task 2

Under `## [Unreleased]` in `CHANGELOG.md`, above the existing "Breaking: three rf-* agents removed (IronClaude issue 572)" heading, add a section "Breaking: six more agents removed (IronClaude issue 1188)" with one bullet per agent in the style of the existing three: business-panel-experts, frontend-architect and learning-guide (persona agents with plugin copies, named by no command or skill), rf-analyst, rf-assembler and rf-task-researcher (rf agents named by no command or skill; rf-task-researcher was the last agent with `memory: project`). State that the installer removes an unchanged installed copy through the retire step, that a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand, and that the plugin copies of the three personas are removed too. Leave every existing changelog line unchanged.

Acceptance criteria: (AC ids below are T16.AC1, T16.AC2, ... in order)
- [T16.AC1] `CHANGELOG.md` has the new section directly under `## [Unreleased]`, naming all six agents, and `git diff` of the file shows only added lines.
Global constraints: - Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).
Start sha: 87218d78d49cd9d839db44796455d02207305532
Diff against the start snapshot: 
diff --git a/CHANGELOG.md b/CHANGELOG.md
index f61137feb..2662af526 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,15 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Breaking: six more agents removed (IronClaude issue 1188)
+
+- `business-panel-experts` is removed: it was a persona agent that no command or skill named. Its plugin copy under `plugins/superclaude/agents/` is removed too. The installer removes an unchanged installed copy through the retire step. The retire step removes only copies whose bytes match a released tag (v5.0.0, v6.0.0 or v6.1.0), so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
+- `frontend-architect` is removed: it was a persona agent that no command or skill named. Its plugin copy is removed too, and the agents guide (`docs/user-guide/agents.md`) no longer documents it or lists it in its "Works Best With" lines, trigger table and combinations. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
+- `learning-guide` is removed: it was a persona agent that no command or skill named. Its plugin copy is removed too, and the agents guide no longer documents it or lists it in its "Works Best With" lines, trigger table and combinations; `/sc:explain` now lists `socratic-mentor` as its primary agent. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
+- `rf-analyst` is removed: it was an rf agent that no command or skill named. The Fix Cycles rule line pinned by a sha256 in `tests/audit/test_dnsp_all_agents_fail_bypass.py` now sits in `rf-qa` and `rf-qa-qualitative`, and the pin tests check those two files. The `rf-qa` text no longer names it, and where a quality gate in the workflow templates counted an analyst, its slot goes to `rf-qa` or `rf-qa-qualitative` and the agent counts still add up. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
+- `rf-assembler` is removed: it was an rf agent that no command or skill named. The agent, skill and report templates no longer name it. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
+- `rf-task-researcher` is removed: it was an rf agent that no command or skill named, and it was the last agent with `memory: project`, so no agent carries it now. The templates no longer name it. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand. The dispositions page (`docs/developer-guide/agent-dispositions.md`) now marks all nine removed agents as removed.
+
 ### Breaking: three rf-* agents removed (IronClaude issue 572)
 
 - `rf-task-executor` is removed: no command or skill used it. The installer removes an unchanged installed copy through the retire step. The retire step removes only copies whose bytes match a released tag (v5.0.0, v6.0.0 or v6.1.0), so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand. The teammate lists of `rf-assembler` and `rf-task-researcher` and the worker agent template no longer name it.
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t16-test.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t16-test.log
new file mode 100644
index 000000000..f65415592
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t16-test.log
@@ -0,0 +1,35 @@
+== T16.AC1: the new section is directly under ## [Unreleased]
+## [Unreleased]
+
+### Breaking: six more agents removed (IronClaude issue 1188)
+
+== git diff of CHANGELOG.md against the start of the task: removed lines (expect 0) and added lines
+removed lines: 0
+added lines: 7
+== one bullet per agent: each bullet of the new section (lines 9-14) starts with exactly one agent name
+- `business-panel-experts` is removed: it was a persona agen
+- `frontend-architect` is removed: it was a persona agent th
+- `learning-guide` is removed: it was a persona agent that n
+- `rf-analyst` is removed: it was an rf agent that no comman
+- `rf-assembler` is removed: it was an rf agent that no comm
+- `rf-task-researcher` is removed: it was an rf agent that n
+bullets in the section: 6
+business-panel-experts: 1 bullet(s) that start with it
+frontend-architect: 1 bullet(s) that start with it
+learning-guide: 1 bullet(s) that start with it
+rf-analyst: 1 bullet(s) that start with it
+rf-assembler: 1 bullet(s) that start with it
+rf-task-researcher: 1 bullet(s) that start with it
+line 15 is blank and line 16 is the older heading: ### Breaking: three rf-* agents removed (IronClaude issue 572)
+== the retire data names all six (so the retire step claim is true)
+business-panel-experts: 1 line(s) in install_retired_data.py
+frontend-architect: 1 line(s) in install_retired_data.py
+learning-guide: 1 line(s) in install_retired_data.py
+rf-analyst: 1 line(s) in install_retired_data.py
+rf-assembler: 1 line(s) in install_retired_data.py
+rf-task-researcher: 1 line(s) in install_retired_data.py
+== the claims about the pin tests and memory: project
+tests/audit/test_dnsp_all_agents_fail_bypass.py:62:WRAPPER_SOURCES = (RF_QA_SRC, RF_QA_QUAL_SRC)
+tests/audit/test_dnsp_dedup_collapse.py:56:WRAPPER_SOURCES = (RF_QA_SRC, RF_QA_QUAL_SRC)
+44:_MEMORY_PROJECT = frozenset()
+grep exit code 1 for agents that carry memory: project (1 = none)

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:02:25Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1188
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1188
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependents outside the touched files were found.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t16-test.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t16-test.log
deleted file mode 100644
index 277ae318f..000000000
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t16-test.log
+++ /dev/null
@@ -1,27 +0,0 @@
-== T16.AC1: the new section is directly under ## [Unreleased]
-## [Unreleased]
-
-### Breaking: six more agents removed (IronClaude issue 1188)
-
-== git diff of CHANGELOG.md against the start of the task: removed lines (expect 0) and added lines
-removed lines: 0
-added lines: 4
-== the new section names all six agents
-business-panel-experts: 1 mention(s) in lines 7-12
-frontend-architect: 1 mention(s) in lines 7-12
-learning-guide: 1 mention(s) in lines 7-12
-rf-analyst: 1 mention(s) in lines 7-12
-rf-assembler: 1 mention(s) in lines 7-12
-rf-task-researcher: 1 mention(s) in lines 7-12
-== the retire data names all six (so the retire step claim is true)
-business-panel-experts: 1 line(s) in install_retired_data.py
-frontend-architect: 1 line(s) in install_retired_data.py
-learning-guide: 1 line(s) in install_retired_data.py
-rf-analyst: 1 line(s) in install_retired_data.py
-rf-assembler: 1 line(s) in install_retired_data.py
-rf-task-researcher: 1 line(s) in install_retired_data.py
-== the claims about the pin tests and memory: project
-tests/audit/test_dnsp_all_agents_fail_bypass.py:62:WRAPPER_SOURCES = (RF_QA_SRC, RF_QA_QUAL_SRC)
-tests/audit/test_dnsp_dedup_collapse.py:56:WRAPPER_SOURCES = (RF_QA_SRC, RF_QA_QUAL_SRC)
-44:_MEMORY_PROJECT = frozenset()
-grep exit code 1 for agents that carry memory: project (1 = none)
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 27fe43851..2662af526 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -6,9 +6,12 @@ All notable changes to IronClaude are documented in this file.
 
 ### Breaking: six more agents removed (IronClaude issue 1188)
 
-- `business-panel-experts`, `frontend-architect` and `learning-guide` are removed: they were persona agents that no command or skill named. Their plugin copies under `plugins/superclaude/agents/` are removed too, and the agents guide (`docs/user-guide/agents.md`) no longer documents `frontend-architect` and `learning-guide` or lists them in its "Works Best With" lines, trigger table and combinations; `/sc:explain` now lists `socratic-mentor` as its primary agent.
-- `rf-analyst`, `rf-assembler` and `rf-task-researcher` are removed: they were rf agents that no command or skill named. `rf-task-researcher` was the last agent with `memory: project`, so no agent carries it now. The Fix Cycles rule line pinned by a sha256 in `tests/audit/test_dnsp_all_agents_fail_bypass.py` now sits in `rf-qa` and `rf-qa-qualitative`, and the pin tests check those two files. The `rf-qa` text no longer names `rf-analyst`, and the agent, skill, workflow and report templates no longer name the three agents; where a quality gate counted an analyst, its slot goes to `rf-qa` or `rf-qa-qualitative` and the agent counts still add up.
-- The installer removes an unchanged installed copy of each of the six through the retire step. The retire step removes only copies whose bytes match a released tag (v5.0.0, v6.0.0 or v6.1.0), so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand. The dispositions page (`docs/developer-guide/agent-dispositions.md`) now marks all nine removed agents as removed.
+- `business-panel-experts` is removed: it was a persona agent that no command or skill named. Its plugin copy under `plugins/superclaude/agents/` is removed too. The installer removes an unchanged installed copy through the retire step. The retire step removes only copies whose bytes match a released tag (v5.0.0, v6.0.0 or v6.1.0), so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
+- `frontend-architect` is removed: it was a persona agent that no command or skill named. Its plugin copy is removed too, and the agents guide (`docs/user-guide/agents.md`) no longer documents it or lists it in its "Works Best With" lines, trigger table and combinations. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
+- `learning-guide` is removed: it was a persona agent that no command or skill named. Its plugin copy is removed too, and the agents guide no longer documents it or lists it in its "Works Best With" lines, trigger table and combinations; `/sc:explain` now lists `socratic-mentor` as its primary agent. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
+- `rf-analyst` is removed: it was an rf agent that no command or skill named. The Fix Cycles rule line pinned by a sha256 in `tests/audit/test_dnsp_all_agents_fail_bypass.py` now sits in `rf-qa` and `rf-qa-qualitative`, and the pin tests check those two files. The `rf-qa` text no longer names it, and where a quality gate in the workflow templates counted an analyst, its slot goes to `rf-qa` or `rf-qa-qualitative` and the agent counts still add up. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
+- `rf-assembler` is removed: it was an rf agent that no command or skill named. The agent, skill and report templates no longer name it. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
+- `rf-task-researcher` is removed: it was an rf agent that no command or skill named, and it was the last agent with `memory: project`, so no agent carries it now. The templates no longer name it. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand. The dispositions page (`docs/developer-guide/agent-dispositions.md`) now marks all nine removed agents as removed.
 
 ### Breaking: three rf-* agents removed (IronClaude issue 572)
 

Earlier blocking findings of this start (empty on the first review): F16.1 sev=blocking trigger=B4 ac=scope at=CHANGELOG.md:9 anchor="with one bullet per agent in the style of the existing three" chk=n,n,n,y family=per-agent-bullet-layout fix=Split the two grouped agent bullets into six individual agent bullets while preserving their information first=A1 origin=new

Saved-probe re-check hit locations (may be empty): CHANGELOG.md:9-14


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
