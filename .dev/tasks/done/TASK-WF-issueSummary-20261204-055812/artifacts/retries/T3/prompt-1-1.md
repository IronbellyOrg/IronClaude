8be1a22611c0a7996ade168faa31e5571354cb63
Review one task for spec compliance.

Task brief: T3 (Task 3: Reword the rf-analyst peer sentence in rf-qa)

Depends on: Task 1

In `src/superclaude/agents/rf-qa.md` line 146 reads "You and the rf-analyst typically run **in parallel** ...". Rewrite the paragraph so it names no removed agent and keeps its meaning: the agent reads the same files and applies its own checklist, does not wait for another reviewer's report, and the orchestrator reads all reports after they finish and merges findings. Read the surrounding lines first and fix any other "the analyst" wording in rf-qa.md that depends on this sentence. Leave the Fix Cycles rule line byte-for-byte as it is: `tests/audit/test_dnsp_all_agents_fail_bypass.py` pins its sha256. Right after the rf-qa edit, run `make sync-dev` so the local dev copy matches the source, because `tests/audit/test_dynamic_enumeration_inv_010.py` asserts the two are byte-identical (F1).

Acceptance criteria: (AC ids below are T3.AC1, T3.AC2, ... in order)
- [T3.AC1] `git grep -w rf-analyst -- src/superclaude/agents` prints nothing.
- [T3.AC2] The Fix Cycles rule line in `src/superclaude/agents/rf-qa.md` is unchanged (`git diff` of that file shows only the line 146 paragraph and wording tied to it).
- [T3.AC3] `make sync-dev` was run after the edit and `make verify-sync` exits 0 (F1).
Global constraints: - Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).
Start sha: 8be1a22611c0a7996ade168faa31e5571354cb63
Diff against the start snapshot: 
diff --git a/src/superclaude/agents/rf-qa.md b/src/superclaude/agents/rf-qa.md
index 03a5e65cc..8103f9297 100644
--- a/src/superclaude/agents/rf-qa.md
+++ b/src/superclaude/agents/rf-qa.md
@@ -141,9 +141,9 @@ If any of these fire on a single call, record the failure mode in your QA report
 
 ### What You Verify
 
-**Input:** ALL research files in `${TASK_DIR}research/` + the analyst's completeness verification report (in `${TASK_DIR}qa/`)
+**Input:** ALL research files in `${TASK_DIR}research/` (a completeness report from another reviewer in `${TASK_DIR}qa/` is context only)
 
-You and the rf-analyst typically run **in parallel** — you both independently read the same research files and apply your own checklists. You do NOT wait for the analyst's report. The orchestrator reads both reports after you both finish and merges findings.
+You and the other reviewers of this gate typically run **in parallel** — you each independently read the same research files and apply your own checklists. You do NOT wait for another reviewer's report. The orchestrator reads all reports after you all finish and merges findings.
 
 Always perform the full verification yourself using your 10-item checklist below:
 

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:02:25Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1188
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1188
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (context only):
Dependents of src/superclaude/agents/rf-qa.md outside the touched set: tests/agents/test_agent_frontmatter_policy.py pins the sha256 of the rf-qa body in `_BODY_SHA256` (the pin is refreshed by Task 4 of the plan, so that one test is expected red until Task 4); tests/audit/test_dnsp_all_agents_fail_bypass.py and the other test_dnsp tests read rf-qa.md for literals that live outside the edited lines (R-122, Path A, Fix Cycles rule); tests/audit/test_dynamic_enumeration_inv_010.py compares the source with its local dev copy (refreshed by the `make sync-dev` run recorded in the Task 3 log).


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
