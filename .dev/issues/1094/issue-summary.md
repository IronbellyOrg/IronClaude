# Summary: #1094 Coordinators read terminals, worktrees and inbox messages of every project on the host: no project scope in the contract or the launch prompt

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1094
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`; bounded to coordinator instructions, guide mirror and regression tests in one area, over 4 and up to 16 hours)
- Effort estimate: 8 hours
- spec-route: design — The instruction change has explicit acceptance criteria and fits Medium; design must resolve the inaccurate sweep-scope premise before planning.

## What the issue asks for

Require coordinators to filter message listings to their own Run and terminal/worktree/prompt-wait listings to their own project before reading or relaying session content. Other projects' sessions must be ignored except for the existing read-only question to an open peer coordinator under WC-18. Add regression tests that fail if this wording disappears, keep the routing guide's mirror aligned, and record matching launch-prompt requirements for a separate Coder-owned change.

The accuracy verdict is out_of_date, not because the bug is fixed: the issue incorrectly calls the sweep CLI checkout-scoped, and its related PR #1087 is unrelated. The reported inbox/worktree counts are 2026-12-02 measurements, not re-checked. The 8-hour estimate covers the requested IronClaude instruction-and-test work (roughly 2 hours scope/design, 3 wording/mirror changes, 3 tests and verification); it excludes the separate Coder change and any new sweep CLI isolation implementation. If the owner includes CLI enforcement, reassess effort and subsystem scope rather than silently expanding this issue. No confidentiality breach was established; security-boundary work would require Complex classification under the rubric.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` on `origin/integration` | Current authoritative coordinator loop, liveness sweep and WC-18 peer-question exception. Checkout is older, so use the integration copy when planning. |
| `src/superclaude/core/HOW-WE-WORK.md` | Orca coordination section must describe the same scope requirement outside machine-read tables. |
| `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | Routing-guide mirror named by the issue's requested fix; keep aligned with the source guide. |
| `tests/skills/test_worker_contract.py` | Existing RULE_PHRASES pattern supports regression pins and a deletion-fails check. |
| `tests/core/test_how_we_work_routing_table.py` | Existing routing-guide checks are the requested location for guide coverage. |
| `src/superclaude/cli/sweep/commands.py` | Validates checkout roots and Run IDs; that validation does not establish project isolation. |
| `src/superclaude/cli/sweep/probes.py` | Run-specific worker reads coexist with unfiltered worktree discovery; current integration also reads discovered worktrees/transcripts. A design decision is needed on follow-up CLI enforcement. |
| `tests/sweep/test_readonly.py` | Existing test expects a read for every worktree returned by ps; relevant if CLI isolation is added to scope. |
| `src/superclaude/skills/sc-sweep-protocol/SKILL.md` | Delegates collection and report generation to the CLI; adds no project filter itself. |
| `/usr/local/bin/coordinator-ensure` | Installed Coder-owned launch prompt names the project but supplies no listing filters. Read-only evidence, not an IronClaude source-edit target. |
| Orca terminal/worktree/inbox/worker-list commands | Terminal listing offers per-worktree selection; worktree ps and inbox have no project selector in their live help. Worker-list supports explicit Run selection. Never infer project identity from an issue-title match. |
| Coder issue 516 / launch template | Separate ownership boundary for launch-prompt changes. External template source and issue status are not known yet from this pass. |

## Analysis

- [Static coordinator scope analysis](analysis/analyze-core.md): missing instruction boundary, unfiltered sweep discovery, related-PR correction, suggested scope decision and verification plan.
- [Accuracy check](accuracy-check.md): per-claim evidence and preserved historical measurements.

MCP Codegraph lookup and Auggie tools were unavailable; analysis used Glob, Grep and Read after a guarded CLI readiness check. Tests were not run. Incident reproduction and the coordinator's workaround scripts were not independently checked.
