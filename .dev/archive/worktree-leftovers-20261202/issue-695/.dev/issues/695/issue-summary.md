# Summary: #695 [BUG] Make the local gate test independent of the clock

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/695
- Type: bug
- Complexity: simple (rubric: `refs/claim.md`; up to 4 hours in one area)
- Effort estimate: 3 hours
- spec-route: design — the issue gives a concrete acceptance criterion: the local-gate test must pass regardless of the time CI runs, preserving the existing fixed-time checks.

## What the issue asks for

Replace the real-clock-dependent setup in the report skill's morning-gate test with a fixed run timestamp and gate time, preserving its daylight-saving checks. The historical test expected "already started" even when the gate first rejected an early local hour; a recorded CI failure confirms that defect. The issue body is out of date because PR #700 deleted the whole test file and report skill, and neither is present in this checkout or the fetched default branch. #720 is a real, OPEN restoration issue, not a completed restoration: attach this repair to its authorized trim-and-fix work after its stated trigger, rather than recreating the deleted test independently. Both persisted run metadata and gate input must use one configured report weekday and local date; changing only the gate's clock is insufficient.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `tests/skills/test_agent_work_report.py` — archived, not present today | `test_local_gate_keeps_only_the_firing_at_local_time` starts at historical line 1642. Its `new_run` fixture and real persisted `started` value cause the flaky assertion. |
| `src/superclaude/skills/agent-work-report/scripts/waker.py` — archived | `local_gate` checks the weekday, early hour, then whether a daily run already started. `daily_run_started` compares local calendar dates. Keep production gate precedence unless a separate requirement changes it. |
| `src/superclaude/skills/agent-work-report/scripts/run.py` — archived | `open_run` obtains persisted `started` from `now()`, which uses `datetime.now(timezone.utc)`. A test-local clock override before fixture creation can remove the dependency without a production change. |
| `src/superclaude/skills/agent-work-report/config.json` — archived | Historical defaults are America/Chicago, Monday through Friday, 07:00. Align fixed test dates with the restored fixture's configuration, which #720 intends to make person-neutral. |
| Archive tag `archive/pr-684-agent-work-report` | Peels to `d7d645dddd42e49a72a734f9c8b6952bcbcb4527` (#684); preserves the original defective source. It is not an active restored implementation. |
| PR #700, commit `471f10511c8e2e8176c0e2088720ece03beca317` | Deletes the skill and test; removes current CI exposure without repairing the archive. Affected-path history shows no subsequent restoration. |
| `tests/skills/test_worker_contract.py` | Existing adjacent contract suite. #720 requires relevant checks alongside the restored report suite; this bug does not justify rewriting the contract. |
| #720 | OPEN, conditional restoration context. Do not begin merely because #695 is claimed; its owner-request/report-entry-build trigger and required approvals remain separate. Trigger satisfaction outside the issue is Not known yet. |
| #719 | OPEN, separate security gate for restoration. Not audited or fixed by this clock-test task; do not include its work in this issue's estimate. |
| CI run 44725551250 / PR #694; PR #696 | Historical failure evidence on unrelated work. The run log confirms the exact "06:15 local" assertion; #696 acknowledges the same untouched flaky test. |
| PR #861 and historical findings commit `05ef7aac089e545ac78c7bf098df05bef6f5c8ed` | The linked review blob exists, but #861 closed without merging and that commit is not an ancestor of the checked default-branch tip. It is review evidence, not a fix. |

The 3-hour estimate covers only deterministic fixture setup, controlled before/after-cutoff assertions, preservation of daylight-saving checks and focused validation once restoration is authorized. It excludes the wait, the full restoration, security repair and wider #720 acceptance. No tests were run because the affected suite is absent; no source or GitHub changes were made.

## Analysis

- [Static analysis of the current absence, archived defect, smallest repair and future test plan](analysis/analyze-agent-work-report.md).
- [Claim-by-claim accuracy check and merged-PR relevance screening](accuracy-check.md).

The static analysis followed the installed `/sc:analyze` command without a depth flag. Augment tools were unavailable. Codegraph reported a fresh index but only CLI access was available, so the codebase pass used Glob, Grep, Read and bounded historical Git excerpts. Current checkout: `e20e8cce6d4ed41657556467783f4ffee71f3171`; checked default-branch tip: `origin/integration` at `6cc2e8291258e25d6fce531a72137ee8a7b0002e`.
