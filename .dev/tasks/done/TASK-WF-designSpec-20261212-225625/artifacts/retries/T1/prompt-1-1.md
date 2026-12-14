ea4a1d5f8bb053d72ca1a0e99273340466b6af47
Review one task for spec compliance.

Task brief: ## Task 1: Bring the branch up to date and create the map skeleton with its header block

Run `git fetch origin`, then rebase the branch onto `origin/integration` (the branch has no commits of its own and the worktree is behind `origin/integration`), and record the full SHA of `origin/integration` as the stamp. Check the file name is still free: `git ls-tree --name-only origin/integration docs/designs/` must not list `issue-watcher-chain-map.md`, and `gh pr list --repo IronbellyOrg/IronClaude --state open --search "chain-map"` must show no pull request adding it. If the name is taken, use `docs/designs/issue-watcher-lifecycle.md` and say so in the change log.

Create `docs/designs/issue-watcher-chain-map.md` stub-first, then fill the header. Use exactly these headings in this order (merged spec section 3, rule ST-9): the title as the single H1; `## Status and how to read this map`; `## Pieces`; `## Phase 1: Filing and setup`; `## Phase 2: Approval`; `## Phase 3: Watcher claim`; `## Phase 4: Handoff to the coordinator and adoption`; `## Phase 5: Work and plan approval`; `## Phase 6: Review, push and merge`; `## Phase 7: Closeout and cleanup`; `## Cross-cutting pieces`; `## Label counts and coverage`; `## Registers: built since filing and open proposals`; `## Proposed order for the remaining gaps, for Clay's decision`; `## Open decisions`; `## Whole-chain review asked of #773 and gap 7`; `## Conflicts between sources`; `## Limits and what is UNVERIFIED`; `## Change log`.

Fill `## Status and how to read this map` (at most 15 lines, merged spec rule ST-2) with: the write date, the stamp SHA and the date issue states were read; author Ryan and decider Clay as recorded in the owner answer of 2026-12-02 on issue #777; one purpose paragraph; the three labels with one-line definitions (merged spec rules LB-2 to LB-4); the sentence that the map is documentation only; the sentence that R38 (A) to (D) is the baseline and the approval gates are kept, with the qualifier that later dated standing orders in `src/superclaude/core/WORKER-CONTRACT.md` narrow part (D) (rule LB-12); the sentence that the chain from filing to merge has not been shown to run end to end; relative links to `issue-watcher.md`, `issue-watcher-status-pipelines.md`, `issue-closeout-coordinator-route.md`, `issue-watcher-live-test.md`, `issue-watcher-setup.md` and a path to `src/superclaude/core/WORKER-CONTRACT.md`, each described as a source and none edited; the review-trigger line and the working-assumption sentence about the file location (rules OD-7 and DL-3).

Covers: REQ-777004

Acceptance criteria:
- The branch contains `origin/integration` at the recorded stamp (`git merge-base --is-ancestor <stamp> HEAD` exits 0) and `git status --porcelain` shows no tracked change other than the new file.
- `docs/designs/issue-watcher-chain-map.md` exists, has exactly one H1, and its headings equal the 19 strings above in that order (a `grep -n '^#'` listing shows it).
- The header block is at most 15 lines and holds all nine items named above; it says R38 and the approval gates are kept and that the chain has not been shown to run end to end.
- The file contains no `/home/` path and no link to any repository other than `IronbellyOrg/IronClaude`.

AC ids (in source order):
- T1.AC1: The branch contains `origin/integration` at the recorded stamp (`git merge-base --is-ancestor <stamp> HEAD` exits 0) and `git status --porcelain` shows no tracked change other than the new file.
- T1.AC2: `docs/designs/issue-watcher-chain-map.md` exists, has exactly one H1, and its headings equal the 19 strings above in that order (a `grep -n '^#'` listing shows it).
- T1.AC3: The header block is at most 15 lines and holds all nine items named above; it says R38 and the approval gates are kept and that the chain has not been shown to run end to end.
- T1.AC4: The file contains no `/home/` path and no link to any repository other than `IronbellyOrg/IronClaude`.
Global constraints: ## Constraints

