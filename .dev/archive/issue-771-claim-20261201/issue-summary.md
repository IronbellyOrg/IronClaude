# Summary: #771 Wire closeout and worktree cleanup into the coordinator's finish, and route unfinished work

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/771
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`)
- Effort estimate: 12 hours
- spec-route: design — Medium scope with stated acceptance criteria for the recipient, merged-versus-closed trigger, permission-safe cleanup and rule tests; resolve the open choices in the design before implementation.

## What the issue asks for

Define what happens after a person merges an issue's pull request: who runs closeout, who receives unfinished criteria, and who handles safe worktree cleanup. The route must distinguish a merged pull request from one closed without merging, must never merge on its own, and must not invent removal permission. The gap remains, but the old line numbers and end-at-complete description are stale: default-branch duties now include stage movement and continuation. Reconcile the new route with existing human lessons/closeout/unpin/cleanup instructions.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `origin/integration` at `2eba2d81fabbfcc8e437470500e4b21cbb446237` | Verified baseline; important files differ from this master-derived checkout. Do not plan from the issue's old master snapshot. |
| `src/superclaude/core/WORKER-CONTRACT.md` | Main change surface: Issue pipeline duties now at 310-327, completion at 321, followed by stage/continuation rules. Never-as-worker list remains at 23; Full Submit's no-merge rule moved to 264. Preserve per-issue grants, plan freezes and admission rules. |
| `src/superclaude/commands/closeout.md` | Explicit person/orchestrator entry point; acts only after MERGED, settles issue/report/task, never starts missing work or runs as a worker. |
| `src/superclaude/skills/sc-closeout-protocol/refs/result.md` and `scripts/settle.sh` | Actual not-done interface: settled/left_open, handback remaining, criteria and temporary verdict path. Caller must preserve criteria needed later. |
| `docs/designs/sc-closeout.md` | D22 remains at line 78; design-era orchestrator assumptions do not grant new merge authority. |
| `src/superclaude/commands/worktrees.md`, `scripts/worktree_cleanup.py`, `scripts/worktree_cleanup_orca_automation.md` | Person-only cleanup, eight checks, evidence preservation and typed apply. Archive writes without apply but never removes. Repository automation definition remains off/opt-in; live enablement was not checked. |
| `src/superclaude/core/HOW-WE-WORK.md` | Human route now says lessons, closeout, unpin, then person-controlled archive/retire/apply. Include in reconciliation. |
| `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | Guide mirror exists. No WORKER-CONTRACT or Issue pipeline duties mirror was found. |
| `src/superclaude/cli/issue_pipeline/{claim_status,complete,cli}.py` | Live approval/status reads, stage-keyed results, In review completion and adjacent stage moves; not closeout-result consumers. |
| `src/superclaude/cli/issue_watch/{record,github,cycle,predicates}.py` | Claim/approval/launch records and approved status moves, not a merged-PR feed. Implement re-arm is not post-merge hand-back. |
| `src/superclaude/commands/sweep.md`, `src/superclaude/cli/sweep/{probes,classify}.py` | Read-only local/Orca observations; no GitHub merged-versus-closed query. Sweep/store alone cannot supply the proposed trigger. |
| `tests/skills/test_worker_contract.py` | Extend current stage-aware tests; retain Full Submit, worker and grant boundaries. |
| `tests/commands/test_worktrees_command.py` | Preserve person-only entry, typed apply and archive's non-removal write exception. |
| `tests/core/test_how_we_work_worktree_policy.py` | Relevant if agreed policy changes the human cleanup route or mirrored guide. |
| #716 C16-C19; #674; #761 | Coordinator/hand-back overlap, separate closeout findings and source gap check. All remain open; #771's comments do not settle its choices. |

Acceptance criteria: name the closeout/cleanup owner in coordinator duties; define a merged-versus-closed trigger that never merges; name the not-done recipient and next step; preserve cleanup checks and typed apply; cover the route with rule tests. Decisions still needed: post-merge initiator, new Task versus note to the person for missing work, and how person-only cleanup is presented. Alternatives in the issue are not approvals.

Estimate basis: 3 hours design/decision pass, 3 contract/documentation, 4 positive/negative rule tests, 2 regression checks and read-only walkthrough = 12 hours. Medium follows the over-4-to-16-hour rubric for one coordinator-workflow area. Assumption: existing interfaces remain, removal stays with the person, and no new event service, scheduler, cleanup authority or watcher/closeout redesign is added. If the chosen design requires execution machinery across multiple subsystems, re-estimate and classify Complex before implementation.

## Analysis

- [Default-depth code analysis and verification guidance](analysis/analyze-WORKER-CONTRACT.md).
- Accuracy verdict: out_of_date; feature still needed. The analysis explains new stage duties, human cleanup policy and the missing merge trigger/recipient.
- Followed the installed analyze command without a depth override. Codegraph was fresh via CLI only; lookup MCP and Augment were unavailable, so analysis used Grep/Glob/Read and read-only git inspection. No tests or live actions ran.
