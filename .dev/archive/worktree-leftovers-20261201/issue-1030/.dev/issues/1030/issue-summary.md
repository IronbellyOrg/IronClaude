# Summary: #1030 [BUG] Closeout script steps do not refuse a pull request that has not merged

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1030
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`; one closeout subsystem, over 4 and up to 16 hours)
- Effort estimate: 12 hours
- spec-route: design — Medium with stated acceptance criteria: applicable steps refuse unmerged PRs before success-like output or writes, merged behavior and --match differs precedence remain intact, and branch-landed.sh stays unchanged.

## What the issue asks for

Make the closeout script independently refuse a pull request that has not merged, even when somebody calls a step directly instead of using the normal skill. The normal flow already checks merge status, but issue, audit, evidence, entry and task do not each enforce that prerequisite; audit can report flagged and other paths can return final-looking results or reach writes. Add one shared merge decision, a documented closed reason and fixed escalation sentence, update affected callers and contracts, and test both refusal and unchanged merged behavior. Pull request #1029 has now merged into integration; the defect remains, and every quoted code line number was rechecked and is unchanged.

Assumption to settle in design: the applicable commands are issue, audit, evidence, entry and task; check remains an offline validator with no PR argument. entry needs a way to receive the PR, and evidence needs a documented refusal path. These are bounded closeout interface decisions, not changes to the watcher, coordinator or Orca implementations.

The estimate allocates 2 hours to design/contracts, 4 to the shared guard and interface/caller/plugin updates, 4 to regression tests, and 2 to validation/review. This revises the scout's complex guess: multiple external services are called by one closeout subsystem, but no implementation changes in those services are needed. There is no established security or data-migration scope.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` | load_pr reads mergedAt without checking it; issue/audit use it, while evidence/entry/task need guard coverage too. check is the offline validator. |
| `src/superclaude/skills/sc-closeout-protocol/SKILL.md` | Wave 1 already requires MERGED; wave 2 calls the steps, must pass any new entry PR input and handle new refusal outputs. |
| `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` | Closed reason sets, fixed sentences, line shapes and --match differs precedence. |
| `src/superclaude/skills/sc-closeout-protocol/refs/result.md` | Audit reasons, escalation consumption and direct-script caller examples. |
| `src/superclaude/skills/sc-closeout-protocol/templates/result.md` | Review only if the selected output contract changes the result shape; a new reason alone should not require a new shape. |
| `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` | Existing wave 1 truth check; explicitly unchanged by this issue. |
| `tests/skills/test_closeout_protocol.py` | Scratch fixtures, audit tests, mismatch precedence, source and write-safety checks; add target-PR unmerged coverage, not just issue OPEN/CLOSED coverage. |
| `plugins/superclaude/skills/sc-closeout-protocol/` and `plugins/superclaude/commands/closeout.md` | Shipped closeout twins added by #1025. Current integration has source/plugin drift after #1029; preserve required parity when fixing affected files. |
| `tests/commands/test_closeout_command.py` | Exact-byte plugin parity test and command safety coverage. |
| `docs/designs/sc-closeout.md` | Relevant direct-call examples and plugin parity requirement; keep changed interfaces consistent. |
| `Makefile` | Existing test, lint, sync-dev and verify-sync regression targets named by the issue. |
| GitHub/report-entry/Orca adapters | Writes must remain blocked for unmerged target PRs; use existing fake commands in tests, not live mutations. No service implementation change is proposed. |

## Analysis

- [Closeout static analysis](analysis/analyze-settle.sh.md)
- Accuracy verdict: out_of_date only for the pre-merge environment/reproduction wording; the actual bug and all quoted code anchors remain current at integration commit `2ebda77ef29863df13af0d70521417173c63622a`.
- Codegraph and Auggie MCP tools were unavailable; the graph readiness check skipped CLI status because an init/index process was active. Analysis used origin-snapshot reads and searches instead.
- No tests or live unsafe reproduction ran. The analysis includes the proposed regression matrix, caller scope and pre-existing plugin parity caveat.
