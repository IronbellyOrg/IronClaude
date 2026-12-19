# /sc:analyze report: src/superclaude/cli/issue_watch/ (architecture, quick)

Codegraph: index_state=fresh, checked_at=2026-11-24T21:04:49Z; degraded: none

Scope: 15 modules, 6965 lines (cycle.py 1544, github.py 1158, record.py 865, dispatch.py 522, cli.py 518). Read-only. No source modified.

## Findings relevant to issues 818, 819, 820

| # | Severity | Finding | Evidence |
|---|---|---|---|
| A1 | Info | Launch is one 12-element `orca agent launch` argv with no permission flag; a test pins it (threat T10). | src/superclaude/cli/issue_watch/launch.py:136-157; tests/issue_watch/test_security_invariants.py:16 |
| A2 | Info | The retry command is built and printed by `status` (manual); nothing calls it automatically. `retry_argv` callers: `status_report` and tests only. | launch.py:160-173; cycle.py:1446-1456 (codegraph callers) |
| A3 | Medium | An `unknown` entry is only resolved automatically when a claim marker comment appears (T-10); otherwise it stays `unknown` until a person resets it. | cycle.py:983-994 |
| A4 | Medium | `slo_numbers` has no production caller: only `tests/issue_watch/test_slo_helper.py` calls it (codegraph callers, 5 test callers). | cycle.py:1497; docs/designs/issue-watcher-setup.md:448-471 |
| A5 | Medium | The operation-id key paths in Orca's reply are still `[PROPOSAL, UNVERIFIED]`, pinned by `_assumed_shape` fixtures. | launch.py:67-73 |
| A6 | Info | Ship gate closed: `GOVERNED_LEVELS_ALLOWED = False`, so only Pipeline None launches. | launch.py:48; cycle.py:1032 |
| A7 | Info | Module boundaries are held by `test_module_boundaries.py` and `test_no_shell.py`; no layering defect seen at quick depth. | tests/issue_watch/ |

Roadmap: none from this run; see the per-issue findings in .dev/issuecleanup/a717/4/{818,819,820}/findings.md.
