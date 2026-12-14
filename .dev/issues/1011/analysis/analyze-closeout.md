# Closeout analysis for #1011 (RP-14)

## Scope and method

Standard `/sc:analyze` pass, without a depth flag, following `/home/coder/.claude/commands/sc/analyze.md`: discover the evidence surfaces, scan the claims and gate definitions, evaluate their effects, and recommend the smallest complete closeout. Target: the proposed `.dev/research/review-panel-unify/rp-14-closeout-record.md`, its existing RP-1 evidence, and the tests and inventory commands named by #1011. This is a read-only static pass, not execution of the closeout.

Baseline: fetched `origin/integration`, commit `ef96fe409731e7b41fad154bcd8bc71e208511c8`, 2026-12-02. The checkout is older, so source reads used `git show origin/integration:<path>` and searches used `git grep` on that ref. Glob was attempted but returned an execution permission error; git tree inspection supplied discovery instead. Auggie and codegraph MCP tools are not exposed in this worker. The guarded CLI readiness check found no running init/index, codegraph 1.6.2 and an up-to-date local index; that index describes the older checkout, not the requested remote ref, and was not used as evidence. No index mutation occurred.

Codegraph: index_state=fresh, checked_at=2026-12-02T10:27:47Z; degraded: graph:unlisted

Access: cli. Worktree root: `/home/coder/workspaces/worktrees/IronClaude/Coordinator`. All substantive analysis used the requested integration ref and GitHub reads, rather than graph lookups.

## Discovery: files and systems

| Surface | Verified role | Change needed for RP-14 |
|---|---|---|
| `.dev/research/review-panel-unify/rp-14-closeout-record.md` | Proposed allowed file; absent from integration | Add only this evidence record during implementation, aiming for the issue's under-150-lines estimate. |
| `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` | Merged by #1055; baseline, contract-test evidence, 13 commit fates, lost-file and deletion audits | Cite and re-check, do not rewrite historical evidence. |
| `docs/reference/review-panel-callers.md` | Merged by #1058; current caller map and ledger glossary | Read-only context. It is not evidence that the pending panel engine is implemented. |
| `tests/cli/reflect/test_panel_contract_lint.py` | Contains the new accepted-version test | Included in the existing G-A suite through tests/cli/reflect; no new test stub needed. |
| `tests/cli/reflect/test_verdict_mapping.py` | 38 test definitions on integration | Preserve; repeat the issue's count check at final gate time. |
| `Makefile`, `.github/workflows/test.yml`, `.gitignore` | Sync/lint targets, CI mirror generation, ignored mirrors | No changes. A gate run belongs in the implementing worktree, not this older shared checkout. |
| #549 and #992 D9/D11 | Owner authority for closure, branch names and no standing unification worktree | Quote exact dated answers. No new decision is needed for these cards. |
| Orca inventory, Git branches, archive | Current cleanup evidence | Capture read-only output; no deletion is part of the minimal solution. |

## Evaluation: findings and impact

### Medium: the issue's stale stop rules would block authorized planning

The issue demands a closed #1010 and a merged previous PR before starting, and its F2 says #549 is open. Today #549 is CLOSED, both RP-14 cards are answered, and the owner has lifted the sequential start rule. #1010 and #1075 are still OPEN. Following all old stop clauses literally would contradict the current task authority. Record those changes in the plan's source and preserve the distinction between permission to start and evidence sufficient to finish.

There is no tasklist for #1011 in the scout's search, and the coordinator explicitly confirms none exists. Stage is plan, then implement, not direct execution of an assumed plan. Project Status Implement in the scout does not supply the missing tasklist.

### Medium: ancestry alone is not evidence of missing content

The fresh shadow-runs range still has exactly 13 commits. The merged RP-1 record assigns written reasons to all 13, describing content that landed under other hashes through #581/#582 and moved task evidence. Gate C expressly accepts this alternative to an empty range. Its final check can be recorded now by matching the current hashes with RP-1's table and carrying the reasons forward. There is no reason to cherry-pick those commits merely to make the range empty.

This pass confirmed the same 13 hashes and read the existing accounting, but did not repeat RP-1's thousands-of-files content comparison. If the implementing pass finds changed paths or a new hash, inspect the affected rows before marking Gate C complete. Deletion of the source branch remains a separate permission decision.

### Medium: branch-only plans must not be presented as completed implementation

All nine named chain PRs are OPEN, target integration, and carry files not yet present on this integration baseline:

