99ec3a5db77cb2e799100f0101efe02949e4f917

Review one task for spec compliance.

Task brief: ## Task 5: Re-point the WC-9 line citations in the technical reference to the edited contract

Depends on: Task 4

The same line 713 and its neighbour line 712 cite `src/superclaude/core/WORKER-CONTRACT.md` by line number (`:41-45`, `:42-45`, `:43`, `:44`, `:45`, `:46`, `:59`). Task 1 adds lines inside WC-9, which moves the lines after it. Read the edited contract, then update only the citations that belong to WC-9 and to the sentences this change touches (the local-commit grant, the `git add` rule, the new lock sub-bullet and the WC-5 line cited as `:59`) so each points at the line where that text now is. Do not renumber citations for unrelated rules, and do not rewrite any other text on those lines.

Acceptance criteria:
- Each updated citation is checked against `src/superclaude/core/WORKER-CONTRACT.md` after Task 1 by reading the cited line.
- `make sync-dev` followed by `make verify-sync` report no drift (no file under `src/superclaude/` that this plan changes has a `.claude/` copy, so nothing new is staged under `.claude/`).
- `git diff --stat` lists only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` outside `.dev/`.

AC ids, in the order of the Acceptance criteria bullets: T5.AC1, T5.AC2, T5.AC3
Global constraints: 
- Change only the three files named in the tasks. `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` never mention `index.lock`, so leave them alone.
- `src/superclaude/core/WORKER-CONTRACT.md` has no copy under `plugins/` or `.claude/`; it is the only place to edit the rule. Do not touch `src/superclaude/skills/sc-git-protocol/` (its lock refusal stays as it is) and add no lock manager, helper retry or Orca patch.
- Keep every existing WC-9 git-write restriction and the WC-5 mapping of a blocked worker to a failed outcome unchanged.
- Do not lengthen the bound for long hooks and do not add environment changes to Orca calls.
Start sha: 99ec3a5db77cb2e799100f0101efe02949e4f917
Diff against the start snapshot: diff --git a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
index 82665dc82..64e88bd56 100644
--- a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
+++ b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
@@ -709,8 +709,8 @@ Rows marked "via" in Sections 4.1 to 4.3 rest on a research file and were not re
 
 1. **Roles.** The contract defines a *worker run* as "a session that received an Orca preamble carrying a Task ID and a Dispatch ID. Only such a session may send lifecycle messages" (`WORKER-CONTRACT.md:11`); every other session is ordinary. The coordinator is "an Orca coordinator session the person opened" that "plans, creates Tasks, starts workers, reads their reports and performs every outward action" (`:69`). Subagents have no identity in the contract: a command's own Agent-tool fan-out "stays as it is" and may not send lifecycle messages (`:60`). NORMATIVE.
 2. **No code identifies a role.** No command, hook or script in the checkout reads a preamble, a Task ID or a Dispatch ID (grep over `src/superclaude/commands` and `hooks/scripts`: no hit, `research/01` B.1). "Person-opened" is a procedural fact, not a runtime property. [CODE-VERIFIED by absence]
-3. **Command-side limits.** Under `--unattended` a command asks no person (WC-2, `:31`), writes one report contract (WC-4, `:32-39`), never calls `worker-start`, `dispatch` or `task-create` (WC-8, `:40`), takes no outward action and no brief can turn one on (WC-9, `:41-45`, decision D4; the one git write a brief may authorize is the worker's end-of-Task local commit, described next), and keeps heartbeats alive (WC-10, `:46`). The mode is selected only by a standalone `--unattended` token (decision D1, `:12-13`); 25 command files carry an `## Unattended mode` section (13 in P1 plus 12 in P2; set pinned by `tests/skills/test_worker_contract.py` `test_p1_command_set_is_complete` `:1457` and `test_p2_command_set_is_complete` `:1569`).
-   - **Local-commit grant (the only git write a brief may authorize; `:42-45`).** Three conditions must hold: (1) the brief quotes, word for word, the user's instruction naming a local commit for that Task; (2) the worker runs alone in its own child worktree created by Orca (WC-11); (3) the command has exited with `worker_status: succeeded`. Procedure (`:43`): the worker reads coordinator follow-ups, refuses on a detached HEAD, the default branch or any path outside its report directory, `report_path`, `artifacts` and `.dev/tasks`, stages with `git add -- <paths>` plus `.dev/tasks`, commits with `git commit --only -- <paths>`, never uses `--no-verify`, never pushes, and gives the commit ID in its `worker_done` body. A refused or failed commit gives `--outcome failed` with a body whose first sentence reads `worker_status: succeeded; commit not made` and the reason (WC-5, `:59`). A worker that finds `index.lock` in its worktree does not report `blocked` at once: it waits 1, then 2, then 3, then 4 seconds (about 10 seconds in all), checks again after each wait and carries on as soon as the lock is gone; if the lock is still there after the fourth wait it reports `blocked` with the lock's actual path and its age from its modification time, and it never deletes, moves or edits the lock (`:46`). Outside the grant a worker never runs `git add` (including `git add .dev/tasks`), never commits, never moves HEAD and never touches a remote; the coordinator stages `.dev/tasks` (`:44`). The brief slot `Local commit:` is `not authorized` (the template default) or `authorized` followed by the quoted instruction (`:291`, `:302`). Per-task commits inside `/sc:implement` wait for issue #326 (K3) (`:42`). NORMATIVE; no hook enforces any of it (re-read 2026-11-12).
+3. **Command-side limits.** Under `--unattended` a command asks no person (WC-2, `:31`), writes one report contract (WC-4, `:32-39`), never calls `worker-start`, `dispatch` or `task-create` (WC-8, `:40`), takes no outward action and no brief can turn one on (WC-9, `:42-47`, decision D4; the one git write a brief may authorize is the worker's end-of-Task local commit, described next), and keeps heartbeats alive (WC-10, `:46`). The mode is selected only by a standalone `--unattended` token (decision D1, `:12-13`); 25 command files carry an `## Unattended mode` section (13 in P1 plus 12 in P2; set pinned by `tests/skills/test_worker_contract.py` `test_p1_command_set_is_complete` `:1457` and `test_p2_command_set_is_complete` `:1569`).
+   - **Local-commit grant (the only git write a brief may authorize; `:43-45`).** Three conditions must hold: (1) the brief quotes, word for word, the user's instruction naming a local commit for that Task; (2) the worker runs alone in its own child worktree created by Orca (WC-11); (3) the command has exited with `worker_status: succeeded`. Procedure (`:44`): the worker reads coordinator follow-ups, refuses on a detached HEAD, the default branch or any path outside its report directory, `report_path`, `artifacts` and `.dev/tasks`, stages with `git add -- <paths>` plus `.dev/tasks`, commits with `git commit --only -- <paths>`, never uses `--no-verify`, never pushes, and gives the commit ID in its `worker_done` body. A refused or failed commit gives `--outcome failed` with a body whose first sentence reads `worker_status: succeeded; commit not made` and the reason (WC-5, `:62`). A worker that finds `index.lock` in its worktree does not report `blocked` at once: it waits 1, then 2, then 3, then 4 seconds (about 10 seconds in all), checks again after each wait and carries on as soon as the lock is gone; if the lock is still there after the fourth wait it reports `blocked` with the lock's actual path and its age from its modification time, and it never deletes, moves or edits the lock (`:46`). Outside the grant a worker never runs `git add` (including `git add .dev/tasks`), never commits, never moves HEAD and never touches a remote; the coordinator stages `.dev/tasks` (`:45`). The brief slot `Local commit:` is `not authorized` (the template default) or `authorized` followed by the quoted instruction (`:291`, `:302`). Per-task commits inside `/sc:implement` wait for issue #326 (K3) (`:43`). NORMATIVE; no hook enforces any of it (re-read 2026-11-12).
    - **Parallel-safe writes (WC-11, `:47`).** Two workers in one worktree must never write the same file. Default output paths carry a timestamp or the slug the coordinator passes, the coordinator gives every Task its own report directory, and single-owner shared files (for example memory keys overwritten whole) are not written in unattended mode. Workers share the feature worktree only when they write nothing but their own report directory, which goes under `.dev/`. A worker gets its own child worktree (brief slot `Worktree:`, `worker-start --worktree new-child --base-branch <feature branch>`, `:91`, `:293`) when (1) its brief grants local commits, (2) it runs `/sc:implement` and any other writer (another worker, the coordinator, the person, a taken-over terminal or a hook) may write outside `.dev/` in the same worktree during the run, (3) it is a parallel experiment to compare or discard, or (4) its command writes the user index. The coordinator's liveness `stat` reads only the worker's own contract path and report directory. NORMATIVE; pinned only as the phrase "Two workers in one worktree must never write the same file" (`RULE_PHRASES` entry `WC-11`, `tests/skills/test_worker_contract.py:129`); a grep of `*.sh`, `*.py`, `*.json` and `*.js` under `src/superclaude` for `parallel experiment`, `child worktree` and `WC-11` found no file, so no code applies the placement rule (CHECKOUT, [CODE-VERIFIED by absence], 2026-11-12).
 4. **Worker-session limits.** Questions go to the coordinator via the preamble's `ask`, at most once per Task (WC-3, `:53-58`); `worker_done` is sent exactly once from the top-level session (WC-5, `:59`); the worker runs each chained `Command:` by invoking its Skill (WC-7, `:60`); and "never calls `worker-start`, `dispatch` or `task-create`, Orca's low-level dispatch, or `orca-cli` `worktree create --agent` or `agent launch`, at any depth setting" (WC-13, `:62`). The brief guard (`:16-22`) is a worker-session duty with four `guard refused:` cases; no executable implements it, tests pin its wording only (`research/01` B.2, G7). Rule IDs present are WC-2 to WC-15; there is no WC-1.
 5. **Never-as-worker list** (`:23`): `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:swarm-wizard`, plus `/sc:pr-submit` while decision D3 keeps it off workers. Seven entries, pinned by `NEVER_AS_WORKER` (`tests/skills/test_worker_contract.py:382`); advisory, nothing stops a coordinator dispatching one.
--- new file: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-085242/artifacts/t5-citations.log ---
# each updated citation vs the cited contract line (first 95 chars)
:42  - **WC-9. No outward action from a worker; local commits only by grant.** Under `--unattended` 
:43    - The only git write a brief may authorize is the worker session's end-of-Task local commit, 
:44    - The worker then reads coordinator follow-ups, refuses on a detached HEAD, the default branc
:45    - Outside that grant a worker never runs `git add` (including `git add .dev/tasks`), never co
:46    - A worker that finds `index.lock` in its worktree does not report `blocked` at once. It wait
:47    - `/sc:implement`'s private-index snapshots, its `refs/superclaude/implement/` refs and its r
:62  - **WC-5. Outcome mapping.** The worker sends `worker_done` exactly once from its own top-level
# WC-9 spans 42-47; next rule WC-10 starts at:
48:- **WC-10. Liveness during 
--- new file: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-085242/artifacts/t5-sync.log ---
🔄 Syncing src/superclaude/ → .claude/ for local development...
✅ Sync complete.
   Skills:    28 directories
   Agents:    52 files
   Commands:  36 files
   Hooks:     19 files
   Templates: 52 files
rc=0
--- new file: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-085242/artifacts/t5-verify.log ---
🔍 Verifying src/superclaude/ ↔ .claude/ sync...

=== Skills ===
  ✅ ccsession-tag
  ✅ confidence-check
  ✅ sc-adversarial-protocol
  ✅ sc-auggie-review-protocol
  ✅ sc-bare-review
  ✅ sc-brainstorm-protocol
  ✅ sc-cleanup-audit-protocol
  ✅ sc-cli-eval-protocol
  ✅ sc-closeout-protocol
  ✅ sc-crash-recovery
  ✅ sc-git-protocol
  ✅ sc-graph-protocol
  ✅ sc-impact-protocol
  ✅ sc-implement-protocol
  ✅ sc-init-lite-protocol
  ✅ sc-issue-protocol
  ✅ sc-pm-protocol
  ✅ sc-post-release-protocol
  ✅ sc-pr-submit-protocol
  ✅ sc-recommend
  ✅ sc-reflect-protocol
  ✅ sc-release-split-protocol
  ✅ sc-swarm-wizard-protocol
  ✅ sc-sweep-protocol
  ✅ sc-task-protocol
  ✅ sc-troubleshoot-protocol
  ✅ sc-validate-tests-protocol
  ✅ sc-workflow-protocol

=== Agents ===
  ✅ audit-analyzer.md
  ✅ audit-comparator.md
  ✅ audit-consolidator.md
  ✅ audit-scanner.md
  ✅ audit-validator.md
  ✅ auggie-reviewer.md
  ✅ backend-architect.md
  ✅ business-panel-experts.md
  ✅ confidence-calibrator.md
  ✅ debate-orchestrator.md
  ✅ deep-research-agent.md
  ✅ deep-research.md
  ✅ devops-architect.md
  ✅ eval-docs-loader.md
  ✅ eval-run-reporter.md
  ✅ eval-suite-author.md
  ✅ evidence-validator.md
  ✅ frontend-architect.md
  ✅ implement-retry-adviser.md
  ✅ issue-judge-t1.md
  ✅ issue-judge-t2.md
  ✅ issue-judge-t3.md
  ✅ issue-worker-t1.md
  ✅ issue-worker-t2.md
  ✅ issue-worker-t3.md
  ✅ learning-guide.md
  ✅ merge-executor.md
  ✅ performance-engineer.md
  ✅ pm-agent.md
  ✅ python-expert.md
  ✅ quality-engineer.md
  ✅ refactoring-expert.md
  ✅ reflect-reviewer.md
  ✅ repo-index.md
  ✅ requirements-analyst.md
  ✅ reuse-auditor.md
  ✅ rf-analyst.md
  ✅ rf-assembler.md
  ✅ rf-qa-qualitative.md
  ✅ rf-qa.md
  ✅ rf-task-builder.md
  ✅ rf-task-executor.md
  ✅ rf-task-researcher.md
  ✅ rf-team-lead.md
  ✅ root-cause-analyst.md
  ✅ security-engineer.md
  ✅ self-review.md
  ✅ socratic-mentor.md
  ✅ system-architect.md
  ✅ technical-writer.md
  ✅ troubleshoot-analyst.md
  ✅ workflow-reviser.md

=== Commands ===
  ✅ adversarial.md
  ✅ agent.md
  ✅ analyze.md
  ✅ auggie-review.md
  ✅ brainstorm.md
  ✅ business-panel.md
  ✅ cleanup-audit.md
  ✅ cleanup.md
  ✅ cli-eval.md
  ✅ closeout.md
  ✅ design.md
  ✅ document.md
  ✅ explain.md
  ✅ git.md
  ✅ graph.md
  ✅ help.md
  ✅ impact.md
  ✅ implement.md
  ✅ init-lite.md
  ✅ issue.md
  ✅ pm.md
  ✅ post-release.md
  ✅ pr-submit.md
  ✅ recommend.md
  ✅ reflect.md
  ✅ release-split.md
  ✅ research.md
  ✅ spec-panel.md
  ✅ swarm-wizard.md
  ✅ sweep.md
  ✅ task.md
  ✅ test.md
  ✅ troubleshoot.md
  ✅ validate-tests.md
  ✅ workflow.md
  ✅ worktrees.md

=== Hooks ===
  ✅ auggie-flag-clear.sh
  ✅ block-bare-python.sh
  ✅ codegraph-session-start.sh
  ✅ freshness-file-changed.sh
  ✅ freshness-post-read.sh
  ✅ freshness-pre-edit.sh
  ✅ freshness-session-start.sh
  ✅ freshness-subagent-start.sh
  ✅ freshness-subagent-stop.sh
  ✅ freshness-user-prompt.sh
  ✅ launch-job-identity.sh
  ✅ launch-level-guard.sh
  ✅ launch-level-pre-push.sh
  ✅ reject-workspace-writes.sh
  ✅ require-orca-worktree-agent.sh
  ✅ run-ledger-record.sh
  ✅ sc-recommend-phase0.sh
  ✅ worker-stop-guard.sh
  ✅ pragmatic-subagent.js

=== Templates ===
  ✅ workflow/05_prd_template.md
  ✅ workflow/03_project_plan_template.md
  ✅ workflow/03_component_authoring_template.md
  ✅ workflow/00_mdtm_template_simple_task.md
  ✅ workflow/01_mdtm_template_generic_task__gfdoc.md
  ✅ workflow/06_architecture_proposal_template.md
  ✅ workflow/02_mdtm_template_complex_task.md
  ✅ workflow/04_feature_brief_template.md
  ✅ workflow/changelog_template.md
  ✅ workflow/01_mdtm_template_generic_task.md
  ✅ workflow/99_mdtm_template_generic_task_old.md
  ✅ documents/prd_template.md
  ✅ documents/operational_guide_template.md
  ✅ documents/GFxAI_Master_Documentation_Template.md
  ✅ documents/tdd_template.md
  ✅ documents/agent_template_analysis.md
  ✅ documents/supplemental-doc-creation-checklist.md
  ✅ documents/agent_template_qa.md
  ✅ documents/skill_template.md
  ✅ documents/roadmap_template.md
  ✅ documents/agent_template_worker.md
  ✅ documents/release-spec-template.md
  ✅ documents/supplemental_doc_template.md
  ✅ documents/technical_reference_template.md
  ✅ documents/readme_template.md
  ✅ modularization-template-review/qa-fix-summary_template.md
  ✅ modularization-template-review/qa-task-research-alignment_report_template.md
  ✅ modularization-template-review/analyst-synthesis-review_report_template.md
  ✅ modularization-template-review/research-notes_template.md
  ✅ modularization-template-review/synthetic-dnsp-finding.contract
  ✅ modularization-template-review/INDEX.md
  ✅ modularization-template-review/qa-task-validation-structure_report_template.md
  ✅ modularization-template-review/qa-cross-source-contradictions_template.md
  ✅ modularization-template-review/track-scope-map_template.md
  ✅ modularization-template-review/claim-evidence-matrix_template.md
  ✅ modularization-template-review/qa-inventory_report_template.md
  ✅ modularization-template-review/analyst-coverage-matrix_template.md
  ✅ modularization-template-review/codebase-research_template.md
  ✅ modularization-template-review/analyst-completeness_report_template.md
  ✅ modularization-template-review/analyst-gap-analysis_template.md
  ✅ modularization-template-review/qa-lens_report_template.md
  ✅ modularization-template-review/qa-consolidated-findings_template.md
  ✅ modularization-template-review/qa-task-validation-b2_report_template.md
  ✅ modularization-template-review/qa-research-gap_report_template.md
  ✅ modularization-template-review/qa-research-evidence_report_template.md
  ✅ modularization-template-review/qa-qualitative-operational_report_template.md
  ✅ modularization-template-review/qa-qualitative-sufficiency_report_template.md
  ✅ modularization-template-review/analyst-cross-validation_report_template.md
  ✅ modularization-template-review/qa-acceptance-methodology-audit_template.md
  ✅ modularization-template-review/pipeline-complete_report_template.md
  ✅ modularization-template-review/qa-source-fidelity_template.md
  ✅ modularization-template-review/qa-research-depth_report_template.md
  ✅ modularization-template-review/web-research_template.md

=== Installer Registration ===
  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js

=== Hooks Cross-Consistency ===
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.
rc=0
--- new file: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-085242/artifacts/t5-diffstat.log ---
 ...SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md |  4 +-
 src/superclaude/core/WORKER-CONTRACT.md            |  3 +-
 tests/skills/test_worker_contract.py               | 56 +++++++++++++++++++++-
 3 files changed, 59 insertions(+), 4 deletions(-)

Codegraph context
index_state=fresh checked_at=2026-12-01T08:56:26Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-446 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-446
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. The task edits line citations in a Markdown document; no code symbol changed, and Markdown is not indexed, so there are no code dependents. Citations on those two lines that this task deliberately left alone because they belong to other rules: WC-2 `:31`, WC-4 `:32-39`, WC-8 `:40`, WC-10 `:46`, decision D1 `:12-13`, the test-file citations `:1457` `:1569`, and the brief-slot citations `:291` `:302`.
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
