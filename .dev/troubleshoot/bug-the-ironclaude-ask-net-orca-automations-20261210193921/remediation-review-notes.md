# Remediation review notes (append-only)

## 2026-12-10T21:45Z — owner chose "Recheck", then rebuild on origin/integration

Source: the Tier 2 pre-review of package TASK-WF-remediationSourc-20261210-212712 (/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reflect/pre-TASK-WF-remediationSourc-20261210-203244-20261210203553/REPORT.md) and the integration re-check (/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/recheck-integration.md).

- Base the plan on origin/integration (f4aa02101): it has the 4 MiB transcript window (issue 1142) and Run discovery (issue 1263).
- Drop the relay-job exclusion (RELAY_SEND, is_relay_job, net.py, probes.py): no relay session is coverage-unknown with a 4 MiB window.
- Keep: stale-unjoined exclusion, excluded_rows, coverage_excluded closing, defensive read, model fields, contract sentence.
- Get the owner's go on the contract sentence before any code task, and stop if it is refused (review F5).
- Name the three exact-dict tests in tests/sweep/test_report.py :770-774, :783-787, :797-801 (review F2).
- Say how to build the classify tests: TranscriptTail via dataclasses.replace or direct construction; unjoined rows with tab_map=() and with tab_map=(entry(sid),) (review F3).
- State the assumption that a transcript's file name equals its last record's sessionId for the session match, and test the orca:<dispatch> stored-row case (review F4).
- Fix the report.py module docstring (lines 23-26) as well as :412 and :900-906 (review F7).
- Add a closing check: changed files limited to the list, a type check if configured, and a recorded resolution-consumer search ("none outside store.py") (review F8, F10).
- The S9 fixture in the check() test is stored with run_id None, or uses payload_of's scope (review F9).
- Constraints must allow the named tests under tests/sweep/ and tests/asks/ (review F11).
- The Goal names its limits: exit 1 also needs no live session without a human reply in its last 4 MiB, no unscanned source, and no undelivered ask (review F12).
- Malformed excluded_rows reads as an empty set, as the source says; the owner may later choose "unknown coverage" instead (review F13, owner decision, not in this plan).
