# [BUG] WC-18 states a peer discovery route and a reply wait that issue 1091 could not verify (follow-up of #1091)

## Issue body

<!-- /sc:issue bug template (simple) -->

## Bug Summary

WC-18's peer discovery and reply-wait wording needs a separate follow-up to match the evidence recorded by #1091, with the four exact-phrase test pins updated in the same change. [VERIFIED: `src/superclaude/core/WORKER-CONTRACT.md:391`, `:395`; research index in the #1091 worktree `docs/designs/peer-coordinator-checks.md:73-87`.]

## Environment (OS, version)

- OS: Linux (session environment; exact version not established by the codebase pass).
- Version: Coordinator branch, inspected 2026-12-11; package version Not known yet.

## Current Behavior

[VERIFIED] The contract requires listing sessions through Orca or ListAgents and permits human fallback after a reasonable wait (`src/superclaude/core/WORKER-CONTRACT.md:391`, `:395`). The guide and its plugin mirror repeat both (`src/superclaude/core/HOW-WE-WORK.md:387`, `:391`; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:387`, `:391`).

[VERIFIED] The #1091 research classifies discovery as stating a route before its inconclusive check, but classifies the reasonable-wait text as an open or example mention, not as a fixed duration; no reply-wait duration was found (`issue-1091` worktree `docs/designs/peer-coordinator-checks.md:84-87`; `docs/designs/peer-coordinator-reply-wakeup-check.md:95-102`).

## Expected Behavior

Reword both clauses in all three copies to match #1091's merged recorded checks, without introducing an unsupported discovery route, fixed wait, wake-up guarantee or permission-mode claim. Preserve the other peer-question safeguards (`src/superclaude/core/WORKER-CONTRACT.md:392-396`).

## Acceptance Criteria

- [ ] Wait until #1091's evidence files are merged, then use their actual findings and limitations to reword both clauses consistently in the three rule files.
- [ ] Update all four exact-phrase pins in the same change (`tests/skills/test_worker_contract.py:729`, `:788`; `tests/core/test_how_we_work_routing_table.py:1005`, `:1018`); preserve unrelated safeguards.
- [ ] A new or changed test fails against today's wording and passes with the correction; focused tests, regression suite, lint and sync checks pass.

## Steps to Reproduce

1. Read the two clauses at `src/superclaude/core/WORKER-CONTRACT.md:391` and `:395`, and compare them with the research index in the #1091 worktree at `docs/designs/peer-coordinator-checks.md:73-87`.
2. Read the four matching test pins at `tests/skills/test_worker_contract.py:729`, `:788` and `tests/core/test_how_we_work_routing_table.py:1005`, `:1018`.

Re-check: `rg -n 'list sessions \(Orca or ListAgents\)|after a reasonable wait' src/superclaude/core/WORKER-CONTRACT.md src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md tests/skills/test_worker_contract.py tests/core/test_how_we_work_routing_table.py` shows the current pins and rule text; it reads only.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium (INFERRED: mandatory peer-discovery guidance depends on a route whose check is inconclusive; `docs/designs/peer-coordinator-checks.md:9`, `:84-87` in the #1091 worktree).
- Blast Radius: INFERRED: coordinators following WC-18 and readers of its copied guide; the exact-phrase checks cover both rule surfaces (`src/superclaude/core/WORKER-CONTRACT.md:387-391`; `tests/core/test_how_we_work_routing_table.py:1000-1005`).

## Error Messages

```text
Not known yet
```

## Codebase Context (from `/sc:analyze`)

- [VERIFIED] Contract clauses: `src/superclaude/core/WORKER-CONTRACT.md:391`, `:395`; guide: `src/superclaude/core/HOW-WE-WORK.md:387`, `:391`; mirror: `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:387`, `:391`.
- [VERIFIED] Exact-phrase pins: `tests/skills/test_worker_contract.py:729`, `:788`; `tests/core/test_how_we_work_routing_table.py:1005`, `:1018`.
- [VERIFIED] The #1091 worktree's research index records discovery, reply wake-up, permission-mode and hook checks as inconclusive (`docs/designs/peer-coordinator-checks.md:7-12`); it requires a later rule to cite qualifying findings, and excludes inconclusive records as a basis for asserted behaviour (`docs/designs/peer-coordinator-checks.md:212-214`). These evidence files were read in that worktree; their merge status was not checked.
- Codegraph: index_state=fresh, checked_at=2026-12-11T16:55:41Z; degraded: graph:unlisted (MCP lookup tools unavailable; used Grep, Glob and Read).

## Root Cause (from /sc:analyze)

[INFERRED] Exact-text pins preserve wording independently of whether the discovery and wait evidence is conclusive (`src/superclaude/core/WORKER-CONTRACT.md:391`, `:395`; `tests/skills/test_worker_contract.py:729`, `:788`; #1091 worktree `docs/designs/peer-coordinator-checks.md:84-87`).

## Related Issues

- #1091 (OPEN per `.dev/issues/draft-20261211-165317-reword-the-two-wc-18-rule-lines-that-issue/scout.md:44`): parent research issue; this follow-up waits for its evidence files to merge. The related-issue judge returned no rulings (`related-issues.md:3-7`); this parent link is explicitly requested.

## Priority

Medium: degraded behaviour with a workaround: the discovery check is inconclusive, and the workaround is to consult the research limitations rather than assume the named listing reliably finds a peer (#1091 worktree `docs/designs/peer-coordinator-checks.md:9`, `:84-87`).

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration (assumption based on `CLAUDE.md` Git Workflow).

Allowed files: `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/skills/test_worker_contract.py`, `tests/core/test_how_we_work_routing_table.py`; estimated under 100 changed lines (assumption). Stop and ask if the work needs other tracked files or unsupported behavioural claims; updating the four named pins is explicitly in scope.

Commands, in order: `/sc:workflow` for the bounded fix, then `/sc:implement` with the printed plan path, then `/sc:pr-submit --monitor 3` when authorized.

1. After #1091 evidence is merged, inspect the latest findings and amend the discovery and wait clauses in the contract and guide; keep the plugin guide mirror consistent. Do not turn inconclusive evidence into asserted behaviour.
2. Update the four pins in the two test files, retaining all unrelated safety checks; verify against the evidence and run the test plan.

Drawback: the revised text may remain deliberately non-specific until further research resolves the open checks. Rollback: revert the resulting change as a unit, including the four pins and mirror.

## Test plan

- [ ] Update a focused assertion first to demand the evidence-aligned wording; run `uv run pytest tests/skills/test_worker_contract.py tests/core/test_how_we_work_routing_table.py -q` and confirm it fails against the old wording, then passes after the fix. Exact replacement wording is an assumption pending merged evidence.
- [ ] Run `uv run pytest` as the full regression gate; report failures rather than treating them as passes.
- [ ] Run `make lint` and `make verify-sync` for lint and sync gates.
- [ ] Reviewer runs `git diff --check` and `git diff -- src/superclaude/core/WORKER-CONTRACT.md src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md tests/skills/test_worker_contract.py tests/core/test_how_we_work_routing_table.py` to inspect the evidence-aligned wording, all four pins and preserved safeguards.
- [ ] Reviewer runs `git diff --cached --name-only` after staging to confirm only allowed files are staged.

[masked line]

## Comments

(none)

## Merged pull requests

- #1314 | issue-watch discovery counts | 2026-12-11T21:56:18Z | src/superclaude/cli/issue_watch/audit.py, src/superclaude/cli/issue_watch/cli.py
- #1312 | worker Stop guard enforce mode | 2026-12-11T21:46:07Z | none
- #1311 | pr-submit frozen head | 2026-12-11T22:11:50Z | none
- #1310 | recurring job lifecycle tests | 2026-12-11T22:05:12Z | none
- #1308 | reflect type annotation | 2026-12-11T22:10:56Z | tests/cli/reflect/test_ensemble_stub_integration.py
- #1307 | release finished worker terminal | 2026-12-11T22:03:58Z | none
- #1306 | branch protection decision record | 2026-12-11T20:13:41Z | none
- #1304 | backward transcript scan | 2026-12-11T18:53:54Z | src/superclaude/cli/sweep/models.py, src/superclaude/cli/sweep/probes.py
- #1303 | peer coordinator evidence records, issue 1091 | 2026-12-11T18:19:29Z | docs/designs/peer-coordinator-checks.md, docs/designs/peer-coordinator-discovery-check.md
- #1295 | research report check | 2026-12-11T17:09:45Z | none

## Commits

- 9729251d17fd9f6770edc9b8f51876ea4e304da5 | docs/designs/peer-coordinator-checks.md, docs/designs/peer-coordinator-discovery-check.md, docs/designs/peer-coordinator-hook-feasibility-check.md, docs/designs/peer-coordinator-permission-modes-check.md, docs/designs/peer-coordinator-real-prompt-check.md
- 2b21aae46cf343b4a738c5372684dc1eeb86d41b | src/superclaude/core/WORKER-CONTRACT.md, tests/skills/test_worker_contract.py
- f860a848f09b9055fcbae2b4faa45785353c516f | src/superclaude/core/WORKER-CONTRACT.md, tests/skills/test_worker_contract.py
