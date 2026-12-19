# Summary: #1011 [Review Panel RP-14] Closeout of #549 transition items

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1011
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`; over 4 and up to 16 hours, one evidence-closeout area, not implementation across the review subsystems)
- Effort estimate: 6 hours
- spec-route: design — Medium with stated acceptance criteria: one closeout record, Gate C, inventory evidence and G-A baseline checks.

## What the issue asks for

Create a durable record for #549's remaining transition items: AC4's final research-commit check, AC5's worktree requirement, AC6's old-worktree cleanup and AC8's close rule. #549 already closed on 2026-12-02 under D9-a, “D9-A Close it now”; D11-a, “D11-A”, replaces AC5/AC8 with the repository branch rule and no standing unification worktree. The RP-1 accounting and contract test are already merged, so its 13 written commit reasons can be cited now; the coordinator also archived and removed issue-549-rpanel, issue-997, issue-695 and issue-998 on 2026-12-02 on the owner's typed instruction, which is completed cleanup to record, not a new problem. No tasklist exists for #1011, so the claim starts at stage plan, then implement; the owner lifted the previous-child-must-close start rule. Final programme-completion claims and the final baseline must still distinguish current integration evidence from unmerged plans or records.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/research/review-panel-unify/rp-14-closeout-record.md` | The one allowed implementation file, new on integration. Target is an evidence-only record, estimated under 150 changed lines. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` | Read from origin/integration, not the older checkout: merged by #1055; supplies all 13 commit fates, the historical G-A run and deletion audit. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/cli/reflect/test_panel_contract_lint.py` | Integration already contains RP-1's accepted-contract-version test; the G-A suite includes it. No new test implementation is needed for this evidence record. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/cli/reflect/test_verdict_mapping.py` | Integration has 38 test definitions; preserve expectations and repeat the minimum-count check at closeout. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/reference/review-panel-callers.md` | Merged RP-2 caller evidence (#1058); does not prove pending engine or workflow work is implemented. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/archive/worktree-leftovers-20261202/` | Contains archived leftovers from the four authorized worktree removals. The permission/date come from the coordinator's task context; directory presence and current inventory were checked independently. |
| #549; parent #992 cards D9/D11, settled rows S10/S13 | Authoritative dated owner answers and transfer of the old close rule. No unanswered D9/D11 decision remains. |
| Gate C; `origin/integration..origin/ironbelly/shadow-runs` | Gate C is RP-14's closeout checklist, not RP-4's Gate P. The range still lists the same 13 hashes; each already has a written reason in RP-1. An empty ancestry log is not required when reasons are recorded. |
| `orca worktree list`; `git branch -a` | Current read-only inventory evidence. Four removed worktrees are absent; surviving branch refs are not permission to delete them. Capture fresh output for closeout. |
| G-A: synchronization, lint and selected pytest suites | Run in the implementing worktree on the actual final baseline. Historical RP-1 success is not a new RP-14 pass. PRs #951/#953 remain open and may change gate inputs. |
| Open PRs #1075, #1074, #1073, #1072, #1071, #1070, #1068, #1067, #1064 | All target integration; their files are branch-only today. #1075 is RP-13's proposed record, #1067 RP-4's plan record and #1064 RP-3's inventory; several others contain only plan packages, not implementations. Starting RP-14 no longer requires their predecessor to close, but final claims cannot treat these changes as merged or implemented. |

AC4's existing accounting, AC5/AC8's replacements and AC6's authorized removal evidence can all be recorded now. RP-14's own record, evidence posting, final fresh gate output and any claims relying on remaining chain changes are still outstanding. Nothing in this scope requires deleting another worktree or branch, creating a standing unification worktree, changing review code or touching #550.

The 6-hour estimate covers planning and evidence reconciliation (2 hours), the concise record and inventories (1 hour), and final gate checks, baseline comparison and review handling (3 hours). Waiting for other PRs is excluded; implementation of those other issues is not part of this estimate. Accuracy verdict: out_of_date against origin/integration `ef96fe409731e7b41fad154bcd8bc71e208511c8`. No runtime gate was executed by this worker.

## Analysis

- [Closeout analysis](/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1011/analysis/analyze-closeout.md): current transition readiness, pending merge evidence, scope boundaries and validation plan. Codegraph/Auggie MCP were unavailable; the pass used remote-ref Git inspection and GitHub reads, with a guarded CLI readiness check only.
- [Accuracy check](/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1011/accuracy-check.md): claim-by-claim evidence, merged-PR relevance and current owner authority.
