# Summary: #773 Let `/sc:issue` set up everything an issue needs for the watcher except the approval

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/773
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`; 14 hours in the issue-preparation area, with watcher/coordinator and approval policy unchanged)
- Effort estimate: 14 hours
- spec-route: design — the issue states acceptance criteria for one-invocation setup and leaving Approved untouched, and the December owner answer bounds the permitted setup operations

## What the issue asks for

Let an agent prepare an issue through create or claim after the owner's actual chat yes: assign it, apply the watcher trigger label, set its Project Status and set its Pipeline. Leave Approved to Clay and never invent a per-issue grant or approval. The 2 December owner comment accepts those four setup actions, accepts the shared-login decision for now through #722, and folds the separate whole-chain review into #777; it does not authorize this read-only check to perform them. The remaining design questions are which Project/field configuration the command uses, how missing Project membership is handled, and whether the chosen less-than-admin login can perform the writes.

The feature remains unimplemented at `origin/integration` commit `6edf3355ef6b5769af343df9517d9745208374a4`. The body is out of date about pending owner choices, #698's assignee approval shortcut, completion-only Status movement, the list of acting Statuses and its master-based work sequence. Preserve today's Implement/Ready, Full Submit and coordinator-handoff behavior; use integration for implementation and submission, not the body's historical master instructions.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/commands/issue.md` | Extend setup options and allowed writes without overloading --pipeline's existing launch-level meaning. |
| `src/superclaude/skills/sc-issue-protocol/SKILL.md` | Wire setup in both modes while keeping all outward writes with the authorized orchestrating session. |
| `src/superclaude/skills/sc-issue-protocol/refs/create.md` | Create currently makes no assignment and must retain related-issue/dependency checks. |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md` | Claim already assigns @me and must retain open-blocker, estimate, stage and handoff behavior. |
| `src/superclaude/skills/sc-issue-protocol/refs/labels.md` | Currently allows only mode/type/Complexity classification, no watcher setup. |
| `src/superclaude/skills/sc-issue-protocol/scripts/` | Candidate home for one shared validated setup helper; none exists today. |
| `src/superclaude/cli/issue_pipeline/complete.py` | Reference for bounded live Project-item selection and Status field/option discovery; keep its completion/advance role unchanged. |
| `src/superclaude/cli/issue_watch/defaults.py`, `cycle.py` | Existing repository-to-Project defaults map, trigger label and validated per-repo Project id; configuration references, not change targets. |
| `src/superclaude/cli/issue_watch/github.py`, `repo_init.py`, `launch.py` | Read-only discovery, repository-label initialization and current Status/Pipeline values; do not change watcher behavior. |
| `src/superclaude/core/WORKER-CONTRACT.md` | Preserve real consent, issue-grant and coordinator-owned write boundaries; no approval-policy redesign. |
| `tests/commands/test_issue_command.py`, `tests/skills/test_issue_protocol.py` | Pin both command paths and write limits; add fake-runner helper tests in the existing skill test area. |
| `tests/issue_watch/test_security_invariants.py`, `tests/issue_pipeline/test_complete.py` | Regression checks for read-only watcher and existing Status writer. |
| #722, #698, #777 | Shared-login risk accepted for now; #698 closed with release/approver fixes; #777 owns the chain review. |

Estimate breakdown: 2 hours design/config decisions, 5 helper/wiring, 4 tests, 2 docs/sync/review fixes, 1 authorized test-issue trial = 14 hours. Assumption: this remains one bounded issue-preparation area, does not change who can approve, and does not modify watcher/coordinator internals. If it grows into consent-policy or multi-subsystem work, reclassify as complex. Project setup details and non-admin permissions are Not known yet; the live trial requires separate authorization.

## Analysis

- [Standard code analysis](analysis/analyze-sc-issue-protocol.md)
- [Accuracy check and merged-PR relevance](accuracy-check.md)

The analysis followed the installed `/sc:analyze` command without a depth flag. Graph CLI readiness was fresh, but graph MCP and Auggie lookup tools were unavailable; verification used Git-ref source reads/searches and Read/Glob/Grep. No tests, live writes or permission trials ran. The truncated scout lookup supplied ten selected PRs, all checked individually; this is not an exhaustive history review.
