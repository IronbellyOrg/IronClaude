# /sc:analyze src/superclaude/cli --focus architecture --depth quick

Codegraph: index_state=fresh, checked_at=2026-11-24T21:03:49Z; degraded: none (graph used for the status check only; lookups were done with Grep and Read)

Date: 2026-11-24. Tree: branch ironbelly/Analyze716, HEAD f2894fc44 (an ancestor of origin/master). Quick depth, read-only.

## Layout (architecture)
- `src/superclaude/cli/issue_watch/` (poll, cycle, dispatch, launch, record): the merged zero-setup watcher (PR 707). No plan-request code, no `plan_stuck` reason (grep of `plan` in the package found none).
- `src/superclaude/cli/issue_pipeline/` (approval_line, approval_record, plan_hash, brief, complete, release, stage_predicates): plan-hash approval (`check-approval`, issue_pipeline/cli.py:77). No `plan-check`, no `answer-check`, no `report-entry` anywhere in `src/` except the closeout script below.
- `src/superclaude/cli/sweep/` (read-only): argv allowlist of 10 Orca templates and 7 verbs, none a gate verb (probes.py:49-60); the report says `Messages coverage: partial` and "pending questions cannot be read" (report.py:199, 534).
- `src/superclaude/cli/observe/questions.py`: question store; "no closure source exists, so nothing is ever closed" (docstring, lines 1-14).
- No `src/superclaude/cli/orchestrator/` and no coordinator or report skill/command in `src/superclaude/skills` or `src/superclaude/commands`.
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037-1042` calls `superclaude orchestrator report-entry`, which does not exist; the entry item ends `escalated why=surface_absent` (refs/settle.md:99).

## Architecture findings
1. [High, structural] The coordinator exists only as rules in `src/superclaude/core/WORKER-CONTRACT.md` (decision_gate wake type lines 102 and 109; WC-17 line 59; restart budget line 160) plus a launch prompt. All three items (C13 gates, C14 report entry, C15 plan request) extend a coordinator skill that is not built (#782, #785, #787).
2. [High, decision] Owner decision R38 (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64`) adopts no element of the 655 orchestrator design and names the plan check, `hold:plan`, the wake file with acknowledgment and the living work report as not adopted. C14 and C15 sit on exactly those parts.
3. [Medium] `answer-check`, which C13 and the merge go (C16) need, does not exist and no open issue names it as its own build item (#797 only cites it as absent).
4. [Medium] The sweep allowlist is pinned by tests (`tests/sweep/test_probes_allowlist.py`); adding `gate-list` for C13 changes a pinned read-only contract.
5. [Low] Watcher and coordinator are separated by dispatch.json and wakes; no reverse dependencies from cli/ into a coordinator were found.

## Recommendations
See `794/findings.md`, `795/findings.md`, `796/findings.md`.
