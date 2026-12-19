## Accuracy check for #801

**Verdict:** out_of_date

Checked against `origin/integration` at `37d470350c999b97a150c8b50de76ebb981bbfe0`, and the pull requests merged since the issue was opened (171, list truncated: no). The updated 2026-12-03 kept scope remains needed. False background claims need correction, not restoration of dropped work.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | “Two lines in section 4 of `src/superclaude/core/WORKER-CONTRACT.md` (contract text only, no code)” | still true | Section 4 exists. Neither unnamed skill/agent deletion escalation nor the worker-question issue/code/docs/web-search sequence is present. |
| 2 | “WC-18 ... covers questions to a peer coordinator only” | still true | `src/superclaude/core/WORKER-CONTRACT.md:361-386` binds coordinators seeking cross-project facts and gives no worker a peer route; PR #1065. Integrate the new sequence without weakening those limits. |
| 3 | “WC-19 ... limits reads, not deletes or transcript size” | still true | WC-19 scopes project listings/supervision; PR #1100 changed contract and tests, not deletion rules. |
| 4 | “today the coordinator is ... rule text ... plus the launch prompt” | changed | PR #1123 added `src/superclaude/commands/coordinator.md` and `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` with startup guide loading. PR #1124 is OPEN and would supply the larger #782 layout; neither implements the kept rules. |
| 5 | “plan files ... were never pushed; they are not in the repository” | changed | The checked tree contains `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`, `DECISIONS.md`, debate verdicts and all fourteen `.dev/implement/reference-our-research-a-3463b8ef/sections/section-*.md` files. Consult them as historical evidence, not authority over the shrink ruling. |
| 6 | “No `refuse(argv)` function and no coordinator verbs exist on integration” | still true for proposed coordinator verb group | The merged startup skill runs the guide loader and loop instructions; it exposes no `superclaude coordinator` group/refuse list. That moved work does not block these two text rules. |
| 7 | “row 5” / “row 8” open decision | changed relevance | The latest kept block and acceptance criteria omit both labels and require integration with WC-18. The old numbering decision must not re-expand Part A. |
| 8 | Comment links round-2 findings in PR #860 | still true for artifact | `.dev/issuecleanup/b/6/801/findings.md` is tracked on origin/integration; it is historical evidence. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1065 | Peer-first read-only question rule (WC-18) | `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` | Existing peer question rule; lacks the worker's local evidence-check order. |
| #1100 | Coordinators read only their own project | `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` | Project isolation, not either kept rule. |
| #1012 | Post-merge finish rule and worktrees route | `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` | Existing human-gated cleanup route; moved delete boundary is outside #801. |
| #1123 | Load Orca's orchestration guide at startup | `src/superclaude/commands/coordinator.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` | Invalidates contract-plus-launch-prompt-only background; does not ship either missing rule. |
| #1125 | Approve amendment A5, open full-submit | `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` | Updates route activation, not the two escalation rules. |
| #933 | Bound API-error continuation to verified idle halts | `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` | Bounded recovery messages, unrelated to the dropped transcript cap. |

Analysis: `.dev/issues/801/analysis/analyze-WORKER-CONTRACT.md`. Augment/codegraph MCP tools were unavailable; used integration-ref reads, searches, tracked-tree inspection and GitHub queries. No source edits, live runs or tests were performed.

<!-- sc:issue:accuracy-check -->
