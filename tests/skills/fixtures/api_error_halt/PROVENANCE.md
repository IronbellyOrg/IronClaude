# Retained API-error halt and failover captures

Used by `tests/skills/test_api_error_detection_run.py` and `tests/skills/test_api_error_recovery_run.py`.

Source: the isolated interactive CLI comparison of 28 November 2026 (issue 901, pull request 933), copied byte for byte from
`.dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/`.

- CLI: Claude Code 2.1.332, started with `--bare --ax-screen-reader` against a local fake gateway with a dummy credential. The model text is scripted, not inference.
- `halt-before.pty`: raw terminal bytes of a terminal API error (`API Error: 500 Scripted recoverable API halt`, then an empty prompt). Early frames in the byte stream (setup prompts, `Flowing...`, `esc to interrupt`) were later erased with escape sequences, so the file must be reduced to the current screen before it is read as text.
- `halt-after.pty`: the same session after one retry message was typed; the scripted gateway answered `OK`.
- `failover-inflight.pty`: raw terminal bytes of a request still in flight during a silent failover (`esc to interrupt` is the last thing drawn; no error shown).
- `halt-fd66f37f-c51e-42e8-8da7-2fbadd59f7d8.jsonl`: transcript of the halt session. The terminal error record is line 11 (`type: assistant`, `isApiErrorMessage: true`, `apiErrorStatus: 500`, stop reason `stop_sequence`, timestamp 2026-11-28T21:51:43.450Z). Line 13 is the retry user entry and line 16 the later assistant `end_turn`.
- `failover-5cd44e74-cbae-4b2b-8eec-6f45ab1c640c.jsonl`: transcript of the failover session; it has no error record.

CLI wording may differ between versions. These files are evidence of one observed presentation, not a screen-text classifier.
