# Remediation: The ironclaude-ask-net Orca automation's precheck never exits 1

Goal: Apply the remaining part of the fix described in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/REPORT.md, on top of origin/integration (commit f4aa02101), so that `superclaude asks relay --check` can exit 1 when long-idle sessions that Orca does not track are the only thing holding ask coverage open.

## Summary

The precheck returns 0 on every run because the sweep never reports ask coverage as complete. origin/integration already contains two related fixes: issue 1142 reads the last 4 MiB of each transcript instead of 256 KiB, and issue 1263 finds the project's Run when no Run is bound. A read-only re-check with the integration code (/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/recheck-integration.md) found that the job's own relay sessions are no longer coverage-unknown, and that only two long-idle, unjoined transcripts (idle 7 and 14 days) still keep coverage incomplete. A simulation that excluded those two rows made the replayed check exit 1.

The fix that remains: an unjoined transcript row whose last activity is older than the sweep window and whose tail is cut with no human reply is excluded from ask coverage instead of being "coverage unknown"; the sweep reports such rows in `ask_coverage.excluded_rows`; and an excluded session's unseen pending ask is closed as `coverage_excluded`, never as an answer. The relay-job exclusion of the first plan is dropped. The full design with the reasons and rejected alternatives is in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md; its Amendment section governs the stale rule, and its relay-job parts no longer apply.

Constraints: the work is done on a branch based on origin/integration (line numbers below are from that commit); the precheck exit rule (WORKER-CONTRACT.md:157, fail open) stays; `TRANSCRIPT_TAIL` stays as integration sets it (4 MiB); Run discovery is not changed; Orca-joined rows stay strict (never excluded as stale). The owner's go on the contract sentence is asked for first: if it is refused, no code task runs.

Limits of the outcome: exit 1 also needs no live session without a human reply in its last 4 MiB, no unscanned transcript source and no undelivered ask; those still hold the gate by design. The fix reaches the automation only after a release and a Coder template update.

## Files

- `src/superclaude/core/WORKER-CONTRACT.md` (lines 150 and 157): one qualifying sentence each: ask coverage leaves out unjoined transcripts idle past the sweep window, and such a session's unseen ask is closed as `coverage_excluded`, which means no longer tracked by the ask net, not settled and not a reply. Needs the owner's go, asked for before any code change.
- `src/superclaude/cli/sweep/models.py`: a defaulted `ask_coverage_excluded: bool = False` field on `TranscriptTail` (field at :244) and `SessionRow` (field at :281); fix the comment at :242-243 to say "no human reply".
- `src/superclaude/cli/sweep/classify.py`: in `classify_all`, for unjoined transcript rows (loop at :1068-1093, `stale` at :1075, field at :1090) set `ask_coverage_unknown=tail.ask_coverage_unknown and not stale` and `ask_coverage_excluded=tail.ask_coverage_unknown and stale`; Orca-joined rows (:1056-1059) stay strict.
- `src/superclaude/cli/sweep/report.py`: `_ask_coverage` (:899-919) emits `excluded_rows` (sorted, sanitized like `unknown_rows`), `complete` unchanged; fix the "no assistant record" wording at :412, in the `_ask_coverage` docstring (:900-906) and in the module docstring (:23-26), keeping the `Ask coverage unknown` prefix that `relay.COVERAGE_MARK` matches.
- `src/superclaude/cli/asks/store.py`: `observe(..., excluded=frozenset())` keyword; an unseen, in-scope, pending row that matches `excluded` (its `row_id` is in the set, or its `ask_id` is `ask1:<sid>:...` and `transcript:<sid>` is in the set) closes with resolution `coverage_excluded` (never `reply_observed`); other rows unchanged; module and function docstrings name the new resolution.
- `src/superclaude/cli/asks/relay.py`: `_scan` (:308-323) reads `ask_coverage.excluded_rows` defensively (missing, non-dict `ask_coverage` or non-list value gives an empty set, never an exception) and passes it to `store.observe`.
- Tests: `tests/sweep/test_classify.py`, `tests/sweep/test_report.py`, `tests/sweep/test_cli_contract.py`, `tests/asks/test_asks.py`.

## Acceptance

