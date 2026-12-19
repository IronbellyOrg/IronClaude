# /sc:analyze report: coordinator rules area (issues #785, #786, #787)

Command: `/sc:analyze src/superclaude/core/WORKER-CONTRACT.md --focus architecture --depth quick --unattended --report-dir .dev/issuecleanup/a716/2/analyze`
(The brief's target placeholder was resolved to the one installed file that holds the coordinator rules today. No coordinator skill, command or verb exists to scan.)

Codegraph: index_state=fresh, checked_at=2026-11-24T21:01:24Z; degraded: graph:empty (the target is Markdown, so no symbol lookup applied; Grep and Read were used)

## Findings (architecture)

| # | Severity | Finding | Evidence |
|---|---|---|---|
| 1 | High | The coordinator has no skill, command or verb group on master; its rules live only in WORKER-CONTRACT.md section 4 plus an outside launch prompt. | `src/superclaude/core/WORKER-CONTRACT.md:288` (WC-16); `src/superclaude/skills` has no coordinator skill; SPEC.md:62 "NOT BUILT anywhere" |
| 2 | Medium | No Run rule: the contract speaks of "one Run inbox" but never says when a Run is created, reused or rebound. Seen live (issue #755, 2026-11-23). | WORKER-CONTRACT.md:104; no `run-use` / `run-create` in `src/` outside observer, sweep, closeout, guard |
| 3 | Medium | Three unrelated Orca verb lists exist, none per coordinator step: launch guard, observer forbidden list, sweep templates. | `hooks/scripts/launch-level-guard.sh:495-506`; `cli/observe/adapter.py:34-50`; `cli/sweep/probes.py:50,304` |
| 4 | Low | `refuse(argv)` (FR-26) is planned, not built, so a per-step verb check has nothing to compare against. | SPEC.md:228, 497; SPEC.md:62 |
| 5 | Low | The contract already avoids copying Orca syntax (Orca's preamble is the authority), matching item C4's "no copy of Orca's text". | WORKER-CONTRACT.md:7 |

## Recommendations

1. Treat C4 (#785), C5 (#786), C6 (#787) as blocked by the skill layout (#782) and the S13 substrate; sequence C5 after the Run rule of #755.
2. Keep the Orca guide as the single source of Orca syntax; state the precedence (contract and plan win) in the skill.
3. One shared skill-text parser for the tests of C1, C2, C4, C6, C25.

Source files were not modified. Nothing was pushed, committed or staged.