- Documentation only: change no code, test, gate or behaviour. The only repository file this plan adds outside the plan package is `docs/designs/issue-watcher-chain-map.md`. Do not edit `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher-zero-setup-coder-handoff.md`, `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md`, `docs/user-guide/commands.md` or `src/superclaude/core/HOW-WE-WORK.md` (all pinned by docs tests or owned by other issues).
- The map keeps the merged R38 design and the approval gates (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, row R38 and the section "Gates that stay manual"). It never describes removing a gate R38 keeps.
- Read every cited file with `git show <stamp>:<path>` at one recorded full SHA, never a branch name. The committed map contains no `/home/` path, no `.dev/issues/` path, no sync-mirror path, no story decision number and no link to any repository other than `IronbellyOrg/IronClaude`.
- Every `gh` call names `--repo IronbellyOrg/IronClaude`. Post nothing on any issue, close nothing, file no issue, pass no Orca link flag, and never touch the public upstream parent repository.
- The rule ids (ST-, LB-, IN-, PB-, PL-, EV-, PR-, OD-, G7-, CF-) quoted in `./source.md` refer to `.dev/brainstorms/20261211-173532-watcher-coordinator-chain-map/merged-requirements.md`. Read the section a task names there before applying a rule.
- Do not stage or commit anything under `.claude/` or `.dev/issues/`.
Start sha: ea4a1d5f8bb053d72ca1a0e99273340466b6af47
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-chain-map.md b/docs/designs/issue-watcher-chain-map.md
new file mode 100644
index 000000000..10948b571
--- /dev/null
+++ b/docs/designs/issue-watcher-chain-map.md
@@ -0,0 +1,84 @@
+# Issue watcher and coordinator chain map: from filing to merge
+
+## Status and how to read this map
+
+- **Status:** written 2026-12-12 from `origin/integration` at `258b94143431ae099a97ab6131aa32bd3b0b9f8f` (the stamp); issue and pull request states read on 2026-12-12 and re-read before the pull request opens.
+- **Who:** Ryan writes the map and Clay decides what to cut (owner answer of 2026-12-02 on issue #777).
+- **Purpose:** one place that shows every step a person must do or remember for one issue, from filing to merge, and which of those steps a built mechanism already does.
+- **Label `automatic`:** once the step before it is done, no person acts for this step on the normal path; a built mechanism does it.
+- **Label `manual by design`:** a person acts, and a recorded ruling says that is intended.
+- **Label `manual by gap`:** a person acts, no ruling says they should, and a mechanism that would do the step is missing, unscheduled or defective.
+- **Scope:** documentation only. The map changes no behaviour, gate, code or test, and it builds no filed proposal.
+- **Baseline kept:** R38 (A) to (D) in the [requirements file](../../.dev/releases/backlog/issue-watcher-zero-setup/requirements.md) and the approval gates stay as ruled; later dated standing orders in [WORKER-CONTRACT.md](../../src/superclaude/core/WORKER-CONTRACT.md) (O5 of 2026-12-02 on merging the owner's own pull requests, O9 of 2026-12-04 on ending a finished worker's terminal) narrow part (D), and both texts are shown where they differ.
+- **Not proven:** the chain from filing to merge has not been shown to run end to end; the one full-chain run recorded observed part of it.
+- **Sources (read, none edited):** [issue-watcher.md](issue-watcher.md), [issue-watcher-status-pipelines.md](issue-watcher-status-pipelines.md), [issue-closeout-coordinator-route.md](issue-closeout-coordinator-route.md), [issue-watcher-live-test.md](issue-watcher-live-test.md), [issue-watcher-setup.md](issue-watcher-setup.md) and [WORKER-CONTRACT.md](../../src/superclaude/core/WORKER-CONTRACT.md).
+- **Review trigger:** open (question 3 of the Open decisions). Proposed answer: re-review after #773, #776, #770, #775 and #772 are built; this is not confirmed on the issue.
+- **Location:** this file's place under `docs/designs/` is a working assumption pending question 2 of the Open decisions.
+
+## Pieces
+
+To be filled by the glossary task of this plan.
+
+## Phase 1: Filing and setup
+
+To be filled by the phase tables task of this plan.
+
+## Phase 2: Approval
+
+To be filled by the phase tables task of this plan.
+
+## Phase 3: Watcher claim
+
+To be filled by the phase tables task of this plan.
+
+## Phase 4: Handoff to the coordinator and adoption
+
+To be filled by the phase tables task of this plan.
+
+## Phase 5: Work and plan approval
+
+To be filled by the phase tables task of this plan.
+
+## Phase 6: Review, push and merge
+
+To be filled by the phase tables task of this plan.
+
+## Phase 7: Closeout and cleanup
+
+To be filled by the phase tables task of this plan.
+
+## Cross-cutting pieces
+
+To be filled by the phase tables task of this plan.
+
+## Label counts and coverage
+
+To be filled by the glossary task of this plan.
+
+## Registers: built since filing and open proposals
+
+To be filled by the registers task of this plan.
+
+## Proposed order for the remaining gaps, for Clay's decision
+
+To be filled by the decisions task of this plan.
+
+## Open decisions
+
+To be filled by the decisions task of this plan.
+
+## Whole-chain review asked of #773 and gap 7
+
+To be filled by the decisions task of this plan.
+
+## Conflicts between sources
+
+To be filled by the decisions task of this plan.
+
+## Limits and what is UNVERIFIED
+
+To be filled by the decisions task of this plan.
+
+## Change log
+
+- 2026-12-12: map created at stamp `258b94143431ae099a97ab6131aa32bd3b0b9f8f` (file name `issue-watcher-chain-map.md` was free at the stamp; the one open pull request that matched the search "chain-map", #1326, adds no file under `docs/designs/`).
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