- The owner's go on the contract sentence is recorded (time and words) before any code task; without it the work stops.
- A stale unjoined row with an unknown tail is excluded and not unknown, with or without a tab-map entry for its session; a fresh unjoined row stays unknown; a stale Orca-joined row stays unknown. Tests build tails with `dataclasses.replace` or direct `TranscriptTail(...)` construction and unjoined rows with `tab_map=()` and with `tab_map=(entry(sid),)`, because `tail()` (tests/sweep/test_classify.py:176-197) takes no coverage arguments and `_tail_result` (:1672-1677) always adds a tab-map entry.
- `_ask_coverage` with one excluded row and no unknown rows gives `complete: True` and that row id in `excluded_rows`; ids pass through `sanitize`.
- The three exact-dict tests in `tests/sweep/test_report.py` (:770-774, :783-787, :797-801) gain `"excluded_rows": []`; `tests/sweep/test_cli_contract.py` (:1051-1055) gains `"excluded_rows": [str]`; the report text still starts its coverage line with `Ask coverage unknown`.
- `observe(..., coverage_complete=True, excluded={"transcript:S9"})` closes the unseen pending `ask1:S9:...` row as `coverage_excluded` and `pending_relays` no longer lists it; on the same scan another session's unseen pending row closes as `reply_observed`; a row stored with `row_id` `orca:D1` and `ask_id` `ask1:S9:...` is matched through the session; with `coverage_complete=False` nothing closes; a `coverage_excluded` row seen again is pending again. The plan states the assumption that a transcript's file name equals its last record's `sessionId`.
- `check()` returns 1 when the payload's `ask_coverage` is complete with only excluded rows and nothing pending; the pending S9 row in that test is stored with `run_id` None or the payload carries a single Run in `scope.runs`; a no-Run pending row absent from a complete scan is closed and `check()` returns 1 in the same call; a missing, None, string or non-dict `ask_coverage`/`excluded_rows` never raises and behaves like an empty set.
- Existing positional `observe` callers keep working (tests/asks/test_asks.py and tests/paid/test_terminal_asks_real.py).
- Closing check: `git diff --name-only` against the base lists only the files above; `uv run pytest tests/sweep tests/asks -q` and `uv run ruff check src/superclaude/cli/sweep src/superclaude/cli/asks` pass; the project's type check runs on the changed modules if one is configured; the search for code that enumerates ask resolutions is recorded ("none outside store.py" at the time of planning).
- No new lint or type errors introduced.

## Review Feedback

Owner chose "Recheck" after the first plan's review; build on origin/integration (f4aa02101), which has the 4 MiB window (issue 1142) and Run discovery (issue 1263). Drop the relay-job exclusion (RELAY_SEND, is_relay_job, net.py, probes.py): no relay session is coverage-unknown with a 4 MiB window. Keep the stale-unjoined exclusion, excluded_rows, coverage_excluded closing, the defensive read, the model fields and the contract sentence. Ask for the owner's go on the contract sentence before any code task and stop if it is refused (review F5). Name the three exact-dict tests at tests/sweep/test_report.py :770-774, :783-787, :797-801 (review F2). Say how to build the classify tests (review F3). State the file-name-equals-sessionId assumption and test the orca:<dispatch> stored-row case (review F4). Fix the report.py module docstring too (review F7). Add the closing check for the file list, a type check if configured, and the recorded resolution-consumer search (review F8, F10). The S9 fixture uses run_id None or a single scoped Run (review F9). Constraints allow the named tests under tests/sweep/ and tests/asks/ (review F11). The Goal names its limits (review F12). Malformed excluded_rows reads as an empty set; switching to "unknown coverage" is a later owner decision (review F13).

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/audit.log
- Hypothesis card (chosen diagnosis, calibrated 0.80): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/tier2-root-cause-analyst-hypothesis.md
- Merged fix design: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md
- Integration re-check: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/recheck-integration.md
- First plan's pre-review: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reflect/pre-TASK-WF-remediationSourc-20261210-203244-20261210203553/REPORT.md
- Impact report (same symbols, same index): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/impact/impact.md

## Pipeline Hardening
pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261210-214456 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261210-214456/)
- Review report: .dev/reflect/pre-TASK-WF-remediationSourc-20261210-214456-20261210214654/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261211-144859 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261211-144859/)
- Review report: .dev/tasks/archive/TASK-WF-remediationSourc-20261211-144859/artifacts/re-review-1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
