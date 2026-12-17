# Summary: #773 Issue setup code analysis

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/773
- Type: feature
- Complexity: medium (one issue-preparation area; watcher, completion and approval systems are references, not change targets)
- Effort estimate: 14 hours
- spec-route: design — explicit acceptance criteria and a recorded owner answer bound the remaining work

## What the issue asks for

This is the standard `/sc:analyze` pass, following the installed command without a depth flag. Add permitted preparation to issue create and claim while preserving the owner-only Approved step and the existing watcher/coordinator design. The whole-chain review is now #777's work, not an additional implementation target here.

Source baseline: `origin/integration` at `6edf3355ef6b5769af343df9517d9745208374a4`, fetched during this check. Source inspection used `git show origin/integration:<path>` and `git grep` on that ref. This file uses the issue-summary template as its outer structure, with the analysis command's findings and recommendations under Analysis; the issue protocol supplies no separate analysis-report template.

Codegraph: index_state=fresh, checked_at=2026-12-04T05:36:14Z; degraded: graph:unlisted

Access: cli (version 1.6.2; guarded status reported this Coordinator worktree's index up to date). Worktree root: `/home/coder/workspaces/worktrees/IronClaude/Coordinator`. MCP graph lookups and Auggie were not listed in this worker's tools. No graph lookups ran; the graph indexes the checkout, not the remote revision, so Git-ref source reads are the authority here. Read/Glob/Grep supplied the fallback inspection. No source edit, dynamic analysis, permission probe or test execution ran.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/commands/issue.md` | Options and limits still expose no watcher-preparation operation; --pipeline already means claim execution level. |
| `src/superclaude/skills/sc-issue-protocol/SKILL.md` | Create/claim share orchestration and keep drafting workers read-only. |
| Protocol `refs/create.md`, `refs/claim.md`, `refs/labels.md` | Create forbids self-assignment; claim assigns @me but changes no classification fields; neither prepares Status/Pipeline/trigger. |
| Protocol `scripts/` | Existing validated helper pattern; no initial Project setup helper found. |
| `src/superclaude/cli/issue_pipeline/complete.py` | Reference for input validation, bounded Project reads, ambiguity refusal and resolving actual Status field/option IDs. Its advance verb has a closed transition set, not Backlog setup. |
| `src/superclaude/cli/issue_watch/defaults.py`, `cycle.py` | Existing defaults projects map, trigger label and validated per-repo Project id are configuration candidates. |
| `src/superclaude/cli/issue_watch/github.py`, `repo_init.py`, `launch.py` | Read-only discovery, repository-label creation, and current Status/Pipeline vocabulary respectively. Reference only. |
| `src/superclaude/core/WORKER-CONTRACT.md` | Actual owner consent, grant rows, coordinator-owned writes and durable handoff must remain distinct from setup. |
| `tests/commands/test_issue_command.py`, `tests/skills/test_issue_protocol.py` | Existing command and protocol contract checks. |
| `tests/issue_pipeline/test_complete.py`, `tests/issue_watch/test_security_invariants.py` | Regression references for Status moves and watcher write boundaries. |

## Analysis

### Discover and scan

The main area is a Markdown command/skill backed by Python helper scripts. Its immediate callers are the manual issue command and watcher-generated claims. A setup addition reaches create and claim orchestration, option validation, the classification limits and helper tests; it must not alter watcher discovery, coordinator adoption or plan approval. All body-listed component paths exist at the checked revision. No setup helper or Pipeline mutation was found in the inspected shipped command/CLI paths.

Existing behavior gives several reusable pieces: claim assignment, create read-back reporting, a defaults map of repository to Project, and completion's selection of exactly one live Project item. It does not yet provide a complete shared helper for initial item membership, Status and Pipeline discovery, label application and verification. Whether setup should add a missing Project item or refuse it is Not known yet.

### Evaluate: prioritized findings

1. **High — requested preparation remains absent.** The issue command's Boundaries restrict field writes to Complexity, create explicitly does not assign, and labels refs say claim changes no label/type/field. The December owner answer accepts setup operations, but the command still cannot perform the requested one-invocation workflow. Update the mutually dependent command/skill/ref rules together rather than adding a helper nobody calls.
2. **High — approval must not be inferred from preparation.** The owner comment reserves Approved for Clay. Existing watcher and plan approval checks have distinct roles; selecting Full Submit does not itself approve an issue. Keep Approved absent from every setup mutation and retain owner-consent/grant checks. This is a boundary to preserve, not evidence of a newly discovered exploitable vulnerability.
3. **Medium — configuration and failure behavior are not specified.** A Project map and live Status-ID lookup already exist, but which precedence the new command uses, how it handles missing Project membership, and how it resolves Pipeline options need design. Reuse validated values and resolve real field/option IDs. Refuse ambiguity and unreadable data before writing; report each partial result and verify read-back.
4. **Medium — stale scope could duplicate shipped work.** Implement and Ready now exist, Full Submit is live, worker start uses a coordinator handoff, and #698 is closed with its checks shipped. #777 owns the chain review. Do not reimplement these routes or use the body's master-based submission sequence.
5. **Low — negative historical claims are not proof.** A prior absence of a whole-chain review or a complete duplicate search was not established by this pass. PR #861 is closed unmerged and its linked findings path is absent from integration. Treat those as historical context.

### Recommend: smallest complete approach

1. Design only the missing issue-preparation path, using the December answer as policy evidence. Settle Project configuration, item membership, permitted requested Statuses and the setup interface. Do not reuse --pipeline for a second meaning or change existing claim-level semantics.
2. Add one validated helper in the protocol scripts area and wire both create and claim to it at the proper orchestration point. Preserve existing duplicate/dependency/blocker gates. The helper may share established validation patterns but should not broaden complete.advance's allowed transitions or teach the watcher to write.
3. Explicitly require the user's actual setup request; do not interpret every watcher-generated claim as permission to change its source fields. Keep setup and grant recording separate unless an actual owner yes covers both. The exact consent representation is a design assumption to settle, not an invented approval token.
4. Make repeat setup safe. Read current state, apply only requested differences, verify assignment/label/Status/Pipeline, report denied/missing writes honestly and leave existing approval unchanged. A partial failure must not be reported as fully ready.
5. Verify with fake GitHub runners before any separately authorized test-issue trial. The less-than-admin permission question is unresolved until that trial; this static pass cannot answer it.

### Test and review plan

Add helper tests for both entry paths, repeated calls, invalid repo/Project/field/option, missing or duplicate live items, denied writes, partial success and failed read-back. Cover Backlog-to-Research when explicitly requested and the agreed current vocabulary including Full Submit. Assert every setup mutation leaves Approved untouched and never records a grant without real consent evidence. Add command/protocol checks for the new interface and unchanged --pipeline meaning. Keep watcher security, completion, existing related-issue checks, claim blockers and handoff tests passing.

Recommended implementation gates: focused command/skill/helper tests, existing watcher security and completion tests, then `uv run pytest`, `make lint`, `make sync-dev` and `make verify-sync`. These are proposed checks, not executed results. Live verification requires separate authorization on a test issue under the chosen login, with read-back of the four setup values and unchanged Approved.

### Metrics and limits

Static finding count: 2 High, 2 Medium, 1 Low. No measured runtime/performance result or code-coverage percentage is available. The risk is correctness and unwanted outward writes, not a demonstrated CPU or memory bottleneck; bounded reads/timeouts and avoiding needless writes are the relevant performance considerations. No security scan beyond the touched static boundaries ran. The scout's PR lookup was truncated at 200 and ten selected PRs were checked individually; no exhaustive historical-review claim is made.

Estimated remaining work: 2 hours design/configuration decisions, 5 hours shared helper and wiring, 4 hours fake-runner/regression tests, 2 hours docs/sync/review corrections, 1 hour separately authorized permissions/read-back trial: 14 hours total. This assumes a bounded issue-preparation change, unchanged authorization policy and no watcher/coordinator redesign. Broader consent-policy or cross-subsystem changes require reclassification as complex.
