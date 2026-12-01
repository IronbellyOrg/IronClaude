# Summary: #590 Sweep: first live run classified 1 of 264 sessions (show cap of 50, finished workers need an unread contract)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/590
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`; remaining work is in the sweep subsystem, over 4 and up to 16 hours)
- Effort estimate: 8 hours
- spec-route: design — Medium issue with explicit “Done when” criteria; the design must reconcile the remaining unread-result wording and acceptance evidence with already merged fixes.

## What the issue asks for

Make the sweep useful on large Runs: read workers beyond the old 50-detail limit or explain every skip, handle finished workers whose contracts were not read without hiding them in the general unknown group, add regression checks, and record before/after live counts. The issue is out of date against `origin/integration` at `2eba2d81fabbfcc8e437470500e4b21cbb446237`: PR #937 already adds bounded paging, demand-sized detail reads and parallel collection, while PRs #945/#948 improve contract discovery and explain removed-worktree losses. Ordinary settled workers without parsed contracts still remain “could not determine”, so the separate wording requirement needs an explicit decision rather than an assumption that the issue is done. This check measured the original 263 unknown rows as 50 skipped worker reads, 45 read workers missing contracts, five working-rule matches overridden by tail-only uncertainty, and 163 transcript rows; zero final working labels did not mean no worker looked live. Later live evidence on a different Run is recorded under closed #766, whose owner accepted 194 lost contracts; open #954 covers preserving future contracts and must not be silently folded into this issue.

Remaining-work estimate: 1 hour to reconcile #590 with delivered fixes and related decisions, 3 hours for the unread-result wording and focused tests if retained, 2 hours for bounds/acceptance documentation, and 2 hours for an authorized live comparison and evidence review. Assumption: #590 remains a bounded sweep-only follow-up, not a new contract-storage implementation; expanding it into #954 requires a new estimate and scope review. A matched new live run for #590's original Run is Not known yet. No tests or live sweep were run by this worker.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/sweep/probes.py` | Collects pages, budgets detail reads, records skipped sources and reads contracts. Default shows are now sized from worker demand; five threads, a 90-second budget and 50-page bound remain. One docstring still quotes the obsolete fixed cap. |
| `src/superclaude/cli/sweep/models.py` | Shared relative contract-path rules, fixed class names, and observation/source records. No separate completed-but-unread class currently exists. |
| `src/superclaude/cli/sweep/classify.py` | Matches contracts to workers and assigns labels. Normal finished results require a parsed contract; missing contracts retain the unknown fallback. Tail-only uncertainty no longer overrides a proved finished match, but still affects other cases. |
| `src/superclaude/cli/sweep/report.py` | Renders text and JSON, per-source reasons and incomplete-list warnings. Any retained unread-result wording must be consistent across outputs without implying admission or safe closure. |
| `src/superclaude/cli/sweep/commands.py` | Validates `sweep run`, creates the default budget and publishes the report. Explicit `--run` bypasses the newer ledger fallback. |
| `src/superclaude/cli/sweep/ledger.py` | Adjacent Run selection and storage, not a missing-contract reader or the collector paging fix. Preserve its legitimate separate persistence. |
| `tests/sweep/test_probes_allowlist.py` | Existing >50-worker, 101/250-worker paging, threaded equality, gap reporting, contract-path and removed-worktree checks should be reused, not duplicated. |
| `tests/sweep/test_classify.py` | Pins both the tail-only finished exception and today's missing-contract unknown fallback. Extend or revise only after the wording decision. |
| `tests/sweep/test_report.py`, `tests/sweep/test_cli_contract.py`, `tests/sweep/test_readonly.py` | Text/JSON, public command behavior and read-only boundaries for regression validation. |
| `src/superclaude/commands/sweep.md`, `src/superclaude/skills/sc-sweep-protocol/SKILL.md`, `src/superclaude/core/WORKER-CONTRACT.md` | Installed command/skill and WC-16 coordinator behavior; retain the five-minute minimum and no autonomous cleanup or retry from a label. |
| `/home/coder/workspaces/IronClaude/.dev/sweeps/20261117-065633-sweep.md` | Original 264-row baseline; distinct-ID evidence was measured from its classification section, with overlap explained in the analysis. Earlier linked `20261117-054100-sweep.md` also exists. |
| [PR #937](https://github.com/IronbellyOrg/IronClaude/pull/937), [PR #945](https://github.com/IronbellyOrg/IronClaude/pull/945), [PR #948](https://github.com/IronbellyOrg/IronClaude/pull/948) | Delivered scale, finished/tail and contract-path fixes; do not reimplement the former fixed-50/single-page behavior. |
| [Issue #766](https://github.com/IronbellyOrg/IronClaude/issues/766), [issue #954](https://github.com/IronbellyOrg/IronClaude/issues/954) | #766's published live result is 1 finished/343 unknown report rows on a 195-worker Run; its accepted historical losses are not recoverable work here. #954 proposes future contract retention and a checked sweep fallback; it is not implemented behavior in this baseline. |
| [Parent #534](https://github.com/IronbellyOrg/IronClaude/issues/534), [program #339](https://github.com/IronbellyOrg/IronClaude/issues/339) | Sweep follow-up and orchestration context. Keep accepted FIN-F7/D-01 limitations outside this change; finishing #590 does not close the parent tracker. |

Baseline caution: the Coordinator working copy is older than the inspected default branch. Validate or implement against the default-branch fixes, not the stale local source. Existing tests were inspected, not executed; related live results are attributed to published records rather than a new runtime observation.

## Analysis

- [Standard-depth sweep analysis and original cause split](analysis/analyze-sweep.md)
- [Accuracy check and claim-by-claim evidence](accuracy-check.md)

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261201-052035 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261201-052035/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-590/.dev/reflect/pre-issuesummary-20261201062942-r2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issueSummary-20261201-072658 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261201-072658/)
- Review report: .dev/reflect/pre-issuesummary-20261201062942-r2/re-review-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-issueSummary-20261201-073231 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261201-073231/)
- Review report: .dev/reflect/pre-issuesummary-20261201062942-r2/re-review-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
