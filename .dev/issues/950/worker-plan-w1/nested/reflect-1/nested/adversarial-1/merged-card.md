# Merged reviewer verdict (base: reviewer 1, merged with reviewer 2)

## Findings

### B1 Blocking (Decision): the fake-source test fixture has no `worker-stop-guard.sh`, so Task 3 breaks the 16 existing tests that take the fixture and its acceptance lines cannot be met
evidence: `tests/cli/test_install_hooks.py:89-108` (18 fake script names, ends at `run-ledger-record.sh`); `src/superclaude/cli/install_hooks.py:269-282` and `:247`; `tests/cli/test_install_hooks.py:211-212`. Plan lines: Task 3 "tests ... keep passing without edit", Task 6 "No existing test ... edited", Task 7 "tests/cli passes".
fix: Task 3 adds the name to the fixture list; Tasks 3 and 6 say that edit is the only change to existing test code besides the `:999` assertion.

### B2 Blocking (Decision): Task 1 says `$HOME/.claude/state` does not exist after a file-off run, but the mode file lives there
evidence: plan line 41; mode file path in plan line 36.
fix: keep the folder-absence check for a fresh no-handle HOME; for file-off assert no `decisions.jsonl`, no new entries and the existing mode file unchanged.

### B3 Blocking (Decision): Task 2 logs the value of `CLAUDE_CODE_SESSION_ID` while the Constraints and Task 2 forbid every environment value in the log
evidence: plan lines 23, 51, 59.
fix: state one exception, the validated `CLAUDE_CODE_SESSION_ID` value in `env_session_id` (the design's diagnostic field), and make the test assert that no other environment value appears.

### M1 Medium: would-block logging (source "logs would-block decisions") is not delivered by W1 (plan line 24 discloses it; design row W1 does not require it). Owner point.
### M2 Medium: Task 4 "throwaway copy" check is not observable from the diff (plan line 94).
### M3 Medium: Task 7 "the same folders passed before the change" is unsupported (plan line 131).
### M4 Medium (orchestrator probe): `tests/unit/test_cli_install.py` follows the real packaged hook scripts and is not in Task 7's run.
### N1 Note: Task 5 does not repeat the row schema (it is in Task 2). N2 Note: `stat -c` is GNU-only; say a failed size read means no rotation. N3 Note: plan cites line 1189 where the loop header is `:1188-1190`. N4 Note: `mode_invalid` with `payload_malformed` unspecified.

## Counts
blocking 3, medium 4, note 4.
