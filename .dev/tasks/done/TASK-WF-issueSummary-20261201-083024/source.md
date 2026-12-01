# Summary: #1013 [FEATURE] Raise the issue watcher's daily claim cap from 6 to 50

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1013
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`)
- Effort estimate: 4 hours
- spec-route: design — This is a Simple change with explicit acceptance criteria: cap 50, unchanged rolling window/counting/status behavior, updated documentation and passing watcher tests.

## What the issue asks for

Raise the issue watcher's fixed daily allowance from 6 to 50 counted claim launches per repository in a rolling 24-hour window. Keep the one-launch-per-cycle limit, the existing counting rules, approval checks, status output and `day_cap` skip reason unchanged; do not add a setting or fix the separate blocked-claim accounting problem. Update the cap-specific tests and four documentation files, leaving unrelated sixes and optional store-growth work alone. The feature remains unimplemented on `origin/integration`, but the issue's test recipe needs correction: 48 one-launch cycles cannot prove a ceiling of 50, and increasing dry-run cycles also requires updating the elapsed-time subtraction used by its 24-hour boundary check.

## Relevant files and systems (cheatsheet)

All source references below are for `origin/integration` at `6cc2e8291258e25d6fce531a72137ee8a7b0002e`; the Coordinator checkout is older. The estimate covers one watcher area: approximately 0.5 hour for the constant/scope check, 2 hours for test fixtures and clock schedules, 1 hour for documentation and 0.5 hour for focused validation. This fits the rubric's Simple threshold of up to 4 hours in one area; there is no requested migration, new subsystem or security-policy change.

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_watch/cycle.py` | The only intended production edit is `DAY_CAP = 6` to 50 at line 36. `_day_cap_reached` compares against this constant and includes dry-run shadow counts. Keep admission sites and status counting unchanged. |
| `src/superclaude/cli/issue_watch/record.py` | Preserve `DAY_CAP_WINDOW = timedelta(hours=24)` and the `(now - 24 h, now]` counting of entry timestamps plus `consumed_log`. No production edit needed. |
| `src/superclaude/cli/issue_watch/audit.py`, `cli.py`, `dispatch.py` | Preserve `day_cap` skip reason, `day_cap_used` text output and per-repository enforcement. No numeric cap change is needed in these interfaces. |
| `tests/issue_watch/test_cycle.py` | Rescale cap fixtures and rolling-window assertions. Correct the acceptance property's schedule so more than 50 launch opportunities fit within 24 hours; 96 cycles at 15-minute test-clock intervals is one option. Update the dry-run issue/cycle counts, timestamp list and boundary subtraction together, keeping the 10-candidate budget. |
| `tests/issue_watch/test_record.py` | Six-entry count/window/reset fixtures can stay small because they measure membership, not the ceiling. Remove or reword misleading six-is-the-cap wording and the cap-specific reset test name; do not blindly replace expected counts with 50. |
| `tests/issue_watch/test_cli.py`, `test_audit.py`, `test_slo_helper.py` | Adjacent regression coverage for count reporting and skip decisions; their unrelated literal values do not need wholesale rescaling. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` | Update the constants cell at line 1742 and its already-stale cap-helper/window references while editing that cell. Avoid a general reference-document rewrite. |
| `docs/designs/issue-watcher.md` | Update the cap in the budget/default tables and acceptance-property description at lines 380, 794 and 823. |
| `docs/designs/issue-watcher-setup.md` | Update the four explicit cap statements at lines 215, 234, 366 and 443. The FU-11 store-growth estimate at line 679 is optional, not required scope. |
| `docs/designs/issue-watcher-status-pipelines.md` | Update the explicit `DAY_CAP = 6` at line 149; preserve rearm and consumed-log semantics. |
| Related work: #774 and merged #968 | #774 shares watcher documentation scope. #968 already changed three named documents for the coordinator handoff, contrary to the scout's no-overlap note, but did not raise the daily cap. All 17 scout PRs predate this issue's exact creation time; there were zero actual post-creation merges at check time. |
| Related work: #819 | Retry accounting is a separate decision. A higher daily ceiling does not decide whether an unknown-outcome retry counts and must not change that behavior here. |
| Validation | After implementation, run `uv run pytest tests/issue_watch/`; explicitly cover 49/50/51 counts, oldest launch just inside/exactly at 24 hours, consumed-log preservation and dry-run behavior. No tests ran in this read-only check; results after implementation are Not known yet. |

## Analysis

- [Standard-depth watcher analysis](analysis/analyze-issue_watch.md): corrected acceptance-test schedule, dependent dry-run clock arithmetic, fixture-versus-policy distinctions, minimal change scope and validation guidance. Codegraph was guarded off because indexing was running and MCP lookup tools were unavailable; Augment tools were also unavailable, so the pass used Glob/Grep/Read and git-object inspection.
- [Accuracy check](accuracy-check.md): verdict `out_of_date` for the issue's test instructions/citations, not for its requested policy. The current production cap is still 6.
