# Summary: #771 Wire closeout and worktrees into the coordinator's finish, and route unfinished work

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/771
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`; remaining work is one coordinator lifecycle area, estimated over 4 and up to 16 hours)
- Effort estimate: 6 hours
- spec-route: brainstorm — The inherited worker-release permission choice remains unanswered; settle whether it needs the owner's yes before specifying the final duty. The original route's acceptance criteria already have a rule/test implementation.

## What the issue asks for

The original request was to connect post-merge closeout, unfinished-work hand-back and safe worktree cleanup to the coordinator. PRs #978 and #987 delivered the agreed design, #1012 delivered its contract rules and tests, and #1125 enabled the pull request number that activates the notice and merge check; #1149 clarified the A5 wording. Do not rebuild those parts.

What remains is the requirement folded in from closed issue #800: after closeout reports the issue done, release that issue's worker terminal, or deliberately retain it with a reason, and check the project's Run for finished workers still holding reclaimable terminals. Never release while a hand-back may still be sent, and never substitute stop or abandon. Whether this release/retain step requires the owner's yes remains an explicit open decision, not permission granted by this summary.

The current contract contains the original route but no release-or-retain duty. Scope the change to coordinator rules, relevant design/reference wording and regression tests, preserving closeout's rule that it never controls worker terminals. Full Submit still grants no merge; later standing order O5 separately permits merge and closeout of the owner's own pull requests under its stated conditions, so the issue's old blanket coordinator-merge ban is stale.

Sizing assumption: reuse existing Orca terminal-accounting operations and existing run-note/Dispatch identity, without adding a new watcher, CLI state machine or broader coordinator wave implementation. Allow 1 hour to resolve and specify the permission/order choice, 2 hours for duty/reference wording, 2 hours for positive and negative tests, and 1 hour for regression/sync checks. If executable work across another subsystem is required, re-estimate and reclassify. Installed Orca option syntax and live terminal behavior are Not known yet.

Acceptance for the remainder: a finished fixture Run accounts for each relevant worker by release or a recorded retention reason, leaves no unexplained project-owned reclaimable row, and proves no release on not-done/pending hand-back or absent required consent. Tests must preserve project/Run boundaries, repeat safety and the stop/abandon prohibition. This wording carries forward #800's done condition; it is not an owner answer to the unresolved consent choice.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` | Main edit: extend existing Post-merge finish with terminal settlement; reuse Run and Closeout identity duties, keep Not-done and cleanup safeguards. |
| `tests/skills/test_worker_contract.py` | Existing post-merge phrase checks and negative mutations are the pattern for new release/retain, scope, consent and no-premature-release tests. |
| `docs/designs/issue-closeout-coordinator-route.md` | Original route and owner answers; historical implementation-status wording must not be treated as today's missing work. Record the settlement addition and resolved permission choice here if maintained as the design. |
| `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md` | Explicitly scaffolding for the wider coordinator wave; inspect alignment if adding settlement wording, without expanding this issue into that whole wave. |
| `tests/skills/test_coordinator_protocol.py` | Companion checks if the coordinator closeout reference changes. |
| `src/superclaude/commands/closeout.md`; `docs/designs/sc-closeout.md` D15; `src/superclaude/skills/sc-closeout-protocol/refs/result.md` | Closeout reports issue/entry/Task outcomes and remaining work, but never releases/stops/abandons/messages a worker. Settlement stays outside it. |
| `src/superclaude/commands/worktrees.md`; `tests/commands/test_worktrees_command.py` | Already permits the coordinator's archive-then-retire route after the person's yes for the exact worktree; keep all removal checks and worker prohibition. |
| `src/superclaude/cli/issue_pipeline/handoff.py`; `tests/issue_pipeline/test_handoff.py` | A5 is already enabled: SUBMIT_AUTHORIZED is True. Not a remaining implementation task. |
| Project Run, worker Dispatch and coordinator run note | Release/retain must target the correct worker and project; a Task being completed is not proof its terminal has been accounted for. Persist deliberate retention reason and repeat-safe outcome. |
| Issue #800; #771 comments 7373769903 and 7377607603 | Source of the folded-in requirement and the still-open owner's-yes decision. #800 is closed by consolidation, not because settlement shipped. |
| PRs #1133 and #1165 | Respect fresh hand-back rounds and named stops, and the owner's later standing orders; do not release an agent still needed for remaining work. |

## Analysis

- [Standard-depth code analysis](analysis/analyze-WORKER-CONTRACT.md): checked fetched `origin/integration` at `6edf3355ef6b5769af343df9517d9745208374a4`; identifies the remaining settlement gap, permission decision, existing coverage and proposed verification.
- [Accuracy check](accuracy-check.md): claim-by-claim review and relevance of all eight scout PRs. Verdict: out_of_date. The broader scout PR list is capped at 200, not exhaustive.

No source changed and no tests, closeout, cleanup, terminal settlement, sync/build or GitHub writes ran. Codegraph readiness was checked, but lookup MCP and Augment tools are unavailable; analysis used read-only integration inspection and Read/Grep/Glob. Static rules and tests do not prove a live coordinator follows the route.