| PR | Child | Actual evidence currently offered |
|---|---|---|
| #1064 | #1000, RP-3 | Tasklist-experiment inventory record |
| #1067 | #1001, RP-4 | Unification decision/plan record |
| #1068 | #1002, RP-5 | Shared-finding-model plan package and review evidence |
| #1070 | #1003, RP-6 | Prose-fold/loop-test plan package and review evidence |
| #1071 | #1004, RP-7 | Stoprule-verification plan package |
| #1072 | #1006, RP-9 | Telemetry plan package |
| #1073 | #1007, RP-10 | Opt-in reflect panel-engine plan package |
| #1074 | #1009, RP-12 | Cross-caller plan package and review evidence |
| #1075 | #1010, RP-13 | Proposed none-proven retest record |

The current transition facts can be recorded without those merges. Claims that RP-4/RP-13 evidence is integrated, that plan-only children are implemented, or that the final baseline covers their changes cannot. Refresh merge states and content before final closeout; a merge of a plan package alone is not implementation proof. PRs #951 and #953 are also still open and may change gate inputs later.

### Low: completed cleanup is not an outstanding deletion task

The coordinator archived and removed issue-549-rpanel, issue-997, issue-695 and issue-998 on 2026-12-02 on the owner's typed instruction. Archive subdirectories exist under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/archive/worktree-leftovers-20261202/`; the current Orca inventory omits all four. This is a fact to record, not a problem to fix or permission to perform more cleanup.

Current `git branch -a` still includes shadow-runs locally/remotely and remote issue-997/issue-998 refs. Worktree removal and branch deletion are different actions. The old RP-1 before/after audit already documents concurrent unrelated worktree changes; do not demand byte-identical global inventory snapshots in this shared repository. Attribute changes instead.

## Transition-item readiness

| Item | Record now | Still needed before claiming final completion |
|---|---|---|
| AC4 final check | The same 13 outstanding hashes and the RP-1 written reason for each; Gate C's permitted accounting alternative | Final then-current ref/hash check and a durable RP-14 citation to the reasons. No mandatory wait for an empty log or new PR for those 13 commits. |
| AC5 | D11-a, 2026-12-02, “D11-A”: repo branch rule, no standing unification worktree; explicitly replaces AC5/AC8 | Put the settled answer into RP-14 evidence. Creating a standing worktree is not needed. |
| AC6 | Authorized archive/removal facts and current Orca/branch inventory | Put evidence in RP-14; distinguish removal from completion of any unmerged work. Do not claim that four removals alone prove the entire programme finished. |
| AC8 | D9-a, 2026-12-02, “D9-A Close it now”; #549 already closed; D11-a replaces the old standing-worktree condition | RP-14's own gate and evidence still need completion. Do not reopen #549 or impose its superseded standing-worktree rule. |
| Programme-wide evidence and G-A | Historical RP-1 baseline and existence of its contract test | Merge/check the relevant remaining implementation or evidence changes and run G-A on the actual final integration baseline. Any pending state must be explicit. |

## Recommendations: smallest complete approach

1. Write a plan for one evidence-only file. Carry the current owner answers, lifted sequencing rule, archive facts, and distinction between planning and integrated implementation into its source. No additional feature, source refactor or cleanup action is required.
2. During implementation, add a concise four-row transition table, 13-commit accounting references, dated D9/D11 quotations, the integration SHA, and inventory evidence to the allowed RP-14 record. Keep large historical artifacts in their existing locations and link them rather than duplicating them.
3. Preserve all non-goals: no deletion, no edits to the tier file, templates, stable reflect contract, Wave 4R, verdict expectations or #873/#886/#940 evidence. Do not write to #550 or other linked issues.
4. Refresh relevant PR states before the final gate. Record unmerged work as pending, not completed. Run G-A in the implementing worktree after relevant merges, and compare any failure against RP-1's clean baseline, with exact failing test ids and explanation rather than a blanket pass.
5. Posting closeout evidence and submitting a PR remain orchestrator/authorized-worker actions under the applicable owner permission. This accuracy-check worker performs neither.

## Validation plan and metrics

G-A, in the issue's required order, remains: `make sync-dev`; `make verify-sync`; `make lint`; `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`; then the verdict-definition count, at least 38. The contract-version test now exists and is covered by the suite. No code change means no new behavioral test is justified; evidence completeness, actual gate outputs and the allowed-file diff are the checks.

Observed here: 13 ancestry-only commits, 13 existing written fates, four archived/removed worktrees, nine open chain PRs, 38 verdict test definitions, two answered RP-14 cards, zero RP-14 record files on integration. Runtime performance: not applicable to the evidence-only change. No new security code surface was found; the relevant safety boundary is avoiding unauthorized deletion or disclosure in inventory evidence. Review outputs before posting for secrets and personal data.

Not run: G-A, lint, pytest, mirror synchronization, exhaustive replay of RP-1's per-file comparison, or any mutation. This pass does not assert a new baseline pass. Effort estimate for planning, record, re-checks and gate handling is 6 hours of active work; time waiting for merges is excluded.
